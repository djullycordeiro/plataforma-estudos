---
de: SQL
assunto: Mudar tabelas
resumo: Como mudar a estrutura de uma tabela que já tem dados, e o que se perde em cada comando que apaga.
conferida: 2026-12-26
---

## O problema: a tabela está em uso e a necessidade mudou {#problema}

A papelaria começou a mandar mensagens e precisa do telefone dos clientes. A tabela existe, tem oito pessoas, e outras tabelas apontam para ela. Apagar e criar de novo jogaria tudo fora.

É preciso mudar a **estrutura** e manter as **linhas**. Repare na diferença entre as duas coisas:

| Parte | O que é | Quem muda |
| estrutura | o nome da tabela, as colunas, os tipos, as regras | `CREATE`, `ALTER`, `DROP` |
| linhas | os dados guardados | `INSERT`, `UPDATE`, `DELETE` |

O comando para mudar a estrutura sem perder as linhas é o `ALTER TABLE`, “altere a tabela”.

## Acrescentar uma coluna {#acrescentar}

```sql mostra
ALTER TABLE pedidos
  ADD COLUMN observacao TEXT;

SELECT id, situacao, observacao
  FROM pedidos
 WHERE id <= 3;
```

O que pôr na coluna nova das linhas antigas? O banco não sabe, então põe **NULL**. Faz sentido: ninguém informou.

E se a coluna for obrigatória? Todos os funcionários precisam ter um turno:

```sql erro
ALTER TABLE funcionarios
  ADD COLUMN turno TEXT NOT NULL;
```

O banco recusou com razão. No instante em que a coluna nascesse, as nove linhas que já existem quebrariam a regra. Você precisa dizer que valor elas recebem, com `DEFAULT`:

```sql mostra
ALTER TABLE funcionarios
  ADD COLUMN turno TEXT NOT NULL
  DEFAULT 'manhã';

SELECT nome, turno
  FROM funcionarios
 WHERE id <= 3;
```

Esse valor também vale para as próximas linhas que não informarem o turno. Escolha um que seja **verdade** para as linhas antigas. Se não houver um valor honesto, deixe a coluna aceitar NULL: “não sei” é melhor do que uma mentira preenchida.

