"""Dias e horas escritos do jeito que aparecem nas telas."""
from datetime import date, timedelta

DIAS = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]
DIAS_CURTOS = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom"]
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
         "agosto", "setembro", "outubro", "novembro", "dezembro"]


def ler_dia(texto):
    """'2027-01-13' vira uma data. Texto vazio, inválido ou de outro século vira None."""
    try:
        dia = date.fromisoformat(texto or "")
    except ValueError:
        return None
    return dia if 2000 <= dia.year <= 2099 else None


def segunda_de(dia):
    """A segunda-feira da semana desse dia."""
    return dia - timedelta(days=dia.weekday())


def no_dia(dia):
    """'na terça', 'no sábado'."""
    return ("no " if dia.weekday() >= 5 else "na ") + DIAS[dia.weekday()]


def curta(dia):
    return f"{dia.day:02}/{dia.month:02}"


def longa(dia):
    return f"{dia.day} de {MESES[dia.month - 1]}"


def completa(dia):
    return f"{DIAS[dia.weekday()]}, {longa(dia)}"


def semana_de(segunda):
    """O nome da semana em duas partes: ('18 a 24', 'de janeiro')."""
    fim = segunda + timedelta(days=6)
    if segunda.month == fim.month:
        return f"{segunda.day} a {fim.day}", f"de {MESES[fim.month - 1]}"
    return longa(segunda), f"a {longa(fim)}"


def horas(minutos):
    """150 vira '2 h 30', 300 vira '5 h' e 50 vira '50 min'."""
    h, m = divmod(int(minutos), 60)
    if not h:
        return f"{m} min"
    return f"{h} h {m:02}" if m else f"{h} h"


def parte(feito, total):
    """'2 h 30 de 3 h' ou '30 de 45 min', sem repetir a unidade."""
    if max(feito, total) < 60:
        return f"{feito} de {total} min"
    return f"{horas(feito)} de {horas(total)}"


def placar(minutos):
    """O mesmo tempo, colado, para o título grande: '2h10', '3h', '50min'."""
    h, m = divmod(int(minutos), 60)
    if not h:
        return f"{m}min"
    return f"{h}h{m:02}" if m else f"{h}h"


def em_minutos(hora):
    """'14:30' vira 870, que é mais fácil de somar e comparar."""
    h, m = hora.split(":")
    return int(h) * 60 + int(m)


def em_hora(minutos):
    return f"{minutos // 60:02}:{minutos % 60:02}"


def distancia(dia, hoje):
    """'hoje', 'amanhã', 'em 13 dias', 'ontem', 'há 4 dias'."""
    n = (dia - hoje).days
    prontos = {0: "hoje", 1: "amanhã", -1: "ontem"}
    if n in prontos:
        return prontos[n]
    return f"em {n} dias" if n > 0 else f"há {-n} dias"


def juntar(partes):
    """['a', 'b', 'c'] vira 'a, b e c'."""
    partes = list(partes)
    if len(partes) < 2:
        return "".join(partes)
    return ", ".join(partes[:-1]) + " e " + partes[-1]