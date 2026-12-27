"""O que estudar nesta semana: quem entra primeiro, em que dia cabe, e a tela que monta tudo."""
import random
from datetime import date, timedelta

import pytest

from conftest import QUARTA, texto
from estudos import datas, plano, questoes, sugestoes

HOJE = QUARTA.date()
SEGUNDA = date(2027, 1, 18)  # a semana seguinte à do exemplo, ainda vazia


def informar(con, minutos, comeco="", fim_de_semana="", modo="ferias"):
    dias = minutos if isinstance(minutos, list) else [minutos] * 7
    plano.guardar_disponibilidade(con, modo, dias, {"comeco": comeco, "comeco_fds": fim_de_semana}, usar=True)


def titulos(itens, origem=None):
    return [i["titulo"] for i in itens if origem in (None, i["origem"]["nome"])]


def assunto(con, titulo):
    return con.execute("SELECT * FROM conteudos WHERE titulo = ?", (titulo,)).fetchone()


def distribuir(con, segunda=SEGUNDA, agora=QUARTA, escolhidos=None):
    return sugestoes.distribuir(con, agora, segunda, escolhidos)


def sem_respostas(con):
    """Sem tentativas não há revisão curta, e a ordem é só a das provas. O efeito dos erros está em test_erros.py."""
    with con:
        con.execute("DELETE FROM tentativas")


# ---------- quem entra primeiro ----------

def test_a_conta_dos_pontos():
    # prova em 5 dias (60), parada há 8 dias (10), matéria em curso (20), dois objetivos (10), 3 para refazer (12)
    assert sugestoes.pontos(dias=5, parada=8, peso=20, objetivos=2, refazer=3) == 112
    assert sugestoes.pontos(dias=None, parada=0, peso=6, objetivos=1, refazer=0) == 11


def test_quem_tem_prova_perto_vem_antes(cheio):
    nomes = [o["nome"] for o in sugestoes.origens(cheio, HOJE)]
    assert nomes.index("EDO") < nomes.index("Estatística") < nomes.index("Metodologia")
    longe = next(o for o in sugestoes.origens(cheio, HOJE) if o["nome"] == "EDO")["pontos"]
    perto = next(o for o in sugestoes.origens(cheio, date(2027, 1, 21)) if o["nome"] == "EDO")["pontos"]
    assert perto > longe


def test_no_empate_vem_antes_a_materia_com_mais_horas(con):
    with con:  # iguais em tudo, menos na carga horária. A menor foi cadastrada primeiro
        for nome, horas in (("Pequena", 30), ("Grande", 60)):
            con.execute("INSERT INTO disciplinas (nome, apelido, carga_horaria, situacao, faculdade) VALUES (?, ?, ?, 'prevista', 1)",
                        (nome, nome, horas))
    origens = [o for o in sugestoes.origens(con, HOJE) if o["coluna"] == "disciplina_id"]
    assert [o["nome"] for o in origens] == ["Grande", "Pequena"] and origens[0]["pontos"] == origens[1]["pontos"]


def test_materia_arquivada_nao_entra(cheio):
    with cheio:
        cheio.execute("UPDATE disciplinas SET situacao = 'arquivada' WHERE apelido = 'EDO'")
    assert "EDO" not in {i["origem"]["nome"] for i in sugestoes.fila(cheio, HOJE)}


def test_na_materia_entra_antes_o_que_mais_caiu(cheio):
    sem_respostas(cheio)
    assert titulos(sugestoes.fila(cheio, HOJE), "EDO") == [
        "Equações separáveis", "Linear de 1ª ordem", "2ª ordem homogênea", "Séries de potências"]
    item = sugestoes.fila(cheio, HOJE)[titulos(sugestoes.fila(cheio, HOJE)).index("Equações separáveis")]
    assert item["chance"] == "maior chance de cair" and "caiu em 3 de 3 provas" in item["motivos"]


def test_o_que_nunca_caiu_fica_por_ultimo_e_com_prioridade_baixa(cheio, pessoa):
    edo = cheio.execute("SELECT id FROM disciplinas WHERE apelido = 'EDO'").fetchone()[0]
    with cheio:  # está na ementa, mas nenhuma prova antiga cobrou
        cheio.execute("INSERT INTO conteudos (disciplina_id, ordem, titulo) VALUES (?, 0, 'Aproximação numérica')", (edo,))
    itens = [i for i in sugestoes.fila(cheio, HOJE) if i["origem"]["nome"] == "EDO"]
    assert titulos(itens)[-2:] == ["Séries de potências", "Aproximação numérica"]
    assert "só na 2ª prova: caiu em 1 de 1" in itens[-2]["motivos"] and "nunca caiu nas provas antigas" in itens[-1]["motivos"]
    assert sugestoes.prioridade(itens[-1]) == 3 > sugestoes.prioridade(itens[-2])
    for endereco in (f"/materias/{edo}", f"/exercicios?de=d{edo}"):
        assert "Nunca caíram nas provas antigas" in texto(pessoa.abrir(endereco)), endereco


