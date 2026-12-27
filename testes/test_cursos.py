"""A aba de cursos: o que a lista promete, o que você marca e os cursos que você mesmo acrescenta."""
import re
from html import unescape

import pytest

from conftest import texto
from estudos import catalogo, plano

TODOS = catalogo.recomendados()
CODIGOS = [c["codigo"] for c in TODOS]
# As doze informações que toda recomendação precisa ter
CAMPOS = ("nome", "plataforma", "resumo", "aprende", "antes", "nivel", "duracao", "idioma", "preco", "certificado",
          "link", "por_que")


def quantos(con):
    return con.execute("SELECT COUNT(*) FROM cursos").fetchone()[0]


def ler(resposta):
    return unescape(texto(resposta))


def simples(escrito):
    """Só com espaços comuns, como a função texto() devolve a página."""
    return " ".join(escrito.split())


def marcar(pessoa, codigo, situacao):
    return pessoa.enviar(f"/cursos/{codigo}/situacao", situacao=situacao)


# ---------- o arquivo das recomendações ----------

def test_toda_recomendacao_traz_as_doze_informacoes():
    for c in TODOS:
        assert all(c.get(campo) for campo in CAMPOS), c["codigo"]
        assert c["nivel"] in ("iniciante", "intermediário", "avançado"), c["codigo"]
        assert c["prioridade"] in (1, 2, 3, None) and c["por_causa_de"] and c["selo"], c["codigo"]
        assert c["minutos"] is None or 0 < c["minutos"][0] <= c["minutos"][1], c["codigo"]
        assert c["tamanho"], f"{c['codigo']}: sem horas, diga o tamanho de outro jeito"


def test_o_que_nao_e_gratis_avisa_na_lista_e_no_preco(pessoa):
    """O rodapé da lista promete: ou é grátis, ou a linha do curso diz que pede a assinatura do Skill Builder."""
    lido = ler(pessoa.abrir("/cursos"))
    assert "são grátis, menos os que dizem “na assinatura” ou “só no plano anual”" in lido
    assert {c.get("acesso") for c in TODOS} == {None, "na assinatura", "só no plano anual"}
    for c in TODOS:
        if not c.get("acesso"):
            assert c["preco"].startswith("Grátis"), f"{c['codigo']}: diga no campo acesso o que ele pede"
            continue
        assert c["plataforma"] == "AWS Skill Builder" and "Skill Builder" in c["preco"], c["codigo"]
        assert "US$\u00a0449" in c["preco"] and ("US$\u00a029" in c["preco"]) == (c["acesso"] == "na assinatura")
        assert f"{c['nome']} AWS Skill Builder, em {c['idioma']}, {c['selo']}, {c['acesso']}" in lido


def test_todas_as_areas_pedidas_tem_curso():
    assert {a["nome"] for a in catalogo.ler()["areas"] if a["cursos"]} == {
        "Banco de Dados", "Dados", "Inteligência Artificial", "Desenvolvimento", "Redes e Linux", "QA",
        "AWS e Cloud", "DevOps", "Cibersegurança"}


def test_os_codigos_servem_de_endereco_e_as_ligacoes_existem():
    assert len(CODIGOS) == len(set(CODIGOS))
    for c in TODOS:
        assert re.fullmatch(r"[a-z0-9-]+", c["codigo"]) and c["codigo"] != "novo", c["codigo"]
        assert not c["codigo"].startswith("meu-"), "esse começo é dos cursos que você acrescenta"
        assert set(c.get("depois_de", [])) <= set(CODIGOS) - {c["codigo"]}, c["codigo"]
    assert {s["codigo"] for s in catalogo.ler()["comece_por"]} <= set(CODIGOS)


def test_os_links_sao_seguros_e_nada_esta_na_lista_e_fora_dela():
    dados = catalogo.ler()
    dentro, fora = [c["link"] for c in TODOS], [f["link"] for f in dados["fora"]]
    assert all(link.startswith("https://") for link in dentro + fora + [a["link"] for a in dados["aws"]])
    assert len(dentro) == len(set(dentro)) and not set(dentro) & set(fora)


def test_o_idioma_nao_e_motivo_para_indicar_um_curso():
    """Inglês e português valem o mesmo: o idioma aparece como informação, e o motivo fala do curso."""
    motivos = [c["por_que"] for c in TODOS] + [s["motivo"] for s in catalogo.ler()["comece_por"]]
    assert not [m for m in motivos if re.search(r"em (português|inglês)", m)]


def test_o_arquivo_nao_fala_de_assunto_particular():
    """Ele é público, como as aulas: nada de dia marcado, nota, candidatura, assinatura sua ou o que você não sabe."""
    cru = catalogo.ARQUIVO.read_text("utf-8").lower()
    assert not re.search(r"candidatura|reprov|vaga|entrevista|lacuna|\bdia \d\d/\d\d|\b\d\d/\d\d/\d\d", cru)
    assert not re.search(r"(seu|sua|você tem|você já tem|você assina).{0,20}(plano|assinatura)", cru)


