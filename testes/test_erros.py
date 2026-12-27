"""A análise dos erros: o tipo, o dia de refazer, a ordem que muda e a troca que só acontece com o seu OK."""
from datetime import date, timedelta

import pytest

from conftest import QUARTA, texto
from estudos import analise, banco, questoes, sugestoes

HOJE = QUARTA.date()


def questao(con, codigo):
    return questoes.buscar(con, "q.codigo = :c", c=codigo)[0]


def responder(con, codigo, resultado, dias=0, tipo=""):
    """Uma tentativa feita há tantos dias."""
    questoes.registrar(con, questao(con, codigo), resultado, QUARTA - timedelta(days=dias), tipo_erro=tipo)


def limpar(con):
    with con:
        con.execute("DELETE FROM tentativas")
        con.execute("DELETE FROM rascunhos")


def ordem_de(con, apelido="EDO"):
    origem = next(o for o in sugestoes.origens(con, HOJE) if o["nome"] == apelido)
    return [i["titulo"] for i in sugestoes.em_ordem(con, origem, HOJE, sugestoes.medir(con))]


# ---------- a conta do acerto ----------

@pytest.mark.parametrize("respostas, esperado", [
    ([], .5), (["errou"], .4), (["acertou"], .6), (["parte"], .5), (["errou"] * 10, 2 / 14), (["acertou"] * 10, 12 / 14),
    (["acertou"] * 10 + ["errou"] * 50, 12 / 14)])  # só contam as 10 últimas: erro velho sai da conta
def test_acerto_e_uma_conta_que_da_para_refazer_a_mao(respostas, esperado):
    assert analise.acerto(respostas) == pytest.approx(esperado)


@pytest.mark.parametrize("certas, total, esperado", [(2, 2, False), (3, 3, True), (5, 6, True), (8, 10, True), (4, 5, False), (7, 10, False)])
def test_firme_pede_pelo_menos_tres_respostas(certas, total, esperado):
    respostas = ["acertou"] * certas + ["errou"] * (total - certas)
    assert analise.firme({"respostas": total, "acerto": analise.acerto(respostas)}) is esperado


def test_dois_acertos_ainda_nao_fazem_o_assunto_descer_mas_um_erro_ja_faz_subir(cheio):
    limpar(cheio)
    antes = ordem_de(cheio)
    responder(cheio, "exemplo-edo-a1", "acertou"), responder(cheio, "exemplo-edo-b1", "acertou")
    assert ordem_de(cheio) == antes
    responder(cheio, "exemplo-dis-a2", "errou")
    contas = analise.por_conteudo(cheio)
    numero = questoes.conteudos_da(cheio, questao(cheio, "exemplo-dis-a2")["id"])[0]["id"]
    assert analise.precisa(contas[numero]) > .5


# ---------- a ordem que muda ----------

def test_sobe_o_que_voce_erra_e_desce_o_que_voce_acerta(cheio):
    limpar(cheio)
    assert ordem_de(cheio)[:3] == ["Equações separáveis", "Linear de 1ª ordem", "2ª ordem homogênea"]
    for codigo in ("a1", "b1", "c1"):
        responder(cheio, f"exemplo-edo-{codigo}", "acertou", dias=3)
    responder(cheio, "exemplo-edo-a2", "errou", dias=2)
    assert ordem_de(cheio)[:3] == ["Linear de 1ª ordem", "Equações separáveis", "2ª ordem homogênea"]
    mudou = {m["titulo"]: (m["de"], m["para"]) for m in sugestoes.mudancas(cheio, HOJE)}
    assert mudou == {"Linear de 1ª ordem": (2, 1), "Equações separáveis": (1, 2)}
    motivo = next(m["motivo"] for m in sugestoes.mudancas(cheio, HOJE) if m["para"] == 1)
    assert "caiu em 2 de 3 provas" in motivo and "acertou 0 de 1" in motivo


