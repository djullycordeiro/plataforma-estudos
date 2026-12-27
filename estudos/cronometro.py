"""O cronômetro. Quem conta o tempo é o servidor, não a página.

O banco guarda quantos segundos já foram contados e desde quando o relógio está
rodando. Por isso dá para atualizar a página, fechar o navegador ou trocar de
aparelho sem perder nada.

A sessão pode ser dividida em ciclos, no método Pomodoro: um tempo de foco, uma pausa curta, outro
foco... e, de vez em quando, uma pausa longa. "alvo" diz onde o ciclo de agora acaba. Só o tempo de
foco é contado como estudo.
"""
from datetime import datetime, timedelta
from math import ceil

# O que dá para mudar em Ajustes, com o valor de quem nunca mexeu: 25 minutos, 5 e 15 é o Pomodoro clássico
PADRAO = {"ligado": 1, "foco": 25, "pausa": 5, "pausa_longa": 15, "ciclos": 4, "som": 1, "avisos": 0}
LIMITES = {"foco": (5, 120), "pausa": (1, 60), "pausa_longa": (1, 120), "ciclos": (2, 12)}
SOBRA = 10 * 60  # não vale parar se depois da pausa faltariam menos de 10 minutos: o ciclo vai até o fim


def pomodoro(con):
    """A duração do foco e das pausas, como estão em Ajustes."""
    guardados = con.execute("SELECT chave, valor FROM ajustes WHERE chave LIKE 'pomodoro~_%' ESCAPE '~'")
    return PADRAO | {l["chave"].removeprefix("pomodoro_"): int(l["valor"]) for l in guardados}


def guardar_pomodoro(con, valores):
    with con:
        con.executemany("INSERT INTO ajustes (chave, valor) VALUES (?, ?)"
                        " ON CONFLICT (chave) DO UPDATE SET valor = excluded.valor",
                        [(f"pomodoro_{nome}", str(int(valor))) for nome, valor in valores.items() if nome in PADRAO])


def _fim_do_ciclo(segundos, meta, p):
    """Em que segundo da sessão acaba o ciclo que começa agora."""
    alvo = segundos + p["foco"] * 60
    return meta if not p["ligado"] or meta - alvo < SOBRA else alvo


def aberta(con):
    """A sessão que está aberta agora, se houver. O banco só deixa existir uma."""
    linha = con.execute("SELECT * FROM sessoes WHERE situacao = 'aberta'").fetchone()
    return dict(linha) if linha else None


def em_dia(con, agora):
    """A sessão aberta, já em pausa se o ciclo acabou enquanto ninguém olhava.

    A pausa começa no instante em que o ciclo acabou, e não quando a página foi aberta de novo.
    """
    s = aberta(con)
    if s and s["rodando_desde"] and s["alvo"] and s["alvo"] < s["meta"] and contados(s, agora) >= s["alvo"]:
        p, ciclos = pomodoro(con), s["ciclos"] + 1
        longa = ciclos % p["ciclos"] == 0
        acabou = datetime.fromisoformat(s["rodando_desde"]) + timedelta(seconds=s["alvo"] - s["segundos"])
        ate = acabou + timedelta(minutes=p["pausa_longa" if longa else "pausa"])
        with con:
            con.execute("UPDATE sessoes SET segundos = alvo, rodando_desde = NULL, ciclos = ?, pausa_ate = ?, pausa_longa = ?"
                        " WHERE id = ?", (ciclos, ate.isoformat(), int(longa), s["id"]))
        return aberta(con)
    return s


def fase(con, sessao, agora):
    """O que a tela de foco mostra: em que fase está, quantos segundos faltam nela e em qual ciclo.

    foco: contando. pausa: descansando entre ciclos. volta: a pausa acabou e o foco espera por você.
    parada: você apertou Pausar.
    """
    p, feito = pomodoro(con), contados(sessao, agora)
    alvo = sessao["alvo"] or sessao["meta"]
    if sessao["pausa_ate"]:
        falta = (datetime.fromisoformat(sessao["pausa_ate"]) - agora).total_seconds()
        proximo = _fim_do_ciclo(feito, sessao["meta"], p) - feito
        nome, restam = ("pausa", ceil(falta)) if falta > 0 else ("volta", proximo)
    else:
        nome, restam = "foco" if sessao["rodando_desde"] else "parada", alvo - feito
    # Quantos ciclos a sessão vai ter: os que já foram, o de agora e os que ainda cabem
    total, ate = sessao["ciclos"], feito if sessao["pausa_ate"] else alvo
    if not sessao["pausa_ate"]:
        total += 1
    while ate < sessao["meta"]:
        ate, total = _fim_do_ciclo(ate, sessao["meta"], p), total + 1
    return {"nome": nome, "restam": restam, "contados": feito, "ultimo": alvo >= sessao["meta"] and not sessao["pausa_ate"],
            "longa": bool(sessao["pausa_longa"]), "ciclo": min(sessao["ciclos"] + (not sessao["pausa_ate"]), total), "total": total}


