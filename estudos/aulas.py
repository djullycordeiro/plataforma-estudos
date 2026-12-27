r"""As aulas da Biblioteca: textos da pasta conteudo/aulas, lidos e transformados em página.

Cada aula é um arquivo .md, que dá para abrir em qualquer editor. No alto vai a ficha, entre
duas linhas com ---:

    de: Eletromag             o apelido da matéria ou da trilha
    assunto: Campo elétrico   o título do conteúdo, igual ao do site
    resumo: uma frase só
    conferida: 2026-12-26     o dia em que as fontes foram abertas e comparadas

Depois vem o texto. O que dá para usar:

    ## Título {#ancora}       um subtópico, que entra no índice. ### é um título menor
    - item    1. passo        listas. As linhas de dentro do item levam três espaços
    | a | b |                 tabela, com o cabeçalho na primeira linha
    $F = ma$   $$F = ma$$     fórmula no meio da frase e em destaque (veja formulas.py)
    ```sql   ```python        código. Com ```sql mostra, a consulta roda e o resultado aparece embaixo
    ```sql erro               o comando quebra uma regra de propósito, e embaixo sai o que o banco responde
    ```entrada   ```saida     o que o programa de cima lê e o que ele imprime (os testes rodam e comparam)
    ```texto                  um quadro com letra de código, sem cores. Toda cerca tem que ter um nome
    ![descrição](x.svg "legenda")                      figura da mesma pasta
    [texto](https://...)   [texto](eletromag/gauss#fluxo)     link para fora e para outra aula
    ::: formula Nome {#ancora}      cartão com os campos de CAMPOS. Também: ::: comando e ::: conceito
    ::: exemplo Título              exemplo resolvido. A linha "resolucao:" separa o pedido da solução
    ::: cuidado Título              erro comum
    ::: confira                     pergunta. O que vem depois da linha "resposta:" fica escondido
"""
import json
import re
import unicodedata
from functools import lru_cache
from html import escape
from itertools import groupby
from pathlib import Path

from markupsafe import Markup

from . import datas, pratica
from .formulas import mathml, quebrar

PASTA = Path(__file__).parent / "conteudo" / "aulas"
CHAVE = re.compile(r"[a-z0-9-]+/[a-z0-9-]+")  # materia/assunto: é também o nome do arquivo
PALAVRAS_POR_MINUTO = 110                      # leitura de texto técnico, com tempo para pensar nos exemplos

# O que todo cartão responde. Fora das fórmulas, "letras" vira "Cada parte".
CAMPOS = {"representa": "O que representa", "letras": "Cada letra", "usar": "Quando usar",
          "condicoes": "Condições para valer", "reconhecer": "Como reconhecer na questão", "relacoes": "Com o que se liga"}
CARTOES = {"formula": CAMPOS,
           "comando": CAMPOS | {"representa": "O que faz", "letras": "Cada parte"},
           "conceito": CAMPOS | {"representa": "O que é", "letras": "Cada parte"}}
COLUNAS_DAS_LETRAS = {"formula": ["Letra", "O que é", "Unidade"], "comando": ["Parte", "O que faz"], "conceito": ["Parte", "O que é"]}

# Assunto de trilha que é só hora de praticar: não tem teoria, então não falta aula nele
SO_PRATICA = {"Treino de 45 min"}

# Livros pagos: deles só o sumário público foi lido. Entram nas aulas como leitura indicada, com a seção certa
SO_SUMARIO = ("Halliday", "Boyce", "Rosen", "Cormen", "Silberschatz")


# ---------- ligar cada aula ao seu conteúdo ----------

def fichas():
    """A ficha de cada aula que existe na pasta: {"eletromag/campo-eletrico": {"de": ..., "assunto": ...}}."""
    return {f"{a.parent.name}/{a.stem}": _separar(a.read_text("utf-8"))[0] for a in sorted(PASTA.glob("*/*.md"))}


def ligar(con):
    """Anota em cada conteúdo qual é a aula dele. Roda quando o site abre, para achar as aulas novas.

    A ligação é feita uma vez, pelo título. Depois dá para mudar o título do conteúdo sem perder a aula.
    """
    with con:
        for chave, ficha in fichas().items():
            con.execute("""
                UPDATE conteudos SET aula = :chave
                 WHERE aula = '' AND titulo = :assunto AND (trilha_id IN (SELECT id FROM trilhas WHERE apelido = :de)
                                                            OR disciplina_id IN (SELECT id FROM disciplinas WHERE apelido = :de))""",
                        {"chave": chave, "assunto": ficha["assunto"], "de": ficha["de"]})