def test_depois_da_primeira_prova_sobem_os_assuntos_da_segunda(cheio):
    assert titulos(sugestoes.fila(cheio, date(2027, 1, 27)), "EDO")[0] == "Séries de potências"


def test_a_base_entra_antes_do_que_depende_dela(cheio):
    with cheio:  # "Traduzir" caiu menos que "Tabela-verdade", mas agora a tabela depende dela
        cheio.execute("UPDATE conteudos SET antes_id = NULL WHERE titulo = 'Traduzir para lógica'")
        cheio.execute("UPDATE conteudos SET antes_id = ? WHERE titulo = 'Tabela-verdade'", (assunto(cheio, "Traduzir para lógica")["id"],))
    fila = [i for i in sugestoes.fila(cheio, HOJE) if i["origem"]["nome"] == "Discreta"]
    assert titulos(fila)[:2] == ["Traduzir para lógica", "Tabela-verdade"]
    assert "base para Tabela-verdade" in fila[0]["motivos"]


def test_o_que_ja_esta_no_plano_nao_e_sugerido_de_novo(cheio):
    assert "Busca binária" not in titulos(sugestoes.fila(cheio, HOJE))  # já está na quarta do exemplo


def test_dominado_volta_so_para_revisao_curta(cheio):
    assert "SELECT" not in titulos(sugestoes.fila(cheio, HOJE))
    q = questoes.buscar(cheio, "q.codigo = 'sql-select-1'")[0]
    questoes.registrar(cheio, q, "errou", QUARTA)
    item = next(i for i in sugestoes.fila(cheio, HOJE) if i["titulo"] == "SELECT")
    assert (item["tipo"], item["minutos"]) == ("revisao", sugestoes.REVISAO) and "1 para refazer" in item["motivos"]


def test_quem_tem_mais_pontos_ganha_mais_sessoes_mas_nao_todas(cheio):
    primeiros = [i["origem"]["nome"] for i in sugestoes.fila(cheio, HOJE)[:12]]
    assert len(set(primeiros)) >= 4 and max(primeiros.count(n) for n in primeiros) <= 6


# ---------- em que dia cabe ----------

def test_sem_tempo_informado_nada_e_marcado(cheio):
    assert distribuir(cheio)[0] == []


def test_tres_horas_viram_tres_sessoes_com_hora(cheio):
    sem_respostas(cheio)
    informar(cheio, [180, None, 0, 60, 100, 30, 25], comeco="09:00", fim_de_semana="14:00")
    entraram = distribuir(cheio)[0]
    por_dia = {d: [(i["hora"], i["minutos"]) for i in entraram if i["dia"] == SEGUNDA + timedelta(days=d)] for d in range(7)}
    assert por_dia == {
        0: [("09:00", 50), ("10:00", 50), ("11:00", 50)], 1: [], 2: [], 3: [("09:00", 50)],
        4: [("09:00", 50)],    # sobram 33 minutos: ficam livres
        5: [], 6: []}          # 23 e 24 de janeiro são a viagem do exemplo


def test_dia_curto_ganha_uma_sessao_leve(cheio):
    sem_respostas(cheio)
    informar(cheio, [30, 45, 20, 0, 0, 0, 0])
    assert [(i["dia"].day, i["minutos"], i["hora"]) for i in distribuir(cheio)[0]] == [(18, 30, ""), (19, 30, "")]


def test_dia_curto_nao_pula_a_ordem_da_trilha(con):
    """O treino de 45 minutos é o último de SQL. Ele não entra antes do SELECT só porque cabe."""
    informar(con, 45)
    entraram = distribuir(con)[0]
    assert titulos(entraram, "SQL")[:2] == ["SELECT", "WHERE"] and "Treino de 45 min" not in titulos(entraram)


def test_a_noite_so_entram_sessoes_leves(cheio):
    sem_respostas(cheio)
    informar(cheio, [180, 0, 0, 0, 0, 0, 0], comeco="18:00")
    assert [(i["hora"], i["minutos"]) for i in distribuir(cheio)[0]] == [("18:00", 50), ("19:00", 30), ("19:40", 30), ("20:20", 30)]


