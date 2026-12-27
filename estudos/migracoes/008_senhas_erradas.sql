-- Migração 008: as tentativas erradas de entrar, para barrar quem fica chutando a senha.
-- Só vale quando o site está na internet. As linhas somem depois de um dia (veja senha.py).
CREATE TABLE senhas_erradas (
    quando TEXT NOT NULL,
    de     TEXT NOT NULL   -- o endereço de rede de quem tentou
);
