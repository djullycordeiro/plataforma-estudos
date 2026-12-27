"""Semana: sete janelas com o plano, o que atrasou, o que trocar, o que mais estudar e a ordem do que cortar."""
from datetime import timedelta

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from .. import datas, plano, relogio, sugestoes
from ..banco import banco
from .tarefas import dia_cheio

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
    pendentes = [t for t in todas if t["falta"] and t["data"] >= hoje]
    vez = next((t for d in dias if d["hoje"] for t in d["tarefas"] if t["falta"]), None)
    sugerir = (not decidir and not trocas and len(pendentes) < POUCAS and request.args.get("painel") != "corte"
               and dias[-1]["dia"] >= hoje)  # em semana que já passou não há o que planejar
    aceita = {d["dia"] for d in dias if plano.aceita(con, hoje, d["dia"])}
    return render_template(
        "semana.html", dias=dias, hoje=hoje, vez=vez, decidir=decidir, atrasadas=atrasadas,
        titulo=_titulo(decidir or (atrasadas[0] if atrasadas else None), todas, segunda, hoje),
        escritos=[_escrito(d, hoje) for d in dias if d["tarefas"] or d["compromissos"] or d["dia"] in aceita],
        opcoes=plano.opcoes(con, agora, decidir) if decidir else [],
        corte=[(t, plano.motivo_do_corte(t, hoje)) for t in plano.ordem_de_corte(pendentes, hoje)],
        estudado=plano.estudado_entre(con, segunda, segunda + timedelta(days=6)),
        sugestoes=sugestoes.fila(con, hoje)[:3] if sugerir else [], trocas=trocas,
        escolhido=next(d for d in dias if d["dia"] == escolhido),
        maior=max(241, *(plano.peso(d) for d in dias)),
        feito=sum(t["minutos"] for t in todas if t["situacao"] == "feita"),
        planejado=sum(t["minutos"] for t in todas),
        anterior=segunda - timedelta(days=7), proxima=segunda + timedelta(days=7),
        aceita=aceita, seguinte=_seguinte(con, hoje, segunda),
        nesta=segunda == datas.segunda_de(hoje), modo=plano.MODOS[plano.modo_atual(con)],
    )


def _seguinte(con, hoje, segunda):
    """O dia em que cai a tarefa solta em "Próxima semana": o primeiro que a aceita. Em semana antiga, é hoje."""
    dias = [max(segunda + timedelta(days=7), hoje) + timedelta(days=i) for i in range(7)]
    return next((d for d in dias if plano.aceita(con, hoje, d)), None)


def _escrito(d, hoje):
    """Um dia da lista do celular: o recado ao lado do nome, e se ele vem fechado (já passou, nesta semana, e está todo feito)."""
    feitas = sum(t["situacao"] == "feita" for t in d["tarefas"])
    fechado = bool(datas.segunda_de(hoje) <= d["dia"] < hoje and d["tarefas"] and feitas == len(d["tarefas"]))
    if fechado:
        recado = f"{feitas} {'feita' if feitas == 1 else 'feitas'}"
    else:
        sem_estudo = any(c["sem_estudo"] for c in d["compromissos"])
        recado = datas.horas(d["total"]) if d["total"] else "sem estudo" if sem_estudo else "livre"
    return {**d, "recado": f"hoje, {recado}" if d["hoje"] else recado, "fechado": fechado}


def _titulo(atrasada, tarefas, segunda, hoje):
    """O título em duas partes e a cor da segunda: 'pede' é rosa choque, 'luz' é rosa-claro."""
    if segunda != datas.segunda_de(hoje):
        return (*datas.semana_de(segunda), "luz")
    if atrasada:
        recente = (hoje - atrasada["data"]).days < 7
        quando = datas.no_dia(atrasada["data"]) if recente else f"em {datas.curta(atrasada['data'])}"
        return f"Faltou {plano.nome_curto(atrasada)}", quando, "pede"
    aberta = next((t for t in tarefas if t["em_foco"] and t["data"] < hoje), None)
    if aberta:  # o cronômetro ficou aberto em uma tarefa de outro dia
        return plano.nome_curto(aberta), "em foco", "luz"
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


@tela.post("/mudar")
def mudar():
    """Recebe a tarefa que foi arrastada para outro dia (veja static/arrastar.js)."""
    con, agora = banco(), relogio.agora()
    numero = request.form.get("tarefa", type=int)
    t, dia = plano.uma(con, agora.date(), numero), datas.ler_dia(request.form.get("dia"))
    mudanca = plano.mudar_de_dia(con, agora, t, dia) if t else None
    if mudanca is None:
        abort(400, "Não dá para passar esta tarefa para esse dia. Volte para a semana e escolha outro.")
    hora = plano.uma(con, agora.date(), numero)["hora"]
    frase = f"{t['titulo']} ficou para {datas.completa(dia)}" + (f", às {hora}." if hora else ".")
    flash({"texto": frase + dia_cheio(con, dia), "desfazer": mudanca})
    return _de_volta()


def _de_volta():
    """A mesma semana de onde o formulário saiu."""
    return redirect(url_for("semana.ver", dia=datas.ler_dia(request.form.get("volta"))))


@tela.post("/desfazer/<int:numero>")
def desfazer(numero):
    if plano.desfazer(banco(), numero):
        flash({"texto": "Pronto, a tarefa voltou para onde estava."})
    return _de_volta()