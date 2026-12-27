"""Matérias: o cadastro das disciplinas e há quanto tempo você não mexe em cada uma."""
from datetime import timedelta

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from .. import datas, formularios, plano, questoes, relogio
from ..banco import banco, gravar_referencias

tela = Blueprint("materias", __name__, url_prefix="/materias")

DIAS_DE_CONTATO = 14
SEM_CONTATO = 7  # a partir daqui o título avisa que a matéria está parada


def _achar(numero):
    d = banco().execute("SELECT * FROM disciplinas WHERE id = ?", (numero,)).fetchone()
    if d is None:
        abort(404)
    return d


@tela.get("")
def lista():
    con, hoje = banco(), relogio.hoje()
    contato, estudado = plano.contato(con, hoje, DIAS_DE_CONTATO), plano.estudado(con, "disciplina_id")
    dias = [hoje - timedelta(days=DIAS_DE_CONTATO - 1 - i) for i in range(DIAS_DE_CONTATO)]
    materias = []
    for d in con.execute("""
            SELECT d.*, COUNT(c.id) AS conteudos, COALESCE(SUM(c.situacao = 'dominado'), 0) AS dominados
              FROM disciplinas d LEFT JOIN conteudos c ON c.disciplina_id = d.id
             GROUP BY d.id ORDER BY d.situacao = 'prevista', d.nome"""):
        feito = estudado.get(d["id"], {"minutos": 0, "ultimo": None})
        materias.append({**dict(d), **feito, "parada": (hoje - feito["ultimo"]).days if feito["ultimo"] else None,
                         "dias": [(dia, contato.get(d["id"], {}).get(dia.isoformat(), 0)) for dia in dias]})
    ativas = [m for m in materias if m["situacao"] != "arquivada"]
    return render_template(
        "materias.html", ativas=ativas, arquivadas=[m for m in materias if m["situacao"] == "arquivada"],
        previstas=[m for m in ativas if m["situacao"] == "prevista"], titulo=_titulo(ativas), hoje=hoje, dias=dias,
        total=sum(m["minutos"] for m in ativas))


def _titulo(ativas):
    cursando = [m for m in ativas if m["situacao"] == "cursando"]
    paradas = [m for m in cursando if (m["parada"] or 0) >= SEM_CONTATO]
    if paradas:
        pior = max(paradas, key=lambda m: m["parada"])
        return f"{pior['parada']} dias", f"sem {pior['apelido']}", "pede"
    if cursando:
        return "Matérias", "em dia", "luz"
    n = len(ativas)
    if not n:
        return "Nenhuma", "matéria ainda", "luz"
    return f"{n} matéria" + ("s" if n > 1 else ""), "prevista" + ("s" if n > 1 else ""), "luz"


@tela.route("/nova", methods=["GET", "POST"])
def nova():
    con, erros = banco(), {}
    campos = request.form if request.method == "POST" else {"faculdade": 1, "situacao": "prevista"}
    if request.method == "POST":
        dados, materiais, erros = formularios.ler_disciplina(request.form)
        if not erros:
            colunas, marcas = ", ".join(dados), ", ".join(f":{c}" for c in dados)
            with con:
                numero = con.execute(f"INSERT INTO disciplinas ({colunas}) VALUES ({marcas})", dados).lastrowid
                gravar_referencias(con, "disciplina_id", numero, "material", materiais)
            flash({"texto": f"Matéria cadastrada: {dados['nome']}."})
            return redirect(url_for("materias.ver", numero=numero))
    return render_template("materia_form.html", campos=campos, erros=erros, nova=True), 400 if erros else 200


@tela.get("/<int:numero>")
def ver(numero):
    con, hoje, d = banco(), relogio.hoje(), _achar(numero)
    conteudos = con.execute("SELECT * FROM conteudos WHERE disciplina_id = ? ORDER BY ordem", (numero,)).fetchall()
    provas = con.execute("SELECT * FROM compromissos WHERE disciplina_id = ? AND tipo IN ('prova', 'prazo')"
                         " ORDER BY dia", (numero,)).fetchall()
    tarefas = plano.buscar(con, hoje, "t.disciplina_id = :d AND t.situacao <> 'cortada'", d=numero)
    feitas = sorted((t for t in tarefas if t["situacao"] == "feita"), key=lambda t: t["feita_em"] or "", reverse=True)
    mapa = questoes.frequencia(con, numero)
    com_prova = {c["id"] for parte in mapa.values() for c in parte["conteudos"]}
    contagem = questoes.resumo(con)
    return render_template(
        "materia.html", d=d, hoje=hoje, conteudos=conteudos, situacoes=formularios.SITUACOES,
        mapa=mapa, sem_prova=[c for c in conteudos if c["id"] not in com_prova], contagem=contagem,
        questoes=con.execute("SELECT COUNT(*) FROM questoes WHERE disciplina_id = ?", (numero,)).fetchone()[0],
        dominados=sum(c["situacao"] == "dominado" for c in conteudos),
        estudado=plano.estudado(con, "disciplina_id").get(numero),
        proxima=next((p for p in provas if p["dia"] >= hoje.isoformat()), None), provas=provas,
        aulas=con.execute("SELECT * FROM aulas WHERE disciplina_id = ? ORDER BY dia_semana, inicio", (numero,)).fetchall(),
        materiais=con.execute("SELECT * FROM referencias WHERE disciplina_id = ? ORDER BY ordem", (numero,)).fetchall(),
        feitas=feitas[:8], pendentes=[t for t in tarefas if t["falta"]][:5])


