"""O cronômetro: conta certo, para na meta e não confunde sessão aberta com concluída."""
from datetime import timedelta

import pytest

from conftest import QUARTA
from estudos import cronometro, plano

HOJE = QUARTA.date()


@pytest.fixture
def busca(cheio):
    return plano.buscar(cheio, HOJE, "t.titulo = 'Busca binária'")[0]


def depois(minutos):
    return QUARTA + timedelta(minutes=minutos)


def situacao(con, tarefa):
    return plano.uma(con, HOJE, tarefa["id"])["situacao"]


def test_conta_pausa_e_retoma(cheio, busca):
    cronometro.comecar(cheio, busca, QUARTA)
    assert cronometro.contados(cronometro.aberta(cheio), depois(10)) == 600
    cronometro.pausar(cheio, cronometro.aberta(cheio), depois(10))
    assert cronometro.contados(cronometro.aberta(cheio), depois(40)) == 600        # parada não conta
    cronometro.retomar(cheio, cronometro.aberta(cheio), depois(40))
    assert cronometro.contados(cronometro.aberta(cheio), depois(45)) == 900


@pytest.mark.parametrize("ciclos, minutos", [(1, 25), (0, 60)])
def test_relogio_esquecido_para_no_fim_do_ciclo_ou_na_meta(cheio, busca, ciclos, minutos):
    cronometro.guardar_pomodoro(cheio, {"ligado": ciclos})
    cronometro.comecar(cheio, busca, QUARTA)
    assert cronometro.contados(cronometro.aberta(cheio), depois(600)) == minutos * 60


def test_so_existe_uma_sessao_aberta(cheio, busca):
    assert cronometro.comecar(cheio, busca, QUARTA)
    outra = plano.buscar(cheio, HOJE, "t.titulo = 'Estatística' AND t.situacao = 'pendente'")[0]
    assert not cronometro.comecar(cheio, outra, QUARTA)
    assert situacao(cheio, outra) == "pendente"


def test_encerrar_sem_terminar_nao_conclui(cheio, busca):
    cronometro.comecar(cheio, busca, QUARTA)
    cronometro.encerrar(cheio, cronometro.aberta(cheio), depois(20), terminou=False)
    t = plano.uma(cheio, HOJE, busca["id"])
    assert (t["situacao"], t["estudados"], t["falta"]) == ("andamento", 20, 40)
    sessao = cheio.execute("SELECT situacao FROM sessoes ORDER BY id DESC").fetchone()
    assert sessao["situacao"] == "interrompida"


def test_encerrar_terminando_conclui_com_o_tempo_real(cheio, busca):
    cronometro.guardar_pomodoro(cheio, {"ligado": 0})
    cronometro.comecar(cheio, busca, QUARTA)
    cronometro.encerrar(cheio, cronometro.aberta(cheio), depois(35), terminou=True)
    t = plano.uma(cheio, HOJE, busca["id"])
    assert (t["situacao"], t["estudados"], t["falta"]) == ("feita", 35, 0)
    assert cronometro.aberta(cheio) is None


def test_abrir_sem_querer_nao_deixa_rastro(cheio, busca):
    antes = cheio.execute("SELECT COUNT(*) FROM sessoes").fetchone()[0]
    cronometro.comecar(cheio, busca, QUARTA)
    cronometro.encerrar(cheio, cronometro.aberta(cheio), QUARTA, terminou=False)
    assert cheio.execute("SELECT COUNT(*) FROM sessoes").fetchone()[0] == antes
    assert situacao(cheio, busca) == "pendente"


def test_marcar_a_mao_e_reabrir(cheio, busca):
    cronometro.marcar_feita(cheio, busca, 45, QUARTA)
    assert plano.uma(cheio, HOJE, busca["id"])["estudados"] == 45
    cronometro.reabrir(cheio, busca)
    t = plano.uma(cheio, HOJE, busca["id"])
    assert (t["situacao"], t["estudados"]) == ("pendente", 0)


