"""A porta do site quando ele está na internet: criar a senha, entrar e sair."""
import re

from flask import Blueprint, current_app, flash, redirect, render_template, request, session, url_for

from .. import relogio, senha
from ..banco import banco
from ..seguranca import de_onde

tela = Blueprint("entrada", __name__)
DAQUI = re.compile(r"/(?![/\\])[\w\-./?=&%+]*")  # um endereço deste site, e nunca "//outro-site.com"


@tela.get("/entrar")
def entrar(erros=None):
    con = banco()
    if not current_app.config["ENDERECO"] or senha.entrou(con):  # neste PC não há senha
        return redirect(url_for("hoje.inicio"))
    return render_template("entrar.html", primeira=not senha.criada(con), erros=erros or {},
                           volta=request.values.get("volta", "")), 400 if erros else 200


@tela.post("/entrar")
def conferir():
    con, agora, de = banco(), relogio.agora(), de_onde()
    if not current_app.config["ENDERECO"]:
        return redirect(url_for("hoje.inicio"))
    primeira = not senha.criada(con)
    campo = "acesso" if primeira else "senha"
    if senha.barrado(con, de, agora):
        return entrar({campo: f"Foram muitos erros seguidos. Espere {senha.MINUTOS} minutos e tente de novo."})
    digitada = request.form.get("senha", "")
    if not (senha.codigo_certo(request.form.get("acesso", "")) if primeira else senha.confere(con, digitada)):
        senha.anotar_erro(con, de, agora)
        return entrar({campo: "O código não é este." if primeira else "A senha não é esta."})
    if primeira:
        if problema := senha.problema(digitada, request.form.get("repetida", "")):
            return entrar({"senha": problema})
        senha.guardar(con, digitada)
    senha.abrir_porta(con)
    volta = request.form.get("volta", "")
    return redirect(volta if DAQUI.fullmatch(volta) else url_for("hoje.inicio"))


@tela.post("/sair")
def sair():
    session.clear()
    return redirect(url_for("entrada.entrar"))
