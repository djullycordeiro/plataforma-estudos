---
de: SQL
assunto: LEFT JOIN
resumo: Como juntar tabelas sem perder quem não tem par, e como achar justamente quem não tem.
conferida: 2026-12-26
---

## O problema: o INNER JOIN esconde gente {#problema}

O pedido é “mostre todos os clientes e os pedidos deles”. Com o [INNER JOIN](sql/inner-join), Diego, Gabi e Hugo somem, porque nunca compraram. Mas o enunciado disse **todos**.

O `LEFT JOIN` resolve: ele mantém todas as linhas da tabela da esquerda, com ou sem par.

```sql mostra
SELECT c.nome, p.id AS pedido
  FROM clientes c
  LEFT JOIN pedidos p
    ON p.cliente_id = c.id
 WHERE c.id >= 3;
```

Onde não há par, as colunas da direita vêm com [NULL](sql/null), que quer dizer “sem informação”.

![Ana liga em dois pedidos e Bruno em um. Diego não liga em nenhum e recebe NULL.](juncao-esquerda.svg "A tabela da esquerda fica inteira. Quem não acha par recebe NULL no lugar das colunas da direita.")

## Qual é a esquerda {#esquerda}

Esquerda é a tabela que vem **antes** da palavra LEFT JOIN, a do FROM. Escolha para esse lugar a tabela de quem **não pode sumir**.

Uma forma de lembrar: “todos os **clientes**, com ou sem pedido” começa por `FROM clientes`. Já “todos os **setores**, com ou sem gente” começa por `FROM setores`.

Existe também o `RIGHT JOIN`, que mantém a tabela da direita. Ele não faz falta: trocar as tabelas de lugar e usar LEFT dá no mesmo, e é mais fácil de ler.

