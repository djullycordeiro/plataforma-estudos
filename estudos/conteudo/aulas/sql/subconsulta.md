---
de: SQL
assunto: Subconsulta
resumo: Como usar a resposta de uma consulta dentro de outra, e como escolher o formato certo.
conferida: 2026-12-26
---

## O problema: uma pergunta que depende de outra {#problema}

“Quem ganha mais que a média da empresa?” Para responder, você precisa antes saber a média. São duas perguntas:

```sql mostra
SELECT ROUND(AVG(salario), 2)
       AS media
  FROM funcionarios;
```

Agora daria para copiar o número e escrever `WHERE salario > 3077.78`. Funciona hoje. Amanhã alguém recebe aumento, e a consulta passa a mentir.

A saída é pôr a primeira consulta **dentro** da segunda, entre parênteses. O banco calcula a de dentro e usa o resultado na de fora:

```sql mostra
SELECT nome, salario
  FROM funcionarios
 WHERE salario > (
       SELECT AVG(salario)
         FROM funcionarios);
```

Isso é uma **subconsulta**. E ela resolve um problema antigo: `WHERE salario > AVG(salario)` dá erro, porque o WHERE [olha uma linha por vez](sql/ordem-de-execucao). Dentro dos parênteses há uma consulta completa, com a sua própria ordem.

## Três formatos {#formatos}

O que decide onde a subconsulta cabe é o **formato da resposta** dela.

| Ela devolve | Onde usar | Exemplo |
| um valor só | no lugar de um número ou texto | `salario > (…)` |
| uma lista, com uma coluna | depois de IN | `id IN (…)` |
| uma tabela | no FROM, com um apelido | `FROM (…) t` |

