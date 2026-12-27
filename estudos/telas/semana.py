"""Semana: sete janelas com o plano, o que atrasou, o que trocar, o que mais estudar e a ordem do que cortar."""
from datetime import timedelta

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from .. import datas, plano, relogio, sugestoes
from ..banco import banco

tela = Blueprint("semana", __name__, url_prefix="/semana")

POUCAS = 3  # com menos tarefas do que isto pela frente, o painel mostra o que estudar, e não o que cortar


@tela.get("")
def ver():
    con, agora = banco(), relogio.agora()
    hoje = agora.date()
    escolhido = datas.ler_dia(request.args.get("dia")) or hoje
    segunda = datas.segunda_de(escolhido)
    dias = plano.semana(con, hoje, segunda)
    atrasadas = plano.atrasadas(con, hoje) if segunda == datas.segunda_de(hoje) else []

    # Qual tarefa atrasada está no painel: a que foi clicada ou a mais importante
    decidir = next((t for t in atrasadas if str(t["id"]) == request.args.get("tarefa")), None)
    decidir = decidir or (atrasadas[0] if atrasadas and request.args.get("painel") != "corte" else None)

    # Uma decisão por vez: a troca que os erros sugerem espera o que atrasou ser resolvido
    trocas = [] if decidir or request.args.get("painel") == "corte" else sugestoes.trocas(con, agora)
    trocas = [x for x in trocas if segunda <= x["dia"] <= dias[-1]["dia"]]

    todas = [t for d in dias for t in d["tarefas"]]
    pendentes = [t for t in todas if t["falta"] and not t["atrasada"]]
    vez = next((t for d in dias if d["hoje"] for t in d["tarefas"] if t["falta"]), None)
    sugerir = (not decidir and not trocas and len(pendentes) < POUCAS and request.args.get("painel") != "corte"
               and dias[-1]["dia"] >= hoje)  # em semana que já passou não há o que planejar
    return render_template(
        "semana.html", dias=dias, hoje=hoje, vez=vez, decidir=decidir, atrasadas=atrasadas,
        titulo=_titulo(decidir or (atrasadas[0] if atrasadas else None), todas, segunda, hoje),
        opcoes=plano.opcoes(con, agora, decidir) if decidir else [],
        corte=[(t, plano.motivo_do_corte(t, hoje)) for t in plano.ordem_de_corte(pendentes, hoje)],
        estudado=plano.estudado_entre(con, segunda, segunda + timedelta(days=6)),
        sugestoes=sugestoes.fila(con, hoje)[:3] if sugerir else [], trocas=trocas,
        escolhido=next(d for d in dias if d["dia"] == escolhido),
        maior=max(241, *(plano.peso(d) for d in dias)),
        feito=sum(t["minutos"] for t in todas if t["situacao"] == "feita"),
        planejado=sum(t["minutos"] for t in todas),
        anterior=segunda - timedelta(days=7), proxima=segunda + timedelta(days=7),
        nesta=segunda == datas.segunda_de(hoje), modo=plano.MODOS[plano.modo_atual(con)],
    )


def _titulo(atrasada, tarefas, segunda, hoje):
    """O título em duas partes e a cor da segunda: 'pede' é rosa choque, 'luz' é rosa-claro."""
    if segunda != datas.segunda_de(hoje):
        return (*datas.semana_de(segunda), "luz")
    if atrasada:
        recente = (hoje - atrasada["data"]).days < 7
        quando = datas.no_dia(atrasada["data"]) if recente else f"em {datas.curta(atrasada['data'])}"
        return f"Faltou {plano.nome_curto(atrasada)}", quando, "pede"
    return ("Semana", "em dia", "luz") if tarefas else ("Semana", "livre", "luz")


@tela.post("/decidir/<int:numero>")
def decidir(numero):
    con, agora = banco(), relogio.agora()
    t = next((t for t in plano.atrasadas(con, agora.date()) if t["id"] == numero), None)
    mudanca = plano.decidir(con, agora, t, request.form.get("acao")) if t else None
    if mudanca is None:
        abort(400, "Esta opção não vale mais. Volte para a semana e escolha de novo.")
    depois = plano.uma(con, agora.date(), numero)
    if depois["situacao"] == "cortada":
        frase = f"{t['titulo']} saiu do plano."
    else:
        hora = f", às {depois['hora']}" if depois["hora"] else ""
        frase = f"{t['titulo']} ficou para {datas.completa(depois['data'])}{hora}, com {datas.horas(depois['falta'])}."
    flash({"texto": frase, "desfazer": mudanca})
    return redirect(url_for("semana.ver"))


@tela.post("/desfazer/<int:numero>")
def desfazer(numero):
    if plano.desfazer(banco(), numero):
        flash({"texto": "Pronto, a tarefa voltou para onde estava."})
    return redirect(url_for("semana.ver"))