def ler(chave):
    """A aula pronta, ou None se este conteúdo ainda não tem uma."""
    arquivo = PASTA / f"{chave}.md"
    if not CHAVE.fullmatch(chave or "") or not arquivo.exists():
        return None
    return _montar(chave, arquivo.stat().st_mtime_ns)


def do_conteudo(c):
    """O que as outras telas precisam para apontar para a aula: o conteúdo, ou None se não há aula."""
    return c if c and ler(c["aula"]) else None


def pagina(con, aula, endereco):
    """O texto com os links entre aulas resolvidos. "endereco" transforma o número do conteúdo em link."""
    numeros = {l["aula"]: l["id"] for l in con.execute("SELECT id, aula FROM conteudos WHERE aula <> ''")}

    def trocar(achado):
        chave, _, ancora = achado[1].partition("#")
        if chave not in numeros:
            return achado[2]  # a matéria não está neste banco: fica só o texto
        return f'<a href="{endereco(numeros[chave])}{"#" + ancora if ancora else ""}">{achado[2]}</a>'

    return Markup(re.sub(r'<a data-aula="([^"]+)">(.*?)</a>', trocar, aula["html"]))


# ---------- unidades e busca ----------

@lru_cache
def _unidades():
    return json.loads((PASTA / "unidades.json").read_text("utf-8"))


def unidades(con, coluna, numero, apelido):
    """Os conteúdos em grupos: pelas unidades da ementa, nas matérias, ou pelas etapas, nas trilhas."""
    conteudos = con.execute(f"SELECT * FROM conteudos WHERE {coluna} = ? ORDER BY etapa, ordem", (numero,)).fetchall()
    if coluna == "trilha_id":
        return [{"nome": nome, "conteudos": list(grupo)} for nome, grupo in groupby(conteudos, key=lambda c: c["etapa_nome"])]
    por_titulo, grupos = {c["titulo"]: c for c in conteudos}, []
    for unidade in _unidades().get(apelido, []):
        achados = [por_titulo.pop(t) for t in unidade["assuntos"] if t in por_titulo]
        if achados:
            grupos.append({"nome": unidade["nome"], "conteudos": achados})
    if por_titulo:
        grupos.append({"nome": "Outros assuntos" if grupos else "Assuntos", "conteudos": list(por_titulo.values())})
    return grupos


def sem_acento(texto):
    """"Equações" vira "equacoes", para a busca achar com ou sem acento."""
    return "".join(l for l in unicodedata.normalize("NFKD", texto.lower()) if not unicodedata.combining(l))


def procurar(con, termo):
    """Onde a palavra aparece: primeiro nos nomes dos assuntos, depois nos subtópicos e fórmulas, depois no texto."""
    procurado, achados = sem_acento(termo.strip()), []
    if len(procurado) < 2:
        return []
    linhas = con.execute("""
        SELECT c.id, c.titulo, c.aula, COALESCE(r.apelido, d.apelido) AS dono FROM conteudos c
          LEFT JOIN trilhas r ON r.id = c.trilha_id LEFT JOIN disciplinas d ON d.id = c.disciplina_id
         WHERE COALESCE(d.situacao, '') <> 'arquivada' ORDER BY c.id""").fetchall()
    for c in linhas:
        aula = ler(c["aula"])
        if procurado in sem_acento(c["titulo"]):
            achados.append((0, c, None, aula["resumo"] if aula else "só prática" if c["titulo"] in SO_PRATICA else "ainda sem aula"))
        for p in aula["partes"] if aula else []:
            nome, texto = sem_acento(p["titulo"]), sem_acento(p["texto"])
            if procurado in nome or any(procurado in sem_acento(f) for f in p["formulas"]):
                achados.append((1, c, p, _trecho(p["texto"], 0)))
            elif procurado in texto and len(texto) == len(p["texto"]):
                achados.append((2, c, p, _trecho(p["texto"], texto.index(procurado))))
    return [{"conteudo": c, "parte": p, "trecho": t} for _, c, p, t in sorted(achados, key=lambda a: a[0])]


