"""Quanto cada título ocupa, para ele preencher a linha sem passar da tela.

O letras.json guarda a largura de cada letra da fonte Truculenta, medida no
navegador. A conta sai em "em": 1 em é o próprio tamanho da letra. O CSS divide a
largura disponível por esse número e acha o tamanho certo.
"""
import json
from pathlib import Path

LARGURAS = json.loads((Path(__file__).parent / "letras.json").read_text("utf-8"))
MEDIA = sum(LARGURAS.values()) / len(LARGURAS)


def largura(texto):
    return round(max(0.5, sum(LARGURAS.get(letra, MEDIA) for letra in str(texto))), 3)