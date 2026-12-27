"""O caminho de quem usa: abrir as telas, planejar, estudar, decidir o que atrasou e acompanhar."""
import re
from datetime import timedelta
from html.parser import HTMLParser

import pytest

from conftest import QUARTA, paginas, texto
from estudos import cronometro, plano


def quantas(con, onde="1 = 1"):
    return con.execute(f"SELECT COUNT(*) FROM tarefas WHERE {onde}").fetchone()[0]


def achar(con, titulo):
    return con.execute("SELECT * FROM tarefas WHERE titulo = ? ORDER BY dia DESC LIMIT 1", (titulo,)).fetchone()


# ---------- todas as telas ----------

def test_tudo_abre_com_o_banco_vazio(app, con, pessoa):
    for endereco in paginas(app, con):
        assert pessoa.abrir(endereco).status_code == 200, endereco


def test_tudo_abre_com_a_semana_de_exemplo(app, cheio, pessoa):
    enderecos = list(paginas(app, cheio))
    assert len(enderecos) > 150
    for endereco in enderecos:
        assert pessoa.abrir(endereco).status_code == 200, endereco


class Estrutura(HTMLParser):
    """Junta o que é preciso para conferir se a página funciona com teclado e leitor de tela."""

    def __init__(self, html):
        super().__init__()
        self.h1, self.ids, self.campos, self.rotulos, self.links = 0, [], [], set(), set()
        self.feed(html)

    def handle_starttag(self, etiqueta, atributos):
        a = dict(atributos)
        self.h1 += etiqueta == "h1"
        if "id" in a:
            self.ids.append(a["id"])
        if etiqueta == "label":
            self.rotulos.add(a.get("for"))
        if etiqueta in ("input", "select", "textarea") and a.get("type") != "hidden":
            self.campos.append(a.get("id"))
        if etiqueta == "a" and a.get("href", "").startswith("/"):
            self.links.add(a["href"].split("#")[0])


def test_estrutura_e_links_de_todas_as_paginas(app, cheio, pessoa):
    links = set()
    for endereco in paginas(app, cheio):
        e = Estrutura(pessoa.abrir(endereco).get_data(as_text=True))
        assert e.h1 == 1, f"{endereco} precisa de um título principal, e só um"
        assert len(e.ids) == len(set(e.ids)), f"id repetido em {endereco}"
        assert set(e.campos) <= e.rotulos, f"campo sem rótulo em {endereco}"
        links |= e.links
    for link in links:
        assert pessoa.abrir(link).status_code == 200, f"link quebrado: {link}"


# ---------- Hoje e Semana, com as frases da tela aprovada ----------

def test_hoje_mostra_o_que_falta_e_o_proximo_passo(cheio, pessoa):
    lido = texto(pessoa.abrir("/"))
    for frase in ("Faltam 2h10", "Busca binária, 60 min", "Começar", "2/5",
                  "Depois: Estatística às 14:00 e Rever erros às 20:00.", "Linux não foi feito na terça."):
        assert frase in lido, frase


def test_semana_mostra_o_que_faltou_e_as_saidas(cheio, pessoa):
    lido = texto(pessoa.abrir("/semana"))
    for frase in ("Faltou Linux na terça", "5 h feitas de 12 h 55.", "Linux, 40 min",
                  "Reduzir 20 min hoje, às 20:30", "Manter quinta, às 18:00", "Adiar volta na próxima semana", "Cortar sai do plano"):
        assert frase in lido, frase


def test_hoje_com_tudo_feito_e_com_dia_livre(con, pessoa):
    assert "Dia livre" in texto(pessoa.abrir("/"))
    pessoa.enviar("/tarefas/nova", titulo="SQL", dia="2027-01-13", hora="14:00", minutos="50")
    assert "Faltam 50min" in texto(pessoa.abrir("/"))
    con.execute("UPDATE tarefas SET situacao = 'feita'")
    con.commit()
    assert "Feitas 50min" in texto(pessoa.abrir("/")) and "Tudo feito por hoje." in texto(pessoa.abrir("/"))


