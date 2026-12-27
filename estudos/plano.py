"""As regras do plano: o que falta, o que atrasou, onde cabe e o que cortar primeiro.

Nada aqui sabe o que é uma página. As funções recebem o banco e a hora e devolvem
dados simples. Por isso dá para testar cada regra sozinha, em testes/test_plano.py.
"""
import json
from datetime import date, timedelta

from . import datas

COMECO_DO_DIA = 7 * 60  # nada é sugerido antes das 7h
NOITE = 19 * 60         # a partir das 19h, só tarefa leve
FIM_DO_DIA = 22 * 60    # nada termina depois das 22h
LEVE = 30               # até 30 minutos conta como tarefa leve
RESPIRO = 10            # minutos livres entre uma tarefa e a próxima

PRIORIDADES = {1: "alta", 2: "média", 3: "baixa"}
MODOS = {"ferias": "Férias", "semestre": "Semestre sem estágio", "estagio": "Semestre com estágio"}

# Uma tarefa com tudo o que as telas precisam saber dela
TAREFAS = """
SELECT t.*,
       COALESCE(d.apelido, r.apelido, '') AS origem,
       COALESCE(d.faculdade + d.estagio + d.mfp, r.faculdade + r.estagio + r.mfp, 0) AS objetivos,
       (SELECT COALESCE(SUM(s.segundos), 0) / 60 FROM sessoes s
         WHERE s.tarefa_id = t.id AND s.situacao <> 'aberta') AS estudados,
       EXISTS (SELECT 1 FROM sessoes s WHERE s.tarefa_id = t.id AND s.situacao = 'aberta') AS em_foco,
       (SELECT MIN(c.dia) FROM compromissos c
         WHERE c.tipo IN ('prova', 'prazo') AND c.dia >= :hoje
           AND (c.disciplina_id = t.disciplina_id OR c.trilha_id = t.trilha_id)) AS proxima_data
  FROM tarefas t
  LEFT JOIN disciplinas d ON d.id = t.disciplina_id
  LEFT JOIN trilhas r ON r.id = t.trilha_id
"""


# ---------- buscar ----------

def buscar(con, hoje, onde="1 = 1", **valores):
    """Tarefas que passam no filtro, em ordem de dia e hora.

    "onde" é sempre um texto escrito aqui no código. O que vem da pessoa entra só
    em "valores", que o SQLite trata como dado e nunca como comando.
    """
    ordem = "ORDER BY t.dia IS NULL, t.dia, t.hora IS NULL, t.hora, t.id"
    linhas = con.execute(f"{TAREFAS} WHERE {onde} {ordem}", {"hoje": hoje.isoformat(), **valores})
    return [_completar(dict(linha), hoje) for linha in linhas]


def _completar(t, hoje):
    t["data"] = datas.ler_dia(t["dia"])
    aberta = t["situacao"] in ("pendente", "andamento")
    t["falta"] = max(5, t["minutos"] - t["estudados"]) if aberta else 0
    # Com o cronômetro aberto ela não está atrasada: você está nela, mesmo que o dia marcado já tenha passado
    t["atrasada"] = bool(aberta and t["data"] and t["data"] < hoje and not t["em_foco"])
    return t


def uma(con, hoje, numero):
    achadas = buscar(con, hoje, "t.id = :id", id=numero)
    return achadas[0] if achadas else None


def do_dia(con, hoje, dia):
    return buscar(con, hoje, "t.dia = :dia AND t.situacao <> 'cortada'", dia=dia.isoformat())


def semana(con, hoje, segunda):
    """Os sete dias, cada um com suas tarefas e o total planejado."""
    fim = segunda + timedelta(days=6)
    tarefas = buscar(con, hoje, "t.dia BETWEEN :ini AND :fim AND t.situacao <> 'cortada'",
                     ini=segunda.isoformat(), fim=fim.isoformat())
    dias = []
    for i in range(7):
        dia = segunda + timedelta(days=i)
        do = [t for t in tarefas if t["data"] == dia]
        dias.append({
            "dia": dia, "curto": datas.DIAS_CURTOS[i], "tarefas": do, "hoje": dia == hoje,
            "total": sum(t["minutos"] for t in do),
            "atrasado": any(t["atrasada"] for t in do),
            "limite": capacidade(con, dia), "compromissos": compromissos(con, dia),
        })
    return dias


