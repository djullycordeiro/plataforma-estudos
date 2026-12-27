"""As regras do plano, uma por uma."""
from datetime import date, timedelta

import pytest

from conftest import QUARTA
from estudos import plano

HOJE = QUARTA.date()


def criar(con, titulo="Tarefa", dia=None, **campos):
    campos = {"titulo": titulo, "dia": dia.isoformat() if dia else None, "criada_em": "x", **campos}
    with con:
        numero = con.execute(f"INSERT INTO tarefas ({', '.join(campos)}) VALUES ({', '.join('?' * len(campos))})",
                             list(campos.values())).lastrowid
    return plano.uma(con, HOJE, numero)


def frases(con, tarefa):
    return {o["acao"]: o["frase"] for o in plano.opcoes(con, QUARTA, tarefa)}


# ---------- a semana aprovada nas telas ----------

def test_opcoes_iguais_as_da_tela_aprovada(cheio):
    linux = plano.atrasadas(cheio, HOJE)[0]
    assert linux["titulo"] == "Linux"
    opcoes = plano.opcoes(cheio, QUARTA, linux)
    assert [(o["nome"], o["frase"]) for o in opcoes] == [
        ("Reduzir", "20 min hoje, às 20:30"), ("Manter", "quinta, às 18:00"),
        ("Adiar", "volta na próxima semana"), ("Cortar", "sai do plano")]


def test_total_da_semana(cheio):
    dias = plano.semana(cheio, HOJE, date(2027, 1, 11))
    assert [d["total"] for d in dias] == [150, 90, 230, 110, 105, 90, 0]
    assert [d["atrasado"] for d in dias] == [False, True, False, False, False, False, False]


# ---------- ordem de corte ----------

def test_prioridade_vem_antes_de_tudo(con):
    alta = criar(con, "alta", HOJE, prioridade=1)
    baixa = criar(con, "baixa", HOJE, prioridade=3)
    media = criar(con, "media", HOJE, prioridade=2)
    assert [t["titulo"] for t in plano.ordem_de_corte([alta, baixa, media], HOJE)] == ["baixa", "media", "alta"]


def test_quem_serve_a_mais_objetivos_fica_por_ultimo(con):
    trilhas = {l["nome"]: l["id"] for l in con.execute("SELECT id, nome FROM trilhas")}
    algoritmos = criar(con, "tres objetivos", HOJE, trilha_id=trilhas["Algoritmos"])
    sql = criar(con, "um objetivo", HOJE, trilha_id=trilhas["SQL"])
    assert plano.ordem_de_corte([algoritmos, sql], HOJE)[0]["titulo"] == "um objetivo"


def test_data_mais_proxima_protege_a_tarefa(con):
    perto = criar(con, "perto", HOJE, prazo="2027-01-15")
    longe = criar(con, "longe", HOJE, prazo="2027-03-01")
    sem = criar(con, "sem data", HOJE)
    assert [t["titulo"] for t in plano.ordem_de_corte([perto, longe, sem], HOJE)] == ["sem data", "longe", "perto"]


def test_prova_da_materia_conta_como_data(cheio):
    edo = plano.buscar(cheio, HOJE, "t.titulo = 'EDO'")[0]
    assert edo["proxima_data"] == "2027-01-26"
    assert plano.motivo_do_corte(edo, HOJE) == "prioridade média, serve a 1 objetivo, data em 13 dias"


# ---------- onde cabe ----------

def test_nunca_oferece_dia_sem_estudo(con):
    with con:
        con.execute("INSERT INTO compromissos (titulo, tipo, dia, dia_fim, sem_estudo)"
                    " VALUES ('Evento', 'evento', '2027-01-13', '2027-01-19', 1)")
    t = criar(con, "atrasada", date(2027, 1, 12), hora="09:00", minutos=60)
    opcoes = {o["acao"]: o for o in plano.opcoes(con, QUARTA, t)}
    assert opcoes["manter"]["dia"] == date(2027, 1, 20)
    assert opcoes["adiar"]["dia"] == date(2027, 1, 20)  # terça 19 está bloqueada, vai para a quarta


