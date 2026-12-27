"""O banco de questões: o que já foi resolvido, quando cada uma volta e o que mais cai.

Como em plano.py, nada aqui sabe o que é uma página. As funções recebem o banco e
devolvem dados simples.
"""
import re
from datetime import timedelta

from . import datas

RESULTADOS = {"acertou": "Acertei", "parte": "Em parte", "errou": "Errei"}
RESULTADOS_PASSADOS = {"acertou": "acertou", "parte": "acertou em parte", "errou": "errou"}
TIPOS_DE_ERRO = {"conteudo": "Não sabia o conteúdo", "conta": "Errei a conta",
                 "leitura": "Li errado", "tempo": "Faltou tempo"}
TIPOS_EM_CODIGO = TIPOS_DE_ERRO | {"conta": "Errei um detalhe"}
NIVEIS = {1: "fácil", 2: "médio", 3: "difícil"}
NOME_DE_RECORTE = re.compile(r"[a-z0-9.-]{1,40}\.png")  # sem barra: a imagem nunca sai da pasta dela

# Quando a questão volta. Errou: em 2 dias. Corrigida, ela ainda volta duas vezes, cada vez
# mais longe, para mostrar se ficou na memória. Quem acerta de primeira não precisa voltar.
VOLTA = {"errou": 2, "parte": 4}
CONFIRMAR = [7, 21]

# Em quantas das provas antigas o assunto apareceu, e o nome disso.
# É uma contagem do passado, não uma previsão.
CHANCES = [(.80, "🔴", "maior chance de cair"), (.50, "🟠", "provável"),
           (.25, "🟡", "possível"), (0, "⚪", "menos provável")]

# "firmes": em quantos dias diferentes você acertou depois do último erro. Vazio se nunca errou.
QUESTOES = """
SELECT q.*, p.nome AS prova, p.avaliacao, COALESCE(d.apelido, r.apelido) AS dono,
       u.resultado AS ultimo, u.quando AS ultima_vez, s.questao_id IS NOT NULL AS comecada,
       (SELECT COUNT(*) FROM tentativas t WHERE t.questao_id = q.id) AS vezes,
       (SELECT COUNT(DISTINCT substr(t.quando, 1, 10)) FROM tentativas t
         WHERE t.questao_id = q.id AND t.resultado = 'acertou' AND t.id >
               (SELECT MAX(e.id) FROM tentativas e WHERE e.questao_id = q.id AND e.resultado <> 'acertou')) AS firmes,
       EXISTS (SELECT 1 FROM tentativas e WHERE e.questao_id = q.id AND e.resultado <> 'acertou') AS ja_errou,
       EXISTS (SELECT 1 FROM tentativas a WHERE a.questao_id = q.id AND a.resultado = 'acertou' AND a.onde <> '') AS aceita
  FROM questoes q
  LEFT JOIN provas p ON p.id = q.prova_id
  LEFT JOIN disciplinas d ON d.id = q.disciplina_id
  LEFT JOIN trilhas r ON r.id = q.trilha_id
  LEFT JOIN rascunhos s ON s.questao_id = q.id
  LEFT JOIN tentativas u ON u.id = (SELECT MAX(t.id) FROM tentativas t WHERE t.questao_id = q.id)
"""
# As de outras fontes vêm depois das criadas para o site, e cada grupo vai da mais fácil para a mais difícil
ORDEM = ("ORDER BY q.fonte <> '', q.nivel IS NULL, q.nivel, p.avaliacao, p.nome DESC, q.nota, q.resolveram DESC,"
         " CAST(q.numero AS INTEGER), q.id")


# ---------- buscar ----------

def buscar(con, onde="1 = 1", **valores):
    """Questões que passam no filtro, menos as que você tirou da lista.
    "onde" é escrito no código; o que vem da pessoa entra em "valores"."""
    return [_completar(dict(q)) for q in con.execute(f"{QUESTOES} WHERE q.tirada = 0 AND ({onde}) {ORDEM}", valores)]


