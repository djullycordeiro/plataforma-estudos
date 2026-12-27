"""O widget do iPhone: a página que ensina a instalar e os dois endereços com que ele conversa.

O widget não usa a senha do site. Ele tem uma chave própria, que só lê a semana e marca tarefas, e que você
pode cancelar sem mexer na senha. seguranca.py confere a chave antes de chegar aqui.
"""
from pathlib import Path

from flask import Blueprint, abort, current_app, flash, jsonify, redirect, render_template, request, url_for

from .. import cronometro, datas, plano, relogio, senha
from ..banco import banco

tela = Blueprint("iphone", __name__, url_prefix="/iphone")
SCRIPT = Path(__file__).parent.parent / "iphone" / "estudos.js"


@tela.get("")
def ver(chave=None):
    """Os passos. "chave" só vem logo depois de criada: o site guarda o resumo dela, e não ela."""
    casa = current_app.config["ENDERECO"]
    return render_template("iphone.html", chave=chave, ligado=senha.tem_chave(banco()), casa=casa,
                           script=SCRIPT.read_text("utf-8").replace("ENDERECO", casa or request.host, 1))


@tela.post("/chave")
def criar_chave():
    return ver(senha.criar_chave(banco()))


@tela.post("/desligar")
def desligar():
    senha.apagar_chave(banco())
    flash({"texto": "A chave foi cancelada. O widget não lê mais as suas tarefas."})
    return redirect(url_for("iphone.ver"))


# ---------- o que o widget pede ----------

@tela.get("/semana")
def semana():
    """As tarefas da semana: primeiro as que faltam, em ordem de dia e hora, e depois as feitas, da última para a primeira."""
    hoje = relogio.hoje()
    segunda = datas.segunda_de(hoje)
    tarefas = [t for dia in plano.semana(banco(), hoje, segunda) for t in dia["tarefas"]]
    feitas = sorted((t for t in tarefas if t["situacao"] == "feita"), key=lambda t: t["feita_em"] or "", reverse=True)
    resposta = jsonify(
        semana=" ".join(datas.semana_de(segunda)),
        tarefas=[{"id": t["id"], "titulo": t["titulo"], "feita": t["situacao"] == "feita", "atrasada": t["atrasada"],
                  "prioridade": plano.PRIORIDADES[t["prioridade"]], "minutos": t["minutos"], "quando": _quando(t, hoje),
                  "agora_ha_pouco": (t["feita_em"] or "")[:10] == hoje.isoformat()}
                 for t in [t for t in tarefas if t not in feitas] + feitas])
    resposta.headers["Cache-Control"] = "no-store"
    return resposta


def _quando(t, hoje):
    dia = "hoje" if t["data"] == hoje else datas.DIAS_CURTOS[t["data"].weekday()].lower()
    return f"{dia} {t['hora']}" if t["hora"] else dia


@tela.post("/tarefas/<int:numero>")
def marcar(numero):
    """Marca ou desmarca. Não soma tempo de estudo: o widget não sabe quanto você estudou."""
    con, tarefa = banco(), plano.uma(banco(), relogio.hoje(), numero)
    pedido = request.get_json(silent=True)
    feita = pedido.get("feita") if isinstance(pedido, dict) else None
    if tarefa is None or tarefa["situacao"] == "cortada":
        return jsonify(erro="Esta tarefa não existe mais."), 404
    if not isinstance(feita, bool):
        abort(400)
    if feita != (tarefa["situacao"] == "feita"):
        aberta = cronometro.em_dia(con, relogio.agora())
        if feita and aberta and aberta["tarefa_id"] == numero:  # o cronômetro está nela: guarda o tempo e encerra
            cronometro.encerrar(con, aberta, relogio.agora(), terminou=True)
        elif feita:
            cronometro.marcar_feita(con, tarefa, 0, relogio.agora())
        else:
            cronometro.reabrir(con, tarefa, apagar_digitado=False)
    return jsonify(feita=feita)