def test_a_noite_so_cabe_tarefa_leve(con):
    criar(con, "tarde cheia", HOJE, hora="17:00", minutos=110)  # termina às 18:50
    pesada, leve = 60, 20
    with con:  # disponibilidade folgada, para testar só a regra da noite
        con.executemany("INSERT INTO disponibilidade VALUES ('ferias', ?, 900)", [(d,) for d in range(7)])
    assert plano.encaixar(con, QUARTA, HOJE, pesada) is None
    assert plano.encaixar(con, QUARTA, HOJE, leve) == "19:00"


def test_nada_termina_depois_das_22h(con):
    criar(con, "noite", HOJE, hora="21:30", minutos=20)
    assert plano.encaixar(con, QUARTA, HOJE, 20) is None  # começaria às 22:00


def test_respeita_a_disponibilidade_informada(con):
    with con:
        con.executemany("INSERT INTO disponibilidade VALUES ('ferias', ?, 60)", [(d,) for d in range(7)])
    criar(con, "quarta", HOJE, hora="08:00", minutos=60)
    criar(con, "quinta", HOJE + timedelta(days=1), hora="08:00", minutos=40)
    t = criar(con, "atrasada", date(2027, 1, 12), hora="09:00", minutos=60)
    assert plano.procurar(con, QUARTA, t["falta"], t["hora"]) == (date(2027, 1, 15), "09:00")


def test_nao_deixa_nenhum_dia_mais_pesado_que_o_mais_cheio(cheio):
    """Sem disponibilidade informada, a quarta (230 min) é o teto."""
    assert plano.encaixar(cheio, QUARTA, date(2027, 1, 14), 60) == "18:00"
    assert plano.encaixar(cheio, QUARTA, date(2027, 1, 14), 125) is None


def test_desvia_de_compromisso_e_de_aula(con):
    with con:
        d = con.execute("INSERT INTO disciplinas (nome, apelido, situacao) VALUES ('X', 'X', 'cursando')").lastrowid
        con.execute("INSERT INTO aulas (disciplina_id, dia_semana, inicio, fim) VALUES (?, 3, '08:00', '10:00')", (d,))
        con.execute("INSERT INTO compromissos (titulo, tipo, dia, dia_fim, inicio, fim)"
                    " VALUES ('Consulta', 'outro', '2027-01-14', '2027-01-14', '10:00', '11:00')")
    quinta = date(2027, 1, 14)
    assert plano.encaixar(con, QUARTA, quinta, 50, "09:00") == "09:00"   # nas férias a aula não conta
    assert plano.encaixar(con, QUARTA, quinta, 50, "10:30") == "11:10"
    with con:
        con.execute("INSERT INTO ajustes VALUES ('modo', 'semestre')")
    assert plano.encaixar(con, QUARTA, quinta, 50, "09:00") == "11:10"


def test_de_madrugada_sugere_a_partir_das_7h(con):
    madrugada = QUARTA.replace(hour=1, minute=50)
    assert plano.encaixar(con, madrugada, madrugada.date(), 50) == "07:00"


def test_hoje_nunca_oferece_hora_que_ja_passou(con):
    assert plano.encaixar(con, QUARTA, HOJE, 30, "08:00") == "10:40"


# ---------- decidir ----------

@pytest.mark.parametrize("prioridade, esperada", [(1, "manter"), (2, "reduzir"), (3, "adiar")])
def test_recomendacao_segue_a_prioridade(con, prioridade, esperada):
    t = criar(con, "atrasada", date(2027, 1, 12), hora="09:00", minutos=60, prioridade=prioridade)
    assert plano.opcoes(con, QUARTA, t)[0]["acao"] == esperada


def test_tarefa_curta_nao_oferece_reduzir(con):
    t = criar(con, "curta", date(2027, 1, 12), minutos=15)
    assert "reduzir" not in frases(con, t)