def peso(dia):
    """Quanto o dia ocupa na janela da Semana. Tarefa curta conta um pouco mais, para o nome caber."""
    return sum(max(t["minutos"], 24) for t in dia["tarefas"]) + 30 * len(dia["compromissos"]) + 10


def nome_curto(t, limite=18):
    """O nome da tarefa no título grande. Se for comprido, usa a matéria ou a trilha."""
    if len(t["titulo"]) <= limite:
        return t["titulo"]
    return t["origem"] or t["titulo"][: limite - 1].rstrip() + "…"


# ---------- ordem de corte ----------

def chave_de_corte(t, hoje):
    """Quem tem a chave menor é cortado primeiro. As regras, nesta ordem:

    1. prioridade baixa sai antes da média, que sai antes da alta;
    2. entre iguais, sai quem serve a menos objetivos;
    3. depois, quem tem a data importante mais longe (ou não tem data);
    4. por último, quem está mais longe no calendário.
    """
    nunca = date.max
    importante = min(datas.ler_dia(t["prazo"]) or nunca, datas.ler_dia(t["proxima_data"]) or nunca)
    marcada = t["data"] or nunca
    return (-t["prioridade"], t["objetivos"], -(importante - hoje).days, -(marcada - hoje).days)


def ordem_de_corte(tarefas, hoje):
    return sorted(tarefas, key=lambda t: chave_de_corte(t, hoje))


def motivo_do_corte(t, hoje):
    """Por que ela está nessa posição, em poucas palavras."""
    partes = [f"prioridade {PRIORIDADES[t['prioridade']]}"]
    if t["objetivos"]:
        partes.append(f"serve a {t['objetivos']} objetivo" + ("s" if t["objetivos"] > 1 else ""))
    proximas = [d for d in (datas.ler_dia(t["prazo"]), datas.ler_dia(t["proxima_data"])) if d]
    if proximas:
        partes.append(f"data {datas.distancia(min(proximas), hoje)}")
    return ", ".join(partes)


def atrasadas(con, hoje):
    """O que passou do dia sem ser feito, do mais importante para o menos."""
    antigas = buscar(con, hoje, "t.dia < :hoje AND t.situacao IN ('pendente', 'andamento')")
    return ordem_de_corte([t for t in antigas if t["atrasada"]], hoje)[::-1]


# ---------- onde cabe ----------

def modo_atual(con):
    linha = con.execute("SELECT valor FROM ajustes WHERE chave = 'modo'").fetchone()
    return linha["valor"] if linha else "ferias"


def capacidade(con, dia):
    """Minutos de estudo informados para esse dia da semana, ou None se ainda não informou."""
    linha = con.execute("SELECT minutos FROM disponibilidade WHERE modo = ? AND dia_semana = ?",
                        (modo_atual(con), dia.weekday())).fetchone()
    return linha["minutos"] if linha else None


def horas_de_comecar(con, modo):
    """As horas em que você costuma começar: {"comeco": durante a semana, "comeco_fds": no fim de semana}."""
    valores = dict(con.execute("SELECT chave, valor FROM ajustes").fetchall())
    return {campo: valores.get(f"{campo}_{modo}", "") for campo in ("comeco", "comeco_fds")}


def hora_de_comecar(con, dia):
    """A hora de começar nesse dia, ou None se não informou. Sábado e domingo podem ter a própria."""
    horas = horas_de_comecar(con, modo_atual(con))
    return (horas["comeco_fds"] if dia.weekday() >= 5 else "") or horas["comeco"] or None


