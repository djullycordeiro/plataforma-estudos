"""Ajustes: o que vale para o site inteiro, e não para uma tarefa ou matéria."""
from flask import Blueprint, abort, current_app, flash, redirect, render_template, request, send_file, url_for

from .. import banco as arquivos, cronometro, fontes, formularios, relogio, senha
from ..banco import banco
from ..seguranca import de_onde

tela = Blueprint("ajustes", __name__, url_prefix="/ajustes")


@tela.get("")
def ver(erros=None, digitado=None):
    """Com erros, mostra de novo o que foi digitado no formulário que falhou."""
    con = banco()
    campos = cronometro.pomodoro(con) | {"usuario": fontes.usuario(con)}
    return render_template("ajustes.html", erros=erros or {}, campos=campos | dict(digitado or {}),
                           ligado=senha.tem_chave(con)), 400 if erros else 200


@tela.post("/foco")
def foco():
    """A duração do foco e das pausas. Vale do próximo ciclo em diante."""
    f = formularios.Leitor(request.form)
    valores = {nome: f.inteiro(nome, *cronometro.LIMITES[nome], padrao=cronometro.PADRAO[nome]) for nome in cronometro.LIMITES}
    valores |= {nome: request.form.get(nome) == "1" for nome in ("ligado", "som", "avisos")}
    if f.erros:
        return ver(f.erros, request.form)
    cronometro.guardar_pomodoro(banco(), valores)
    flash({"texto": f"Guardado: {valores['foco']} min de foco e {valores['pausa']} de pausa." if valores["ligado"]
                    else "Guardado: a sessão vai inteira, sem pausa."})
    return redirect(url_for("ajustes.ver"))


@tela.post("/codeforces")
def codeforces():
    """Guarda o seu usuário do Codeforces. Vazio desliga a busca dos envios."""
    nome = request.form.get("usuario", "").strip()
    if nome and not fontes.USUARIO.fullmatch(nome):
        return ver({"usuario": "Um usuário do Codeforces tem de 3 a 24 letras, números, ponto, traço ou _."}, request.form)
    fontes.guardar_usuario(banco(), nome)
    flash({"texto": f"O site vai buscar os envios de {nome} no Codeforces." if nome else "O site não busca mais os seus envios."})
    return redirect(url_for("exercicios.lista", ver="codeforces") if nome else url_for("ajustes.ver"))


@tela.post("/copia")
def copia():
    """Baixa o banco e as imagens das provas em um .zip, sem a senha e sem a chave do iPhone."""
    return send_file(arquivos.empacotar(current_app.config["BANCO"]), mimetype="application/zip", as_attachment=True,
                     download_name=f"estudos-{relogio.hoje().isoformat()}.zip")


@tela.post("/senha")
def trocar_senha():
    con, agora = banco(), relogio.agora()
    if not current_app.config["ENDERECO"]:
        abort(404)  # neste PC o site não tem senha
    if senha.barrado(con, de_onde(), agora):
        return ver({"atual": f"Foram muitos erros seguidos. Espere {senha.MINUTOS} minutos e tente de novo."})
    if not senha.confere(con, request.form.get("atual", "")):
        senha.anotar_erro(con, de_onde(), agora)
        return ver({"atual": "A senha não é esta."})
    nova = request.form.get("nova", "")
    if problema := senha.problema(nova, request.form.get("repetida", "")):
        return ver({"nova": problema})
    senha.guardar(con, nova)
    senha.abrir_porta(con)  # este aparelho continua dentro
    flash({"texto": "Senha trocada. Os outros aparelhos vão pedir a nova."})
    return redirect(url_for("ajustes.ver"))