def _trecho(texto, onde):
    comeco = max(0, texto.rfind(" ", 0, max(0, onde - 60)))
    return ("… " if comeco else "") + texto[comeco:comeco + 170].strip() + " …"


# ---------- do arquivo para a página ----------

def _separar(texto):
    """A ficha do alto e o resto do arquivo."""
    _, ficha, corpo = texto.split("---\n", 2)
    return dict(linha.split(": ", 1) for linha in ficha.strip().splitlines()), corpo


@lru_cache(maxsize=200)
def _montar(chave, _quando_mudou):
    """Lê o arquivo uma vez só. Se ele mudar, "_quando_mudou" muda e a aula é lida de novo."""
    ficha, corpo = _separar((PASTA / f"{chave}.md").read_text("utf-8"))
    montador = _Montador(PASTA / chave.split("/")[0])
    html = montador.blocos(corpo.splitlines())
    partes = []
    for pedaco in re.split(r'(?=<h2 id=")', html)[1:]:
        ancora, titulo = re.match(r'<h2 id="([^"]+)">(.*?)</h2>', pedaco).groups()
        partes.append({"id": ancora, "titulo": _so_texto(titulo), "texto": _so_texto(pedaco.split("</h2>", 1)[1]),
                       "formulas": [_so_texto(f) for f in re.findall(r'<h3 class="nome-do-cartao">(.*?)</h3>', pedaco)]})
    palavras = sum(len(p["texto"].split()) for p in partes if p["id"] != "fontes")
    fontes = "".join(p["texto"] for p in partes if p["id"] == "fontes")
    return {**ficha, "chave": chave, "conferida": datas.ler_dia(ficha["conferida"]), "html": html, "partes": partes,
            "formulas": montador.formulas, "so_sumario": any(livro in fontes for livro in SO_SUMARIO), "minutos": max(5, round(palavras / PALAVRAS_POR_MINUTO / 5) * 5)}


def _so_texto(html):
    from html import unescape
    return " ".join(unescape(re.sub(r"<[^>]+>", " ", html)).split())


TITULO = re.compile(r"(#{2,3}) (.+?)(?: \{#([a-z0-9-]+)\})?")
CERCA = re.compile(r"```(\w+)(?: (\w+))?")
CARTAO = re.compile(r"::: (\w+)(?: (?!\{#)(.+?))?(?: \{#([a-z0-9-]+)\})?")
FIGURA = re.compile(r'!\[([^\]]+)\]\(([a-z0-9-]+\.svg)(?: "([^"]+)")?\)')
ITEM = re.compile(r"(- |\d+\. )(.*)")
CAMPO = re.compile(r"([a-z]+):(?: (.*))?")
FRASE = re.compile(r"\\([$*`\[|])|`([^`]+)`|\$([^$]+)\$|\*\*(.+?)\*\*|\*(?!\s)([^*]+?)\*|\[([^\]]+)\]\(((?:[^()\s]|\([^()\s]*\))+)\)")
MILHAR = re.compile(r"(?<=\d) (?=\d{3}(?!\d))")  # 1 000: o número não pode se partir no fim da linha
COLUNA = re.compile(r"\s\|\s")  # com espaço dos dois lados, para |q| não ser cortado ao meio
# A unidade e a pontuação que vêm depois de uma fórmula: não podem ir sozinhas para a outra linha
RABICHO = re.compile(r"( [kcmµnpM]?(?:C|N|m|s|g|V|J|A|W|F|T|H|Ω|Hz)[²³]?(?:[/·][\w²³()/·]+)?(?![\w²³/·-]))?([.,;:!?)]*)")