def test_estudar_acende_o_conteudo_como_em_andamento(cheio, busca):
    cronometro.comecar(cheio, busca, QUARTA)
    c = cheio.execute("SELECT situacao FROM conteudos WHERE id = ?", (busca["conteudo_id"],)).fetchone()
    assert c["situacao"] == "estudando"


# ---------- ciclos ----------

def fase(con, minutos):
    agora = depois(minutos)
    f = cronometro.fase(con, cronometro.em_dia(con, agora), agora)
    return f["nome"], f["restam"], f["ciclo"], f["total"]


def test_ciclos_foco_pausa_e_volta(cheio, busca):
    """Uma hora vira 25 de foco, 5 de pausa e 35 de foco: os 10 que sobrariam entram no último."""
    cronometro.guardar_pomodoro(cheio, {"foco": 27})  # 60 = 27 + 33, porque sobrariam 6
    cronometro.comecar(cheio, busca, QUARTA)
    assert fase(cheio, 0) == ("foco", 27 * 60, 1, 2)
    assert fase(cheio, 28) == ("pausa", 4 * 60, 1, 2)    # a pausa começou no minuto 27, e não quando a página abriu
    assert fase(cheio, 90) == ("volta", 33 * 60, 1, 2)   # ela acabou, e o foco espera por você
    cronometro.retomar(cheio, cronometro.aberta(cheio), depois(90))
    assert fase(cheio, 100) == ("foco", 23 * 60, 2, 2)
    sessao = cronometro.em_dia(cheio, depois(200))
    assert cronometro.contados(sessao, depois(200)) == 60 * 60
    cronometro.encerrar(cheio, sessao, depois(200), terminou=True)
    assert plano.uma(cheio, HOJE, busca["id"])["estudados"] == 60  # a pausa não virou estudo
    assert cheio.execute("SELECT ciclos FROM sessoes ORDER BY id DESC").fetchone()[0] == 2


def test_pausa_longa_depois_dos_ciclos(cheio, busca):
    cronometro.guardar_pomodoro(cheio, {"foco": 10, "pausa": 1, "pausa_longa": 20, "ciclos": 2})
    cronometro.comecar(cheio, busca, QUARTA)
    assert fase(cheio, 0)[2:] == (1, 6)
    assert fase(cheio, 10) == ("pausa", 60, 1, 6)
    cronometro.retomar(cheio, cronometro.aberta(cheio), depois(10))  # pular a pausa
    assert fase(cheio, 20) == ("pausa", 20 * 60, 2, 6) and cronometro.aberta(cheio)["pausa_longa"]


def test_pausar_no_meio_do_ciclo_nao_muda_o_fim_dele(cheio, busca):
    cronometro.comecar(cheio, busca, QUARTA)
    cronometro.pausar(cheio, cronometro.em_dia(cheio, depois(10)), depois(10))
    assert fase(cheio, 50) == ("parada", 15 * 60, 1, 3)
    cronometro.retomar(cheio, cronometro.aberta(cheio), depois(50))
    assert fase(cheio, 60) == ("foco", 5 * 60, 1, 3)


def test_sem_ciclos_a_sessao_vai_inteira(cheio, busca):
    cronometro.guardar_pomodoro(cheio, {"ligado": 0})
    cronometro.comecar(cheio, busca, QUARTA)
    assert fase(cheio, 40) == ("foco", 20 * 60, 1, 1)


def test_sessao_curta_nao_para_no_meio(cheio, busca):
    cronometro.comecar(cheio, {**busca, "falta": 34}, QUARTA)  # depois dos 25 sobrariam 9
    assert fase(cheio, 0) == ("foco", 34 * 60, 1, 1)


def test_sessao_aberta_antes_dos_ciclos_existirem(cheio, busca):
    cronometro.comecar(cheio, busca, QUARTA)
    cheio.execute("UPDATE sessoes SET alvo = NULL, segundos = 3, rodando_desde = NULL WHERE situacao = 'aberta'")
    assert fase(cheio, 1)[0] == "parada"
    cronometro.retomar(cheio, cronometro.aberta(cheio), depois(1))
    assert fase(cheio, 1) == ("foco", 25 * 60, 1, 2)  # faltariam 9 min e 57 s para um terceiro