def test_erro_nao_passa_na_frente_da_base_que_voce_ainda_nao_sabe(cheio):
    limpar(cheio)
    responder(cheio, "exemplo-edo-a2", "errou"), responder(cheio, "exemplo-edo-c2", "errou")
    assert ordem_de(cheio)[:2] == ["Equações separáveis", "Linear de 1ª ordem"]  # a linear precisa da separável


def test_o_que_nunca_caiu_nao_sobe_so_porque_voce_errou(cheio):
    limpar(cheio)
    responder(cheio, "exemplo-edo-a3", "errou")  # séries: só na 2ª prova
    assert ordem_de(cheio)[-1] == "Séries de potências"


def test_materia_com_mais_erros_ganha_pontos_ate_um_limite():
    base = dict(dias=None, parada=0, peso=0, objetivos=0)
    assert [sugestoes.pontos(**base, refazer=n) for n in (0, 1, 3, 6, 9)] == [0, 4, 12, 24, 24]


def test_na_trilha_o_que_ficou_pronto_da_a_vez(con):
    assert ordem_de(con, "SQL")[0] == "SELECT"
    for q in questoes.do_conteudo(con, con.execute("SELECT id FROM conteudos WHERE titulo = 'SELECT'").fetchone()[0]):
        questoes.registrar(con, q, "acertou", QUARTA)
    assert ordem_de(con, "SQL")[0] == "WHERE" and "SELECT" in ordem_de(con, "SQL")


def test_erro_de_conteudo_que_se_repete_manda_voltar_para_a_aula(cheio):
    limpar(cheio)
    with cheio:
        cheio.execute("UPDATE conteudos SET situacao = 'estudando' WHERE titulo = 'Linear de 1ª ordem'")
    item = lambda: next(i for i in sugestoes.fila(cheio, HOJE) if i["titulo"] == "Linear de 1ª ordem" and i["tipo"] != "revisao")
    assert item()["tipo"] == "exercicios"
    responder(cheio, "exemplo-edo-a2", "errou", tipo="conteudo"), responder(cheio, "exemplo-edo-c2", "errou", tipo="conteudo")
    assert item()["tipo"] == "estudo" and any("comece pela aula" in m for m in item()["motivos"])
    with cheio:  # assunto que ainda não tem aula no site
        cheio.execute("UPDATE conteudos SET aula = '' WHERE titulo = 'Linear de 1ª ordem'")
    assert any("comece pela teoria" in m for m in item()["motivos"])


# ---------- o dia em que a questão volta ----------

def test_questao_errada_volta_e_a_corrigida_ainda_aparece_duas_vezes(cheio):
    limpar(cheio)
    q, dia = questao(cheio, "exemplo-edo-a2"), QUARTA
    volta = lambda: (questoes.uma(cheio, q["id"])["volta"] or date.min)
    for resultado, dias in [("errou", 2), ("parte", 4), ("acertou", 7), ("acertou", 21)]:
        questoes.registrar(cheio, q, resultado, dia)
        assert volta() == dia.date() + timedelta(days=dias), resultado
        dia += timedelta(days=dias)
    questoes.registrar(cheio, q, "acertou", dia)
    assert volta() == date.min and questoes.uma(cheio, q["id"])["estado"] == "certa"  # ficou na memória: não volta mais


def test_quem_acerta_de_primeira_nao_precisa_refazer(cheio):
    limpar(cheio)
    responder(cheio, "exemplo-edo-a1", "acertou", dias=30)
    assert questao(cheio, "exemplo-edo-a1")["volta"] is None


def test_acertar_duas_vezes_no_mesmo_dia_conta_uma(cheio):
    limpar(cheio)
    responder(cheio, "exemplo-edo-a2", "errou", dias=1)
    responder(cheio, "exemplo-edo-a2", "acertou"), responder(cheio, "exemplo-edo-a2", "acertou")
    assert questao(cheio, "exemplo-edo-a2")["volta"] == HOJE + timedelta(days=7)


