---
de: SQL
assunto: Ordem de execução
resumo: Em que ordem o banco processa cada parte da consulta, e quais erros isso explica.
conferida: 2026-12-26
---

## O problema: você escreve em uma ordem, e o banco pensa em outra {#problema}

O SELECT é a primeira palavra de uma consulta. Parece natural achar que ele é a primeira coisa a acontecer. Mas pense: como o banco escolheria colunas antes de saber de qual tabela?

![Duas colunas. À esquerda, a ordem escrita, com SELECT em primeiro. À direita, a ordem em que o banco pensa, com FROM em primeiro e SELECT em quinto.](ordem.svg "O SELECT é escrito em primeiro e acontece em quinto.")

Quase toda mensagem de erro confusa em SQL se explica por essa diferença. É por isso que vale uma aula só para ela.

## Uma consulta, passo a passo {#passos}

O pedido: “sem contar quem ganha 5.000 ou mais, qual é o setor com a maior média salarial, entre os que têm pelo menos 2 pessoas?”

```sql mostra
SELECT setor_id,
       AVG(salario) AS media
  FROM funcionarios
 WHERE salario < 5000
 GROUP BY setor_id
HAVING COUNT(*) >= 2
 ORDER BY media DESC
 LIMIT 1;
```

| Passo | O que acontece | O que sobra |
| 1. FROM | pega a tabela, e faz os JOIN se houver | 9 pessoas |
| 2. WHERE | testa pessoa por pessoa | 8, sem a Rita |
| 3. GROUP BY | faz as pilhas | 4 grupos: 1, 2, 3 e o sem setor |
| 4. HAVING | testa grupo por grupo | 3 grupos. O sem setor tem uma pessoa só |
| 5. SELECT | calcula as colunas pedidas e dá os apelidos | 3 linhas: 2600, 2666,67 e 3700 |
| 6. ORDER BY | põe em ordem | as 3 linhas, da maior média para a menor |
| 7. LIMIT | corta | 1 linha |

O `DISTINCT`, quando existe, entra entre o 5 e o 6: primeiro as colunas são calculadas, e depois as linhas iguais saem.

