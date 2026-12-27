"""A correção de SQL e de Python: as soluções passam, os erros são explicados e nada escapa do treino."""
import json

import pytest

from conftest import conferir_solucoes
from estudos import banco, pratica

SQL, PYTHON = ([e for arquivo in banco.ler_exercicios() if arquivo["tipo"] == tipo for e in arquivo["exercicio"]]
               for tipo in ("sql", "python"))


def corrigir(tipo, exercicio, codigo):
    return pratica.corrigir({"tipo": tipo, "pratica": json.dumps(exercicio)}, codigo)


def de(lista, codigo):
    return next(e for e in lista if e["codigo"] == codigo)


# ---------- os exercícios ----------

def test_toda_solucao_de_sql_passa():
    for e in SQL:
        r = corrigir("sql", e, e["solucao"])
        assert r["certo"], f"{e['codigo']}: {r['frase']}"


def test_toda_solucao_de_python_passa_e_o_comeco_nao():
    conferir_solucoes("python")  # as da MFP, do Codeforces e do LeetCode ficam em test_solucoes_*.py


def test_codigos_nao_se_repetem_e_tudo_tem_dica():
    codigos = [e["codigo"] for e in SQL + PYTHON]
    assert len(codigos) == len(set(codigos))
    assert all(e["dicas"] and e["enunciado"].strip() for e in SQL + PYTHON)


# ---------- SQL ----------

CONSULTA = {"solucao": "SELECT nome FROM clientes WHERE cidade = 'Natal' ORDER BY nome", "ordem": True}


@pytest.mark.parametrize("codigo, pedaco", [
    ("", "Escreva a consulta"), ("-- só um comentário", "Escreva a consulta"),
    ("SELECT nome FROM cliente", "Não existe a tabela cliente"), ("SELECT nomes FROM clientes", "Não existe a coluna nomes"),
    ("SELECT nome, FROM clientes", "se perdeu perto de"), ("SELECT nome FROM clientes WHERE (1 = 1", "terminou antes da hora"),
    ("SELECT nome, id FROM clientes", "O pedido tem 1 coluna"), ("SELECT nome FROM clientes", "Eram para sair"),
    ("SELECT nome FROM clientes WHERE cidade = 'Natal' ORDER BY nome DESC", "ordem está diferente"),
    ("DELETE FROM clientes WHERE id = 1", "aponta para outra"), ("CREATE TABLE x (id)", "Falta um SELECT")])
def test_erro_de_sql_e_explicado(codigo, pedaco):
    r = corrigir("sql", CONSULTA, codigo)
    assert not r["certo"] and pedaco in r["frase"], r["frase"]


def test_resposta_com_valor_copiado_nao_passa():
    """Acertou nos dados que aparecem na tela, mas errou quando os dados mudam."""
    soma = {"solucao": "SELECT COUNT(*) FROM pedidos"}
    certo = corrigir("sql", soma, soma["solucao"])["linhas"][0][0]
    r = corrigir("sql", soma, f"SELECT {certo}")
    assert not r["certo"] and "não com outros" in r["frase"]


@pytest.mark.parametrize("codigo", [
    "ATTACH DATABASE '{arquivo}' AS fora", "VACUUM INTO '{arquivo}'", "PRAGMA writable_schema = 1",
    "SELECT load_extension('{arquivo}')", "SELECT randomblob(2000000)"])
def test_sql_nao_sai_do_treino(tmp_path, codigo):
    arquivo = tmp_path / "fora.db"
    r = corrigir("sql", CONSULTA, codigo.format(arquivo=arquivo.as_posix()))
    assert not r["certo"] and r["frase"] and not arquivo.exists()


def test_consulta_sem_fim_e_parada():
    r = corrigir("sql", CONSULTA, "WITH RECURSIVE n(x) AS (SELECT 1 UNION ALL SELECT x + 1 FROM n) SELECT MAX(x) FROM n")
    assert not r["certo"] and "foi parado" in r["frase"]


