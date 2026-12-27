"""O que estudar nesta semana, e por quê.

São duas perguntas, uma de cada vez:

1. De qual matéria ou trilha? Cada uma ganha pontos: data chegando, tempo parada,
   prioridade, objetivos a que serve e questões para refazer (veja pontos()).
2. Qual assunto dela? Nas matérias, vale a chance de cair vezes o quanto você ainda erra,
   com a base antes, e o que nunca caiu por último. Nas trilhas, o próximo da ordem que
   ainda não está pronto (veja assuntos()).

Não há nada aprendendo sozinho aqui. São contas que dá para refazer à mão, e cada
sugestão leva os motivos escritos junto. Os números dos seus erros vêm de analise.py.
"""
import json
import secrets
from datetime import timedelta

from . import analise, datas, plano, questoes

DATA_PERTO = [(7, 60), (14, 45), (30, 25), (60, 10)]  # até tantos dias para a data, tantos pontos
PARADA = [(14, 15), (7, 10), (3, 5)]                  # a partir de tantos dias sem estudar, tantos pontos
TRILHA = {1: 20, 2: 12, 3: 6}                         # pela prioridade da trilha
MATERIA = {"cursando": 20, "prevista": 6}
POR_OBJETIVO = 5
POR_ERRO, TETO_DE_ERROS = 4, 24                       # cada questão para refazer, até este limite

ESTUDO_POR_HORA = 50  # de cada hora livre, 50 minutos viram estudo e 10 ficam para pausa e atraso
REVER_DEPOIS = 21     # dias sem contato para um conteúdo dominado voltar
REVISAO = 25          # minutos de uma revisão curta
JANELA = 7            # a revisão curta já conta com as questões que voltam nos próximos dias


# ---------- 1. de qual matéria ou trilha ----------

def pontos(dias, parada, peso, objetivos, refazer):
    """A conta inteira. "dias" é quanto falta para a data, e "parada" é há quantos dias não se estuda."""
    return (next((p for ate, p in DATA_PERTO if dias is not None and dias <= ate), 0)
            + next((p for desde, p in PARADA if parada is None or parada >= desde), 0)
            + peso + POR_OBJETIVO * objetivos + min(POR_ERRO * refazer, TETO_DE_ERROS))


def medir(con):
    """O que as contas usam de cada assunto, lido uma vez só por página."""
    return {"questoes": questoes.resumo(con), "contato": ultimo_contato(con),
            "respostas": analise.por_conteudo(con), "voltas": questoes.voltas(con)}


def origens(con, hoje, medidas=None):
    """As matérias ativas e as trilhas, com os pontos e os motivos de cada uma."""
    medidas = medidas or medir(con)
    contatos, contagem = medidas["contato"], medidas["questoes"]
    estudado = {coluna: plano.estudado(con, coluna) for coluna in ("disciplina_id", "trilha_id")}
    linhas = con.execute("""
        SELECT id, apelido, 'disciplina_id' AS coluna, situacao, NULL AS prioridade, faculdade + estagio + mfp AS objetivos,
               COALESCE(carga_horaria, 0) AS horas
          FROM disciplinas WHERE situacao <> 'arquivada'
        UNION ALL
        SELECT id, apelido, 'trilha_id', NULL, prioridade, faculdade + estagio + mfp, 0 FROM trilhas""").fetchall()
    lista = []
    for l in linhas:
        coluna = l["coluna"]
        compromisso = con.execute(
            f"SELECT titulo, dia FROM compromissos WHERE {coluna} = ? AND tipo IN ('prova', 'prazo') AND dia >= ?"
            " ORDER BY dia LIMIT 1", (l["id"], hoje.isoformat())).fetchone()
        dias = (datas.ler_dia(compromisso["dia"]) - hoje).days if compromisso else None
        meus = [c["id"] for c in con.execute(f"SELECT id FROM conteudos WHERE {coluna} = ?", (l["id"],))]
        ultimo = max([contatos[c] for c in meus if c in contatos]
                     + [e["ultimo"] for i, e in estudado[coluna].items() if i == l["id"]], default=None)
        parada = (hoje - ultimo).days if ultimo else None
        refazer = _para_refazer(con, coluna, l["id"])
        peso = TRILHA[l["prioridade"]] if l["prioridade"] else MATERIA[l["situacao"]]
        motivos = []
        if dias is not None and dias <= DATA_PERTO[-1][0]:
            motivos.append(f"{compromisso['titulo']} {datas.distancia(hoje + timedelta(days=dias), hoje)}")
        if parada is not None and parada >= PARADA[-1][0]:
            motivos.append(f"{l['apelido']} sem estudo há {parada} dias")
        lista.append({"coluna": coluna, "id": l["id"], "nome": l["apelido"], "prioridade": l["prioridade"],
                      "dias": dias, "motivos": motivos, "conteudos": len(meus), "refazer": refazer, "horas": l["horas"],
                      "respondidas": sum(contagem.get(c, questoes.SEM_QUESTOES)["feitas"] for c in meus),
                      "pontos": pontos(dias, parada, peso, l["objetivos"], refazer)})
    return sorted(lista, key=lambda o: (-o["pontos"], -o["horas"]))  # no empate, a matéria com mais horas de aula


