"""As questões da MFP, do Codeforces e do LeetCode, e o que volta dos envios feitos lá."""
import json
from datetime import timedelta
from urllib.error import HTTPError, URLError

import pytest

from conftest import QUARTA, texto
from estudos import banco, fontes, questoes, sugestoes

def a(con, codigo):
    return questoes.buscar(con, "q.codigo = :c", c=codigo)[0]


def envio(numero, veredito, quando=QUARTA, contest=4, letra="A", testes=2):
    return {"id": numero, "verdict": veredito, "creationTimeSeconds": int(quando.timestamp()), "passedTestCount": testes,
            "problem": {"contestId": contest, "index": letra}}


# ---------- as questões ----------

def test_cada_questao_sabe_de_onde_veio(con):
    mfp, cf, lc = a(con, "mfp-2026-1-a"), a(con, "cf-4a"), a(con, "lc-1")
    assert mfp["de"] == "MFP 2026, 1ª fase, problema A" and mfp["resolveram"] == 778
    assert mfp["enviar"] == "https://codeforces.com/group/9CNwiex6Ir/contest/693848/submit/A"
    assert cf["de"] == "Codeforces 4A" and cf["nota"] == 800
    assert cf["link"] == "https://codeforces.com/problemset/problem/4/A"
    assert cf["enviar"] == "https://codeforces.com/problemset/submit/4/A"
    assert lc["de"] == "LeetCode 1" and lc["link"] == lc["enviar"] == "https://leetcode.com/problems/two-sum/"


def test_todas_tem_assunto_da_trilha_link_e_dica(con):
    for fonte, minimo in (("mfp", 60), ("codeforces", 60), ("leetcode", 50)):
        lista = questoes.da_fonte(con, 2, fonte) or questoes.da_fonte(con, 1, fonte)
        assert len(lista) >= minimo
        assert all(q["assunto"] and q["link"].startswith("https://") and q["enviar"] and q["dicas"] for q in lista)


def test_as_de_fora_nao_travam_a_trilha(con):
    """Um assunto fica pronto com as questões do site, mesmo sem fazer nenhuma da MFP."""
    lacos = con.execute("SELECT id FROM conteudos WHERE titulo = 'Laços'").fetchone()["id"]
    todas = questoes.do_conteudo(con, lacos)
    for q in todas:
        if not q["fonte"]:
            questoes.registrar(con, q, "acertou", QUARTA)
    n = questoes.resumo(con)[lacos]
    assert n["total"] == n["feitas"] == n["certas"] < len(todas) and n["outras"] == len(todas) - n["total"]
    assert sugestoes._pronto(n)
    assert [bool(q["fonte"]) for q in todas] == sorted(bool(q["fonte"]) for q in todas)  # as do site vêm antes


def test_atualizar_os_arquivos_nao_traz_de_volta_nem_apaga(app, con):
    q = a(con, "cf-4a")
    questoes.registrar(con, q, "acertou", QUARTA)
    questoes.tirar(con, q["id"])
    banco.preparar(app.config["BANCO"])
    assert questoes.uma(con, q["id"]) is None
    questoes.tirar(con, q["id"], tirada=False)
    assert questoes.uma(con, q["id"])["estado"] == "certa"


# ---------- as telas ----------

@pytest.mark.parametrize("aba, partes", [
    ("mfp", ["2026, 1ª fase , 0 de 8", "Ada no País das Maravilhas problema A, fácil, 778 pessoas resolveram", "MFP 2026"]),
    ("codeforces", ["Watermelon Entrada e saída, nota 800", "Pôr o usuário"]),
    ("leetcode", ["Two Sum Dicionário, fácil", "passou também no LeetCode"])])
def test_abas(con, pessoa, aba, partes):
    lido = texto(pessoa.abrir(f"/exercicios?ver={aba}"))
    assert all(p in lido for p in partes), [p for p in partes if p not in lido]
    assert "A mais fácil" in lido


def test_materia_e_sql_nao_tem_essas_abas(cheio, pessoa):
    d = cheio.execute("SELECT id FROM disciplinas WHERE apelido = 'EDO'").fetchone()["id"]
    sql = cheio.execute("SELECT id FROM trilhas WHERE nome = 'SQL'").fetchone()["id"]
    for de in (f"d{d}", f"t{sql}"):
        lido = texto(pessoa.abrir(f"/exercicios?de={de}&ver=mfp"))
        assert "Codeforces" not in lido and "Por assunto" in lido


def test_a_prova_mais_nova_vem_antes_e_a_primeira_fase_antes_da_final(con, pessoa):
    lido = texto(pessoa.abrir("/exercicios?ver=mfp"))
    onde = [lido.index(f"{p} , 0 de") for p in ("2026, 1ª fase", "2026, final", "2025, 1ª fase", "2025, final", "2024, 1ª fase", "2023")]
    assert onde == sorted(onde)


