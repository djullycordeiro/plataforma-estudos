"""Corrige os exercícios de SQL e de Python.

SQL: a sua consulta e a solução rodam no mesmo banco de treino, que fica só na memória
e nasce de novo a cada vez. Os dois resultados são comparados. Depois tudo se repete com
outros dados, para pegar resposta que só funciona por coincidência.

Python: a resposta roda em outro programa (executor.py), com tempo contado.
"""
import json
import re
import sqlite3
import subprocess
import sys
import tempfile
import time
from collections import Counter
from pathlib import Path

PASTA = Path(__file__).parent
EXERCICIOS = PASTA / "conteudo" / "exercicios"
SEGUNDOS_SQL, SEGUNDOS_PYTHON = 2, 5
MOSTRAR = 50        # linhas do resultado que aparecem na página
MAIOR_CODIGO = 20_000


# ---------- SQL ----------

PROIBIDO = {sqlite3.SQLITE_ATTACH, sqlite3.SQLITE_DETACH, sqlite3.SQLITE_PRAGMA}

# Pedaço da mensagem do SQLite e a explicação dela. {0} é o nome que ele citou.
ERROS_SQL = [
    (r"no such column: (.+)", "Não existe a coluna {0} nas tabelas que você usou. Se era um texto, ele vai entre aspas simples: 'assim'."),
    (r"no such table: (.+)", "Não existe a tabela {0}. Os nomes estão em “Tabelas do treino”."),
    (r"no such function: (.+)", "O SQLite não tem a função {0}."),
    (r'near "(.+)": syntax error', "O SQLite se perdeu perto de {0}. Procure vírgula sobrando ou faltando e confira a ordem: SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY, LIMIT."),
    (r"incomplete input", "A consulta terminou antes da hora. Falta fechar um parêntese?"),
    (r"unrecognized token: (.+)", "Há um símbolo que o SQL não entende, ou uma aspa que abriu e não fechou: {0}"),
    (r"ambiguous column name: (.+)", "Mais de uma tabela tem a coluna {0}. Diga de qual você quer, como em clientes.nome."),
    (r"misuse of aggregate", "COUNT, SUM e os outros resumos não funcionam no WHERE. Para filtrar grupos, use HAVING."),
    (r"FOREIGN KEY constraint failed", "Uma linha aponta para outra que não existe, ou você apagou uma linha que outra tabela ainda usa."),
    (r"UNIQUE constraint failed: (.+)", "Já existe uma linha com esse valor em {0}."),
    (r"NOT NULL constraint failed: (.+)", "{0} é obrigatória e ficou vazia."),
    (r"CHECK constraint failed", "O valor não passa na regra que a tabela impõe."),
    (r"do not have the same number of result columns", "As duas consultas precisam devolver o mesmo número de colunas."),
    (r"table (\S+) already exists", "A tabela {0} já existe no treino."),
    (r"(\d+) values for (\d+) columns", "Você deu {0} valores para {1} colunas."),
    (r"table (\S+) has (\d+) columns but (\d+) values", "A tabela {0} tem {1} colunas e você deu {2} valores."),
    (r"not authorized|authorization denied", "Este comando não faz parte do treino."),
    (r"interrupted", f"Passou de {SEGUNDOS_SQL} segundos e foi parado. Falta a condição ON em algum JOIN?"),
]


def abrir_treino(variacao=False):
    """Um banco novo, na memória, com as tabelas do treino. Nada aqui toca nos seus dados."""
    con = sqlite3.connect(":memory:", isolation_level=None)
    con.execute("PRAGMA foreign_keys = ON")
    con.executescript((EXERCICIOS / "treino.sql").read_text("utf-8"))
    if variacao:
        con.executescript((EXERCICIOS / "treino_variacao.sql").read_text("utf-8"))
    # A partir daqui: nada de abrir outros arquivos, nada de rodar para sempre, nada gigante
    con.set_authorizer(lambda acao, *_: sqlite3.SQLITE_DENY if acao in PROIBIDO else sqlite3.SQLITE_OK)
    limite = time.monotonic() + SEGUNDOS_SQL
    con.set_progress_handler(lambda: time.monotonic() > limite, 10_000)
    con.setlimit(sqlite3.SQLITE_LIMIT_LENGTH, 1_000_000)
    return con


