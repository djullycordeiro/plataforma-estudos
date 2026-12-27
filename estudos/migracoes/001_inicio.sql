-- Migração 001: o primeiro desenho do banco.
--
-- Como ler: cada CREATE TABLE cria uma "planilha". Cada linha tem um "id", que é
-- o número dela. Uma coluna terminada em "_id" guarda o número de uma linha de
-- outra tabela: é assim que uma tarefa sabe de qual disciplina ela é.
-- CHECK recusa valores errados mesmo que o código do site falhe.
--
-- Para mudar o banco no futuro, não edite este arquivo: crie o 002_alguma_coisa.sql.
-- O site aplica sozinho as migrações que faltam (veja banco.py).

-- Preferências do site, uma por linha. Exemplo: modo = ferias
CREATE TABLE ajustes (
  chave TEXT PRIMARY KEY,
  valor TEXT NOT NULL
);

CREATE TABLE disciplinas (
  id            INTEGER PRIMARY KEY,
  nome          TEXT NOT NULL,
  apelido       TEXT NOT NULL,                    -- nome curto, o que cabe no vitral
  periodo       TEXT NOT NULL DEFAULT '',
  carga_horaria INTEGER CHECK (carga_horaria BETWEEN 1 AND 1000),
  professor     TEXT NOT NULL DEFAULT '',
  situacao      TEXT NOT NULL DEFAULT 'prevista'
                CHECK (situacao IN ('prevista', 'cursando', 'arquivada')),
  -- a quais objetivos ela serve (1 = sim). Quem serve a mais objetivos é cortado por último.
  faculdade     INTEGER NOT NULL DEFAULT 1 CHECK (faculdade IN (0, 1)),
  estagio       INTEGER NOT NULL DEFAULT 0 CHECK (estagio IN (0, 1)),
  mfp           INTEGER NOT NULL DEFAULT 0 CHECK (mfp IN (0, 1))
);

-- Trilhas de estudo fora da grade, como SQL e algoritmos
CREATE TABLE trilhas (
  id         INTEGER PRIMARY KEY,
  nome       TEXT NOT NULL UNIQUE,
  apelido    TEXT NOT NULL,
  prioridade INTEGER NOT NULL CHECK (prioridade BETWEEN 1 AND 3),  -- 1 alta, 2 média, 3 baixa
  objetivo   TEXT NOT NULL,
  motivo     TEXT NOT NULL,
  requisitos TEXT NOT NULL DEFAULT '',
  criterio   TEXT NOT NULL,                       -- quando um conteúdo conta como dominado
  faculdade  INTEGER NOT NULL DEFAULT 0 CHECK (faculdade IN (0, 1)),
  estagio    INTEGER NOT NULL DEFAULT 0 CHECK (estagio IN (0, 1)),
  mfp        INTEGER NOT NULL DEFAULT 0 CHECK (mfp IN (0, 1))
);

-- O que estudar, na ordem. Um conteúdo é de uma trilha ou de uma disciplina, nunca das duas.
CREATE TABLE conteudos (
  id            INTEGER PRIMARY KEY,
  trilha_id     INTEGER REFERENCES trilhas(id) ON DELETE CASCADE,
  disciplina_id INTEGER REFERENCES disciplinas(id) ON DELETE CASCADE,
  etapa         INTEGER NOT NULL DEFAULT 1,
  etapa_nome    TEXT NOT NULL DEFAULT '',
  ordem         INTEGER NOT NULL,
  titulo        TEXT NOT NULL,
  no_fim        TEXT NOT NULL DEFAULT '',         -- "No fim, você consegue..."
  minutos       INTEGER NOT NULL DEFAULT 50 CHECK (minutos BETWEEN 5 AND 480),
  situacao      TEXT NOT NULL DEFAULT 'novo'
                CHECK (situacao IN ('novo', 'estudando', 'dominado')),
  CHECK ((trilha_id IS NULL) <> (disciplina_id IS NULL))
);

-- Livros, aulas e exercícios, com o link de onde vieram
CREATE TABLE referencias (
  id            INTEGER PRIMARY KEY,
  conteudo_id   INTEGER REFERENCES conteudos(id) ON DELETE CASCADE,
  disciplina_id INTEGER REFERENCES disciplinas(id) ON DELETE CASCADE,
  tipo          TEXT NOT NULL CHECK (tipo IN ('material', 'exercicio')),
  titulo        TEXT NOT NULL,
  link          TEXT NOT NULL DEFAULT '',
  ordem         INTEGER NOT NULL DEFAULT 1,
  CHECK ((conteudo_id IS NULL) <> (disciplina_id IS NULL))
);

