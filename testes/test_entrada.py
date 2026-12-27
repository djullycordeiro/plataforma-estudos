"""O site na internet: nada abre sem a senha, e quem fica chutando é barrado."""
import io
import os
import shutil
import sqlite3
import subprocess
import sys
import zipfile
from datetime import timedelta
from pathlib import Path

import pytest

from conftest import QUARTA, Pessoa, paginas, texto
from estudos import criar_app, pratica, seguranca, senha

CASA = "casa-de-teste.exemplo.com"
BOA, OUTRA = "um gato na janela", "dois gatos no muro"


@pytest.fixture
def app(tmp_path, moldes):
    """O mesmo site dos outros testes, com endereço na internet. Aqui o banco já tem a semana de exemplo."""
    shutil.copyfile(moldes["cheio"], tmp_path / "teste.db")
    hora = {"agora": QUARTA}
    app = criar_app({"TESTING": True, "BANCO": tmp_path / "teste.db", "SECRET_KEY": "so-para-teste",
                     "RELOGIO": lambda: hora["agora"], "ENDERECO": CASA})
    app.hora = hora
    return app


class DeFora(Pessoa):
    """Alguém em qualquer lugar da internet, com o endereço de rede que o PythonAnywhere informa."""

    def __init__(self, app, de="203.0.113.7"):
        super().__init__(app)
        self.site.environ_base.update({"REMOTE_ADDR": "10.0.0.1", "HTTP_X_REAL_IP": de,
                                       "HTTP_HOST": CASA, "wsgi.url_scheme": "https"})

    def enviar(self, caminho, seguir=True, **dados):
        self.site.get("/entrar", base_url=f"https://{CASA}")
        with self.site.session_transaction(base_url=f"https://{CASA}") as sessao:
            dados["codigo"] = sessao.setdefault("codigo", "codigo-de-teste")
        return self.site.post(caminho, data=dados, follow_redirects=seguir, base_url=f"https://{CASA}")

    def abrir(self, caminho):
        return self.site.get(caminho, follow_redirects=True, base_url=f"https://{CASA}")

    def entrar(self, com=BOA, **mais):
        return self.enviar("/entrar", senha=com, **mais)


@pytest.fixture
def codigo(app):
    with app.app_context():
        return senha.codigo_de_acesso()


@pytest.fixture
def dona(app, codigo):
    pessoa = DeFora(app)
    assert "Busca binária" in texto(pessoa.entrar(acesso=codigo, repetida=BOA))
    return pessoa


def test_sem_senha_nada_abre(app, con, dona):
    visita = DeFora(app)
    assert visita.site.get("/", base_url=f"https://{CASA}").headers["Location"] == "/entrar?volta=/"
    for endereco in [*paginas(app, con), "/recortes/1", "/nao-existe", "/.env", "/dados/estudos.db"]:
        lido = texto(visita.abrir(endereco))
        assert "Entre para estudar" in lido and "Busca" not in lido and len(lido) < 200, endereco
    antes = list(con.iterdump())
    for regra in app.url_map.iter_rules():
        if "POST" in regra.methods and regra.endpoint not in seguranca.LIVRES | seguranca.COM_CHAVE:
            resposta = visita.enviar(regra.rule.replace("<int:numero>", "1"), seguir=False)
            assert resposta.status_code == 302 and "/entrar" in resposta.headers["Location"], regra.rule
    assert list(con.iterdump()) == antes


def test_primeiro_acesso_pede_o_codigo(app, codigo, tmp_path):
    visita = DeFora(app)
    assert "Crie a sua senha" in texto(visita.abrir("/"))
    assert "O código não é este." in texto(visita.entrar(acesso="AAAA-BBBB-CCCC", repetida=BOA))
    assert "Use pelo menos 10" in texto(visita.entrar("curta", acesso=codigo, repetida="curta"))
    assert "fácil de adivinhar" in texto(visita.entrar("a" * 12, acesso=codigo, repetida="a" * 12))
    assert "não estão iguais" in texto(visita.entrar(acesso=codigo, repetida=OUTRA))
    assert "Busca binária" in texto(visita.entrar(acesso=codigo.lower().replace("-", " "), repetida=BOA))
    assert not (tmp_path / "codigo-de-acesso.txt").exists()
    # O código não serve mais, nem para criar outra senha
    assert "A senha não é esta." in texto(DeFora(app).entrar(OUTRA, acesso=codigo, repetida=OUTRA))


def test_a_senha_nao_fica_escrita_no_banco(app, con, dona):
    tudo = "\n".join(con.iterdump())
    assert BOA not in tudo and "scrypt:" in tudo


def test_entrar_sair_e_voltar_para_onde_estava(app, dona):
    dona.enviar("/sair")
    assert "Entre para estudar" in texto(dona.abrir("/semana"))
    assert dona.enviar("/entrar", seguir=False, senha=BOA, volta="/semana?dia=2027-01-20").headers["Location"] == "/semana?dia=2027-01-20"
    assert "Busca binária" in texto(dona.abrir("/"))


