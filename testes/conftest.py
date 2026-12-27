"""Peças que os testes usam: um site novo, em um banco vazio, parado em uma quarta-feira."""
import json
import re
import shutil
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime

import pytest

from estudos import banco, catalogo, criar_app, exemplo, pratica, relogio, seguranca

QUARTA = datetime(2027, 1, 13, 10, 30, tzinfo=relogio.FUSO)


@pytest.fixture(scope="session")
def moldes(tmp_path_factory):
    """Dois bancos prontos: um vazio e um com a semana de exemplo. Cada teste usa uma cópia, que é bem mais rápido."""
    pasta = tmp_path_factory.mktemp("moldes")
    vazio, cheio = pasta / "vazio.db", pasta / "cheio.db"
    banco.preparar(vazio)
    shutil.copyfile(vazio, cheio)
    con = banco.conectar(cheio)
    exemplo.preencher(con)
    con.close()
    return {"vazio": vazio, "cheio": cheio}


@pytest.fixture
def app(tmp_path, moldes):
    shutil.copyfile(moldes["vazio"], tmp_path / "teste.db")
    hora = {"agora": QUARTA}
    app = criar_app({"TESTING": True, "BANCO": tmp_path / "teste.db", "SECRET_KEY": "so-para-teste",
                     "RELOGIO": lambda: hora["agora"]})
    app.hora = hora  # os testes mudam app.hora["agora"] para "passar o tempo"
    return app


@pytest.fixture
def con(app):
    """Conexão com o banco do teste."""
    con = banco.conectar(app.config["BANCO"])
    yield con
    con.close()


@pytest.fixture
def cheio(con, moldes):
    """O mesmo banco com a semana de exemplo."""
    molde = banco.conectar(moldes["cheio"])
    molde.backup(con)
    molde.close()
    return con


class Pessoa:
    """Usa o site como uma pessoa usaria: abre a página, pega o código do formulário e envia."""

    def __init__(self, app):
        self.site = app.test_client()

    def abrir(self, caminho):
        return self.site.get(caminho, follow_redirects=True)

    def enviar(self, caminho, seguir=True, **dados):
        with self.site.session_transaction() as sessao:
            sessao.setdefault("codigo", "codigo-de-teste")
            dados["codigo"] = sessao["codigo"]
        return self.site.post(caminho, data=dados, follow_redirects=seguir)


@pytest.fixture
def pessoa(app):
    return Pessoa(app)


TABELAS = {"trilhas": "trilhas", "conteudos": "conteudos", "materias": "disciplinas", "agenda": "compromissos",
           "tarefas": "tarefas", "exercicios": "questoes", "provas": "provas"}


def paginas(app, con):
    """Todos os endereços que se abre no navegador, com cada item que existe no banco."""
    for regra in app.url_map.iter_rules():
        if "GET" not in regra.methods or regra.endpoint in {"static"} | seguranca.COM_CHAVE:
            continue
        if "<" not in regra.rule:
            yield regra.rule
            continue
        primeira, ultima = regra.rule.split("/")[1], regra.rule.split("/")[-1]
        if primeira == "recortes":
            continue  # é uma imagem, testada em test_exercicios.py
        if primeira == "cursos":  # o endereço tem o código do curso, e só os acrescentados se removem
            for curso in catalogo.todos(con):
                if ultima != "remover" or curso.get("seu"):
                    yield regra.rule.replace("<codigo>", curso["codigo"])
            continue
        # Exercício que vem de arquivo não se edita nem se remove pelo site
        so = "WHERE tipo = 'papel'" if primeira == "exercicios" and ultima in ("editar", "remover") else ""
        for linha in con.execute(f"SELECT id FROM {TABELAS[primeira]} {so}").fetchall():
            yield re.sub(r"<[^>]+>", str(linha["id"]), regra.rule)


def texto(resposta):
    """O que se lê na página, sem as etiquetas do HTML e com espaços simples."""
    corpo = re.sub(r"<(script|style|title)\b.*?</\1>", " ", resposta.get_data(as_text=True), flags=re.S)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", corpo)).strip()


def conferir_solucoes(fonte):
    """Toda solução passa nos próprios testes, e o código que já vem escrito não passa sozinho.

    Cada fonte tem o seu arquivo de teste, para dar para rodar os três ao mesmo tempo.
    """
    exercicios = [e for arquivo in banco.ler_exercicios() if arquivo.get("fonte", arquivo["tipo"]) == fonte
                  for e in arquivo["exercicio"]]
    corrigir = lambda e, codigo: pratica.corrigir({"tipo": "python", "pratica": json.dumps(e)}, codigo)["certo"]

    def rodar(e):
        inicio = pratica.comeco(e) or "pass"  # às vezes ele só é lento, e acerta o primeiro teste
        return e["codigo"], corrigir(e, e["solucao"]), corrigir(e, inicio)

    with ThreadPoolExecutor(4) as fila:
        falhas = [codigo for codigo, solucao, comeco in fila.map(rodar, exercicios) if not solucao or comeco]
    assert exercicios and not falhas, falhas