-- Os blocos de estudo do plano. Sem "dia", a tarefa fica guardada para depois.
CREATE TABLE tarefas (
  id            INTEGER PRIMARY KEY,
  titulo        TEXT NOT NULL,
  descricao     TEXT NOT NULL DEFAULT '',         -- o objetivo da tarefa
  no_fim        TEXT NOT NULL DEFAULT '',
  material      TEXT NOT NULL DEFAULT '',
  exercicios    TEXT NOT NULL DEFAULT '',
  categoria     TEXT NOT NULL DEFAULT 'estudo'
                CHECK (categoria IN ('estudo', 'revisao', 'exercicios', 'simulado', 'projeto', 'outra')),
  prioridade    INTEGER NOT NULL DEFAULT 2 CHECK (prioridade BETWEEN 1 AND 3),
  situacao      TEXT NOT NULL DEFAULT 'pendente'
                CHECK (situacao IN ('pendente', 'andamento', 'feita', 'cortada')),
  dia           TEXT,                             -- 2027-01-13
  hora          TEXT,                             -- 14:00
  prazo         TEXT,
  minutos       INTEGER NOT NULL DEFAULT 50 CHECK (minutos BETWEEN 5 AND 480),
  disciplina_id INTEGER REFERENCES disciplinas(id) ON DELETE SET NULL,
  trilha_id     INTEGER REFERENCES trilhas(id) ON DELETE SET NULL,
  conteudo_id   INTEGER REFERENCES conteudos(id) ON DELETE SET NULL,
  criada_em     TEXT NOT NULL,
  feita_em      TEXT
);
CREATE INDEX tarefas_por_dia ON tarefas (dia);

-- Horário fixo das aulas. dia_semana: 0 = segunda, 6 = domingo
CREATE TABLE aulas (
  id            INTEGER PRIMARY KEY,
  disciplina_id INTEGER NOT NULL REFERENCES disciplinas(id) ON DELETE CASCADE,
  dia_semana    INTEGER NOT NULL CHECK (dia_semana BETWEEN 0 AND 6),
  inicio        TEXT NOT NULL,
  fim           TEXT NOT NULL,
  local         TEXT NOT NULL DEFAULT '',
  CHECK (fim > inicio)
);

-- Provas, prazos e eventos. "dia_fim" é igual a "dia" quando dura um dia só.
CREATE TABLE compromissos (
  id            INTEGER PRIMARY KEY,
  titulo        TEXT NOT NULL,
  tipo          TEXT NOT NULL CHECK (tipo IN ('prova', 'prazo', 'evento', 'outro')),
  dia           TEXT NOT NULL,
  dia_fim       TEXT NOT NULL,
  inicio        TEXT,
  fim           TEXT,
  disciplina_id INTEGER REFERENCES disciplinas(id) ON DELETE SET NULL,
  trilha_id     INTEGER REFERENCES trilhas(id) ON DELETE SET NULL,
  sem_estudo    INTEGER NOT NULL DEFAULT 0 CHECK (sem_estudo IN (0, 1)),  -- 1 = não planejar estudo
  confirmado    INTEGER NOT NULL DEFAULT 1 CHECK (confirmado IN (0, 1)),  -- 0 = data só prevista
  observacao    TEXT NOT NULL DEFAULT '',
  CHECK (dia_fim >= dia)
);

-- O tempo de verdade. Uma sessão aberta ainda não conta como concluída.
CREATE TABLE sessoes (
  id            INTEGER PRIMARY KEY,
  tarefa_id     INTEGER NOT NULL REFERENCES tarefas(id) ON DELETE CASCADE,
  inicio        TEXT NOT NULL,
  fim           TEXT,
  meta          INTEGER NOT NULL CHECK (meta > 0),           -- segundos combinados
  segundos      INTEGER NOT NULL DEFAULT 0 CHECK (segundos >= 0),  -- segundos já contados
  rodando_desde TEXT,                                        -- vazio = pausada
  situacao      TEXT NOT NULL DEFAULT 'aberta'
                CHECK (situacao IN ('aberta', 'concluida', 'interrompida')),
  origem        TEXT NOT NULL DEFAULT 'cronometro' CHECK (origem IN ('cronometro', 'manual'))
);
-- Só pode existir uma sessão aberta por vez
CREATE UNIQUE INDEX uma_sessao_aberta ON sessoes (situacao) WHERE situacao = 'aberta';

-- O que mudou no plano, com a tarefa como ela era antes, para dar para desfazer
CREATE TABLE historico (
  id        INTEGER PRIMARY KEY,
  quando    TEXT NOT NULL,
  tarefa_id INTEGER NOT NULL REFERENCES tarefas(id) ON DELETE CASCADE,
  acao      TEXT NOT NULL CHECK (acao IN ('reduzir', 'manter', 'adiar', 'cortar')),
  antes     TEXT NOT NULL,
  desfeito  INTEGER NOT NULL DEFAULT 0 CHECK (desfeito IN (0, 1))
);

-- Quanto dá para estudar em cada dia da semana, em cada modo. Sem linha = ainda não informado.
CREATE TABLE disponibilidade (
  modo       TEXT NOT NULL CHECK (modo IN ('ferias', 'semestre', 'estagio')),
  dia_semana INTEGER NOT NULL CHECK (dia_semana BETWEEN 0 AND 6),
  minutos    INTEGER NOT NULL CHECK (minutos BETWEEN 0 AND 960),
  PRIMARY KEY (modo, dia_semana)
);
