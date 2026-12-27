---
de: SQL
assunto: WHERE
resumo: Como ficar só com as linhas que passam em uma condição, e como juntar várias condições sem errar.
conferida: 2026-12-26
---

## O problema: quase nunca você quer tudo {#problema}

O [SELECT](sql/select) escolhe colunas. Mas a tabela `pedidos` de uma loja de verdade pode ter um milhão de linhas, e você quer só as de hoje. Falta um jeito de escolher **linhas**. É o que o `WHERE` faz.

```sql mostra
SELECT nome, preco
  FROM produtos
 WHERE preco > 40;
```

## Como o banco pensa {#ideia}

Imagine o banco lendo a tabela de cima para baixo. Em cada linha ele faz a pergunta do WHERE:

| Linha | A pergunta | Resposta |
| Caderno, 24.9 | 24.9 > 40? | falso, a linha sai |
| Mochila, 149.9 | 149.9 > 40? | verdadeiro, a linha fica |
| Estojo, 32.0 | 32.0 > 40? | falso, a linha sai |

Só entra na resposta a linha em que a condição dá **verdadeiro**. Guarde essa frase. Ela explica quase tudo o que parece estranho no WHERE, inclusive o que acontece com campos vazios, na aula de [NULL](sql/null).

::: comando WHERE condição {#where}
```sql
SELECT colunas
  FROM tabela
 WHERE condicao;
```
representa: Testa a condição em cada linha e mantém só as linhas em que ela é verdadeira.
letras:
- `WHERE` | Vem depois do FROM e antes de GROUP BY, ORDER BY e LIMIT.
- `condicao` | Uma pergunta de sim ou não sobre a linha, como `preco > 40`.
usar: Quando o pedido tem uma condição sobre cada item: “que custam mais de”, “de Natal”, “entregues em março”.
condicoes: A condição olha uma linha por vez. Ela não enxerga totais nem médias. Para “categorias com mais de 3 produtos”, use [HAVING](sql/having).
reconhecer: Procure no enunciado o que faz um item entrar ou ficar de fora.
relacoes: O SELECT corta colunas e o WHERE corta linhas. Dá para filtrar por uma coluna que nem aparece no SELECT.
:::

## Comparar {#comparar}

| Sinal | Quer dizer | Exemplo |
| `=` | igual | `categoria = 'papel'` |
| `<>` | diferente. `!=` também funciona | `categoria <> 'papel'` |
| `>` e `<` | maior e menor | `preco > 40` |
| `>=` e `<=` | maior ou igual, menor ou igual | `estoque <= 10` |

Duas regras de escrita:

- **Texto vai entre aspas simples:** `'papel'`. Sem elas, o banco procura uma coluna chamada papel.
- **Número vai sem aspas:** `40`, e com ponto no lugar da vírgula: `24.9`.

As datas do treino são textos no formato ano, mês e dia, como `'2026-03-15'`. Nesse formato, a ordem do alfabeto é igual à ordem do calendário. Por isso `dia >= '2026-03-01'` funciona.

::: cuidado Um sinal de igual, e não dois
Quem vem do Python escreve `==` sem perceber. O SQLite aceita, mas o PostgreSQL responde com erro. Em SQL, comparação é com um `=` só.
:::

## Juntar condições: AND, OR e NOT {#juntar}

- `AND` exige que as duas sejam verdadeiras.
- `OR` aceita quando pelo menos uma é verdadeira.
- `NOT` inverte.

```sql mostra
SELECT nome, categoria, preco
  FROM produtos
 WHERE categoria = 'escrita'
   AND preco < 5;
```

Quando AND e OR aparecem juntos, o **AND é feito primeiro**, como a multiplicação antes da soma. Veja o que isso causa. O pedido é “produtos de papel ou de escrita que custam menos de 5”:

```sql mostra
SELECT nome, categoria, preco
  FROM produtos
 WHERE categoria = 'papel'
    OR categoria = 'escrita'
   AND preco < 5;
```

Vieram os três de papel, e nenhum custa menos de 5. O banco leu assim: “é de papel, **ou então** é de escrita e custa menos de 5”. Os parênteses dizem o que você quis dizer:

```sql mostra
SELECT nome, categoria, preco
  FROM produtos
 WHERE (categoria = 'papel'
    OR categoria = 'escrita')
   AND preco < 5;
```

**Regra prática:** misturou AND com OR, ponha parênteses, mesmo quando não precisa.

## Atalhos: IN e BETWEEN {#atalhos}

`IN` troca vários OR sobre a mesma coluna por uma lista:

```sql mostra
SELECT nome, categoria
  FROM produtos
 WHERE categoria
    IN ('papel', 'acessórios');
```

`BETWEEN` pega um intervalo e **inclui as duas pontas**. `preco BETWEEN 4 AND 25` é o mesmo que `preco >= 4 AND preco <= 25`:

```sql mostra
SELECT nome, preco
  FROM produtos
 WHERE preco BETWEEN 4 AND 25;
```

A Régua custa exatamente 4 e entrou.

## Procurar pedaço de texto: LIKE {#like}

`=` compara o texto inteiro. `LIKE` compara com um **molde**, que tem dois sinais especiais:

- `%` vale por qualquer quantidade de letras, até nenhuma;
- `_` vale por exatamente uma letra.

| Molde | O que passa |
| `'C%'` | começa com C |
| `'%a'` | termina com a |
| `'%nota%'` | tem “nota” em qualquer lugar |
| `'_a%'` | a segunda letra é a |

```sql mostra
SELECT nome
  FROM produtos
 WHERE nome LIKE '%de%';
```

No SQLite, o LIKE não liga para maiúsculas nas letras sem acento. Por isso `'c%'` acharia “Caderno”. No PostgreSQL ele liga, e a versão que ignora maiúsculas se chama `ILIKE`.

::: confira
Uma pessoa escreveu `WHERE nome LIKE 'Caneta'` e só recebeu linhas vazias, mesmo havendo “Caneta azul” na tabela. Por quê?
resposta:
Sem `%`, o molde precisa cobrir o texto inteiro. “Caneta azul” tem letras a mais. Para “começa com Caneta”, o molde é `'Caneta%'`.
:::

## Como reconhecer na questão {#reconhecer}

Leia o enunciado e sublinhe cada restrição. Depois traduza uma por uma:

| O enunciado diz | Você escreve |
| mais de 30 reais | `preco > 30` |
| 30 reais ou mais, a partir de 30 | `preco >= 30` |
| de 5 a 50, incluindo as pontas | `preco BETWEEN 5 AND 50` |
| de Natal ou de Maceió | `cidade IN ('Natal', 'Maceió')` |
| que não são de escrita | `categoria <> 'escrita'` |
| cujo nome começa com A | `nome LIKE 'A%'` |
| em março de 2026 | `dia BETWEEN '2026-03-01' AND '2026-03-31'` |

O maior risco está em “mais de” e “a partir de”. O primeiro não inclui o número. O segundo inclui.

## Exemplos resolvidos {#exemplos}

::: exemplo Salários de uma faixa
Mostre o nome e o salário dos funcionários que ganham de 2.300 a 3.300 reais, contando quem ganha exatamente esses valores.

resolucao:
1. **De onde vem?** `FROM funcionarios`.
2. **O que aparece?** `SELECT nome, salario`.
3. **Qual é a condição?** O salário está em um intervalo, com as pontas dentro. É o caso do BETWEEN.

```sql mostra
SELECT nome, salario
  FROM funcionarios
 WHERE salario
       BETWEEN 2300 AND 3300;
```

Confira as pontas: Wagner ganha 2300 e Yara ganha 3300. Os dois apareceram.
:::

::: exemplo Dois clientes, só o que foi entregue
Mostre o id, o cliente_id e o dia dos pedidos entregues dos clientes 1 e 3.

resolucao:
1. O enunciado diz “dos clientes 1 **e** 3”, mas um pedido tem um cliente só. `cliente_id = 1 AND cliente_id = 3` nunca seria verdadeiro. O que ele quer é pedidos em que o cliente é 1 **ou** 3: `cliente_id IN (1, 3)`.
2. “Entregues” é outra restrição, que vale ao mesmo tempo. Entra com AND.

```sql mostra
SELECT id, cliente_id, dia
  FROM pedidos
 WHERE cliente_id IN (1, 3)
   AND situacao = 'entregue';
```

Se em vez do IN você usasse OR, os parênteses seriam obrigatórios: `(cliente_id = 1 OR cliente_id = 3) AND situacao = 'entregue'`.
:::

## Resumo {#resumo}

- O WHERE testa cada linha e fica com as que dão verdadeiro.
- Texto entre aspas simples, número sem aspas, um `=` só.
- O AND é feito antes do OR. Misturou, use parênteses.
- `IN` é uma lista de opções. `BETWEEN` inclui as duas pontas.
- `LIKE` usa `%` para qualquer pedaço e `_` para uma letra.
- O “e” do português às vezes é OR no SQL: “clientes 1 e 3”.

## Fontes {#fontes}

- Silberschatz, Korth e Sudarshan, *Database System Concepts*, 7. ed., McGraw-Hill, 2019, seções 3.3 e 3.4. [Índice oficial](https://www.db-book.com/toc-dir/toc.pdf)
- Documentação do PostgreSQL, seção 7.2.2, The WHERE Clause. [Ler](https://www.postgresql.org/docs/current/queries-table-expressions.html#QUERIES-WHERE)
- Documentação do PostgreSQL, seção 9.7.1, LIKE. [Ler](https://www.postgresql.org/docs/current/functions-matching.html#FUNCTIONS-LIKE)
- Documentação do SQLite, SQL Language Expressions, seções 5, 6 e 8, sobre LIKE, BETWEEN e IN. [Ler](https://www.sqlite.org/lang_expr.html#the_like_glob_regexp_match_and_extract_operators)
- Universidade Harvard, CS50's Introduction to Databases with SQL, notas da aula 0, partes WHERE, LIKE e Ranges. [Ler](https://cs50.harvard.edu/sql/notes/0/)
