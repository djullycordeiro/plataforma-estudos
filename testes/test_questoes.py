"""O banco de questões: o que mais cai, o que é para refazer, a importação de provas e a troca de versão do banco."""
import json
import os
import subprocess
import sys
from datetime import timedelta
from pathlib import Path

import pytest

from conftest import QUARTA
from estudos import banco, exemplo, importar, questoes

HOJE = QUARTA.date()
PNG = b"\x89PNG\r\n\x1a\n" + b"\0" * 8 + (40).to_bytes(4) + (20).to_bytes(4)  # só o começo: basta para ler o tamanho


def criar_materia(con, apelido="Redes"):
    with con:
        return con.execute("INSERT INTO disciplinas (nome, apelido, situacao) VALUES (?, ?, 'cursando')",
                           (apelido, apelido)).lastrowid


def criar_pacote(pasta, provas, apelido="Redes"):
    """Um questoes.json pequeno. provas = {("nome", avaliação, conta?): [assuntos de cada questão]}."""
    pasta.mkdir(exist_ok=True)
    lista = [{"nome": nome, "avaliacao": avaliacao, "conta": conta, "questoes": [
        {"codigo": f"{nome}-{avaliacao}-{n}", "numero": str(n), "titulo": f"Questão {n}", "conteudos": assuntos}
        for n, assuntos in enumerate(quais, 1)]} for (nome, avaliacao, conta), quais in provas.items()]
    pacote = {"materias": [{"apelido": apelido, "conteudos": [{"titulo": t} for t in "ABC"], "provas": lista}]}
    (pasta / "questoes.json").write_text(json.dumps(pacote), "utf-8")
    return pacote


def quantas(con, tabela="questoes WHERE tipo = 'papel'"):
    return con.execute(f"SELECT COUNT(*) FROM {tabela}").fetchone()[0]


# ---------- o que mais cai ----------

@pytest.mark.parametrize("caiu, total, nome", [
    (10, 10, "maior chance de cair"), (4, 5, "maior chance de cair"), (3, 4, "provável"), (1, 2, "provável"),
    (2, 7, "possível"), (1, 4, "possível"), (1, 5, "menos provável"), (0, 0, "sem prova antiga")])
def test_nome_da_chance(caiu, total, nome):
    assert questoes.chance(caiu, total)[1] == nome


def test_conta_provas_e_nao_questoes(con, tmp_path):
    d = criar_materia(con)
    criar_pacote(tmp_path / "p", {
        ("2025.1", 1, True): [["A"], ["A", "B"]],  # A caiu duas vezes na mesma prova: conta uma
        ("2025.2", 1, True): [["A"]], ("2026.1", 1, True): [["A"]],
        ("Simulado", 1, False): [["B"], ["C"]],    # simulado não entra na conta
        ("2025.1", 2, True): [["C"], ["A"]]})
    importar.importar(con, tmp_path / "p", None)
    mapa = questoes.frequencia(con, d)
    assert [(c["titulo"], c["caiu"], c["provas"]) for c in mapa[1]["conteudos"]] == [("A", 3, 3), ("B", 1, 3)]
    assert [(c["titulo"], c["caiu"], c["provas"]) for c in mapa[2]["conteudos"]] == [("A", 1, 1), ("C", 1, 1)]


def test_depois_da_primeira_prova_vale_a_segunda(con):
    d = criar_materia(con)
    assert questoes.avaliacao_atual(con, d, HOJE) == 1
    with con:
        con.execute("INSERT INTO compromissos (titulo, tipo, dia, dia_fim, disciplina_id) VALUES ('Prova', 'prova', ?, ?, ?)",
                    (HOJE.isoformat(), HOJE.isoformat(), d))
    assert questoes.avaliacao_atual(con, d, HOJE) == 1  # no dia da prova ainda é ela
    assert questoes.avaliacao_atual(con, d, HOJE + timedelta(days=1)) == 2


# ---------- tentativas ----------


def test_vale_a_ultima_tentativa(cheio):
    q = questoes.buscar(cheio, "q.codigo = 'exemplo-edo-a2'")[0]
    assert q["estado"] == "refazer"
    questoes.registrar(cheio, q, "acertou", QUARTA)
    assert questoes.uma(cheio, q["id"])["estado"] == "certa" and questoes.uma(cheio, q["id"])["vezes"] == 2


def test_resolver_comeca_pelas_que_voltam_hoje(cheio):
    """As que voltam hoje vêm primeiro, e depois só as novas. A errada que ainda espera o dia dela fica de fora."""
    todas = questoes.buscar(cheio, "q.tipo = 'papel'")
    lista = [q["codigo"] for q in questoes.fila(todas, HOJE)]
    assert lista[:2] == ["exemplo-edo-a2", "exemplo-dis-a2"]
    assert set(lista[2:]) == {q["codigo"] for q in todas if q["estado"] == "nova"} and "exemplo-edo-c2" not in lista
    assert "exemplo-edo-c2" in [q["codigo"] for q in questoes.fila(todas, HOJE + timedelta(days=1))]


# ---------- importar ----------

