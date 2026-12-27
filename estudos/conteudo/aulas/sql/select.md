---
de: SQL
assunto: SELECT
resumo: Como pedir ao banco as colunas que você quer ver, na ordem que você quer.
conferida: 2026-12-26
---

## O que é uma tabela {#tabela}

Uma papelaria precisa guardar os produtos que vende, os clientes e os pedidos. Um **banco de dados relacional** guarda cada um desses assuntos em uma **tabela**, que lembra uma planilha com regras mais rígidas:

- cada **linha** é uma coisa só: um produto, um cliente, um pedido;
- cada **coluna** é uma característica, igual para todas as linhas: o nome, a categoria, o preço.

Esta é a tabela `produtos`, que você vai usar nos exercícios daqui:

```sql mostra
SELECT * FROM produtos;
```

Leia a primeira linha como uma frase: o produto de id 1 se chama Caderno, é da categoria papel, custa 24,90 e tem 40 unidades no estoque. A coluna `id` existe para identificar a linha. Dois produtos podem ter o mesmo nome, mas nunca o mesmo id.

## Você diz o que quer, e não como buscar {#ideia}

**SQL** é a linguagem para conversar com o banco. Ela é diferente do que você já conhece em um ponto importante. Em Python, para mostrar o nome e o preço dos produtos, você descreve os passos:

```python
for produto in produtos:
    print(produto["nome"], produto["preco"])
```

Em SQL não há laço. Você descreve o **resultado** que quer, e o banco decide como percorrer os dados:

```sql mostra
SELECT nome, preco
  FROM produtos;
```

Leia assim: “selecione nome e preço, a partir de produtos”. Por isso o SQL é chamado de linguagem **declarativa**: você declara o que quer receber.

A resposta também é uma tabela, com linhas e colunas. Ela existe só na resposta. Nada muda em `produtos`: o SELECT lê e nunca altera.

