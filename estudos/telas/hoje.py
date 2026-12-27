"""Hoje: quanto falta, o que fazer agora e a rosácea com as sessões do dia."""
from datetime import timedelta

from flask import Blueprint, render_template

from .. import cronometro, datas, plano, relogio, sugestoes, vitral
from ..banco import banco

tela = Blueprint("hoje", __name__)


@tela.get("/")
def inicio():
    con, agora = banco(), relogio.agora()
    hoje = agora.date()
    tarefas = plano.do_dia(con, hoje, hoje)
    pendentes = [t for t in tarefas if t["situacao"] != "feita"]
    sessao = cronometro.aberta(con)

    # A vez é da tarefa com o cronômetro aberto. Sem ela, é da próxima pela hora.
    em_foco = next((t for t in pendentes if sessao and t["id"] == sessao["tarefa_id"]), None)
    vez = em_foco or (pendentes[0] if pendentes else None)
    if em_foco:
        em_foco["falta"] = max(1, em_foco["falta"] - cronometro.contados(sessao, agora) // 60)

    amanha = plano.do_dia(con, hoje, hoje + timedelta(days=1))
    return render_template(
        "hoje.html", tarefas=tarefas, vez=vez, em_foco=em_foco, hoje=hoje,
        falta=sum(t["falta"] for t in pendentes),
        feito=sum(t["minutos"] for t in tarefas if t["situacao"] == "feita"),
        feitas=len(tarefas) - len(pendentes),
        depois=_em_fila([t for t in pendentes if t is not vez]),
        amanha=_em_fila(amanha),
        rosacea=vitral.rosacea(tarefas, vez) if tarefas else None,
        atrasadas=plano.atrasadas(con, hoje),
        bloqueio=plano.motivo_sem_estudo(con, hoje), prova=plano.proxima_prova(con, hoje),
        sugestao=None if tarefas else next(iter(sugestoes.fila(con, hoje)), None),
        na_semana=sum(e["minutos"] for e in plano.estudado_entre(con, datas.segunda_de(hoje), hoje)),
    )


def _em_fila(tarefas, limite=3):
    """['Estatística às 14:00', 'Rever erros às 20:00']. As que passam do limite viram 'mais 2'."""
    nomes = [t["titulo"] + (f" às {t['hora']}" if t["hora"] else "") for t in tarefas]
    if len(nomes) > limite:
        nomes = nomes[:limite] + [f"mais {len(nomes) - limite}"]
    return nomes