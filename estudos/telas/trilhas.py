"""Trilhas: uma janela por etapa e um vidro por conteúdo. O que você domina acende."""
from itertools import groupby

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from .. import aulas, datas, formularios, plano, questoes, relogio
from ..banco import banco, gravar_referencias

tela = Blueprint("trilhas", __name__)

RESUMO = """
SELECT r.*, COUNT(c.id) AS total, COALESCE(SUM(c.situacao = 'dominado'), 0) AS dominados
  FROM trilhas r LEFT JOIN conteudos c ON c.trilha_id = r.id
 GROUP BY r.id ORDER BY r.prioridade, r.id
"""


@tela.get("/trilhas")
def lista():
    primeira = banco().execute("SELECT id FROM trilhas ORDER BY prioridade, id").fetchone()
    if primeira is None:
        abort(404)
    return redirect(url_for("trilhas.ver", numero=primeira["id"]))


@tela.get("/trilhas/<int:numero>")
def ver(numero):
    con = banco()
    todas = con.execute(RESUMO).fetchall()
    trilha = next((t for t in todas if t["id"] == numero), None)
    if trilha is None:
        abort(404)
    conteudos = con.execute("SELECT * FROM conteudos WHERE trilha_id = ? ORDER BY etapa, ordem", (numero,)).fetchall()
    # O conteúdo da vez: o que já foi começado ou, sem ele, o primeiro novo
    vez = next((c for c in conteudos if c["situacao"] == "estudando"), None)
    vez = vez or next((c for c in conteudos if c["situacao"] == "novo"), None)

    etapas = []
    for etapa, grupo in groupby(conteudos, key=lambda c: c["etapa"]):
        grupo = list(grupo)
        etapas.append({"numero": etapa, "nome": grupo[0]["etapa_nome"] or f"Etapa {etapa}", "conteudos": grupo,
                       "dominados": sum(c["situacao"] == "dominado" for c in grupo),
                       "minutos": sum(c["minutos"] for c in grupo)})
    escolhida = request.args.get("etapa", str(vez["etapa"]) if vez else "1")
    return render_template(
        "trilhas.html", trilha=trilha, todas=todas, etapas=etapas, vez=vez,
        escolhida=next((e for e in etapas if str(e["numero"]) == escolhida), etapas[0] if etapas else None),
        maior=max([241, *(e["minutos"] + 10 for e in etapas)]), planejada=_planejada(con, vez),
        estudado=plano.estudado(con, "trilha_id").get(numero), situacoes=formularios.SITUACOES)


def _planejada(con, conteudo):
    """A tarefa que já está no plano para este conteúdo, se houver."""
    if conteudo is None:
        return None
    achadas = plano.buscar(con, relogio.hoje(), "t.conteudo_id = :c AND t.situacao IN ('pendente', 'andamento')",
                           c=conteudo["id"])
    return achadas[0] if achadas else None


def _achar(numero):
    c = banco().execute("""
        SELECT c.*, COALESCE(r.nome, d.nome) AS dono, COALESCE(r.apelido, d.apelido) AS apelido, r.criterio
          FROM conteudos c
          LEFT JOIN trilhas r ON r.id = c.trilha_id
          LEFT JOIN disciplinas d ON d.id = c.disciplina_id
         WHERE c.id = ?""", (numero,)).fetchone()
    if c is None:
        abort(404)
    return c


def _casa(c):
    """A página de onde o conteúdo faz parte: a trilha ou a matéria."""
    if c["trilha_id"]:
        return url_for("trilhas.ver", numero=c["trilha_id"], etapa=c["etapa"])
    return url_for("materias.ver", numero=c["disciplina_id"])


