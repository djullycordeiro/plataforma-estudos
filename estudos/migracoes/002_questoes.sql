-- Migração 002: o banco de questões.
--
-- Uma questão é de uma matéria ou de uma trilha, e pode ter vindo de uma prova antiga.
-- Cada vez que você resolve uma, nasce uma linha em "tentativas". Nada é apagado: o
-- site olha a última tentativa para saber se a questão está certa ou é para refazer.

-- As provas antigas. São elas que dizem o que mais cai.
CREATE TABLE provas (
  id            INTEGER PRIMARY KEY,
  disciplina_id INTEGER NOT NULL REFERENCES disciplinas(id) ON DELETE CASCADE,
  avaliacao     INTEGER NOT NULL CHECK (avaliacao IN (1, 2)),   -- 1 = primeira prova do semestre
  nome          TEXT NOT NULL,                                  -- 2025.1 ou 2025.1, 2ª chamada
  conta         INTEGER NOT NULL DEFAULT 1 CHECK (conta IN (0, 1)),  -- 0 = simulado, não entra na conta
  UNIQUE (disciplina_id, avaliacao, nome)
);

CREATE TABLE questoes (
  id               INTEGER PRIMARY KEY,
  codigo           TEXT UNIQUE,                   -- nome fixo das que vêm de arquivo; vazio nas digitadas aqui
  tipo             TEXT NOT NULL DEFAULT 'papel' CHECK (tipo IN ('papel', 'sql', 'python')),
  disciplina_id    INTEGER REFERENCES disciplinas(id) ON DELETE CASCADE,
  trilha_id        INTEGER REFERENCES trilhas(id) ON DELETE CASCADE,
  prova_id         INTEGER REFERENCES provas(id) ON DELETE SET NULL,
  numero           TEXT NOT NULL DEFAULT '',      -- o número dela na prova
  origem           TEXT NOT NULL DEFAULT '',      -- de onde veio, quando não é de prova
  titulo           TEXT NOT NULL,
  enunciado        TEXT NOT NULL DEFAULT '',
  imagem           TEXT NOT NULL DEFAULT '',      -- recorte da prova, na pasta dados/questoes
  figura           TEXT NOT NULL DEFAULT '',
  resposta         TEXT NOT NULL DEFAULT '',      -- só o resultado
  resolucao        TEXT NOT NULL DEFAULT '',      -- o passo a passo
  imagem_resolucao TEXT NOT NULL DEFAULT '',      -- recorte do gabarito
  aviso            TEXT NOT NULL DEFAULT '',      -- erro encontrado na prova ou no gabarito
  dicas            TEXT NOT NULL DEFAULT '',      -- uma por linha, da mais leve para a mais forte
  pratica          TEXT NOT NULL DEFAULT '',      -- só SQL e Python: começo, solução e testes, em JSON
  nivel            INTEGER CHECK (nivel BETWEEN 1 AND 3),
  conferida        INTEGER NOT NULL DEFAULT 1 CHECK (conferida IN (0, 1)),  -- 0 = você ainda não conferiu
  igual_a          INTEGER REFERENCES questoes(id) ON DELETE SET NULL,      -- repetição de outra
  CHECK ((trilha_id IS NULL) <> (disciplina_id IS NULL))
);
CREATE INDEX questoes_por_prova ON questoes (prova_id);

-- Uma questão pode cobrar mais de um assunto
CREATE TABLE questao_conteudos (
  questao_id  INTEGER NOT NULL REFERENCES questoes(id) ON DELETE CASCADE,
  conteudo_id INTEGER NOT NULL REFERENCES conteudos(id) ON DELETE CASCADE,
  PRIMARY KEY (questao_id, conteudo_id)
);
CREATE INDEX questoes_por_conteudo ON questao_conteudos (conteudo_id);

CREATE TABLE tentativas (
  id         INTEGER PRIMARY KEY,
  questao_id INTEGER NOT NULL REFERENCES questoes(id) ON DELETE CASCADE,
  quando     TEXT NOT NULL,
  resultado  TEXT NOT NULL CHECK (resultado IN ('acertou', 'parte', 'errou')),
  erro       TEXT NOT NULL DEFAULT '',            -- onde foi o erro, nas suas palavras
  minutos    INTEGER CHECK (minutos BETWEEN 0 AND 960),
  resposta   TEXT NOT NULL DEFAULT ''             -- o código que você escreveu
);
CREATE INDEX tentativas_por_questao ON tentativas (questao_id);

-- O conteúdo que vem antes deste. Exemplo: antes de Bernoulli vem Linear de 1ª ordem.
ALTER TABLE conteudos ADD COLUMN antes_id INTEGER REFERENCES conteudos(id) ON DELETE SET NULL;

-- As tarefas criadas juntas em "Montar a semana" têm o mesmo lote. É ele que permite desfazer todas.
ALTER TABLE tarefas ADD COLUMN lote TEXT;
