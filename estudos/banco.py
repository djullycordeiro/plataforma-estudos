"""O banco de dados: um arquivo só, do SQLite.

- banco() entrega a conexão desta visita.
- preparar() cria o arquivo na primeira vez e aplica as migrações que faltam.
- copiar_se_preciso() guarda uma cópia por dia, para nunca perder o progresso.
"""
import json
import sqlite3
import tempfile
import tomllib
import zipfile
from functools import cache
from pathlib import Path

from flask import current_app, g

from . import aulas, fontes

PASTA = Path(__file__).parent
COPIAS = 14  # quantas cópias diárias ficam guardadas


def conectar(arquivo):
    con = sqlite3.connect(arquivo)
    con.row_factory = sqlite3.Row             # permite linha["titulo"] em vez de linha[1]
    con.execute("PRAGMA foreign_keys = ON")   # o SQLite só confere os _id se a gente pedir
    return con


def banco():
    """Abre uma conexão por visita e usa a mesma até a página terminar."""
    if "banco" not in g:
        g.banco = conectar(current_app.config["BANCO"])
    return g.banco


def fechar(_erro=None):
    con = g.pop("banco", None)
    if con is not None:
        con.close()


def preparar(arquivo):
    """Aplica, em ordem, as migrações que este banco ainda não tem."""
    Path(arquivo).parent.mkdir(parents=True, exist_ok=True)
    con = conectar(arquivo)
    try:
        feitas = con.execute("PRAGMA user_version").fetchone()[0]
        for sql in sorted((PASTA / "migracoes").glob("*.sql")):
            numero = int(sql.name[:3])
            if numero > feitas:
                # tudo ou nada: se uma linha falhar, a migração inteira é desfeita
                con.executescript(
                    f"BEGIN;\n{sql.read_text('utf-8')}\nPRAGMA user_version = {numero};\nCOMMIT;")
        carregar_trilhas(con)
        carregar_exercicios(con)
        aulas.ligar(con)
    finally:
        con.close()


def carregar_trilhas(con):
    """Cadastra as trilhas da pasta conteudo que ainda não existem. Nunca mexe nas que já estão lá."""
    for arquivo in sorted((PASTA / "conteudo").glob("*.json")):
        t = json.loads(arquivo.read_text("utf-8"))
        if con.execute("SELECT 1 FROM trilhas WHERE nome = ?", (t["nome"],)).fetchone():
            continue
        with con:  # "with con" salva tudo no fim, ou desfaz tudo se der erro
            serve = [int(o in t["serve_para"]) for o in ("faculdade", "estagio", "mfp")]
            trilha = con.execute(
                "INSERT INTO trilhas (nome, apelido, prioridade, objetivo, motivo, requisitos, criterio,"
                " faculdade, estagio, mfp) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (t["nome"], t["apelido"], t["prioridade"], t["objetivo"], t["motivo"],
                 t["requisitos"], t["criterio"], *serve)).lastrowid
            ordem = 0
            for numero, etapa in enumerate(t["etapas"], 1):
                for c in etapa["conteudos"]:
                    ordem += 1
                    conteudo = con.execute(
                        "INSERT INTO conteudos (trilha_id, etapa, etapa_nome, ordem, titulo, no_fim, minutos)"
                        " VALUES (?, ?, ?, ?, ?, ?, ?)",
                        (trilha, numero, etapa["nome"], ordem, c["titulo"], c["no_fim"],
                         c.get("minutos", 50))).lastrowid
                    gravar_referencias(con, "conteudo_id", conteudo, "material", c["material"])
                    gravar_referencias(con, "conteudo_id", conteudo, "exercicio", c["exercicios"])


@cache
def ler_exercicios():
    """Os exercícios de SQL e de Python, lidos dos arquivos .toml uma vez só."""
    arquivos = [tomllib.loads(arquivo.read_text("utf-8"))
                for arquivo in sorted((PASTA / "conteudo" / "exercicios").glob("*.toml"))]
    for arquivo in arquivos:
        for e in arquivo["exercicio"]:
            if arquivo.get("fonte") and e["modo"] == "programa":
                e.setdefault("folga", 0)  # confere palavra por palavra, como o Codeforces (veja executor.py)
    return arquivos