::: comando ALTER TABLE {#alter-table}
```sql
ALTER TABLE t
  ADD COLUMN c TIPO;
ALTER TABLE t
  RENAME COLUMN a TO b;
ALTER TABLE t
  RENAME TO novo;
ALTER TABLE t
  DROP COLUMN c;
```
representa: Muda a estrutura de uma tabela que já existe, sem recriar.
letras:
- `ADD COLUMN c TIPO` | Acrescenta uma coluna no fim. Aceita as mesmas restrições do CREATE TABLE, com alguns limites.
- `RENAME COLUMN a TO b` | Troca o nome da coluna. Os dados não mudam.
- `RENAME TO novo` | Troca o nome da tabela.
- `DROP COLUMN c` | Apaga a coluna **e tudo o que havia nela**.
usar: Quando surge uma informação nova sobre algo que a tabela já guarda.
condicoes: Uma coluna obrigatória em tabela com linhas precisa de um `DEFAULT` que não seja NULL.
reconhecer: “Acrescente a coluna”, “a tabela agora precisa guardar”, “renomeie”.
relacoes: Depois de criar a coluna, é um [UPDATE](sql/mudar-linhas#update) que preenche as linhas antigas.
:::

## Coluna nova ou tabela nova? {#coluna-ou-tabela}

Pergunte: **quantos valores cada linha pode ter?**

- Um telefone por cliente: coluna `telefone` em `clientes`.
- Vários telefones por cliente: uma tabela `telefones`, com uma linha para cada número e uma [chave](sql/chaves) para o cliente.

Se você se pegar criando `telefone1`, `telefone2` e `telefone3`, pare: é uma tabela disfarçada. Procurar um número exigiria olhar três colunas, e o quarto telefone exigiria mudar a estrutura de novo.

## Renomear quebra quem usa o nome antigo {#renomear}

```sql erro
ALTER TABLE clientes
  RENAME COLUMN desde TO cadastro;

SELECT nome, desde
  FROM clientes;
```

Os dados estão lá, mas toda consulta, relatório ou programa que dizia `desde` parou de funcionar. Em um sistema em uso, quem renomeia uma coluna precisa mudar o código junto. Muitas equipes preferem acrescentar a coluna nova, migrar aos poucos e apagar a antiga no fim.

## Os três jeitos de apagar {#apagar}

Eles parecem próximos e destroem coisas diferentes:

| Comando | As linhas | A estrutura |
| `DELETE FROM t` | somem | fica: a tabela continua lá, vazia |
| `ALTER TABLE t DROP COLUMN c` | ficam, sem os valores de `c` | perde a coluna |
| `DROP TABLE t` | somem | some: o nome, as colunas, as regras |

```sql erro
DROP TABLE itens;

SELECT * FROM itens;
```

A mensagem muda de “nenhuma linha” para “não existe essa tabela”. Depois de confirmado, um `DROP TABLE` não tem volta: só uma cópia de segurança traz os dados.

E se outra tabela aponta para a que você quer apagar? O banco protege, como protegeu as linhas:

```sql erro
DROP TABLE clientes;
```

`DROP TABLE IF EXISTS nome` não reclama se a tabela não existir. É útil em um arquivo que recria tudo do zero, e perigoso em um banco com dados de verdade.

::: cuidado O que o ALTER TABLE do SQLite não faz
Ele não muda o tipo de uma coluna nem acrescenta uma regra a uma coluna que já existe. O caminho é criar uma tabela nova do jeito certo, copiar as linhas, apagar a antiga e dar o nome dela à nova. O PostgreSQL faz muito disso direto, com `ALTER COLUMN` e `ADD CONSTRAINT`.
:::

## Migração: a mudança escrita em um arquivo {#migracao}

Você muda o banco do seu computador. Como o banco do servidor, e o dos colegas, ficam iguais? Digitar de novo em cada um é pedir para esquecer algo.

A solução é escrever cada mudança em um arquivo numerado, uma **migração**: `001_inicio.sql`, `002_telefone.sql`. O programa guarda no banco o número da última que aplicou e, ao abrir, aplica as que faltam, na ordem. Um arquivo que já foi aplicado nunca é editado: para corrigir, cria-se o próximo.

Este site funciona assim. Os arquivos estão na pasta `estudos/migracoes`, e quem os aplica é a função que abre o banco, em `banco.py`. Vale abrir e ler: são os comandos desta aula, em uso.

::: confira
O que você escreveria em cada caso?

1. Guardar o aniversário dos clientes, que muitos não vão informar.
2. Marcar quais produtos estão à venda. Todos os atuais estão.
3. Esvaziar a tabela de itens para um teste, mantendo a tabela.
resposta:
1. `ALTER TABLE clientes ADD COLUMN aniversario TEXT`. Sem `NOT NULL`: as linhas antigas ficam com NULL.
2. `ALTER TABLE produtos ADD COLUMN a_venda INTEGER NOT NULL DEFAULT 1`. O `DEFAULT` é verdade para todas as linhas antigas.
3. `DELETE FROM itens`, sem WHERE, de propósito. `DROP TABLE` apagaria a estrutura também.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | Comando |
| acrescente à tabela uma coluna | `ALTER TABLE … ADD COLUMN` |
| obrigatória, e já existem linhas | junto, `NOT NULL DEFAULT valor` |
| as linhas que já existem devem ficar com X | `DEFAULT X`, ou um UPDATE depois |
| remova a coluna | `ALTER TABLE … DROP COLUMN` |
| apague a tabela | `DROP TABLE` |
| apague os dados, mas mantenha a tabela | `DELETE FROM`, sem WHERE |

## Exemplos resolvidos {#exemplos}

::: exemplo De texto repetido para uma tabela própria
A categoria está escrita em cada produto. Se alguém digitar “escritta” uma vez, nasce uma categoria fantasma. Passe as categorias para uma tabela, sem perder a informação.

resolucao:
1. **Crie a tabela** `categorias`, com nome obrigatório e sem repetição.
2. **Preencha** com o que já existe. `SELECT DISTINCT` dá cada nome uma vez, e o `INSERT … SELECT` guarda.
3. **Acrescente a coluna** `categoria_id` em `produtos`. As linhas antigas nascem com NULL.
4. **Preencha a coluna:** para cada produto, uma [subconsulta](sql/subconsulta#correlacionada) busca o número da categoria com aquele nome.
5. **Só então apague** a coluna antiga. Antes disso, confira que não sobrou nenhum NULL.

```sql mostra
CREATE TABLE categorias (
  id   INTEGER PRIMARY KEY,
  nome TEXT NOT NULL UNIQUE
);
INSERT INTO categorias (nome)
SELECT DISTINCT categoria
  FROM produtos
 ORDER BY categoria;

ALTER TABLE produtos
  ADD COLUMN categoria_id
  INTEGER
  REFERENCES categorias(id);
UPDATE produtos
   SET categoria_id = (
     SELECT c.id
       FROM categorias c
      WHERE c.nome =
            produtos.categoria);
ALTER TABLE produtos
  DROP COLUMN categoria;

SELECT p.nome,
       p.categoria_id AS num,
       c.nome AS categoria
  FROM produtos p
  JOIN categorias c
    ON c.id = p.categoria_id
 WHERE p.id <= 4;
```

A ordem dos passos é o que importa: cria, copia, confere e, por último, apaga.
:::

::: exemplo O que se perde?
Um colega propõe três comandos para “tirar os telefones do sistema”. O que cada um destrói?

1. `UPDATE clientes SET telefone = NULL`
2. `ALTER TABLE clientes DROP COLUMN telefone`
3. `DROP TABLE clientes`

resolucao:
1. **Só os valores.** A coluna continua, vazia. Programas que leem `telefone` seguem funcionando e recebem NULL. É o mais suave.
2. **Os valores e a coluna.** Clientes, nomes e cidades ficam. Consultas que citam `telefone` passam a dar erro.
3. **Tudo:** os clientes também. E o banco recusaria, porque `pedidos` aponta para eles. Se as chaves não estivessem ligadas, ele obedeceria, e os pedidos ficariam sem dono.

O pedido era sobre telefones, então 1 ou 2. Nenhum dos três tem volta depois de confirmado: antes, faça uma cópia.
:::

## Resumo {#resumo}

- `ALTER TABLE` muda a estrutura e mantém as linhas.
- Coluna nova nasce com NULL, ou com o `DEFAULT`, se houver.
- Coluna obrigatória em tabela com linhas precisa de `DEFAULT`, porque as linhas antigas também obedecem à regra.
- `DELETE` apaga linhas, `DROP COLUMN` apaga uma coluna, `DROP TABLE` apaga tudo.
- Várias colunas numeradas para a mesma coisa pedem uma tabela nova.
- Cada mudança de estrutura vai em um arquivo de migração, na ordem.

## Fontes {#fontes}

- Documentação do PostgreSQL, seção 5.8, Modifying Tables. [Ler](https://www.postgresql.org/docs/current/ddl-alter.html)
- Documentação do PostgreSQL, DROP TABLE. [Ler](https://www.postgresql.org/docs/current/sql-droptable.html)
- Documentação do SQLite, ALTER TABLE, sobre o que ele aceita e o procedimento para as outras mudanças. [Ler](https://www.sqlite.org/lang_altertable.html)
- Documentação do SQLite, DROP TABLE. [Ler](https://www.sqlite.org/lang_droptable.html)
- Universidade Harvard, CS50's Introduction to Databases with SQL, notas da aula 2, parte Altering Tables. [Ler](https://cs50.harvard.edu/sql/notes/2/)