::: comando ( SELECT … ) dentro de outra consulta {#subconsulta}
```sql
WHERE coluna > (SELECT …)
WHERE coluna IN (SELECT …)
FROM (SELECT …) apelido
```
representa: Calcula a consulta de dentro e usa a resposta dela como parte da consulta de fora.
letras:
- `> (SELECT …)` | A de dentro devolve um valor. Serve com qualquer comparação.
- `IN (SELECT …)` | A de dentro devolve uma lista. A linha fica se o valor estiver nela.
- `FROM (SELECT …) apelido` | A de dentro vira uma tabela temporária.
usar: Quando a condição depende de algo que também precisa ser calculado ou buscado.
condicoes: Com `>`, `=` e parecidos, a de dentro precisa devolver uma linha e uma coluna.
reconhecer: “Acima da média”, “o maior de cada”, “que está entre os que…”, “a média dos totais”.
relacoes: Muitas subconsultas com IN também podem ser escritas com [JOIN](sql/inner-join).
:::

## Um valor só {#valor}

Também dá para usar no SELECT. Quanto cada pessoa do setor 3 ganha acima ou abaixo da média?

```sql mostra
SELECT nome,
       ROUND(salario - (
         SELECT AVG(salario)
           FROM funcionarios), 2)
         AS diferenca
  FROM funcionarios
 WHERE setor_id = 3;
```

::: cuidado Quando a de dentro devolve mais de uma linha
`WHERE setor_id = (SELECT id FROM setores)` compara um número com quatro. O PostgreSQL responde com erro. O SQLite usa a primeira linha e segue em silêncio. Se pode vir mais de uma, use `IN`.
:::

## Uma lista: IN {#lista}

Quem são os clientes que já cancelaram algum pedido?

```sql mostra
SELECT nome
  FROM clientes
 WHERE id IN (
       SELECT cliente_id
         FROM pedidos
        WHERE situacao = 'cancelado');
```

Leia de dentro para fora. A de dentro devolve os números 1 e 5. A de fora vira `WHERE id IN (1, 5)`.

Com JOIN também sairia, mas uma pessoa com dois cancelamentos apareceria duas vezes. O IN só pergunta “está na lista?”, então cada cliente sai uma vez.

## Uma tabela no FROM {#tabela}

“Em média, quantas unidades tem um pedido?” Aqui há um resumo **de um resumo**: primeiro a soma por pedido, depois a média das somas. `AVG(SUM(…))` não existe, porque as duas contas são sobre conjuntos diferentes. Então, uma de cada vez:

```sql mostra
SELECT ROUND(AVG(unidades), 2)
       AS media
  FROM (
       SELECT pedido_id,
              SUM(quantidade)
                AS unidades
         FROM itens
        GROUP BY pedido_id
       ) por_pedido;
```

A de dentro devolve uma tabela com 12 linhas, uma por pedido. A de fora tira a média delas.

Quando a consulta cresce, dar nome antes deixa mais fácil de ler. É para isso que existe o `WITH`:

```sql mostra
WITH por_pedido AS (
  SELECT pedido_id,
         SUM(quantidade)
           AS unidades
    FROM itens
   GROUP BY pedido_id
)
SELECT ROUND(AVG(unidades), 2)
       AS media
  FROM por_pedido;
```

É a mesma consulta, na ordem em que a gente pensa: primeiro os totais, depois a média. Você vai ver o nome **CTE** para isso, de *common table expression*.

## Quando a de dentro depende da de fora {#correlacionada}

“Quem ganha mais que a média **do próprio setor**?” A média agora muda de pessoa para pessoa. A subconsulta precisa olhar para a linha de fora:

```sql mostra
SELECT f.nome, f.setor_id,
       f.salario
  FROM funcionarios f
 WHERE f.salario > (
       SELECT AVG(g.salario)
         FROM funcionarios g
        WHERE g.setor_id
              = f.setor_id);
```

Repare em `f.setor_id` dentro dos parênteses: `f` é a tabela de fora. É como um laço dentro de outro. Para cada pessoa `f`, o banco calcula a média dos colegas `g` do mesmo setor e compara.

Isso se chama **subconsulta correlacionada**. Ela é mais lenta em tabelas grandes, porque pode ser refeita para cada linha. Os apelidos `f` e `g` são obrigatórios aqui: as duas tabelas são a mesma, e sem eles não daria para saber de quem é cada coluna.

Zeca não apareceu. O setor dele é NULL, e `NULL = NULL` [não é verdadeiro](sql/null#comparar). A média dele sai vazia.

## Existe algum? EXISTS {#exists}

`EXISTS` só quer saber se a de dentro devolve pelo menos uma linha. É a forma mais segura de perguntar “quem nunca”:

```sql mostra
SELECT s.nome
  FROM setores s
 WHERE NOT EXISTS (
       SELECT 1
         FROM funcionarios f
        WHERE f.setor_id = s.id);
```

O `SELECT 1` é um costume: o que aparece ali não importa, só se há linha. Diferente do [NOT IN](sql/null#resumos), o NOT EXISTS não se atrapalha com NULL.

::: confira
Que formato tem a resposta de cada subconsulta, e onde ela caberia?

1. `SELECT MAX(preco) FROM produtos`
2. `SELECT produto_id FROM itens WHERE quantidade > 5`
3. `SELECT categoria, AVG(preco) FROM produtos GROUP BY categoria`
resposta:
1. Um valor só. Cabe depois de `=`, `>` e parecidos.
2. Uma lista. Cabe depois de `IN`.
3. Uma tabela com duas colunas. Cabe no `FROM`, com um apelido.
:::

## Como reconhecer na questão {#reconhecer}

Procure uma parte do enunciado que é, sozinha, outra pergunta:

| O enunciado diz | A pergunta escondida | O formato |
| acima da média | qual é a média? | um valor |
| o pedido mais recente | qual é a maior data? | um valor |
| clientes que compraram X | quem comprou X? | uma lista |
| o maior **de cada** grupo | qual é o maior deste grupo? | correlacionada |
| a média dos totais | qual é o total de cada um? | uma tabela |

Resolva primeiro a pergunta escondida, rode sozinha, veja o formato, e só depois ponha entre parênteses.

## Exemplos resolvidos {#exemplos}

::: exemplo O último pedido de cada cliente
Mostre o cliente_id, o id e o dia do pedido mais recente de cada cliente que já comprou.

resolucao:
1. **A pergunta escondida:** qual é a data mais recente **deste** cliente? A palavra “deste” avisa que é correlacionada.
2. **A de dentro:** `SELECT MAX(q.dia) FROM pedidos q WHERE q.cliente_id = p.cliente_id`.
3. **A de fora:** os pedidos em que o dia é igual a esse valor.

```sql mostra
SELECT p.cliente_id, p.id, p.dia
  FROM pedidos p
 WHERE p.dia = (
       SELECT MAX(q.dia)
         FROM pedidos q
        WHERE q.cliente_id
              = p.cliente_id)
 ORDER BY p.cliente_id;
```

Se um cliente tivesse dois pedidos no mesmo último dia, sairiam os dois. Em geral é o que se quer. Se não for, é preciso um desempate.
:::

::: exemplo Pedidos acima do valor médio
Mostre o número e o valor total dos pedidos cujo total passa da média dos totais.

resolucao:
1. **Primeiro, os totais por pedido.** Eles são usados duas vezes, para comparar e para tirar a média. Vale dar um nome com WITH.
2. **Depois, a média desses totais:** uma subconsulta de um valor só, sobre a tabela que acabou de ganhar nome.
3. **Por fim, a comparação** no WHERE. Aqui `total` já é uma coluna de verdade de `totais`, então não é um apelido cedo demais.

```sql mostra
WITH totais AS (
  SELECT pedido_id,
         SUM(quantidade * preco)
           AS total
    FROM itens
   GROUP BY pedido_id
)
SELECT pedido_id,
       ROUND(total, 2) AS total
  FROM totais
 WHERE total > (
       SELECT AVG(total)
         FROM totais);
```
:::

## Resumo {#resumo}

- Subconsulta é uma consulta entre parênteses dentro de outra.
- Um valor vai com `=` ou `>`. Uma lista vai com `IN`. Uma tabela vai no `FROM`.
- `WITH` dá nome a uma etapa e deixa a leitura na ordem do raciocínio.
- Se a de dentro usa uma coluna da de fora, é correlacionada, e é refeita a cada linha.
- Para “quem nunca”, prefira `NOT EXISTS` ou LEFT JOIN a `NOT IN`.

## Fontes {#fontes}

- Silberschatz, Korth e Sudarshan, *Database System Concepts*, 7. ed., McGraw-Hill, 2019, seção 3.8, Nested Subqueries. [Índice oficial](https://www.db-book.com/toc-dir/toc.pdf)
- Documentação do PostgreSQL, seção 9.25, Subquery Expressions. [Ler](https://www.postgresql.org/docs/current/functions-subquery.html)
- Documentação do PostgreSQL, seção 4.2.11, Scalar Subqueries, sobre a subconsulta que devolve mais de uma linha. [Ler](https://www.postgresql.org/docs/current/sql-expressions.html#SQL-SYNTAX-SCALAR-SUBQUERIES)
- Documentação do PostgreSQL, seção 7.8, WITH Queries. [Ler](https://www.postgresql.org/docs/current/queries-with.html)
- Documentação do SQLite, SQL Language Expressions, seções 11 e 12, sobre subconsultas e subconsultas correlacionadas. [Ler](https://www.sqlite.org/lang_expr.html#correlated_subqueries)
- Universidade Harvard, CS50's Introduction to Databases with SQL, notas da aula 1, partes Subqueries e IN. [Ler](https://cs50.harvard.edu/sql/notes/1/)
