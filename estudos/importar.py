"""Traz para o seu banco um pacote de questões de provas antigas.

    python -m estudos.importar CAMINHO_DA_PASTA

A pasta tem um questoes.json e os recortes das provas, em PNG. Os recortes vão para
dados/questoes, que fica só no seu computador: prova não é material para publicar.

Nada do que já existe é trocado ou apagado. Uma questão que já está no banco é pulada, e
as novas entram como "a conferir", até você olhar e aprovar.

Para montar um pacote seu, use como modelo estudos/conteudo/exemplo/questoes.json.
"""
import json
import shutil
import sys
from pathlib import Path

from . import aulas, banco, questoes


def importar(con, pasta, destino):
    """Devolve quantos conteúdos, provas e questões entraram e as matérias que não achou.

    "destino" é a pasta dos recortes. Um pacote só de texto não precisa dela.
    """
    pacote = json.loads((Path(pasta) / "questoes.json").read_text("utf-8"))
    conta = {"conteudos": 0, "provas": 0, "questoes": 0, "sem_materia": []}
    with con:  # tudo ou nada
        for m in pacote["materias"]:
            materia = con.execute("SELECT id FROM disciplinas WHERE apelido = ? AND situacao <> 'arquivada'",
                                  (m["apelido"],)).fetchone()
            if materia is None:
                conta["sem_materia"].append(m["apelido"])
                continue
            conteudos = _conteudos(con, materia["id"], m["conteudos"], conta)
            for prova in m["provas"]:
                _prova(con, materia["id"], prova, conteudos, Path(pasta), destino, conta)
        _repetidas(con, pacote)
    aulas.ligar(con)  # um conteúdo novo pode já ter aula escrita
    return conta


def _conteudos(con, materia, lista, conta):
    """Cadastra os conteúdos que faltam e devolve {título: id}."""
    achados = {c["titulo"]: c["id"] for c in con.execute("SELECT * FROM conteudos WHERE disciplina_id = ?", (materia,))}
    ordem = con.execute("SELECT COALESCE(MAX(ordem), 0) FROM conteudos WHERE disciplina_id = ?", (materia,)).fetchone()[0]
    novos = [c for c in lista if c["titulo"] not in achados]
    for c in novos:
        ordem += 1
        achados[c["titulo"]] = con.execute(
            "INSERT INTO conteudos (disciplina_id, ordem, titulo, no_fim) VALUES (?, ?, ?, ?)",
            (materia, ordem, c["titulo"], c.get("no_fim", ""))).lastrowid
    for c in novos:  # só depois de todos existirem dá para dizer quem vem antes de quem
        if c.get("antes"):
            con.execute("UPDATE conteudos SET antes_id = ? WHERE id = ?", (achados[c["antes"]], achados[c["titulo"]]))
    conta["conteudos"] += len(novos)
    return achados


def _prova(con, materia, prova, conteudos, pasta, destino, conta):
    chave = (materia, prova["avaliacao"], prova["nome"])
    achada = con.execute("SELECT id FROM provas WHERE disciplina_id = ? AND avaliacao = ? AND nome = ?", chave).fetchone()
    numero = achada["id"] if achada else con.execute(
        "INSERT INTO provas (disciplina_id, avaliacao, nome, conta) VALUES (?, ?, ?, ?)",
        (*chave, int(prova.get("conta", True)))).lastrowid
    conta["provas"] += achada is None
    for q in prova["questoes"]:
        if con.execute("SELECT 1 FROM questoes WHERE codigo = ?", (q["codigo"],)).fetchone():
            continue
        dados = {campo: str(q.get(campo) or "") for campo in (
            "codigo", "numero", "titulo", "enunciado", "imagem", "figura", "resposta", "resolucao",
            "imagem_resolucao", "aviso")}
        for campo in ("imagem", "figura", "imagem_resolucao"):
            if dados[campo]:
                if not questoes.NOME_DE_RECORTE.fullmatch(dados[campo]):
                    raise ValueError(f"nome de imagem inválido: {dados[campo]}")
                destino.mkdir(parents=True, exist_ok=True)
                shutil.copyfile(pasta / dados[campo], destino / dados[campo])
        colunas = ", ".join(dados)
        questao = con.execute(
            f"INSERT INTO questoes (disciplina_id, prova_id, conferida, {colunas})"
            f" VALUES (?, ?, 0, {', '.join('?' * len(dados))})", (materia, numero, *dados.values())).lastrowid
        questoes.ligar(con, questao, [conteudos[titulo] for titulo in q["conteudos"]])
        conta["questoes"] += 1


def _repetidas(con, pacote):
    """Liga a questão repetida à original. Só sinaliza: as duas continuam no banco."""
    for m in pacote["materias"]:
        for prova in m["provas"]:
            for q in prova["questoes"]:
                if q.get("igual_a"):
                    con.execute("UPDATE questoes SET igual_a = (SELECT id FROM questoes WHERE codigo = ?)"
                                " WHERE codigo = ? AND igual_a IS NULL", (q["igual_a"], q["codigo"]))


def main():
    if len(sys.argv) != 2 or not (Path(sys.argv[1]) / "questoes.json").exists():
        sys.exit("Use assim: python -m estudos.importar PASTA_COM_O_questoes.json")
    from . import criar_app
    arquivo = Path(criar_app().config["BANCO"])  # criar_app já aplica as migrações que faltam
    con = banco.conectar(arquivo)
    try:
        conta = importar(con, sys.argv[1], arquivo.parent / "questoes")
    finally:
        con.close()
    print(f"Entraram {conta['questoes']} questões, {conta['provas']} provas e {conta['conteudos']} conteúdos.")
    for apelido in conta["sem_materia"]:
        print(f"Não achei uma matéria com o apelido {apelido}. As questões dela ficaram de fora.")


if __name__ == "__main__":
    main()
