"""Exercícios: resolver aqui dentro, ver o que mais cai e anotar onde errou."""
import json
from itertools import groupby
from pathlib import Path

from flask import (Blueprint, abort, current_app, flash, redirect, render_template, request, send_from_directory,
                   url_for)

from .. import analise, aulas, datas, fontes, formularios, pratica, questoes, relogio, sugestoes
from ..banco import banco
from .tarefas import origens

tela = Blueprint("exercicios", __name__)

ABAS = {"assuntos": "Por assunto", **fontes.NOMES, "novas": "Não vistas", "refazer": "Para refazer", "provas": "Provas antigas"}


# ---------- a lista ----------

def _donos(con):
    """As matérias e trilhas que têm questões, com quantas você já acertou. As de outras fontes não entram na conta."""
    return con.execute("""
        SELECT COALESCE('t' || r.id, 'd' || d.id) AS chave, COALESCE(r.apelido, d.apelido) AS nome,
               d.id AS disciplina, r.id AS trilha, COUNT(*) AS total,
               SUM(COALESCE(u.resultado, '') = 'acertou') AS certas
          FROM questoes q
          LEFT JOIN disciplinas d ON d.id = q.disciplina_id
          LEFT JOIN trilhas r ON r.id = q.trilha_id
          LEFT JOIN tentativas u ON u.id = (SELECT MAX(t.id) FROM tentativas t WHERE t.questao_id = q.id)
         WHERE COALESCE(d.situacao, '') <> 'arquivada' AND q.fonte = ''
         GROUP BY 1 ORDER BY r.id IS NULL, r.prioridade, nome""").fetchall()


@tela.get("/exercicios")
def lista():
    con, hoje = banco(), relogio.hoje()
    donos = _donos(con)
    if not donos:
        return redirect(url_for("exercicios.novo"))
    dono = next((d for d in donos if d["chave"] == request.args.get("de")), donos[0])
    todas = questoes.buscar(con, "q.disciplina_id IS :d AND q.trilha_id IS :t", d=dono["disciplina"], t=dono["trilha"])
    tem = {q["fonte"] for q in todas} | ({"provas"} if dono["disciplina"] else {"assuntos"})
    abas = {a: nome for a, nome in ABAS.items() if a in tem or a not in (*fontes.NOMES, "provas")}
    aba = request.args.get("ver", "assuntos")
    aba = aba if aba in abas else "assuntos"
    dados = _da_fonte(con, dono["trilha"], aba, hoje) if aba in fontes.NOMES else {}
    agora, depois = questoes.para_refazer(todas, hoje)
    return render_template("exercicios.html", **({
        "donos": donos, "dono": dono, "aba": aba, "abas": abas, "hoje": hoje, "fontes": fontes.NOMES,
        "grupos": _por_assunto(con, dono, hoje) if aba == "assuntos" else [], "provas": _provas(con, dono["disciplina"]),
        "novas": [q for q in todas if q["estado"] == "nova" and not q["fonte"]], "agora": agora, "depois": depois,
        "vez": _da_vez(con, dono, agora, hoje), "volta": questoes.VOLTA, "confirmar": questoes.CONFIRMAR} | dados))