def guardar_disponibilidade(con, modo, dias, horas, usar=False):
    """Troca os minutos de cada dia e as horas de começar de um modo. "usar" faz dele o modo atual."""
    ajustes = {f"{campo}_{modo}": hora for campo, hora in horas.items()} | ({"modo": modo} if usar else {})
    with con:
        con.execute("DELETE FROM disponibilidade WHERE modo = ?", (modo,))
        con.executemany("INSERT INTO disponibilidade (modo, dia_semana, minutos) VALUES (?, ?, ?)",
                        [(modo, i, m) for i, m in enumerate(dias) if m is not None])
        for chave, valor in ajustes.items():
            con.execute("DELETE FROM ajustes WHERE chave = ?", (chave,))
            if valor:
                con.execute("INSERT INTO ajustes (chave, valor) VALUES (?, ?)", (chave, valor))


def compromissos(con, dia):
    """Provas, prazos e eventos desse dia, inclusive os que duram vários dias."""
    return con.execute("SELECT * FROM compromissos WHERE :d BETWEEN dia AND dia_fim ORDER BY inicio IS NOT NULL, inicio",
                       {"d": dia.isoformat()}).fetchall()


def aulas(con, dia):
    """Aulas desse dia da semana, só das matérias em curso. Nas férias não há aula."""
    if modo_atual(con) == "ferias":
        return []
    return con.execute("SELECT a.*, d.nome FROM aulas a JOIN disciplinas d ON d.id = a.disciplina_id"
                       " WHERE d.situacao = 'cursando' AND a.dia_semana = ? ORDER BY a.inicio", (dia.weekday(),)).fetchall()


def proxima_prova(con, hoje):
    """A próxima prova ou prazo da agenda, para a contagem regressiva."""
    return con.execute("SELECT * FROM compromissos WHERE tipo IN ('prova', 'prazo') AND dia >= ? ORDER BY dia, inicio LIMIT 1",
                       (hoje.isoformat(),)).fetchone()


def motivo_sem_estudo(con, dia):
    """O compromisso que bloqueia o dia ("não planejar estudo"), ou None."""
    return con.execute("SELECT * FROM compromissos WHERE sem_estudo = 1 AND :d BETWEEN dia AND dia_fim",
                       {"d": dia.isoformat()}).fetchone()


def sem_estudo(con, dia):
    return motivo_sem_estudo(con, dia) is not None


def ocupados(con, hoje, dia):
    """Intervalos já tomados nesse dia: tarefas com hora, compromissos e aulas."""
    partes = [(datas.em_minutos(t["hora"]), datas.em_minutos(t["hora"]) + t["minutos"])
              for t in do_dia(con, hoje, dia) if t["hora"]]
    marcados = [c for c in compromissos(con, dia) if c["inicio"] and c["fim"]]
    partes += [(datas.em_minutos(m["inicio"]), datas.em_minutos(m["fim"])) for m in marcados + aulas(con, dia)]
    return sorted(partes)