def test_fim_de_semana_tem_hora_propria(con):
    informar(con, 60, comeco="13:00", fim_de_semana="09:00")
    assert {i["hora"] for i in distribuir(con)[0] if i["dia"].weekday() < 5} == {"13:00"}
    con.rollback()
    assert {i["hora"] for i in distribuir(con)[0] if i["dia"].weekday() >= 5} == {"09:00"}


def test_o_mesmo_dia_so_repete_materia_quando_nao_ha_outra(cheio):
    informar(cheio, [240, 0, 0, 0, 0, 0, 0])
    nomes = [i["origem"]["nome"] for i in distribuir(cheio)[0]]
    assert len(nomes) == 4 == len(set(nomes))


def test_a_tarefa_criada_explica_o_motivo(cheio):
    informar(cheio, 180)
    entraram, _, lote = distribuir(cheio)
    tarefas = plano.buscar(cheio, HOJE, "t.lote = :lote", lote=lote)
    assert len(tarefas) == len(entraram) and all(t["descricao"].startswith("Por que agora: ") for t in tarefas)
    separaveis = next(t for t in tarefas if t["titulo"] == "Equações separáveis")
    assert "Prova de EDO em 13 dias" in separaveis["descricao"] and "caiu em 3 de 3 provas" in separaveis["descricao"]


@pytest.mark.parametrize("semente", range(16))
def test_a_semana_sugerida_sempre_cabe(cheio, semente):
    """Sorteia tempos, horários e dias. Seja qual for o sorteio, estas regras valem."""
    sorte = random.Random(semente)
    informar(cheio, [sorte.choice([None, 0, 30, 45, 60, 90, 150, 240, 400]) for _ in range(7)],
             sorte.choice(["", "07:30", "13:00", "18:20", "21:40"]), sorte.choice(["", "09:00"]))
    agora = QUARTA + timedelta(days=sorte.randrange(9), hours=sorte.randrange(12))
    hoje = agora.date()
    segunda = datas.segunda_de(hoje) + timedelta(days=7 * sorte.randrange(3))
    entraram, _, lote = distribuir(cheio, segunda, agora)
    assert len({i["id"] for i in entraram}) == len(entraram)
    for dia in plano.semana(cheio, hoje, segunda):
        novas = [t for t in dia["tarefas"] if t["lote"] == lote]
        if not novas:
            continue
        assert dia["dia"] >= hoje and not plano.sem_estudo(cheio, dia["dia"])
        assert dia["total"] <= dia["limite"]
        assert len(dia["tarefas"]) == 1 or dia["total"] * 60 <= dia["limite"] * sugestoes.ESTUDO_POR_HORA
        fim_da_ultima = 0
        for t in sorted((t for t in dia["tarefas"] if t["hora"]), key=lambda t: t["hora"]):
            comeca, termina = datas.em_minutos(t["hora"]), datas.em_minutos(t["hora"]) + t["minutos"]
            assert comeca >= fim_da_ultima, "duas ao mesmo tempo"
            fim_da_ultima = termina
            if t["lote"] == lote:
                assert termina <= plano.FIM_DO_DIA and (t["minutos"] <= plano.LEVE or termina <= plano.NOITE)
                assert dia["dia"] > hoje or t["hora"] > f"{agora:%H:%M}"


# ---------- a tela ----------

def test_primeiro_pergunta_o_tempo_e_nao_inventa(cheio, pessoa):
    sem_respostas(cheio)
    lido = texto(pessoa.abrir("/semana/montar"))
    assert "Quanto tempo você tem em cada dia?" in lido and "O site não inventa esse número." in lido
    assert "maior chance de cair" in lido and "Estatística e Metodologia ainda não têm conteúdos" in lido
    resposta = pessoa.enviar("/semana/montar/horas")
    assert resposta.status_code == 400 and "Escolha o tempo de pelo menos um dia." in texto(resposta)
    lido = texto(pessoa.enviar("/semana/montar/horas", semana="2027-01-18", dia0="180", dia1="60", comeco="09:00"))
    assert "4 sessões, 3 h 20" in lido and "2 h 30 de 3 h" in lido
    assert "Sem tempo informado, por isso ficaram vazios: quarta, quinta, sexta, sábado, domingo." in lido


def test_a_previa_nao_grava_nada(cheio, pessoa):
    sem_respostas(cheio)
    informar(cheio, 180)
    antes = list(cheio.iterdump())
    ids = [i["id"] for i in sugestoes.fila(cheio, HOJE)[:3]]
    assert "sessões" in texto(pessoa.abrir("/semana/montar"))
    assert "3 sessões, 2 h 30" in texto(pessoa.enviar("/semana/montar", semana="2027-01-18", assunto=ids, acao="ver"))
    assert list(cheio.iterdump()) == antes