def _completar(q):
    q["estado"] = {None: "nova", "acertou": "certa"}.get(q["ultimo"], "refazer")
    q["volta"] = _volta(q)
    if q["prova"]:
        q["de"] = f"{q['avaliacao']}ª prova, {q['prova']}" + (f", questão {q['numero']}" if q["numero"] else "")
    else:
        q["de"] = q["origem"]
    return q


def _volta(q):
    """O dia em que a questão volta, ou None se ela não precisa voltar."""
    if q["ultimo"] is None:
        return None
    dias = VOLTA.get(q["ultimo"])
    if q["ultimo"] == "acertou" and q["ja_errou"] and q["firmes"] <= len(CONFIRMAR):
        dias = CONFIRMAR[q["firmes"] - 1]
    return datas.ler_dia(q["ultima_vez"][:10]) + timedelta(days=dias) if dias else None


def uma(con, numero):
    achadas = buscar(con, "q.id = :id", id=numero)
    return achadas[0] if achadas else None


def tipos_de_erro(q):
    """O nome de cada tipo, como aparece nos botões. Em código, o deslize é de detalhe, e não de conta."""
    return TIPOS_DE_ERRO if q["tipo"] == "papel" else TIPOS_EM_CODIGO


def do_conteudo(con, conteudo):
    return buscar(con, "q.id IN (SELECT questao_id FROM questao_conteudos WHERE conteudo_id = :c)", c=conteudo)


def da_fonte(con, trilha, fonte):
    """As questões da MFP, do Codeforces ou do LeetCode, com o assunto e a etapa da trilha de cada uma."""
    assuntos = {l["questao_id"]: l for l in con.execute(
        "SELECT qc.questao_id, c.titulo, c.etapa, c.etapa_nome, c.ordem FROM questao_conteudos qc"
        " JOIN conteudos c ON c.id = qc.conteudo_id WHERE c.trilha_id = ?", (trilha,))}
    lista = []
    for q in buscar(con, "q.trilha_id = :t AND q.fonte = :f", t=trilha, f=fonte):
        a = assuntos.get(q["id"])  # sem assunto só se você removeu o conteúdo da trilha
        lista.append({**q, "assunto": a["titulo"] if a else "", "etapa": a["etapa_nome"] if a else "Outras",
                      "ordem": (a["etapa"], a["ordem"]) if a else (99, 0)})
    return lista


def tiradas(con, trilha, fonte):
    return con.execute("SELECT * FROM questoes WHERE tirada = 1 AND trilha_id = ? AND fonte = ? ORDER BY titulo",
                       (trilha, fonte)).fetchall()


def tirar(con, questao, tirada=True):
    """Tira da lista ou traz de volta. Só vale para as de outras fontes, e nada é apagado. Devolve False se não achou."""
    with con:
        return bool(con.execute("UPDATE questoes SET tirada = ? WHERE id = ? AND fonte <> ''",
                                (int(tirada), questao)).rowcount)


def conteudos_da(con, questao):
    return con.execute("SELECT c.* FROM conteudos c JOIN questao_conteudos qc ON qc.conteudo_id = c.id"
                       " WHERE qc.questao_id = ? ORDER BY c.ordem", (questao,)).fetchall()


def para_refazer(lista, hoje):
    """As questões que voltam, em dois grupos: as que já chegou o dia e as que ainda esperam."""
    voltam = sorted((q for q in lista if q["volta"]), key=lambda q: q["volta"])
    return [q for q in voltam if q["volta"] <= hoje], [q for q in voltam if q["volta"] > hoje]


def fila(lista, hoje):
    """A ordem de resolver: primeiro as que voltam hoje, depois as que você nunca viu.
    As erradas que ainda esperam o dia delas ficam de fora."""
    return para_refazer(lista, hoje)[0] + [q for q in lista if q["estado"] == "nova"]


def voltas(con):
    """Os dias em que as questões de cada assunto voltam: {conteudo: [dias]}."""
    dias = {q["id"]: q["volta"] for q in buscar(con, "u.id IS NOT NULL") if q["volta"]}
    mapa = {}
    for l in con.execute("SELECT * FROM questao_conteudos"):
        if l["questao_id"] in dias:
            mapa.setdefault(l["conteudo_id"], []).append(dias[l["questao_id"]])
    return mapa


