---
de: SQL
assunto: GROUP BY
resumo: Como contar, somar e tirar médias por grupo, com uma linha na resposta para cada grupo.
conferida: 2026-12-26
---

## O problema: resumir, e não listar {#problema}

Até aqui, cada linha da resposta veio de uma linha da tabela. Mas perguntas como “quantas pessoas trabalham em cada setor?” não querem a lista. Querem um **resumo** dela.

Comece pelo caso mais simples: resumir a tabela inteira em uma linha só. Para isso existem as **funções de agregação**, que recebem muitas linhas e devolvem um valor:

```sql mostra
SELECT COUNT(*)   AS pessoas,
       SUM(salario) AS folha,
       MIN(salario) AS menor,
       MAX(salario) AS maior
  FROM funcionarios;
```

| Função | Devolve |
| `COUNT(*)` | quantas linhas há |
| `COUNT(coluna)` | quantas linhas têm essa coluna preenchida |
| `COUNT(DISTINCT coluna)` | quantos valores diferentes há |
| `SUM(coluna)` | a soma |
| `AVG(coluna)` | a média |
| `MIN(coluna)` e `MAX(coluna)` | o menor e o maior |

Fora o `COUNT(*)`, todas pulam os campos vazios, como você viu em [NULL](sql/null#resumos).

## Separar em pilhas {#ideia}

Agora a pergunta por setor. Pense nas fichas dos funcionários em papel. Você faria assim:

1. Separa as fichas em pilhas, uma para cada setor.
2. Conta cada pilha.
3. Escreve uma linha de resumo por pilha.

![Cinco funcionários são separados em duas pilhas, setor 1 e setor 2. Cada pilha vira uma linha da resposta, com o número do setor e a contagem.](grupos.svg "GROUP BY faz as pilhas. A função de agregação resume cada uma.")

O `GROUP BY` faz a parte 1, e a função de agregação faz a parte 2:

```sql mostra
SELECT setor_id,
       COUNT(*) AS pessoas
  FROM funcionarios
 GROUP BY setor_id;
```

O NULL formou uma pilha também: é o Zeca, que não tem setor.

::: comando GROUP BY coluna {#group-by}
```sql
SELECT coluna, COUNT(*)
  FROM tabela
 GROUP BY coluna;
```
representa: Junta em um grupo as linhas que têm o mesmo valor na coluna. A resposta tem uma linha por grupo.
letras:
- `GROUP BY coluna` | O critério das pilhas. Vem depois do WHERE e antes do ORDER BY.
- `COUNT(*)` | O resumo de cada pilha. Pode ser qualquer função de agregação, e pode haver várias.
usar: Quando a pergunta pede um total, uma contagem ou uma média **para cada** alguma coisa.
condicoes: No SELECT só podem aparecer as colunas do GROUP BY e as funções de agregação.
reconhecer: As palavras “por”, “para cada” e “de cada”: por cidade, para cada cliente, de cada mês.
relacoes: Para filtrar linhas antes de agrupar, [WHERE](sql/where). Para filtrar grupos prontos, [HAVING](sql/having).
:::

## A regra das colunas, e o motivo dela {#regra}

Volte à figura. Na linha do setor 1, qual nome deveria aparecer? Há três: Rita, Saulo e Tina. Não existe resposta certa, porque a linha representa a pilha, e não uma pessoa.

Por isso vale a regra: **toda coluna do SELECT ou está no GROUP BY, ou está dentro de uma função de agregação.**

::: cuidado O SQLite não reclama
Se você desobedecer à regra, o PostgreSQL responde com erro. O SQLite aceita e mostra o valor de uma linha qualquer da pilha. A consulta roda e a resposta engana:

```sql
SELECT setor_id, nome, COUNT(*)
  FROM funcionarios
 GROUP BY setor_id;
```

Como o banco não avisa aqui, confira a regra com os olhos: passe coluna por coluna do SELECT.
:::

## Agrupar depois de juntar tabelas {#com-join}

O nome do setor está em outra tabela. Primeiro o [JOIN](sql/inner-join) monta as linhas completas, e depois o GROUP BY faz as pilhas com elas:

```sql mostra
SELECT s.nome,
       COUNT(*) AS pessoas,
       ROUND(AVG(f.salario), 2)
         AS media
  FROM funcionarios f
  JOIN setores s
    ON s.id = f.setor_id
 GROUP BY s.id, s.nome;
```

Por que agrupar por `s.id` e também por `s.nome`? Porque dois setores poderiam ter o mesmo nome, e agrupar só pelo nome juntaria os dois. O `id` garante a separação, e o `nome` entra para poder aparecer no SELECT.

## Contar também quem tem zero {#zero}

O setor Site não apareceu, porque o JOIN deixa de fora quem não tem par. Para mostrar zero, são duas mudanças: [LEFT JOIN](sql/left-join), e contar uma coluna da tabela da **direita**.

```sql mostra
SELECT s.nome,
       COUNT(*)    AS errado,
       COUNT(f.id) AS certo
  FROM setores s
  LEFT JOIN funcionarios f
    ON f.setor_id = s.id
 GROUP BY s.id, s.nome;
```

O LEFT JOIN cria uma linha para o Site, com NULL à direita. `COUNT(*)` conta essa linha e dá 1. `COUNT(f.id)` pula o NULL e dá 0.

## Contar só uma parte: SUM com CASE {#sum-case}

Às vezes a pergunta quer duas contagens lado a lado. Um [CASE](sql/expressoes#case) que devolve 1 ou 0 transforma a soma em contagem:

```sql mostra
SELECT cliente_id,
  COUNT(*) AS pedidos,
  SUM(CASE WHEN situacao = 'cancelado'
           THEN 1 ELSE 0 END)
           AS cancelados
  FROM pedidos
 GROUP BY cliente_id;
```

Cada pedido cancelado soma 1, e os outros somam 0. O total é a quantidade de cancelados.

## Quando o JOIN infla a contagem {#inflar}

Quantos pedidos a Ana fez? Quatro. Veja o que acontece se `itens` entrar na consulta:

```sql mostra
SELECT c.nome,
       COUNT(*) AS linhas,
       COUNT(DISTINCT p.id) AS pedidos
  FROM clientes c
  JOIN pedidos p
    ON p.cliente_id = c.id
  JOIN itens i
    ON i.pedido_id = p.id
 WHERE c.nome = 'Ana'
 GROUP BY c.id, c.nome;
```

Depois do segundo JOIN, cada linha é um **item**, e os 4 pedidos da Ana têm 7 itens. `COUNT(DISTINCT p.id)` conta pedidos diferentes. Antes de contar, pergunte sempre o que é uma linha naquele ponto.

::: confira
Esta consulta deveria dar o maior salário de cada setor e quem o recebe. Por que não dá para confiar nela em qualquer banco?

```sql
SELECT setor_id, nome,
       MAX(salario)
  FROM funcionarios
 GROUP BY setor_id;
```
resposta:
`nome` não está no GROUP BY nem em uma função de agregação. No PostgreSQL, dá erro. O SQLite tem uma regra própria para quando há um só `MAX` ou `MIN`: ele mostra o nome da linha do maior. Funciona aqui e não em outro lugar. O jeito que vale em todos está na aula de [Subconsulta](sql/subconsulta).
:::

## Como reconhecer na questão {#reconhecer}

1. **Ache o “por” ou o “para cada”.** O que vem depois é o GROUP BY.
2. **Ache o que se calcula:** quantos, total, média, maior, menor.
3. **Pergunte o que é uma linha antes de agrupar.** Se for um item e você quer contar pedidos, use `DISTINCT`.
4. **Decida sobre os zeros.** “Todos os setores, com a quantidade de pessoas” quer o zero. É LEFT JOIN.

## Exemplos resolvidos {#exemplos}

::: exemplo Quantas vezes cada produto foi pedido
Para cada produto que já foi pedido, mostre o nome e a soma das unidades. Ordene do mais pedido para o menos pedido e fique com 4.

resolucao:
1. **Depois do “para cada”:** produto. GROUP BY pelo id e pelo nome do produto.
2. **O que se calcula:** soma das unidades, `SUM(i.quantidade)`. Não é `COUNT(*)`, que contaria em quantos itens ele aparece.
3. **As tabelas:** `itens` tem a quantidade, `produtos` tem o nome.
4. **Zeros?** “Que já foi pedido” dispensa os zeros. JOIN comum.
5. **Ordem e corte:** `ORDER BY unidades DESC LIMIT 4`.

```sql mostra
SELECT pr.nome,
       SUM(i.quantidade) AS unidades
  FROM itens i
  JOIN produtos pr
    ON pr.id = i.produto_id
 GROUP BY pr.id, pr.nome
 ORDER BY unidades DESC
 LIMIT 4;
```

Confira a Caneta azul: 10 no pedido 1, 20 no pedido 6 e 5 no pedido 11. São 35.
:::

::: exemplo Entregas por mês
Para cada mês, mostre quantos pedidos foram entregues e o valor somado deles.

resolucao:
1. **O grupo:** o mês. Ele não é uma coluna, mas é um pedaço da data: `substr(p.dia, 1, 7)`.
2. **O filtro:** só os entregues. É uma condição sobre cada pedido, então vai no WHERE.
3. **O valor:** quantidade × preço, somado. Está em `itens`, então precisa de JOIN.
4. **A contagem:** depois do JOIN cada linha é um item. Para contar pedidos, `COUNT(DISTINCT p.id)`.

```sql mostra
SELECT substr(p.dia, 1, 7) AS mes,
       COUNT(DISTINCT p.id)
         AS pedidos,
       ROUND(SUM(i.quantidade
                 * i.preco), 2)
         AS valor
  FROM pedidos p
  JOIN itens i
    ON i.pedido_id = p.id
 WHERE p.situacao = 'entregue'
 GROUP BY substr(p.dia, 1, 7)
 ORDER BY mes;
```

Confira janeiro. Pedido 1: 2 × 22 + 10 × 2,50 = 69. Pedido 2: 139,90 + 6 × 1 = 145,90. A soma é 214,90.
:::

## Resumo {#resumo}

- Função de agregação transforma muitas linhas em um valor.
- `GROUP BY` faz as pilhas. Sai uma linha por pilha.
- No SELECT só entram as colunas do GROUP BY e as agregações. O SQLite não avisa quando você erra.
- Para mostrar zero: LEFT JOIN e `COUNT` de uma coluna da direita.
- `SUM(CASE … THEN 1 ELSE 0 END)` conta só uma parte.
- Depois de um JOIN, confira o que é uma linha. `COUNT(DISTINCT …)` evita contar repetido.

## Fontes {#fontes}

- Silberschatz, Korth e Sudarshan, *Database System Concepts*, 7. ed., McGraw-Hill, 2019, seção 3.7, Aggregate Functions. [Índice oficial](https://www.db-book.com/toc-dir/toc.pdf)
- Documentação do PostgreSQL, seção 7.2.3, The GROUP BY and HAVING Clauses. [Ler](https://www.postgresql.org/docs/current/queries-table-expressions.html#QUERIES-GROUP)
- Documentação do PostgreSQL, seção 9.22, Aggregate Functions. [Ler](https://www.postgresql.org/docs/current/functions-aggregate.html)
- Documentação do SQLite, Quirks, seção 6, sobre a coluna fora do GROUP BY. [Ler](https://www.sqlite.org/quirks.html#aggregate_queries_can_contain_non_aggregate_result_columns_that_are_not_in_the_group_by_clause)
- Universidade Harvard, CS50's Introduction to Databases with SQL, notas da aula 1, parte Groups. [Ler](https://cs50.harvard.edu/sql/notes/1/)
