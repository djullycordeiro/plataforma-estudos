"""Montar a semana: escolher os assuntos, ver em que dia cada um cai e pôr tudo no plano de uma vez."""
from collections import Counter
from datetime import timedelta

from flask import Blueprint, flash, redirect, render_template, request, url_for

from .. import datas, formularios, plano, relogio, sugestoes
from ..banco import banco

tela = Blueprint("montar", __name__, url_prefix="/semana/montar")

QUANTOS = 6  # sugestões de reserva que aparecem direto, sem precisar abrir a lista da matéria


@tela.route("", methods=["GET", "POST"])
def ver(erros=None):
    """GET mostra a sugestão. POST refaz a prévia com o que você marcou, ou põe na semana."""
    con, agora = banco(), relogio.agora()
    hoje, nesta = agora.date(), datas.segunda_de(agora.date())
    pedida = datas.ler_dia(request.values.get("semana"))
    segunda = max(nesta, datas.segunda_de(pedida) if pedida else sugestoes.semana_sugerida(con, hoje))
    marcados = None
    if request.method == "POST" and not erros:
        marcados = {int(v) for v in request.form.getlist("assunto") if v.isdecimal()}

    entraram, sobraram, lote = sugestoes.distribuir(con, agora, segunda, marcados)
    if marcados and entraram and request.form.get("acao") == "por":
        con.commit()
        n = len(entraram)
        flash({"texto": f"{n} {'sessões entraram' if n > 1 else 'sessão entrou'} na semana.", "lote": lote})
        return redirect(url_for("semana.ver", dia=max(segunda, hoje)))
    dias = plano.semana(con, hoje, segunda)
    con.rollback()  # era só a prévia: as tarefas somem do banco (veja sugestoes.distribuir)

    escolhidos = {i["id"] for i in entraram}
    outros = [i for i in sugestoes.fila(con, hoje) if i["id"] not in escolhidos]
    nao_couberam = sobraram if marcados else []
    outros = [i for i in outros if i not in nao_couberam]
    por_origem = {}
    for i in outros[QUANTOS:]:
        por_origem.setdefault(i["origem"]["nome"], []).append(i)
    return render_template(
        "montar.html", dias=dias, lote=lote, hoje=hoje, segunda=segunda, nesta=nesta,
        proxima=nesta + timedelta(days=7),
        maior=max(150, *(plano.peso(d) for d in dias)),
        entraram=entraram, nao_couberam=nao_couberam, reserva=outros[:QUANTOS], por_origem=por_origem,
        divisao=Counter(i["origem"]["nome"] for i in entraram).most_common(), total=sum(i["minutos"] for i in entraram),
        falta_tempo=all(d["limite"] is None for d in dias), nao_informados=[d["dia"] for d in dias if d["limite"] is None],
        sem_conteudo=[o["nome"] for o in sugestoes.origens(con, hoje) if not o["conteudos"]],
        modo=plano.MODOS[plano.modo_atual(con)], campos=request.form if erros else {}, erros=erros or {},
    ), 400 if erros else 200


@tela.post("/horas")
def horas():
    """Guarda quanto tempo você tem em cada dia e volta para a sugestão, agora com os dias."""
    con, modo = banco(), plano.modo_atual(banco())
    dias, comecos, erros = formularios.ler_disponibilidade(request.form)
    if not erros and not any(dias):
        erros = {"dia0": "Escolha o tempo de pelo menos um dia."}
    if erros:
        return ver(erros)
    plano.guardar_disponibilidade(con, modo, dias, comecos)
    return redirect(url_for("montar.ver", semana=request.form.get("semana")))


@tela.post("/desfazer/<lote>")
def desfazer(lote):
    n = sugestoes.desfazer(banco(), lote)
    flash({"texto": f"{n} {'sessões saíram' if n > 1 else 'sessão saiu'} da semana." if n else "Não havia nada para desfazer."})
    return redirect(url_for("montar.ver"))
