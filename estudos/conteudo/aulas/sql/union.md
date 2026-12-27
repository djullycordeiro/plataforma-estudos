---
de: SQL
assunto: UNION
resumo: Como empilhar, cruzar e subtrair o resultado de duas consultas.
conferida: 2026-12-26
---

## O problema: duas listas que viram uma {#problema}

A papelaria vai mandar um convite para clientes **e** funcionários. Os nomes estão em duas tabelas que não têm nada em comum. O [JOIN](sql/inner-join) não serve aqui: ele põe uma tabela **ao lado** da outra, e não há chave que ligue Ana, cliente, a Rita, funcionária.

O que se quer é pôr uma lista **embaixo** da outra.

![À esquerda, JOIN: uma linha da tabela A e uma da tabela B ficam lado a lado e formam uma linha mais larga. À direita, UNION: as linhas de A ficam em cima e as de B embaixo, na mesma coluna.](uniao.svg "O JOIN soma colunas. O UNION soma linhas.")

Para isso existem três operações entre consultas. São as mesmas dos conjuntos da matemática:

| Operação | Devolve |
| `UNION` | o que está em uma, na outra ou nas duas |
| `INTERSECT` | só o que está nas duas |
| `EXCEPT` | o que está na primeira e não está na segunda |

## Empilhar: UNION ALL e UNION {#empilhar}

Quem comprou em janeiro ou em março? Cada mês é uma consulta. O `UNION ALL` cola a resposta da segunda embaixo da resposta da primeira:

```sql mostra
SELECT cliente_id FROM pedidos
 WHERE dia LIKE '2026-01%'
UNION ALL
SELECT cliente_id FROM pedidos
 WHERE dia LIKE '2026-03%';
```

Os clientes 1 e 2 apareceram duas vezes, porque compraram nos dois meses. Trocando por `UNION`, o banco junta as listas **e tira as linhas repetidas**:

```sql mostra
SELECT cliente_id FROM pedidos
 WHERE dia LIKE '2026-01%'
UNION
SELECT cliente_id FROM pedidos
 WHERE dia LIKE '2026-03%';
```

Tirar repetidas dá trabalho: o banco precisa comparar as linhas entre si. Então use `UNION` quando a repetição atrapalha, e `UNION ALL` quando ela não existe ou quando interessa. Somar valores depois de um `UNION`, por exemplo, é perigoso: duas vendas iguais virariam uma.

