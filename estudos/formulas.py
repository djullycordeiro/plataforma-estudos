r"""Transforma uma fórmula escrita em LaTeX em MathML, a linguagem de fórmulas do HTML.

O navegador desenha o MathML sozinho: não precisa de imagem, de JavaScript nem de baixar nada.
Aqui só existe o pedaço do LaTeX que as aulas usam. Um comando desconhecido dá erro, e o teste
das aulas avisa antes de uma fórmula errada chegar à página.

    \frac{a}{b}   a^2   a_1   \sqrt{x}   \vec{E}   \int_a^b   \sum_{i=1}^{n}
    \text{palavras}   \un{N/C} (unidade)   \left( ... \right)   \begin{cases} ... \end{cases}
"""
import re
from html import escape

PEDACO = re.compile(r"\\[A-Za-z]+|\\.|\d{1,3}(?:\.\d{3})+(?:,\d+)?|\d+(?:,\d+)?|\s+|.", re.S)

LETRAS = dict(zip(
    "alpha beta gamma delta varepsilon epsilon theta kappa lambda mu nu pi rho sigma tau phi varphi chi omega"
    " Delta Phi Omega Sigma Gamma Theta infty emptyset nabla partial ell".split(),
    "α β γ δ ε ε θ κ λ μ ν π ρ σ τ φ φ χ ω Δ Φ Ω Σ Γ Θ ∞ ∅ ∇ ∂ ℓ".split(), strict=True))
SINAIS = dict(zip(
    "cdot times div pm mp le ge ne approx equiv sim propto to Rightarrow implies iff leftrightarrow land lor neg"
    " forall exists in notin subset subseteq cup cap ldots cdots perp parallel circ therefore mid oplus gg ll models vdash dots bmod".split(),
    "⋅ × ÷ ± ∓ ≤ ≥ ≠ ≈ ≡ ∼ ∝ → ⇒ ⇒ ⇔ ↔ ∧ ∨ ¬ ∀ ∃ ∈ ∉ ⊂ ⊆ ∪ ∩ … ⋯ ⊥ ∥ ∘ ∴ | ⊕ ≫ ≪ ⊨ ⊢ … mod".split(), strict=True))
INTEGRAIS = {"int": "∫", "oint": "∮", "iint": "∬"}
COM_LIMITES = {"sum": "∑", "prod": "∏", "lim": "lim", "max": "max", "min": "min"}  # o índice vai embaixo
FUNCOES = {"sen", "cos", "tan", "ln", "log", "exp", "mdc", "arctan"}
ACENTOS = {"vec": "→", "hat": "^", "dot": "˙"}
ESPACOS = {",": ".17em", ";": ".28em", " ": ".33em", "quad": "1em", "qquad": "2em"}
CERCAS = {"\\{": "{", "\\}": "}", "\\|": "‖"}
TABELAS = {"aligned": ("", ""), "matrix": ("", ""), "cases": ("{", ""), "pmatrix": ("(", ")"), "vmatrix": ("|", "|")}


def mathml(fonte, em_destaque=False):
    """A fórmula pronta para a página. "em_destaque" é a que fica sozinha na linha, maior."""
    leitor = _Leitor(fonte)
    corpo = leitor.sequencia(())
    if leitor.proximo() is not None:
        raise ValueError(f"Sobrou {leitor.proximo()} em {fonte}")
    return f"<math{' display=\"block\"' if em_destaque else ''}><mrow>{corpo}</mrow></math>"


def quebrar(fonte):
    """Divide "a = b = c" em "a = b" e "= c", para uma conta comprida poder mudar de linha no celular.

    Só corta antes do segundo sinal de igualdade em diante, e nunca dentro de chaves ou parênteses.
    """
    partes, atual, dentro, sinais = [], "", 0, 0
    for pedaco in PEDACO.findall(fonte):
        dentro += (pedaco in ("{", "(", "\\left", "\\begin")) - (pedaco in ("}", ")", "\\right", "\\end"))
        if dentro == 0 and pedaco in ("=", "\\approx", "\\Rightarrow", "\\equiv"):
            sinais += 1
            if sinais > 1:
                partes.append(atual)
                atual = ""
        atual += pedaco
    return [*partes, atual]