# ---------- as páginas ----------

def test_a_lista_mostra_o_que_ajuda_a_escolher(pessoa):
    lido = ler(pessoa.abrir("/cursos"))
    for c in TODOS:
        assert f"{c['nome']} {c['plataforma']}, em {c['idioma']}, {c['selo']}" in lido
    for parte in catalogo.ler()["aws"] + catalogo.ler()["fora"]:
        assert simples(f"{parte['nome']} {parte['texto']}") in lido


def test_a_pagina_do_curso_mostra_as_doze_informacoes(pessoa):
    for c in TODOS:
        resposta = pessoa.abrir(f"/cursos/{c['codigo']}")
        lido, html = ler(resposta), unescape(resposta.get_data(as_text=True))
        for campo in set(CAMPOS) - {"aprende", "link", "idioma", "nivel"}:
            assert simples(c[campo]) in lido, f"{c['codigo']}: falta {campo}"
        assert all(item in lido for item in c["aprende"]), c["codigo"]
        assert f"Idioma {c['idioma'].capitalize()}" in lido and f"Nível {c['nivel'].capitalize()}" in lido
        # Abre em outra aba, e a página de lá não consegue mexer nesta
        assert f'href="{c["link"]}" target="_blank" rel="noopener noreferrer">Abrir o curso' in html


def test_o_que_vem_antes_some_quando_voce_conclui(pessoa):
    assert "Antes deste, vale fazer Pandas" in ler(pessoa.abrir("/cursos/kaggle-ml"))
    marcar(pessoa, "kaggle-pandas", "concluido")
    assert "vale fazer" not in ler(pessoa.abrir("/cursos/kaggle-ml"))


# ---------- salvar, fazer e concluir ----------

def test_a_situacao_troca_sem_repetir_o_curso(con, pessoa):
    for situacao, escrito in catalogo.SITUACOES.items():
        assert f"Pandas: {escrito}." in ler(marcar(pessoa, "kaggle-pandas", situacao))
        assert quantos(con) == 1
        for aba in catalogo.SITUACOES:
            lido = ler(pessoa.abrir(f"/cursos?ver={aba}"))
            assert ("Pandas Kaggle Learn" in lido) == (aba == situacao)
            assert "Linux Unhatched Cisco" not in lido


def test_tirar_da_lista_nao_apaga_a_recomendacao(con, pessoa):
    marcar(pessoa, "kaggle-pandas", "salvo")
    lido = ler(marcar(pessoa, "kaggle-pandas", "nenhuma"))
    assert "Pandas saiu da sua lista. A recomendação continua aqui." in lido and "Abrir o curso" in lido
    assert quantos(con) == 0


def test_o_titulo_e_as_abas_contam_o_que_voce_marcou(pessoa):
    assert ler(pessoa.abrir("/cursos")).count("Cursos complementares") == 1
    marcar(pessoa, "tau-pytest", "concluido")
    assert "1 curso concluído" in ler(pessoa.abrir("/cursos"))
    marcar(pessoa, "kaggle-pandas", "fazendo")
    marcar(pessoa, "github-intro", "fazendo")
    lido = ler(pessoa.abrir("/cursos"))
    assert "2 cursos em andamento" in lido
    assert f"Todos {len(TODOS)} Salvos Fazendo 2 Concluídos 1" in lido


def test_o_painel_mostra_primeiro_o_que_esta_em_andamento(pessoa):
    assert "Pandas, 4 h Sugestão para começar" in ler(pessoa.abrir("/cursos"))
    marcar(pessoa, "cs50-sql", "salvo")
    assert "with SQL Você salvou este para depois." in ler(pessoa.abrir("/cursos"))
    marcar(pessoa, "docker-inicio", "fazendo")
    assert "Docker containers Você está fazendo este." in ler(pessoa.abrir("/cursos"))
    for codigo in ("cs50-sql", "docker-inicio", *(s["codigo"] for s in catalogo.ler()["comece_por"])):
        marcar(pessoa, codigo, "concluido")
    assert "As sugestões para começar já estão marcadas." in ler(pessoa.abrir("/cursos"))


def test_endereco_e_situacao_desconhecidos(con, pessoa):
    assert pessoa.abrir("/cursos/nao-existe").status_code == 404
    assert marcar(pessoa, "nao-existe", "salvo").status_code == 404
    assert marcar(pessoa, "kaggle-pandas", "talvez").status_code == 400
    assert pessoa.enviar("/cursos/kaggle-pandas/situacao").status_code == 400
    assert pessoa.abrir("/cursos?ver=talvez").status_code == 200
    assert quantos(con) == 0