::: comando SELECT … FROM … {#select-from}
```sql
SELECT coluna1, coluna2
  FROM tabela;
```
representa: Devolve as colunas pedidas, com uma linha na resposta para cada linha da tabela.
letras:
- `SELECT` | Começa a lista do que você quer ver.
- `coluna1, coluna2` | Os nomes das colunas, separados por vírgula. A resposta sai nesta ordem.
- `FROM` | Diz de qual tabela os dados vêm.
- `;` | Marca o fim do comando. Só é obrigatório quando há mais de um comando, mas é um bom costume.
usar: Em toda consulta. Os outros comandos que você vai estudar se encaixam em volta deste par.
condicoes: As colunas precisam existir na tabela do FROM, com o nome escrito igual.
reconhecer: O enunciado pede para “mostrar”, “listar” ou “trazer” certas informações de todos os itens, sem nenhuma condição.
relacoes: Para escolher linhas, e não colunas, entra o [WHERE](sql/where). Para pôr as linhas em ordem, o [ORDER BY](sql/order-by).
:::

## As colunas saem na ordem em que você escreve {#ordem}

Na tabela `clientes`, as colunas são id, nome, cidade e desde. A resposta não precisa seguir essa ordem. Quem manda é a lista do SELECT:

```sql mostra
SELECT desde, nome
  FROM clientes;
```

Isso importa em teste. Se o enunciado diz “mostre a data e depois o nome”, uma resposta com o nome antes tem os valores certos e a ordem errada.

## O asterisco traz tudo {#asterisco}

`SELECT *` quer dizer “todas as colunas, na ordem em que a tabela foi criada”. Ele serve para **conhecer** uma tabela, como fizemos no começo da aula.

Na resposta final, prefira escrever os nomes. São três motivos:

1. O resultado mostra só o que foi pedido.
2. Se alguém criar uma coluna nova na tabela, a sua consulta continua devolvendo a mesma coisa.
3. Quem lê a consulta entende o que ela devolve sem precisar abrir a tabela.

## Contas e apelidos {#contas}

No lugar de uma coluna, dá para escrever uma conta. O banco faz a conta em cada linha. E `AS` dá um nome para a coluna nova:

```sql mostra
SELECT nome, preco * estoque AS valor_no_estoque
  FROM produtos;
```

Sem o `AS`, a coluna apareceria com o nome `preco * estoque`. O apelido vale só nesta resposta. A aula de [Expressões](sql/expressoes) mostra outras contas.

## O que o SQL aceita e o que ele não perdoa {#escrita}

- **Maiúsculas não importam** nos comandos nem nos nomes: `select NOME from Produtos` funciona. Escrever os comandos em maiúsculas é só um costume que ajuda a ler.
- **Espaços e linhas novas também não.** Dá para escrever em uma linha ou em dez.
- **Vírgula separa, e não termina.** Ela fica entre as colunas. Depois da última, antes do FROM, não vai vírgula.

::: cuidado Esquecer a vírgula não dá erro
O `AS` pode ser omitido. Então, sem a vírgula, o banco entende a segunda palavra como apelido da primeira:

```sql mostra
SELECT nome preco
  FROM setores;
```

A consulta rodou, mas veio uma coluna só: os nomes, com o título “preco”. Se a resposta tem menos colunas do que você pediu, procure a vírgula que falta.
:::

::: confira
O que está errado nesta consulta?

```sql
SELECT nome, cidade, FROM clientes;
```
resposta:
Há uma vírgula sobrando depois de `cidade`. O banco espera mais uma coluna e encontra o FROM, então responde com um erro de sintaxe perto de “FROM”.
:::

## Como reconhecer na questão {#reconhecer}

Antes de escrever, responda a duas perguntas, nesta ordem:

1. **De onde vem?** Ache a tabela que tem as informações pedidas. Ela vai no FROM.
2. **O que aparece?** Copie do enunciado a lista de informações, na ordem dita. Ela vai no SELECT.

Se o pedido fala em “todos” e não traz nenhuma condição, a consulta termina aí. Palavras como “que custam mais de”, “do mais caro para o mais barato” ou “por categoria” avisam que faltam outros comandos.

## Exemplos resolvidos {#exemplos}

::: exemplo Quem trabalha na papelaria
Mostre o nome e o salário de todos os funcionários.

resolucao:
1. **De onde vem?** Os dois dados são de funcionários, então `FROM funcionarios`.
2. **O que aparece?** Nome e salário, nessa ordem: `SELECT nome, salario`.
3. **Há condição?** Não. O enunciado diz “todos”.

```sql mostra
SELECT nome, salario
  FROM funcionarios;
```

Confira a resposta contando: a tabela tem 9 funcionários, e saíram 9 linhas.
:::

::: exemplo O valor de cada item vendido
Na tabela `itens`, cada linha guarda um produto dentro de um pedido, com a quantidade e o preço de uma unidade. Mostre o número do pedido e o valor total de cada linha, com o nome “total”.

resolucao:
1. **De onde vem?** `FROM itens`.
2. **O que aparece?** O número do pedido está em `pedido_id`. O valor total não existe na tabela, mas dá para calcular: se 1 unidade custa `preco`, então `quantidade` unidades custam `quantidade * preco`.
3. **O nome** pedido entra com `AS total`.

```sql mostra
SELECT pedido_id, quantidade * preco AS total
  FROM itens;
```

Confira uma linha à mão. A primeira é do pedido 1, com 2 cadernos a 22,00: 2 × 22 = 44.
:::

## Resumo {#resumo}

- Uma tabela tem linhas (cada coisa) e colunas (cada característica).
- `SELECT` escolhe as colunas e a ordem delas. `FROM` diz a tabela.
- `*` traz todas as colunas. Use para explorar, e não na resposta final.
- Dá para calcular na lista do SELECT e dar nome à conta com `AS`.
- Vírgula vai entre as colunas. Sem ela, a segunda vira apelido da primeira, sem erro nenhum.
- O SELECT nunca muda a tabela.

## Fontes {#fontes}

- Silberschatz, Korth e Sudarshan, *Database System Concepts*, 7. ed., McGraw-Hill, 2019, seção 3.3, Basic Structure of SQL Queries. [Índice oficial](https://www.db-book.com/toc-dir/toc.pdf)
- Universidade Harvard, CS50's Introduction to Databases with SQL, notas da aula 0, partes SELECT e Getting Started with SQLite. [Ler](https://cs50.harvard.edu/sql/notes/0/)
- Documentação do PostgreSQL, capítulo 2, seção 2.5, Querying a Table. [Ler](https://www.postgresql.org/docs/current/tutorial-select.html)
- Documentação do SQLite, SELECT, seção 2.4. [Ler](https://www.sqlite.org/lang_select.html#generation_of_the_set_of_result_rows)
- SQLBolt, lição 1, com exercícios na página. [Abrir](https://sqlbolt.com/lesson/select_queries_introduction)
