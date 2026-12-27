"""Que horas são. O site inteiro pergunta aqui, nunca direto ao computador.

Assim o servidor pode estar em outro país, e os testes podem "estar" em uma
quarta-feira escolhida.
"""
from datetime import datetime
from zoneinfo import ZoneInfo

from flask import current_app

FUSO = ZoneInfo("America/Sao_Paulo")  # horário de Brasília


def hora_certa():
    return datetime.now(FUSO).replace(microsecond=0)


def agora():
    return current_app.config["RELOGIO"]()


def hoje():
    return agora().date()