def test_na_semana_a_revisao_espera_o_dia_da_questao(cheio):
    limpar(cheio)
    responder(cheio, "sql-select-1", "errou")  # SELECT é dominado no exemplo: volta como revisão curta
    item = next(i for i in sugestoes.fila(cheio, HOJE) if i["titulo"] == "SELECT")
    assert item["desde"] == HOJE + timedelta(days=2)
    from test_sugestoes import informar
    informar(cheio, 240)
    entraram = sugestoes.distribuir(cheio, QUARTA, HOJE - timedelta(days=2), {item["id"]})[0]
    assert [i["dia"] for i in entraram] == [item["desde"]]


# ---------- dizer o tipo com um toque ----------

def test_no_papel_o_toque_completa_a_ultima_tentativa(cheio, pessoa):
    n = questao(cheio, "exemplo-edo-b2")["id"]
    lido = texto(pessoa.enviar(f"/exercicios/{n}/resultado", resultado="errou"))
    assert "O que aconteceu?" in lido and "Ela volta em 15/01." in lido and "Não sabia o conteúdo" in lido
    html = pessoa.enviar(f"/exercicios/{n}/tipo", tipo="conta").get_data(as_text=True)
    assert 'value="conta" aria-pressed="true"' in html and "Refaça sem olhar e compare com a resolução" in html
    pessoa.enviar(f"/exercicios/{n}/tipo", tipo="tempo")  # mudou de ideia: troca, e não cria outra
    assert [t["tipo_erro"] for t in questoes.tentativas(cheio, n)] == ["tempo"]


@pytest.mark.parametrize("tipo", ["", "preguiça", None])
def test_tipo_que_nao_existe_e_recusado(cheio, pessoa, tipo):
    n = questao(cheio, "exemplo-edo-a2")["id"]
    assert pessoa.enviar(f"/exercicios/{n}/tipo", **({"tipo": tipo} if tipo is not None else {})).status_code == 400


def test_questao_certa_ou_nova_nao_tem_tipo_de_erro(cheio, pessoa):
    for codigo in ("exemplo-edo-a1", "exemplo-edo-b2", "sql-left-1"):
        n = questao(cheio, codigo)["id"]
        assert pessoa.enviar(f"/exercicios/{n}/tipo", tipo="conta").status_code == 400
        assert "O que aconteceu?" not in texto(pessoa.abrir(f"/exercicios/{n}"))


def test_testar_codigo_nao_e_errar(con, pessoa):
    n = questao(con, "sql-select-1")["id"]
    for codigo in ("SELECT 1", "SELECT 2"):
        lido = texto(pessoa.enviar(f"/exercicios/{n}", resposta=codigo))
    assert "Ainda não." in lido and "Testar não conta como erro." in lido and "começada" in lido
    assert questoes.tentativas(con, n) == [] and questoes.rascunho(con, n)["codigo"] == "SELECT 2"
    assert "SELECT 2" in pessoa.abrir(f"/exercicios/{n}").get_data(as_text=True)  # o que você escreveu fica
    assert sugestoes.medir(con)["respostas"] == {}
    pessoa.enviar(f"/exercicios/{n}/tipo", tipo="conta")
    pessoa.enviar(f"/exercicios/{n}", resposta="SELECT 3")
    pessoa.enviar(f"/exercicios/{n}/tipo", tipo="conteudo")  # no mesmo dia, o toque troca o tipo
    assert [(t["resultado"], t["tipo_erro"], t["resposta"]) for t in questoes.tentativas(con, n)] == [("errou", "conteudo", "SELECT 2")]


def test_no_outro_dia_o_toque_so_conta_de_novo_se_voce_testou_de_novo(app, con, pessoa):
    n = questao(con, "sql-select-1")["id"]
    pessoa.enviar(f"/exercicios/{n}", resposta="SELECT 1")
    pessoa.enviar(f"/exercicios/{n}/tipo", tipo="conta")
    app.hora["agora"] = QUARTA + timedelta(days=2)
    pessoa.enviar(f"/exercicios/{n}/tipo", tipo="leitura")  # só corrigiu o tipo do outro dia
    assert [t["tipo_erro"] for t in questoes.tentativas(con, n)] == ["leitura"]
    pessoa.enviar(f"/exercicios/{n}", resposta="SELECT 2")
    pessoa.enviar(f"/exercicios/{n}/tipo", tipo="conteudo")
    assert [t["tipo_erro"] for t in questoes.tentativas(con, n)] == ["conteudo", "leitura"]