def _da_fonte(con, trilha, fonte, hoje):
    """A aba da MFP, do Codeforces ou do LeetCode: os grupos, a próxima de lá e as que você tirou.

    A MFP fica junta por prova, porque é assim que ela é feita. As outras, pela etapa da trilha.
    """
    lista = questoes.da_fonte(con, trilha, fonte)
    if fonte == "mfp":
        chave = lambda q: q["edicao"]
        lista.sort(key=lambda q: (-int(chave(q)[:4]), "final" in chave(q), -q["resolveram"]))
    else:
        chave = lambda q: q["etapa"]
        lista.sort(key=lambda q: q["ordem"])  # dentro do assunto continua da mais fácil para a mais difícil
    nome, agora = fontes.NOMES[fonte], questoes.para_refazer(lista, hoje)[0]
    vez = None
    if agora:
        vez = _que_volta(agora[0], hoje)
    elif novas := [q for q in lista if q["estado"] == "nova"]:
        # Da mais fácil para a mais difícil. No empate, a que vem antes na lista: prova mais nova ou assunto anterior
        facil = min(novas, key=lambda q: (q["nivel"], -(q["resolveram"] or 0)))
        vez = {"questao": facil, "motivo": f"a mais fácil {'da' if fonte == 'mfp' else 'do'} {nome} que você ainda não fez"}
    return {"lista": [(g, list(qs)) for g, qs in groupby(lista, key=chave)], "vez": vez,
            "tiradas": questoes.tiradas(con, trilha, fonte), "certas": sum(q["estado"] == "certa" for q in lista),
            "total": len(lista), "usuario": fontes.usuario(con), "conferida": fontes.ultima_conferida(con)}


def _por_assunto(con, dono, hoje):
    """Os assuntos em grupos: por prova, do que mais cai para o que menos cai, ou por etapa da trilha."""
    contagem = questoes.resumo(con)
    com_contas = lambda c: {**dict(c), **contagem.get(c["id"], questoes.SEM_QUESTOES)}
    grupos = []
    if dono["trilha"]:
        for c in con.execute("SELECT * FROM conteudos WHERE trilha_id = ? ORDER BY etapa, ordem", (dono["trilha"],)):
            if not grupos or grupos[-1]["nome"] != c["etapa_nome"]:
                grupos.append({"nome": c["etapa_nome"], "conteudos": []})
            grupos[-1]["conteudos"].append(com_contas(c))
        return grupos

    mapa = questoes.frequencia(con, dono["disciplina"])
    atual = questoes.avaliacao_atual(con, dono["disciplina"], hoje)
    ja_foram = set()
    for avaliacao in sorted(mapa, key=lambda a: a != atual):  # a que vem agora aparece primeiro
        parte = mapa[avaliacao]
        ja_foram |= {c["id"] for c in parte["conteudos"]}
        grupos.append({"nome": f"{avaliacao}ª prova", "provas": parte["provas"],
                       "conteudos": [com_contas(c) for c in parte["conteudos"]]})
    outros = [com_contas(c) for c in con.execute(
        "SELECT * FROM conteudos WHERE disciplina_id = ? ORDER BY ordem", (dono["disciplina"],)) if c["id"] not in ja_foram]
    if outros:
        grupos.append({"nome": "Nunca caíram nas provas antigas" if mapa else "Sem prova antiga", "conteudos": outros})
    return grupos


def _da_vez(con, dono, agora, hoje):
    """A próxima questão: a que volta hoje ou, sem ela, uma nova do assunto que mais precisa.
    As de outras fontes só entram quando acabam as do próprio site."""
    if agora:
        return _que_volta(agora[0], hoje)
    origem = next((o for o in sugestoes.origens(con, hoje)
                   if o["id"] == (dono["trilha"] or dono["disciplina"]) and (o["coluna"] == "trilha_id") == bool(dono["trilha"])))
    primeiras = []
    for item in sugestoes.em_ordem(con, origem, hoje, sugestoes.medir(con)):
        for q in questoes.fila(questoes.do_conteudo(con, item["id"]), hoje)[:1]:
            primeiras.append({"questao": q, "motivo": f"{item['titulo']}: {item['motivo']}"})
            if not q["fonte"]:
                return primeiras[-1]
    return primeiras[0] if primeiras else None


def _que_volta(q, hoje):
    return {"questao": q, "motivo": f"você {questoes.RESULTADOS_PASSADOS[q['ultimo']]} "
                                    f"{datas.distancia(datas.ler_dia(q['ultima_vez'][:10]), hoje)}"}


