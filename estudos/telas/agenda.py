"""Agenda: o mês inteiro, o dia escolhido e quanto tempo você tem para estudar."""
from calendar import Calendar
from datetime import date, timedelta

from flask import Blueprint, abort, flash, redirect, render_template, request, url_for

from .. import datas, formularios, plano, relogio
from ..banco import banco
from .tarefas import origens

tela = Blueprint("agenda", __name__)


@tela.get("/agenda")
def mes():
    con, hoje = banco(), relogio.hoje()
    dia = datas.ler_dia(request.args.get("dia")) or hoje
    primeiro = dia.replace(day=1)
    semanas = [[_resumo(con, hoje, d, dia) for d in semana]
               for semana in Calendar().monthdatescalendar(dia.year, dia.month)]
    proximos = con.execute("SELECT * FROM compromissos WHERE dia_fim >= ? ORDER BY dia, inicio LIMIT 6",
                           (hoje.isoformat(),)).fetchall()
    return render_template(
        "agenda.html", semanas=semanas, dia=dia, hoje=hoje, itens=_itens(con, hoje, dia), proximos=proximos,
        bloqueio=plano.motivo_sem_estudo(con, dia), titulo=_titulo(proximos, hoje),
        anterior=(primeiro - timedelta(days=1)).replace(day=1), proximo=(primeiro + timedelta(days=32)).replace(day=1),
        modo=plano.MODOS[plano.modo_atual(con)])


def _titulo(proximos, hoje):
    """Contagem regressiva para a próxima prova ou prazo; sem nenhum, para o próximo compromisso."""
    ordem = sorted(proximos, key=lambda c: c["tipo"] not in ("prova", "prazo"))
    if not ordem:
        return "Agenda", "livre", "luz"
    c = ordem[0]
    inicio = max(datas.ler_dia(c["dia"]), hoje)
    nome = c["titulo"] if len(c["titulo"]) <= 24 else formularios.TIPOS[c["tipo"]]
    return nome, datas.distancia(inicio, hoje), "pede" if (inicio - hoje).days <= 3 else "luz"


def _resumo(con, hoje, dia, escolhido):
    """O que aparece no quadradinho do mês."""
    tarefas = plano.do_dia(con, hoje, dia)
    return {"dia": dia, "fora": dia.month != escolhido.month, "hoje": dia == hoje, "escolhido": dia == escolhido,
            "compromissos": plano.compromissos(con, dia), "minutos": sum(t["minutos"] for t in tarefas),
            "tudo_feito": bool(tarefas) and all(t["situacao"] == "feita" for t in tarefas),
            "atrasado": any(t["atrasada"] for t in tarefas)}


def _itens(con, hoje, dia):
    """Aulas, compromissos e estudo do dia, em ordem de hora."""
    itens = [{"hora": a["inicio"], "fim": a["fim"], "nome": a["nome"], "sub": "aula" + (f", {a['local']}" if a["local"] else ""),
              "estado": "aula", "link": url_for("materias.ver", numero=a["disciplina_id"])} for a in plano.aulas(con, dia)]
    for c in plano.compromissos(con, dia):
        sub = formularios.TIPOS[c["tipo"]].lower() + ("" if c["confirmado"] else ", data prevista")
        itens.append({"hora": c["inicio"], "fim": c["fim"], "nome": c["titulo"], "sub": sub, "estado": "marco",
                      "link": url_for("agenda.editar", numero=c["id"])})
    for t in plano.do_dia(con, hoje, dia):
        estado = "feita" if t["situacao"] == "feita" else "atrasada" if t["atrasada"] else "depois"
        itens.append({"hora": t["hora"], "fim": None, "nome": t["titulo"], "sub": datas.horas(t["minutos"]),
                      "estado": estado, "link": url_for("tarefas.ver", numero=t["id"])})
    return sorted(itens, key=lambda i: i["hora"] or "")


def _formulario(campos, erros, **extra):
    return render_template("compromisso_form.html", campos=campos, erros=erros, tipos=formularios.TIPOS,
                           origens=origens(banco()), **extra), 400 if erros else 200


