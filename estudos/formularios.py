"""Confere o que chega dos formulários antes de encostar no banco.

As funções ler_... devolvem (dados, erros). "erros" diz o que arrumar em cada campo,
e a tela mostra o formulário de novo sem apagar o que já foi digitado.
"""
import re

from . import catalogo, datas, plano

CATEGORIAS = {"estudo": "Estudo", "revisao": "Revisão", "exercicios": "Exercícios",
              "simulado": "Simulado", "projeto": "Projeto", "outra": "Outra"}
TIPOS = {"prova": "Prova", "prazo": "Prazo", "evento": "Evento", "outro": "Outro"}
SITUACOES = {"novo": "a estudar", "estudando": "estudando", "dominado": "dominado"}
HORA = re.compile(r"([01]\d|2[0-3]):[0-5]\d")


class Leitor:
    """Lê um campo de cada vez e anota os problemas em self.erros."""

    def __init__(self, form):
        self.form, self.erros = form, {}

    def texto(self, nome, limite=120, obrigatorio=False):
        valor = self.form.get(nome, "").strip().replace("\r\n", "\n")
        if obrigatorio and not valor:
            self.erros[nome] = "Preencha este campo."
        elif len(valor) > limite:
            self.erros[nome] = f"Use no máximo {limite} caracteres."
        return valor

    def inteiro(self, nome, menor, maior, padrao=None):
        valor = self.form.get(nome, "").strip()
        if not valor:
            return padrao
        if not valor.isdecimal() or not menor <= int(valor) <= maior:
            self.erros[nome] = f"Use um número de {menor} a {maior}."
            return padrao
        return int(valor)

    def escolha(self, nome, opcoes, padrao):
        valor = self.form.get(nome, padrao)
        if valor not in opcoes:
            self.erros[nome] = "Escolha uma das opções da lista."
            return padrao
        return valor

    def dia(self, nome, obrigatorio=False):
        valor = self.form.get(nome, "").strip()
        dia = datas.ler_dia(valor)
        if (valor and not dia) or (obrigatorio and not dia):
            self.erros[nome] = "Escolha uma data."
        return dia.isoformat() if dia else None

    def hora(self, nome, obrigatorio=False):
        valor = self.form.get(nome, "").strip()[:5]
        if (valor or obrigatorio) and not HORA.fullmatch(valor):
            self.erros[nome] = "Use hora e minuto, como 14:30."
            return None
        return valor or None

    def marcado(self, nome):
        return int(self.form.get(nome) == "1")

    def linhas(self, nome, limite=4000):
        """Uma lista com um item por linha. Cada item é 'título' ou 'título | link'."""
        itens = [linha.strip() for linha in self.texto(nome, limite).split("\n") if linha.strip()]
        for item in itens:
            titulo, barra, link = (parte.strip() for parte in item.partition("|"))
            if barra and (not titulo or not link_seguro(link)):
                self.erros[nome] = "Depois da barra, use um link que comece com http:// ou https://."
        return itens

    def origem(self, con, nome="de"):
        """'d3' é a disciplina 3 e 't1' é a trilha 1. Devolve (disciplina_id, trilha_id)."""
        valor = self.form.get(nome, "")
        achado = re.fullmatch(r"([dt])(\d{1,9})", valor)
        if achado:
            tabela = "disciplinas" if achado[1] == "d" else "trilhas"
            if con.execute(f"SELECT 1 FROM {tabela} WHERE id = ?", (achado[2],)).fetchone():
                return (int(achado[2]), None) if achado[1] == "d" else (None, int(achado[2]))
        if valor:
            self.erros[nome] = "Escolha uma das opções da lista."
        return None, None


def link_seguro(link):
    """Só http e https. Um link como 'javascript:...' poderia rodar código na página."""
    return bool(re.match(r"https?://[^\s]+$", link))


def separar(linha):
    """'Livro | https://...' vira ('Livro', 'https://...'). Sem link, a segunda parte fica vazia."""
    titulo, _, link = (parte.strip() for parte in linha.partition("|"))
    return titulo, link if link_seguro(link) else ""


def ler_tarefa(form, con):
    f = Leitor(form)
    dados = {
        "titulo": f.texto("titulo", obrigatorio=True),
        "dia": f.dia("dia"), "hora": f.hora("hora"), "prazo": f.dia("prazo"),
        "minutos": f.inteiro("minutos", 5, 480, padrao=50),
        "prioridade": int(f.escolha("prioridade", {"1", "2", "3"}, "2")),
        "categoria": f.escolha("categoria", CATEGORIAS, "estudo"),
        "descricao": f.texto("descricao", 2000), "no_fim": f.texto("no_fim", 500),
        "material": "\n".join(f.linhas("material")), "exercicios": "\n".join(f.linhas("exercicios")),
    }
    dados["disciplina_id"], dados["trilha_id"] = f.origem(con)
    conteudo = f.inteiro("conteudo_id", 1, 10 ** 9)
    existe = conteudo and con.execute("SELECT 1 FROM conteudos WHERE id = ?", (conteudo,)).fetchone()
    dados["conteudo_id"] = conteudo if existe else None
    if dados["hora"] and not dados["dia"]:
        f.erros.setdefault("dia", "Escolha o dia desta hora.")
    if dados["dia"]:
        bloqueio = plano.motivo_sem_estudo(con, datas.ler_dia(dados["dia"]))
        if bloqueio:
            f.erros["dia"] = f"Este dia está marcado como sem estudo: {bloqueio['titulo']}."
    return dados, f.erros