def resumo(con):
    """De cada conteúdo, quantas questões existem e como elas estão: {conteudo: {...}}.

    "total", "feitas" e "certas" contam só as questões do próprio site, porque são elas que dizem se o
    assunto está pronto. As da MFP, do Codeforces e do LeetCode são treino a mais: ficam em "outras",
    para a trilha não travar esperando você resolver todas.
    """
    linhas = con.execute("""
        SELECT qc.conteudo_id AS conteudo, SUM(q.fonte = '') AS total,
               SUM(q.fonte = '' AND u.resultado IS NOT NULL) AS feitas,
               SUM(q.fonte = '' AND COALESCE(u.resultado, '') = 'acertou') AS certas,
               SUM(COALESCE(u.resultado, 'acertou') <> 'acertou') AS refazer, SUM(q.fonte <> '') AS outras
          FROM questao_conteudos qc
          JOIN questoes q ON q.id = qc.questao_id AND q.tirada = 0
          LEFT JOIN tentativas u ON u.id = (SELECT MAX(t.id) FROM tentativas t WHERE t.questao_id = qc.questao_id)
         GROUP BY 1""")
    return {l["conteudo"]: dict(l) for l in linhas}


SEM_QUESTOES = {"total": 0, "feitas": 0, "certas": 0, "refazer": 0, "outras": 0}


# ---------- o que mais cai ----------

def chance(caiu, total):
    """6 de 7 provas vira ('🔴', 'maior chance de cair')."""
    if not total:
        return "", "sem prova antiga"
    return next((sinal, nome) for piso, sinal, nome in CHANCES if caiu / total >= piso)


def frequencia(con, disciplina):
    """Por avaliação, em quantas provas cada conteúdo caiu, do que mais cai para o que menos cai.

    Devolve {1: {"provas": [...], "conteudos": [...]}, 2: {...}}. Um conteúdo que caiu
    nas duas avaliações aparece nas duas. Simulado não entra na conta.
    """
    linhas = con.execute("""
        SELECT DISTINCT p.avaliacao, p.id AS prova, p.nome, c.id AS conteudo
          FROM provas p
          JOIN questoes q ON q.prova_id = p.id
          JOIN questao_conteudos qc ON qc.questao_id = q.id
          JOIN conteudos c ON c.id = qc.conteudo_id
         WHERE p.disciplina_id = ? AND p.conta = 1 ORDER BY p.nome""", (disciplina,)).fetchall()
    conteudos = {c["id"]: dict(c) for c in con.execute(
        "SELECT * FROM conteudos WHERE disciplina_id = ? ORDER BY ordem", (disciplina,))}
    mapa = {}
    for avaliacao in sorted({l["avaliacao"] for l in linhas}):
        desta = [l for l in linhas if l["avaliacao"] == avaliacao]
        provas = list(dict.fromkeys((l["prova"], l["nome"]) for l in desta))
        lista = []
        for numero, c in conteudos.items():
            em = {l["prova"] for l in desta if l["conteudo"] == numero}
            if em:
                sinal, nome = chance(len(em), len(provas))
                lista.append({**c, "em": em, "caiu": len(em), "provas": len(provas), "sinal": sinal, "chance": nome})
        lista.sort(key=lambda c: (-c["caiu"], c["ordem"]))
        mapa[avaliacao] = {"provas": provas, "conteudos": lista}
    return mapa


def avaliacao_atual(con, disciplina, hoje):
    """1 até a primeira prova passar; depois, 2. Quem diz é a agenda."""
    passaram = con.execute("SELECT COUNT(*) FROM compromissos WHERE disciplina_id = ? AND tipo = 'prova' AND dia < ?",
                           (disciplina, hoje.isoformat())).fetchone()[0]
    return min(passaram + 1, 2)


# ---------- registrar ----------