def _provas(con, disciplina):
    return con.execute("""
        SELECT p.*, COUNT(q.id) AS total, SUM(q.conferida = 0) AS a_conferir,
               SUM(COALESCE(u.resultado, '') = 'acertou') AS certas, SUM(u.resultado IS NOT NULL) AS feitas
          FROM provas p
          LEFT JOIN questoes q ON q.prova_id = p.id
          LEFT JOIN tentativas u ON u.id = (SELECT MAX(t.id) FROM tentativas t WHERE t.questao_id = q.id)
         WHERE p.disciplina_id = ? GROUP BY p.id ORDER BY p.avaliacao, p.conta DESC, p.nome DESC""",
                       (disciplina,)).fetchall()


# ---------- uma questão ----------

def _achar(numero):
    q = questoes.uma(banco(), numero)
    if q is None:
        abort(404)
    return q


def _roda(q):
    """Esta questão é de código e o site pode rodar código? (veja RODA_CODIGO em __init__.py)"""
    return q["tipo"] != "papel" and current_app.config["RODA_CODIGO"]


@tela.route("/exercicios/<int:numero>", methods=["GET", "POST"])
def ver(numero):
    """GET mostra a questão. POST roda a resposta de SQL ou de Python e mostra o que saiu."""
    con, q, resultado, codigo = banco(), _achar(numero), None, None
    if request.method == "POST":
        if not _roda(q):
            abort(400, "Esta questão não roda no site.")
        codigo = request.form.get("resposta", "")
        resultado = pratica.corrigir(q, codigo)
        if resultado["certo"]:
            questoes.registrar(con, q, "acertou", relogio.agora(), resposta=codigo)
        elif codigo.strip():  # rodar e não passar é teste, não é erro
            questoes.guardar_teste(con, q, codigo, relogio.agora())
        q = _achar(numero)
    tentativas, teste = questoes.tentativas(con, numero), questoes.rascunho(con, numero)
    ficha = json.loads(q["pratica"]) if q["pratica"] else {}
    if codigo is None and ficha:
        anterior = teste["codigo"] if teste else next((t["resposta"] for t in tentativas if t["resposta"]), "")
        codigo = anterior if anterior and not request.args.get("limpo") else pratica.comeco(ficha)
    conteudos = questoes.conteudos_da(con, numero)
    return render_template(
        "exercicio.html", q=q, ficha=ficha, codigo_escrito=codigo, resultado=resultado, tentativas=tentativas, teste=teste,
        roda=_roda(q), conteudos=_com_chance(con, q, conteudos), proxima=_proxima(con, q, conteudos), hoje=relogio.hoje(),
        rever=_o_que_rever(con, q, tentativas, conteudos), tipos=questoes.tipos_de_erro(q),
        imagens={campo: _recorte(q[campo]) for campo in ("imagem", "figura", "imagem_resolucao") if q[campo]},
        tabelas=pratica.tabelas_do_treino() if q["tipo"] == "sql" else [],
        exemplo=pratica.exemplo(ficha) if q["tipo"] == "python" else None,
        fonte=fontes.NOMES.get(q["fonte"]), juiz=fontes.NOMES.get(fontes.JUIZ.get(q["fonte"])), juizes=fontes.NOMES,
        fim_do_codigo=fontes.fim_do_codigo(q, ficha), usuario=fontes.usuario(con),
        igual=questoes.uma(con, q["igual_a"]) if q["igual_a"] else None,
        resultados=questoes.RESULTADOS, niveis=questoes.NIVEIS, volta=questoes.VOLTA)


def _com_chance(con, q, conteudos):
    """Cada assunto da questão e em quantas provas antigas ele caiu."""
    mapa = questoes.frequencia(con, q["disciplina_id"]) if q["disciplina_id"] else {}
    caiu = {c["id"]: c for parte in mapa.values() for c in parte["conteudos"]}
    if q["avaliacao"] in mapa:
        caiu |= {c["id"]: c for c in mapa[q["avaliacao"]]["conteudos"]}
    return [(c, caiu.get(c["id"])) for c in conteudos]


