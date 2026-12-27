"""As contas da rosácea do Hoje. Quem desenha é o template partes/rosacea.html.

O centro da rosácea é (0, 0) e o raio é 344. Cada sessão do dia é uma pétala: a
primeira fica no alto e as outras seguem o sentido do relógio.
"""
from functools import lru_cache
from math import atan, cos, pi, sin, tan

RAIO = 344
MINIMO = 5       # com menos sessões, as pétalas que sobram ficam vazias
NOME = 208       # distância do centro até o nome da sessão
BOLINHA = 270    # distância do centro até os círculos entre as pétalas
CACOS = 12       # pedaços de vidro na borda de cada pétala

# O contorno da pétala: quatro curvas de Bézier. Cada uma tem começo, dois pontos
# que puxam a linha e fim. A ponta de dentro fica em (0, -92).
CURVAS = [
    [(0, -92), (30, -118), (118, -150), (118, -212)],
    [(118, -212), (118, -266), (66, -300), (0, -300)],
    [(0, -300), (-66, -300), (-118, -266), (-118, -212)],
    [(-118, -212), (-118, -150), (-30, -118), (0, -92)],
]
ABERTURA = atan(118 / 212)  # metade do ângulo que a pétala ocupa quando são cinco


def _na_borda(u):
    """Ponto do contorno: u = 0 é a ponta de dentro, u = 0.5 é o alto da pétala."""
    parte = min(3, int(u * 4))
    t = u * 4 - parte
    a, b, c, d = CURVAS[parte]
    return tuple((1 - t) ** 3 * a[i] + 3 * (1 - t) ** 2 * t * b[i] + 3 * (1 - t) * t * t * c[i] + t ** 3 * d[i]
                 for i in (0, 1))


def _para_dentro(ponto):
    """O mesmo ponto no contorno menor, que separa a borda do miolo."""
    x, y = ponto
    return x * 0.78, -204 + (y + 204) * 0.76


@lru_cache
def petala(quantas):
    """Os desenhos de uma pétala. Com mais de cinco, ela fica mais estreita para caber."""
    fator = min(1, tan(pi / quantas * ABERTURA / (pi / 5)) / tan(ABERTURA))

    def linha(pontos):
        return "M" + "L".join(f"{x * fator:.1f} {y:.1f}" for x, y in pontos) + "Z"

    cacos = []
    for i in range(CACOS):
        borda = [_na_borda((i + j / 8) / CACOS) for j in range(9)]
        cacos.append(linha(borda + [_para_dentro(p) for p in reversed(borda)]))
    volta = [_na_borda(j / 64) for j in range(64)]
    return {"cacos": cacos, "miolo": linha(_para_dentro(p) for p in volta), "contorno": linha(volta)}


def rosacea(tarefas, vez):
    """Tudo o que o template precisa: a forma da pétala e, para cada sessão, giro, estado e lugar do nome."""
    quantas = max(MINIMO, len(tarefas))

    def lugar(i, distancia):
        angulo = 2 * pi * i / quantas - pi / 2
        return distancia * cos(angulo), distancia * sin(angulo)

    petalas = []
    for i in range(quantas):
        t = tarefas[i] if i < len(tarefas) else None
        x, y = lugar(i, NOME)
        petalas.append({
            "tarefa": t, "giro": round(360 * i / quantas, 2), "x": round(x, 1), "y": round(y, 1),
            "esquerda": round(50 + 50 * x / RAIO, 2), "topo": round(50 + 50 * y / RAIO, 2),
            "estado": ("vazia" if t is None else "feita" if t["situacao"] == "feita"
                       else "agora" if vez and t["id"] == vez["id"] else "depois"),
        })
    bolinhas = [tuple(round(v, 1) for v in lugar(i + 0.5, BOLINHA)) for i in range(quantas)]
    return {"forma": petala(quantas), "petalas": petalas, "bolinhas": bolinhas, "quantas": quantas}