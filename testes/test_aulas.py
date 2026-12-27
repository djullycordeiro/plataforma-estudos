"""As aulas da Biblioteca: o texto de cada arquivo, os exemplos que rodam e as páginas que mostram tudo."""
import contextlib
import io
import json
import re
import sys

import pytest

from conftest import texto
from estudos import aulas, pratica
from estudos.formulas import mathml, quebrar

FICHAS = aulas.fichas()
TODAS = pytest.mark.parametrize("chave", sorted(FICHAS))
SECOES = {"reconhecer", "exemplos", "resumo", "fontes"}


def _assuntos():
    """Os assuntos que existem no site, por apelido da matéria ou da trilha."""
    por = {apelido: {t for u in unidades for t in u["assuntos"]} for apelido, unidades in aulas._unidades().items()}
    for arquivo in (aulas.PASTA.parent).glob("*.json"):
        trilha = json.loads(arquivo.read_text("utf-8"))
        por[trilha["apelido"]] = {c["titulo"] for e in trilha["etapas"] for c in e["conteudos"]}
    return por


def _blocos(chave, linguagens):
    """Os trechos de código do arquivo: [(linguagem, modo, texto)], já sem o recuo das listas."""
    cru = (aulas.PASTA / f"{chave}.md").read_text("utf-8")
    return [(lingua, modo, re.sub(f"^{recuo}", "", corpo, flags=re.M))
            for recuo, lingua, modo, corpo in re.findall(r"^( *)```(\w+)(?: (\w+))?\n(.*?)^\1```", cru, re.S | re.M)
            if lingua in linguagens]


# ---------- o texto de cada aula ----------

@TODAS
def test_a_aula_esta_completa(chave):
    aula = aulas.ler(chave)
    assert SECOES <= {p["id"] for p in aula["partes"]}, "falta uma das seções que toda aula tem"
    assert FICHAS[chave]["assunto"] in _assuntos()[FICHAS[chave]["de"]], "o assunto da ficha não existe no site"
    assert aula["formulas"], "toda aula tem pelo menos um cartão"
    assert [f for f in aula["formulas"] if f["faltam"] or not f["id"]] == [], "cartão com campo faltando"
    assert aula["html"].count("Exemplo criado para este site") >= 2
    ids = re.findall(r' id="([^"]+)"', aula["html"])
    assert len(ids) == len(set(ids)), "âncora repetida"
    assert not re.search(r"```|:::|\$\$", aula["html"]), "uma marca do formato apareceu na página"


@TODAS
def test_a_formula_diz_o_que_e_cada_letra_e_a_unidade(chave):
    cru = (aulas.PASTA / f"{chave}.md").read_text("utf-8")
    for tipo, corpo in re.findall(r"^::: (formula|comando|conceito) [^\n]*\n(.*?)^:::$", cru, re.S | re.M):
        letras = re.search(r"^letras:\n((?:- .*\n)+)", corpo, re.M)[1].splitlines()
        colunas = {len(aulas._colunas(l[2:])) for l in letras}
        # em Física, toda letra tem unidade. Nas outras, a coluna só aparece quando faz sentido
        assert colunas == {3} if FICHAS[chave]["de"] == "Eletromag" else colunas in ({2}, {3}) if tipo == "formula" else colunas == {2}, letras


@TODAS
def test_os_links_da_aula(chave):
    html = aulas.ler(chave)["html"]
    ids = set(re.findall(r' id="([^"]+)"', html))
    for link in re.findall(r'data-aula="([^"]+)"', html):
        destino, _, ancora = link.partition("#")
        alvo = aulas.ler(destino)
        assert alvo, f"a aula {destino} não existe"
        assert not ancora or f' id="{ancora}"' in alvo["html"], f"{link}: a âncora não existe"
    for link in re.findall(r'href="([^"]+)"', html):
        assert link[1:] in ids if link.startswith("#") else link.startswith("https://"), link
    fontes = html.split('<h2 id="fontes">')[1]
    assert fontes.count("<li>") >= 3, "cada aula se apoia em pelo menos três fontes"
    assert 'target="_blank"' in fontes