@tela.get("/conteudos/<int:numero>")
def conteudo(numero):
    """A página de estudo de um assunto: a aula, quando já existe, e depois os exercícios dela."""
    con, c, hoje = banco(), _achar(numero), relogio.hoje()
    referencias = con.execute("SELECT * FROM referencias WHERE conteudo_id = ? ORDER BY ordem", (numero,)).fetchall()
    mapa = questoes.frequencia(con, c["disciplina_id"]) if c["disciplina_id"] else {}
    caiu = [(n, f) for n, parte in mapa.items() for f in parte["conteudos"] if f["id"] == numero]
    lista, aula = questoes.do_conteudo(con, numero), aulas.ler(c["aula"])
    agora, depois = questoes.para_refazer(lista, hoje)
    coluna = "trilha_id" if c["trilha_id"] else "disciplina_id"
    grupos = aulas.unidades(con, coluna, c[coluna], c["apelido"])
    em_ordem = [outro for g in grupos for outro in g["conteudos"]]
    onde = next(i for i, outro in enumerate(em_ordem) if outro["id"] == numero)
    return render_template(
        "conteudo.html", c=c, casa=_casa(c), secao="biblioteca", planejada=_planejada(con, c), referencias=referencias,
        caiu=caiu, questoes=lista, agora=agora, depois=depois, proxima=next(iter(questoes.fila(lista, hoje)), None),
        aula=aula, texto=aulas.pagina(con, aula, lambda n: url_for("trilhas.conteudo", numero=n)) if aula else "",
        unidade=next(g["nome"] for g in grupos if any(outro["id"] == numero for outro in g["conteudos"])),
        seguinte=em_ordem[onde + 1] if onde + 1 < len(em_ordem) else None,
        antes=con.execute("SELECT * FROM conteudos WHERE id = ?", (c["antes_id"],)).fetchone(),
        situacoes=formularios.SITUACOES, hoje=hoje, so_pratica=aulas.SO_PRATICA,
        tarefas=plano.buscar(con, hoje, "t.conteudo_id = :c AND t.situacao = 'feita'", c=numero))


@tela.post("/conteudos/<int:numero>/lida")
def lida(numero):
    """Terminei de ler. Marca o dia e, se o conteúdo era novo, ele passa a "estudando"."""
    con, c = banco(), _achar(numero)
    if aulas.ler(c["aula"]) is None:
        abort(400, "Este assunto ainda não tem aula.")
    with con:
        if request.form.get("desmarcar"):
            con.execute("UPDATE conteudos SET lida_em = NULL WHERE id = ?", (numero,))
        else:
            con.execute("UPDATE conteudos SET lida_em = ?, situacao = CASE situacao WHEN 'novo' THEN 'estudando'"
                        " ELSE situacao END WHERE id = ?", (relogio.hoje().isoformat(), numero))
    flash({"texto": f"{c['titulo']}: " + ("aula desmarcada." if request.form.get("desmarcar") else "aula lida.")})
    return redirect(url_for("trilhas.conteudo", numero=numero) + "#exercicios")


@tela.post("/conteudos/<int:numero>/situacao")
def situacao(numero):
    con, c = banco(), _achar(numero)
    nova = request.form.get("situacao")
    if nova not in formularios.SITUACOES:
        abort(400, "Situação desconhecida.")
    with con:
        con.execute("UPDATE conteudos SET situacao = ? WHERE id = ?", (nova, numero))
    flash({"texto": f"{c['titulo']}: {formularios.SITUACOES[nova]}."})
    return redirect(_casa(c))


@tela.route("/conteudos/<int:numero>/editar", methods=["GET", "POST"])
def editar(numero):
    con, c, erros = banco(), _achar(numero), {}
    campos = request.form
    if request.method == "GET":
        linhas = {"material": [], "exercicio": []}
        for r in con.execute("SELECT * FROM referencias WHERE conteudo_id = ? ORDER BY ordem", (numero,)):
            linhas[r["tipo"]].append(r["titulo"] + (f" | {r['link']}" if r["link"] else ""))
        campos = {**dict(c), **{tipo: "\n".join(itens) for tipo, itens in linhas.items()}}
    else:
        dados, material, exercicios, erros = formularios.ler_conteudo(request.form)
        if not erros:
            with con:
                con.execute("UPDATE conteudos SET titulo = :titulo, no_fim = :no_fim, minutos = :minutos"
                            " WHERE id = :id", {**dados, "id": numero})
                gravar_referencias(con, "conteudo_id", numero, "material", material)
                gravar_referencias(con, "conteudo_id", numero, "exercicio", exercicios)
            flash({"texto": f"Conteúdo atualizado: {dados['titulo']}."})
            return redirect(url_for("trilhas.conteudo", numero=numero))
    return render_template("conteudo_form.html", c=c, campos=campos, erros=erros), 400 if erros else 200


@tela.route("/conteudos/<int:numero>/remover", methods=["GET", "POST"])
def remover(numero):
    con, c = banco(), _achar(numero)
    if request.method == "POST":
        casa = _casa(c)
        with con:
            con.execute("DELETE FROM conteudos WHERE id = ?", (numero,))
        flash({"texto": f"Conteúdo removido: {c['titulo']}."})
        return redirect(casa)
    return render_template("confirmar.html", titulo="Remover conteúdo", botao="Remover",
                           frase=f"{c['titulo']} sai de {c['dono']} e não dá para desfazer."
                                 " As tarefas e as horas estudadas ficam.",
                           voltar=url_for("trilhas.conteudo", numero=numero))