# ---------- os cursos que você acrescenta ----------

def test_registrar_um_curso_que_nao_esta_na_lista(con, pessoa):
    lido = ler(pessoa.enviar("/cursos/novo", nome="Cálculo numérico", plataforma="Escola livre",
                             link="https://example.com/curso", situacao="concluido"))
    assert "Cálculo numérico entrou nos seus cursos." in lido and "marcado em 13/01/2027" in lido
    assert "Seus outros cursos Cálculo numérico Escola livre concluído" in ler(pessoa.abrir("/cursos"))
    # Outro com o mesmo nome é outro curso, e a situação de um não mexe na do outro
    pessoa.enviar("/cursos/novo", nome="Cálculo numérico", situacao="salvo")
    assert sorted(l["situacao"] for l in con.execute("SELECT situacao FROM cursos")) == ["concluido", "salvo"]


@pytest.mark.parametrize("dados", [
    {"nome": ""}, {"nome": "x" * 121}, {"nome": "Curso", "situacao": "talvez"},
    {"nome": "Curso", "link": "javascript:alert(1)"}, {"nome": "Curso", "link": "example.com"},
])
def test_formulario_com_problema_nao_grava(con, pessoa, dados):
    assert pessoa.enviar("/cursos/novo", **dados).status_code == 400
    assert quantos(con) == 0


def test_nome_com_html_aparece_como_texto(pessoa):
    html = pessoa.enviar("/cursos/novo", nome="<script>alert(1)</script>").get_data(as_text=True)
    assert "<script>alert(1)" not in html and "&lt;script&gt;alert(1)" in html


def test_remover_pede_confirmacao_e_so_vale_para_os_seus(con, pessoa):
    pessoa.enviar("/cursos/novo", nome="Cálculo numérico")
    codigo = con.execute("SELECT codigo FROM cursos").fetchone()["codigo"]
    assert "não dá para desfazer" in ler(pessoa.abrir(f"/cursos/{codigo}/remover")) and quantos(con) == 1
    assert "Curso removido: Cálculo numérico." in ler(pessoa.enviar(f"/cursos/{codigo}/remover")) and quantos(con) == 0
    marcar(pessoa, "kaggle-pandas", "salvo")
    assert pessoa.abrir("/cursos/kaggle-pandas/remover").status_code == 404
    assert pessoa.enviar("/cursos/kaggle-pandas/remover").status_code == 404 and quantos(con) == 1


def test_recomendacao_que_saiu_do_arquivo_continua_nos_seus(con, pessoa):
    with con:
        con.execute("INSERT INTO cursos (codigo, nome, plataforma, link, situacao, marcado_em)"
                    " VALUES ('curso-antigo', 'Curso antigo', 'Escola', 'https://example.com', 'concluido', '2027-01-10')")
    assert "Seus outros cursos Curso antigo Escola concluído" in ler(pessoa.abrir("/cursos"))
    assert "marcado em 10/01/2027" in ler(pessoa.abrir("/cursos/curso-antigo"))


# ---------- com o resto do site ----------

def test_a_conta_de_semanas_usa_as_horas_que_voce_informou(con, pessoa):
    cs50, khan = catalogo.um(con, "cs50-sql"), catalogo.um(con, "khan-estatistica")
    assert catalogo.no_seu_ritmo(con, cs50) is None  # sem as suas horas, o site não chuta
    plano.guardar_disponibilidade(con, "ferias", [0] * 5 + [180, 180], {"comeco": "", "comeco_fds": ""})
    assert catalogo.no_seu_ritmo(con, cs50) == {"por_semana": 360, "menos": 7, "mais": 24}  # 42 h ÷ 6 h e 140 h ÷ 6 h
    assert catalogo.no_seu_ritmo(con, khan) is None  # a página dele não diz as horas
    assert "De 7 a 24 semanas, se as 6 h por semana que você informou" in ler(pessoa.abrir("/cursos/cs50-sql"))
    assert "Cabe em uma semana, se as 6 h" in ler(pessoa.abrir("/cursos/kaggle-pandas"))


def test_planejar_abre_a_tarefa_preenchida(cheio, pessoa):
    assert 'href="/tarefas/nova?curso=kaggle-pandas"' in pessoa.abrir("/cursos/kaggle-pandas").get_data(as_text=True)
    html = pessoa.abrir("/tarefas/nova?curso=kaggle-pandas").get_data(as_text=True)
    material = "Página do curso | https://www.kaggle.com/learn/pandas"
    assert 'value="Pandas"' in html and material in html
    lido = ler(pessoa.enviar("/tarefas/nova", titulo="Pandas", minutos="50", categoria="estudo", prioridade="2",
                             dia="2027-01-14", hora="09:00", material=material))
    assert "Pandas entrou no plano" in lido