::: comando LEFT JOIN … ON … {#left-join}
```sql
SELECT colunas
  FROM principal
  LEFT JOIN outra
    ON outra.principal_id
       = principal.id;
```
representa: Cola os pares, como o JOIN, e ainda devolve as linhas da principal que ficaram sem par.
letras:
- `principal` | A tabela que aparece inteira na resposta.
- `outra` | A tabela que completa a informação. Onde não há par, todas as colunas dela vêm NULL.
- `ON` | A condição que diz quem é par de quem.
usar: Quando o pedido fala em “todos”, “com ou sem”, “mesmo quem nunca”. E também para achar quem **não** tem par.
condicoes: Condição sobre a tabela da direita vai no ON, e não no WHERE, se quem não tem par precisa continuar na resposta.
reconhecer: Pergunte: “se alguém não tiver nenhum, ele deve aparecer?”. Se sim, é LEFT JOIN.
relacoes: Depende de entender [NULL](sql/null). Combinado com [GROUP BY](sql/group-by), mostra quem tem zero.
:::

## Achar quem não tem par {#sem-par}

O NULL que aparece à direita é uma pista útil. Só quem não achou par fica com `p.id` vazio, porque um pedido de verdade sempre tem id. Então basta filtrar:

```sql mostra
SELECT s.nome
  FROM setores s
  LEFT JOIN funcionarios f
    ON f.setor_id = s.id
 WHERE f.id IS NULL;
```

Leia em dois tempos. Primeiro, todos os setores, com as pessoas de cada um, e o setor Site com NULL. Depois, fica só quem está com NULL: o setor sem ninguém.

Use para o teste uma coluna que **nunca** é vazia na tabela da direita. A chave primária é a escolha segura. Se você testasse `f.chefe_id IS NULL`, pegaria também a Rita, que existe e não tem chefe.

## ON ou WHERE: a armadilha {#on-ou-where}

O pedido: “todos os clientes e os pedidos **em aberto** de cada um”. A primeira tentativa costuma ser esta:

```sql mostra
SELECT c.nome, p.id AS pedido
  FROM clientes c
  LEFT JOIN pedidos p
    ON p.cliente_id = c.id
 WHERE p.situacao = 'aberto';
```

Saíram só 3 clientes, e eram para sair os 8. Por quê? O WHERE roda **depois** da junção. Na linha do Diego, `p.situacao` é NULL, e `NULL = 'aberto'` não é verdadeiro. A linha dele foi montada e logo depois jogada fora. O LEFT virou INNER sem avisar.

A condição precisa participar da **escolha do par**, e isso é no ON:

```sql mostra
SELECT c.nome, p.id AS pedido
  FROM clientes c
  LEFT JOIN pedidos p
    ON p.cliente_id = c.id
   AND p.situacao = 'aberto';
```

Agora a pergunta feita para cada cliente é “existe um pedido seu **e** em aberto?”. Se não existe, ele fica, com NULL.

**Regra:** no LEFT JOIN, condição sobre a tabela da **direita** vai no ON. Condição sobre a tabela da **esquerda**, como `c.cidade = 'Natal'`, vai no WHERE.

::: confira
Com LEFT JOIN de `clientes` para `pedidos`, quantas linhas saem no total? São 8 clientes e 12 pedidos. Os clientes 4, 7 e 8 nunca compraram.
resposta:
15. Os 12 pedidos dão 12 linhas, uma por par. E os 3 clientes sem pedido dão mais uma linha cada um, com NULL.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O caminho |
| todos os clientes, com ou sem pedido | LEFT JOIN a partir de clientes |
| clientes que nunca compraram | LEFT JOIN e `WHERE p.id IS NULL` |
| quem não tem aparece com 0 | LEFT JOIN, e `COALESCE` ou `COUNT(p.id)` |
| os clientes que compraram | JOIN comum |

## Exemplos resolvidos {#exemplos}

::: exemplo Todo mundo e o setor
Mostre o nome de todos os funcionários e o nome do setor de cada um. Quem não tem setor também aparece.

resolucao:
1. **Quem não pode sumir:** os funcionários. Então `FROM funcionarios`.
2. **O que completa:** o nome do setor, por `setor_id`.
3. “Quem não tem setor também aparece” confirma o LEFT.

```sql mostra
SELECT f.nome AS pessoa,
       s.nome AS setor
  FROM funcionarios f
  LEFT JOIN setores s
    ON s.id = f.setor_id;
```

Saíram 9 linhas, uma por funcionário. Zeca está lá, com o setor vazio.
:::

::: exemplo Produtos parados em pedidos em aberto
Mostre o nome dos produtos que não estão em nenhum pedido em aberto.

resolucao:
1. É um pedido de “quem não tem par”: LEFT JOIN a partir de `produtos`, e depois `IS NULL`.
2. O par de um produto é um item de pedido em aberto. A situação está em `pedidos`, então a parte da direita precisa de duas tabelas já juntas. Uma [subconsulta](sql/subconsulta) no lugar da tabela resolve: ela devolve os produtos que estão em pedidos em aberto.
3. O filtro final fica com quem não achou par.

```sql mostra
SELECT pr.nome
  FROM produtos pr
  LEFT JOIN (
       SELECT i.produto_id
         FROM itens i
         JOIN pedidos p
           ON p.id = i.pedido_id
        WHERE p.situacao = 'aberto'
       ) ab
    ON ab.produto_id = pr.id
 WHERE ab.produto_id IS NULL;
```

Os pedidos em aberto têm Caderno, Agenda, Caneta azul e Bloco de notas. Sobram os outros 6.
:::

## Resumo {#resumo}

- LEFT JOIN mantém a tabela do FROM inteira. Sem par, a direita vem NULL.
- Ponha no FROM quem não pode sumir.
- “Quem nunca” é LEFT JOIN e `WHERE chave_da_direita IS NULL`.
- Condição sobre a direita vai no ON. No WHERE, ela transforma o LEFT em INNER.

## Fontes {#fontes}

- Silberschatz, Korth e Sudarshan, *Database System Concepts*, 7. ed., McGraw-Hill, 2019, seção 4.1, Join Expressions. [Índice oficial](https://www.db-book.com/toc-dir/toc.pdf)
- Documentação do PostgreSQL, seção 7.2.1.1, Joined Tables, com a diferença entre a condição no ON e no WHERE. [Ler](https://www.postgresql.org/docs/current/queries-table-expressions.html#QUERIES-JOIN)
- Universidade Harvard, CS50's Introduction to Databases with SQL, notas da aula 1, parte JOIN. [Ler](https://cs50.harvard.edu/sql/notes/1/)
- SQLBolt, lição 7, OUTER JOINs, com exercícios na página. [Abrir](https://sqlbolt.com/lesson/select_queries_with_outer_joins)