class _Montador:
    """Lê o texto linha a linha. Cada tipo de bloco tem um método, na mesma ordem do alto do arquivo."""

    def __init__(self, pasta):
        self.pasta, self.formulas = pasta, []

    def blocos(self, linhas):
        html, i = [], 0
        while i < len(linhas):
            linha = linhas[i]
            if not linha.strip():
                i += 1
            elif achado := TITULO.fullmatch(linha):
                nivel, titulo, ancora = len(achado[1]), achado[2], achado[3]
                ancora = ancora or re.sub(r"[^a-z0-9]+", "-", sem_acento(titulo)).strip("-")
                html.append(f'<h{nivel} id="{ancora}">{frase(titulo)}</h{nivel}>')
                i += 1
            elif achado := CERCA.fullmatch(linha):
                fim = linhas.index("```", i + 1)
                html.append(_codigo(achado[1], achado[2], "\n".join(linhas[i + 1:fim])))
                i = fim + 1
            elif achado := CARTAO.fullmatch(linha):
                fim = self._fim_do_cartao(linhas, i)
                html.append(self._cartao(achado[1], achado[2] or "", achado[3], linhas[i + 1:fim]))
                i = fim + 1
            elif linha.startswith("$$"):
                fim = i if len(linha) > 2 and linha.endswith("$$") else linhas.index("$$", i + 1)
                html.append(f'<div class="equacao">{mathml(" ".join(linhas[i:fim + 1]).strip().strip("$"), True)}</div>')
                i = fim + 1
            elif achado := FIGURA.fullmatch(linha):
                html.append(self._figura(*achado.groups()))
                i += 1
            elif linha.startswith("| "):
                fim = next((n for n in range(i, len(linhas)) if not linhas[n].startswith("|")), len(linhas))
                html.append(_tabela([_colunas(l) for l in linhas[i:fim] if not re.fullmatch(r"[|\s:-]+", l)]))
                i = fim
            elif ITEM.fullmatch(linha):
                pronto, i = self._lista(linhas, i)
                html.append(pronto)
            else:
                fim = next((n for n in range(i + 1, len(linhas)) if _comeca_bloco(linhas[n])), len(linhas))
                html.append(f"<p>{frase(' '.join(l.strip() for l in linhas[i:fim]))}</p>")
                i = fim
        return "".join(html)

    def _lista(self, linhas, i):
        """Os itens seguidos. Dentro de um item cabe qualquer bloco, com três espaços na frente."""
        tipo = "ul" if linhas[i].startswith("- ") else "ol"
        primeiro = 1 if tipo == "ul" else int(linhas[i].split(".")[0])  # a lista pode continuar depois de um código
        itens = []
        while i < len(linhas) and (achado := ITEM.fullmatch(linhas[i])) and (achado[1] == "- ") == (tipo == "ul"):
            dentro = [achado[2]]
            i += 1
            while i < len(linhas) and (linhas[i].startswith("   ") or (
                    not linhas[i].strip() and i + 1 < len(linhas) and linhas[i + 1].startswith("   "))):
                dentro.append(linhas[i][3:])
                i += 1
            html = self.blocos(dentro)
            so_um_paragrafo = html.startswith("<p>") and html.endswith("</p>") and html.count("<p>") == 1
            itens.append(f"<li>{html[3:-4] if so_um_paragrafo else html}</li>")
            if i + 1 < len(linhas) and not linhas[i].strip() and ITEM.fullmatch(linhas[i + 1]):
                i += 1  # uma linha em branco entre itens não quebra a lista
        abre = tipo if primeiro == 1 else f'{tipo} start="{primeiro}"'
        return f"<{abre}>{''.join(itens)}</{tipo}>", i

    def _figura(self, descricao, arquivo, legenda):
        """O desenho entra dentro da página, e não como imagem, para usar as cores e a fonte do site."""
        desenho = (self.pasta / arquivo).read_text("utf-8")
        largura = round(float(re.search(r'viewBox="\S+ \S+ (\S+) ', desenho)[1]) * 1.15)
        desenho = desenho.replace("<svg ", f'<svg role="img" aria-label="{escape(descricao)}" width="{largura}" ', 1)
        return f'<figure>{desenho}{f"<figcaption>{frase(legenda)}</figcaption>" if legenda else ""}</figure>'

    @staticmethod
    def _fim_do_cartao(linhas, comeco):
        abertos = 0
        for n in range(comeco, len(linhas)):
            abertos += 1 if CARTAO.fullmatch(linhas[n]) else -1 if linhas[n] == ":::" else 0
            if not abertos:
                return n
        raise ValueError(f"Faltou ::: para fechar {linhas[comeco]}")

    def _cartao(self, tipo, titulo, ancora, linhas):
        id_html = f' id="{ancora}"' if ancora else ""
        if tipo in CARTOES:
            return self._formula(tipo, titulo, ancora, linhas)
        if tipo == "exemplo":
            onde = linhas.index("resolucao:")
            return (f'<div class="cartao resolvido"{id_html}><h3 class="nome-do-cartao">{frase(titulo)}</h3>'
                    f'<p class="selo">Exemplo criado para este site</p>{self.blocos(linhas[:onde])}'
                    f'<h4>Resolução</h4>{self.blocos(linhas[onde + 1:])}</div>')
        if tipo == "cuidado":
            return (f'<div class="cartao cuidado"{id_html}><h3 class="nome-do-cartao">{frase(titulo)}</h3>'
                    f'{self.blocos(linhas)}</div>')
        if tipo == "confira":
            onde = linhas.index("resposta:")
            return (f'<div class="cartao confira"{id_html}>{self.blocos(linhas[:onde])}<details><summary>Ver a resposta</summary>'
                    f'{self.blocos(linhas[onde + 1:])}</details></div>')
        raise ValueError(f"Não conheço o cartão {tipo}")

    def _formula(self, tipo, titulo, ancora, linhas):
        """O cartão que diz o que a fórmula representa, cada letra, quando usar, quando vale e como reconhecer."""
        nomes, campos, atual = CARTOES[tipo], {"alto": []}, "alto"
        for linha in linhas:
            achado = CAMPO.fullmatch(linha)
            if achado and achado[1] in nomes:
                atual = achado[1]
                campos[atual] = [achado[2]] if achado[2] else []
            else:
                campos[atual].append(linha)
        self.formulas.append({"id": ancora, "nome": titulo, "tipo": tipo, "faltam": sorted(set(nomes) - set(campos))})
        html = []
        for campo, nome in nomes.items():
            if campo == "letras" and campo in campos:
                linhas_da_tabela = [_colunas(l[2:]) for l in campos[campo] if l.startswith("- ")]
                # em matemática pura as letras não têm unidade: a linha vem com duas colunas, e o título também
                cabeca = COLUNAS_DAS_LETRAS[tipo][:len(linhas_da_tabela[0])]
                html.append(f"<div><dt>{nome}</dt><dd>{_tabela([cabeca, *linhas_da_tabela])}</dd></div>")
            elif campo in campos:
                html.append(f"<div><dt>{nome}</dt><dd>{self.blocos(campos[campo])}</dd></div>")
        return (f'<div class="cartao formula" id="{ancora}"><h3 class="nome-do-cartao">{frase(titulo)}</h3>'
                f'{self.blocos(campos["alto"])}<dl>{"".join(html)}</dl></div>')


