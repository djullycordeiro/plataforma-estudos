-- Migração 005: os cursos complementares que você salvou, está fazendo ou já concluiu.
-- As recomendações não ficam aqui: elas são iguais para todo mundo e estão em conteudo/cursos/cursos.json.
CREATE TABLE cursos (
  id         INTEGER PRIMARY KEY,
  codigo     TEXT NOT NULL UNIQUE,          -- o mesmo do arquivo, ou "meu-1" quando foi você que acrescentou
  -- Nome, plataforma e link são copiados: se uma recomendação sair do arquivo, o seu registro continua inteiro.
  nome       TEXT NOT NULL,
  plataforma TEXT NOT NULL DEFAULT '',
  link       TEXT NOT NULL DEFAULT '',
  situacao   TEXT NOT NULL CHECK (situacao IN ('salvo', 'fazendo', 'concluido')),
  marcado_em TEXT NOT NULL                  -- o dia em que você escolheu esta situação
);