def test_importar_duas_vezes_nao_repete_nem_apaga(con, tmp_path):
    criar_materia(con)
    pacote = criar_pacote(tmp_path / "p", {("2025.1", 1, True): [["A"], ["B"]]})
    pacote["materias"][0]["provas"][0]["questoes"][0]["imagem"] = "r1.png"
    (tmp_path / "p" / "questoes.json").write_text(json.dumps(pacote), "utf-8")
    (tmp_path / "p" / "r1.png").write_bytes(PNG)
    destino = tmp_path / "questoes"

    conta = importar.importar(con, tmp_path / "p", destino)
    assert (conta["questoes"], conta["provas"], conta["conteudos"]) == (2, 1, 3)
    assert (destino / "r1.png").read_bytes() == PNG
    q = questoes.buscar(con, "q.codigo = '2025.1-1-1'")[0]
    assert q["conferida"] == 0  # entra "a conferir", até você aprovar

    questoes.registrar(con, q, "errou", QUARTA, erro="sinal")
    with con:
        con.execute("UPDATE questoes SET titulo = 'Corrigido por mim', conferida = 1 WHERE id = ?", (q["id"],))
    conta = importar.importar(con, tmp_path / "p", destino)
    assert (conta["questoes"], conta["provas"], conta["conteudos"]) == (0, 0, 0)
    depois = questoes.uma(con, q["id"])
    assert (depois["titulo"], depois["conferida"], depois["vezes"]) == ("Corrigido por mim", 1, 1)


def test_importar_pelo_terminal(tmp_path):
    """Em um banco vazio: diz que faltam as matérias e não mostra nenhum aviso do Python."""
    r = subprocess.run([sys.executable, "-m", "estudos.importar", str(exemplo.PROVAS)], cwd=Path(__file__).parent.parent,
                       env={**os.environ, "ESTUDOS_DADOS": str(tmp_path), "PYTHONUTF8": "1"},
                       capture_output=True, encoding="utf-8")
    assert r.stderr == "" and "apelido EDO" in r.stdout and "Entraram 0 questões" in r.stdout


def test_importar_avisa_a_materia_que_nao_existe(con, tmp_path):
    criar_pacote(tmp_path / "p", {("2025.1", 1, True): [["A"]]}, apelido="Outra")
    assert importar.importar(con, tmp_path / "p", None)["sem_materia"] == ["Outra"]
    assert quantas(con) == 0


@pytest.mark.parametrize("nome", ["../fora.png", "C:/Windows/a.png", "a.svg", "a/b.png", "A.png"])
def test_importar_recusa_imagem_fora_da_pasta_e_nao_deixa_nada_pela_metade(con, tmp_path, nome):
    criar_materia(con)
    pacote = criar_pacote(tmp_path / "p", {("2025.1", 1, True): [["A"], ["B"]]})
    pacote["materias"][0]["provas"][0]["questoes"][1]["imagem"] = nome
    (tmp_path / "p" / "questoes.json").write_text(json.dumps(pacote), "utf-8")
    with pytest.raises(ValueError):
        importar.importar(con, tmp_path / "p", tmp_path / "questoes")
    assert quantas(con) == quantas(con, "provas") == quantas(con, "conteudos WHERE disciplina_id IS NOT NULL") == 0


# ---------- versões do banco ----------

def test_banco_antigo_ganha_as_questoes_sem_perder_nada(tmp_path):
    arquivo = tmp_path / "antigo.db"
    con = banco.conectar(arquivo)
    con.executescript((banco.PASTA / "migracoes" / "001_inicio.sql").read_text("utf-8") + "\nPRAGMA user_version = 1;")
    banco.carregar_trilhas(con)
    with con:
        d = criar_materia(con)
        t = con.execute("INSERT INTO tarefas (titulo, disciplina_id, conteudo_id, criada_em) VALUES ('Ler', ?, 3, 'x')", (d,)).lastrowid
        con.execute("INSERT INTO sessoes (tarefa_id, inicio, fim, meta, segundos, situacao) VALUES (?, 'a', 'b', 60, 60, 'concluida')", (t,))
        con.execute("UPDATE conteudos SET situacao = 'dominado' WHERE id = 3")
    ler = lambda tabela: [dict(l) for l in con.execute(f"SELECT * FROM {tabela} ORDER BY id")]
    tabelas = ("trilhas", "disciplinas", "conteudos", "tarefas", "sessoes")
    antes = {tabela: ler(tabela) for tabela in tabelas}
    con.close()

    banco.preparar(arquivo)
    con = banco.conectar(arquivo)
    assert con.execute("PRAGMA user_version").fetchone()[0] == len(list((banco.PASTA / "migracoes").glob("*.sql")))
    for tabela in tabelas:
        for velha, nova in zip(antes[tabela], ler(tabela), strict=True):
            assert velha.items() <= nova.items(), tabela  # tudo o que havia continua igual
    assert quantas(con, "questoes") > 100
    con.close()


def test_abrir_de_novo_atualiza_o_exercicio_e_guarda_a_tentativa(con):
    total = quantas(con, "questoes")
    q = questoes.buscar(con, "q.codigo = 'sql-select-1'")[0]
    questoes.registrar(con, q, "acertou", QUARTA)
    with con:
        con.execute("UPDATE questoes SET titulo = 'velho', pratica = '{}' WHERE id = ?", (q["id"],))
    banco.carregar_exercicios(con)
    depois = questoes.uma(con, q["id"])
    assert (depois["titulo"], depois["pratica"], depois["vezes"]) == (q["titulo"], q["pratica"], 1)
    assert quantas(con, "questoes") == total


def test_toda_etapa_das_trilhas_tem_exercicio(con):
    sem = con.execute("SELECT titulo FROM conteudos WHERE id NOT IN (SELECT conteudo_id FROM questao_conteudos)").fetchall()
    assert [l["titulo"] for l in sem] == []
