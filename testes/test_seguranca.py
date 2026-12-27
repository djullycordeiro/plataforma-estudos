"""O que não pode acontecer: entrar de fora, enviar sem código e rodar script escrito em um título."""
import re

import pytest

from conftest import paginas, texto

MALDADE = '"><script>alert(1)</script><img src=x onerror=alert(1)>'


def envios(app):
    """Todos os endereços que recebem formulário, com 1 no lugar dos números."""
    for regra in app.url_map.iter_rules():
        if "POST" in regra.methods:
            yield re.sub(r"<[^>]+>", "1", regra.rule)


def test_so_responde_a_este_computador(app):
    site = app.test_client()
    assert site.get("/").status_code == 200
    assert site.get("/", environ_base={"REMOTE_ADDR": "192.168.0.20"}).status_code == 403
    assert site.get("/", headers={"Host": "outro-site.com"}).status_code == 403


def test_nenhum_formulario_passa_sem_o_codigo(app, cheio):
    antes = list(cheio.iterdump())
    site = app.test_client()
    enderecos = list(envios(app))
    assert len(enderecos) > 15
    for endereco in enderecos:
        recusa = 401 if endereco == "/iphone/tarefas/1" else 400  # o widget usa uma chave, testada em test_iphone.py
        assert site.post(endereco, data={"titulo": "x"}).status_code == recusa, endereco
        assert site.post(endereco, data={"titulo": "x", "codigo": "chute"}).status_code == recusa, endereco
    assert list(cheio.iterdump()) == antes


def test_abrir_paginas_nao_muda_nada(app, cheio, pessoa):
    antes = list(cheio.iterdump())
    for endereco in paginas(app, cheio):
        pessoa.abrir(endereco)
    assert list(cheio.iterdump()) == antes


def test_o_navegador_so_roda_o_que_e_do_site(app, cheio, pessoa):
    for endereco in paginas(app, cheio):
        resposta = pessoa.abrir(endereco)
        regra = resposta.headers["Content-Security-Policy"]
        assert "script-src 'self'" in regra and "frame-ancestors 'none'" in regra
        html = resposta.get_data(as_text=True)
        assert not re.search(r"<script(?![^>]*\bsrc=)", html), f"script solto em {endereco}"
        assert not re.search(r"<[^>]+\son\w+=", html), f"onclick ou parecido em {endereco}"


def test_codigo_escrito_em_um_titulo_vira_texto(app, cheio, pessoa):
    pessoa.enviar("/tarefas/nova", titulo=MALDADE, dia="2027-01-13", descricao=MALDADE, no_fim=MALDADE, material=MALDADE)
    pessoa.enviar("/materias/nova", nome=MALDADE, apelido=MALDADE[:24], professor=MALDADE, materiais=MALDADE, situacao="cursando")
    pessoa.enviar("/materias/1/conteudos", titulos=MALDADE)
    pessoa.enviar("/agenda/novo", titulo=MALDADE, tipo="prova", dia="2027-01-13", observacao=MALDADE)
    pessoa.enviar("/exercicios/novo", de="d1", titulo=MALDADE, enunciado=MALDADE, resposta=f"`{MALDADE}` **{MALDADE}**",
                  resolucao=f"```\n{MALDADE}\n```", aviso=MALDADE, dicas=MALDADE, origem=MALDADE, nova_prova=MALDADE[:40])
    pessoa.enviar("/exercicios/1", resposta=f"SELECT '{MALDADE}' AS \"<script>alert\"")
    pessoa.enviar(f"/exercicios/{cheio.execute('SELECT MAX(id) FROM questoes').fetchone()[0]}/resultado", resultado="errou", erro=MALDADE)
    vistas = 0
    for endereco in paginas(app, cheio):
        html = pessoa.abrir(endereco).get_data(as_text=True)
        assert "<script>alert" not in html and "<img src=x" not in html, endereco
        vistas += "&lt;script&gt;alert" in html
    assert vistas > 5  # o texto aparece de verdade, só que sem virar código


@pytest.mark.parametrize("link", ["javascript:alert(1)", "data:text/html,x", "ftp://a.com", "http://", "https://a b.com"])
def test_link_estranho_e_recusado(pessoa, con, link):
    resposta = pessoa.enviar("/tarefas/nova", titulo="Ler", material=f"Livro | {link}")
    assert resposta.status_code == 400 and "comece com http" in texto(resposta)
    assert con.execute("SELECT COUNT(*) FROM tarefas").fetchone()[0] == 0


@pytest.mark.parametrize("endereco", [
    "/tarefas?ver=feitas'--", "/tarefas?de=d1 OR 1=1", "/tarefas?de=t1;DROP TABLE tarefas", "/tarefas/nova?conteudo=1 OR 1=1",
    "/tarefas/nova?dia=' OR ''='", "/semana?dia=2027-13-45", "/semana?dia=0001-01-01", "/semana?dia=9999-12-31",
    "/semana?tarefa=1 OR 1=1", "/agenda?dia=<b>", "/agenda?dia=2099-12-31", "/agenda?dia=2000-01-01", "/trilhas/1?etapa=99",
    "/agenda/novo?de=x&dia=y"])
def test_endereco_adulterado_nao_quebra_nem_vaza(app, cheio, pessoa, endereco):
    antes = cheio.execute("SELECT COUNT(*) FROM tarefas").fetchone()[0]
    assert pessoa.abrir(endereco).status_code == 200
    assert cheio.execute("SELECT COUNT(*) FROM tarefas").fetchone()[0] == antes


def test_filtro_adulterado_nao_filtra_por_comando(cheio, pessoa):
    resposta = pessoa.abrir("/tarefas?ver=feitas&de=d999 OR 1=1")
    assert "Todas" in texto(resposta)  # valor estranho é ignorado: a lista mostra todas as matérias


def test_envio_gigante_e_recusado(pessoa):
    assert pessoa.enviar("/tarefas/nova", titulo="x", descricao="a" * 1_100_000).status_code == 413


def test_cookie_nao_e_lido_por_script_nem_vai_para_outro_site(app):
    cookie = app.test_client().get("/tarefas/nova").headers.get("Set-Cookie", "")
    assert "HttpOnly" in cookie and "SameSite=Lax" in cookie


def test_a_chave_secreta_e_sorteada_e_nao_esta_no_codigo(tmp_path):
    from estudos import seguranca
    uma, outra = seguranca.chave_secreta(tmp_path / "a"), seguranca.chave_secreta(tmp_path / "b")
    assert len(uma) == 64 and uma != outra
    assert seguranca.chave_secreta(tmp_path / "a") == uma  # a mesma na próxima vez


def test_neste_pc_nao_ha_senha_mas_da_para_avisar_que_o_site_mudou(app, cheio, pessoa):
    assert "Busca binária" in texto(pessoa.abrir("/entrar")) and "Senha de agora" not in texto(pessoa.abrir("/ajustes"))
    assert pessoa.enviar("/ajustes/senha", atual="x", nova="uma senha boa", repetida="uma senha boa").status_code == 404
    app.test_cli_runner().invoke(args=["mudou-para", "casa-nova.exemplo.com"])
    assert "O site agora fica em casa-nova.exemplo.com" in texto(pessoa.abrir("/semana"))
    app.test_cli_runner().invoke(args=["mudou-para"])
    assert "casa-nova" not in texto(pessoa.abrir("/semana"))