def comandos(sql):
    """Separa o texto em comandos. Um ponto e vírgula dentro de aspas não separa nada."""
    lista, atual = [], ""
    for pedaco in re.split(r"(;)", sql):
        atual += pedaco
        if pedaco == ";" and sqlite3.complete_statement(atual):
            lista.append(atual)
            atual = ""
    lista.append(atual)
    vazio = re.compile(r"\s*(--[^\n]*(\n|$)\s*|/\*.*?\*/\s*)*;?\s*", re.S)
    return [c.strip() for c in lista if not vazio.fullmatch(c)]


def _executar(con, sql):
    """Roda os comandos em ordem e devolve (colunas, linhas) do último que respondeu alguma coisa."""
    resultado = ([], [])
    for comando in comandos(sql):
        cursor = con.execute(comando)
        if cursor.description:
            resultado = ([c[0] for c in cursor.description], cursor.fetchmany(5000))
    return resultado


def _explicar_sql(erro):
    mensagem = str(erro)
    for padrao, frase in ERROS_SQL:
        achado = re.search(padrao, mensagem)
        if achado:
            return frase.format(*achado.groups()), mensagem
    return "O SQLite não aceitou o comando.", mensagem


def _iguais(minhas, certas, em_ordem):
    arredondar = lambda l: tuple(round(v, 6) if isinstance(v, float) else v for v in l)
    minhas, certas = [arredondar(l) for l in minhas], [arredondar(l) for l in certas]
    return minhas == certas if em_ordem else Counter(minhas) == Counter(certas)


def _diferenca(meu, certo, em_ordem):
    """Diz o que está diferente sem entregar a resposta inteira."""
    (colunas, minhas), (certas_colunas, certas) = meu, certo
    if not colunas:
        return "A consulta não devolveu nada. Falta um SELECT?"
    if len(colunas) != len(certas_colunas):
        return f"O pedido tem {_n(len(certas_colunas), 'coluna')}, e a sua consulta devolve {len(colunas)}."
    if _iguais(minhas, certas, False) and em_ordem:
        return "As linhas são estas, mas a ordem está diferente. Olhe o ORDER BY."
    if len(minhas) != len(certas):
        return f"Eram para sair {_n(len(certas), 'linha')}, e saíram {len(minhas)}."
    if Counter(tuple(sorted(map(str, l))) for l in minhas) == Counter(tuple(sorted(map(str, l))) for l in certas):
        return "Os valores estão certos, mas as colunas estão em outra ordem."
    return "O número de linhas está certo, mas há valores diferentes do esperado."


def _n(quantos, nome):
    return f"{quantos} {nome}" + ("s" if quantos != 1 else "")


def corrigir_sql(codigo, pratica):
    """Devolve o que a página mostra: se passou, a explicação e a tabela que saiu."""
    if not comandos(codigo):
        return {"certo": False, "frase": "Escreva a consulta antes de rodar."}
    resposta = {"certo": False}
    for variacao in (False, True):
        meu, dela = abrir_treino(variacao), abrir_treino(variacao)
        try:
            certo = _executar(dela, pratica["solucao"])
            try:
                saiu = _executar(meu, codigo)
                if pratica.get("mostra"):  # exercícios que mudam o banco: mostra a tabela depois da mudança
                    saiu = _executar(meu, pratica["mostra"])
                    certo = _executar(dela, pratica["mostra"])
            except sqlite3.Error as erro:
                frase, original = _explicar_sql(erro)
                if variacao:
                    frase = "Funcionou nos dados que você vê, mas deu erro com outros dados. " + frase
                return {**resposta, "frase": frase, "original": original}
            if not variacao:
                resposta |= {"colunas": saiu[0], "linhas": saiu[1][:MOSTRAR], "total": len(saiu[1])}
            falha = _primeira_falha(meu, dela, pratica, saiu, certo)
            if falha:
                if variacao:
                    falha = "Deu certo nestes dados, mas não com outros. Há algum valor escrito à mão que devia ser calculado?"
                return {**resposta, "frase": falha}
        finally:
            meu.close()
            dela.close()
    frase = ""
    pedido = pratica.get("usar", "")
    if pedido and pedido.upper() not in codigo.upper():
        frase = f"Este exercício é para treinar {pedido}: tente também desse jeito."
    return {**resposta, "certo": True, "frase": frase}


