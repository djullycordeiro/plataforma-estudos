"""Tarefas: criar rápido, ver tudo sobre uma, marcar como feita e filtrar a lista."""
from itertools import groupby

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from .. import catalogo, cronometro, datas, formularios, plano, questoes, relogio, sugestoes
from ..banco import banco

tela = Blueprint("tarefas", __name__, url_prefix="/tarefas")

FILTROS = {  # o que cada aba mostra
    "pendentes": "t.situacao IN ('pendente', 'andamento')",
    "feitas": "t.situacao = 'feita'",
    "cortadas": "t.situacao = 'cortada'",
    "todas": "1 = 1",
}


def achar(numero):
    """A tarefa com esse número, ou a página "Não achei"."""
    tarefa = plano.uma(banco(), relogio.hoje(), numero)
    if tarefa is None:
        abort(404)
    return tarefa


def frase_de_feita(tarefa, minutos):
    return f"Tarefa feita: {tarefa['titulo']}" + (f", com {minutos} min de estudo." if minutos else ".")


def origens(con):
    """As opções de "matéria ou trilha" dos formulários: [('t1', 'SQL'), ('d3', 'Estatística')]."""
    return [(l["valor"], l["nome"]) for l in con.execute("""
        SELECT 't' || id AS valor, nome, 1 AS grupo FROM trilhas
        UNION ALL
        SELECT 'd' || id, nome, 2 FROM disciplinas WHERE situacao <> 'arquivada'
        ORDER BY grupo, nome""")]


@tela.get("")
def lista():
    con, hoje = banco(), relogio.hoje()
    aba = request.args.get("ver", "pendentes")
    aba = aba if aba in FILTROS else "pendentes"
    disciplina, trilha = formularios.Leitor(request.args).origem(con)
    onde, valores = FILTROS[aba], {}
    if disciplina or trilha:
        onde += " AND (t.disciplina_id = :disciplina OR t.trilha_id = :trilha)"
        valores = {"disciplina": disciplina, "trilha": trilha}
    tarefas = plano.buscar(con, hoje, onde, **valores)
    if aba == "feitas":  # uma lista só, da mais recente para a mais antiga
        tarefas.sort(key=lambda t: t["feita_em"] or "", reverse=True)
        grupos = [("", tarefas)] if tarefas else []
    else:                # um grupo por dia; as sem dia já vêm no fim
        grupos = [(dia, list(do_dia)) for dia, do_dia in groupby(tarefas, key=lambda t: t["data"])]
    ideias = [i for i in sugestoes.fila(con, hoje) if not valores or
              i["origem"]["id"] == valores[{"disciplina_id": "disciplina", "trilha_id": "trilha"}[i["origem"]["coluna"]]]]
    return render_template("tarefas.html", tarefas=tarefas, grupos=grupos, aba=aba, abas=FILTROS, hoje=hoje,
                           ideias=ideias[:3], origens=origens(con), de=request.args.get("de", "") if valores else "")


@tela.route("/nova", methods=["GET", "POST"])
def nova():
    con, erros = banco(), {}
    campos = request.form if request.method == "POST" else _sugestao(con)
    if request.method == "POST":
        dados, erros = formularios.ler_tarefa(request.form, con)
        if not erros:
            dados["criada_em"] = relogio.agora().isoformat()
            colunas = ", ".join(dados)                       # os nomes vêm do nosso código, não da pessoa
            marcas = ", ".join(f":{c}" for c in dados)       # os valores entram separados, por segurança
            with con:
                numero = con.execute(f"INSERT INTO tarefas ({colunas}) VALUES ({marcas})", dados).lastrowid
            return _depois_de_salvar(con, numero, "entrou no plano")
    ideias = [] if erros or campos.get("titulo") else sugestoes.fila(con, relogio.hoje())[:3]
    return render_template("tarefa_form.html", campos=campos, erros=erros, origens=origens(con), nova=True, ideias=ideias,
                           categorias=formularios.CATEGORIAS), 400 if erros else 200


def _sugestao(con):
    """O formulário já preenchido: com o conteúdo da trilha, com um curso ou com o dia clicado na Semana."""
    campos = {"dia": request.args.get("dia", ""), "minutos": 50, "prioridade": "2", "de": request.args.get("de", "")}
    c = con.execute("SELECT * FROM conteudos WHERE id = ?", (request.args.get("conteudo", ""),)).fetchone()
    if c:
        trilha = con.execute("SELECT prioridade FROM trilhas WHERE id = ?", (c["trilha_id"],)).fetchone()
        campos |= {"titulo": c["titulo"], "minutos": c["minutos"], "no_fim": c["no_fim"], "conteudo_id": c["id"],
                   "de": f"t{c['trilha_id']}" if trilha else f"d{c['disciplina_id']}",
                   "prioridade": str(trilha["prioridade"]) if trilha else "2"}
    curso = catalogo.um(con, request.args.get("curso", ""))
    if curso:
        campos |= {"titulo": curso["nome"], "material": f"Página do curso | {curso['link']}" if curso["link"] else ""}
    dia = datas.ler_dia(campos["dia"])
    agora = relogio.agora()
    if dia:
        campos["hora"] = plano.encaixar(con, agora, dia, campos["minutos"]) or ""
    elif c or curso:
        achado = plano.procurar(con, agora, campos["minutos"], None)
        if achado:
            campos |= {"dia": achado[0].isoformat(), "hora": achado[1]}
    return campos