def test_pagina_da_questao_tem_original_enviar_e_tirar(con, pessoa):
    n = a(con, "mfp-2026-1-a")["id"]
    html = pessoa.abrir(f"/exercicios/{n}").get_data(as_text=True)
    assert 'href="https://codeforces.com/group/9CNwiex6Ir/contest/693848/problem/A"' in html
    assert "Copiar e abrir no Codeforces" in html and "Tirar da lista" in html and "data-perguntar" not in html
    comum = questoes.buscar(con, "q.codigo = 'py-lacos-2'")[0]["id"]
    assert "Codeforces" not in pessoa.abrir(f"/exercicios/{comum}").get_data(as_text=True).split("Sobre")[0]


def test_resolver_aqui_leva_a_proxima_da_mesma_prova(con, pessoa):
    q = a(con, "mfp-2026-1-a")
    lido = texto(pessoa.enviar(f"/exercicios/{q['id']}", resposta="print(int(input()) * int(input()))"))
    assert "Certo." in lido and "Enviar ao Codeforces" in lido
    titulo = lido.split("Próximo: ")[1]
    assert any(titulo.startswith(o["titulo"]) for o in questoes.buscar(con, "q.edicao = '2026, 1ª fase' AND q.id <> :i", i=q["id"]))


def test_tirar_da_lista_e_trazer_de_volta(con, pessoa):
    n = a(con, "cf-4a")["id"]
    lido = texto(pessoa.enviar(f"/exercicios/{n}/tirar"))
    assert "Watermelon saiu da lista. Trazer de volta" in lido and "1 questão que você tirou" in lido
    assert pessoa.abrir(f"/exercicios/{n}").status_code == 404
    assert "Watermelon voltou para a lista." in texto(pessoa.enviar(f"/exercicios/{n}/trazer"))
    assert pessoa.abrir(f"/exercicios/{n}").status_code == 200


def test_as_do_site_nao_saem_da_lista(con, pessoa):
    n = a(con, "py-lacos-2")["id"]
    assert pessoa.enviar(f"/exercicios/{n}/tirar").status_code == 400
    assert pessoa.enviar(f"/exercicios/{n}/la", passou="1").status_code == 400
    assert questoes.uma(con, n) and questoes.tentativas(con, n) == []


def test_dizer_que_passou_ou_nao_passou_la(con, pessoa):
    n = a(con, "mfp-2026-1-a")["id"]
    lido = texto(pessoa.enviar(f"/exercicios/{n}/la", passou="0"))
    assert "não passou no Codeforces. Ela volta em 15/01." in lido and "errei no Codeforces" in lido
    pessoa.enviar(f"/exercicios/{n}/la", passou="0")
    assert [t["recusados"] for t in questoes.tentativas(con, n)] == [2]  # no mesmo dia é um erro só
    lido = texto(pessoa.enviar(f"/exercicios/{n}/la", passou="1"))
    q = questoes.uma(con, n)
    assert "passou no Codeforces." in lido and q["estado"] == "certa" and q["aceita"]
    assert pessoa.enviar(f"/exercicios/{n}/la", passou="talvez").status_code == 400


def test_passar_aqui_e_depois_la_e_um_acerto_so(con, pessoa):
    q = a(con, "lc-1")
    questoes.registrar(con, q, "acertou", QUARTA - timedelta(days=3), resposta="o meu código")
    pessoa.enviar(f"/exercicios/{q['id']}/la", passou="1")
    (tentativa,) = questoes.tentativas(con, q["id"])
    assert tentativa["onde"] == "leetcode" and tentativa["resposta"] == "o meu código"


def test_errar_depois_de_acertar_no_mesmo_dia_e_acertar_de_novo(con):
    q = a(con, "cf-4a")
    for resultado in ("acertou", "errou", "acertou"):
        questoes.registrar(con, q, resultado, QUARTA)
    assert questoes.uma(con, q["id"])["estado"] == "certa"


# ---------- levar o código ----------

def test_no_leetcode_a_classe_chama_a_sua_funcao(con):
    q = a(con, "lc-1")
    pratica = json.loads(q["pratica"])
    espaco = {}
    exec(pratica["solucao"] + fontes.fim_do_codigo(q, pratica), espaco)
    assert sorted(espaco["Solution"]().twoSum([2, 7, 11, 15], 9)) == [0, 1]


def test_no_codeforces_o_codigo_vai_igual(con):
    assert fontes.fim_do_codigo(a(con, "cf-4a"), {}) == "" == fontes.fim_do_codigo(a(con, "mfp-2026-1-a"), {})


# ---------- o que volta do Codeforces ----------