def contados(sessao, agora):
    """Segundos estudados até agora.

    Para no fim do ciclo e na meta: se o relógio ficar ligado por esquecimento, o tempo a mais não conta.
    """
    total = sessao["segundos"]
    if sessao["rodando_desde"]:
        total += (agora - datetime.fromisoformat(sessao["rodando_desde"])).total_seconds()
    return int(max(0, min(total, sessao["alvo"] or sessao["meta"])))


def comecar(con, tarefa, agora):
    """Abre a sessão com o tempo que ainda falta da tarefa. Não abre uma segunda."""
    if aberta(con):
        return False
    with con:
        meta = tarefa["falta"] * 60
        con.execute("INSERT INTO sessoes (tarefa_id, inicio, meta, alvo, rodando_desde) VALUES (?, ?, ?, ?, ?)",
                    (tarefa["id"], agora.isoformat(), meta, _fim_do_ciclo(0, meta, pomodoro(con)), agora.isoformat()))
        con.execute("UPDATE tarefas SET situacao = 'andamento' WHERE id = ?", (tarefa["id"],))
        if tarefa["conteudo_id"]:
            con.execute("UPDATE conteudos SET situacao = 'estudando' WHERE id = ? AND situacao = 'novo'",
                        (tarefa["conteudo_id"],))
    return True


def pausar(con, sessao, agora):
    if sessao["rodando_desde"]:
        with con:
            con.execute("UPDATE sessoes SET segundos = ?, rodando_desde = NULL WHERE id = ?",
                        (contados(sessao, agora), sessao["id"]))


def retomar(con, sessao, agora):
    """Volta a contar. Depois de uma pausa entre ciclos, começa o ciclo seguinte; vale também para pular a pausa."""
    if not sessao["rodando_desde"]:
        alvo = sessao["alvo"]
        if sessao["pausa_ate"] or alvo is None:  # sem alvo: a sessão foi aberta antes de existirem os ciclos
            alvo = _fim_do_ciclo(sessao["segundos"], sessao["meta"], pomodoro(con))
        with con:
            con.execute("UPDATE sessoes SET rodando_desde = ?, alvo = ?, pausa_ate = NULL, pausa_longa = 0 WHERE id = ?",
                        (agora.isoformat(), alvo, sessao["id"]))


def encerrar(con, sessao, agora, terminou):
    """Fecha a sessão. Só vira "concluída" quem terminou; o resto fica como interrompida."""
    segundos = contados(sessao, agora)
    with con:
        if not segundos and not terminou:
            con.execute("DELETE FROM sessoes WHERE id = ?", (sessao["id"],))  # abriu sem querer
        else:
            inteiro = segundos >= sessao["meta"]  # o último ciclo também foi até o fim
            con.execute("UPDATE sessoes SET segundos = ?, rodando_desde = NULL, pausa_ate = NULL, fim = ?, situacao = ?,"
                        " ciclos = ciclos + ? WHERE id = ?",
                        (segundos, agora.isoformat(), "concluida" if terminou else "interrompida", inteiro, sessao["id"]))
        if terminou:
            con.execute("UPDATE tarefas SET situacao = 'feita', feita_em = ? WHERE id = ?",
                        (agora.isoformat(), sessao["tarefa_id"]))
        elif not con.execute("SELECT 1 FROM sessoes WHERE tarefa_id = ?", (sessao["tarefa_id"],)).fetchone():
            con.execute("UPDATE tarefas SET situacao = 'pendente' WHERE id = ?", (sessao["tarefa_id"],))
    return segundos


def marcar_feita(con, tarefa, minutos, agora):
    """Para quem estudou sem o cronômetro: registra os minutos informados à mão."""
    with con:
        if minutos:
            con.execute("INSERT INTO sessoes (tarefa_id, inicio, fim, meta, segundos, situacao, origem)"
                        " VALUES (?, ?, ?, ?, ?, 'concluida', 'manual')",
                        (tarefa["id"], agora.isoformat(), agora.isoformat(), minutos * 60, minutos * 60))
        con.execute("UPDATE tarefas SET situacao = 'feita', feita_em = ? WHERE id = ?",
                    (agora.isoformat(), tarefa["id"]))
        if tarefa["conteudo_id"]:
            con.execute("UPDATE conteudos SET situacao = 'estudando' WHERE id = ? AND situacao = 'novo'",
                        (tarefa["conteudo_id"],))


def reabrir(con, tarefa, apagar_digitado=True):
    """Volta a tarefa para pendente. O tempo do cronômetro fica; o digitado à mão some, a não ser que se peça para ficar."""
    with con:
        if apagar_digitado:
            con.execute("DELETE FROM sessoes WHERE tarefa_id = ? AND origem = 'manual'", (tarefa["id"],))
        resta = con.execute("SELECT 1 FROM sessoes WHERE tarefa_id = ?", (tarefa["id"],)).fetchone()
        con.execute("UPDATE tarefas SET situacao = ?, feita_em = NULL WHERE id = ?",
                    ("andamento" if resta else "pendente", tarefa["id"]))