@pytest.mark.parametrize("minutos, frase", [("60", "Falta 1h"), ("90", "Falta 1h30"), ("120", "Faltam 2h"), ("25", "Faltam 25min")])
def test_o_verbo_combina_com_o_tempo(pessoa, minutos, frase):
    pessoa.enviar("/tarefas/nova", titulo="SQL", dia="2027-01-13", minutos=minutos)
    assert frase + " " in texto(pessoa.abrir("/")) + " "


# ---------- tarefas ----------

def test_criar_rapido_so_com_o_titulo(con, pessoa):
    resposta = pessoa.enviar("/tarefas/nova", titulo="  Redes  ")
    assert "Redes entrou no plano, ainda sem dia." in texto(resposta)
    t = achar(con, "Redes")
    assert (t["minutos"], t["prioridade"], t["situacao"], t["dia"]) == (50, 2, "pendente", None)


def test_erro_no_formulario_nao_apaga_o_que_foi_digitado(con, pessoa):
    resposta = pessoa.enviar("/tarefas/nova", titulo="Redes", hora="14:00", minutos="999", descricao="camadas")
    lido = resposta.get_data(as_text=True)
    assert resposta.status_code == 400
    assert "Escolha o dia desta hora." in lido and "Use um número de 5 a 480." in lido
    assert 'value="Redes"' in lido and "camadas</textarea>" in lido
    assert quantas(con) == 0


def test_editar_e_remover_com_confirmacao(cheio, pessoa):
    numero = achar(cheio, "Estatística")["id"]
    pessoa.enviar(f"/tarefas/{numero}/editar", titulo="Média e desvio", dia="2027-01-14", hora="08:00", minutos="70", prioridade="1")
    t = achar(cheio, "Média e desvio")
    assert (t["dia"], t["hora"], t["minutos"], t["prioridade"]) == ("2027-01-14", "08:00", 70, 1)
    antes = quantas(cheio)
    assert "não dá para desfazer" in texto(pessoa.abrir(f"/tarefas/{numero}/remover"))
    assert quantas(cheio) == antes  # abrir a pergunta não remove
    pessoa.enviar(f"/tarefas/{numero}/remover")
    assert quantas(cheio) == antes - 1


def test_filtros_da_lista(cheio, pessoa):
    d = cheio.execute("SELECT id FROM disciplinas WHERE apelido = 'Discreta'").fetchone()["id"]
    assert "9 tarefas pendentes" in texto(pessoa.abrir("/tarefas"))
    assert "1 tarefa pendente" in texto(pessoa.abrir(f"/tarefas?de=d{d}"))
    assert "3 tarefas feitas" in texto(pessoa.abrir(f"/tarefas?ver=feitas&de=d{d}"))
    assert "Nenhuma tarefa cortada" in texto(pessoa.abrir("/tarefas?ver=cortadas"))


def test_lista_mistura_tarefas_com_e_sem_dia(cheio, pessoa):
    pessoa.enviar("/tarefas/nova", titulo="Ler sobre redes")
    lido = texto(pessoa.abrir("/tarefas"))
    assert "Quarta, 13 de janeiro, hoje" in lido
    assert lido.index("Sábado, 16 de janeiro") < lido.index("Sem dia") < lido.index("Ler sobre redes")
    assert pessoa.abrir("/tarefas?ver=todas").status_code == 200


def test_planejar_um_conteudo_da_trilha_ja_vem_preenchido(cheio, pessoa):
    c = cheio.execute("SELECT * FROM conteudos WHERE titulo = 'INNER JOIN'").fetchone()
    html = pessoa.abrir(f"/tarefas/nova?conteudo={c['id']}").get_data(as_text=True)
    assert 'value="INNER JOIN"' in html and c["no_fim"] in html and 'value="2027-01-14"' in html
    pessoa.enviar("/tarefas/nova", titulo="INNER JOIN", dia="2027-01-14", hora="18:00", conteudo_id=c["id"], de="t1")
    assert achar(cheio, "INNER JOIN")["conteudo_id"] == c["id"]
    assert "Está no plano" in texto(pessoa.abrir(f"/trilhas/{c['trilha_id']}"))