def _proxima(con, q, conteudos):
    """Outra questão do mesmo assunto: uma que volta hoje ou, sem ela, uma que você nunca viu.

    Quem está treinando na MFP, no Codeforces ou no LeetCode continua lá: na mesma prova ou no mesmo
    assunto e, quando ele acaba, na próxima da lista.
    """
    if q["fonte"]:
        campo = "edicao" if q["fonte"] == "mfp" else "assunto"
        lista = questoes.da_fonte(con, q["trilha_id"], q["fonte"])
        esta = next((o for o in lista if o["id"] == q["id"]), {campo: ""})
        espera = questoes.fila([o for o in lista if o["id"] != q["id"]], relogio.hoje())
        return min(espera, key=lambda o: (o[campo] != esta[campo], o["ordem"] if campo == "assunto" else (0, 0)), default=None)
    for c in conteudos:
        lista = questoes.do_conteudo(con, c["id"])
        onde = next((i for i, outra in enumerate(lista) if outra["id"] == q["id"]), 0)
        espera = questoes.fila(lista[onde + 1:] + lista[:onde], relogio.hoje())
        if espera:
            return min(espera, key=lambda o: o["fonte"] != "")  # primeiro as do site, na ordem em que estão
    return None



def _o_que_rever(con, q, tentativas, conteudos):
    """Depois de um erro: o tipo marcado, o que fazer e onde reler. Sem aula, vale o material de fora."""
    if q["estado"] != "refazer":
        return None
    tipo = tentativas[0]["tipo_erro"]
    com_material = {l[0] for l in con.execute("SELECT conteudo_id FROM referencias WHERE tipo = 'material'")}
    return {"tipo": tipo, "frase": analise.O_QUE_FAZER.get(tipo, ""), "volta": q["volta"],
            "parte": analise.PARTE_DA_AULA.get(tipo), "aulas": [c for c in conteudos if aulas.do_conteudo(c)],
            "material": [c for c in conteudos if c["id"] in com_material and not aulas.do_conteudo(c)]
                        if tipo == "conteudo" else []}


def _pasta_de_recortes():
    return Path(current_app.config["BANCO"]).parent / "questoes"


def _recorte(nome):
    """Largura e altura do recorte, lidas do começo do PNG, para a página não pular enquanto carrega."""
    arquivo = _pasta_de_recortes() / nome
    if not questoes.NOME_DE_RECORTE.fullmatch(nome) or not arquivo.exists():
        return None
    with arquivo.open("rb") as f:
        comeco = f.read(24)
    return {"nome": nome, "largura": int.from_bytes(comeco[16:20]), "altura": int.from_bytes(comeco[20:24])}


@tela.get("/recortes/<nome>")
def recorte(nome):
    """A imagem de uma questão. Só nomes simples de PNG: nada de sair da pasta."""
    if not questoes.NOME_DE_RECORTE.fullmatch(nome):
        abort(404)
    return send_from_directory(_pasta_de_recortes().absolute(), nome)


# ---------- anotar o que aconteceu ----------

@tela.post("/exercicios/<int:numero>/resultado")
def resultado(numero):
    """Resolvida no papel, aqui ou em outro lugar: acertei, em parte ou errei."""
    con, q, f = banco(), _achar(numero), formularios.Leitor(request.form)
    escolha, minutos, erro = request.form.get("resultado"), f.inteiro("minutos", 0, 960), f.texto("erro", 500)
    if escolha not in questoes.RESULTADOS or f.erros:
        abort(400, "Confira os minutos, de 0 a 960, e escolha como foi.")
    questoes.registrar(con, q, escolha, relogio.agora(), erro=erro, minutos=minutos)
    q = _achar(numero)
    texto = f"Anotado: {q['titulo']}, {questoes.RESULTADOS[escolha].lower()}."
    if q["volta"]:
        texto += f" Ela volta em {datas.curta(q['volta'])}."
    proxima = _proxima(con, q, questoes.conteudos_da(con, numero))
    flash({"texto": texto, "link": url_for("exercicios.ver", numero=proxima["id"]) if proxima else None,
           "link_nome": f"Próxima: {proxima['titulo']}" if proxima else ""})
    return redirect(url_for("exercicios.ver", numero=numero) + ("#erro" if escolha != "acertou" else ""))