def _comeca_bloco(linha):
    return not linha.strip() or linha.startswith(("## ", "### ", "```", "::: ", "$$", "![", "| ")) or bool(ITEM.fullmatch(linha))


def frase(texto):
    """Negrito, código, fórmula e link no meio de uma frase. Todo o resto vira texto inofensivo."""
    html, fim = [], 0
    for p in FRASE.finditer(texto):
        html.append(_solto(texto[fim:p.start()]))
        fim = p.end()
        sinal, codigo, formula, negrito, italico, nome, link = p.groups()
        if sinal:
            html.append(escape(sinal))
            if sinal == "$" and texto[:p.start()].endswith("R") and texto[fim:fim + 1] == " ":  # R$ 200: o valor não vai sozinho para a outra linha
                html.append("&nbsp;")
                fim += 1
        elif codigo:
            html.append(f"<code>{escape(codigo, quote=False)}</code>")
        elif formula:
            *comeco, ultima = [mathml(pedaco) for pedaco in quebrar(formula)]
            if rabicho := RABICHO.match(texto, fim)[0]:
                fim += len(rabicho)
                ultima = f'<span class="junto">{ultima}{escape(rabicho, quote=False)}</span>'
            html.append(" ".join([*comeco, ultima]))
        elif negrito:
            html.append(f"<b>{frase(negrito)}</b>")
        elif italico:
            html.append(f"<i>{frase(italico)}</i>")
        elif link.startswith("https://"):
            html.append(f'<a href="{escape(link)}" target="_blank" rel="noopener noreferrer">{frase(nome)}</a>')
        elif link.startswith("#"):
            html.append(f'<a href="{escape(link)}">{frase(nome)}</a>')
        else:
            html.append(f'<a data-aula="{escape(link)}">{frase(nome)}</a>')
    return "".join(html) + _solto(texto[fim:])