def registrar(con, questao, resultado, agora, erro="", minutos=None, resposta="", tipo_erro="",
              onde="", envio=None, veredito=""):
    """Guarda uma tentativa. O tipo do erro só vale quando houve erro.

    onde, envio e veredito são de quem julgou fora daqui, no Codeforces ou no LeetCode (veja fontes.py).
    """
    with con:
        ultima = next(iter(tentativas(con, questao["id"])), None)
        if questao["tipo"] != "papel" and ultima and ultima["resultado"] == resultado:
            hoje = ultima["quando"][:10] == agora.date().isoformat()
            # Rodar de novo o que já passou hoje não vira outro acerto, e passar lá fora depois de passar
            # aqui é o mesmo acerto. Os envios recusados no mesmo dia também são um erro só.
            if resultado == "acertou" and (hoje or (onde and not ultima["onde"])) or (onde and hoje and ultima["onde"] == onde):
                con.execute("UPDATE tentativas SET resposta = COALESCE(NULLIF(:resposta, ''), resposta),"
                            " onde = COALESCE(NULLIF(:onde, ''), onde), envio = COALESCE(:envio, envio), veredito = :veredito,"
                            " recusados = recusados + :recusado WHERE id = :id",
                            {"resposta": resposta, "onde": onde, "envio": envio, "veredito": veredito or ultima["veredito"],
                             "recusado": resultado == "errou", "id": ultima["id"]})
                _apagar_rascunho(con, questao, resultado)
                return
        con.execute("INSERT INTO tentativas (questao_id, quando, resultado, erro, minutos, resposta, tipo_erro,"
                    " onde, envio, veredito, recusados) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                    (questao["id"], agora.isoformat(), resultado, erro, minutos, resposta,
                     "" if resultado == "acertou" else tipo_erro, onde, envio, veredito, int(bool(onde) and resultado == "errou")))
        _apagar_rascunho(con, questao, resultado)


def _apagar_rascunho(con, questao, resultado):
    """Passou: o código já está guardado na tentativa."""
    if resultado == "acertou":
        con.execute("DELETE FROM rascunhos WHERE questao_id = ?", (questao["id"],))


def guardar_teste(con, questao, codigo, agora):
    """Guarda o código que rodou e ainda não passou. Testar não é errar: isto não vira tentativa."""
    with con:
        con.execute("INSERT INTO rascunhos (questao_id, codigo, quando) VALUES (?, ?, ?) ON CONFLICT (questao_id)"
                    " DO UPDATE SET codigo = excluded.codigo, quando = excluded.quando",
                    (questao["id"], codigo, agora.isoformat()))


def rascunho(con, questao):
    return con.execute("SELECT * FROM rascunhos WHERE questao_id = ?", (questao,)).fetchone()


def dizer_o_erro(con, questao, tipo, agora):
    """O toque em "Não sabia o conteúdo", "Errei a conta"... Devolve False se não houve erro para marcar.

    No papel, completa a última tentativa. Em código não existe tentativa errada até você dizer
    que errou: se você testou depois da última tentativa, é aqui que ela nasce, uma por dia.
    """
    ultima, teste = next(iter(tentativas(con, questao["id"])), None), rascunho(con, questao["id"])
    errada = ultima is not None and ultima["resultado"] != "acertou"
    testou_depois = teste is not None and (ultima is None or teste["quando"] > ultima["quando"])
    if testou_depois and not (errada and ultima["quando"][:10] == agora.date().isoformat()):
        registrar(con, questao, "errou", agora, resposta=teste["codigo"], tipo_erro=tipo)
    elif errada:
        with con:
            con.execute("UPDATE tentativas SET tipo_erro = ? WHERE id = ?", (tipo, ultima["id"]))
    return errada or testou_depois


def tentativas(con, questao):
    return con.execute("SELECT * FROM tentativas WHERE questao_id = ? ORDER BY id DESC", (questao,)).fetchall()


def ligar(con, questao, conteudos):
    """Troca a lista de conteúdos de uma questão."""
    con.execute("DELETE FROM questao_conteudos WHERE questao_id = ?", (questao,))
    con.executemany("INSERT INTO questao_conteudos (questao_id, conteudo_id) VALUES (?, ?)",
                    [(questao, c) for c in dict.fromkeys(conteudos)])