def test_o_treino_nasce_de_novo_a_cada_vez():
    corrigir("sql", CONSULTA, "DELETE FROM itens; DELETE FROM pedidos; SELECT 1")
    assert corrigir("sql", CONSULTA, CONSULTA["solucao"])["certo"]


# ---------- Python ----------

DOBRO = {"modo": "funcao", "nome": "dobro", "parametros": "n", "solucao": "def dobro(n):\n    return 2 * n",
         "testes": [{"args": [2], "sai": 4}, {"args": [0], "sai": 0}]}
SOMA = {"modo": "programa", "solucao": "print(int(input()) + int(input()))", "testes": [{"entra": "1\n2", "sai": "3"}]}


@pytest.mark.parametrize("exercicio, codigo, pedaco", [
    (DOBRO, "", "Escreva o código"), (DOBRO, "def dobro(n):\n    return 2 * n)", "Linha 2: O Python não conseguiu ler"),
    (DOBRO, "def triplo(n):\n    return 3 * n", "Faltou criar a função dobro"),
    (DOBRO, "def dobro(n):\n    2 * n", "Falta um return?"), (DOBRO, "def dobro(n):\n    return 4", "Passou em 1 de 2"),
    (DOBRO, "def dobro(n):\n    return dobro(n)", "Falta o caso que encerra?"),
    (SOMA, "a = input()\nprint(a + 1)", "Linha 2: Dois tipos que não combinam"),
    (SOMA, "input(); input(); input()", "mais linhas do que a entrada tem"),
    (SOMA, "while True: print('a' * 1000)", "imprimiu demais"), (SOMA, "import os; os._exit(3)", "no teste 1")])
def test_erro_de_python_e_explicado(exercicio, codigo, pedaco):
    r = corrigir("python", exercicio, codigo)
    assert not r["certo"] and pedaco in r["frase"], r["frase"]


def test_laco_sem_fim_e_parado():
    r = corrigir("python", SOMA, "while True:\n    pass")
    assert not r["certo"] and "Algum laço não termina" in r["frase"]


def test_mostra_entrada_esperado_e_o_que_saiu():
    caso = corrigir("python", SOMA, "print(int(input()) - int(input()))")["caso"]
    assert (caso["entrada"], caso["esperado"], caso["saiu"].strip()) == ("1\n2", "3", "-1")


def test_acento_e_quebra_de_linha_do_windows():
    eco = {"modo": "programa", "solucao": "print(input())", "testes": [{"entra": "coração", "sai": "coração"}]}
    assert corrigir("python", eco, "x = input()\r\nprint(x)")["certo"]


@pytest.mark.parametrize("folga, saiu, certo", [
    (None, "1  2", False), (0, "1  2\n", True), (0, "1\n2", True), (0, "1 3", False), (0, "1 2 3", False),
    (0.01, "1.001 2", True), (0.01, "1.1 2", False), (0.01, "nan 2", False), (0.01, "um 2", False)])
def test_questao_de_fora_e_conferida_palavra_por_palavra(folga, saiu, certo):
    e = {"modo": "programa", "solucao": "print(1, 2)", "testes": [{"entra": "", "sai": "1 2"}]} | (
        {} if folga is None else {"folga": folga})
    assert corrigir("python", e, f"print({saiu!r})")["certo"] is certo


def test_o_juiz_aceita_qualquer_resposta_certa():
    """Achar dois números que somam 5: há mais de um jeito, e o juiz do exercício decide."""
    e = {"modo": "programa", "solucao": "print(1, 4)", "testes": [{"entra": "5", "sai": "1 4"}],
         "juiz": "def aceita(entrada, saida, certa):\n    a, b = map(int, saida.split())\n    return a + b == int(entrada)"}
    assert corrigir("python", e, "print(2, 3)")["certo"]
    assert not corrigir("python", e, "print(2, 2)")["certo"] and not corrigir("python", e, "print('dois')")["certo"]


def test_codigo_grande_demais_nem_roda():
    assert "passa de 20 mil letras" in corrigir("python", SOMA, "#" * 20_001)["frase"]