::: comando A ordem lógica da consulta {#ordem}
```sql
FROM … JOIN …
WHERE …
GROUP BY …
HAVING …
SELECT …
ORDER BY …
LIMIT …
```
representa: A sequência em que cada parte recebe o resultado da anterior. Uma parte só enxerga o que já aconteceu.
letras:
- `FROM` e `WHERE` | Trabalham com linhas da tabela.
- `GROUP BY` e `HAVING` | Trabalham com grupos.
- `SELECT` | É aqui que as contas são feitas e que os apelidos nascem.
- `ORDER BY` e `LIMIT` | Trabalham com a resposta pronta.
usar: Para entender um erro, para escrever uma consulta longa e para explicar o que ela faz.
condicoes: É uma ordem **lógica**. Por dentro, o banco pode trocar passos para ir mais rápido, desde que o resultado seja o mesmo.
reconhecer: Questões que perguntam “por que esta consulta dá erro?” ou “o que ela devolve?”.
relacoes: Explica a diferença entre [WHERE e HAVING](sql/having#where-ou-having) e a armadilha do [LEFT JOIN](sql/left-join#on-ou-where).
:::

## O que essa ordem explica {#consequencias}

### O apelido não existe no WHERE

```sql
SELECT nome, salario * 12 AS anual
  FROM funcionarios
 WHERE anual > 40000;
```

O WHERE é o passo 2, e o apelido `anual` só nasce no 5. No PostgreSQL, isso dá erro: a coluna não existe. O SQLite aceita, como uma facilidade dele. Para escrever algo que funcione nos dois, repita a conta:

```sql mostra
SELECT nome, salario * 12 AS anual
  FROM funcionarios
 WHERE salario * 12 > 40000;
```

### O apelido existe no ORDER BY

O ORDER BY é o passo 6, depois do SELECT. Por isso `ORDER BY media DESC` funcionou na consulta do começo.

### Função de agregação não entra no WHERE

No passo 2 ainda não há grupos. Contar e somar só fazem sentido do passo 3 em diante. É por isso que existe o HAVING.

### Depois do GROUP BY, as linhas somem

Do passo 3 em diante, o que existe são grupos. Uma coluna solta, fora do GROUP BY, não tem mais um valor único. É a [regra das colunas](sql/group-by#regra).

### O WHERE roda depois do JOIN

A junção é parte do passo 1. Quando o WHERE testa uma coluna da direita de um LEFT JOIN, os NULL já estão lá, e são jogados fora.

### O LIMIT não corta por grupo

“Os 2 maiores salários **de cada** setor” não sai com `LIMIT 2`: ele corta a resposta inteira, no fim de tudo.

::: confira
A consulta abaixo quer as categorias em que o produto mais caro passa de 40. Por que dá erro, e como consertar?

```sql
SELECT categoria,
       MAX(preco) AS maior
  FROM produtos
 WHERE MAX(preco) > 40
 GROUP BY categoria;
```
resposta:
O `MAX` está no WHERE, que roda antes de existirem grupos. A condição é sobre a categoria inteira, então o lugar dela é depois do GROUP BY: `HAVING MAX(preco) > 40`.
:::

## Um jeito de escrever consultas longas {#metodo}

Escreva na ordem em que o banco pensa, e rode a cada passo:

1. `SELECT *` com o **FROM** e os **JOIN**. Rode. As linhas fazem sentido? São quantas?
2. Acrescente o **WHERE**. Rode de novo e veja se saiu quem devia sair.
3. Acrescente o **GROUP BY** e troque o `*` pelas colunas do grupo e pelas funções.
4. Acrescente o **HAVING**.
5. Dê os nomes finais às colunas, e só então o **ORDER BY** e o **LIMIT**.

Se algo sair errado, você sabe em qual passo foi. Escrever tudo de uma vez e receber um erro obriga a procurar em sete lugares.

## Como reconhecer na questão {#reconhecer}

- **“O que está errado nesta consulta?”:** procure, nesta ordem, uma agregação no WHERE, um apelido no WHERE, uma coluna solta no SELECT e uma cláusula fora do lugar.
- **“Quantas linhas ela devolve?”:** siga a tabela dos sete passos com um lápis, anotando quantas linhas sobram.
- **Mensagem “misuse of aggregate”:** agregação antes da hora.
- **Mensagem “no such column”:** nome escrito errado, ou apelido usado cedo demais.

## Exemplos resolvidos {#exemplos}

::: exemplo Prever o resultado sem rodar
Quantas linhas saem desta consulta? A tabela `pedidos` tem 12 linhas: 7 entregues, 2 canceladas e 3 em aberto.

```sql
SELECT DISTINCT situacao
  FROM pedidos
 WHERE situacao <> 'aberto'
 ORDER BY situacao
 LIMIT 5;
```

resolucao:
1. **FROM:** 12 linhas.
2. **WHERE:** saem as 3 em aberto. Sobram 9.
3. **SELECT:** 9 linhas, com uma coluna.
4. **DISTINCT:** as repetidas saem. Sobram 2: cancelado e entregue.
5. **ORDER BY:** ordem alfabética.
6. **LIMIT 5:** só há 2, então nada é cortado.

Saem 2 linhas.

```sql mostra
SELECT DISTINCT situacao
  FROM pedidos
 WHERE situacao <> 'aberto'
 ORDER BY situacao
 LIMIT 5;
```
:::

::: exemplo Encontrar três erros
Esta consulta deveria mostrar os clientes com 2 pedidos entregues ou mais, do que tem mais para o que tem menos. Ache o que está errado.

```sql
SELECT cliente_id, dia,
       COUNT(*) AS total
  FROM pedidos
 GROUP BY cliente_id
 WHERE situacao = 'entregue'
   AND total >= 2
 ORDER BY total;
```

resolucao:
1. **O WHERE está depois do GROUP BY.** Na escrita, ele vem antes. Isso já dá erro de sintaxe.
2. **`total >= 2` está no WHERE.** É uma contagem, então vai no HAVING.
3. **`dia` está solta no SELECT.** Um cliente tem vários dias. Como o enunciado não pede a data, ela sai.
4. **A ordem está ao contrário.** “Do que tem mais” pede `DESC`. Este não dá mensagem nenhuma, e por isso é o mais perigoso.

```sql mostra
SELECT cliente_id,
       COUNT(*) AS total
  FROM pedidos
 WHERE situacao = 'entregue'
 GROUP BY cliente_id
HAVING COUNT(*) >= 2
 ORDER BY total DESC;
```

O título falava em três erros e eram quatro. Em teste, não pare no primeiro que achar.
:::

## Resumo {#resumo}

- FROM, WHERE, GROUP BY, HAVING, SELECT, ORDER BY, LIMIT.
- Cada parte só enxerga o que já aconteceu.
- Apelido nasce no SELECT: vale no ORDER BY, e não no WHERE.
- Agregação só depois do GROUP BY.
- Escreva e teste na ordem em que o banco pensa.

## Fontes {#fontes}

- Documentação do PostgreSQL, página do comando SELECT, parte Description, com a lista numerada dos passos. [Ler](https://www.postgresql.org/docs/current/sql-select.html)
- Documentação do PostgreSQL, seção 7.2, Table Expressions. [Ler](https://www.postgresql.org/docs/current/queries-table-expressions.html)
- Documentação do SQLite, SELECT, seção 2, Simple Select Processing. [Ler](https://www.sqlite.org/lang_select.html#simple_select_processing)
- Silberschatz, Korth e Sudarshan, *Database System Concepts*, 7. ed., McGraw-Hill, 2019, seções 3.3 e 3.7. [Índice oficial](https://www.db-book.com/toc-dir/toc.pdf)
