"""Exercícios nas telas: rodar código, anotar o que foi feito no papel, cadastrar e conferir."""
import re

import pytest

from conftest import texto
from estudos import questoes


def numero(con, codigo):
    return con.execute("SELECT id FROM questoes WHERE codigo = ?", (codigo,)).fetchone()["id"]


def materia(con, apelido="EDO"):
    return con.execute("SELECT id FROM disciplinas WHERE apelido = ?", (apelido,)).fetchone()["id"]


# ---------- a lista ----------

def test_lista_mostra_cada_assunto_e_a_proxima_questao(cheio, pessoa):
    lido = texto(pessoa.abrir("/exercicios"))
    assert "Exercícios de Algoritmos" in lido and "Busca binária" in lido and "Resolver agora roda aqui no site" in lido
    lido = texto(pessoa.abrir(f"/exercicios?de=d{materia(cheio)}"))
    assert "Exercícios de EDO" in lido and "É uma contagem do passado, não uma previsão." in lido
    assert lido.index("Equações separáveis") < lido.index("Linear de 1ª ordem") < lido.index("2ª ordem homogênea")


def test_abas_separam_novas_e_para_refazer(cheio, pessoa):
    de = f"de=d{materia(cheio)}"
    refazer, novas = (texto(pessoa.abrir(f"/exercicios?{de}&ver={aba}")) for aba in ("refazer", "novas"))
    assert "Fator integrante com coeficiente constante" in refazer and "Duas raízes reais" not in refazer.split("Resolver")[0]
    assert "Duas raízes reais" in novas and "Uma equação que se separa" not in novas
    assert "Exemplo B" in texto(pessoa.abrir(f"/exercicios?{de}&ver=provas"))


def test_sem_questoes_vai_direto_para_o_cadastro(con, pessoa):
    con.execute("DELETE FROM questoes")
    con.commit()
    assert "Nova questão" in texto(pessoa.abrir("/exercicios"))


# ---------- rodar aqui ----------

def test_sql_errado_depois_certo(con, pessoa):
    n = numero(con, "sql-select-1")
    solucao = re.search(r'"solucao": "(.*?)(?<!\\)"', questoes.uma(con, n)["pratica"])[1].replace("\\n", "\n")
    assert "Ainda não." in texto(pessoa.enviar(f"/exercicios/{n}", resposta="SELECT 1"))
    lido = texto(pessoa.enviar(f"/exercicios/{n}", resposta=solucao))
    assert "Certo." in lido and "Próximo:" in lido and "13/01, acertei" in lido
    assert len(questoes.tentativas(con, n)) == 1
    assert solucao.split("\n")[0].split()[0] in pessoa.abrir(f"/exercicios/{n}").get_data(as_text=True)  # o que você escreveu fica


def test_python_mostra_o_teste_que_falhou(con, pessoa):
    n = numero(con, "py-lacos-2")
    lido = texto(pessoa.enviar(f"/exercicios/{n}", resposta="input(); input(); print(0)"))
    assert "Ainda não." in lido and "Esperado" in lido and "O seu" in lido


def test_dicas_e_solucao_ficam_fechadas(con, pessoa):
    html = pessoa.abrir(f"/exercicios/{numero(con, 'sql-inner-2')}").get_data(as_text=True)
    assert "Dica 1" in html and "Ver a solução" in html and "<details open" not in html.split("Se travar")[1]


def test_resposta_em_branco_nao_conta_como_erro(con, pessoa):
    n = numero(con, "py-lacos-2")
    assert "Escreva o código antes de rodar." in texto(pessoa.enviar(f"/exercicios/{n}", resposta="  "))
    assert questoes.tentativas(con, n) == []


def test_da_para_desligar_o_codigo_antes_de_publicar(app, con, pessoa):
    app.config["RODA_CODIGO"] = False
    n = numero(con, "py-lacos-2")
    assert pessoa.enviar(f"/exercicios/{n}", resposta="print(1)").status_code == 400
    assert questoes.tentativas(con, n) == [] and "Rodar" not in texto(pessoa.abrir(f"/exercicios/{n}"))


# ---------- no papel ----------

def test_anotar_o_resultado_e_onde_errou(cheio, pessoa):
    n = numero(cheio, "exemplo-edo-b2")
    html = pessoa.abrir(f"/exercicios/{n}").get_data(as_text=True)
    assert html.index("Ver a resposta") < html.index("C₁e^(2x)") and "<details open" not in html
    lido = texto(pessoa.enviar(f"/exercicios/{n}/resultado", resultado="errou", minutos="25", erro="troquei as raízes"))
    assert "Ela volta em 15/01." in lido and "troquei as raízes" in lido and "25 min" in lido
    assert questoes.uma(cheio, n)["estado"] == "refazer"
    pessoa.enviar(f"/exercicios/{n}/resultado", resultado="acertou")
    assert questoes.uma(cheio, n)["estado"] == "certa" and len(questoes.tentativas(cheio, n)) == 2
    pessoa.enviar(f"/exercicios/{n}/erro", erro="outra anotação")
    assert [t["erro"] for t in questoes.tentativas(cheio, n)] == ["outra anotação", "troquei as raízes"]


@pytest.mark.parametrize("dados", [{"resultado": "quase"}, {}, {"resultado": "acertou", "minutos": "-5"}, {"resultado": "acertou", "minutos": "x"}])
def test_resultado_invalido_nao_entra(cheio, pessoa, dados):
    n = numero(cheio, "exemplo-edo-b2")
    assert pessoa.enviar(f"/exercicios/{n}/resultado", **dados).status_code == 400
    assert questoes.tentativas(cheio, n) == []


