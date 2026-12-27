"""Transforma o texto simples das questões em HTML, sem deixar nada virar código na página.

O que dá para usar no enunciado e na resolução:
    linha em branco     separa parágrafos
    **palavra**         negrito
    `nome`              código no meio da frase
    ```                 abre e fecha um bloco de código
"""
import re

from markupsafe import Markup, escape

BLOCO = re.compile(r"^```\w*\n(.*?)^```[ \t]*$", re.S | re.M)


def formatar(texto):
    """Primeiro troca <, > e & por versões inofensivas. Só depois põe as nossas etiquetas."""
    texto = texto.strip("\n") + "\n"
    partes, fim = [], 0
    for bloco in BLOCO.finditer(texto):
        partes.append(_paragrafos(texto[fim:bloco.start()]))
        partes.append(f"<pre><code>{escape(bloco[1].rstrip())}</code></pre>")
        fim = bloco.end()
    partes.append(_paragrafos(texto[fim:]))
    return Markup("".join(partes))


def _paragrafos(texto):
    html = []
    for paragrafo in re.split(r"\n\s*\n", texto):
        if paragrafo.strip():
            linha = str(escape(paragrafo.strip()))
            linha = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", linha)
            linha = re.sub(r"`([^`\n]+)`", r"<code>\1</code>", linha)
            html.append("<p>" + linha.replace("\n", "<br>") + "</p>")
    return "".join(html)
