---
de: SQL
assunto: Revisão
resumo: Um roteiro de cinco perguntas para sair de um pedido em português e chegar à consulta certa.
conferida: 2026-12-26
---

## O problema: por onde começar {#problema}

Você já sabe o que faz cada parte: [SELECT](sql/select), [WHERE](sql/where), [ORDER BY](sql/order-by). Mesmo assim, diante de um enunciado, a tela fica em branco. O motivo é quase sempre o mesmo: começar pela palavra SELECT, porque ela é a primeira da consulta.

Ela é a primeira a ser **escrita** e uma das últimas a ser **decidida**. Você não sabe que colunas mostrar antes de saber de que tabela e de que linhas está falando. Decida na ordem em que o banco trabalha, e a consulta se monta sozinha.

## As cinco perguntas {#roteiro}

1. **De qual tabela?** Vira o `FROM`. Procure o assunto da frase: produtos, clientes, pedidos.
2. **Quais linhas?** Vira o `WHERE`. Procure as condições: “de Natal”, “com estoque”, “em março”.
3. **Quais colunas?** Vira o `SELECT`. É o que vem depois de “mostre”.
4. **Em que ordem?** Vira o `ORDER BY`. “Do mais caro ao mais barato”, “em ordem alfabética”.
5. **Quantas?** Vira o `LIMIT`. “Os três primeiros”, “só o maior”.

Veja com este pedido: *mostre o nome e o preço dos três produtos mais caros que ainda têm estoque*.

**Tabela e linhas.** Comece com asterisco, para enxergar tudo enquanto confere a condição:

```sql mostra
SELECT *
  FROM produtos
 WHERE estoque > 0;
```

Nove linhas: só o Estojo saiu, porque o estoque dele é zero. A condição está certa.

**Colunas, ordem e quantidade.** Agora troque o asterisco e acrescente o fim:

```sql mostra
SELECT nome, preco
  FROM produtos
 WHERE estoque > 0
 ORDER BY preco DESC
 LIMIT 3;
```

O pulo do gato é rodar no meio do caminho. Se algo der errado, foi na última parte que você acrescentou.