::: comando consulta UNION consulta {#union}
```sql
SELECT … FROM …
UNION
SELECT … FROM …
 ORDER BY 1;
```
representa: Junta as linhas de duas consultas completas em uma resposta só.
letras:
- `UNION ALL` | Todas as linhas das duas, com as repetidas.
- `UNION` | O mesmo, sem linhas repetidas.
- `INTERSECT` | Só as linhas que estão nas duas respostas.
- `EXCEPT` | As linhas da primeira que não estão na segunda.
- `ORDER BY 1` | Ordena o resultado final, aqui pela coluna 1. Só pode haver um, no fim.
usar: Quando as linhas vêm de lugares ou de condições diferentes e formam a mesma lista.
condicoes: As duas consultas têm o mesmo número de colunas, na mesma ordem e com tipos que combinam.
reconhecer: “Em uma lista só”, “tanto X quanto Y”, “os que estão em A e não em B”.
relacoes: `EXCEPT` responde às mesmas perguntas que [LEFT JOIN com IS NULL](sql/left-join#sem-par) e [NOT EXISTS](sql/subconsulta#exists).
:::

## As regras do encaixe {#regras}

O banco encaixa as colunas pela **posição**: a primeira com a primeira, a segunda com a segunda. O nome não importa. Por isso, três regras:

1. **O mesmo número de colunas.** Se faltar uma, ele recusa.
2. **A mesma ordem.** Se uma consulta traz nome e cidade, e a outra cidade e nome, o banco aceita e mistura tudo. Ele não tem como saber.
3. **Um ORDER BY só, no fim.** Ele ordena a lista pronta. Os nomes das colunas vêm da primeira consulta.

```sql erro
SELECT id, nome FROM clientes
UNION
SELECT nome FROM setores;
```

Quando falta uma coluna de verdade, escreva um valor fixo no lugar. Um texto entre aspas simples no SELECT vira uma coluna que se repete em todas as linhas:

```sql mostra
SELECT nome, 'setor' AS tipo
  FROM setores
UNION ALL
SELECT nome, 'produto'
  FROM produtos
 WHERE categoria = 'papel'
 ORDER BY nome;
```

## Cruzar e subtrair {#cruzar}

Quem comprou nos **dois** meses?

```sql mostra
SELECT cliente_id FROM pedidos
 WHERE dia LIKE '2026-01%'
INTERSECT
SELECT cliente_id FROM pedidos
 WHERE dia LIKE '2026-03%';
```

E quem comprou em março, mas não em janeiro?

```sql mostra
SELECT cliente_id FROM pedidos
 WHERE dia LIKE '2026-03%'
EXCEPT
SELECT cliente_id FROM pedidos
 WHERE dia LIKE '2026-01%';
```

No `EXCEPT` a ordem importa, como em 5 − 3 e 3 − 5. Invertendo as duas, a pergunta vira “quem comprou em janeiro e não em março”, e a resposta fica vazia.

Uma vantagem: para decidir se duas linhas são iguais, estas operações tratam NULL como igual a NULL. Por isso o `EXCEPT` não cai na armadilha do [NOT IN com NULL](sql/null#resumos).

## UNION ou OR? {#ou}

Às vezes os dois parecem fazer o mesmo. “Cidades de quem se cadastrou antes de agosto de 2025 ou mora em Maceió”:

```sql mostra
SELECT cidade FROM clientes
 WHERE desde < '2025-08-01'
    OR cidade = 'Maceió';
```

```sql mostra
SELECT cidade FROM clientes
 WHERE desde < '2025-08-01'
UNION
SELECT cidade FROM clientes
 WHERE cidade = 'Maceió';
```

O `OR` olha cada cliente uma vez e devolve uma linha por cliente: quatro. O `UNION` tira as repetidas do resultado inteiro, até as que vieram de clientes diferentes: sobram duas. Com `UNION ALL` seriam cinco, porque Bruno passa nas duas condições e entraria duas vezes.

Se o SELECT trouxesse o `id`, não haveria linhas iguais de clientes diferentes, e `OR` e `UNION` dariam o mesmo. Regra prática: mesma tabela e só a condição muda, use `OR`. Tabelas ou contas diferentes, use `UNION`.

::: cuidado Três consultas de uma vez
Em `A UNION B INTERSECT C`, o PostgreSQL faz o `INTERSECT` primeiro, e o SQLite vai da esquerda para a direita. A mesma consulta pode dar respostas diferentes. Se precisar de três, resolva duas em um `WITH` e use o resultado na terceira.
:::

::: confira
A tabela A devolve 1, 2, 2, 3. A tabela B devolve 2, 3, 4. O que sai em cada caso?

1. `A UNION ALL B`
2. `A UNION B`
3. `A INTERSECT B`
4. `A EXCEPT B`
resposta:
1. 1, 2, 2, 3, 2, 3, 4: sete linhas.
2. 1, 2, 3, 4. O 2 repetido **dentro** de A também some.
3. 2, 3.
4. Só o 1.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | Use |
| uma lista única com X e Y, de tabelas diferentes | `UNION ALL`, ou `UNION` se não pode repetir |
| uma linha de total no fim | `UNION ALL` com uma segunda consulta de uma linha |
| compraram papel **e também** escrita | `INTERSECT` |
| estão em A e **não** estão em B | `EXCEPT` |
| mesma tabela, uma condição ou outra | `OR`, sem UNION |

## Exemplos resolvidos {#exemplos}

::: exemplo Quem comprou das duas categorias
Mostre o cliente_id de quem já pediu algum produto de papel e também algum de escrita.

resolucao:
1. **O erro tentador:** `WHERE categoria = 'papel' AND categoria = 'escrita'`. O WHERE olha uma linha por vez, e uma linha tem uma categoria só. A resposta seria vazia sempre.
2. **Duas perguntas:** quem pediu papel? Quem pediu escrita? São duas listas de clientes.
3. **O “também”** pede quem está nas duas: `INTERSECT`.

```sql mostra
SELECT p.cliente_id
  FROM pedidos p
  JOIN itens i
    ON i.pedido_id = p.id
  JOIN produtos d
    ON d.id = i.produto_id
 WHERE d.categoria = 'papel'
INTERSECT
SELECT p.cliente_id
  FROM pedidos p
  JOIN itens i
    ON i.pedido_id = p.id
  JOIN produtos d
    ON d.id = i.produto_id
 WHERE d.categoria = 'escrita';
```

Os clientes 5 e 6 ficaram de fora: compraram papel, mas nada de escrita. As repetidas somem sozinhas, então não é preciso `DISTINCT`.
:::

::: exemplo Relatório com linha de total
Mostre o estoque de cada categoria em ordem alfabética e, na última linha, o total geral.

resolucao:
1. **As linhas das categorias** saem de um GROUP BY. **O total** é um resumo da tabela inteira. São contas diferentes, então são duas consultas, uma embaixo da outra.
2. **A ordem:** só com `ORDER BY categoria`, a palavra “total” cairia no meio do alfabeto se houvesse uma categoria com T, U ou V. Crie uma coluna só para ordenar: 1 para as categorias e 2 para o total.
3. **Esconder essa coluna:** ponha o UNION no FROM e escolha, por fora, o que aparece.

```sql mostra
SELECT categoria, unidades
  FROM (
    SELECT 1 AS ordem, categoria,
           SUM(estoque)
             AS unidades
      FROM produtos
     GROUP BY categoria
    UNION ALL
    SELECT 2, 'total',
           SUM(estoque)
      FROM produtos
    ) linhas
 ORDER BY ordem, categoria;
```
:::

## Resumo {#resumo}

- JOIN junta colunas, lado a lado. UNION junta linhas, uma lista embaixo da outra.
- `UNION ALL` mantém as repetidas. `UNION` tira, e por isso trabalha mais.
- `INTERSECT` é o que há nas duas. `EXCEPT` é o que há na primeira e não na segunda, e a ordem importa.
- O encaixe é pela posição das colunas, e não pelo nome.
- `ORDER BY` aparece uma vez, no fim.

## Fontes {#fontes}

- Silberschatz, Korth e Sudarshan, *Database System Concepts*, 7. ed., McGraw-Hill, 2019, seção 3.5, Set Operations. [Índice oficial](https://www.db-book.com/toc-dir/toc.pdf)
- Documentação do PostgreSQL, seção 7.4, Combining Queries (UNION, INTERSECT, EXCEPT), com a ordem entre as operações. [Ler](https://www.postgresql.org/docs/current/queries-union.html)
- Documentação do SQLite, SELECT, parte Compound Select Statements, sobre repetidas, NULL e a ordem da esquerda para a direita. [Ler](https://www.sqlite.org/lang_select.html#compound_select_statements)
- Universidade Harvard, CS50's Introduction to Databases with SQL, notas da aula 1, parte Sets. [Ler](https://cs50.harvard.edu/sql/notes/1/)
