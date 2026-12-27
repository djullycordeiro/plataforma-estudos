"""Cursos: as recomendações por área, com o que você salvou, está fazendo e já concluiu."""
from collections import Counter
from itertools import groupby

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from .. import catalogo, datas, formularios, relogio
from ..banco import banco

tela = Blueprint("cursos", __name__, url_prefix="/cursos")

ABAS = {"": "Todos", "salvo": "Salvos", "fazendo": "Fazendo", "concluido": "Concluídos"}


def _achar(codigo):
    curso = catalogo.um(banco(), codigo)
    if curso is None:
        abort(404)
    return curso


@tela.get("")
def lista():
    todos, aba = catalogo.todos(banco()), request.args.get("ver", "")
    aba = aba if aba in ABAS else ""
    contagem = Counter(c["situacao"] for c in todos)
    contagem[""] = len(todos)  # a aba "Todos"
    mostrar = [c for c in todos if not aba or c["situacao"] == aba]
    return render_template(
        "cursos.html", abas=ABAS, aba=aba, contagem=contagem, titulo=_titulo(contagem),
        grupos=[(area, list(da_area)) for area, da_area in groupby(mostrar, key=lambda c: c["area"])],
        vez=catalogo.proximo(todos), situacoes=catalogo.SITUACOES, arquivo=catalogo.ler(),
        conferido=datas.ler_dia(catalogo.ler()["conferido_em"]))


def _titulo(contagem):
    """O que o título grande diz: o que você está fazendo ou, sem nada em curso, quantos já terminou."""
    fazendo, prontos = contagem["fazendo"], contagem["concluido"]
    if fazendo:
        return f"{fazendo} curso{'s' if fazendo > 1 else ''}", "em andamento"
    if prontos:
        return f"{prontos} curso{'s' if prontos > 1 else ''}", f"concluído{'s' if prontos > 1 else ''}"
    return "Cursos", "complementares"


@tela.route("/novo", methods=["GET", "POST"])
def novo():
    """Um curso que não está na lista, para salvar ou para registrar que já fez."""
    campos, erros = {"situacao": "concluido"}, {}
    if request.method == "POST":
        campos = request.form
        dados, erros = formularios.ler_curso(request.form)
        if not erros:
            codigo = catalogo.acrescentar(banco(), dados, relogio.hoje())
            flash({"texto": f"{dados['nome']} entrou nos seus cursos."})
            return redirect(url_for("cursos.ver", codigo=codigo))
    return render_template("curso_form.html", campos=campos, erros=erros), 400 if erros else 200


@tela.get("/<codigo>")
def ver(codigo):
    con, curso = banco(), _achar(codigo)
    antes = [catalogo.um(con, c) for c in curso.get("depois_de", [])]
    return render_template(
        "curso.html", c=curso, situacoes=catalogo.SITUACOES, ritmo=catalogo.no_seu_ritmo(con, curso),
        antes=[a for a in antes if a["situacao"] != "concluido"],
        conferido=None if curso.get("seu") else datas.ler_dia(curso.get("conferido_em") or catalogo.ler()["conferido_em"]))


@tela.post("/<codigo>/situacao")
def situacao(codigo):
    con, curso, nova = banco(), _achar(codigo), request.form.get("situacao")
    if nova == "nenhuma" and not curso.get("seu"):
        catalogo.tirar(con, codigo)
        flash({"texto": f"{curso['nome']} saiu da sua lista. A recomendação continua aqui."})
    elif nova in catalogo.SITUACOES:
        catalogo.marcar(con, curso, nova, relogio.hoje())
        flash({"texto": f"{curso['nome']}: {catalogo.SITUACOES[nova]}."})
    else:
        abort(400, "Situação desconhecida.")
    return redirect(url_for("cursos.ver", codigo=codigo))


@tela.route("/<codigo>/remover", methods=["GET", "POST"])
def remover(codigo):
    """Só para os cursos que você acrescentou. Os recomendados ficam no arquivo."""
    curso = _achar(codigo)
    if not curso.get("seu"):
        abort(404)
    if request.method == "POST":
        catalogo.tirar(banco(), codigo)
        flash({"texto": f"Curso removido: {curso['nome']}."})
        return redirect(url_for("cursos.lista"))
    return render_template("confirmar.html", titulo="Remover curso", botao="Remover",
                           frase=f"“{curso['nome']}” sai dos seus cursos e não dá para desfazer.",
                           voltar=url_for("cursos.ver", codigo=codigo))
