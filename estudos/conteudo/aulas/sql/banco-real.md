---
de: SQL
assunto: Banco real
resumo: Como entrar em um banco que você não conhece, descobrir o que há nele e não confiar no primeiro número.
conferida: 2026-12-26
---

## O problema: ninguém explicou as tabelas {#problema}

Nos exercícios, as tabelas estão na tela, com todas as linhas. Fora daqui, você recebe um banco com dezenas de tabelas, milhões de linhas e nomes como `tb_mov_2`. E uma pergunta: “quanto vendemos por mês?”.

A tentação é procurar uma tabela com cara de venda e somar uma coluna com cara de valor. Sai um número. Ele pode estar errado por dez motivos, e nada na tela avisa.

Quem trabalha com dados gasta os primeiros minutos **conhecendo** o banco. São cinco passos, sempre os mesmos. Vamos fazer com o banco de treino, como se fosse a primeira vez.

## Passo 1: que tabelas existem? {#tabelas}

O próprio banco guarda uma lista das tabelas. No SQLite, ela também é uma tabela:

```sql mostra
SELECT name
  FROM sqlite_master
 WHERE type = 'table';
```

A coluna `sql` dessa mesma tabela traz o `CREATE TABLE` de cada uma, com os tipos e as [chaves](sql/chaves). Leia primeiro as chaves: elas dizem o que se liga a quê. No PostgreSQL, as listas são `information_schema.tables` e `information_schema.columns`.

## Passo 2: uma linha é o quê? {#linha}

Esta é a pergunta mais importante, e a mais esquecida. Olhe algumas linhas da tabela `itens`:

```sql mostra
SELECT *
  FROM itens
 LIMIT 4;
```

Uma linha é um pedido? O pedido 1 aparece duas vezes, então não. Confirme contando:

```sql mostra
SELECT COUNT(*) AS linhas,
       COUNT(DISTINCT pedido_id)
         AS pedidos
  FROM itens;
```

São 20 linhas para 12 pedidos. Uma linha é **um produto dentro de um pedido**. Isso muda tudo o que vem depois: contar linhas daqui não conta pedidos.