def test_por_na_semana_e_desfazer(cheio, pessoa):
    informar(cheio, 180, comeco="09:00")
    ids = [i["id"] for i in sugestoes.fila(cheio, HOJE)[:3]]
    antes = list(cheio.iterdump())
    resposta = pessoa.enviar("/semana/montar", semana="2027-01-18", assunto=ids, acao="por")
    assert "3 sessões entraram na semana." in texto(resposta) and "Desfazer" in texto(resposta)
    novas = cheio.execute("SELECT * FROM tarefas WHERE lote IS NOT NULL ORDER BY id").fetchall()
    assert sorted(t["conteudo_id"] for t in novas) == sorted(ids) and {t["dia"] for t in novas} == {"2027-01-18"}
    assert "3 sessões saíram da semana." in texto(pessoa.enviar(f"/semana/montar/desfazer/{novas[0]['lote']}"))
    assert list(cheio.iterdump()) == antes


def test_desfazer_guarda_o_que_voce_ja_comecou(cheio, pessoa):
    informar(cheio, 180)
    ids = [i["id"] for i in sugestoes.fila(cheio, HOJE)[:3]]
    pessoa.enviar("/semana/montar", semana="2027-01-18", assunto=ids, acao="por")
    primeira, *_ = cheio.execute("SELECT * FROM tarefas WHERE lote IS NOT NULL").fetchall()
    pessoa.enviar(f"/foco/comecar/{primeira['id']}")
    pessoa.enviar(f"/semana/montar/desfazer/{primeira['lote']}")
    assert [t["id"] for t in cheio.execute("SELECT id FROM tarefas WHERE lote IS NOT NULL")] == [primeira["id"]]


def test_diz_o_que_nao_coube(cheio, pessoa):
    informar(cheio, [60, 0, 0, 0, 0, 0, 0])
    ids = [i["id"] for i in sugestoes.fila(cheio, HOJE)[:3]]
    lido = texto(pessoa.enviar("/semana/montar", semana="2027-01-18", assunto=ids, acao="ver"))
    assert "1 sessão, 50 min" in lido and "Não couberam" in lido


@pytest.mark.parametrize("dados", [
    {}, {"assunto": "x' OR 1=1"}, {"assunto": "999999"}, {"semana": "abc", "assunto": "-1"}, {"semana": "2001-01-01"}])
def test_montar_com_dados_estranhos_nao_cria_nada(cheio, pessoa, dados):
    informar(cheio, 180)
    antes = cheio.execute("SELECT COUNT(*) FROM tarefas").fetchone()[0]
    assert pessoa.enviar("/semana/montar", acao="por", **dados).status_code == 200
    assert cheio.execute("SELECT COUNT(*) FROM tarefas").fetchone()[0] == antes


# ---------- a ajuda nas outras telas ----------

def test_tarefas_nova_tarefa_e_semana_vazia_mostram_o_que_estudar(cheio, pessoa):
    primeira = sugestoes.fila(cheio, HOJE)[0]["titulo"]
    for endereco, titulo in (("/tarefas", "O que estudar agora"), ("/tarefas/nova", "O que vale mais agora"),
                             ("/semana?dia=2027-02-01", "Semana sem plano")):
        lido = texto(pessoa.abrir(endereco))
        assert titulo in lido and primeira in lido.split(titulo)[1] and "Montar a semana" in lido, endereco


def test_semana_com_pouca_coisa_sugere_e_com_bastante_mostra_a_ordem_de_corte(con, pessoa):
    for n in (1, 2):
        pessoa.enviar("/tarefas/nova", titulo=f"T{n}", dia=HOJE)
        lido = texto(pessoa.abrir("/semana"))
        assert "O que mais estudar" in lido and "Montar a semana" in lido and "Se faltar tempo" not in lido
    assert "Ordem de corte" in lido and "Se faltar tempo" in texto(pessoa.abrir("/semana?painel=corte"))
    pessoa.enviar("/tarefas/nova", titulo="T3", dia=HOJE)
    lido = texto(pessoa.abrir("/semana"))
    assert "Se faltar tempo" in lido and "O que mais estudar" not in lido and "Montar a semana" in lido


def test_semana_que_ja_passou_nao_sugere_nada(con, pessoa):
    lido = texto(pessoa.abrir("/semana?dia=2027-01-05"))
    assert "Nada por aqui" in lido and "Montar a semana" not in lido


def test_dia_livre_sugere_por_onde_comecar(con, pessoa):
    primeira = sugestoes.fila(con, HOJE)[0]["titulo"]
    lido = texto(pessoa.abrir("/"))
    assert "Dia livre" in lido and primeira in lido