@tela.post("/exercicios/<int:numero>/tipo")
def tipo_do_erro(numero):
    """Um toque depois de errar: não sabia, errou a conta, leu errado ou ficou sem tempo."""
    con, q, tipo = banco(), _achar(numero), request.form.get("tipo")
    if tipo not in questoes.TIPOS_DE_ERRO or not questoes.dizer_o_erro(con, q, tipo, relogio.agora()):
        abort(400, "Só dá para dizer o tipo do erro em uma questão que você errou.")
    flash({"texto": f"Anotado: {questoes.tipos_de_erro(q)[tipo].lower()}. Ela volta em {datas.curta(_achar(numero)['volta'])}."})
    return redirect(url_for("exercicios.ver", numero=numero) + "#erro")


@tela.post("/exercicios/<int:numero>/erro")
def anotar(numero):
    """Guarda, na última tentativa, uma anotação com as suas palavras."""
    con, f = banco(), formularios.Leitor(request.form)
    _achar(numero)
    erro = f.texto("erro", 500)
    if f.erros:
        abort(400, "A anotação pode ter até 500 letras.")
    with con:
        con.execute("UPDATE tentativas SET erro = ? WHERE id = (SELECT MAX(id) FROM tentativas WHERE questao_id = ?)",
                    (erro, numero))
    flash({"texto": "Anotação guardada."})
    return redirect(url_for("exercicios.ver", numero=numero))


# ---------- as de outras fontes ----------

@tela.post("/exercicios/<int:numero>/la")
def la(numero):
    """O que o Codeforces ou o LeetCode respondeu, dito por você: passou ou não passou."""
    con, q, passou = banco(), _achar(numero), request.form.get("passou")
    if not q["fonte"] or passou not in ("0", "1"):
        abort(400, "Diga se passou ou não passou.")
    fontes.registrar(con, q, passou == "1", relogio.agora())
    nome = fontes.NOMES[fontes.JUIZ[q["fonte"]]]
    if passou == "1":
        proxima = _proxima(con, q, questoes.conteudos_da(con, numero))
        flash({"texto": f"Anotado: {q['titulo']} passou no {nome}.",
               "link": url_for("exercicios.ver", numero=proxima["id"]) if proxima else None,
               "link_nome": f"Próxima: {proxima['titulo']}" if proxima else ""})
        return redirect(url_for("exercicios.ver", numero=numero))
    flash({"texto": f"Anotado: não passou no {nome}. Ela volta em {datas.curta(_achar(numero)['volta'])}."})
    return redirect(url_for("exercicios.ver", numero=numero) + "#erro")


@tela.post("/exercicios/<int:numero>/tirar")
def tirar(numero):
    """Tira da lista uma questão da MFP, do Codeforces ou do LeetCode. Dá para trazer de volta."""
    con, q = banco(), _achar(numero)
    if not questoes.tirar(con, numero):
        abort(400, "Só dá para tirar da lista as questões de outras fontes.")
    flash({"texto": f"{q['titulo']} saiu da lista.",
           "acao": url_for("exercicios.trazer", numero=numero), "acao_nome": "Trazer de volta"})
    return redirect(url_for("exercicios.lista", de=f"t{q['trilha_id']}", ver=q["fonte"]))


@tela.post("/exercicios/<int:numero>/trazer")
def trazer(numero):
    con = banco()
    if not questoes.tirar(con, numero, tirada=False):
        abort(404)
    flash({"texto": f"{_achar(numero)['titulo']} voltou para a lista."})
    return redirect(url_for("exercicios.ver", numero=numero))