@pytest.mark.parametrize("acao, dia, hora, minutos, situacao", [
    ("reduzir", "2027-01-13", "20:30", 20, "pendente"), ("manter", "2027-01-14", "18:00", 40, "pendente"),
    ("adiar", "2027-01-19", "10:00", 40, "pendente"), ("cortar", "2027-01-12", "10:00", 40, "cortada")])
def test_decidir_e_desfazer(cheio, acao, dia, hora, minutos, situacao):
    linux = plano.atrasadas(cheio, HOJE)[0]
    numero = plano.decidir(cheio, QUARTA, linux, acao)
    depois = plano.uma(cheio, HOJE, linux["id"])
    assert (depois["dia"], depois["hora"], depois["minutos"], depois["situacao"]) == (dia, hora, minutos, situacao)
    assert plano.desfazer(cheio, numero)
    volta = plano.uma(cheio, HOJE, linux["id"])
    assert (volta["dia"], volta["hora"], volta["minutos"], volta["situacao"]) == ("2027-01-12", "10:00", 40, "pendente")
    assert not plano.desfazer(cheio, numero)  # só vale uma vez


def test_decidir_nao_aceita_acao_inventada(cheio):
    linux = plano.atrasadas(cheio, HOJE)[0]
    assert plano.decidir(cheio, QUARTA, linux, "apagar tudo") is None


# ---------- mudar de dia ----------

def mudar(con, t, dia):
    """Muda e devolve (dia, hora, minutos) de depois, ou None se não deu."""
    if plano.mudar_de_dia(con, QUARTA, t, dia) is None:
        return None
    depois = plano.uma(con, HOJE, t["id"])
    return depois["dia"], depois["hora"], depois["minutos"]


def test_mudar_de_dia_guarda_a_hora_quando_ela_cabe(con):
    t = criar(con, "de ontem", date(2027, 1, 12), hora="15:00", minutos=30)
    assert mudar(con, t, date(2027, 1, 15)) == ("2027-01-15", "15:00", 30)


def test_mudar_para_dia_cheio_respeita_a_escolha_e_tira_a_hora(con):
    plano.guardar_disponibilidade(con, "ferias", [60] * 7, {}, usar=True)
    criar(con, "já estava", date(2027, 1, 14), hora="15:00", minutos=60)
    t = criar(con, "de ontem", date(2027, 1, 12), hora="15:00", minutos=30)
    assert plano.encaixar(con, QUARTA, date(2027, 1, 14), 30) is None
    assert mudar(con, t, date(2027, 1, 14)) == ("2027-01-14", None, 30)


def test_mudar_de_dia_so_aceita_dia_que_serve(cheio):
    linux = plano.atrasadas(cheio, HOJE)[0]
    with cheio:
        cheio.execute("INSERT INTO compromissos (titulo, tipo, dia, dia_fim, sem_estudo) VALUES ('Evento', 'evento', '2027-01-16', '2027-01-16', 1)")
    for dia in (date(2027, 1, 11), date(2027, 1, 12), date(2027, 1, 16), None):  # passado, o mesmo dia, sem estudo e nenhum
        assert mudar(cheio, linux, dia) is None, dia
    feita = plano.buscar(cheio, HOJE, "t.situacao = 'feita'")[0]
    assert mudar(cheio, feita, date(2027, 1, 15)) is None
    assert cheio.execute("SELECT COUNT(*) FROM historico").fetchone()[0] == 0


def test_o_que_foi_estudado_conta_na_reducao(con):
    """Estudou 20 de 60: faltam 40, a metade é 20, e o total planejado vira 40."""
    t = criar(con, "meio feita", date(2027, 1, 12), hora="09:00", minutos=60, situacao="andamento")
    with con:
        con.execute("INSERT INTO sessoes (tarefa_id, inicio, fim, meta, segundos, situacao)"
                    " VALUES (?, 'x', 'x', 3600, 1200, 'interrompida')", (t["id"],))
    t = plano.uma(con, HOJE, t["id"])
    assert t["falta"] == 40
    reduzir = next(o for o in plano.opcoes(con, QUARTA, t) if o["acao"] == "reduzir")
    assert reduzir["minutos"] == 40 and reduzir["frase"].startswith("20 min")