def test_acertar_apaga_o_rascunho(con, pessoa):
    q = questao(con, "sql-select-1")
    questoes.guardar_teste(con, q, "SELECT 1", QUARTA)
    questoes.registrar(con, q, "acertou", QUARTA, resposta="certo")
    questoes.registrar(con, q, "acertou", QUARTA, resposta="outro jeito")  # rodar de novo no mesmo dia
    assert questoes.rascunho(con, q["id"]) is None
    assert [t["resposta"] for t in questoes.tentativas(con, q["id"])] == ["outro jeito"]


# ---------- os números da tela ----------

def test_tela_sem_nenhuma_resposta(con, pessoa):
    lido = texto(pessoa.abrir("/erros"))
    assert "Nenhum erro ainda" in lido and "Comece por um exercício." in lido and "Não é inteligência artificial" in lido


def test_tela_quando_tudo_esta_certo(cheio, pessoa):
    limpar(cheio)
    responder(cheio, "exemplo-edo-a1", "acertou")
    lido = texto(pessoa.abrir("/erros"))
    assert "Nenhum erro" in lido and "Nada para refazer." in lido and "Onde você mais erra" not in lido


def test_tela_mostra_onde_erra_o_tipo_e_o_que_mudou(cheio, pessoa):
    lido = texto(pessoa.abrir("/erros"))
    assert "Rever Linear de 1ª ordem" in lido
    assert "Errei a conta ou um detalhe, 2 vezes" in lido and "Refaça sem olhar e compare com a resolução" in lido
    assert "subiu do 2º para o 1º lugar em EDO" in lido
    assert "0 de 2" in lido and "Questões novas:" in lido


def test_primeiro_o_que_volta_hoje_e_depois_questao_nova_do_que_voce_erra(cheio, pessoa):
    limpar(cheio)
    responder(cheio, "exemplo-edo-a1", "errou", dias=2)
    lista = texto(pessoa.abrir("/erros")).split("O que resolver agora")[1].split("Primeiro as que voltam")[0]
    refazer, nova = questao(cheio, "exemplo-edo-a1"), questao(cheio, "exemplo-edo-b1")
    assert lista.index(refazer["titulo"]) < lista.index(nova["titulo"])


def test_se_muitas_voltam_no_mesmo_dia_a_tela_mostra_poucas(cheio, pessoa):
    limpar(cheio)
    todas = [q for q in questoes.buscar(cheio, "q.disciplina_id IS NOT NULL OR q.nivel = 1")]
    for q in todas:
        questoes.registrar(cheio, q, "errou", QUARTA - timedelta(days=4))
    lido = texto(pessoa.abrir("/erros"))
    assert f"Comece por estas 6. As outras {len(todas) - 6} podem esperar." in lido
    # a matéria com mais pontos vem antes, como em Montar a semana
    primeira = sugestoes.origens(cheio, HOJE)[0]
    assert lido.split("O que resolver agora")[1].split("refazer")[0].count(primeira["nome"]) == 1


def test_questao_sem_assunto_tambem_volta(cheio, pessoa):
    limpar(cheio)
    responder(cheio, "exemplo-edo-a1", "errou", dias=3)
    with cheio:
        cheio.execute("DELETE FROM questao_conteudos WHERE questao_id = ?", (questao(cheio, "exemplo-edo-a1")["id"],))
    assert "Refazer 1 questão" in texto(pessoa.abrir("/erros"))
    responder(cheio, "exemplo-edo-a1", "acertou")
    assert "Tudo em dia" in texto(pessoa.abrir("/erros"))