def _para_refazer(con, coluna, numero):
    """Quantas questões da matéria ou trilha não estão certas. Questão de dois assuntos conta uma vez."""
    return con.execute(f"""
        SELECT COUNT(*) FROM questoes q JOIN tentativas u
            ON u.id = (SELECT MAX(t.id) FROM tentativas t WHERE t.questao_id = q.id)
         WHERE q.{coluna} = ? AND q.tirada = 0 AND u.resultado <> 'acertou'""", (numero,)).fetchone()[0]


def ultimo_contato(con):
    """O último dia em que cada conteúdo foi estudado, lido na aula ou teve uma questão resolvida: {conteudo: dia}."""
    linhas = con.execute("""
        SELECT conteudo, MAX(dia) AS dia FROM (
          SELECT t.conteudo_id AS conteudo, substr(s.inicio, 1, 10) AS dia
            FROM sessoes s JOIN tarefas t ON t.id = s.tarefa_id WHERE t.conteudo_id IS NOT NULL AND s.segundos > 0
          UNION ALL
          SELECT id, substr(lida_em, 1, 10) FROM conteudos WHERE lida_em IS NOT NULL
          UNION ALL
          SELECT qc.conteudo_id, substr(x.quando, 1, 10)
            FROM tentativas x JOIN questao_conteudos qc ON qc.questao_id = x.questao_id)
         GROUP BY conteudo""")
    return {l["conteudo"]: datas.ler_dia(l["dia"]) for l in linhas}


# ---------- 2. qual assunto dela ----------

