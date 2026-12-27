"""As questões que vêm de outros lugares: MFP, Codeforces e LeetCode.

Cada uma é resolvida aqui, com testes feitos para este site, e depois pode ser enviada ao lugar
de onde veio, que tem os testes oficiais. O que dá e o que não dá para automatizar:

- Nenhum dos dois sites aceita receber uma resposta de fora. Por isso o botão copia o código e
  abre a página de envio: quem cola e envia é você, com a sua conta.
- O Codeforces tem uma parte pública que diz o resultado dos envios de uma pessoa, sem senha. O
  site pergunta lá e marca o que passou. O guia dela é https://codeforces.com/apiHelp
- Essa parte pública não mostra envios feitos dentro de grupos, e as provas da MFP ficam em um.
  O LeetCode não tem nada parecido. Nesses dois casos, é você quem diz se passou.
"""
import json
import re
from datetime import datetime, timedelta
from urllib.error import HTTPError
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from . import questoes, relogio

NOMES = {"mfp": "MFP", "codeforces": "Codeforces", "leetcode": "LeetCode"}
JUIZ = {"mfp": "codeforces", "codeforces": "codeforces", "leetcode": "leetcode"}  # onde a resposta é julgada
CODEFORCES, GRUPO = "https://codeforces.com", "https://codeforces.com/group/9CNwiex6Ir"
LEETCODE = "https://leetcode.com/problems"

API = f"{CODEFORCES}/api/user.status"
USUARIO = re.compile(r"[A-Za-z0-9_.-]{3,24}")
SEGUNDOS = 6                         # quanto esperar pelo Codeforces
FOLGA = timedelta(seconds=3)         # ele pede no máximo uma pergunta a cada 2 segundos
DE_TEMPOS_EM_TEMPOS = timedelta(minutes=10)  # quando ninguém apertou nada

# O que o Codeforces responde e como isso aparece aqui. O que não está na lista não conta como tentativa:
# envio ainda na fila, código que nem chegou a rodar, envio ignorado.
VEREDITOS = {
    "WRONG_ANSWER": "resposta errada", "TIME_LIMIT_EXCEEDED": "passou do tempo", "RUNTIME_ERROR": "erro ao rodar",
    "MEMORY_LIMIT_EXCEEDED": "usou memória demais", "IDLENESS_LIMIT_EXCEEDED": "ficou esperando entrada",
    "PRESENTATION_ERROR": "saída em outro formato", "CHALLENGED": "derrubada depois por outra pessoa",
}


# ---------- de onde veio ----------

def ficha(fonte, exercicio, provas):
    """As colunas da questão que dizem de onde ela veio, montadas com o que está no arquivo .toml."""
    if fonte == "leetcode":
        link = f"{LEETCODE}/{exercicio['endereco']}/"
        return {"origem": f"LeetCode {exercicio['numero']}", "numero": str(exercicio["numero"]), "edicao": "",
                "link": link, "enviar": link, "resolveram": None, "nota": None}  # lá, enunciado e editor são a mesma página
    contest, letra = exercicio["contest"], exercicio["letra"]
    if fonte == "mfp":
        prova = provas[str(contest)]
        return {"origem": f"MFP {prova}, problema {letra}", "numero": letra, "edicao": prova,
                "link": f"{GRUPO}/contest/{contest}/problem/{letra}", "enviar": f"{GRUPO}/contest/{contest}/submit/{letra}",
                "resolveram": exercicio["resolveram"], "nota": None}
    return {"origem": f"Codeforces {contest}{letra}", "numero": letra, "edicao": "",
            "link": f"{CODEFORCES}/problemset/problem/{contest}/{letra}",
            "enviar": f"{CODEFORCES}/problemset/submit/{contest}/{letra}", "resolveram": None, "nota": exercicio["nota"]}


def fim_do_codigo(questao, pratica):
    """O que falta no fim do seu código para ele servir lá. No Codeforces, nada: vai igual.

    O LeetCode chama a função dentro de uma classe chamada Solution. As linhas daqui criam essa
    classe, e tudo o que ela faz é chamar a função que você escreveu.
    """
    if questao["fonte"] != "leetcode":
        return ""
    nome, parametros = pratica["nome"], pratica["parametros"]
    return f"\n\nclass Solution:\n    def {nome}(self, {parametros}):\n        return {nome}({parametros})\n"


# ---------- perguntar ao Codeforces ----------

class SemResposta(Exception):
    """O Codeforces não respondeu ou recusou a pergunta. O texto já vai pronto para a tela."""