def ler_disciplina(form):
    f = Leitor(form)
    dados = {
        "nome": f.texto("nome", obrigatorio=True), "apelido": f.texto("apelido", 24),
        "periodo": f.texto("periodo", 20), "carga_horaria": f.inteiro("carga_horaria", 1, 1000),
        "professor": f.texto("professor"), "faculdade": f.marcado("faculdade"),
        "estagio": f.marcado("estagio"), "mfp": f.marcado("mfp"),
        "situacao": f.escolha("situacao", {"prevista", "cursando"}, "prevista"),
    }
    dados["apelido"] = dados["apelido"] or dados["nome"][:24]
    return dados, f.linhas("materiais"), f.erros


def ler_conteudo(form):
    f = Leitor(form)
    dados = {"titulo": f.texto("titulo", obrigatorio=True), "no_fim": f.texto("no_fim", 500),
             "minutos": f.inteiro("minutos", 5, 480, padrao=50)}
    return dados, f.linhas("material"), f.linhas("exercicio"), f.erros


def ler_curso(form):
    """Um curso que você acrescenta. O link é opcional, mas tem de ser de um site."""
    f = Leitor(form)
    dados = {"nome": f.texto("nome", obrigatorio=True), "plataforma": f.texto("plataforma", 60),
             "link": f.texto("link", 500), "situacao": f.escolha("situacao", catalogo.SITUACOES, "salvo")}
    if dados["link"] and not link_seguro(dados["link"]):
        f.erros["link"] = "Use um link que comece com http:// ou https://."
    return dados, f.erros


def ler_aula(form):
    f = Leitor(form)
    dados = {"dia_semana": int(f.escolha("dia_semana", set("0123456"), "0")),
             "inicio": f.hora("inicio", True), "fim": f.hora("fim", True), "local": f.texto("local", 60)}
    if not f.erros and dados["fim"] <= dados["inicio"]:
        f.erros["fim"] = "O fim precisa ser depois do começo."
    return dados, f.erros


def ler_compromisso(form, con):
    f = Leitor(form)
    dados = {
        "titulo": f.texto("titulo", obrigatorio=True), "tipo": f.escolha("tipo", TIPOS, "prova"),
        "dia": f.dia("dia", obrigatorio=True), "dia_fim": f.dia("dia_fim"),
        "inicio": f.hora("inicio"), "fim": f.hora("fim"), "observacao": f.texto("observacao", 1000),
        "sem_estudo": f.marcado("sem_estudo"), "confirmado": f.marcado("confirmado"),
    }
    dados["dia_fim"] = dados["dia_fim"] or dados["dia"]
    dados["disciplina_id"], dados["trilha_id"] = f.origem(con)
    if dados["dia"] and dados["dia_fim"] < dados["dia"]:
        f.erros["dia_fim"] = "O último dia não pode vir antes do primeiro."
    if dados["fim"] and (not dados["inicio"] or dados["fim"] <= dados["inicio"]):
        f.erros["fim"] = "O fim precisa ser depois do começo."
    return dados, f.erros


def ler_disponibilidade(form):
    """Sete dias em minutos e as horas de começar. Vazio quer dizer "ainda não informei", que é diferente de zero."""
    f = Leitor(form)
    return [f.inteiro(f"dia{i}", 0, 960) for i in range(7)], {c: f.hora(c) for c in ("comeco", "comeco_fds")}, f.erros


def ler_questao(form, conteudos, provas):
    """Uma questão digitada. Só o título é obrigatório, para dar para salvar pela metade."""
    f = Leitor(form)
    dados = {
        "titulo": f.texto("titulo", obrigatorio=True), "enunciado": f.texto("enunciado", 8000),
        "resposta": f.texto("resposta", 4000), "resolucao": f.texto("resolucao", 12000),
        "aviso": f.texto("aviso", 1000), "dicas": "\n".join(f.linhas("dicas")),
        "numero": f.texto("numero", 10), "origem": f.texto("origem", 120),
        "prova_id": f.inteiro("prova", 1, 10 ** 9), "nivel": f.inteiro("nivel", 1, 3),
        "nova_prova": f.texto("nova_prova", 40), "nova_avaliacao": f.inteiro("nova_avaliacao", 1, 2, padrao=1),
    }
    if dados["prova_id"] is not None and dados["prova_id"] not in provas:
        f.erros["prova"] = "Escolha uma das opções da lista."
    marcados = {int(v) for v in form.getlist("conteudo") if v.isdecimal()} & conteudos
    return dados, marcados, f.erros