# ---------- decidir o que atrasou ----------

@pytest.mark.parametrize("acao, frase", [
    ("reduzir", "Linux ficou para quarta, 13 de janeiro, às 20:30, com 20 min."),
    ("manter", "Linux ficou para quinta, 14 de janeiro, às 18:00, com 40 min."),
    ("adiar", "Linux ficou para terça, 19 de janeiro, às 10:00, com 40 min."),
    ("cortar", "Linux saiu do plano.")])
def test_decidir_na_tela_e_desfazer(cheio, pessoa, acao, frase):
    antes = dict(achar(cheio, "Linux"))
    resposta = pessoa.enviar(f"/semana/decidir/{antes['id']}", acao=acao)
    assert frase in texto(resposta) and "Desfazer" in texto(resposta)
    mudanca = cheio.execute("SELECT MAX(id) FROM historico").fetchone()[0]
    assert "voltou para onde estava" in texto(pessoa.enviar(f"/semana/desfazer/{mudanca}"))
    assert dict(achar(cheio, "Linux")) == antes


def test_decidir_duas_vezes_avisa(cheio, pessoa):
    numero = achar(cheio, "Linux")["id"]
    pessoa.enviar(f"/semana/decidir/{numero}", acao="cortar")
    assert pessoa.enviar(f"/semana/decidir/{numero}", acao="cortar").status_code == 400


# ---------- arrastar para outro dia ----------

def test_arrastar_de_ontem_para_amanha_e_desfazer(cheio, pessoa):
    antes = dict(achar(cheio, "Linux"))
    lido = texto(pessoa.enviar("/semana/mudar", tarefa=antes["id"], dia="2027-01-14"))
    assert "Linux ficou para quinta, 14 de janeiro, às 18:00." in lido and "Desfazer" in lido
    assert achar(cheio, "Linux")["dia"] == "2027-01-14"
    mudanca = cheio.execute("SELECT MAX(id) FROM historico").fetchone()[0]
    assert "voltou para onde estava" in texto(pessoa.enviar(f"/semana/desfazer/{mudanca}"))
    assert dict(achar(cheio, "Linux")) == antes


def test_arrastar_avisa_quando_o_dia_passa_do_tempo(cheio, pessoa):
    plano.guardar_disponibilidade(cheio, "ferias", [30] * 7, {}, usar=True)
    lido = texto(pessoa.enviar("/semana/mudar", tarefa=achar(cheio, "Linux")["id"], dia="2027-01-17"))
    assert "Linux ficou para domingo, 17 de janeiro. O dia ficou com" in lido and "você informou 30 min." in lido


def test_arrastar_volta_para_a_mesma_semana(cheio, pessoa):
    numero = achar(cheio, "Linux")["id"]
    ida = pessoa.enviar("/semana/mudar", seguir=False, tarefa=numero, dia="2027-01-20", volta="2027-01-18")
    assert ida.location.endswith("/semana?dia=2027-01-18")
    assert pessoa.enviar("/semana/desfazer/1", seguir=False, volta="").location.endswith("/semana")


@pytest.mark.parametrize("dados", [{}, {"dia": "2027-01-14"}, {"tarefa": "abc", "dia": "2027-01-14"}, {"tarefa": 9999, "dia": "2027-01-14"},
                                   {"tarefa": 1, "dia": "ontem"}, {"tarefa": 1, "dia": "2027-01-11"}])
def test_arrastar_recusa_o_que_nao_vale(cheio, pessoa, dados):
    antes = [tuple(l) for l in cheio.execute("SELECT * FROM tarefas")]
    assert pessoa.enviar("/semana/mudar", **dados).status_code == 400
    assert [tuple(l) for l in cheio.execute("SELECT * FROM tarefas")] == antes