def encaixar(con, agora, dia, minutos, preferida=None):
    """Hora em que a tarefa cabe nesse dia. "" = cabe, mas sem hora marcada. None = não cabe."""
    hoje = agora.date()
    if sem_estudo(con, dia):
        return None

    # 1. O dia aguenta mais isso?
    tarefas = do_dia(con, hoje, dia)
    carga = sum(t["minutos"] for t in tarefas)
    limite = capacidade(con, dia)
    if limite is None and minutos > LEVE:
        # Sem disponibilidade informada: nenhum dia pode passar do dia mais cheio desta semana.
        limite = max(d["total"] for d in semana(con, hoje, datas.segunda_de(hoje)))
        limite = max(limite, minutos)
    if limite is not None and carga + minutos > limite:
        return None

    # 2. A que horas? Depois da última tarefa do dia, ou na hora que ela já tinha.
    fins = [datas.em_minutos(t["hora"]) + t["minutos"] for t in tarefas if t["hora"]]
    if fins:
        inicio = max(fins) + RESPIRO
    elif preferida:
        inicio = datas.em_minutos(preferida)
    elif dia == hoje:
        inicio = COMECO_DO_DIA
    else:
        return ""
    if dia == hoje:
        agora_min = agora.hour * 60 + agora.minute
        inicio = max(inicio, -(-(agora_min + 1) // 10) * 10)   # próximo múltiplo de 10

    # 3. Pula o que já está ocupado e respeita a noite.
    for comeco, fim in ocupados(con, hoje, dia):
        if inicio < fim and inicio + minutos > comeco:
            inicio = fim + RESPIRO
    ultimo = FIM_DO_DIA if minutos <= LEVE else NOITE
    return datas.em_hora(inicio) if inicio + minutos <= ultimo else None


def procurar(con, agora, minutos, preferida):
    """O primeiro dia, de hoje até daqui a uma semana, em que a tarefa cabe."""
    for i in range(8):
        dia = agora.date() + timedelta(days=i)
        hora = encaixar(con, agora, dia, minutos, preferida)
        if hora is not None:
            return dia, hora
    return None


# ---------- decidir o que atrasou ----------

RECOMENDADA = {1: "manter", 2: "reduzir", 3: "adiar"}  # pela prioridade da tarefa
PODE_VOLTAR = ("dia", "hora", "minutos", "situacao", "titulo", "conteudo_id", "no_fim", "descricao", "categoria", "prioridade")


def opcoes(con, agora, t):
    """As saídas para uma tarefa que não foi feita, com a recomendada em primeiro."""
    hoje = agora.date()

    def quando(dia, hora):
        nome = "hoje" if dia == hoje else datas.DIAS[dia.weekday()]
        return f"{nome}, às {hora}" if hora else nome

    saidas = {}
    achado = procurar(con, agora, t["falta"], t["hora"])
    if achado:
        saidas["manter"] = {"nome": "Manter", "frase": quando(*achado),
                            "dia": achado[0], "hora": achado[1], "minutos": t["minutos"]}

    metade = max(15, round(t["falta"] / 10) * 5)  # metade do que falta, de 5 em 5 minutos
    achado = procurar(con, agora, metade, t["hora"]) if metade < t["falta"] else None
    if achado:
        saidas["reduzir"] = {"nome": "Reduzir", "frase": f"{metade} min {quando(*achado)}",
                             "dia": achado[0], "hora": achado[1], "minutos": t["estudados"] + metade}

    proxima = datas.segunda_de(hoje) + timedelta(days=7)
    for i in range(7 if t["data"] else 0):
        dia = proxima + timedelta(days=(t["data"].weekday() + i) % 7)
        if not sem_estudo(con, dia):
            saidas["adiar"] = {"nome": "Adiar", "frase": "volta na próxima semana",
                               "dia": dia, "hora": t["hora"] or "", "minutos": t["minutos"]}
            break

    saidas["cortar"] = {"nome": "Cortar", "frase": "sai do plano"}

    preferida = RECOMENDADA[t["prioridade"]]
    ordem = sorted(saidas, key=lambda acao: acao != preferida)
    return [{"acao": acao, **saidas[acao]} for acao in ordem]


def decidir(con, agora, t, acao):
    """Aplica a escolha e guarda como a tarefa era antes. Devolve o número para desfazer, ou None."""
    escolha = next((o for o in opcoes(con, agora, t) if o["acao"] == acao), None)
    if escolha is None:
        return None
    with con:
        if acao == "cortar":
            con.execute("UPDATE tarefas SET situacao = 'cortada' WHERE id = ?", (t["id"],))
        else:
            con.execute("UPDATE tarefas SET dia = ?, hora = ?, minutos = ? WHERE id = ?",
                        (escolha["dia"].isoformat(), escolha["hora"] or None, escolha["minutos"], t["id"]))
        return _anotar(con, agora, t, acao)


def aceita(con, hoje, dia):
    """Dá para passar uma tarefa para esse dia? Só de hoje em diante, e fora dos dias marcados como sem estudo."""
    return dia >= hoje and not sem_estudo(con, dia)


def mudar_de_dia(con, agora, t, dia):
    """Passa a tarefa para o dia que você escolheu. Devolve o número para desfazer, ou None se não dá.

    A escolha é sua: se o dia já está cheio, a tarefa entra assim mesmo, só que sem hora marcada.
    """
    if not t["falta"] or dia is None or dia == t["data"] or not aceita(con, agora.date(), dia):
        return None
    hora = encaixar(con, agora, dia, t["falta"], t["hora"]) or None
    with con:
        con.execute("UPDATE tarefas SET dia = ?, hora = ? WHERE id = ?", (dia.isoformat(), hora, t["id"]))
        return _anotar(con, agora, t, "manter")  # continua no plano, só que em outro dia


def _anotar(con, agora, t, acao):
    """Guarda como a tarefa era antes da mudança e devolve o número para desfazer."""
    antes = {c: t[c] for c in ("dia", "hora", "minutos", "situacao")}
    return con.execute("INSERT INTO historico (quando, tarefa_id, acao, antes) VALUES (?, ?, ?, ?)",
                       (agora.isoformat(), t["id"], acao, json.dumps(antes))).lastrowid


def desfazer(con, numero):
    """Devolve a tarefa ao que era. Só vale uma vez para cada mudança."""
    h = con.execute("SELECT * FROM historico WHERE id = ? AND desfeito = 0", (numero,)).fetchone()
    if h is None:
        return False
    antes = json.loads(h["antes"])  # só as colunas que a mudança trocou
    colunas = [c for c in PODE_VOLTAR if c in antes]
    with con:
        con.execute(f"UPDATE tarefas SET {', '.join(f'{c} = ?' for c in colunas)} WHERE id = ?",
                    (*(antes[c] for c in colunas), h["tarefa_id"]))
        con.execute("UPDATE historico SET desfeito = 1 WHERE id = ?", (numero,))
    return True


# ---------- progresso ----------


def estudado_entre(con, inicio, fim):
    """Minutos estudados de verdade entre dois dias, por disciplina ou trilha, do maior para o menor."""
    return con.execute("""
        SELECT COALESCE(d.apelido, r.apelido, 'Outras') AS nome, SUM(s.segundos) / 60 AS minutos
          FROM sessoes s
          JOIN tarefas t ON t.id = s.tarefa_id
          LEFT JOIN disciplinas d ON d.id = t.disciplina_id
          LEFT JOIN trilhas r ON r.id = t.trilha_id
         WHERE s.situacao <> 'aberta' AND substr(s.inicio, 1, 10) BETWEEN ? AND ?
         GROUP BY 1 HAVING SUM(s.segundos) >= 60 ORDER BY 2 DESC""",
                       (inicio.isoformat(), fim.isoformat())).fetchall()


def contato(con, hoje, dias=14):
    """Minutos estudados por disciplina em cada um dos últimos dias: {disciplina: {dia: minutos}}."""
    desde = hoje - timedelta(days=dias - 1)
    linhas = con.execute(
        "SELECT t.disciplina_id AS d, substr(s.inicio, 1, 10) AS dia, SUM(s.segundos) / 60 AS minutos"
        "  FROM sessoes s JOIN tarefas t ON t.id = s.tarefa_id"
        " WHERE t.disciplina_id IS NOT NULL AND s.situacao <> 'aberta' AND substr(s.inicio, 1, 10) >= ?"
        " GROUP BY 1, 2", (desde.isoformat(),))
    mapa = {}
    for l in linhas:
        mapa.setdefault(l["d"], {})[l["dia"]] = l["minutos"]
    return mapa


def estudado(con, coluna):
    """Total de minutos e último dia de contato, por disciplina ou por trilha."""
    assert coluna in ("disciplina_id", "trilha_id")
    linhas = con.execute(
        f"SELECT t.{coluna} AS id, SUM(s.segundos) / 60 AS minutos, MAX(substr(s.inicio, 1, 10)) AS ultimo"
        f"  FROM sessoes s JOIN tarefas t ON t.id = s.tarefa_id"
        f" WHERE t.{coluna} IS NOT NULL AND s.situacao <> 'aberta' AND s.segundos > 0 GROUP BY 1")
    return {l["id"]: {"minutos": l["minutos"], "ultimo": datas.ler_dia(l["ultimo"])} for l in linhas}