@tela.post("/codeforces")
def codeforces():
    """Pergunta ao Codeforces o que aconteceu com os seus envios.

    Quem chama é o botão "Buscar agora" ou o arquivo codeforces.js, que pede a resposta em JSON para
    escrever na própria página. A página nunca espera por ele para abrir.
    """
    con, em_json = banco(), request.form.get("json") == "1"
    try:
        achado = fontes.conferir(con, relogio.agora(), pedido=request.form.get("pedido") == "1")
        texto = _contar(achado["novas"])
    except fontes.SemResposta as erro:
        achado, texto = {"novas": [], "na_fila": []}, str(erro)
    if em_json:
        return {"texto": texto, "novas": [n["questao"]["id"] for n in achado["novas"]],
                "na_fila": [q["id"] for q in achado["na_fila"]]}
    flash({"texto": texto or "Nenhum envio novo no Codeforces."})
    return redirect(url_for("exercicios.lista", ver="codeforces"))


def _contar(novas):
    """'Watermelon: aceita no Codeforces.' ou, quando são muitas, '12 envios novos do Codeforces, 9 aceitos.'"""
    if len(novas) > 3:
        return f"{len(novas)} envios novos do Codeforces, {sum(n['passou'] for n in novas)} aceitos."
    return " ".join(f"{n['questao']['titulo']}: {'aceita no Codeforces' if n['passou'] else n['veredito']}." for n in novas)


# ---------- conferir o que veio das provas ----------

@tela.post("/exercicios/<int:numero>/conferir")
def conferir(numero):
    con, q = banco(), _achar(numero)
    with con:
        con.execute("UPDATE questoes SET conferida = 1 WHERE id = ?", (numero,))
    flash({"texto": f"Questão conferida: {q['titulo']}."})
    return redirect(url_for("exercicios.ver", numero=numero))


def _achar_prova(numero):
    p = banco().execute("SELECT p.*, d.nome AS materia, d.apelido FROM provas p"
                        " JOIN disciplinas d ON d.id = p.disciplina_id WHERE p.id = ?", (numero,)).fetchone()
    if p is None:
        abort(404)
    return p


@tela.get("/provas/<int:numero>")
def prova(numero):
    """A prova inteira: serve para conferir as questões e para fazer como simulado no papel."""
    con, p = banco(), _achar_prova(numero)
    lista = questoes.buscar(con, "q.prova_id = :p", p=numero)
    lista.sort(key=lambda q: (int(q["numero"]) if q["numero"].isdecimal() else 99, q["id"]))
    return render_template(
        "prova.html", p=p, a_conferir=sum(not q["conferida"] for q in lista),
        questoes=[{**q, "conteudos": questoes.conteudos_da(con, q["id"]),
                   "imagens": {campo: _recorte(q[campo]) for campo in ("imagem", "figura", "imagem_resolucao") if q[campo]}}
                  for q in lista])


@tela.post("/provas/<int:numero>/conferir")
def conferir_prova(numero):
    con, p = banco(), _achar_prova(numero)
    with con:
        con.execute("UPDATE questoes SET conferida = 1 WHERE prova_id = ?", (numero,))
    flash({"texto": f"Prova aprovada: {p['apelido']} {p['nome']}."})
    return redirect(url_for("exercicios.lista", de=f"d{p['disciplina_id']}", ver="provas"))


# ---------- cadastrar e corrigir ----------

@tela.route("/exercicios/novo", methods=["GET", "POST"])
def novo():
    con = banco()
    if request.values.get("de") is None:  # primeiro a matéria, para a página saber quais assuntos mostrar
        return render_template("exercicio_form.html", origens=origens(con), escolher=True)
    return _formulario(con, None)


@tela.route("/exercicios/<int:numero>/editar", methods=["GET", "POST"])
def editar(numero):
    q = _achar(numero)
    if q["tipo"] != "papel":
        abort(400, "Este exercício vem dos arquivos em estudos/conteudo/exercicios. Para mudar, edite lá.")
    return _formulario(banco(), q)


