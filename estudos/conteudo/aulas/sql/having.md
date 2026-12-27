---
de: SQL
assunto: HAVING
resumo: Como filtrar grupos inteiros pelo total, pela contagem ou pela média deles.
conferida: 2026-12-26
---

## O problema: a condição é sobre o grupo {#problema}

“Quais setores têm mais de 2 pessoas?” A primeira tentativa quase sempre é esta:

```sql
SELECT setor_id, COUNT(*)
  FROM funcionarios
 WHERE COUNT(*) > 2
 GROUP BY setor_id;
```

O banco recusa, com uma mensagem como “misuse of aggregate”. O motivo não é a escrita. É a ordem das coisas.

O [WHERE](sql/where) olha **uma linha por vez**, antes de existir qualquer grupo. Quando ele está testando a linha da Rita, ninguém contou nada ainda. Perguntar “a contagem passa de 2?” não faz sentido nesse momento.

Falta um filtro que rode **depois** de os grupos estarem prontos. Esse filtro é o `HAVING`:

```sql mostra
SELECT setor_id,
       COUNT(*) AS pessoas
  FROM funcionarios
 GROUP BY setor_id
HAVING COUNT(*) > 2;
```

::: comando HAVING condição {#having}
```sql
SELECT coluna, COUNT(*)
  FROM tabela
 GROUP BY coluna
HAVING COUNT(*) > 2;
```
representa: Testa a condição em cada grupo pronto e joga fora os grupos em que ela não é verdadeira.
letras:
- `HAVING` | Vem logo depois do GROUP BY e antes do ORDER BY.
- `COUNT(*) > 2` | Uma condição sobre o grupo. Quase sempre tem uma função de agregação.
usar: Quando a condição depende de um total, de uma contagem ou de uma média.
condicoes: Precisa de grupos, então vem com [GROUP BY](sql/group-by). A função não precisa aparecer no SELECT.
reconhecer: “Clientes **com mais de 3 pedidos**”, “categorias **cuja média** passa de 20”.
relacoes: O WHERE filtra linhas antes de agrupar. O HAVING filtra grupos depois.
:::

## WHERE ou HAVING? {#where-ou-having}

Faça uma pergunta só: **dá para decidir olhando uma linha sozinha?**

| A condição | Uma linha basta? | Onde vai |
| salário acima de 3.000 | sim | WHERE |
| pedido entregue | sim | WHERE |
| setor com mais de 2 pessoas | não, é preciso contar | HAVING |
| cliente que gastou mais de 100 | não, é preciso somar | HAVING |

As duas podem aparecer na mesma consulta, cada uma no seu momento. “Setores com pelo menos 2 pessoas que ganham mais de 2.500”:

```sql mostra
SELECT setor_id,
       COUNT(*) AS pessoas
  FROM funcionarios
 WHERE salario > 2500
 GROUP BY setor_id
HAVING COUNT(*) >= 2;
```

Siga o caminho das linhas:

1. O WHERE deixa passar 5 das 9 pessoas: Rita, Tina, Ulisses, Ximena e Yara.
2. O GROUP BY faz três pilhas: setor 1 com 2, setor 2 com 1 e setor 3 com 2.
3. O HAVING joga fora a pilha do setor 2.

Repare que `COUNT(*)` contou só quem passou pelo WHERE. O setor 1 tem 3 pessoas, mas aparece com 2.

::: cuidado Trocar um pelo outro muda a pergunta
“Setores em que **alguém** ganha mais de 4.000” é diferente de “setores cuja **média** passa de 4.000”. No primeiro caso basta uma pessoa, e o WHERE resolve. No segundo é preciso calcular a média do grupo todo: `HAVING AVG(salario) > 4000`. Leia duas vezes de quem é o número.
:::

::: confira
O que muda se a condição `situacao = 'entregue'` sair do WHERE nesta consulta?

```sql
SELECT cliente_id, COUNT(*)
  FROM pedidos
 WHERE situacao = 'entregue'
 GROUP BY cliente_id
HAVING COUNT(*) >= 2;
```
resposta:
Ela passaria a contar todos os pedidos, inclusive os cancelados e os abertos. Mais clientes chegariam a 2. A situação é uma característica de cada pedido, então o lugar dela é o WHERE.
:::

## Quem tem todos {#todos}

Uma pergunta famosa em testes: “quais clientes compraram produtos de **todas** as categorias?”. Não há um comando “todos”. A saída é contar: se há 3 categorias, quem comprou de todas tem 3 categorias diferentes.

```sql mostra
SELECT c.nome
  FROM clientes c
  JOIN pedidos p
    ON p.cliente_id = c.id
  JOIN itens i
    ON i.pedido_id = p.id
  JOIN produtos pr
    ON pr.id = i.produto_id
 GROUP BY c.id, c.nome
HAVING COUNT(DISTINCT pr.categoria)
       = 3;
```

O `DISTINCT` é o que faz funcionar. Sem ele, quem comprou três canetas pareceria ter três categorias. Em vez do 3 escrito à mão, o melhor é perguntar ao banco, com uma [subconsulta](sql/subconsulta): `= (SELECT COUNT(DISTINCT categoria) FROM produtos)`.

## Como reconhecer na questão {#reconhecer}

Separe o enunciado em duas listas:

- **Condições sobre cada item:** vão no WHERE. “Pedidos entregues”, “em 2026”, “de Natal”.
- **Condições sobre o conjunto:** vão no HAVING. “Com pelo menos 3”, “cujo total passa de”, “em média”.

Um sinal forte de HAVING: a frase tem um “com mais de N” logo depois do nome do grupo.

## Exemplos resolvidos {#exemplos}

::: exemplo Produtos pedidos mais de duas vezes
Mostre o nome dos produtos que aparecem em 3 pedidos ou mais, e em quantos aparecem.

resolucao:
1. **O grupo:** produto.
2. **A condição:** “em 3 pedidos ou mais” é uma contagem. Uma linha de `itens` sozinha não diz isso. HAVING.
3. **O que se conta:** pedidos diferentes, `COUNT(DISTINCT i.pedido_id)`.

```sql mostra
SELECT pr.nome,
  COUNT(DISTINCT i.pedido_id)
        AS pedidos
  FROM itens i
  JOIN produtos pr
    ON pr.id = i.produto_id
 GROUP BY pr.id, pr.nome
HAVING COUNT(DISTINCT i.pedido_id)
       >= 3;
```
:::

::: exemplo Chefes com equipe cara
Mostre o id do chefe e a soma dos salários de quem responde a ele, só quando essa soma passa de 4.000. Quem não tem chefe não entra.

resolucao:
1. **O grupo:** `chefe_id`. As pessoas com o mesmo chefe formam uma pilha.
2. **Primeira condição:** “quem não tem chefe não entra” é sobre cada pessoa. `WHERE chefe_id IS NOT NULL`.
3. **Segunda condição:** a soma passa de 4.000. É sobre a pilha. `HAVING SUM(salario) > 4000`.

```sql mostra
SELECT chefe_id,
       SUM(salario) AS equipe
  FROM funcionarios
 WHERE chefe_id IS NOT NULL
 GROUP BY chefe_id
HAVING SUM(salario) > 4000;
```

Confira o chefe 4: Vera com 2.100 e Wagner com 2.300 somam 4.400. O chefe 7 só tem Yara, com 3.300, e ficou de fora.
:::

## Resumo {#resumo}

- WHERE filtra linhas, antes dos grupos. HAVING filtra grupos, depois.
- Se uma linha sozinha basta para decidir, é WHERE.
- Função de agregação dentro do WHERE dá erro.
- A contagem do HAVING já não vê o que o WHERE tirou.
- “Todos os tipos” vira `COUNT(DISTINCT …) = quantidade de tipos`.

## Fontes {#fontes}

- Silberschatz, Korth e Sudarshan, *Database System Concepts*, 7. ed., McGraw-Hill, 2019, seção 3.7, Aggregate Functions. [Índice oficial](https://www.db-book.com/toc-dir/toc.pdf)
- Documentação do PostgreSQL, seção 7.2.3, The GROUP BY and HAVING Clauses. [Ler](https://www.postgresql.org/docs/current/queries-table-expressions.html#QUERIES-GROUP)
- Documentação do PostgreSQL, tutorial, seção 2.7, Aggregate Functions. [Ler](https://www.postgresql.org/docs/current/tutorial-agg.html)
- Universidade Harvard, CS50's Introduction to Databases with SQL, notas da aula 1, parte Groups. [Ler](https://cs50.harvard.edu/sql/notes/1/)