::: conceito O grão da tabela {#grao}
```sql
SELECT COUNT(*),
       COUNT(DISTINCT coluna)
  FROM tabela;
```
representa: O grão é o que uma linha significa: um cliente, um pedido, um produto em um pedido, um dia de uma loja.
letras:
- `COUNT(*)` | Quantas linhas há.
- `COUNT(DISTINCT coluna)` | Quantos valores diferentes a coluna tem.
- números iguais | A coluna identifica a linha: o grão é ela.
- números diferentes | A coluna se repete: o grão é mais fino.
usar: Antes de qualquer soma, contagem ou média em uma tabela que você não criou.
condicoes: `COUNT(DISTINCT …)` pula os vazios. Veja também quantos NULL a coluna tem.
reconhecer: O enunciado mostra uma tabela sem dizer o que é cada linha, ou o número saiu maior do que devia.
relacoes: É o que explica a [soma inflada](sql/group-by#inflar) depois de um JOIN.
:::

## Passo 3: o que há em cada coluna? {#colunas}

Os nomes das colunas mentem mais do que os dados. Três perguntas rápidas:

**Que valores existem?** Em uma coluna de categorias, liste e conte:

```sql mostra
SELECT situacao, COUNT(*) AS n
  FROM pedidos
 GROUP BY situacao;
```

Aqui surgem as decisões que o enunciado não tomou: “vendas” inclui os pedidos abertos? E os cancelados? Em um banco de verdade, também é aqui que você descobre `entregue`, `Entregue` e `ENTREGUE` como três coisas diferentes.

**De quando a quando?** O menor e o maior valor mostram o período e os absurdos, como uma data no ano 2062:

```sql mostra
SELECT MIN(dia) AS primeiro,
       MAX(dia) AS ultimo
  FROM pedidos;
```

**O que falta?** A diferença entre as duas contagens é o número de [vazios](sql/null#resumos):

```sql mostra
SELECT COUNT(*) AS clientes,
       COUNT(cidade) AS com_cidade
  FROM clientes;
```

## Passo 4: o que o JOIN faz com as linhas? {#juncao}

Conte antes e depois. Os pedidos são 12. Juntando com os itens:

```sql mostra
SELECT COUNT(*) AS linhas
  FROM pedidos p
  JOIN itens i
    ON i.pedido_id = p.id;
```

Três resultados são possíveis, e cada um conta uma história:

| Depois do JOIN há | O que aconteceu |
| o mesmo número de linhas | cada linha achou exatamente um par |
| mais linhas | há pares de sobra: o lado da esquerda se repetiu |
| menos linhas | alguém não tinha par e [sumiu](sql/left-join) |

Aqui foram de 12 para 20. O valor de um item pode ser somado sem medo, porque a linha é um item. Já um dado do **pedido**, como uma taxa de entrega, seria somado várias vezes.

## Passo 5: responda por partes e confira por outro caminho {#conferir}

Escreva a resposta em etapas com nome, usando [WITH](sql/subconsulta#tabela), e rode cada uma. Depois, chegue ao mesmo número de outro jeito: a soma das partes tem de dar o todo.

::: cuidado Duas colunas com o mesmo nome e sentidos diferentes
Há um `preco` em `produtos` e outro em `itens`. O primeiro é o preço **de hoje**. O segundo é o preço **pago** no dia da compra. Quanto foi vendido?

```sql mostra
SELECT ROUND(SUM(i.quantidade
        * i.preco), 2) AS pago,
       ROUND(SUM(i.quantidade
        * p.preco), 2) AS hoje
  FROM itens i
  JOIN produtos p
    ON p.id = i.produto_id;
```

As duas consultas rodam, e só a primeira responde à pergunta. Quando houver dúvida sobre o que uma coluna significa, pergunte a quem conhece o banco. É uma pergunta boa, e não uma fraqueza.
:::

::: confira
Você recebeu uma tabela `acessos`, com as colunas `usuario_id`, `pagina` e `dia`. O que rodaria para responder:

1. Uma pessoa pode aparecer mais de uma vez no mesmo dia?
2. Os dados cobrem o ano inteiro?
3. Há acessos de usuários que não existem na tabela `usuarios`?
resposta:
1. Compare `COUNT(*)` com a contagem de pares: `SELECT usuario_id, dia, COUNT(*) FROM acessos GROUP BY usuario_id, dia HAVING COUNT(*) > 1`. Se sair alguma linha, pode.
2. `SELECT MIN(dia), MAX(dia), COUNT(DISTINCT dia) FROM acessos`. Só o menor e o maior não mostram buracos no meio.
3. `LEFT JOIN usuarios` com `WHERE usuarios.id IS NULL`.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado pergunta | Descubra antes |
| quanto foi vendido | que situações contam como venda, e qual coluna é o preço pago |
| quantos pedidos | se a linha é um pedido ou um item |
| por mês | em que formato está a data, e como [cortar o mês](sql/expressoes#datas) |
| por setor, por cidade | o que fazer com quem não tem setor ou cidade |
| a média por cliente | se quem não comprou nada entra na conta com zero |

Se o enunciado não disser, escolha, e **escreva a escolha** em um comentário: `-- contei só os entregues`. Quem lê precisa saber.

## Exemplos resolvidos {#exemplos}

::: exemplo O valor médio de um pedido em cada cidade
Mostre cada cidade, quantos pedidos ela fez e o valor médio de um pedido.

resolucao:
1. **O grão da resposta:** uma linha por cidade. **O grão da conta:** a média é **de pedidos**, e não de itens.
2. **A armadilha:** juntar tudo e escrever `AVG(quantidade * preco)` tira a média dos itens. Natal daria 35,82, porque um pedido com três itens entraria como três valores pequenos.
3. **Por partes:** primeiro o total de cada pedido, com uma linha por pedido. Depois a média desses totais, por cidade.
4. **Os vazios:** Diego e Hugo não têm cidade, mas também não têm pedidos, então não aparece uma linha NULL.

```sql mostra
WITH totais AS (
  SELECT pedido_id,
        SUM(quantidade * preco)
          AS total
    FROM itens
   GROUP BY pedido_id
)
SELECT c.cidade,
       COUNT(*) AS pedidos,
       ROUND(AVG(t.total), 2)
         AS media
  FROM totais t
  JOIN pedidos p
    ON p.id = t.pedido_id
  JOIN clientes c
    ON c.id = p.cliente_id
 GROUP BY c.cidade
 ORDER BY media DESC;
```

**Conferência:** 1 + 3 + 2 + 6 são 12 pedidos, todos os que existem. Ninguém sumiu nem se repetiu.
:::

::: exemplo Dois relatórios, dois números
Um relatório diz que Ana fez 7 pedidos. Outro diz 4. Qual está certo, e por que o outro errou?

```sql
SELECT COUNT(*)
  FROM pedidos p
  JOIN itens i
    ON i.pedido_id = p.id
 WHERE p.cliente_id = 1;
```

resolucao:
1. **Olhe o grão.** Depois do JOIN, cada linha é um item. A consulta contou os itens que Ana pediu.
2. **Confirme com as duas contagens lado a lado.**

```sql mostra
SELECT COUNT(*) AS linhas,
       COUNT(DISTINCT p.id)
         AS pedidos
  FROM pedidos p
  JOIN itens i
    ON i.pedido_id = p.id
 WHERE p.cliente_id = 1;
```

3. **A correção mais simples** é tirar o JOIN: a tabela `pedidos` sozinha já responde. Se o JOIN for necessário por outro motivo, conte com `DISTINCT`.

O relatório errado não tinha nenhum erro de SQL. Ele respondeu direito a outra pergunta.
:::

## Resumo {#resumo}

- Antes de responder, conheça: tabelas, grão, valores, período e vazios.
- O grão é o que uma linha significa. Compare `COUNT(*)` com `COUNT(DISTINCT …)`.
- Conte as linhas antes e depois de cada JOIN.
- Nome igual não quer dizer sentido igual.
- Responda por partes, e confira se a soma das partes dá o todo.
- Escreva as escolhas que o enunciado não fez.

## Fontes {#fontes}

- Kaggle Learn, Intro to SQL, lição Getting Started With SQL and BigQuery, que começa por conhecer as tabelas. A Kaggle avisa que não atualiza mais este curso. [Ler](https://www.kaggle.com/code/dansbecker/getting-started-with-sql-and-bigquery)
- Documentação do SQLite, The Schema Table. [Ler](https://www.sqlite.org/schematab.html)
- Documentação do PostgreSQL, as listas de tabelas, [aqui](https://www.postgresql.org/docs/current/infoschema-tables.html), e de colunas, [aqui](https://www.postgresql.org/docs/current/infoschema-columns.html), do information_schema
- Universidade Harvard, CS50's Introduction to Databases with SQL, notas da aula 1, sobre as relações entre as tabelas. [Ler](https://cs50.harvard.edu/sql/notes/1/)