@tela.route("/<int:numero>/editar", methods=["GET", "POST"])
def editar(numero):
    con, d, erros = banco(), _achar(numero), {}
    campos = request.form
    if request.method == "GET":
        linhas = con.execute("SELECT * FROM referencias WHERE disciplina_id = ? ORDER BY ordem", (numero,))
        campos = {**dict(d), "materiais": "\n".join(
            r["titulo"] + (f" | {r['link']}" if r["link"] else "") for r in linhas)}
    else:
        dados, materiais, erros = formularios.ler_disciplina(request.form)
        if not erros:
            trocas = ", ".join(f"{coluna} = :{coluna}" for coluna in dados)
            with con:
                con.execute(f"UPDATE disciplinas SET {trocas} WHERE id = :id", {**dados, "id": numero})
                gravar_referencias(con, "disciplina_id", numero, "material", materiais)
            flash({"texto": f"Matéria atualizada: {dados['nome']}."})
            return redirect(url_for("materias.ver", numero=numero))
    return render_template("materia_form.html", campos=campos, erros=erros, d=d), 400 if erros else 200


@tela.post("/<int:numero>/situacao")
def situacao(numero):
    con, d, nova = banco(), _achar(numero), request.form.get("situacao")
    frases = {"arquivada": "foi para o arquivo. Nada se perdeu.", "cursando": "está em curso.",
              "prevista": "voltou para as previstas."}
    if nova not in frases:
        abort(400, "Situação desconhecida.")
    with con:
        con.execute("UPDATE disciplinas SET situacao = ? WHERE id = ?", (nova, numero))
    flash({"texto": f"{d['nome']} {frases[nova]}"})
    return redirect(url_for("materias.lista"))


@tela.route("/matricula", methods=["GET", "POST"])
def matricula():
    """Depois da matrícula: marcar o que ficou na grade de verdade."""
    con = banco()
    previstas = con.execute("SELECT * FROM disciplinas WHERE situacao = 'prevista' ORDER BY nome").fetchall()
    if request.method == "POST":
        escolhidas = [d["id"] for d in previstas if str(d["id"]) in request.form.getlist("disciplina")]
        with con:
            con.executemany("UPDATE disciplinas SET situacao = 'cursando' WHERE id = ?", [(i,) for i in escolhidas])
        n = len(escolhidas)
        flash({"texto": f"{n} matéria{'s' if n > 1 else ''} em curso." if n else "Nenhuma matéria foi marcada."})
        return redirect(url_for("materias.lista"))
    return render_template("matricula.html", previstas=previstas)


@tela.route("/<int:numero>/remover", methods=["GET", "POST"])
def remover(numero):
    con, d = banco(), _achar(numero)
    if request.method == "POST":
        with con:
            con.execute("DELETE FROM disciplinas WHERE id = ?", (numero,))
        flash({"texto": f"Matéria removida: {d['nome']}."})
        return redirect(url_for("materias.lista"))
    return render_template("confirmar.html", titulo="Remover matéria", botao="Remover",
                           frase=f"{d['nome']} sai do site com os conteúdos, os horários, os materiais, as provas"
                                 " antigas e as questões dela."
                                 " Não dá para desfazer. Para só tirar da frente, prefira arquivar.",
                           voltar=url_for("materias.ver", numero=numero))


@tela.post("/<int:numero>/conteudos")
def conteudos(numero):
    """Cadastra vários conteúdos de uma vez, um por linha."""
    con = banco()
    _achar(numero)
    titulos = [t.strip()[:120] for t in request.form.get("titulos", "").splitlines() if t.strip()][:100]
    ultimo = con.execute("SELECT COALESCE(MAX(ordem), 0) FROM conteudos WHERE disciplina_id = ?", (numero,)).fetchone()[0]
    with con:
        con.executemany("INSERT INTO conteudos (disciplina_id, ordem, titulo) VALUES (?, ?, ?)",
                        [(numero, ultimo + i, titulo) for i, titulo in enumerate(titulos, 1)])
    return redirect(url_for("materias.ver", numero=numero) + "#conteudos")


@tela.post("/<int:numero>/aulas")
def nova_aula(numero):
    con = banco()
    _achar(numero)
    dados, erros = formularios.ler_aula(request.form)
    if erros:
        abort(400, "Confira o horário da aula: " + " ".join(erros.values()))
    with con:
        con.execute("INSERT INTO aulas (disciplina_id, dia_semana, inicio, fim, local)"
                    " VALUES (:disciplina, :dia_semana, :inicio, :fim, :local)", {**dados, "disciplina": numero})
    return redirect(url_for("materias.ver", numero=numero) + "#aulas")


@tela.post("/<int:numero>/aulas/<int:aula>/remover")
def remover_aula(numero, aula):
    con = banco()
    with con:
        con.execute("DELETE FROM aulas WHERE id = ? AND disciplina_id = ?", (aula, numero))
    return redirect(url_for("materias.ver", numero=numero) + "#aulas")