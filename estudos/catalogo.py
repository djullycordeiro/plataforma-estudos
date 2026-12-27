"""Cursos complementares: as recomendações e o que você marcou em cada uma.

As recomendações ficam em conteudo/cursos/cursos.json, um texto que dá para ler e corrigir.
No banco, a tabela "cursos" guarda só o que é seu: o que você salvou, está fazendo ou concluiu,
e os cursos que você mesmo acrescentou. Aqui as duas partes se juntam.
"""
import json
from functools import cache
from pathlib import Path

from . import datas, plano

ARQUIVO = Path(__file__).parent / "conteudo" / "cursos" / "cursos.json"
SITUACOES = {"salvo": "salvo", "fazendo": "fazendo", "concluido": "concluído"}
SEUS = "Seus outros cursos"  # a área dos que não estão no arquivo


@cache
def ler():
    """O arquivo inteiro, lido uma vez só. Cada curso ganha a área e o tamanho em poucas letras."""
    texto = ARQUIVO.read_text("utf-8").replace("US$ ", "US$\u00a0")  # espaço que não deixa o preço partir em duas linhas
    dados = json.loads(texto)
    for area in dados["areas"]:
        for curso in area["cursos"]:
            curso["area"] = area["nome"]
            curso["tamanho"] = curso.get("tamanho") or _tamanho(*curso["minutos"])
    return dados


def _tamanho(menos, mais):
    """240 e 240 viram '4 h'. 2520 e 5040 viram '42 a 84 h'."""
    return datas.horas(menos) if menos == mais else f"{menos // 60} a {mais // 60} h"


def recomendados():
    return [curso for area in ler()["areas"] for curso in area["cursos"]]


def todos(con):
    """Todos os cursos, com a sua marca: os recomendados, na ordem do arquivo, e depois os seus."""
    marcas = {linha["codigo"]: dict(linha) for linha in con.execute("SELECT * FROM cursos ORDER BY id")}
    lista = []
    for curso in recomendados():
        marca = marcas.pop(curso["codigo"], {})
        lista.append({**curso, "situacao": marca.get("situacao", ""), "marcado_em": marca.get("marcado_em")})
    # O que sobrou não está no arquivo: ou você acrescentou, ou a recomendação saiu de lá.
    return lista + [{**marca, "area": SEUS, "seu": True} for marca in marcas.values()]


def um(con, codigo):
    return next((curso for curso in todos(con) if curso["codigo"] == codigo), None)


def marcar(con, curso, situacao, hoje):
    """Guarda a situação escolhida. Escolher outra depois só troca a anterior."""
    with con:
        con.execute(
            "INSERT INTO cursos (codigo, nome, plataforma, link, situacao, marcado_em) VALUES (?, ?, ?, ?, ?, ?)"
            " ON CONFLICT (codigo) DO UPDATE SET situacao = excluded.situacao, marcado_em = excluded.marcado_em",
            (curso["codigo"], curso["nome"], curso["plataforma"], curso["link"], situacao, hoje.isoformat()))


def tirar(con, codigo):
    """Tira a sua marca. Um curso recomendado volta a ser só uma sugestão; um que você acrescentou some."""
    with con:
        con.execute("DELETE FROM cursos WHERE codigo = ?", (codigo,))


def acrescentar(con, dados, hoje):
    """Um curso que não está na lista. Devolve o código dele."""
    numero = con.execute("SELECT COALESCE(MAX(id), 0) + 1 FROM cursos").fetchone()[0]
    curso = {**dados, "codigo": f"meu-{numero}"}
    marcar(con, curso, dados["situacao"], hoje)
    return curso["codigo"]


def proximo(lista):
    """O curso do painel: um que você está fazendo, senão um salvo, senão a primeira sugestão ainda não marcada."""
    for situacao in ("fazendo", "salvo"):
        achado = next((c for c in lista if c["situacao"] == situacao), None)
        if achado:
            return achado
    por_codigo = {c["codigo"]: c for c in lista}
    return next(({**por_codigo[s["codigo"]], "motivo": s["motivo"]} for s in ler()["comece_por"]
                 if not por_codigo[s["codigo"]]["situacao"]), None)


def no_seu_ritmo(con, curso):
    """Quantas semanas o curso levaria se todas as horas que você informou fossem para ele.

    Devolve None quando o curso não diz as horas ou quando você ainda não informou as suas.
    """
    por_semana = con.execute("SELECT SUM(minutos) FROM disponibilidade WHERE modo = ?",
                             (plano.modo_atual(con),)).fetchone()[0]
    if not por_semana or not curso.get("minutos"):
        return None
    menos, mais = (-(-minutos // por_semana) for minutos in curso["minutos"])  # divide e arredonda para cima
    return {"por_semana": por_semana, "menos": menos, "mais": mais}
