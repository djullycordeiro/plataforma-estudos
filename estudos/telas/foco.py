"""Foco: a janela que acende enquanto o tempo passa.

As páginas daqui funcionam sem JavaScript. Com ele, foco.js pede a mesma página ao servidor e troca só o
miolo, para a janelinha flutuante não fechar quando o ciclo muda.
"""
from flask import Blueprint, flash, redirect, render_template, request, url_for

from .. import aulas, cronometro, plano, questoes, relogio
from ..banco import banco
from .tarefas import achar, frase_de_feita

tela = Blueprint("foco", __name__, url_prefix="/foco")


@tela.get("")
def ver():
    con, agora = banco(), relogio.agora()
    sessao = cronometro.em_dia(con, agora)
    if sessao is None:
        return redirect(url_for("hoje.inicio"))
    fase = cronometro.fase(con, sessao, agora)
    if fase["contados"] >= sessao["meta"]:
        return redirect(url_for("foco.fim"))
    tarefa = achar(sessao["tarefa_id"])
    conteudo = con.execute("SELECT * FROM conteudos WHERE id = ?", (tarefa["conteudo_id"],)).fetchone()
    return render_template("foco.html", sessao=sessao, fase=fase, tarefa=tarefa, pomodoro=cronometro.pomodoro(con),
                           aula=aulas.do_conteudo(conteudo), exercicios=len(questoes.do_conteudo(con, tarefa["conteudo_id"])))


@tela.get("/fim")
def fim():
    """A pergunta que separa sessão começada de tarefa concluída."""
    con, agora = banco(), relogio.agora()
    sessao = cronometro.em_dia(con, agora)
    if sessao is None:
        return redirect(url_for("hoje.inicio"))
    return render_template("foco_fim.html", sessao=sessao, contados=cronometro.contados(sessao, agora),
                           tarefa=achar(sessao["tarefa_id"]), pomodoro=cronometro.pomodoro(con))


@tela.post("/comecar/<int:numero>")
def comecar(numero):
    con, tarefa = banco(), achar(numero)
    if tarefa["falta"]:  # uma tarefa feita ou cortada não tem mais nada a fazer
        aberta = cronometro.aberta(con)
        if aberta and aberta["tarefa_id"] != numero:
            flash({"texto": f"Encerre {achar(aberta['tarefa_id'])['titulo']} antes de começar outra tarefa."})
        else:
            cronometro.comecar(con, tarefa, relogio.agora())
    return redirect(url_for("foco.ver"))


@tela.post("/pausar")
def pausar():
    con, agora = banco(), relogio.agora()
    sessao = cronometro.em_dia(con, agora)
    if sessao:
        cronometro.pausar(con, sessao, agora)
    # "Encerrar" também passa por aqui: o relógio para enquanto a pergunta espera
    return redirect(url_for("foco.fim" if request.form.get("depois") == "fim" else "foco.ver"))


@tela.post("/retomar")
def retomar():
    """Volta de uma pausa sua ou começa o próximo ciclo."""
    con, agora = banco(), relogio.agora()
    sessao = cronometro.em_dia(con, agora)
    if sessao:
        cronometro.retomar(con, sessao, agora)
    return redirect(url_for("foco.ver"))


@tela.post("/encerrar")
def encerrar():
    con, agora = banco(), relogio.agora()
    sessao = cronometro.em_dia(con, agora)
    if sessao is None:
        return redirect(url_for("hoje.inicio"))
    tarefa, terminou = achar(sessao["tarefa_id"]), request.form.get("terminou") == "sim"
    minutos = cronometro.encerrar(con, sessao, agora, terminou) // 60
    texto = frase_de_feita(tarefa, minutos) if terminou else (
        f"{minutos} min de {tarefa['titulo']} guardados. Continue quando puder.")
    link = url_for("trilhas.conteudo", numero=tarefa["conteudo_id"]) if terminou and tarefa["conteudo_id"] else None
    flash({"texto": texto, "link": link, "link_nome": "Marcar o conteúdo como dominado"})
    return redirect(url_for("hoje.inicio"))