::: comando A consulta completa {#consulta-completa}
```sql
SELECT colunas
  FROM tabela
 WHERE condição
 ORDER BY coluna DESC
 LIMIT n;
```
representa: Responde a uma pergunta sobre uma tabela: que linhas, que colunas, em que ordem e quantas.
letras:
- `FROM tabela` | De onde vêm as linhas. Decida primeiro.
- `WHERE condição` | Quais ficam. É opcional.
- `SELECT colunas` | O que aparece, na ordem pedida.
- `ORDER BY coluna DESC` | A ordem da resposta. Sem ele, a ordem não é garantida.
- `LIMIT n` | Quantas linhas, contando do começo da ordem.
usar: Quando a resposta inteira está em uma tabela e cada linha dela vira no máximo uma linha na resposta.
condicoes: As partes são escritas nesta ordem. Trocar duas de lugar dá erro.
reconhecer: O pedido lista coisas que existem na tabela, sem somar nem contar por grupo.
relacoes: Se a resposta pede dados de duas tabelas, entra o [JOIN](sql/inner-join). Se pede um total por grupo, o [GROUP BY](sql/group-by).
:::

## Do português para o SQL {#traducao}

As palavras do enunciado são pistas exatas. Os limites são onde mais se erra: “mais de 10” não inclui o 10, e “pelo menos 10” inclui.

| O enunciado diz | Escreva |
| mais de 10, acima de 10 | `> 10` |
| pelo menos 10, a partir de 10 | `>= 10` |
| menos de 10, abaixo de 10 | `< 10` |
| até 10, no máximo 10 | `<= 10` |
| entre 10 e 20 | `BETWEEN 10 AND 20`, com os dois incluídos |
| é A ou B | `IN ('A', 'B')` |
| nem A nem B | `NOT IN ('A', 'B')` |
| não informado, sem cidade | `IS NULL` |
| começa com A | `LIKE 'A%'` |
| quais valores existem, sem repetir | `SELECT DISTINCT` |
| o mais recente | `ORDER BY dia DESC LIMIT 1` |
| do mais novo ao mais antigo | `ORDER BY dia DESC` |

## Conferir antes de entregar {#conferir}

Uma consulta que roda não é uma consulta certa. O banco responde ao que você **escreveu**, e não ao que você quis dizer. Quatro conferências, em menos de um minuto:

1. **Quantas linhas saíram?** Antes de rodar, chute um número. Se a resposta for muito diferente, um dos dois está errado, e vale descobrir qual.
2. **Os limites.** Procure o valor que está bem na fronteira, como o produto com exatamente 10. Ele devia entrar?
3. **Os vazios.** Alguém com NULL na coluna do WHERE sumiu? Era para sumir?
4. **O pedido, palavra por palavra.** As colunas são essas, nessa ordem? A ordem das linhas é a pedida? E o desempate?

## Os erros que não dão mensagem {#erros}

Erro com mensagem se resolve lendo. Os perigosos são os que devolvem uma resposta com cara de certa.

::: cuidado Um OR pela metade
Em português se diz “de Natal ou Maceió”. Quem traduz palavra por palavra escreve isto:

```sql mostra
SELECT nome, cidade
  FROM clientes
 WHERE cidade = 'Natal'
    OR 'Maceió';
```

Faltaram Bruno e Gabi. O banco leu “a cidade é Natal, **ou** Maceió é verdade”. Para o SQLite, um texto sozinho vale falso, e ele não reclama. O certo é `cidade IN ('Natal', 'Maceió')`.
:::

::: cuidado AND e OR sem parênteses
“Produtos de papel ou de escrita que custam menos de 5”:

```sql mostra
SELECT nome, preco
  FROM produtos
 WHERE categoria = 'papel'
    OR categoria = 'escrita'
   AND preco < 5;
```

A Agenda, de 45, apareceu. O `AND` é feito antes do `OR`, como a multiplicação antes da soma. O preço só foi cobrado da escrita. Ponha parênteses em volta do OR, ou use `IN`.
:::

Outros três que passam calados: `= NULL`, que [nunca encontra ninguém](sql/null#comparar). `LIMIT` sem `ORDER BY`, que devolve linhas quaisquer. E uma data fora do formato ano-mês-dia, como `'1/3/2026'`, que se compara como texto e dá qualquer coisa.

::: confira
Que condição você escreveria?

1. Produtos que custam até 10 reais.
2. Clientes cadastrados em 2026.
3. Pedidos que não foram entregues nem cancelados.
resposta:
1. `preco <= 10`. “Até” inclui o 10.
2. `desde >= '2026-01-01'`, ou `desde LIKE '2026-%'`. A data é um texto em ano-mês-dia.
3. `situacao NOT IN ('entregue', 'cancelado')`. Com `<>`, seriam duas condições ligadas por `AND`, e não por `OR`.
:::

## Como reconhecer na questão {#reconhecer}

Antes de escrever, descubra de que tipo é a pergunta:

| Sinal | Tipo de consulta |
| tudo o que se pede está em uma tabela | este roteiro basta |
| “o nome do cliente de cada pedido” | duas tabelas: JOIN |
| “quantos”, “total”, “média” **por** alguma coisa | GROUP BY |
| “que nunca”, “que não têm nenhum” | LEFT JOIN com IS NULL, ou NOT EXISTS |
| “acima da média” | subconsulta |

## Exemplos resolvidos {#exemplos}

::: exemplo Os clientes mais antigos de duas cidades
Mostre o nome e a data de cadastro dos dois clientes mais antigos entre os de Natal e os de Maceió.

resolucao:
1. **Tabela:** o assunto é cliente: `FROM clientes`.
2. **Linhas:** de Natal **ou** de Maceió. Uma cidade só pode ser uma delas, então é `IN`, e não duas condições com AND.
3. **Colunas:** nome e `desde`. A cidade não foi pedida, então não entra, mesmo tendo sido usada no filtro.
4. **Ordem:** mais antigo é a data menor. Crescente, que já é o padrão.
5. **Quantas:** duas.

```sql mostra
SELECT nome, desde
  FROM clientes
 WHERE cidade IN ('Natal',
                  'Maceió')
 ORDER BY desde
 LIMIT 2;
```

**Conferência:** sem o LIMIT seriam quatro pessoas, Ana, Bruno, Carla e Gabi. Ana, de fevereiro de 2025, e Bruno, de março, são mesmo os primeiros. Diego e Hugo, sem cidade, ficaram de fora, e está certo: não se sabe se são de lá.
:::

::: exemplo Achar o erro na consulta de outra pessoa
O pedido era: *os produtos que não são de papel e custam no mínimo 30, do mais caro ao mais barato*. Alguém escreveu:

```sql
SELECT nome, preco
  FROM produtos
 WHERE categoria <> 'papel'
   AND preco > 30
 ORDER BY preco;
```

resolucao:
1. **Tabela e colunas:** certas. “Os produtos” não diz as colunas, então nome e preço são uma boa escolha.
2. **“Não são de papel”:** `<> 'papel'` está certo.
3. **“No mínimo 30”:** inclui o 30. Devia ser `>= 30`. Nos dados de hoje ninguém custa exatamente 30, então a resposta sai igual. O erro existe assim mesmo, e vai aparecer no dia em que houver um produto de 30 reais.
4. **“Do mais caro ao mais barato”:** decrescente. Falta `DESC`.

```sql mostra
SELECT nome, preco
  FROM produtos
 WHERE categoria <> 'papel'
   AND preco >= 30
 ORDER BY preco DESC;
```

Os exercícios deste site rodam a sua consulta com um segundo conjunto de dados justamente por causa do passo 3.
:::

## Resumo {#resumo}

- Decida na ordem do banco: tabela, linhas, colunas, ordem, quantas.
- Rode a cada parte acrescentada.
- “Até” e “pelo menos” incluem o limite. “Mais de” e “menos de” não.
- Lista de opções pede `IN`. Misturou AND com OR, ponha parênteses.
- Antes de entregar: número de linhas, limites, vazios e o enunciado, palavra por palavra.

## Fontes {#fontes}

- SQLBolt, SQL Review: Simple SELECT Queries, com exercícios em outra tabela, em inglês. [Ler](https://sqlbolt.com/lesson/select_queries_review)
- Documentação do PostgreSQL, SELECT, que descreve em que ordem as partes são processadas. [Ler](https://www.postgresql.org/docs/current/sql-select.html)
- Documentação do SQLite, SQL Language Expressions, sobre a ordem entre AND e OR e o valor de um texto usado como condição. [Ler](https://www.sqlite.org/lang_expr.html)
- Silberschatz, Korth e Sudarshan, *Database System Concepts*, 7. ed., McGraw-Hill, 2019, seções 3.3, Basic Structure of SQL Queries, e 3.4, Additional Basic Operations. [Índice oficial](https://www.db-book.com/toc-dir/toc.pdf)
- Universidade Harvard, CS50's Introduction to Databases with SQL, notas da aula 0. [Ler](https://cs50.harvard.edu/sql/notes/0/)