def em_ordem(con, origem, hoje, medidas, so_provas=False, com_dominados=False):
    """Os assuntos dessa matéria ou trilha, do que vale mais agora para o que pode esperar, com os motivos.

    so_provas deixa as suas respostas de fora: é a ordem que valeria sem elas. A tela dos erros
    compara as duas para mostrar o que mudou.
    """
    contas = {} if so_provas else medidas["respostas"]
    conteudos = con.execute(f"SELECT * FROM conteudos WHERE {origem['coluna']} = ? ORDER BY etapa, ordem",
                            (origem["id"],)).fetchall()
    caiu, outra, antigas = {}, {}, False
    if origem["coluna"] == "disciplina_id":
        conteudos, caiu, outra, antigas = _pelas_provas(con, origem["id"], conteudos, hoje, contas)
    elif not so_provas:  # na trilha a ordem é fixa, mas o que já está pronto dá a vez
        conteudos = sorted(conteudos, key=lambda c: _pronto(medidas["questoes"].get(c["id"])))

    por_id, lista, vistos = {c["id"]: c for c in conteudos}, [], set()

    def por(c, base_de=None):
        """Põe o conteúdo na lista. Se ele depende de outro que você ainda não sabe, o outro entra antes."""
        if c["id"] in vistos:
            return
        vistos.add(c["id"])
        antes = por_id.get(c["antes_id"])
        if antes and antes["situacao"] == "novo" and c["situacao"] != "dominado" \
                and not analise.firme(contas.get(antes["id"], analise.SEM_RESPOSTAS)):
            por(antes, base_de=c["titulo"])
        n = medidas["questoes"].get(c["id"], questoes.SEM_QUESTOES)
        conta = contas.get(c["id"], analise.SEM_RESPOSTAS)
        motivos = [f"base para {base_de}"] if base_de else []
        item = {"id": c["id"], "titulo": c["titulo"], "no_fim": c["no_fim"], "minutos": c["minutos"], "origem": origem,
                "questoes": n["total"], "refazer": n["refazer"], "situacao": c["situacao"], "sinal": "", "chance": "",
                "conta": conta, "caiu": ""}
        placar = f"acertou {analise.placar(conta)}" if conta["respostas"] else ""
        if c["id"] in caiu:
            f = caiu[c["id"]]
            motivos.append(f"caiu em {f['caiu']} de {f['provas']} provas")
            item |= {"sinal": f["sinal"], "chance": f["chance"], "parte": f["caiu"] / f["provas"], "caiu": motivos[-1],
                     "motivo": f"{f['sinal']} {motivos[-1]}" + (f" e você {placar}" if placar else "")}
        elif c["id"] in outra:
            f = outra[c["id"]]
            motivos.append(f"só na {f['avaliacao']}ª prova: caiu em {f['caiu']} de {f['provas']}")
        elif origem["coluna"] == "disciplina_id":
            motivos.append("nunca caiu nas provas antigas" if antigas else "sem prova antiga para comparar")
            if antigas:
                item["parte"] = 0
        else:
            motivos.append("exercícios já feitos: se está firme, marque como dominado" if _pronto(n) else
                           "em andamento na trilha" if c["situacao"] == "estudando" else
                           "próximo da trilha" if all(i["situacao"] == "dominado" for i in lista) else "em seguida na trilha")
        item.setdefault("motivo", (origem["motivos"] + motivos)[0])  # o principal, para quando só cabe um
        if placar:
            motivos.append(f"você {placar}")
        if n["refazer"]:
            motivos.append(f"{n['refazer']} para refazer")
        if conta["repete"] == "conteudo":
            motivos.append(f"o erro que se repete é não saber o conteúdo: comece pela {'aula' if c['aula'] else 'teoria'}")
        tipo = "exercicios" if c["situacao"] == "estudando" and n["total"] and conta["repete"] != "conteudo" else "estudo"
        lista.append({**item, "tipo": tipo, "motivos": motivos})

    for c in conteudos:
        por(c)
    return [i for i in lista if com_dominados or i["situacao"] != "dominado"]


def assuntos(con, origem, hoje, medidas=None):
    """O que dessa matéria ou trilha vale uma sessão agora: tira o que já está no plano e o que está
    dominado, e põe no máximo uma revisão curta, logo depois do primeiro."""
    medidas = medidas or medir(con)
    planejados = {l[0] for l in con.execute(
        "SELECT conteudo_id FROM tarefas WHERE situacao IN ('pendente', 'andamento') AND conteudo_id IS NOT NULL")}
    novos, revisoes = [], []
    for item in em_ordem(con, origem, hoje, medidas, com_dominados=True):
        if item["id"] in planejados:
            continue
        dominado = item["situacao"] == "dominado"
        if not dominado:
            novos.append(item)
        # Uma revisão curta basta para refazer as questões que voltam nestes dias, ou para um conteúdo
        # dominado parado há muito tempo. Quem errou metade ou mais precisa é da sessão inteira.
        contato = medidas["contato"].get(item["id"])
        parado = (hoje - contato).days if contato else 0
        voltam = [d for d in medidas["voltas"].get(item["id"], []) if d <= hoje + timedelta(days=JANELA)]
        if voltam and (dominado or item["conta"]["acerto"] >= .5):
            motivos = item["motivos"]
        elif dominado and parado >= REVER_DEPOIS:
            motivos = item["motivos"] + [f"sem contato há {parado} dias"]
        else:
            continue
        revisoes.append({**item, "tipo": "revisao", "minutos": REVISAO, "motivos": motivos, "voltam": len(voltam),
                         "parado": parado, "desde": max(voltam, default=None)})
    # No máximo uma revisão curta por matéria na semana, e nunca do assunto que já ganhou a sessão inteira
    revisoes = sorted((r for r in revisoes if r["id"] not in {n["id"] for n in novos[:1]}),
                      key=lambda r: (-r["voltam"], -r["parado"]))[:1]
    return novos[:1] + revisoes + [n for n in novos[1:] if n["id"] not in {r["id"] for r in revisoes}]