def test_a_semana_diz_o_que_se_arrasta_e_onde_se_solta(cheio, pessoa):
    """Tarefa feita não sai do lugar, e só dá para soltar de hoje em diante."""
    html = pessoa.abrir("/semana").get_data(as_text=True)
    abertas = {l["id"] for l in cheio.execute("SELECT id FROM tarefas WHERE dia BETWEEN '2027-01-11' AND '2027-01-17'"
                                              " AND situacao IN ('pendente', 'andamento')")}
    assert {int(n) for n in re.findall(r'data-tarefa="(\d+)"', html)} == abertas
    onde = re.findall(r'data-dia="([\d-]+)"', html)  # nas janelas, na lista do celular e na faixa da semana seguinte
    assert onde == [f"2027-01-{d}" for d in (13, 14, 15, 16, 17)] * 2 + ["2027-01-18"]
    passada = pessoa.abrir("/semana?dia=2027-01-05").get_data(as_text=True)
    assert re.findall(r'data-dia="([\d-]+)"', passada) == ["2027-01-13"] and "Hoje: quarta, 13 de janeiro" in passada


# ---------- a semana no celular ----------

def dias_escritos(html):
    """O texto de cada dia da lista do celular: {'2027-01-13': 'Quarta, 13/01 hoje, ...'}."""
    return {dia: re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", corpo))
            for dia, corpo in re.findall(r'<(?:section|details) class="dia-escrito" id="dia-([\d-]+)"[^>]*>(.*?)</(?:section|details)>', html, re.S)}


def test_no_celular_a_semana_inteira_vem_por_escrito(cheio, pessoa):
    html = pessoa.abrir("/semana").get_data(as_text=True)
    dias = dias_escritos(html)
    for t in cheio.execute("SELECT dia, titulo FROM tarefas WHERE dia BETWEEN '2027-01-11' AND '2027-01-17' AND situacao <> 'cortada'"):
        assert t["titulo"] in dias[t["dia"]]
    assert "Segunda, 11/01 3 feitas" in dias["2027-01-11"] and '<details class="dia-escrito" id="dia-2027-01-11">' in html
    assert "não feita" in dias["2027-01-12"] and "hoje, 3 h 50" in dias["2027-01-13"] and "livre" in dias["2027-01-17"]
    passada = pessoa.abrir("/semana?dia=2027-01-05").get_data(as_text=True)
    assert "EDO" in dias_escritos(passada)["2027-01-04"] and "<details class=\"dia-escrito" not in passada  # semana antiga vem aberta


def test_compromisso_aparece_no_dia_dele(cheio, pessoa):
    with cheio:
        cheio.execute("INSERT INTO compromissos (titulo, tipo, dia, dia_fim, sem_estudo) VALUES ('Viagem', 'evento', '2027-01-17', '2027-01-17', 1)")
    domingo = dias_escritos(pessoa.abrir("/semana").get_data(as_text=True))["2027-01-17"]
    assert "Viagem" in domingo and "sem estudo" in domingo


def test_montar_diz_o_nome_do_que_entra_em_cada_dia(cheio, pessoa):
    plano.guardar_disponibilidade(cheio, "ferias", [600] * 7, {}, usar=True)
    html = pessoa.abrir("/semana/montar?semana=2027-01-11").get_data(as_text=True)
    escritos, novas = " ".join(dias_escritos(html).values()), re.findall(r'class="vidro nova"[^>]*title="([^",]+)', html)
    assert novas and all(nome in escritos for nome in novas)


def test_cronometro_aberto_em_tarefa_de_ontem_nao_diz_que_faltou_nem_que_esta_em_dia(app, cheio, pessoa):
    pessoa.enviar(f"/foco/comecar/{achar(cheio, 'Linux')['id']}")
    lido = texto(pessoa.abrir("/semana"))
    assert "Linux em foco" in lido and "Semana em dia" not in lido and "não feit" not in lido and "Reduzir" not in lido
    assert "Reduzir" not in texto(pessoa.abrir(f"/tarefas/{achar(cheio, 'Linux')['id']}"))


# ---------- foco ----------

