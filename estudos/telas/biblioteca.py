"""Biblioteca: as aulas de cada matéria e trilha, por unidade, e a busca em todas elas."""
from flask import Blueprint, redirect, render_template, request, url_for

from .. import aulas, questoes, relogio, sugestoes
from ..banco import banco

tela = Blueprint("biblioteca", __name__, url_prefix="/biblioteca")


def _donos(con):
    """As trilhas e as matérias ativas, com quantos assuntos, quantas aulas prontas e quantas já lidas."""
    return con.execute("""
        SELECT COALESCE('t' || r.id, 'd' || d.id) AS chave, COALESCE(r.nome, d.nome) AS nome,
               COALESCE(r.apelido, d.apelido) AS apelido, d.id AS disciplina, r.id AS trilha, COUNT(*) AS total,
               SUM(c.aula <> '') AS prontas, SUM(c.lida_em IS NOT NULL) AS lidas
          FROM conteudos c
          LEFT JOIN disciplinas d ON d.id = c.disciplina_id
          LEFT JOIN trilhas r ON r.id = c.trilha_id
         WHERE COALESCE(d.situacao, '') <> 'arquivada'
         GROUP BY 1 ORDER BY r.id IS NULL, r.prioridade, d.nome""").fetchall()


@tela.get("")
def lista():
    con, hoje, busca = banco(), relogio.hoje(), request.args.get("busca", "").strip()[:60]
    donos = _donos(con)
    if not donos:
        return redirect(url_for("materias.lista"))
    dono = next((d for d in donos if d["chave"] == request.args.get("de")), None)
    vez = _da_vez(con, dono, hoje)
    dono = dono or next((d for d in donos if vez and d["chave"] == vez["chave"]), donos[0])
    coluna = "trilha_id" if dono["trilha"] else "disciplina_id"
    grupos = aulas.unidades(con, coluna, dono[coluna.removesuffix("_id")], dono["apelido"])
    mapa = questoes.frequencia(con, dono["disciplina"]) if dono["disciplina"] else {}
    caiu = {c["id"]: c for avaliacao in sorted(mapa, reverse=True) for c in mapa[avaliacao]["conteudos"]}
    return render_template(
        "biblioteca.html", donos=donos, dono=dono, grupos=grupos, caiu=caiu, contagem=questoes.resumo(con), vez=vez,
        prontas={c["id"]: aulas.ler(c["aula"]) for g in grupos for c in g["conteudos"]}, so_pratica=aulas.SO_PRATICA,
        busca=busca, achados=aulas.procurar(con, busca)[:40] if busca else [], total=sum(d["prontas"] for d in donos))


def _da_vez(con, dono, hoje):
    """A próxima aula para ler: a do assunto que vale mais agora, entre as prontas que você ainda não leu.

    A ordem é a mesma de "Montar a semana": data chegando, chance de cair e o que você erra (veja sugestoes.py).
    """
    medidas = sugestoes.medir(con)
    for origem in sugestoes.origens(con, hoje, medidas):
        chave = ("t" if origem["coluna"] == "trilha_id" else "d") + str(origem["id"])
        if dono and dono["chave"] != chave:
            continue
        for item in sugestoes.em_ordem(con, origem, hoje, medidas):
            c = con.execute("SELECT * FROM conteudos WHERE id = ?", (item["id"],)).fetchone()
            if not c["lida_em"] and aulas.do_conteudo(c):
                return {"conteudo": c, "aula": aulas.ler(c["aula"]), "motivo": item["motivo"], "chave": chave,
                        "dono": origem["nome"]}
    return None