def _pronto(n):
    """Na trilha: todos os exercícios do conteúdo já foram feitos, e quase todos estão certos."""
    return bool(n and n["total"] and n["feitas"] == n["total"] and n["certas"] / n["total"] >= analise.FIRME)


def _pelas_provas(con, disciplina, conteudos, hoje, contas):
    """Ordena pela chance de cair vezes o quanto você ainda erra: primeiro o que cai na avaliação
    que vem agora, depois o que só cai na outra. O que nunca caiu vai para o fim.

    Exemplo: um assunto que cai em 6 de 7 provas e que você errou quase todo vale 0,86 x 0,85 = 0,73.
    Um que cai em todas, mas que você acertou 10 de 10, vale 1 x 0,14 = 0,14, e desce.
    """
    mapa = questoes.frequencia(con, disciplina)
    atual = questoes.avaliacao_atual(con, disciplina, hoje)
    caiu, outra = {}, {}
    for avaliacao, parte in mapa.items():
        for c in parte["conteudos"]:
            (caiu if avaliacao == atual else outra)[c["id"]] = {**c, "avaliacao": avaliacao}

    def ordem(c):
        achado = caiu.get(c["id"]) or outra.get(c["id"])
        chance = achado["caiu"] / achado["provas"] if achado else 1  # sem prova, só o que você erra decide
        precisa = analise.precisa(contas.get(c["id"], analise.SEM_RESPOSTAS))
        return c["id"] not in caiu, achado is None, -chance * precisa, c["ordem"]

    return sorted(conteudos, key=ordem), caiu, outra, atual in mapa


def mudancas(con, hoje):
    """O que as suas respostas mudaram na ordem: de que lugar para que lugar cada assunto foi."""
    medidas, lista = medir(con), []
    for origem in origens(con, hoje, medidas):
        if not origem["respondidas"]:
            continue
        lugar = {i["id"]: n for n, i in enumerate(em_ordem(con, origem, hoje, medidas, so_provas=True), 1)}
        for para, item in enumerate(em_ordem(con, origem, hoje, medidas), 1):
            de, acerto = lugar[item["id"]], item["conta"]["acerto"]
            # Só conta quem mudou pelas próprias respostas. Quem foi empurrado pelos outros fica de fora,
            # e em trilha ninguém sobe por errar: a ordem dela é fixa, e só desce o que já está pronto.
            subiu = para < de and acerto < .5 and origem["coluna"] == "disciplina_id"
            desceu = para > de and acerto > .5
            if subiu or desceu:
                lista.append({**item, "de": de, "para": para})
    return sorted(lista, key=lambda i: -abs(i["de"] - i["para"]))


# ---------- juntar tudo em uma fila ----------

def fila(con, hoje):
    """Todos os assuntos possíveis, na ordem em que devem entrar na semana.

    A cada rodada entra um assunto de quem tem mais pontos, contando os pontos divididos
    pelas sessões que já ganhou mais uma. Com 80 e 30 pontos, a ordem é A, A, B, A, A...:
    quem tem mais pontos ganha mais sessões, mas não todas.
    """
    medidas = medir(con)
    grupos = [[o, assuntos(con, o, hoje, medidas), 0] for o in origens(con, hoje, medidas)]
    lista = []
    while grupos := [g for g in grupos if g[2] < len(g[1])]:
        vez = max(grupos, key=lambda g: g[0]["pontos"] / (g[2] + 1))
        lista.append(vez[1][vez[2]])
        vez[2] += 1
    return lista


def prioridade(item):
    """A prioridade da tarefa, que decide o que é cortado primeiro se faltar tempo."""
    origem = item["origem"]
    if origem["prioridade"]:
        return origem["prioridade"]
    if item.get("parte", .5) < .5:
        return 3
    return 1 if origem["dias"] is not None and origem["dias"] <= 14 else 2


def semana_sugerida(con, hoje):
    """Esta semana, se ainda sobram três dias dela. Senão, a próxima."""
    segunda = datas.segunda_de(hoje)
    return segunda if hoje.weekday() <= 4 else segunda + timedelta(days=7)


# ---------- pôr nos dias ----------