def _solto(texto):
    """O texto comum, entre um sinal e outro."""
    return MILHAR.sub("&nbsp;", escape(texto, quote=False))


def _colunas(linha):
    return [c.strip() for c in COLUNA.split(linha.strip().removeprefix("| ").removesuffix(" |"))]


def _tabela(linhas):
    cabeca, *resto = linhas
    return ('<div class="tabela"><table><thead><tr>' + "".join(f'<th scope="col">{frase(c)}</th>' for c in cabeca)
            + "</tr></thead><tbody>"
            + "".join("<tr>" + "".join(f"<td>{frase(c)}</td>" for c in l) + "</tr>" for l in resto) + "</tbody></table></div>")


# ---------- código ----------

PALAVRAS = {
    "sql": "SELECT FROM WHERE ORDER BY GROUP HAVING LIMIT OFFSET JOIN LEFT INNER ON AS AND OR NOT IN IS NULL LIKE BETWEEN"
           " DISTINCT ASC DESC COUNT SUM AVG MIN MAX CASE WHEN THEN ELSE END NULLS LAST FIRST COALESCE UNION EXISTS WITH"
           " ALL INTERSECT EXCEPT OVER PARTITION INSERT INTO VALUES UPDATE SET DELETE CREATE TABLE ALTER ADD COLUMN DROP"
           " RENAME TO PRIMARY KEY REFERENCES UNIQUE CHECK DEFAULT CASCADE BEGIN COMMIT ROLLBACK",
    "python": "def return for while if elif else in not and or is None True False import from break continue pass with as"
              " class lambda yield try except raise",
}
CORES = {lingua: re.compile(r"(?P<c>--[^\n]*|#[^\n]*)|(?P<t>'[^'\n]*'|\"[^\"\n]*\")|\b(?P<p>" + "|".join(p.split()) + r")\b")
         for lingua, p in PALAVRAS.items()}
LINHAS_DO_RESULTADO = 12


def _codigo(lingua, modo, texto):
    if lingua in ("entrada", "saida"):
        classe, nome = ("saida-do-codigo lido", "O que entra") if lingua == "entrada" else ("saida-do-codigo", "O que sai")
        return f'<div class="{classe}"><p>{nome}</p><pre><code>{escape(texto, quote=False)}</code></pre></div>'
    pintado = _pintar(lingua, texto) if lingua in CORES else escape(texto, quote=False)
    html = f'<pre class="codigo"><code>{pintado}</code></pre>'
    if modo == "mostra":  # a consulta roda de verdade nas tabelas do treino: o resultado nunca fica desatualizado
        colunas, linhas = pratica.consultar(texto)
        celula = lambda v: "<i>NULL</i>" if v is None else escape(str(round(v, 2) if isinstance(v, float) else v))
        corpo = "".join("<tr>" + "".join(f"<td>{celula(v)}</td>" for v in l) + "</tr>" for l in linhas[:LINHAS_DO_RESULTADO])
        resto = len(linhas) - LINHAS_DO_RESULTADO
        html += ('<div class="saida-do-codigo"><p>O que sai</p><div class="tabela"><table><thead><tr>'
                 + "".join(f'<th scope="col">{escape(c)}</th>' for c in colunas) + f"</tr></thead><tbody>{corpo}</tbody></table></div>"
                 + (f"<p>E mais {resto} linhas.</p>" if resto > 0 else "") + "</div>")
    elif modo == "erro":
        html += ('<div class="saida-do-codigo recusou"><p>O que o banco responde</p>'
                 f"<pre><code>{escape(pratica.recusa(texto), quote=False)}</code></pre></div>")
    return html


def _pintar(lingua, texto):
    """Cor para as palavras da linguagem, os textos entre aspas e os comentários."""
    html, fim = [], 0
    for p in CORES[lingua].finditer(texto):
        if p["c"] and p["c"][0] != {"sql": "-", "python": "#"}[lingua]:
            continue
        html.append(f'{escape(texto[fim:p.start()], quote=False)}<span class="{p.lastgroup}">{escape(p[0], quote=False)}</span>')
        fim = p.end()
    return "".join(html) + escape(texto[fim:], quote=False)
