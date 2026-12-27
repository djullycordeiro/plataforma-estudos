---
de: SQL
assunto: ORDER BY
resumo: Como pôr as linhas em ordem, desempatar, ficar só com as primeiras e tirar as repetidas.
conferida: 2026-12-26
---

## O problema: tabela não tem ordem {#problema}

Uma tabela é um **conjunto** de linhas. Quando você faz um SELECT, o banco devolve as linhas na ordem que for mais fácil para ele. Muitas vezes é a ordem em que foram cadastradas, mas isso é um acaso, e não uma promessa. Amanhã, com mais dados, pode ser outra.

Se a ordem importa, você precisa pedir. É o papel do `ORDER BY`:

```sql mostra
SELECT nome, preco
  FROM produtos
 ORDER BY preco;
```

O padrão é do menor para o maior. Em texto, é a ordem alfabética. Em data no formato ano, mês e dia, é da mais antiga para a mais nova.

::: comando ORDER BY coluna {#order-by}
```sql
SELECT colunas
  FROM tabela
 ORDER BY coluna1 DESC, coluna2
 LIMIT quantas;
```
representa: Põe as linhas da resposta em ordem. Não muda quais linhas aparecem.
letras:
- `ORDER BY` | Vem depois do WHERE. Só o LIMIT vem depois dele.
- `coluna1 DESC` | `DESC` inverte: do maior para o menor. `ASC` é o contrário e já é o padrão.
- `, coluna2` | O desempate. Só é olhado quando `coluna1` é igual.
- `LIMIT quantas` | Corta a resposta depois dessa quantidade de linhas.
usar: Quando o pedido fala em ordem, em “os 3 mais caros”, em “do mais novo para o mais antigo”.
condicoes: Sem ORDER BY, nenhuma ordem é garantida, mesmo que a tela pareça ordenada.
reconhecer: Palavras como “ordene”, “do maior para o menor”, “primeiros”, “últimos”, “mais caros”.
relacoes: Para o maior de **cada** categoria, e não o maior de todos, é preciso [GROUP BY](sql/group-by) ou [subconsulta](sql/subconsulta).
:::

## Do maior para o menor {#desc}

`DESC` vem de *descending*, que é decrescente. Ele vale só para a coluna que está logo antes dele:

```sql mostra
SELECT nome, salario
  FROM funcionarios
 ORDER BY salario DESC;
```

## Desempatar com mais de uma coluna {#desempate}

Com duas colunas, o banco ordena pela primeira. Dentro de cada grupo de iguais, ordena pela segunda. É como uma lista telefônica: primeiro o sobrenome e, entre pessoas com o mesmo sobrenome, o nome.

```sql mostra
SELECT categoria, nome, preco
  FROM produtos
 ORDER BY categoria, preco DESC;
```

Repare que cada coluna tem o seu próprio sentido: a categoria está em ordem alfabética, e o preço, dentro dela, do maior para o menor.

::: cuidado Um DESC só não vale para as duas
`ORDER BY categoria, preco DESC` inverte só o preço. Para inverter as duas, é preciso repetir: `ORDER BY categoria DESC, preco DESC`.
:::

## Só as primeiras: LIMIT {#limit}

`LIMIT` corta a resposta. Ele é a última coisa que acontece, depois da ordenação. Por isso “os 3 mais caros” é: ordenar do maior para o menor e ficar com 3.

```sql mostra
SELECT nome, estoque
  FROM produtos
 ORDER BY estoque DESC
 LIMIT 3;
```

`LIMIT 3 OFFSET 3` pula as 3 primeiras e traz as 3 seguintes. É assim que os sites mostram a página 2 de uma lista.

::: cuidado LIMIT sem ORDER BY é sorteio
`SELECT nome FROM produtos LIMIT 3` devolve três produtos quaisquer. Pode até parecer certo hoje. A documentação do PostgreSQL avisa que o pedaço devolvido é imprevisível.
:::

E se houver empate no terceiro lugar? O LIMIT não sabe disso: ele corta em 3 e deixa o outro de fora. Quando o enunciado não fala de empate, siga em frente. Quando fala, acrescente o desempate pedido no ORDER BY.

## Sem repetir: DISTINCT {#distinct}

`DISTINCT`, logo depois do SELECT, tira da resposta as linhas iguais:

```sql mostra
SELECT DISTINCT categoria
  FROM produtos
 ORDER BY categoria;
```

Ele compara a **linha inteira** da resposta, e não só a primeira coluna. `SELECT DISTINCT categoria, nome` só juntaria produtos com a mesma categoria **e** o mesmo nome.

## Onde ficam os campos vazios {#vazios}

Diego e Hugo não têm cidade. O valor deles é [NULL](sql/null), que quer dizer “sem informação”. O SQLite trata o NULL como menor do que tudo:

```sql mostra
SELECT nome, cidade
  FROM clientes
 ORDER BY cidade;
```

No PostgreSQL é o contrário: eles viriam no fim. Quando isso importa, diga o que você quer com `ORDER BY cidade NULLS LAST`, que funciona nos dois.

::: confira
O pedido é: “os dois pedidos mais recentes”. O que falta nesta consulta?

```sql
SELECT id, dia
  FROM pedidos
 ORDER BY dia
 LIMIT 2;
```
resposta:
Falta o `DESC`. Sem ele, a ordem é da data mais antiga para a mais nova, e a resposta traz os dois pedidos mais **antigos**.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | Você escreve |
| do mais barato para o mais caro | `ORDER BY preco` |
| do mais caro para o mais barato | `ORDER BY preco DESC` |
| do mais novo para o mais antigo | `ORDER BY dia DESC` |
| os 5 maiores | `ORDER BY valor DESC LIMIT 5` |
| por cidade e, dentro dela, por nome | `ORDER BY cidade, nome` |
| sem repetir | `SELECT DISTINCT` |

Se o enunciado não fala em ordem, qualquer ordem está certa, e a correção daqui aceita.

## Exemplos resolvidos {#exemplos}

::: exemplo Quem ganha menos
Mostre o nome e o salário dos dois funcionários com os menores salários.

resolucao:
1. **Colunas e tabela:** `SELECT nome, salario FROM funcionarios`.
2. **Ordem:** “menores” pede do menor para o maior, que é o padrão. Não precisa de DESC.
3. **Quantos:** dois. `LIMIT 2`.

```sql mostra
SELECT nome, salario
  FROM funcionarios
 ORDER BY salario
 LIMIT 2;
```
:::

::: exemplo Lista de reposição
Mostre a categoria, o nome e o estoque dos produtos com menos de 50 unidades. Ordene pela categoria e, dentro dela, do menor estoque para o maior.

resolucao:
1. **Condição:** “menos de 50” é `WHERE estoque < 50`. O 50 não entra.
2. **Ordem:** são duas chaves. Primeiro `categoria`. O desempate é `estoque`, crescente.
3. **Posição:** o WHERE vem antes do ORDER BY.

```sql mostra
SELECT categoria, nome, estoque
  FROM produtos
 WHERE estoque < 50
 ORDER BY categoria, estoque;
```

Confira dentro de acessórios: 0 e depois 8. A ordem recomeça quando muda a categoria.
:::

## Resumo {#resumo}

- Sem ORDER BY, a ordem é acaso.
- O padrão é crescente. `DESC` inverte, e vale só para a coluna que ele acompanha.
- A segunda coluna só desempata a primeira.
- `LIMIT` corta no fim. Sem ORDER BY, ele devolve linhas quaisquer.
- `DISTINCT` tira linhas repetidas, comparando a linha inteira.
- No SQLite, NULL vem primeiro. No PostgreSQL, vem por último.

## Fontes {#fontes}

- Silberschatz, Korth e Sudarshan, *Database System Concepts*, 7. ed., McGraw-Hill, 2019, seções 3.3 e 3.4. [Índice oficial](https://www.db-book.com/toc-dir/toc.pdf)
- Documentação do PostgreSQL, seção 7.5, Sorting Rows (ORDER BY). [Ler](https://www.postgresql.org/docs/current/queries-order.html)
- Documentação do PostgreSQL, seção 7.6, LIMIT and OFFSET. [Ler](https://www.postgresql.org/docs/current/queries-limit.html)
- Documentação do SQLite, SELECT, seções 2.6, 4 e 5. [Ler](https://www.sqlite.org/lang_select.html#the_order_by_clause)
- Universidade Harvard, CS50's Introduction to Databases with SQL, notas da aula 0, partes ORDER BY e LIMIT. [Ler](https://cs50.harvard.edu/sql/notes/0/)