# ---------- cadastrar ----------

def test_questao_pela_metade_e_completada_depois(cheio, pessoa):
    d = materia(cheio)
    assunto = cheio.execute("SELECT id FROM conteudos WHERE titulo = 'Linear de 1ª ordem'").fetchone()["id"]
    lido = texto(pessoa.enviar("/exercicios/novo", de=f"d{d}", titulo="Da lista 2"))
    assert "Questão salva: Da lista 2." in lido
    n = cheio.execute("SELECT MAX(id) FROM questoes").fetchone()[0]
    pessoa.enviar(f"/exercicios/{n}/editar", titulo="Da lista 2", enunciado="Resolva `y' = y`.", conteudo=assunto, nivel="2")
    q = questoes.uma(cheio, n)
    assert (q["enunciado"], q["nivel"]) == ("Resolva `y' = y`.", 2)
    assert [c["id"] for c in questoes.conteudos_da(cheio, n)] == [assunto]
    pessoa.enviar(f"/exercicios/{n}/remover")
    assert questoes.uma(cheio, n) is None


def test_questao_de_prova_nova_entra_na_conta_do_que_mais_cai(cheio, pessoa):
    d = materia(cheio)
    assunto = cheio.execute("SELECT id FROM conteudos WHERE titulo = '2ª ordem homogênea'").fetchone()["id"]
    pessoa.enviar("/exercicios/novo", de=f"d{d}", titulo="Q1", conteudo=assunto, nova_prova="2026.2", nova_avaliacao="1")
    caiu = {c["titulo"]: (c["caiu"], c["provas"]) for c in questoes.frequencia(cheio, d)[1]["conteudos"]}
    assert caiu["2ª ordem homogênea"] == (2, 4) and caiu["Equações separáveis"] == (3, 4)


def test_questao_nao_aceita_assunto_nem_prova_de_outra_materia(cheio, pessoa):
    d, outra = materia(cheio), materia(cheio, "Discreta")
    prova = cheio.execute("SELECT id FROM provas WHERE disciplina_id = ?", (outra,)).fetchone()["id"]
    assunto = cheio.execute("SELECT id FROM conteudos WHERE disciplina_id = ?", (outra,)).fetchone()["id"]
    antes = cheio.execute("SELECT COUNT(*) FROM questoes").fetchone()[0]
    assert pessoa.enviar("/exercicios/novo", de=f"d{d}", titulo="X", prova=prova).status_code == 400
    assert cheio.execute("SELECT COUNT(*) FROM questoes").fetchone()[0] == antes
    pessoa.enviar("/exercicios/novo", de=f"d{d}", titulo="X", conteudo=assunto)
    assert questoes.conteudos_da(cheio, antes + 1) == []


@pytest.mark.parametrize("acao", ["editar", "remover"])
def test_exercicio_de_arquivo_nao_muda_pelo_site(con, pessoa, acao):
    n = numero(con, "sql-select-1")
    assert pessoa.abrir(f"/exercicios/{n}/{acao}").status_code == 400
    assert pessoa.enviar(f"/exercicios/{n}/{acao}", titulo="x").status_code == 400
    assert questoes.uma(con, n)["titulo"] != "x"


# ---------- conferir ----------

def test_conferir_uma_questao_e_depois_a_prova(cheio, pessoa):
    n = numero(cheio, "exemplo-edo-a1")
    assert "A conferir" in texto(pessoa.abrir(f"/exercicios/{n}"))
    assert "Questão conferida" in texto(pessoa.enviar(f"/exercicios/{n}/conferir"))
    prova = questoes.uma(cheio, n)["prova_id"]
    assert "Prova aprovada: EDO Exemplo A." in texto(pessoa.enviar(f"/provas/{prova}/conferir"))
    assert all(q["conferida"] for q in questoes.buscar(cheio, "q.prova_id = :p", p=prova))
    assert not all(q["conferida"] for q in questoes.buscar(cheio, "q.tipo = 'papel'"))  # só aquela prova


# ---------- recortes ----------

def test_recorte_so_sai_da_pasta_de_recortes(app, tmp_path, pessoa):
    (tmp_path / "questoes").mkdir()
    (tmp_path / "questoes" / "r1.png").write_bytes(b"\x89PNG")
    (tmp_path / "segredo.png").write_bytes(b"x")
    resposta = pessoa.abrir("/recortes/r1.png")
    assert resposta.status_code == 200 and resposta.mimetype == "image/png"
    for nome in ("../teste.db", "..%2Fteste.db", "..%5Csegredo.png", "../segredo.png", "teste.db", "r1.png/", "R1.PNG", "nao-tem.png"):
        assert pessoa.abrir(f"/recortes/{nome}").status_code == 404, nome


# ---------- nas outras telas ----------

def test_conteudo_da_trilha_mostra_os_exercicios_daqui(cheio, pessoa):
    c = cheio.execute("SELECT id FROM conteudos WHERE titulo = 'INNER JOIN'").fetchone()["id"]
    lido = texto(pessoa.abrir(f"/conteudos/{c}"))
    assert "Os produtos de cada pedido" in lido


def test_materia_mostra_o_que_mais_cai(cheio, pessoa):
    lido = texto(pessoa.abrir(f"/materias/{materia(cheio)}"))
    assert "🔴 caiu em 3 de 3" in lido and "do que mais cai para o que menos cai" in lido
