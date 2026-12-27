-- Migração 003: o tipo do erro, o código que ainda está em teste e a troca de assunto na semana.

-- O que aconteceu quando você errou, escolhido com um toque. Vazio = você não disse.
ALTER TABLE tentativas ADD COLUMN tipo_erro TEXT NOT NULL DEFAULT ''
  CHECK (tipo_erro IN ('', 'conteudo', 'conta', 'leitura', 'tempo'));

-- O último código que rodou e ainda não passou. Testar não é errar: isto não entra em nenhuma conta.
CREATE TABLE rascunhos (
  questao_id INTEGER PRIMARY KEY REFERENCES questoes(id) ON DELETE CASCADE,
  codigo     TEXT NOT NULL,
  quando     TEXT NOT NULL
);

-- Até a versão anterior, rodar um código pela metade virava "errei". Esses testes viram rascunho,
-- com o código guardado. Os que têm anotação sua continuam como erro.
INSERT INTO rascunhos (questao_id, codigo, quando)
  SELECT t.questao_id, t.resposta, t.quando
    FROM tentativas t JOIN questoes q ON q.id = t.questao_id
   WHERE q.tipo <> 'papel' AND t.resultado = 'errou' AND t.erro = ''
     AND t.id = (SELECT MAX(u.id) FROM tentativas u WHERE u.questao_id = t.questao_id);
DELETE FROM tentativas
 WHERE resultado = 'errou' AND erro = ''
   AND questao_id IN (SELECT id FROM questoes WHERE tipo <> 'papel');

-- O histórico passa a guardar também a troca de assunto. O SQLite não muda um CHECK que já
-- existe, então a tabela é refeita com os mesmos dados.
CREATE TABLE historico_novo (
  id        INTEGER PRIMARY KEY,
  quando    TEXT NOT NULL,
  tarefa_id INTEGER NOT NULL REFERENCES tarefas(id) ON DELETE CASCADE,
  acao      TEXT NOT NULL CHECK (acao IN ('reduzir', 'manter', 'adiar', 'cortar', 'trocar')),
  antes     TEXT NOT NULL,
  desfeito  INTEGER NOT NULL DEFAULT 0 CHECK (desfeito IN (0, 1))
);
INSERT INTO historico_novo SELECT id, quando, tarefa_id, acao, antes, desfeito FROM historico;
DROP TABLE historico;
ALTER TABLE historico_novo RENAME TO historico;