def test_uma_sessao_do_comeco_ao_fim(app, cheio, pessoa):
    cronometro.guardar_pomodoro(cheio, {"ligado": 0})
    numero = achar(cheio, "Busca binária")["id"]
    assert "6 0 : 0 0" in texto(pessoa.enviar(f"/foco/comecar/{numero}"))
    app.hora["agora"] = QUARTA + timedelta(minutes=17, seconds=42)
    lido = texto(pessoa.abrir("/foco"))
    assert "4 2 : 1 8" in lido and "para terminar" in lido
    assert "faltam 43 min" in texto(pessoa.abrir("/"))

    assert "1 7 m i n de Busca binária Você terminou a tarefa?" in texto(pessoa.enviar("/foco/pausar", depois="fim"))
    assert "17 min de Busca binária guardados" in texto(pessoa.enviar("/foco/encerrar", terminou="nao"))
    assert achar(cheio, "Busca binária")["situacao"] == "andamento"

    app.hora["agora"] += timedelta(hours=1)
    assert "4 3 : 0 0" in texto(pessoa.enviar(f"/foco/comecar/{numero}"))
    app.hora["agora"] += timedelta(hours=5)  # esqueceu ligado: o relógio para na meta
    assert "Você terminou a tarefa?" in texto(pessoa.abrir("/foco"))
    pessoa.enviar("/foco/encerrar", terminou="sim")
    assert achar(cheio, "Busca binária")["situacao"] == "feita"
    assert "3/5" in texto(pessoa.abrir("/"))


def test_nao_comeca_duas_ao_mesmo_tempo(cheio, pessoa):
    pessoa.enviar(f"/foco/comecar/{achar(cheio, 'Busca binária')['id']}")
    resposta = pessoa.enviar(f"/foco/comecar/{achar(cheio, 'Estatística')['id']}")
    assert "Encerre Busca binária antes de começar outra tarefa." in texto(resposta)
    assert cheio.execute("SELECT COUNT(*) FROM sessoes WHERE situacao = 'aberta'").fetchone()[0] == 1


def test_marcar_como_feita_sem_cronometro(cheio, pessoa):
    t = achar(cheio, "Linux")
    resposta = pessoa.enviar(f"/tarefas/{t['id']}/situacao", situacao="feita", minutos="35")
    assert "Tarefa feita: Linux, com 35 min de estudo." in texto(resposta)
    assert "Semana em dia" in texto(pessoa.abrir("/semana"))
    pessoa.enviar(f"/tarefas/{t['id']}/situacao", situacao="pendente")
    assert achar(cheio, "Linux")["situacao"] == "pendente"
    assert cheio.execute("SELECT COUNT(*) FROM sessoes WHERE tarefa_id = ?", (t["id"],)).fetchone()[0] == 0


def test_marcar_feita_duas_vezes_nao_soma_nem_quebra(cheio, pessoa):
    t = achar(cheio, "Linux")
    for _ in range(2):  # clique duplo
        assert pessoa.enviar(f"/tarefas/{t['id']}/situacao", situacao="feita", minutos="35").status_code == 200
    assert cheio.execute("SELECT SUM(segundos) FROM sessoes WHERE tarefa_id = ?", (t["id"],)).fetchone()[0] == 35 * 60


# ---------- trilhas ----------

def test_dominar_um_conteudo_acende_e_passa_para_o_proximo(cheio, pessoa):
    c = cheio.execute("SELECT * FROM conteudos WHERE titulo = 'INNER JOIN'").fetchone()
    assert "Agora é INNER JOIN" in texto(pessoa.abrir(f"/trilhas/{c['trilha_id']}"))
    lido = texto(pessoa.enviar(f"/conteudos/{c['id']}/situacao", situacao="dominado"))
    assert "Agora é LEFT JOIN" in lido and "SQL 5 de 20" in lido
    assert pessoa.enviar(f"/conteudos/{c['id']}/situacao", situacao="xyz").status_code == 400


def test_trilha_completa(cheio, pessoa):
    cheio.execute("UPDATE conteudos SET situacao = 'dominado'")
    cheio.commit()
    assert "Trilha completa" in texto(pessoa.abrir("/trilhas/1"))