@tela.route("/agenda/novo", methods=["GET", "POST"])
def novo():
    con = banco()
    if request.method == "GET":
        return _formulario({"dia": request.args.get("dia", ""), "tipo": "prova", "confirmado": 1,
                            "de": request.args.get("de", "")}, {}, novo=True)
    dados, erros = formularios.ler_compromisso(request.form, con)
    if erros:
        return _formulario(request.form, erros, novo=True)
    colunas, marcas = ", ".join(dados), ", ".join(f":{c}" for c in dados)
    with con:
        con.execute(f"INSERT INTO compromissos ({colunas}) VALUES ({marcas})", dados)
    return _depois_de_salvar(con, dados)


@tela.route("/agenda/<int:numero>/editar", methods=["GET", "POST"])
def editar(numero):
    con, c = banco(), _achar(numero)
    if request.method == "GET":
        de = f"d{c['disciplina_id']}" if c["disciplina_id"] else f"t{c['trilha_id']}" if c["trilha_id"] else ""
        fim = c["dia_fim"] if c["dia_fim"] != c["dia"] else ""
        return _formulario({**dict(c), "dia_fim": fim, "de": de}, {}, c=c)
    dados, erros = formularios.ler_compromisso(request.form, con)
    if erros:
        return _formulario(request.form, erros, c=c)
    trocas = ", ".join(f"{coluna} = :{coluna}" for coluna in dados)
    with con:
        con.execute(f"UPDATE compromissos SET {trocas} WHERE id = :id", {**dados, "id": numero})
    return _depois_de_salvar(con, dados)


def _depois_de_salvar(con, dados):
    """Avisa se já havia estudo marcado em um dia que virou "sem estudo"."""
    texto = f"{dados['titulo']} está na agenda."
    if dados["sem_estudo"]:
        n = len(plano.buscar(con, relogio.hoje(), "t.dia BETWEEN :a AND :b AND t.situacao IN ('pendente', 'andamento')",
                             a=dados["dia"], b=dados["dia_fim"]))
        if n:
            texto += f" Há {n} tarefa{'s' if n > 1 else ''} nesses dias: mude o dia ou corte."
    flash({"texto": texto})
    return redirect(url_for("agenda.mes", dia=dados["dia"]))


def _achar(numero):
    c = banco().execute("SELECT * FROM compromissos WHERE id = ?", (numero,)).fetchone()
    if c is None:
        abort(404)
    return c


@tela.route("/agenda/<int:numero>/remover", methods=["GET", "POST"])
def remover(numero):
    con, c = banco(), _achar(numero)
    if request.method == "POST":
        with con:
            con.execute("DELETE FROM compromissos WHERE id = ?", (numero,))
        flash({"texto": f"{c['titulo']} saiu da agenda."})
        return redirect(url_for("agenda.mes", dia=c["dia"]))
    return render_template("confirmar.html", titulo="Remover da agenda", botao="Remover",
                           frase=f"“{c['titulo']}” sai da agenda e não dá para desfazer.",
                           voltar=url_for("agenda.editar", numero=numero))


@tela.route("/disponibilidade", methods=["GET", "POST"])
def disponibilidade():
    """Quanto dá para estudar por dia, em cada modo. É o limite que o plano respeita."""
    con = banco()
    atual = plano.modo_atual(con)
    modo = request.values.get("modo", atual)
    if modo not in plano.MODOS:
        abort(404)
    erros = {}
    if request.method == "POST":
        dias, comecos, erros = formularios.ler_disponibilidade(request.form)
        if not erros:
            plano.guardar_disponibilidade(con, modo, dias, comecos, usar=request.form.get("usar") == "1")
            flash({"texto": f"{plano.MODOS[modo]}: tempo de estudo atualizado."})
            return redirect(url_for("semana.ver"))
    salvos = {l["dia_semana"]: l["minutos"] for l in con.execute(
        "SELECT dia_semana, minutos FROM disponibilidade WHERE modo = ?", (modo,))}
    campos = request.form if erros else {f"dia{i}": m for i, m in salvos.items()} | plano.horas_de_comecar(con, modo)
    return render_template("disponibilidade.html", modos=plano.MODOS, modo=modo, atual=atual, campos=campos,
                           erros=erros), 400 if erros else 200