def _primeira_falha(meu, dela, pratica, saiu, certo):
    """Consulta: compara as linhas. Mudança no banco: faz as mesmas perguntas aos dois bancos."""
    for pergunta in pratica.get("confere", []):
        if _reacao(meu, pergunta["sql"]) != _reacao(dela, pergunta["sql"]):
            return pergunta["frase"]
    if "confere" in pratica:
        return None
    em_ordem = pratica.get("ordem", False)
    return None if len(saiu[0]) == len(certo[0]) and _iguais(saiu[1], certo[1], em_ordem) else _diferenca(saiu, certo, em_ordem)


def _reacao(con, sql):
    """O que o banco responde: as linhas ou "recusou". Serve para testar regras como NOT NULL e CHECK."""
    con.execute("SAVEPOINT teste")
    try:
        return _executar(con, sql)[1]
    except sqlite3.IntegrityError:
        return "recusou"
    except sqlite3.Error as erro:
        return "não funcionou: " + type(erro).__name__
    finally:
        con.execute("ROLLBACK TO teste")
        con.execute("RELEASE teste")


def consultar(sql):
    """Roda uma consulta das aulas no banco de treino e devolve (colunas, linhas)."""
    con = abrir_treino()
    try:
        return _executar(con, sql)
    finally:
        con.close()


def recusa(sql):
    """A mensagem de erro que o banco dá a um comando das aulas. Se ele aceitar, o texto da aula está errado."""
    try:
        consultar(sql)
    except sqlite3.Error as erro:
        return str(erro)
    raise ValueError(f"O banco aceitou, e a aula diz que não: {sql}")


def tabelas_do_treino():
    """O que aparece em "Tabelas do treino": nome, colunas e todas as linhas."""
    con = abrir_treino()
    try:
        nomes = [l[0] for l in con.execute("SELECT name FROM sqlite_master WHERE type = 'table' ORDER BY rowid")]
        return [(nome, *_executar(con, f"SELECT * FROM {nome}")) for nome in nomes]
    finally:
        con.close()


# ---------- Python ----------

ERROS_PYTHON = {
    "SyntaxError": "O Python não conseguiu ler esta linha. Confira parênteses, aspas e os dois-pontos no fim de if, for e def.",
    "IndentationError": "Os espaços no começo da linha não combinam com as linhas de cima.",
    "TabError": "A linha mistura tab com espaços. Use só espaços.",
    "NameError": "Você usou um nome que ainda não existe. Pode ser erro de digitação.",
    "UnboundLocalError": "A variável foi usada dentro da função antes de receber um valor.",
    "TypeError": "Dois tipos que não combinam, como somar texto com número. Se veio do input(), falta um int()?",
    "ValueError": "Um valor não pôde ser convertido. Vários números na mesma linha pedem split().",
    "IndexError": "Você pediu uma posição que não existe. O último índice é len(lista) - 1.",
    "KeyError": "Essa chave não está no dicionário. Use .get(chave, 0) ou confira antes com in.",
    "AttributeError": "Esse tipo de dado não tem esse método.",
    "ZeroDivisionError": "Houve uma divisão por zero.",
    "RecursionError": "A função chamou a si mesma vezes demais: o Python para perto de 1000. Falta o caso que encerra? Se a entrada é grande, use um laço ou uma pilha.",
    "EOFError": "O programa pediu mais linhas do que a entrada tem.",
    "ModuleNotFoundError": "Esse módulo não está instalado. Os exercícios usam só o que vem com o Python.",
    "MemoryError": "A resposta usou memória demais.",
    "RuntimeError": "O programa imprimiu demais. Há um print dentro de um laço que não termina?",
}


