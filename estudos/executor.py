"""Roda a sua resposta de Python em um programa separado do site.

Quem chama este arquivo é o pratica.py. Ele recebe, pela entrada, um JSON com o código
e os testes, e responde com uma linha de JSON por teste. Como é outro programa, um laço
infinito ou um erro grave na resposta não derruba o site: basta encerrar este aqui.
"""
import io
import json
import sys
import traceback
from copy import deepcopy

LIMITE = 1_000_000  # letras que um teste pode imprimir
ARQUIVO = "resposta.py"


class Folha(io.StringIO):
    """O que o programa imprime vai para cá, em vez de ir para a tela."""

    def write(self, texto):
        if self.tell() + len(texto) > LIMITE:
            raise RuntimeError("imprimiu demais")
        return super().write(texto)


def simples(valor):
    """Deixa o valor em um formato que cabe no JSON: tupla vira lista, conjunto vira lista em ordem."""
    if isinstance(valor, (set, frozenset)):
        return sorted((simples(v) for v in valor), key=lambda v: (str(type(v)), v))
    if isinstance(valor, (list, tuple)):
        return [simples(v) for v in valor]
    if isinstance(valor, dict):
        return {str(simples(c)): simples(v) for c, v in valor.items()}
    if valor is None or isinstance(valor, (bool, int, float, str)):
        return valor
    return repr(valor)


def igual(a, b):
    """Compara com folga nos números quebrados: 0.1 + 0.2 conta como 0.3."""
    if isinstance(a, bool) or isinstance(b, bool):
        return a is b
    if isinstance(a, float) or isinstance(b, float):
        numeros = isinstance(a, (int, float)) and isinstance(b, (int, float))
        return numeros and abs(a - b) <= 1e-6 * max(1, abs(a), abs(b))
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(igual(x, y) for x, y in zip(a, b))
    return a == b


def linhas(texto):
    """Espaço no fim da linha e linha vazia no fim não contam."""
    return [linha.rstrip() for linha in texto.rstrip().split("\n")]


def palavras_iguais(a, b, folga):
    """Compara palavra por palavra, como faz o Codeforces: espaço e quebra de linha a mais não contam.

    "folga" é quanto um número pode diferir, como 0.000001. Com 0, tudo precisa ser idêntico.
    """
    a, b = a.split(), b.split()
    if len(a) != len(b) or not folga:
        return a == b
    for x, y in zip(a, b):
        if x != y:
            try:
                x, y = float(x), float(y)
            except ValueError:
                return False
            if not abs(x - y) <= folga * max(1, abs(y)):  # escrito assim, "nan" também é recusado
                return False
    return True


def conferir(pedido, teste, saiu):
    """O que saiu está certo? Quando há mais de uma resposta certa, quem decide é o "juiz" do exercício."""
    programa = pedido["modo"] == "programa"
    certa = teste["sai"] if programa else simples(teste["sai"])
    if pedido.get("juiz"):
        espaco = {}
        exec(pedido["juiz"], espaco)
        try:
            return bool(espaco["aceita"](teste["entra"] if programa else simples(teste["args"]), saiu, certa))
        except Exception:  # a resposta veio em um formato que o juiz nem consegue ler
            return False
    if not programa:
        return igual(saiu, certa)
    if pedido.get("folga") is not None:
        return palavras_iguais(saiu, certa, pedido["folga"])
    return linhas(saiu) == linhas(certa)


def descrever(erro):
    """O tipo do erro, a mensagem e a linha da resposta em que ele aconteceu."""
    if isinstance(erro, SyntaxError) and erro.filename == ARQUIVO:
        linha = erro.lineno
    else:
        passos = [p.lineno for p in traceback.extract_tb(erro.__traceback__) if p.filename == ARQUIVO]
        linha = passos[-1] if passos else None
    return {"erro": type(erro).__name__, "mensagem": str(erro)[:300], "linha": linha}


def rodar(codigo, pedido, teste):
    """Roda um teste e devolve (resultado, o que foi impresso)."""
    folha, tela = Folha(), sys.stdout
    espaco = {"__name__": "__main__"}
    entrada = teste.get("entra", "") if pedido["modo"] == "programa" else ""
    sys.stdin = io.TextIOWrapper(io.BytesIO(entrada.encode()), encoding="utf-8")
    sys.stdout = folha
    try:
        try:
            exec(compile(codigo, ARQUIVO, "exec"), espaco)
        except SystemExit:  # exit() no fim do programa é permitido
            pass
        if pedido["modo"] == "programa":
            return folha.getvalue(), ""
        funcao = espaco.get(pedido["nome"])
        if not callable(funcao):
            raise NameError(f"faltou criar a função {pedido['nome']}")
        return simples(funcao(*teste["args"])), folha.getvalue()
    finally:
        sys.stdout = tela


def main():
    pedido = json.loads(sys.stdin.buffer.read())
    tela = sys.stdout

    def avisar(**dados):
        tela.write(json.dumps(dados) + "\n")
        tela.flush()

    for numero, teste in enumerate(pedido["testes"], 1):
        avisar(comecou=numero)
        if "gera" in teste:  # teste grande: o código em "gera" monta a entrada, e a solução diz o esperado
            espaco = {}
            exec(teste["gera"], espaco)
            teste = {"args": espaco.get("args"), "entra": espaco.get("entra", ""), "grande": True}
            teste["sai"], _ = rodar(pedido["solucao"], pedido, teste)
            exec(pedido["testes"][numero - 1]["gera"], espaco)  # monta de novo, caso a solução tenha mexido
            teste["args"] = espaco.get("args")
        try:
            saiu, impresso = rodar(pedido["codigo"], pedido, {**teste, "args": deepcopy(teste.get("args"))})
        except BaseException as erro:
            avisar(teste=numero, passou=False, grande=teste.get("grande", False), **descrever(erro))
            continue
        passou = conferir(pedido, teste, saiu)
        if teste.get("grande"):
            avisar(teste=numero, passou=passou, grande=True)
        else:
            avisar(teste=numero, passou=passou, saiu=saiu, impresso=impresso[:2000])
    avisar(fim=True)


if __name__ == "__main__":
    main()