class _Leitor:
    """Lê a fórmula da esquerda para a direita, um pedaço por vez."""

    def __init__(self, fonte):
        self.fonte, self.onde = fonte.strip(), 0
        self.pedacos = [p for p in PEDACO.findall(self.fonte) if not p.isspace()]

    def proximo(self):
        return self.pedacos[self.onde] if self.onde < len(self.pedacos) else None

    def pegar(self, esperado=None):
        pedaco = self.proximo()
        if pedaco is None or (esperado and pedaco != esperado):
            raise ValueError(f"Faltou {esperado or 'alguma coisa'} em {self.fonte}")
        self.onde += 1
        return pedaco

    def sequencia(self, fim):
        """Tudo até um dos pedaços de "fim", que fica para quem chamou."""
        html, antes = [], None
        while (pedaco := self.proximo()) is not None and pedaco not in fim:
            tipo, item = self.com_indices(*self.atomo())
            if pedaco in ("-", "+", "\\pm") and antes in (None, "sinal", "abre"):
                item = item.replace("<mo>", '<mo form="prefix">', 1)  # em "= -3", o menos fica junto do 3
            if tipo == "funcao":  # "E A cos θ": um respiro antes e depois do nome da função
                if antes in ("letra", "numero", "funcao"):
                    html.append('<mspace width=".17em"></mspace>')
                if self.proximo() not in (None, "(", "\\left", "}", ")", *fim):
                    item += '<mspace width=".17em"></mspace>'
            html.append(item)
            antes = tipo
        return "".join(html)

    def grupo(self):
        """O que vem entre chaves ou, sem elas, um pedaço só, como em x^2."""
        if self.proximo() != "{":
            return self.atomo()[1]
        self.pegar("{")
        corpo = self.sequencia(("}",))
        self.pegar("}")
        return f"<mrow>{corpo}</mrow>"

    def palavras(self):
        """O texto cru entre chaves, com os espaços: usa a fonte original, e não os pedaços."""
        self.pegar("{")
        texto = []
        while (pedaco := self.pegar()) != "}":
            texto.append(pedaco)
        # Os espaços foram jogados fora na divisão: procura de novo o trecho na fórmula original
        padrao = r"\s*".join(map(re.escape, texto))
        return re.search(r"\{(\s*" + padrao + r"\s*)\}", self.fonte)[1]

    def com_indices(self, tipo, base):
        """Junta o que vem depois de _, ^ e das linhas de derivada."""
        baixo = cima = None
        linhas = ""
        while self.proximo() in ("_", "^", "'"):
            sinal = self.pegar()
            if sinal == "_":
                baixo = self.grupo()
            elif sinal == "^":
                cima = self.grupo()
            else:
                linhas += "′"
        # o sinal ′ já é desenhado no alto: vai na linha, e não como expoente. Depois do índice: y₁′
        if linhas:
            if baixo and cima is None and tipo != "limites":
                base, baixo = f"<msub>{base}{baixo}</msub>", None
            base = f'<mrow>{base}<mo lspace="0" rspace="0">{linhas}</mo></mrow>'
        if baixo is None and cima is None:
            return tipo, base
        nome = ("under", "over", "underover") if tipo == "limites" else ("sub", "sup", "subsup")
        nome = "m" + nome[2 if None not in (baixo, cima) else 0 if cima is None else 1]
        return tipo, f"<{nome}>{base}{baixo or ''}{cima or ''}</{nome}>"

    def atomo(self):
        """Um pedaço da fórmula: devolve o tipo dele e o MathML."""
        p = self.pegar()
        if p[0].isdigit():
            return "numero", f"<mn>{p}</mn>"
        if p == "{":
            self.onde -= 1
            return "letra", self.grupo()
        if p == "°":
            return "letra", "<mtext>°</mtext>"
        if p in "|/":
            return "barra", f'<mo stretchy="false" lspace="0" rspace="0">{p}</mo>'
        if p in "()[]":
            return "abre" if p in "([" else "fecha", f'<mo stretchy="false">{p}</mo>'
        if p in CERCAS:
            return "abre" if p == "\\{" else "fecha", f'<mo stretchy="false">{CERCAS[p]}</mo>'
        if p[0] == "\\":
            return self.comando(p[1:])
        if p.isalpha():
            return "letra", f"<mi>{p}</mi>"
        if p in "}&":
            raise ValueError(f"{p} fora do lugar em {self.fonte}")
        return "sinal", f"<mo>{escape({'-': '−', '*': '∗'}.get(p, p))}</mo>"

    def comando(self, nome):
        if nome in LETRAS:
            return "letra", f"<mi>{LETRAS[nome]}</mi>"
        if nome in SINAIS:
            return "sinal", f"<mo>{SINAIS[nome]}</mo>"
        if nome in ESPACOS:
            return "espaco", f'<mspace width="{ESPACOS[nome]}"></mspace>'
        if nome in FUNCOES:
            return "funcao", f"<mi>{nome}</mi>"
        if nome in INTEGRAIS:
            return "integral", f"<mo>{INTEGRAIS[nome]}</mo>"
        if nome in COM_LIMITES:
            return "limites", f'<mo movablelimits="true">{COM_LIMITES[nome]}</mo>'
        if nome in ACENTOS:
            return "letra", f'<mover accent="true">{self.grupo()}<mo stretchy="false">{ACENTOS[nome]}</mo></mover>'
        if nome == "overline":  # a barra é uma borda, no CSS: o sinal "¯" da fonte não estica até o fim de A ∪ B
            return "letra", f'<mrow class="barra">{self.grupo()}</mrow>'
        if nome == "frac":
            return "letra", f"<mfrac>{self.grupo()}{self.grupo()}</mfrac>"
        if nome == "sqrt":
            return "letra", f"<msqrt>{self.grupo()}</msqrt>"
        if nome == "text":
            return "texto", f"<mtext>{escape(self.palavras()).replace(' ', '&#160;')}</mtext>"
        if nome == "un":
            return "texto", f'<mspace width=".25em"></mspace><mtext>{escape(self.palavras())}</mtext>'
        if nome == "underbrace":
            corpo = self.grupo()
            self.pegar("_")
            return "letra", f'<munder><munder>{corpo}<mo stretchy="true">⏟</mo></munder>{self.grupo()}</munder>'
        if nome == "left":
            return "letra", self.entre_cercas()
        if nome == "begin":
            return "letra", self.tabela()
        raise ValueError(f"Não conheço \\{nome} em {self.fonte}")

    def entre_cercas(self):
        """\\left( ... \\right): os parênteses crescem até a altura do que está dentro."""
        abre = self.pegar()
        corpo = self.sequencia(("\\right",))
        self.pegar("\\right")
        return f"<mrow>{_cerca(abre, 'prefix')}{corpo}{_cerca(self.pegar(), 'postfix')}</mrow>"

    def tabela(self):
        """\\begin{cases} a & b \\\\ c & d \\end{cases}: cada & muda de coluna, cada \\\\ muda de linha."""
        nome = self.palavras()
        if nome not in TABELAS:
            raise ValueError(f"Não conheço {nome} em {self.fonte}")
        linhas, celulas = [], []
        while True:
            celulas.append(f"<mtd><mrow>{self.sequencia(('&', '\\\\', '\\end'))}</mrow></mtd>")
            fim = self.pegar()
            if fim != "&":
                linhas.append(f"<mtr>{''.join(celulas)}</mtr>")
                celulas = []
            if fim == "\\end":
                break
        self.palavras()
        abre, fecha = TABELAS[nome]
        return (f"<mrow>{_cerca(abre, 'prefix')}<mtable class=\"{nome}\">{''.join(linhas)}</mtable>"
                f"{_cerca(fecha, 'postfix')}</mrow>")


def _cerca(sinal, forma):
    sinal = CERCAS.get(sinal, sinal)
    return "" if sinal in ("", ".") else f'<mo form="{forma}" fence="true" stretchy="true">{sinal}</mo>'