def carregar_exercicios(con):
    """Deixa os exercícios do banco iguais aos dos arquivos. As suas tentativas não são tocadas.

    Quem manda nestes exercícios é o arquivo: mudou lá, muda aqui quando o site abre de novo.
    O codigo diz qual é qual, então um exercício que já existe é atualizado, e não repetido.
    """
    # O que já tem coluna própria. O resto vai para "pratica"
    sem_lugar = {"codigo", "conteudo", "nivel", "titulo", "enunciado", "dicas",
                 "contest", "letra", "resolveram", "nota", "numero", "endereco"}
    with con:
        for arquivo in ler_exercicios():
            trilha = con.execute("SELECT id FROM trilhas WHERE nome = ?", (arquivo["trilha"],)).fetchone()
            if trilha is None:
                continue
            for e in arquivo["exercicio"]:
                pratica = {nome: valor.strip("\n") if isinstance(valor, str) else valor
                           for nome, valor in e.items() if nome not in sem_lugar}
                dados = {"titulo": e["titulo"], "enunciado": e["enunciado"].strip(), "dicas": "\n".join(e["dicas"]),
                         "pratica": json.dumps(pratica, ensure_ascii=False), "nivel": e["nivel"],
                         "origem": "criado para este site"}
                if fonte := arquivo.get("fonte"):
                    dados |= {"fonte": fonte, **fontes.ficha(fonte, e, arquivo.get("provas"))}
                novo = con.execute("SELECT 1 FROM questoes WHERE codigo = ?", (e["codigo"],)).fetchone() is None
                con.execute(
                    f"INSERT INTO questoes (codigo, tipo, trilha_id, {', '.join(dados)})"
                    f" VALUES (:codigo, :tipo, :trilha, {', '.join(f':{c}' for c in dados)})"
                    f" ON CONFLICT (codigo) DO UPDATE SET {', '.join(f'{c} = excluded.{c}' for c in dados)}",
                    {**dados, "codigo": e["codigo"], "tipo": arquivo["tipo"], "trilha": trilha["id"]})
                if novo:
                    con.execute("INSERT INTO questao_conteudos (questao_id, conteudo_id)"
                                " SELECT q.id, c.id FROM questoes q JOIN conteudos c ON c.trilha_id = q.trilha_id"
                                " WHERE q.codigo = ? AND c.titulo = ?", (e["codigo"], e["conteudo"]))


def gravar_referencias(con, coluna, dono, tipo, linhas):
    """Troca a lista de materiais ou exercícios. Cada linha é 'título' ou 'título | link'."""
    assert coluna in ("conteudo_id", "disciplina_id")
    con.execute(f"DELETE FROM referencias WHERE {coluna} = ? AND tipo = ?", (dono, tipo))
    for ordem, linha in enumerate(linhas, 1):
        titulo, _, link = (parte.strip() for parte in linha.partition("|"))
        con.execute(f"INSERT INTO referencias ({coluna}, tipo, titulo, link, ordem) VALUES (?, ?, ?, ?, ?)",
                    (dono, tipo, titulo, link, ordem))


def _copiar(arquivo, destino):
    """Cópia feita pelo próprio SQLite, que sai inteira mesmo com o site em uso."""
    origem, copia = sqlite3.connect(arquivo), sqlite3.connect(destino)
    try:
        origem.backup(copia)
    finally:
        origem.close()
        copia.close()


def empacotar(arquivo):
    """Um .zip com o banco e as imagens das provas, para baixar. Para usar de novo, basta abrir dentro da pasta dados."""
    arquivo = Path(arquivo)
    pacote = tempfile.TemporaryFile()
    with tempfile.TemporaryDirectory() as pasta, zipfile.ZipFile(pacote, "w", zipfile.ZIP_DEFLATED) as zip:
        copia = Path(pasta) / "estudos.db"
        _copiar(arquivo, copia)
        con = sqlite3.connect(copia)
        with con:  # o que abre a porta do site não sai daqui
            con.execute("DELETE FROM ajustes WHERE chave IN ('senha', 'chave_do_iphone')")
            con.execute("DELETE FROM senhas_erradas")
        con.close()
        zip.write(copia, "estudos.db")
        for imagem in sorted((arquivo.parent / "questoes").rglob("*")):
            if imagem.is_file():
                zip.write(imagem, imagem.relative_to(arquivo.parent))
    pacote.seek(0)
    return pacote


def copiar_se_preciso(arquivo, hoje):
    """Guarda a cópia do dia em dados/copias e apaga as que passaram de 14 dias de uso."""
    arquivo = Path(arquivo)
    pasta = arquivo.parent / "copias"
    destino = pasta / f"{arquivo.stem}-{hoje.isoformat()}.db"
    if destino.exists():
        return
    pasta.mkdir(exist_ok=True)
    _copiar(arquivo, destino)
    for velha in sorted(pasta.glob(f"{arquivo.stem}-*.db"))[:-COPIAS]:
        velha.unlink()