"""Erros: onde você mais erra, que tipo de erro se repete, o que resolver agora e o que isso muda na semana."""
from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from .. import analise, datas, questoes, relogio, sugestoes
from ..banco import banco

tela = Blueprint("erros", __name__, url_prefix="/erros")

MOSTRAR = 6  # quantas linhas cada lista mostra
NAO_VALE = "Esta troca não vale mais. Volte para a tela dos erros e veja como ela ficou."


@tela.get("")
def ver():
    con, agora = banco(), relogio.agora()
    hoje = agora.date()
    piores = analise.onde_mais_erra(con)
    respondidas = questoes.buscar(con, "u.id IS NOT NULL AND COALESCE(d.situacao, '') <> 'arquivada'")
    para_hoje, depois = questoes.para_refazer(respondidas, hoje)
    # Se muitas voltam no mesmo dia, primeiro as da matéria com mais pontos, a mesma ordem do Montar a semana
    pontos = {(o["coluna"], o["id"]): o["pontos"] for o in sugestoes.origens(con, hoje)}
    para_hoje.sort(key=lambda q: -pontos["trilha_id" if q["trilha_id"] else "disciplina_id", q["trilha_id"] or q["disciplina_id"]])
    return render_template(
        "erros.html", geral=analise.geral(con, hoje), piores=piores[:MOSTRAR], para_hoje=para_hoje, depois=depois,
        resolver=(para_hoje + _novas(con, piores))[:MOSTRAR], mostrar=MOSTRAR, fazer=analise.O_QUE_FAZER,
        mudancas=sugestoes.mudancas(con, hoje)[:MOSTRAR], trocas=sugestoes.trocas(con, agora),
        ultimas=analise.ULTIMAS, poucas=analise.POUCAS, semanas=analise.SEMANAS, placar=analise.placar,
        volta=questoes.VOLTA, confirmar=questoes.CONFIRMAR, parte=analise.PARTE_DA_AULA)


def _novas(con, piores):
    """De cada um dos três assuntos em que você mais erra, as duas próximas questões que você nunca viu."""
    achadas = {}
    for c in piores[:3]:
        novas = [q for q in questoes.do_conteudo(con, c["id"]) if q["estado"] == "nova" and q["id"] not in achadas]
        achadas |= {q["id"]: q for q in novas[:2]}
    return list(achadas.values())


@tela.post("/trocar/<int:numero>")
def trocar(numero):
    """Troca o assunto de uma sessão já marcada. Só acontece quando você aperta o botão."""
    entra = request.form.get("entra", "")
    feito = sugestoes.trocar(banco(), relogio.agora(), numero, int(entra)) if entra.isdecimal() else None
    if feito is None:
        abort(400, NAO_VALE)
    troca, desfazer = feito
    flash({"texto": f"{datas.completa(troca['dia']).capitalize()}: saiu {troca['tarefa']['titulo']} e entrou"
                    f" {troca['entra']['titulo']}.", "desfazer": desfazer})
    return redirect(url_for("semana.ver", dia=troca["dia"]))


@tela.post("/deixar/<int:numero>")
def deixar(numero):
    """Você preferiu a sessão como estava: o site não sugere de novo trocar a mesma."""
    ficou = sugestoes.deixar(banco(), relogio.agora(), numero)
    if ficou is None:
        abort(400, NAO_VALE)
    flash({"texto": f"{datas.completa(ficou['dia']).capitalize()}: {ficou['tarefa']['titulo']} continua."})
    return redirect(url_for("semana.ver", dia=ficou["dia"]))