@TODAS
def test_as_consultas_da_aula_rodam(chave):
    for _, modo, sql in _blocos(chave, {"sql"}):
        if modo == "mostra":
            colunas, _ = pratica.consultar(sql)
            assert colunas, sql
        elif modo == "erro":
            assert pratica.recusa(sql)


@TODAS
def test_os_programas_da_aula_imprimem_o_que_esta_escrito(chave, monkeypatch):
    blocos = _blocos(chave, {"python", "entrada", "saida"})
    for i, (lingua, _, programa) in enumerate(blocos):
        depois = {}
        for outro, _, corpo in blocos[i + 1:i + 3]:
            if outro == "python" or outro in depois:
                break
            depois[outro] = corpo
        if lingua != "python" or "saida" not in depois:
            continue
        monkeypatch.setattr(sys, "stdin", io.StringIO(depois.get("entrada", "")))
        with contextlib.redirect_stdout(io.StringIO()) as saiu:
            exec(compile(programa, chave, "exec"), {"__name__": "aula"})
        em_linhas = lambda t: [linha.rstrip() for linha in t.rstrip().splitlines()]
        assert em_linhas(saiu.getvalue()) == em_linhas(depois["saida"]), programa


def test_os_nomes_dos_arquivos_das_aulas_sao_curtos():
    """O Windows não abre caminhos com mais de 260 letras, e o projeto pode estar em uma pasta funda."""
    raiz = aulas.PASTA.parents[2]
    assert [str(a.relative_to(raiz)) for a in aulas.PASTA.rglob("*") if len(str(a.relative_to(raiz))) > 55] == []


def test_nenhuma_aula_fala_de_assunto_particular():
    """As aulas são arquivos públicos: nada de dia marcado, nota ou candidatura."""
    for chave in FICHAS:
        cru = (aulas.PASTA / f"{chave}.md").read_text("utf-8").lower()
        assert not re.search(r"candidatura|reprov|\bdia \d\d/\d\d|\b\d\d/\d\d/\d\d", cru), chave


def _verdade(formula, valores):
    """Calcula uma fórmula lógica escrita como na aula. A ordem é: não, "e", "ou", seta, seta dupla."""
    pedacos = re.findall(r"\\[a-z]+|[a-z()]", formula)
    contas = [(r"\leftrightarrow", lambda a, b: a == b), (r"\to", lambda a, b: not a or b),
              (r"\lor", lambda a, b: a or b), (r"\land", lambda a, b: a and b)]

    def ler(nivel):
        if nivel < len(contas):
            simbolo, conta = contas[nivel]
            esquerda = ler(nivel + 1)
            if pedacos and pedacos[0] == simbolo:
                pedacos.pop(0)
                direita = ler(nivel)
                return conta(esquerda, direita)
            return esquerda
        pedaco = pedacos.pop(0)
        if pedaco == r"\neg":
            return not ler(nivel)
        if pedaco == "(":
            dentro = ler(0)
            pedacos.pop(0)
            return dentro
        return valores[pedaco]

    return ler(0)


@TODAS
def test_as_tabelas_verdade_estao_certas(chave):
    cru = (aulas.PASTA / f"{chave}.md").read_text("utf-8")
    for tabela in re.findall(r"(?:^ *\| .*\n)+(?:^ *\|---.*\n)(?:^ *\| .*\n)+", cru, re.M):
        titulos, _, *linhas = [[c.strip(" $") for c in l.strip()[1:-1].split("|")] for l in tabela.splitlines()]
        if {c for l in linhas for c in l} != {"V", "F"}:
            continue
        letras = [i for i, t in enumerate(titulos) if re.fullmatch("[a-z]", t)]
        assert len({tuple(l[i] for i in letras) for l in linhas}) == len(linhas) == 2 ** len(letras), "situação repetida ou faltando"
        for linha in linhas:
            valores = {titulos[i]: linha[i] == "V" for i in letras}
            for titulo, valor in zip(titulos, linha, strict=True):
                if not re.fullmatch(r".*\b[A-Z]\b.*", titulo):  # coluna com apelido, como A, não tem a fórmula no título
                    assert _verdade(titulo, valores) == (valor == "V"), (titulo, linha)


# ---------- o leitor do texto ----------

