"""O que as suas respostas dizem: onde você mais erra, que tipo de erro se repete e o que fazer.

Não é inteligência artificial. São contas com o que você marcou, e dá para refazer cada
uma à mão. Quem usa o resultado para mudar a ordem de estudo é o sugestoes.py.
"""
from collections import Counter
from datetime import timedelta

from . import datas

ULTIMAS = 10  # quantas respostas de cada assunto entram na conta. Erro antigo sai quando chegam novas.
VALE = {"acertou": 1, "parte": .5, "errou": 0}
FIRME = .7    # com este acerto ou mais, o assunto pode esperar: 3 de 3, 5 de 6 ou 8 de 10
POUCAS = 3    # com menos respostas do que isto, acerto ainda não faz o assunto descer
REPETE = 2    # um tipo de erro se repete a partir de quantas vezes
SEMANAS = 6   # até onde a tela dos erros olha para trás

# O que fazer com cada tipo de erro
O_QUE_FAZER = {
    "conteudo": "Volte à teoria antes de refazer. Exercício sem ela só repete o erro.",
    "conta": "Refaça sem olhar e compare com a resolução linha por linha, até achar onde desviou.",
    "leitura": "Antes de resolver, escreva o que a questão dá e o que ela pede.",
    "tempo": "Refaça a mesma questão com o relógio ligado e veja em que passo o tempo vai embora.",
}
# Que parte da aula ajuda em cada caso: o nome do link e a âncora. Sem âncora é a aula desde o começo.
PARTE_DA_AULA = {
    "conteudo": ("A aula", ""),
    "conta": ("Os exemplos resolvidos", "exemplos"),
    "leitura": ("Como reconhecer na questão", "reconhecer"),
    "tempo": ("O resumo", "resumo"),
}


def acerto(respostas):
    """De 0 a 1, quanto você acerta. A lista vai da resposta mais nova para a mais antiga.

    O +2 e o +4 evitam conclusão apressada: um erro só dá 40%, e não zero, e um acerto só dá
    60%, e não cem. Sem nenhuma resposta dá 50%, que quer dizer "ainda não sei".
    """
    ultimas = respostas[:ULTIMAS]
    return (sum(VALE[r] for r in ultimas) + 2) / (len(ultimas) + 4)


def precisa(conta):
    """De 0 a 1, quanto o assunto ainda precisa de estudo. É o contrário do acerto.

    Com uma ou duas respostas, erro já faz o assunto subir, mas acerto ainda não o faz descer.
    """
    return 1 - (min(conta["acerto"], .5) if conta["respostas"] < POUCAS else conta["acerto"])


def firme(conta):
    return conta["respostas"] >= POUCAS and conta["acerto"] >= FIRME


def por_conteudo(con):
    """De cada assunto que já teve resposta: acerto, tipos de erro, tempo e quando foi a última vez."""
    linhas = con.execute("""
        SELECT qc.conteudo_id AS conteudo, t.id, t.quando, t.resultado, t.tipo_erro, t.minutos
          FROM tentativas t JOIN questao_conteudos qc ON qc.questao_id = t.questao_id
         ORDER BY t.quando DESC, t.id DESC""")
    juntas = {}
    for l in linhas:
        juntas.setdefault(l["conteudo"], []).append(l)
    return {conteudo: _somar(respostas) for conteudo, respostas in juntas.items()}


def _somar(respostas):
    resultados, minutos = [r["resultado"] for r in respostas], [r["minutos"] for r in respostas if r["minutos"]]
    ultimas = respostas[:ULTIMAS]
    tipos = Counter(r["tipo_erro"] for r in ultimas if r["resultado"] != "acertou" and r["tipo_erro"])
    return {
        "respostas": len(respostas), "ultimas": resultados[:ULTIMAS], "acerto": acerto(resultados),
        "certas_nas_ultimas": resultados[:ULTIMAS].count("acertou"),
        "tipo": _mais_comum(tipos), "repete": _mais_comum(tipos, REPETE),
        "minutos": round(sum(minutos) / len(minutos)) if minutos else None,
    }


SEM_RESPOSTAS = {"respostas": 0, "ultimas": [], "acerto": acerto([]), "certas_nas_ultimas": 0,
                 "tipo": None, "repete": None, "minutos": None}


def placar(conta):
    """"2 de 5" ou, se houve questão feita pela metade, "2 de 5, com 1 em parte"."""
    em_parte = conta["ultimas"].count("parte")
    return f"{conta['certas_nas_ultimas']} de {len(conta['ultimas'])}" + (f", com {em_parte} em parte" if em_parte else "")


def _mais_comum(tipos, a_partir_de=1):
    """O tipo que mais aparece, se ele aparece mais do que os outros e pelo menos essas vezes."""
    mais = tipos.most_common(2)
    if not mais or mais[0][1] < a_partir_de or (len(mais) == 2 and mais[0][1] == mais[1][1]):
        return None
    return mais[0][0]


def geral(con, hoje):
    """Os números de tudo o que você respondeu, separando questão nova de questão refeita."""
    linhas = con.execute("""
        SELECT t.*, t.id = (SELECT MIN(p.id) FROM tentativas p WHERE p.questao_id = t.questao_id) AS primeira
          FROM tentativas t ORDER BY t.quando, t.id""").fetchall()
    novas, refeitas = [l for l in linhas if l["primeira"]], [l for l in linhas if not l["primeira"]]
    minutos = [l["minutos"] for l in linhas if l["minutos"]]
    desde = datas.segunda_de(hoje) - timedelta(weeks=SEMANAS - 1)
    recentes = [l for l in linhas if l["quando"][:10] >= desde.isoformat()]
    tipos = Counter(l["tipo_erro"] for l in recentes if l["resultado"] != "acertou" and l["tipo_erro"])
    return {
        "respostas": len(linhas), "novas": _contar(novas), "refeitas": _contar(refeitas),
        "erros": sum(l["resultado"] != "acertou" for l in linhas), "tipos": tipos.most_common(),
        "repete": _mais_comum(tipos, REPETE),
        "minutos": round(sum(minutos) / len(minutos)) if minutos else None,
        "semanas": _semanas(recentes),
    }


def _contar(linhas):
    return {"total": len(linhas), "certas": sum(l["resultado"] == "acertou" for l in linhas)}


def _semanas(linhas):
    """Certas e total de cada semana, da mais antiga para a mais nova. Só as que tiveram resposta."""
    por_semana = {}
    for l in linhas:
        por_semana.setdefault(datas.segunda_de(datas.ler_dia(l["quando"][:10])), []).append(l)
    return [{"segunda": s, **_contar(p)} for s, p in sorted(por_semana.items())]


def onde_mais_erra(con):
    """Os assuntos com erro nas últimas respostas, do menor acerto para o maior."""
    contas = por_conteudo(con)
    linhas = con.execute("""
        SELECT c.*, COALESCE(d.apelido, r.apelido) AS dono FROM conteudos c
          LEFT JOIN disciplinas d ON d.id = c.disciplina_id LEFT JOIN trilhas r ON r.id = c.trilha_id
         WHERE COALESCE(d.situacao, '') <> 'arquivada'""")
    lista = [{**dict(c), **contas[c["id"]]} for c in linhas if c["id"] in contas]
    com_erro = [c for c in lista if c["certas_nas_ultimas"] < len(c["ultimas"])]
    return sorted(com_erro, key=lambda c: (c["acerto"], -c["respostas"], c["ordem"]))