def _formulario(con, q):
    """O mesmo formulário para criar e para corrigir. Só o título é obrigatório: dá para completar depois."""
    f = formularios.Leitor(request.values)
    disciplina, trilha = (q["disciplina_id"], q["trilha_id"]) if q else f.origem(con)
    if not (disciplina or trilha):
        abort(400, "Escolha a matéria ou a trilha da questão.")
    conteudos = con.execute("SELECT id, titulo FROM conteudos WHERE disciplina_id IS ? AND trilha_id IS ? ORDER BY etapa, ordem",
                            (disciplina, trilha)).fetchall()
    provas = con.execute("SELECT * FROM provas WHERE disciplina_id IS ? ORDER BY avaliacao, nome DESC", (disciplina,)).fetchall()
    erros, marcados = {}, {c["id"] for c in questoes.conteudos_da(con, q["id"])} if q else set()
    campos = {**q, "prova": q["prova_id"]} if q else {"prova": request.args.get("prova", "")}
    if request.method == "POST":
        campos = request.form
        dados, marcados, erros = formularios.ler_questao(request.form, {c["id"] for c in conteudos}, {p["id"] for p in provas})
        if not erros:
            numero = _gravar(con, q, dados, marcados, disciplina, trilha)
            flash({"texto": f"Questão salva: {dados['titulo']}."})
            return redirect(url_for("exercicios.ver", numero=numero))
    return render_template("exercicio_form.html", q=q, campos=campos, erros=erros, conteudos=conteudos, marcados=marcados,
                           provas=provas, disciplina=disciplina, de=f"d{disciplina}" if disciplina else f"t{trilha}",
                           niveis=questoes.NIVEIS), 400 if erros else 200


def _gravar(con, q, dados, marcados, disciplina, trilha):
    with con:
        nova_prova, avaliacao = dados.pop("nova_prova"), dados.pop("nova_avaliacao")
        if nova_prova and disciplina:
            con.execute("INSERT OR IGNORE INTO provas (disciplina_id, avaliacao, nome) VALUES (?, ?, ?)",
                        (disciplina, avaliacao, nova_prova))
            dados["prova_id"] = con.execute("SELECT id FROM provas WHERE disciplina_id = ? AND avaliacao = ? AND nome = ?",
                                            (disciplina, avaliacao, nova_prova)).fetchone()["id"]
        if q:
            trocas = ", ".join(f"{coluna} = :{coluna}" for coluna in dados)
            con.execute(f"UPDATE questoes SET {trocas}, conferida = 1 WHERE id = :id", {**dados, "id": q["id"]})
            numero = q["id"]
        else:
            dados |= {"disciplina_id": disciplina, "trilha_id": trilha}
            colunas, marcas = ", ".join(dados), ", ".join(f":{c}" for c in dados)
            numero = con.execute(f"INSERT INTO questoes ({colunas}) VALUES ({marcas})", dados).lastrowid
        questoes.ligar(con, numero, marcados)
    return numero


@tela.route("/exercicios/<int:numero>/remover", methods=["GET", "POST"])
def remover(numero):
    con, q = banco(), _achar(numero)
    if q["tipo"] != "papel":
        abort(400, "Este exercício vem dos arquivos em estudos/conteudo/exercicios. Para tirar, apague lá.")
    if request.method == "POST":
        with con:
            con.execute("DELETE FROM questoes WHERE id = ?", (numero,))
        flash({"texto": f"Questão removida: {q['titulo']}."})
        return redirect(url_for("exercicios.lista", de=f"d{q['disciplina_id']}" if q["disciplina_id"] else f"t{q['trilha_id']}"))
    perde = f" As {q['vezes']} tentativas dela também saem." if q["vezes"] else ""
    return render_template("confirmar.html", titulo="Remover questão", botao="Remover",
                           frase=f"“{q['titulo']}” sai do banco e não dá para desfazer.{perde}",
                           voltar=url_for("exercicios.ver", numero=numero))