def _html(linhas):
    return aulas._Montador(aulas.PASTA / "sql").blocos(linhas.split("\n"))


@pytest.mark.parametrize(("escrito", "certo"), [
    ("um **dois** e *três*", "<p>um <b>dois</b> e <i>três</i></p>"),
    ("custa \\$ 5 \\* 2", "<p>custa $ 5 * 2</p>"),
    ("`a < b`", "<p><code>a &lt; b</code></p>"),
    ("<script>x</script>", "<p>&lt;script&gt;x&lt;/script&gt;</p>"),
    ("([a](https://b.org/c_(d)/e))", '<p>(<a href="https://b.org/c_(d)/e" target="_blank" rel="noopener noreferrer">a</a>)</p>'),
    ("- a\n- b", "<ul><li>a</li><li>b</li></ul>"),
    ("1. a\n\n2. b", "<ol><li>a</li><li>b</li></ol>"),
    ("3. c\n4. d", '<ol start="3"><li>c</li><li>d</li></ol>'),
    ("## Olá, você {#oi}", '<h2 id="oi">Olá, você</h2>'),
    ("### Olá, você", '<h3 id="ola-voce">Olá, você</h3>'),
])
def test_do_texto_para_o_html(escrito, certo):
    assert _html(escrito) == certo


def test_lista_com_codigo_dentro_do_item():
    html = _html("1. Rode:\n\n   ```python\n   print(1)\n   ```\n\n2. Pronto")
    assert html.count("<li>") == 2 and "<pre" in html.split("</li>")[0]


def test_o_resultado_da_consulta_entra_na_pagina():
    html = _html("```sql mostra\nSELECT id, cidade FROM clientes WHERE id = 4\n```")
    assert "<td>4</td><td><i>NULL</i></td>" in html


def test_a_resposta_do_banco_a_um_comando_errado_entra_na_pagina():
    html = _html("```sql erro\nDELETE FROM clientes\n```")
    assert "O que o banco responde" in html and "FOREIGN KEY constraint failed" in html
    with pytest.raises(ValueError, match="O banco aceitou"):
        _html("```sql erro\nSELECT 1\n```")


def test_cartao_sem_fechar_avisa():
    with pytest.raises(ValueError, match="Faltou :::"):
        _html("::: cuidado Algo\ntexto")


@pytest.mark.parametrize(("latex", "pedaco"), [
    (r"x^2", "<msup><mi>x</mi><mn>2</mn></msup>"),
    (r"\frac{a}{b}", "<mfrac><mrow><mi>a</mi></mrow><mrow><mi>b</mi></mrow></mfrac>"),
    (r"\vec{E}", "<mo stretchy=\"false\">→</mo>"),
    (r"\overline{A \cup B}", '<mrow class="barra"><mrow><mi>A</mi>'),
    (r"8,85", "<mn>8,85</mn>"),
    (r"\text{para todo } n", "para&#160;todo&#160;"),
    (r"a < b", "<mo>&lt;</mo>"),
    (r"12.500", "<mn>12.500</mn>"),
    (r"y'' = 0", '<mi>y</mi><mo lspace="0" rspace="0">′′</mo>'),
    (r"y_1''", '<msub><mi>y</mi><mn>1</mn></msub><mo lspace="0" rspace="0">′′</mo>'),
    (r"x = -3", '<mo form="prefix">−</mo><mn>3</mn>'),
    (r"5 - 3", "<mo>−</mo><mn>3</mn>"),
    (r"17 \bmod 5", "<mo>mod</mo><mn>5</mn>"),
])
def test_formula(latex, pedaco):
    assert pedaco in mathml(latex)


@pytest.mark.parametrize(("latex", "pedacos"), [
    (r"F = ma", 1), (r"a = b = c", 2), (r"a = \frac{b = c}{d} = 3 \approx 4", 3), (r"f(x = 2) = 3 = 4", 2),
])
def test_conta_comprida_quebra_antes_do_igual(latex, pedacos):
    """No celular, uma conta longa no meio da frase muda de linha, mas nunca no meio de uma fração."""
    partes = quebrar(latex)
    assert len(partes) == pedacos and "".join(partes).replace(" ", "") == latex.replace(" ", "")
    assert _html(f"${latex}$").count("<math") == pedacos