def test_o_placar_diz_quantas_foram_feitas_em_parte():
    conta = lambda *r: {"ultimas": list(r), "certas_nas_ultimas": r.count("acertou")}
    assert analise.placar(conta("acertou", "errou")) == "1 de 2"
    assert analise.placar(conta("acertou", "parte", "parte", "errou")) == "1 de 4, com 2 em parte"


def test_em_codigo_o_deslize_e_de_detalhe(cheio, pessoa):
    limpar(cheio)
    responder(cheio, "sql-select-1", "errou", tipo="conta"), responder(cheio, "exemplo-edo-a1", "errou", tipo="conta")
    lido = texto(pessoa.abrir("/erros"))
    assert "SQL, errei um detalhe" in lido and "EDO, errei a conta" in lido


def test_tipo_de_erro_antigo_sai_da_soma(cheio):
    limpar(cheio)
    responder(cheio, "exemplo-edo-a1", "errou", dias=70, tipo="tempo"), responder(cheio, "exemplo-edo-b1", "errou", dias=3, tipo="conta")
    g = analise.geral(cheio, HOJE)
    assert g["tipos"] == [("conta", 1)] and g["erros"] == 2


def test_quem_so_foi_empurrado_nao_aparece_no_que_mudou(con):
    responder(con, "sql-where-1", "errou")  # na trilha a ordem é fixa: errar não faz ninguém subir
    for q in questoes.do_conteudo(con, con.execute("SELECT id FROM conteudos WHERE titulo = 'SELECT'").fetchone()[0]):
        questoes.registrar(con, q, "acertou", QUARTA)
    assert ordem_de(con, "SQL")[0] == "WHERE"  # era o segundo, e só passou à frente porque o SELECT saiu
    assert [(m["titulo"], m["para"] > m["de"]) for m in sugestoes.mudancas(con, HOJE)] == [("SELECT", True)]


def test_novas_e_refeitas_sao_contadas_separadas(cheio):
    limpar(cheio)
    responder(cheio, "exemplo-edo-a1", "errou", dias=9), responder(cheio, "exemplo-edo-b1", "acertou", dias=9)
    responder(cheio, "exemplo-edo-a1", "acertou", dias=1)
    g = analise.geral(cheio, HOJE)
    assert (g["novas"], g["refeitas"]) == ({"total": 2, "certas": 1}, {"total": 1, "certas": 1})
    assert [(s["segunda"].day, s["certas"], s["total"]) for s in g["semanas"]] == [(4, 1, 2), (11, 1, 1)]
    assert [c["titulo"] for c in analise.onde_mais_erra(cheio)] == ["Equações separáveis"]


def test_erros_de_materia_arquivada_saem_da_tela(cheio, pessoa):
    with cheio:
        cheio.execute("UPDATE disciplinas SET situacao = 'arquivada' WHERE apelido = 'EDO'")
    assert "Linear de 1ª ordem" not in texto(pessoa.abrir("/erros"))


# ---------- a semana só muda com o seu OK ----------

def a_troca(con):
    """Uma sessão de "Equações separáveis", marcada para amanhã em "Montar a semana". No exemplo, você já
    acertou 3 de 3 dela e errou as 2 de "Linear de 1ª ordem"."""
    with con:
        con.execute("INSERT INTO tarefas (titulo, minutos, categoria, dia, hora, disciplina_id, conteudo_id, descricao, criada_em, lote)"
                    " SELECT titulo, 50, 'estudo', '2027-01-14', '09:00', disciplina_id, id, 'antes', 'x', 'lote' FROM conteudos"
                    " WHERE titulo = 'Equações separáveis'")
    trocas = sugestoes.trocas(con, QUARTA)
    assert [(t["tarefa"]["titulo"], t["entra"]["titulo"]) for t in trocas] == [("Equações separáveis", "Linear de 1ª ordem")]
    return trocas[0]