def distribuir(con, agora, segunda, escolhidos=None):
    """Põe os assuntos nos dias da semana, na ordem da fila. Devolve (entraram, ficaram_fora, lote).

    As tarefas são escritas no banco, mas nada é confirmado aqui: a prévia chama
    con.rollback(), que desfaz tudo, e o botão "Pôr na semana" chama con.commit().
    Assim a prévia é sempre igual ao que vai acontecer.
    """
    hoje, lote = agora.date(), secrets.token_hex(4)
    espera = [i for i in fila(con, hoje) if escolhidos is None or i["id"] in escolhidos]
    entraram = []
    for n in range(7):
        dia = segunda + timedelta(days=n)
        while dia >= hoje and (achado := _proximo_do_dia(con, agora, dia, espera)):
            item, minutos, hora = achado
            espera.remove(item)
            entraram.append({**item, "minutos": minutos, "dia": dia, "hora": hora})
            _criar(con, agora, entraram[-1], lote)
    return entraram, espera, lote


def _proximo_do_dia(con, agora, dia, espera):
    """O próximo assunto que cabe nesse dia, com os minutos e a hora, ou None se o dia encheu."""
    tarefas = plano.do_dia(con, agora.date(), dia)
    limite, carga = plano.capacidade(con, dia) or 0, sum(t["minutos"] for t in tarefas)
    # A primeira sessão pode usar o tempo todo do dia. As outras respeitam a folga.
    sobra = limite if not carga else limite * ESTUDO_POR_HORA // 60 - carga
    horas = {m: plano.encaixar(con, agora, dia, m, plano.hora_de_comecar(con, dia))
             for m in {i["minutos"] for i in espera} | {plano.LEVE} if m <= sobra}

    ja = {(t["disciplina_id"], t["trilha_id"]) for t in tarefas}
    prontos = [i for i in _da_frente(espera) if not i.get("desde") or i["desde"] <= dia]  # questão errada espera o dia dela
    ordem = sorted(prontos, key=lambda i: _dono(i["origem"]) in ja)  # False vem antes: matéria que ainda não está no dia
    for item in ordem:
        if horas.get(item["minutos"]) is not None:
            return item, item["minutos"], horas[item["minutos"]]
    # Nenhuma sessão inteira cabe. Em dia curto ou à noite, vai uma leve, de 30 minutos.
    hora = horas.get(plano.LEVE)
    if ordem and hora is not None and (not carga or hora >= datas.em_hora(plano.NOITE)):
        return ordem[0], plano.LEVE, hora
    return None


def _da_frente(espera):
    """De cada matéria ou trilha, só o próximo da ordem. Sem isso, um dia de 45 minutos pularia
    para o último treino da trilha só porque ele cabe. Revisão curta não depende de ordem."""
    vistos = set()
    return [i for i in espera if i["tipo"] == "revisao" or not (_dono(i["origem"]) in vistos or vistos.add(_dono(i["origem"])))]


def _dono(origem):
    return (origem["id"], None) if origem["coluna"] == "disciplina_id" else (None, origem["id"])


def _por_que(item):
    return "Por que agora: " + "; ".join(item["origem"]["motivos"] + item["motivos"]) + "."


def _criar(con, agora, item, lote):
    disciplina, trilha = _dono(item["origem"])
    con.execute(
        "INSERT INTO tarefas (titulo, minutos, prioridade, categoria, dia, hora, disciplina_id, trilha_id, conteudo_id,"
        " no_fim, descricao, criada_em, lote) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (item["titulo"], item["minutos"], prioridade(item), item["tipo"], item["dia"].isoformat(), item["hora"] or None,
         disciplina, trilha, item["id"], item["no_fim"], _por_que(item), agora.isoformat(), lote))


def desfazer(con, lote):
    """Tira da semana as tarefas criadas juntas. As que você já começou ficam."""
    with con:
        return con.execute("DELETE FROM tarefas WHERE lote = ? AND situacao = 'pendente' AND NOT EXISTS"
                           " (SELECT 1 FROM sessoes s WHERE s.tarefa_id = tarefas.id)", (lote,)).rowcount


# ---------- a semana que já está montada ----------

