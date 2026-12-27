---
de: SQL
assunto: Avançado
resumo: Funções de janela, que resumem um grupo sem juntar as linhas, e quando elas trocam um GROUP BY.
conferida: 2026-12-26
---

## O problema: o resumo e as linhas na mesma resposta {#problema}

“Mostre cada funcionário, o salário dele e a média do setor.” Com `GROUP BY` você tem a média, mas perde as pessoas: cada pilha vira uma linha. Com uma [subconsulta correlacionada](sql/subconsulta#correlacionada) dá certo, mas fica comprida e refaz a conta para cada pessoa.

O que falta é uma função que olhe o grupo **e devolva o resultado em cada linha**:

```sql mostra
SELECT nome, setor_id, salario,
       ROUND(AVG(salario) OVER (
         PARTITION BY setor_id
       ), 2) AS media
  FROM funcionarios
 WHERE setor_id IS NOT NULL;
```

Oito pessoas entraram, e oito linhas saíram. A média se repete para quem é do mesmo setor.

![Em cima, GROUP BY: as linhas de Rita, Saulo e Tina viram uma linha só, com a média 3466,67. Embaixo, OVER: as três linhas continuam, e cada uma ganha ao lado a mesma média.](janela.svg "A conta é a mesma. O que muda é o que sobra na resposta.")

Isso é uma **função de janela**. A janela é o conjunto de linhas que cada linha enxerga para fazer a conta. O nome é bom: a pessoa continua no lugar dela e olha para as vizinhas.

## A palavra OVER {#over}

`OVER` é o que transforma uma função comum em função de janela. Dentro dos parênteses você descreve a janela:

| Escreva | Cada linha enxerga |
| `OVER ()` | todas as linhas |
| `OVER (PARTITION BY setor_id)` | as do mesmo setor |
| `OVER (ORDER BY dia)` | da primeira até ela, pela ordem do dia |
| `OVER (PARTITION BY a ORDER BY b)` | as do mesmo `a`, da primeira até ela |

::: comando função OVER (…) {#funcao-over}
```sql
FUNÇÃO(…) OVER (
  PARTITION BY coluna
  ORDER BY coluna
)
```
representa: Calcula um valor olhando um conjunto de linhas e escreve o resultado em cada linha, sem juntar nenhuma.
letras:
- `FUNÇÃO(…)` | `SUM`, `AVG`, `COUNT`, ou uma feita para janelas, como `ROW_NUMBER` e `LAG`.
- `PARTITION BY` | Separa em grupos. A conta recomeça em cada um.
- `ORDER BY` | A ordem dentro da janela. É outra coisa que a ordem da resposta.
usar: Quando a resposta precisa do detalhe e do resumo juntos, de uma posição, de um acumulado ou da linha anterior.
condicoes: Só pode aparecer no SELECT e no ORDER BY da consulta.
reconhecer: “Posição dentro de”, “acumulado”, “em relação à média do grupo”, “diferença para o anterior”, “os 3 maiores de cada”.
relacoes: `PARTITION BY` faz as mesmas pilhas do [GROUP BY](sql/group-by), mas não as resume.
:::

## Numerar: ROW_NUMBER, RANK e DENSE_RANK {#numerar}

As três dão a posição de cada linha. Só diferem no **empate**. Na lista de quantos pedidos cada cliente fez, 3 e 5 empatam:

```sql mostra
WITH contagem AS (
  SELECT cliente_id,
         COUNT(*) AS n
    FROM pedidos
   GROUP BY cliente_id
)
SELECT cliente_id, n,
       ROW_NUMBER() OVER (
         ORDER BY n DESC) AS numero,
       RANK() OVER (
         ORDER BY n DESC) AS rank,
       DENSE_RANK() OVER (
         ORDER BY n DESC) AS dense
  FROM contagem;
```

- `ROW_NUMBER` nunca repete: no empate, alguém fica na frente sem motivo. Para um resultado estável, desempate no ORDER BY.
- `RANK` repete e **pula**: dois em 3º, e o próximo é o 5º. É a regra das competições.
- `DENSE_RANK` repete e não pula: o próximo é o 4º.

## A linha de antes: LAG {#anterior}

Quantos dias passaram desde o pedido anterior da mesma pessoa? A linha precisa enxergar a de cima. `LAG(coluna)` traz o valor da linha anterior, e `LEAD(coluna)` traz o da próxima:

```sql mostra
SELECT cliente_id, dia,
       julianday(dia) - julianday(
         LAG(dia) OVER (
           PARTITION BY cliente_id
           ORDER BY dia)
       ) AS dias
  FROM pedidos
 WHERE cliente_id IN (1, 2)
 ORDER BY cliente_id, dia;
```

O primeiro pedido de cada pessoa dá NULL: não há anterior. O `PARTITION BY` impede que o primeiro pedido de Bruno olhe para o último de Ana. A função `julianday` é do SQLite e transforma a data em um número de dias.

## Acumular: SUM com ORDER BY {#acumular}

Quando a janela tem `ORDER BY`, cada linha enxerga **do começo até ela**. Somar nessa janela dá o total acumulado. Quantos clientes a loja tinha em cada cadastro?

```sql mostra
SELECT desde, nome,
       COUNT(*) OVER (
         ORDER BY desde) AS total
  FROM clientes
 ORDER BY desde;
```

::: cuidado Empate no ORDER BY da janela
“Do começo até ela” inclui as linhas **empatadas** com ela. Com dois pedidos no mesmo dia, os dois mostram o acumulado já com ambos. Se cada linha deve somar só até si mesma, desempate, como em `ORDER BY dia, id`.
:::

## Por que não funciona no WHERE {#onde}

```sql erro
SELECT nome, preco
  FROM produtos
 WHERE ROW_NUMBER() OVER (
         ORDER BY preco DESC) <= 3;
```

Pela [ordem de execução](sql/ordem-de-execucao), o WHERE roda primeiro e escolhe as linhas. A janela é calculada depois, sobre as que sobraram. No WHERE, a posição ainda não existe.

A solução é a de sempre quando falta uma etapa: calcule em uma consulta e filtre em outra.

```sql mostra
WITH posicoes AS (
  SELECT nome, preco,
         ROW_NUMBER() OVER (
           ORDER BY preco DESC)
           AS posicao
    FROM produtos
)
SELECT nome, preco
  FROM posicoes
 WHERE posicao <= 3;
```

Aqui um `ORDER BY preco DESC LIMIT 3` bastaria. O método com janela faz falta quando é “os 3 de **cada** grupo”, que o LIMIT não sabe fazer.

## Janela ou GROUP BY? {#escolher}

A pergunta que decide é: **a resposta precisa das linhas originais?**

| Pedido | Linhas na resposta | Use |
| o salário médio por setor | uma por setor | `GROUP BY` |
| cada pessoa e a média do setor | uma por pessoa | janela |
| o total de cada mês | uma por mês | `GROUP BY` |
| o total de cada mês e o acumulado | uma por mês | os dois: agrupa, depois janela |
| os 2 maiores de cada grupo | algumas por grupo | janela e filtro |

Escrever `SELECT DISTINCT setor_id, AVG(salario) OVER (PARTITION BY setor_id)` dá o mesmo que um GROUP BY, com mais trabalho. Se você precisou de `DISTINCT` para tirar repetidas de uma janela, era um GROUP BY.

::: confira
Que janela resolve cada pedido?

1. A porcentagem que cada produto representa no estoque total.
2. A posição de cada aluno na turma dele, com empates na mesma posição.
3. Quanto a venda de cada mês cresceu em relação ao mês anterior.
resposta:
1. `SUM(estoque) OVER ()`: a janela é a tabela toda. A parte é `100.0 * estoque / SUM(estoque) OVER ()`.
2. `RANK() OVER (PARTITION BY turma ORDER BY nota DESC)`.
3. `total - LAG(total) OVER (ORDER BY mes)`, sobre uma consulta que já tem o total por mês.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | Use |
| posição, ranking, colocação | `RANK` ou `ROW_NUMBER` com `ORDER BY` |
| dentro da categoria, de cada setor | acrescente `PARTITION BY` |
| acumulado, até aquele dia | `SUM(…) OVER (ORDER BY …)` |
| em relação ao anterior, variação | `LAG` |
| os N maiores **de cada** | numere em um `WITH` e filtre fora |
| ao lado da média do grupo | `AVG(…) OVER (PARTITION BY …)` |

## Exemplos resolvidos {#exemplos}

::: exemplo Os dois maiores salários de cada setor
Mostre o setor, o nome e o salário das duas pessoas mais bem pagas de cada setor.

resolucao:
1. **“De cada setor”** pede `PARTITION BY setor_id`. **“Mais bem pagas”** pede `ORDER BY salario DESC`.
2. **Numere.** Rita é a 1 do setor 1, Ulisses é o 1 do setor 2, e assim por diante.
3. **Filtre por fora:** a posição não pode ir no WHERE da mesma consulta, então ela vai em um WITH.
4. **O empate:** com `ROW_NUMBER` saem exatamente duas pessoas, mesmo que a terceira ganhe igual à segunda. Se a justiça importa, use `RANK`.

```sql mostra
WITH ordem AS (
  SELECT setor_id, nome,
         salario,
         ROW_NUMBER() OVER (
          PARTITION BY setor_id
          ORDER BY salario DESC
         ) AS posicao
    FROM funcionarios
   WHERE setor_id IS NOT NULL
)
SELECT setor_id, nome, salario
  FROM ordem
 WHERE posicao <= 2
 ORDER BY setor_id, posicao;
```
:::

::: exemplo Quanto cada categoria pesa no estoque
Mostre cada categoria, quantas unidades ela tem e a porcentagem do total.

resolucao:
1. **As unidades por categoria** são um GROUP BY comum: uma linha por categoria.
2. **A porcentagem** precisa do total geral ao lado de cada categoria. É o detalhe e o resumo juntos: janela, sem PARTITION BY, porque o total é de tudo.
3. **Em duas etapas** fica claro o que cada conta usa: o WITH agrupa, e a consulta de fora olha as três linhas prontas.
4. **100.0, e não 100:** com dois inteiros, o SQLite faz [divisão inteira](sql/expressoes#contas) e tudo viraria 0.

```sql mostra
WITH soma AS (
  SELECT categoria,
         SUM(estoque)
           AS unidades
    FROM produtos
   GROUP BY categoria
)
SELECT categoria, unidades,
       ROUND(100.0 * unidades
         / SUM(unidades)
             OVER (), 1)
         AS parte
  FROM soma
 ORDER BY unidades DESC;
```

As partes somam 100. Vale conferir sempre: se não somassem, alguma linha teria ficado de fora.
:::

## Resumo {#resumo}

- Função de janela calcula sobre um conjunto de linhas e deixa todas na resposta.
- `PARTITION BY` separa os grupos. `ORDER BY` dentro do OVER faz a conta ir do começo até a linha.
- `ROW_NUMBER` não repete, `RANK` repete e pula, `DENSE_RANK` repete e não pula.
- `LAG` traz a linha anterior.
- Não funciona no WHERE: calcule em um `WITH` e filtre por fora.
- Precisa das linhas? Janela. Só do resumo? GROUP BY.

## Fontes {#fontes}

- Documentação do PostgreSQL, seção 3.5, Window Functions, a introdução mais clara ao assunto. [Ler](https://www.postgresql.org/docs/current/tutorial-window.html)
- Documentação do PostgreSQL, seção 9.23, Window Functions, com a lista das funções. [Ler](https://www.postgresql.org/docs/current/functions-window.html)
- Documentação do SQLite, Window Functions, sobre o que cada linha enxerga e os empates. [Ler](https://www.sqlite.org/windowfunctions.html)
- Silberschatz, Korth e Sudarshan, *Database System Concepts*, 7. ed., McGraw-Hill, 2019, seção 5.5, Advanced Aggregation Features. [Índice oficial](https://www.db-book.com/toc-dir/toc.pdf)
- Kaggle Learn, Advanced SQL, lição Analytic Functions. Em bancos como o BigQuery, o nome é “função analítica”. [Ler](https://www.kaggle.com/code/alexisbcook/analytic-functions)