@pytest.mark.parametrize("frase", ["São $2$ m/s².", "Vale $3$ N·m²/C.", "Mede $5$ cm, e pronto", "Dá $7$."])
def test_a_unidade_nao_se_separa_do_numero(frase):
    preso = re.search(r'<span class="junto"><math>.*?</math>(.*?)</span>', _html(frase))[1]
    assert preso == re.search(r"\$\d\$(.*?[.,])", frase)[1]


def test_o_cifrao_nao_se_separa_do_valor():
    assert _html(r"Custa R\$ 200, à vista.") == "<p>Custa R$&nbsp;200, à vista.</p>"


def test_o_numero_grande_nao_se_parte_no_fim_da_linha():
    assert _html("De 1 000 a 20 000 000, em 2025 e 2026.") == "<p>De 1&nbsp;000 a 20&nbsp;000&nbsp;000, em 2025 e 2026.</p>"


@pytest.mark.parametrize("errada", [r"\naoexiste", r"\frac{a}", r"{a", r"a}", r"\begin{nada} a \end{nada}"])
def test_formula_errada_avisa(errada):
    with pytest.raises(ValueError):
        mathml(errada)


# ---------- as páginas ----------

def _numero(con, titulo):
    return con.execute("SELECT id FROM conteudos WHERE titulo = ? ORDER BY id", (titulo,)).fetchone()["id"]


def test_cada_aula_se_liga_ao_seu_assunto(con):
    ligadas = {l["aula"]: l["titulo"] for l in con.execute("SELECT aula, titulo FROM conteudos WHERE aula <> ''")}
    das_trilhas = {k: f["assunto"] for k, f in FICHAS.items() if f["de"] in ("SQL", "Algoritmos")}
    assert ligadas == das_trilhas


def test_mudar_o_titulo_nao_perde_a_aula(con):
    with con:
        con.execute("UPDATE conteudos SET titulo = 'Escolher colunas' WHERE titulo = 'SELECT'")
    aulas.ligar(con)
    assert con.execute("SELECT aula FROM conteudos WHERE titulo = 'Escolher colunas'").fetchone()["aula"] == "sql/select"


def test_pagina_da_aula(pessoa, con):
    lido = texto(pagina := pessoa.abrir(f"/conteudos/{_numero(con, 'SELECT')}"))
    for pedaco in ("Nesta aula", "O que é uma tabela", "Exemplos resolvidos", "Terminei de ler", "Nome e preço de tudo",
                   "Depois deste", "Database System Concepts"):
        assert pedaco in lido, pedaco
    html = pagina.get_data(as_text=True)
    assert "data-aula" not in html  # os links entre aulas viraram endereços
    assert f'href="/conteudos/{_numero(con, "WHERE")}"' in html


def test_o_rodape_diz_o_que_foi_lido_dos_livros_pagos(pessoa, con):
    """Citar um livro não pode parecer que ele foi lido inteiro."""
    aviso = "Dos livros pagos, só o sumário foi lido."
    assert aviso in texto(pessoa.abrir(f"/conteudos/{_numero(con, 'SELECT')}"))
    assert aviso not in texto(pessoa.abrir(f"/conteudos/{_numero(con, 'Strings')}"))


def test_link_para_aula_que_nao_esta_no_banco_vira_texto(con):
    with con:
        con.execute("UPDATE conteudos SET aula = '' WHERE titulo = 'WHERE'")
    html = aulas.pagina(con, aulas.ler("sql/select"), lambda n: f"/conteudos/{n}")
    assert "data-aula" not in html and "entra o WHERE." in html


def test_terminei_de_ler_e_desmarcar(pessoa, con):
    numero = _numero(con, "SELECT")
    estado = lambda: tuple(con.execute("SELECT lida_em, situacao FROM conteudos WHERE id = ?", (numero,)).fetchone())
    assert "SELECT: aula lida" in texto(pessoa.enviar(f"/conteudos/{numero}/lida"))
    assert estado() == ("2027-01-13", "estudando")
    assert "lida" in texto(pessoa.abrir("/biblioteca"))
    pessoa.enviar(f"/conteudos/{numero}/lida", desmarcar="1")
    assert estado() == (None, "estudando")