def test_editar_conteudo_troca_os_links(cheio, pessoa):
    c = cheio.execute("SELECT * FROM conteudos WHERE titulo = 'UNION'").fetchone()
    velhos = [l["link"] for l in cheio.execute("SELECT link FROM referencias WHERE conteudo_id = ? AND link <> ''", (c["id"],))]
    pessoa.enviar(f"/conteudos/{c['id']}/editar", titulo="UNION", minutos="40", no_fim="",
                  material="Aula 1 | https://exemplo.com/a\nCaderno", exercicio="")
    html = pessoa.abrir(f"/conteudos/{c['id']}").get_data(as_text=True)
    assert 'href="https://exemplo.com/a"' in html and "Caderno" in html
    assert velhos and not any(link in html for link in velhos)


# ---------- matérias ----------

def test_cadastrar_preencher_e_arquivar_uma_materia(con, pessoa):
    pessoa.enviar("/materias/nova", nome="Banco de Dados", carga_horaria="60", faculdade="1", situacao="cursando")
    d = con.execute("SELECT * FROM disciplinas").fetchone()
    assert (d["apelido"], d["faculdade"], d["estagio"]) == ("Banco de Dados", 1, 0)
    pessoa.enviar(f"/materias/{d['id']}/conteudos", titulos="Modelo relacional\n\n  Normalização  \n")
    lido = texto(pessoa.enviar(f"/materias/{d['id']}/aulas", dia_semana="2", inicio="08:00", fim="10:00", local="sala 3"))
    assert "Conteúdos, 0 de 2 dominados" in lido and "Quarta, das 08:00 às 10:00, sala 3" in lido
    assert pessoa.enviar(f"/materias/{d['id']}/aulas", dia_semana="2", inicio="10:00", fim="08:00").status_code == 400
    assert "Arquivadas (1)" in texto(pessoa.enviar(f"/materias/{d['id']}/situacao", situacao="arquivada"))
    assert con.execute("SELECT COUNT(*) FROM conteudos WHERE disciplina_id = ?", (d["id"],)).fetchone()[0] == 2


def test_prevista_so_vira_em_curso_com_a_matricula(con, pessoa):
    for nome in ("Banco de Dados", "Redes"):
        pessoa.enviar("/materias/nova", nome=nome, situacao="prevista")
    assert "2 matérias previstas" in texto(pessoa.abrir("/materias"))
    pessoa.enviar("/materias/matricula", disciplina="1")
    assert [l["situacao"] for l in con.execute("SELECT situacao FROM disciplinas ORDER BY id")] == ["cursando", "prevista"]


def test_titulo_avisa_a_materia_parada(app, cheio, pessoa):
    assert "Matérias em dia" in texto(pessoa.abrir("/materias"))
    app.hora["agora"] = QUARTA + timedelta(days=4)
    assert "10 dias sem Estatística" in texto(pessoa.abrir("/materias"))


def test_remover_materia_guarda_as_tarefas(cheio, pessoa):
    antes = quantas(cheio)
    d = cheio.execute("SELECT id FROM disciplinas WHERE apelido = 'EDO'").fetchone()["id"]
    pessoa.enviar(f"/materias/{d}/remover")
    assert quantas(cheio) == antes and cheio.execute("SELECT 1 FROM disciplinas WHERE id = ?", (d,)).fetchone() is None


# ---------- agenda ----------

def test_contagem_regressiva_e_data_prevista(con, pessoa):
    pessoa.enviar("/agenda/novo", titulo="Prova de Redes", tipo="prova", dia="2027-01-26")
    lido = texto(pessoa.abrir("/agenda?dia=2027-01-26"))
    assert "Prova de Redes em 13 dias" in lido and "data prevista" in lido
    assert "Prova de Redes em 13 dias, data prevista" in texto(pessoa.abrir("/"))


def test_evento_bloqueia_o_estudo_nos_dias_dele(con, pessoa):
    pessoa.enviar("/tarefas/nova", titulo="SQL", dia="2027-01-23")
    lido = texto(pessoa.enviar("/agenda/novo", titulo="Viagem", tipo="evento", dia="2027-01-22", dia_fim="2027-01-24",
                               sem_estudo="1", confirmado="1"))
    assert "Há 1 tarefa nesses dias" in lido and "Dia sem estudo." in lido
    resposta = pessoa.enviar("/tarefas/nova", titulo="Outra", dia="2027-01-24")
    assert resposta.status_code == 400 and "marcado como sem estudo: Viagem" in texto(resposta)
    con.execute("DELETE FROM tarefas")
    con.commit()


