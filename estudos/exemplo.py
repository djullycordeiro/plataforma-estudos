"""Uma semana inventada, para ver o site cheio sem expor nada pessoal.

Roda em um banco separado (dados/exemplo.db), refeito toda vez que o site abre
no modo de exemplo. O relógio começa em uma quarta-feira, às 10:30.
"""
from datetime import datetime, timedelta
from pathlib import Path

from . import catalogo, plano, questoes, relogio

INICIO = datetime(2027, 1, 13, 10, 30, tzinfo=relogio.FUSO)

DISCIPLINAS = [  # nome, apelido, horas, situação, faculdade, estágio, mfp
    ("Equações Diferenciais", "EDO", 60, "cursando", 1, 0, 0),
    ("Matemática Discreta", "Discreta", 60, "cursando", 1, 0, 1),
    ("Estatística", "Estatística", 60, "cursando", 1, 0, 0),
    ("Metodologia Científica", "Metodologia", 30, "prevista", 1, 0, 0),
]
# dia (0 = segunda), hora, título, minutos, situação, prioridade, de onde é
SEMANA = [
    (0, "08:00", "EDO", 50, "feita", 2, "EDO"), (0, "09:00", "SQL", 50, "feita", 1, "SQL"),
    (0, "14:00", "Strings", 50, "feita", 1, "Algoritmos"),
    (1, "08:00", "Discreta", 50, "feita", 2, "Discreta"), (1, "10:00", "Linux", 40, "pendente", 2, None),
    (2, "08:00", "SQL", 50, "feita", 1, "SQL"), (2, "09:00", "EDO", 50, "feita", 2, "EDO"),
    (2, "10:30", "Busca binária", 60, "pendente", 1, "Algoritmos"),
    (2, "14:00", "Estatística", 50, "pendente", 2, "Estatística"), (2, "20:00", "Rever erros", 20, "pendente", 3, None),

    (3, "16:00", "Ponteiros", 60, "pendente", 1, "Algoritmos"), (3, "17:00", "Discreta", 50, "pendente", 2, "Discreta"),
    (4, "14:00", "Pilha e fila", 60, "pendente", 1, "Algoritmos"), (4, "15:10", "SQL", 45, "pendente", 1, "SQL"),
    (5, "09:00", "Simulado", 90, "pendente", 2, "Algoritmos"),
    # semana anterior, para o mapa de contato
    (-7, "08:00", "EDO", 50, "feita", 2, "EDO"), (-6, "08:00", "Discreta", 50, "feita", 2, "Discreta"),
    (-5, "08:00", "EDO", 50, "feita", 2, "EDO"), (-4, "09:00", "Estatística", 50, "feita", 2, "Estatística"),
    (-3, "08:00", "Discreta", 50, "feita", 2, "Discreta"), (-3, "10:00", "EDO", 50, "feita", 2, "EDO"),
]
COMPROMISSOS = [  # título, tipo, dia, último dia, disciplina, sem estudo, confirmado
    ("Prova de EDO", "prova", 15, 15, "EDO", 0, 1),
    ("Entrega do projeto", "prazo", 7, 7, "Discreta", 0, 1),
    ("Viagem", "evento", 12, 13, None, 1, 1),
    ("Prova de Discreta", "prova", 22, 22, "Discreta", 0, 0),
]
DOMINADOS = ["SELECT", "WHERE", "ORDER BY", "Revisão", "Entrada e saída", "Laços", "Strings",
             "Matemática", "Complexidade", "Ordenação"]
PROVAS = Path(__file__).parent / "conteudo" / "exemplo"  # provas inventadas, no formato que o importar.py lê
TENTATIVAS = [  # questão, dias atrás, como foi, tipo do erro, anotação
    ("exemplo-edo-a1", 9, "acertou", "", ""), ("exemplo-edo-b1", 9, "acertou", "", ""),
    ("exemplo-edo-a2", 7, "errou", "conta", "Esqueci de multiplicar o lado direito pelo fator integrante."),
    ("exemplo-edo-c1", 6, "acertou", "", ""), ("exemplo-edo-c2", 1, "errou", "conta", ""),
    ("exemplo-dis-a1", 5, "acertou", "", ""), ("exemplo-dis-a2", 5, "parte", "leitura", "Troquei a ordem da seta."),
    ("sql-inner-1", 2, "acertou", "", ""), ("sql-inner-2", 2, "errou", "conteudo", ""),
]