def test_assunto_sem_aula_e_assunto_so_de_pratica(pessoa, con):
    sem, treino = _numero(con, "UNION"), _numero(con, "Treino de 45 min")
    with con:
        con.execute("UPDATE conteudos SET aula = '' WHERE id = ?", (sem,))  # como se ela ainda não existisse
    assert "ainda não foi escrita" in texto(pessoa.abrir(f"/conteudos/{sem}"))
    assert pessoa.enviar(f"/conteudos/{sem}/lida").status_code == 400
    assert "hora de praticar" in texto(pessoa.abrir(f"/conteudos/{treino}"))


def test_biblioteca_mostra_as_unidades_e_a_aula_da_vez(pessoa, cheio):
    lido = texto(pessoa.abrir("/biblioteca?de=t1"))
    de_sql = sum(f["de"] == "SQL" for f in FICHAS.values())
    for pedaco in ("Consultar", "Resumir", "SELECT", "O asterisco traz tudo", "Ler esta aula", f"{de_sql} de 20"):
        assert pedaco in lido, pedaco


@pytest.mark.parametrize(("busca", "achado"), [("GROUP", "GROUP BY"), ("dicionario", "Dicionário"), ("apelidos", "INNER JOIN"),
                                               ("ordenacao", "Ordenação")])
def test_busca_com_e_sem_acento(pessoa, busca, achado):
    assert achado in texto(pessoa.abrir(f"/biblioteca?busca={busca}"))


def test_busca_sem_resultado_e_com_codigo(pessoa):
    assert "Nada com" in texto(pessoa.abrir("/biblioteca?busca=zzzz"))
    assert "<script>alert" not in pessoa.abrir("/biblioteca?busca=<script>alert(1)</script>").get_data(as_text=True)


@pytest.mark.parametrize("chave", ["../../banco", "sql/nada", "", None, "sql/../sql/select", "SQL/SELECT"])
def test_ler_so_aceita_aula_da_pasta(chave):
    assert aulas.ler(chave) is None


@pytest.mark.parametrize(("tipo", "nome", "ancora"), [("conteudo", "A aula de WHERE", ""), ("conta", "Os exemplos resolvidos de WHERE", "#exemplos"),
                                                       ("leitura", "Como reconhecer na questão de WHERE", "#reconhecer")])
def test_quem_erra_recebe_a_parte_da_aula_para_rever(pessoa, con, tipo, nome, ancora):
    numero = con.execute("SELECT id FROM questoes WHERE codigo = 'sql-where-1'").fetchone()["id"]
    pessoa.enviar(f"/exercicios/{numero}", resposta="SELECT nome FROM produtos")
    lido = pessoa.enviar(f"/exercicios/{numero}/tipo", tipo=tipo)
    assert nome in texto(lido)
    assert f'href="/conteudos/{_numero(con, "WHERE")}{ancora}"' in lido.get_data(as_text=True)


def test_a_tela_dos_erros_manda_reler_a_aula(pessoa, con):
    numero = con.execute("SELECT id FROM questoes WHERE codigo = 'sql-where-1'").fetchone()["id"]
    pessoa.enviar(f"/exercicios/{numero}", resposta="SELECT nome FROM produtos")
    pessoa.enviar(f"/exercicios/{numero}/tipo", tipo="conteudo")
    lido = pessoa.abrir("/erros")
    assert "Reler WHERE" in texto(lido) and f'href="/conteudos/{_numero(con, "WHERE")}"' in lido.get_data(as_text=True)


def test_a_lida_conta_como_contato_com_o_assunto(con):
    from datetime import date

    from estudos import sugestoes
    numero = _numero(con, "SELECT")
    with con:
        con.execute("UPDATE conteudos SET lida_em = '2027-01-10' WHERE id = ?", (numero,))
    medidas = sugestoes.medir(con)
    origem = next(o for o in sugestoes.origens(con, date(2027, 1, 13), medidas) if o["coluna"] == "trilha_id" and o["id"] == 1)
    assert numero in [i["id"] for i in sugestoes.em_ordem(con, origem, date(2027, 1, 13), medidas)]