@pytest.mark.parametrize("volta", ["//outro.com", "https://outro.com", "/\\outro.com", "/\t/outro.com", "javascript:alert(1)", "outro.com"])
def test_a_volta_nunca_leva_a_outro_site(app, dona, volta):
    assert dona.enviar("/sair", seguir=False).status_code == 302
    assert dona.enviar("/entrar", seguir=False, senha=BOA, volta=volta).headers["Location"] == "/"


def test_quem_chuta_e_barrado_e_a_dona_nao(app, dona):
    ladrao, em_casa = DeFora(app, "198.51.100.9"), DeFora(app, "203.0.113.7")
    for vez in range(senha.ERROS):
        assert "A senha não é esta." in texto(ladrao.entrar(f"chute numero {vez}"))
    assert "Espere 15 minutos" in texto(ladrao.entrar(BOA))  # agora nem com a certa
    assert "Busca binária" in texto(em_casa.entrar(BOA))
    app.hora["agora"] += timedelta(minutes=16)
    assert "Busca binária" in texto(ladrao.entrar(BOA))


def test_muitos_enderecos_ao_mesmo_tempo_tambem_param(app, con, dona):
    con.executemany("INSERT INTO senhas_erradas VALUES (?, ?)", [(QUARTA.isoformat(), f"192.0.2.{n}") for n in range(senha.ERROS_DE_TODOS)])
    con.commit()
    assert "Espere 15 minutos" in texto(DeFora(app, "192.0.2.200").entrar(BOA))
    assert "Busca binária" in texto(dona.abrir("/"))  # quem já está dentro continua


def test_trocar_a_senha_tira_os_outros_aparelhos(app, dona):
    celular = DeFora(app, "203.0.113.50")
    assert "Busca binária" in texto(celular.entrar())
    assert "A senha não é esta." in texto(dona.enviar("/ajustes/senha", atual="errada demais", nova=OUTRA, repetida=OUTRA))
    assert "não estão iguais" in texto(dona.enviar("/ajustes/senha", atual=BOA, nova=OUTRA, repetida=BOA))
    assert "Senha trocada." in texto(dona.enviar("/ajustes/senha", atual=BOA, nova=OUTRA, repetida=OUTRA))
    assert "Entre para estudar" in texto(celular.abrir("/"))
    assert "Busca binária" in texto(celular.entrar(OUTRA))


def test_so_responde_no_endereco_dele_e_por_https(app, dona):
    assert app.test_client().get("/entrar", base_url="https://outro-site.com").status_code == 400
    resposta = DeFora(app).site.get("/entrar", base_url=f"https://{CASA}")
    assert "max-age" in resposta.headers["Strict-Transport-Security"] and "noindex" in resposta.headers["X-Robots-Tag"]
    cookie = resposta.headers["Set-Cookie"]
    assert "Secure" in cookie and "HttpOnly" in cookie and "SameSite=Lax" in cookie


def test_esqueci_a_senha_no_console(app, dona, con):
    saiu = app.test_cli_runner().invoke(args=["esqueci-a-senha"]).output
    novo = saiu.strip().split(": ")[1]
    assert "Crie a sua senha" in texto(dona.abrir("/"))
    assert "Busca binária" in texto(dona.entrar(OUTRA, acesso=novo, repetida=OUTRA))


def test_baixar_uma_copia_sem_a_senha(app, con, dona, tmp_path):
    (tmp_path / "questoes").mkdir()
    (tmp_path / "questoes" / "q1.png").write_bytes(b"imagem")
    resposta = dona.enviar("/ajustes/copia")
    assert "estudos-2027-01-13.zip" in resposta.headers["Content-Disposition"]
    pacote = zipfile.ZipFile(io.BytesIO(resposta.data))
    assert sorted(pacote.namelist()) == ["estudos.db", "questoes/q1.png"]
    copia = sqlite3.connect(pacote.extract("estudos.db", tmp_path / "volta"))
    assert copia.execute("SELECT COUNT(*) FROM tarefas").fetchone()[0] == con.execute("SELECT COUNT(*) FROM tarefas").fetchone()[0]
    assert not copia.execute("SELECT 1 FROM ajustes WHERE chave = 'senha'").fetchone()
    copia.close()


def test_o_python_certo_quando_quem_abre_o_site_e_outro_programa(monkeypatch):
    monkeypatch.setattr("sys.executable", "/usr/local/bin/uwsgi")
    monkeypatch.setattr("sys.prefix", "/home/alguem/.virtualenvs/estudos")
    assert pratica._programa_do_python().replace("\\", "/") == "/home/alguem/.virtualenvs/estudos/bin/python"


def test_o_comando_flask_encontra_o_site(tmp_path):
    """Do jeito que se digita no console, com "flask --app estudos", em uma pasta de dados só deste teste."""
    saiu = subprocess.run([sys.executable, "-m", "flask", "--app", "estudos", "mudou-para", CASA],
                          cwd=Path(__file__).parent.parent, env={**os.environ, "ESTUDOS_DADOS": str(tmp_path), "PYTHONUTF8": "1"},
                          capture_output=True, text=True, encoding="utf-8")
    assert saiu.stdout.strip() == f"Aviso ligado: {CASA}", saiu.stderr
    con = sqlite3.connect(tmp_path / "estudos.db")
    assert con.execute("SELECT valor FROM ajustes WHERE chave = 'mudou_para'").fetchone() == (CASA,)
    con.close()