def test_a_tela_sugere_a_troca_e_nao_mexe_em_nada(cheio, pessoa):
    a_troca(cheio)
    antes = list(cheio.iterdump())
    lido = texto(pessoa.abrir("/erros"))
    assert "Trocar Equações separáveis por Linear de 1ª ordem?" in lido
    assert "Você acertou 0 de 2 em Linear de 1ª ordem, que caiu em 2 de 3 provas." in lido
    pessoa.abrir("/semana?dia=2027-01-14")
    assert list(cheio.iterdump()) == antes


def test_na_semana_a_troca_espera_o_que_atrasou(cheio, pessoa):
    a_troca(cheio)
    pergunta = "Trocar Equações separáveis por"
    lido = texto(pessoa.abrir("/semana"))
    assert "Linux, 40 min" in lido and pergunta not in lido  # uma decisão por vez
    with cheio:
        cheio.execute("UPDATE tarefas SET situacao = 'cortada' WHERE titulo = 'Linux'")
    assert pergunta in texto(pessoa.abrir("/semana"))
    assert pergunta not in texto(pessoa.abrir("/semana?painel=corte"))  # você pediu a ordem de corte
    assert pergunta not in texto(pessoa.abrir("/semana?dia=2027-01-20"))  # a sessão não é desta outra semana


@pytest.mark.parametrize("como, motivo", [
    ("acertou", "Você já acertou 3 de 3 em Equações separáveis."), ("dominado", "Você já marcou Equações separáveis como dominado.")])
def test_a_troca_diz_o_motivo(cheio, como, motivo):
    a_troca(cheio)
    limpar(cheio)
    for codigo in ("a1", "b1", "c1") if como == "acertou" else ():
        responder(cheio, f"exemplo-edo-{codigo}", "acertou", dias=3)
    if como == "dominado":
        with cheio:
            cheio.execute("UPDATE conteudos SET situacao = 'dominado' WHERE titulo = 'Equações separáveis'")
    assert [t["motivo"] for t in sugestoes.trocas(cheio, QUARTA)] == [motivo]


def test_quem_deixa_a_sessao_como_esta_nao_ouve_de_novo(cheio, pessoa):
    numero = a_troca(cheio)["tarefa"]["id"]
    antes = dict(cheio.execute("SELECT * FROM tarefas WHERE id = ?", (numero,)).fetchone())
    assert "Quinta, 14 de janeiro: Equações separáveis continua." in texto(pessoa.enviar(f"/erros/deixar/{numero}"))
    assert sugestoes.trocas(cheio, QUARTA) == []
    assert dict(cheio.execute("SELECT * FROM tarefas WHERE id = ?", (numero,)).fetchone()) == {**antes, "lote": None}
    assert pessoa.enviar(f"/erros/deixar/{numero}").status_code == 400


def test_trocar_e_desfazer(cheio, pessoa):
    t = a_troca(cheio)
    antes = dict(cheio.execute("SELECT * FROM tarefas WHERE id = ?", (t["tarefa"]["id"],)).fetchone())
    resposta = pessoa.enviar(f"/erros/trocar/{antes['id']}", entra=t["entra"]["id"])
    assert "saiu Equações separáveis e entrou Linear de 1ª ordem" in texto(resposta) and "Desfazer" in texto(resposta)
    agora = dict(cheio.execute("SELECT * FROM tarefas WHERE id = ?", (antes["id"],)).fetchone())
    assert (agora["titulo"], agora["conteudo_id"]) == ("Linear de 1ª ordem", t["entra"]["id"])
    assert all(agora[c] == antes[c] for c in ("dia", "hora", "minutos", "disciplina_id", "lote"))
    assert "acertou 0 de 2" in agora["descricao"] and sugestoes.trocas(cheio, QUARTA) == []
    numero = cheio.execute("SELECT MAX(id) FROM historico").fetchone()[0]
    pessoa.enviar(f"/semana/desfazer/{numero}")
    assert dict(cheio.execute("SELECT * FROM tarefas WHERE id = ?", (antes["id"],)).fetchone()) == antes