def _depois_de_salvar(con, numero, verbo):
    """Conta o que aconteceu, avisa se o dia passou do limite e volta para a semana da tarefa."""
    t = plano.uma(con, relogio.hoje(), numero)
    if not t["data"]:
        flash({"texto": f"{t['titulo']} {verbo}, ainda sem dia."})
        return redirect(url_for("tarefas.lista"))
    texto = f"{t['titulo']} {verbo}: {datas.completa(t['data'])}" + (f", às {t['hora']}." if t["hora"] else ".")
    flash({"texto": texto + dia_cheio(con, t["data"])})
    return redirect(url_for("semana.ver", dia=t["dia"]))


def dia_cheio(con, dia):
    """O aviso de que o dia passou do tempo que você informou, ou nada."""
    limite = plano.capacidade(con, dia)
    total = sum(t["minutos"] for t in plano.do_dia(con, relogio.hoje(), dia))
    if limite is None or total <= limite:
        return ""
    return f" O dia ficou com {datas.horas(total)}, e você informou {datas.horas(limite)}."


@tela.get("/<int:numero>")
def ver(numero):
    con, tarefa = banco(), achar(numero)
    aberta = cronometro.aberta(con)
    conteudo = con.execute("SELECT * FROM conteudos WHERE id = ?", (tarefa["conteudo_id"],)).fetchone()
    referencias = con.execute("SELECT * FROM referencias WHERE conteudo_id = ? ORDER BY tipo, ordem",
                              (tarefa["conteudo_id"],)).fetchall()
    return render_template(
        "tarefa.html", t=tarefa, conteudo=conteudo, em_foco=bool(aberta and aberta["tarefa_id"] == numero),
        categorias=formularios.CATEGORIAS, questoes=questoes.do_conteudo(con, tarefa["conteudo_id"]),
        material=_juntar(tarefa["material"], referencias, "material"),
        exercicios=_juntar(tarefa["exercicios"], referencias, "exercicio"),
        opcoes=plano.opcoes(con, relogio.agora(), tarefa) if tarefa["atrasada"] else [])


def _juntar(texto, referencias, tipo):
    """O que foi escrito na tarefa e, depois, o que vem do conteúdo da trilha."""
    escritos = [formularios.separar(linha) for linha in texto.split("\n") if linha.strip()]
    return escritos + [(r["titulo"], r["link"]) for r in referencias if r["tipo"] == tipo]


@tela.route("/<int:numero>/editar", methods=["GET", "POST"])
def editar(numero):
    con, tarefa, erros = banco(), achar(numero), {}
    campos = request.form
    if request.method == "GET":
        campos = {**tarefa, "prioridade": str(tarefa["prioridade"]), "de": (
            f"d{tarefa['disciplina_id']}" if tarefa["disciplina_id"] else
            f"t{tarefa['trilha_id']}" if tarefa["trilha_id"] else "")}
    else:
        dados, erros = formularios.ler_tarefa(request.form, con)
        if not erros:
            trocas = ", ".join(f"{coluna} = :{coluna}" for coluna in dados)
            with con:
                con.execute(f"UPDATE tarefas SET {trocas} WHERE id = :id", {**dados, "id": numero})
            return _depois_de_salvar(con, numero, "mudou")
    return render_template("tarefa_form.html", campos=campos, erros=erros, origens=origens(con), tarefa=tarefa,
                           categorias=formularios.CATEGORIAS), 400 if erros else 200


@tela.post("/<int:numero>/situacao")
def situacao(numero):
    """Feita, em andamento ou pendente."""
    con, agora, tarefa = banco(), relogio.agora(), achar(numero)
    nova, minutos = request.form.get("situacao"), 0
    aberta = cronometro.aberta(con)
    if aberta and aberta["tarefa_id"] == numero:  # o cronômetro está nela: encerra direito
        minutos = cronometro.encerrar(con, aberta, agora, nova == "feita") // 60
    elif nova == "feita" and tarefa["situacao"] != "feita":
        leitor = formularios.Leitor(request.form)
        minutos = leitor.inteiro("minutos", 0, 960, padrao=0)
        if leitor.erros:
            abort(400, "Os minutos precisam ser um número de 0 a 960.")
        cronometro.marcar_feita(con, tarefa, minutos, agora)
    elif nova == "andamento":
        with con:
            con.execute("UPDATE tarefas SET situacao = 'andamento', feita_em = NULL WHERE id = ?", (numero,))
    elif nova == "pendente":
        cronometro.reabrir(con, tarefa)
    if nova == "feita":
        flash({"texto": frase_de_feita(tarefa, minutos)})
        return redirect(url_for("hoje.inicio" if tarefa["data"] == agora.date() else "semana.ver"))
    return redirect(url_for("tarefas.ver", numero=numero))


@tela.route("/<int:numero>/remover", methods=["GET", "POST"])
def remover(numero):
    con, tarefa = banco(), achar(numero)
    if request.method == "POST":
        with con:
            con.execute("DELETE FROM tarefas WHERE id = ?", (numero,))
        flash({"texto": f"Tarefa removida: {tarefa['titulo']}."})
        return redirect(url_for("tarefas.lista"))
    perde = f" Os {tarefa['estudados']} min de estudo dela também saem das suas horas." if tarefa["estudados"] else ""
    return render_template("confirmar.html", titulo="Remover tarefa", botao="Remover",
                           frase=f"A tarefa “{tarefa['titulo']}” será apagada e não dá para desfazer.{perde}",
                           voltar=url_for("tarefas.ver", numero=numero))