def test_envios_viram_tentativas(con):
    q = a(con, "cf-4a")
    dia = timedelta(days=1)
    envios = [envio(4, "OK", QUARTA), envio(3, "TIME_LIMIT_EXCEEDED", QUARTA - dia, testes=6), envio(2, "WRONG_ANSWER", QUARTA - dia),
              envio(1, "COMPILATION_ERROR", QUARTA - dia), envio(5, "WRONG_ANSWER", contest=999999)]
    achado = fontes.importar(con, envios)
    acerto, erro = questoes.tentativas(con, q["id"])
    assert (erro["resultado"], erro["recusados"], erro["veredito"]) == ("errou", 2, "passou do tempo no teste 7")
    assert (acerto["resultado"], acerto["onde"], acerto["envio"]) == ("acertou", "codeforces", 4)
    assert len(achado["novas"]) == 3
    assert fontes.importar(con, envios)["novas"] == [] and len(questoes.tentativas(con, q["id"])) == 2  # nada se repete


def test_envio_ainda_na_fila_nao_conta(con):
    achado = fontes.importar(con, [envio(1, "TESTING"), {**envio(2, None)}])
    assert len(achado["na_fila"]) == 2 and achado["novas"] == []
    assert questoes.tentativas(con, a(con, "cf-4a")["id"]) == []


def test_envio_mais_velho_do_que_o_feito_aqui_nao_muda_nada(con):
    q = a(con, "cf-4a")
    questoes.registrar(con, q, "acertou", QUARTA)
    fontes.importar(con, [envio(1, "WRONG_ANSWER", QUARTA - timedelta(days=30))])
    assert questoes.uma(con, q["id"])["estado"] == "certa"


def test_o_codigo_em_teste_vai_junto_com_o_envio(con):
    q = a(con, "cf-4a")
    questoes.guardar_teste(con, q, "print('YES')", QUARTA)
    fontes.importar(con, [envio(1, "OK")])
    assert questoes.tentativas(con, q["id"])[0]["resposta"] == "print('YES')" and questoes.rascunho(con, q["id"]) is None


@pytest.fixture
def codeforces(monkeypatch):
    """Um Codeforces de mentira: guarda o que foi perguntado e responde o que o teste mandar."""
    perguntas = []
    respostas = {"envios": []}

    def baixar(usuario, quantos):
        perguntas.append((usuario, quantos))
        if isinstance(respostas["envios"], Exception):
            raise respostas["envios"]
        return respostas["envios"]
    monkeypatch.setattr(fontes, "baixar", baixar)
    return perguntas, respostas


def test_usuario_nos_ajustes_e_buscar_agora(app, con, pessoa, codeforces):
    perguntas, respostas = codeforces
    assert "de 3 a 24 letras" in texto(pessoa.enviar("/ajustes/codeforces", usuario="a b&c"))
    pessoa.enviar("/ajustes/codeforces", usuario="alguem")
    respostas["envios"] = [envio(1, "OK")]
    assert "Watermelon: aceita no Codeforces." in texto(pessoa.enviar("/codeforces", pedido="1"))
    assert perguntas == [("alguem", 1000)]
    assert "data-perguntar" in pessoa.abrir(f"/exercicios/{a(con, 'cf-4a')['id']}").get_data(as_text=True)
    assert "vistos hoje às 10:30" in texto(pessoa.abrir("/exercicios?ver=codeforces"))
    app.hora["agora"] += timedelta(seconds=30)
    assert "Nenhum envio novo" in texto(pessoa.enviar("/codeforces", pedido="1"))
    assert perguntas[1:] == [("alguem", 50)]


def test_sozinho_so_pergunta_de_dez_em_dez_minutos(app, con, pessoa, codeforces):
    perguntas, _ = codeforces
    pessoa.enviar("/codeforces", json="1")
    assert perguntas == []  # sem usuário, não pergunta
    fontes.guardar_usuario(con, "alguem")
    for minutos in (0, 5, 6):
        app.hora["agora"] += timedelta(minutes=minutos)
        assert pessoa.enviar("/codeforces", json="1").get_json() == {"texto": "", "novas": [], "na_fila": []}
    assert len(perguntas) == 2


def test_codeforces_fora_do_ar_nao_derruba_a_pagina(con, pessoa, codeforces):
    fontes.guardar_usuario(con, "alguem")
    codeforces[1]["envios"] = fontes.SemResposta("O Codeforces não respondeu.")
    assert "O Codeforces não respondeu." in texto(pessoa.enviar("/codeforces", pedido="1"))


@pytest.mark.parametrize("erro, pedaco", [
    (HTTPError("", 400, "", {}, None), "não achou o usuário"), (HTTPError("", 503, "", {}, None), "recusou"),
    (URLError("sem rede"), "não respondeu"), (TimeoutError(), "não respondeu")])
def test_erros_de_rede_viram_frase(monkeypatch, erro, pedaco):
    def falhar(*_, **__):
        raise erro
    monkeypatch.setattr(fontes, "urlopen", falhar)
    with pytest.raises(fontes.SemResposta, match=pedaco):
        fontes.baixar("alguem", 1)