def test_so_troca_sessao_do_montar_que_ainda_nao_comecou(cheio):
    numero = a_troca(cheio)["tarefa"]["id"]
    for sql in ("lote = NULL", "dia = '2027-01-13'", "situacao = 'feita'", "categoria = 'revisao'"):
        with cheio:
            cheio.execute("SAVEPOINT s")
            cheio.execute(f"UPDATE tarefas SET {sql} WHERE id = ?", (numero,))
            assert sugestoes.trocas(cheio, QUARTA) == [], sql
            cheio.execute("ROLLBACK TO s")
    with cheio:
        cheio.execute("INSERT INTO sessoes (tarefa_id, inicio, fim, meta, segundos, situacao) VALUES (?, 'a', 'b', 60, 60, 'concluida')", (numero,))
    assert sugestoes.trocas(cheio, QUARTA) == []


@pytest.mark.parametrize("entra", ["", "abc", "999999", "-1"])
def test_troca_que_nao_foi_sugerida_e_recusada(cheio, pessoa, entra):
    numero = a_troca(cheio)["tarefa"]["id"]
    antes = list(cheio.iterdump())
    assert pessoa.enviar(f"/erros/trocar/{numero}", entra=entra).status_code == 400
    assert list(cheio.iterdump()) == antes


# ---------- o banco de quem já usava ----------

def test_banco_da_versao_2_fica_em_dia_sem_perder_resposta(tmp_path):
    arquivo = tmp_path / "antigo.db"
    con = banco.conectar(arquivo)
    for n, nome in ((1, "001_inicio.sql"), (2, "002_exercicios.sql")):
        achada = next((banco.PASTA / "migracoes").glob(f"{n:03}_*.sql"))
        con.executescript(achada.read_text("utf-8") + f"\nPRAGMA user_version = {n};")
    with con:
        trilha = con.execute("INSERT INTO trilhas (nome, apelido, prioridade, objetivo, motivo, requisitos, criterio)"
                             " VALUES ('X', 'X', 1, '', '', '', '')").lastrowid
        for n in range(1, 5):
            con.execute(f"INSERT INTO questoes (id, codigo, tipo, trilha_id, titulo) VALUES (?, ?, ?, {trilha}, 'q')",
                        (n, f"q{n}", "papel" if n == 4 else "python"))
        con.executemany("INSERT INTO tentativas (questao_id, quando, resultado, erro, resposta) VALUES (?, ?, ?, ?, ?)", [
            (1, "2026-12-26T10:00", "errou", "", "a = int(input())"),                      # estava testando: vira rascunho
            (2, "2026-12-25T10:00", "acertou", "", "certo"), (2, "2026-12-26T10:00", "errou", "", "mexendo"),
            (3, "2026-12-26T10:00", "errou", "esqueci o caso zero", "x = 0"),              # você anotou: continua erro
            (4, "2026-12-26T10:00", "errou", "", ""),                                      # no papel é sempre erro
        ])
        con.execute("INSERT INTO tarefas (id, titulo, criada_em) VALUES (1, 't', 'x')")
        con.execute("INSERT INTO historico (quando, tarefa_id, acao, antes) VALUES ('x', 1, 'adiar', '{}')")
    con.close()

    banco.preparar(arquivo)
    con = banco.conectar(arquivo)
    assert con.execute("PRAGMA user_version").fetchone()[0] == len(list((banco.PASTA / "migracoes").glob("*.sql")))
    assert [tuple(l) for l in con.execute("SELECT questao_id, resultado, erro, tipo_erro FROM tentativas ORDER BY id")] == [
        (2, "acertou", "", ""), (3, "errou", "esqueci o caso zero", ""), (4, "errou", "", "")]
    assert [tuple(l) for l in con.execute("SELECT questao_id, codigo FROM rascunhos ORDER BY 1")] == [
        (1, "a = int(input())"), (2, "mexendo")]
    assert [tuple(l) for l in con.execute("SELECT tarefa_id, acao, desfeito FROM historico")] == [(1, "adiar", 0)]
    con.close()
