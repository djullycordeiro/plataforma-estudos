-- Cada conteúdo pode ter uma aula na Biblioteca.
-- "aula" diz qual é o arquivo: sql/select é estudos/conteudo/aulas/sql/select.md. Vazio é "ainda sem aula".
-- "lida_em" é o dia em que você marcou "Terminei de ler".
-- (A tabela "aulas", da versão 1, é outra coisa: são os horários das aulas da faculdade.)
ALTER TABLE conteudos ADD COLUMN aula TEXT NOT NULL DEFAULT '';
ALTER TABLE conteudos ADD COLUMN lida_em TEXT;