def baixar(usuario, quantos):
    """Os últimos envios públicos dessa pessoa, do mais novo para o mais antigo."""
    endereco = f"{API}?{urlencode({'handle': usuario, 'from': 1, 'count': quantos})}"
    try:
        with urlopen(Request(endereco, headers={"User-Agent": "plataforma-de-estudos"}), timeout=SEGUNDOS) as resposta:
            return json.load(resposta)["result"]
    except HTTPError as erro:
        if erro.code == 400:  # é assim que ele diz que não conhece o usuário
            raise SemResposta(f"O Codeforces não achou o usuário {usuario}. Confira em Ajustes.") from erro
        raise SemResposta("O Codeforces recusou a pergunta. Tente de novo daqui a pouco.") from erro
    except (OSError, ValueError, KeyError) as erro:  # sem internet, demorou demais ou veio algo que não é JSON
        raise SemResposta("O Codeforces não respondeu. Tente de novo daqui a pouco.") from erro


def usuario(con):
    return _ajuste(con, "codeforces")


def guardar_usuario(con, nome):
    """Trocou de usuário: esquece quando foi a última conferida, para conferir de novo já."""
    with con:
        con.execute("DELETE FROM ajustes WHERE chave IN ('codeforces', 'codeforces_quando')")
        if nome:
            con.execute("INSERT INTO ajustes (chave, valor) VALUES ('codeforces', ?)", (nome,))


def ultima_conferida(con):
    quando = _ajuste(con, "codeforces_quando")
    return datetime.fromisoformat(quando) if quando else None


def _ajuste(con, chave):
    linha = con.execute("SELECT valor FROM ajustes WHERE chave = ?", (chave,)).fetchone()
    return linha["valor"] if linha else None


def conferir(con, agora, pedido=False):
    """Pergunta ao Codeforces e guarda o que mudou. Devolve {"novas": [...], "na_fila": [...]}.

    Sem "pedido", só pergunta de dez em dez minutos. Mesmo com ele, respeita a folga que o Codeforces pede.
    """
    nome, antes = usuario(con), ultima_conferida(con)
    if not nome or (antes and agora - antes < (FOLGA if pedido else DE_TEMPOS_EM_TEMPOS)):
        return {"novas": [], "na_fila": []}
    with con:  # anota antes de perguntar: se ele estiver fora do ar, o site não fica insistindo
        con.execute("INSERT INTO ajustes (chave, valor) VALUES ('codeforces_quando', ?)"
                    " ON CONFLICT (chave) DO UPDATE SET valor = excluded.valor", (agora.isoformat(),))
    return importar(con, baixar(nome, 50 if antes else 1000))


def importar(con, envios):
    """Transforma envios do Codeforces em tentativas, na ordem em que aconteceram.

    Um envio aceito vira acerto. Os recusados do mesmo dia viram um erro só, com a contagem, porque
    cinco envios seguidos da mesma ideia são uma dificuldade, e não cinco.
    """
    daqui = {q["codigo"]: q for q in questoes.buscar(con, "q.fonte = 'codeforces'")}
    novas, na_fila = [], []
    for envio in sorted(envios, key=lambda e: e["id"]):
        problema = envio.get("problem", {})
        q = daqui.get(f"cf-{problema.get('contestId')}{str(problema.get('index')).lower()}")
        if q is None:
            continue
        veredito = envio.get("verdict")
        if veredito in (None, "TESTING"):
            na_fila.append(q)
            continue
        if veredito != "OK" and veredito not in VEREDITOS or not _e_novo(con, q, envio):
            continue
        quando = datetime.fromtimestamp(envio["creationTimeSeconds"], relogio.FUSO)
        texto = "" if veredito == "OK" else f"{VEREDITOS[veredito]} no teste {envio.get('passedTestCount', 0) + 1}"
        registrar(con, q, veredito == "OK", quando, envio=envio["id"], veredito=texto)
        novas.append({"questao": q, "passou": veredito == "OK", "veredito": texto})
    return {"novas": novas, "na_fila": na_fila}


def _e_novo(con, q, envio):
    """Ainda não foi contado e não é mais velho do que o que você já fez aqui."""
    ultima = next(iter(questoes.tentativas(con, q["id"])), None)
    if ultima is None:
        return True
    contado = max((t["envio"] or 0 for t in questoes.tentativas(con, q["id"])), default=0)
    return envio["id"] > contado and envio["creationTimeSeconds"] >= datetime.fromisoformat(ultima["quando"]).timestamp()


def registrar(con, q, passou, quando, envio=None, veredito=""):
    """Guarda o que o juiz de fora disse, com o código que você tinha escrito aqui."""
    teste = questoes.rascunho(con, q["id"])
    questoes.registrar(con, q, "acertou" if passou else "errou", quando, resposta=teste["codigo"] if teste else "",
                       onde=JUIZ[q["fonte"]], envio=envio, veredito=veredito)
