-- Migração 007: a sessão de foco dividida em ciclos, com uma pausa entre eles.
-- A pausa não cria outra sessão nem soma tempo de estudo: é a mesma sessão, com o relógio parado.
ALTER TABLE sessoes ADD COLUMN alvo INTEGER;            -- o ciclo acaba quando "segundos" chega aqui. Vazio = na meta
ALTER TABLE sessoes ADD COLUMN ciclos INTEGER NOT NULL DEFAULT 0;       -- quantos ciclos já foram até o fim
ALTER TABLE sessoes ADD COLUMN pausa_ate TEXT;                          -- em pausa entre ciclos: quando ela acaba
ALTER TABLE sessoes ADD COLUMN pausa_longa INTEGER NOT NULL DEFAULT 0 CHECK (pausa_longa IN (0, 1));
