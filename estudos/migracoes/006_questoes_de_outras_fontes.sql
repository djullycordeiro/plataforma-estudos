-- Migração 006: as questões da MFP, do Codeforces e do LeetCode, e o resultado dos envios feitos lá.

-- De onde a questão veio. Vazio = criada para este site, de prova antiga ou digitada por você.
ALTER TABLE questoes ADD COLUMN fonte TEXT NOT NULL DEFAULT ''
  CHECK (fonte IN ('', 'mfp', 'codeforces', 'leetcode'));
ALTER TABLE questoes ADD COLUMN edicao     TEXT NOT NULL DEFAULT '';  -- só na MFP: "2026, 1ª fase"
ALTER TABLE questoes ADD COLUMN link       TEXT NOT NULL DEFAULT '';  -- o enunciado original
ALTER TABLE questoes ADD COLUMN enviar     TEXT NOT NULL DEFAULT '';  -- a página de enviar a resposta
ALTER TABLE questoes ADD COLUMN resolveram INTEGER;                   -- só na MFP: quantas pessoas resolveram
ALTER TABLE questoes ADD COLUMN nota       INTEGER;                   -- só no Codeforces: a dificuldade que ele dá
-- Você tirou da lista. A questão e as tentativas continuam guardadas, e dá para trazer de volta.
ALTER TABLE questoes ADD COLUMN tirada INTEGER NOT NULL DEFAULT 0 CHECK (tirada IN (0, 1));

-- Onde a resposta foi julgada. Vazio = aqui no site ou no papel.
ALTER TABLE tentativas ADD COLUMN onde TEXT NOT NULL DEFAULT '' CHECK (onde IN ('', 'codeforces', 'leetcode'));
ALTER TABLE tentativas ADD COLUMN envio     INTEGER;                     -- o número do envio no Codeforces
ALTER TABLE tentativas ADD COLUMN recusados INTEGER NOT NULL DEFAULT 0;  -- quantos envios não passaram naquele dia
ALTER TABLE tentativas ADD COLUMN veredito  TEXT NOT NULL DEFAULT '';    -- "resposta errada no teste 3"