def test_compromisso_com_datas_trocadas(pessoa):
    resposta = pessoa.enviar("/agenda/novo", titulo="X", tipo="evento", dia="2027-01-20", dia_fim="2027-01-10", inicio="10:00", fim="09:00")
    assert resposta.status_code == 400
    assert "não pode vir antes" in texto(resposta) and "depois do começo" in texto(resposta)


def test_horas_por_dia_nao_informado_e_diferente_de_zero(con, pessoa):
    pessoa.enviar("/disponibilidade", modo="semestre", usar="1", dia0="120", dia6="0")
    assert [tuple(l) for l in con.execute("SELECT modo, dia_semana, minutos FROM disponibilidade ORDER BY 2")] == [
        ("semestre", 0, 120), ("semestre", 6, 0)]
    lido = texto(pessoa.enviar("/tarefas/nova", titulo="SQL", dia="2027-01-18", minutos="150"))
    assert "O dia ficou com 2 h 30, e você informou 2 h." in lido


# ---------- erros ----------

def test_paginas_de_erro_falam_portugues(pessoa):
    assert "Não achei" in texto(pessoa.abrir("/nada")) and "Não achei" in texto(pessoa.abrir("/tarefas/999"))
    resposta = pessoa.abrir("/foco/comecar/1")  # endereço que só recebe formulário
    assert resposta.status_code == 405 and "Não achei" in texto(resposta)


def test_falha_no_codigo_nao_mostra_detalhes(app, pessoa, monkeypatch):
    app.config["PROPAGATE_EXCEPTIONS"] = False
    monkeypatch.setattr("estudos.telas.hoje.plano.do_dia", lambda *a: 1 / 0)
    resposta = pessoa.abrir("/")
    assert resposta.status_code == 500 and "Deu erro" in texto(resposta)
    assert "ZeroDivisionError" not in resposta.get_data(as_text=True)


# ---------- foco em ciclos e ajustes ----------

def test_a_tela_de_foco_muda_com_o_ciclo(app, cheio, pessoa):
    n = cheio.execute("SELECT id FROM tarefas WHERE titulo = 'Busca binária'").fetchone()["id"]
    lido = texto(pessoa.enviar(f"/foco/comecar/{n}"))
    assert "2 5 : 0 0 para o intervalo Busca binária, ciclo 1 de 3" in lido.replace("Busca binária , ciclo", "Busca binária, ciclo") and "Pausar" in lido
    app.hora["agora"] += timedelta(minutes=26)
    html = pessoa.abrir("/foco").get_data(as_text=True)
    assert 'data-fase="pausa"' in html and "Pular a pausa" in html and "descanso.svg" in html
    app.hora["agora"] += timedelta(minutes=10)
    assert "a pausa acabou" in texto(pessoa.abrir("/foco"))
    assert "para o intervalo" in texto(pessoa.enviar("/foco/retomar"))


def test_ajustes_do_foco(cheio, pessoa):
    lido = texto(pessoa.enviar("/ajustes/foco", ligado="1", foco="40", pausa="10", pausa_longa="30", ciclos="3", som="1"))
    assert "Guardado: 40 min de foco e 10 de pausa." in lido
    assert cronometro.pomodoro(cheio) == {"ligado": 1, "foco": 40, "pausa": 10, "pausa_longa": 30, "ciclos": 3, "som": 1, "avisos": 0}
    resposta = pessoa.enviar("/ajustes/foco", ligado="1", foco="0", pausa="x")
    assert resposta.status_code == 400 and "de 5 a 120" in texto(resposta)
    assert cronometro.pomodoro(cheio)["foco"] == 40
    pessoa.enviar("/ajustes/foco")
    assert not cronometro.pomodoro(cheio)["ligado"]