CURSOS = [("cs50-sql", "salvo", 5), ("kaggle-pandas", "fazendo", 3), ("git-branching", "concluido", 2)]  # qual, situação, dias atrás


def relogio_do_exemplo():
    """Um relógio que anda no ritmo normal, mas parte da quarta-feira do exemplo."""
    diferenca = INICIO - relogio.hora_certa()
    return lambda: relogio.hora_certa() + diferenca


def apagar(arquivo):
    Path(arquivo).unlink(missing_ok=True)


def preencher(con):
    from . import importar  # só aqui: no alto do arquivo, "python -m estudos.importar" mostraria um aviso
    segunda = INICIO.date() - timedelta(days=INICIO.weekday())
    dia = lambda n: (segunda + timedelta(days=n)).isoformat()
    origem = {}
    with con:
        for d in DISCIPLINAS:
            origem[d[1]] = ("disciplina_id", con.execute(
                "INSERT INTO disciplinas (nome, apelido, carga_horaria, situacao, faculdade, estagio, mfp, periodo)"
                " VALUES (?, ?, ?, ?, ?, ?, ?, '2027.1')", d).lastrowid)
        for t in con.execute("SELECT id, apelido FROM trilhas").fetchall():
            origem[t["apelido"]] = ("trilha_id", t["id"])
    importar.importar(con, PROVAS, None)  # as provas inventadas trazem os conteúdos das matérias
    with con:
        conteudos = {c["titulo"]: c for c in con.execute("SELECT * FROM conteudos")}
        for n, hora, titulo, minutos, situacao, prioridade, de in SEMANA:
            coluna, numero = origem.get(de, ("trilha_id", None))
            c = conteudos.get(titulo)
            feita = f"{dia(n)}T{hora}:00-03:00" if situacao == "feita" else None
            tarefa = con.execute(
                f"INSERT INTO tarefas (titulo, minutos, situacao, prioridade, dia, hora, {coluna}, conteudo_id,"
                " no_fim, criada_em, feita_em) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (titulo, minutos, situacao, prioridade, dia(n), hora, numero, c["id"] if c else None,
                 c["no_fim"] if c else "", INICIO.isoformat(), feita)).lastrowid
            if feita:
                con.execute("INSERT INTO sessoes (tarefa_id, inicio, fim, meta, segundos, situacao)"
                            " VALUES (?, ?, ?, ?, ?, 'concluida')", (tarefa, feita, feita, minutos * 60, minutos * 60))

        for titulo, tipo, ini, fim, de, sem_estudo, confirmado in COMPROMISSOS:
            con.execute("INSERT INTO compromissos (titulo, tipo, dia, dia_fim, disciplina_id, sem_estudo, confirmado)"
                        " VALUES (?, ?, ?, ?, ?, ?, ?)",
                        (titulo, tipo, dia(ini), dia(fim), origem[de][1] if de else None, sem_estudo, confirmado))
        marcas = ", ".join("?" * len(DOMINADOS))
        con.execute(f"UPDATE conteudos SET situacao = 'dominado' WHERE titulo IN ({marcas})", DOMINADOS)
    for codigo, situacao, dias in CURSOS:
        catalogo.marcar(con, catalogo.um(con, codigo), situacao, INICIO.date() - timedelta(days=dias))
    catalogo.acrescentar(con, {"nome": "Lógica de programação", "plataforma": "Curso livre", "link": "",
                             "situacao": "concluido"}, INICIO.date() - timedelta(days=40))
    _resolver_questoes(con)


def _resolver_questoes(con):
    """As tentativas, para as telas de exercícios e de erros terem o que mostrar."""
    for q in questoes.buscar(con, "q.trilha_id IS NOT NULL AND q.fonte = '' AND q.id IN (SELECT qc.questao_id FROM questao_conteudos qc"
                                  " JOIN conteudos c ON c.id = qc.conteudo_id WHERE c.situacao = 'dominado')"):
        questoes.registrar(con, q, "acertou", INICIO - timedelta(days=9))
    for codigo, dias, resultado, tipo, erro in TENTATIVAS:
        q = questoes.buscar(con, "q.codigo = :codigo", codigo=codigo)[0]
        questoes.registrar(con, q, resultado, INICIO - timedelta(days=dias), erro=erro, minutos=20, tipo_erro=tipo)


def informar_horas(con):
    """Quatro horas por dia útil e duas no sábado, para "Montar a semana" abrir com a prévia pronta."""
    plano.guardar_disponibilidade(con, "ferias", [240] * 5 + [120, 0], {"comeco": "08:00", "comeco_fds": "09:00"})