def trocas(con, agora):
    """Sessões já marcadas que perderam a vez, cada uma com o assunto que passou na frente dela.

    Nada muda sozinho: a tela dos erros mostra as trocas, e quem decide é você. Só entram sessões
    criadas em "Montar a semana", de amanhã em diante, que você ainda não começou.
    """
    hoje = agora.date()
    marcadas = con.execute("""
        SELECT * FROM tarefas
         WHERE lote IS NOT NULL AND situacao = 'pendente' AND dia > ? AND conteudo_id IS NOT NULL
           AND categoria IN ('estudo', 'exercicios')
           AND NOT EXISTS (SELECT 1 FROM sessoes s WHERE s.tarefa_id = tarefas.id)
         ORDER BY dia, hora""", (hoje.isoformat(),)).fetchall()
    if not marcadas:
        return []
    medidas, lista = medir(con), []
    no_plano = {l[0] for l in con.execute(
        "SELECT conteudo_id FROM tarefas WHERE situacao IN ('pendente', 'andamento') AND conteudo_id IS NOT NULL")}
    for origem in origens(con, hoje, medidas):
        minhas = [t for t in marcadas if (t["disciplina_id"], t["trilha_id"]) == _dono(origem)]
        ordem = em_ordem(con, origem, hoje, medidas)
        lugar = {i["id"]: n for n, i in enumerate(ordem)}
        minhas.sort(key=lambda t: -lugar.get(t["conteudo_id"], len(ordem)))  # primeiro a que mais perdeu a vez
        for t, entra in zip(minhas, [i for i in ordem if i["id"] not in no_plano]):
            conta = medidas["respostas"].get(t["conteudo_id"], analise.SEM_RESPOSTAS)
            motivo = _motivo_da_troca(t, entra, conta, dominado=t["conteudo_id"] not in lugar)
            if motivo and lugar[entra["id"]] < lugar.get(t["conteudo_id"], len(ordem)):
                lista.append({"tarefa": dict(t), "dia": datas.ler_dia(t["dia"]), "entra": entra, "motivo": motivo})
    return sorted(lista, key=lambda x: (x["dia"], x["tarefa"]["hora"] or ""))


def _motivo_da_troca(sai, entra, conta_do_que_sai, dominado):
    """Por que trocar: você erra o que entra, ou já sabe o que sai. Sem um dos dois, não há o que sugerir."""
    if entra["conta"]["acerto"] < .5:
        return (f"Você acertou {analise.placar(entra['conta'])} em {entra['titulo']}"
                + (f", que {entra['caiu']}" if entra["caiu"] else "") + ".")
    if dominado:
        return f"Você já marcou {sai['titulo']} como dominado."
    if analise.firme(conta_do_que_sai):
        return f"Você já acertou {analise.placar(conta_do_que_sai)} em {sai['titulo']}."
    return ""


def deixar(con, agora, tarefa):
    """Você preferiu a sessão como está. Sem lote, ela passa a ser uma escolha sua, e trocas() não fala mais dela.
    Devolve a troca recusada, ou None se ela não vale mais."""
    troca = next((x for x in trocas(con, agora) if x["tarefa"]["id"] == tarefa), None)
    if troca:
        with con:
            con.execute("UPDATE tarefas SET lote = NULL WHERE id = ?", (tarefa,))
    return troca


def trocar(con, agora, tarefa, conteudo):
    """Põe o assunto novo no dia e na hora da sessão. Devolve (troca, número para desfazer), ou None se ela não vale mais."""
    troca = next((x for x in trocas(con, agora) if (x["tarefa"]["id"], x["entra"]["id"]) == (tarefa, conteudo)), None)
    if troca is None:
        return None
    t, novo = troca["tarefa"], troca["entra"]
    antes = {c: t[c] for c in ("titulo", "conteudo_id", "no_fim", "descricao", "categoria", "prioridade")}
    with con:
        con.execute("UPDATE tarefas SET titulo = ?, conteudo_id = ?, no_fim = ?, descricao = ?, categoria = ?, prioridade = ?"
                    " WHERE id = ?", (novo["titulo"], novo["id"], novo["no_fim"], _por_que(novo), novo["tipo"],
                                      prioridade(novo), tarefa))
        numero = con.execute("INSERT INTO historico (quando, tarefa_id, acao, antes) VALUES (?, ?, 'trocar', ?)",
                             (agora.isoformat(), tarefa, json.dumps(antes))).lastrowid
    return troca, numero