def corrigir_python(codigo, pratica):
    """Roda todos os testes e conta o primeiro que falhou."""
    if not codigo.strip():
        return {"certo": False, "frase": "Escreva o código antes de rodar."}
    testes, segundos = pratica["testes"], pratica.get("segundos", SEGUNDOS_PYTHON)
    pedido = {"modo": pratica["modo"], "nome": pratica.get("nome", ""), "codigo": codigo,
              "solucao": pratica["solucao"], "testes": testes,
              "folga": pratica.get("folga"), "juiz": pratica.get("juiz", "")}  # veja conferir(), em executor.py
    avisos = _rodar_a_parte(pedido, segundos)
    feitos = {a["teste"]: a for a in avisos if "teste" in a}
    passou = sum(a["passou"] for a in feitos.values())
    resposta = {"certo": passou == len(testes), "passou": passou, "total": len(testes)}
    if resposta["certo"]:
        return {**resposta, "frase": f"Passou nos {len(testes)} testes."}

    # O primeiro que falhou: ou deu resposta errada, ou deu erro, ou não terminou
    numero = next(i for i in range(1, len(testes) + 1) if not feitos.get(i, {}).get("passou"))
    falha, teste = feitos.get(numero), testes[numero - 1]
    if "gera" not in teste:
        resposta["caso"] = _mostrar_teste(teste, pratica, falha)
    if falha is None:
        demora = "com uma entrada grande" if "gera" in teste else f"no teste {numero}"
        frase = f"Passou de {segundos} segundos {demora} e foi parado."
        frase += (" A ideia pode estar certa, mas faz contas demais." if "gera" in teste
                  else " Algum laço não termina, ou dá voltas demais.")
    elif "erro" in falha:
        onde = f"Linha {falha['linha']}: " if falha.get("linha") else ""
        frase = onde + ERROS_PYTHON.get(falha["erro"], "O programa parou com um erro.")
        if falha["mensagem"].startswith("faltou criar"):
            frase = falha["mensagem"].capitalize() + ", com esse nome mesmo."
        resposta["original"] = f"{falha['erro']}: {falha['mensagem']}"
    elif "gera" in teste:
        frase = "Passou nos testes pequenos, mas errou em um grande."
    elif falha.get("saiu") is None:
        frase = "A função não devolveu nada. Falta um return?"
    else:
        frase = f"Passou em {passou} de {len(testes)} testes." if passou else "O primeiro teste já deu diferente."
    return {**resposta, "frase": frase}


def _mostrar_teste(teste, pratica, falha):
    """Entrada, esperado e o que saiu, prontos para a página."""
    programa = pratica["modo"] == "programa"
    caso = {"entrada": teste.get("entra", "") if programa else
            f"{pratica['nome']}({', '.join(repr(a) for a in teste['args'])})",
            "esperado": teste["sai"] if programa else repr(teste["sai"])}
    if falha and "erro" not in falha:
        caso["saiu"] = falha["saiu"] if programa else repr(falha["saiu"])
        caso["impresso"] = falha.get("impresso", "")
    return {nome: texto[:2000] for nome, texto in caso.items()}


def _programa_do_python():
    """Onde está o python. No PythonAnywhere quem abre o site é outro programa (o uWSGI), e sys.executable aponta para ele."""
    if "python" in Path(sys.executable or "").name.lower():
        return sys.executable
    return str(Path(sys.prefix) / "bin" / "python")


def _rodar_a_parte(pedido, segundos):
    """Chama o executor.py e devolve as linhas que ele escreveu, mesmo que tenha sido encerrado no meio.

    -I ignora configurações e pastas de fora, -B não deixa arquivos para trás.
    """
    with tempfile.TemporaryDirectory() as pasta:
        programa = subprocess.Popen(
            [_programa_do_python(), "-I", "-B", "-X", "utf8", str(PASTA / "executor.py")], cwd=pasta,
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
            creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0))
        try:
            saida, _ = programa.communicate(json.dumps(pedido).encode(), timeout=segundos)
        except subprocess.TimeoutExpired:
            programa.kill()
            saida, _ = programa.communicate()
    avisos = []
    for linha in saida.decode("utf-8", "replace").splitlines():
        try:
            avisos.append(json.loads(linha))
        except ValueError:
            pass  # linha cortada ao meio quando o tempo acabou
    return [a for a in avisos if isinstance(a, dict)]


def comeco(pratica):
    """O que já vem escrito no editor."""
    if pratica.get("inicio"):
        return pratica["inicio"].rstrip() + "\n"
    if pratica.get("modo") == "funcao":
        return (f"def {pratica['nome']}({pratica['parametros']}):\n"
                "    # Escreva aqui. Use return para devolver a resposta.\n    pass\n")
    return ""


def exemplo(pratica):
    """O primeiro teste, mostrado na página como exemplo."""
    return _mostrar_teste(pratica["testes"][0], pratica, None)


def corrigir(questao, codigo):
    """A porta de entrada: escolhe quem corrige pelo tipo da questão."""
    codigo = codigo.replace("\r\n", "\n")
    if len(codigo) > MAIOR_CODIGO:
        return {"certo": False, "frase": f"O código passa de {MAIOR_CODIGO // 1000} mil letras."}
    pratica = json.loads(questao["pratica"])
    return (corrigir_sql if questao["tipo"] == "sql" else corrigir_python)(codigo, pratica)
