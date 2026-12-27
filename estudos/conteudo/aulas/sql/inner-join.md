---
de: SQL
assunto: INNER JOIN
resumo: Como juntar duas ou mais tabelas em uma resposta só, ligando cada linha ao par dela.
conferida: 2026-12-26
---

## O problema: a informação está espalhada {#problema}

Olhe a tabela de pedidos:

```sql mostra
SELECT id, cliente_id, dia
  FROM pedidos
 LIMIT 4;
```

Ela não diz o nome de quem comprou. Diz só `cliente_id`. O nome está em outra tabela, `clientes`.

Por que não guardar o nome direto no pedido? Porque a Ana fez quatro pedidos, e o nome dela apareceria quatro vezes. Se ela mudasse de nome, seria preciso corrigir em todos os lugares, e bastaria esquecer um para o banco ficar com duas versões. A saída é guardar cada informação **uma vez só** e apontar para ela. O preço é ter de juntar de novo na hora de consultar.

## Chave primária e chave estrangeira {#chaves}

- **Chave primária** é a coluna que identifica cada linha, sem repetir. Em `clientes`, é o `id`.
- **Chave estrangeira** é uma coluna que guarda a chave primária de outra tabela. Em `pedidos`, é o `cliente_id`.

![Cada pedido tem uma linha que liga o cliente_id ao id do cliente. Os pedidos 1 e 7 ligam na Ana. Diego não recebe nenhuma ligação.](juncao.svg "Os pedidos 1 e 7 apontam para a mesma pessoa. Ninguém aponta para Diego.")

O JOIN percorre essas ligações. Para cada pedido, ele procura em `clientes` a linha com o `id` igual ao `cliente_id` do pedido, e cola as duas lado a lado.

```sql mostra
SELECT pedidos.id, dia, nome
  FROM pedidos
  JOIN clientes
    ON clientes.id
       = pedidos.cliente_id
 LIMIT 5;
```

::: comando JOIN … ON … {#join}
```sql
SELECT colunas
  FROM tabela1
  JOIN tabela2
    ON tabela2.id
       = tabela1.tabela2_id;
```
representa: Cola cada linha de uma tabela com as linhas da outra em que a condição do ON é verdadeira.
letras:
- `JOIN` | O mesmo que `INNER JOIN`. O INNER é opcional.
- `ON` | A condição que diz quem é par de quem. Quase sempre é chave estrangeira igual a chave primária.
- `tabela.coluna` | Diz de qual tabela é a coluna. É obrigatório quando as duas têm uma coluna com esse nome.
usar: Quando a resposta precisa de colunas de mais de uma tabela, ou quando a condição está em uma tabela e o que se mostra está em outra.
condicoes: As tabelas precisam ter colunas que se correspondem. Linhas sem par, dos dois lados, ficam de fora.
reconhecer: O enunciado pede “o nome do cliente” e a tabela principal só tem `cliente_id`.
relacoes: Se quem não tem par também precisa aparecer, use [LEFT JOIN](sql/left-join). Para somar por cliente depois de juntar, veja [GROUP BY](sql/group-by).
:::

## Apelidos para as tabelas {#apelidos}

Escrever `clientes.id` toda hora cansa. Dá para dar um apelido curto a cada tabela, logo depois do nome dela:

```sql mostra
SELECT p.id, p.dia, c.nome
  FROM pedidos p
  JOIN clientes c
    ON c.id = p.cliente_id
 WHERE p.situacao = 'aberto';
```

O WHERE continua no lugar dele, depois das junções. Ele filtra o resultado já colado, então pode usar colunas de qualquer uma das tabelas.

## O que acontece com as quantidades {#quantidades}

Este é o ponto que mais gera erro, então vale parar aqui.

- **Um cliente com vários pedidos aparece várias vezes.** Ana tem quatro pedidos, então “Ana” sai em quatro linhas. Não é erro: a resposta tem uma linha por **par**.
- **Quem não tem par some.** Diego, Gabi e Hugo nunca compraram. Nenhum pedido aponta para eles, e eles não aparecem.

Antes de rodar, pergunte: “uma linha da minha resposta representa o quê?”. Em `pedidos JOIN clientes`, é um pedido. São 12 pedidos, todos com cliente, então devem sair 12 linhas. Se saírem 96, algo está errado.

::: cuidado Esquecer o ON multiplica tudo
Sem a condição, o SQLite cola cada pedido com **todos** os clientes: 12 × 8 = 96 linhas. Isso se chama produto cartesiano. O PostgreSQL nem aceita o JOIN sem ON. Resposta com linhas demais é o sinal.
:::

::: cuidado Ligar id com id
`ON c.id = p.id` roda e devolve nomes, mas liga o pedido 2 ao cliente 2 por coincidência de número. O id do pedido não tem relação com o id do cliente. Ligue sempre a chave estrangeira com a chave que ela copia.
:::

## Juntar três tabelas {#tres}

Quais produtos cada pedido levou? Um pedido pode ter vários produtos, e um produto entra em vários pedidos. Essa ligação de muitos para muitos fica em uma tabela só dela: `itens`, com `pedido_id` e `produto_id`.

O caminho é de tabela em tabela, um JOIN por passo:

```sql mostra
SELECT p.dia, pr.nome,
       i.quantidade
  FROM pedidos p
  JOIN itens i
    ON i.pedido_id = p.id
  JOIN produtos pr
    ON pr.id = i.produto_id
 WHERE p.id = 4;
```

Leia como um percurso: do pedido para os itens dele, e de cada item para o produto. Agora uma linha representa **um item**. O pedido 4 tem três itens, então o dia dele aparece três vezes.

::: confira
A tabela `funcionarios` tem 9 pessoas. A consulta abaixo devolve 8 linhas. Quem sumiu, e por quê?

```sql
SELECT f.nome, s.nome
  FROM funcionarios f
  JOIN setores s
    ON s.id = f.setor_id;
```
resposta:
Zeca. O `setor_id` dele está vazio, então nenhum setor é par dele, e o JOIN só mostra quem tem par. O setor Site também não aparece, porque ninguém trabalha nele.
:::

## Como reconhecer na questão {#reconhecer}

1. **Liste o que a resposta precisa:** o que aparece, o que filtra e o que ordena.
2. **Marque em qual tabela está cada coisa.** Se for mais de uma, há JOIN.
3. **Ache o caminho entre elas** pelas colunas que terminam em `_id`. Se as duas tabelas não se ligam direto, há uma no meio.
4. **Diga o que é uma linha da resposta** e calcule quantas devem sair.

## Exemplos resolvidos {#exemplos}

::: exemplo O setor de cada pessoa
Mostre o nome do funcionário, o nome do setor dele e o salário, só de quem ganha mais de 3.000 reais.

resolucao:
1. **O que preciso:** nome e salário, de `funcionarios`, e nome do setor, de `setores`. São duas tabelas.
2. **O caminho:** `funcionarios.setor_id` copia `setores.id`.
3. **O filtro:** `f.salario > 3000`.
4. As duas tabelas têm uma coluna `nome`. É obrigatório dizer de qual é, e um apelido em cada coluna deixa a resposta clara.

```sql mostra
SELECT f.nome AS pessoa,
       s.nome AS setor,
       f.salario
  FROM funcionarios f
  JOIN setores s
    ON s.id = f.setor_id
 WHERE f.salario > 3000;
```
:::

::: exemplo Quem comprou Agenda
Mostre o nome do cliente e o dia de cada pedido que tem o produto “Agenda”.

resolucao:
1. **O que preciso:** nome do cliente (`clientes`), dia (`pedidos`) e nome do produto para filtrar (`produtos`).
2. **O caminho:** produtos não se liga a pedidos direto. Falta a tabela do meio, `itens`. O percurso é clientes, pedidos, itens, produtos: quatro tabelas, três JOIN.
3. **O filtro:** `pr.nome = 'Agenda'`. A coluna filtrada não precisa aparecer no SELECT.

```sql mostra
SELECT c.nome, p.dia
  FROM clientes c
  JOIN pedidos p
    ON p.cliente_id = c.id
  JOIN itens i
    ON i.pedido_id = p.id
  JOIN produtos pr
    ON pr.id = i.produto_id
 WHERE pr.nome = 'Agenda';
```

Ana aparece duas vezes porque levou Agenda em dois pedidos. O enunciado pediu “cada pedido”, então está certo.
:::

## Resumo {#resumo}

- Cada informação é guardada uma vez, e as outras tabelas apontam para ela.
- Chave estrangeira é a cópia da chave primária de outra tabela.
- `JOIN … ON …` cola os pares. Quem não tem par some.
- Uma linha da resposta é um par. Por isso o lado “um” se repete.
- Ligue `cliente_id` com `clientes.id`, e nunca id com id.
- Muitos para muitos passam por uma tabela do meio.

## Fontes {#fontes}

- Silberschatz, Korth e Sudarshan, *Database System Concepts*, 7. ed., McGraw-Hill, 2019, seções 2.3, Keys, e 4.1, Join Expressions. [Índice oficial](https://www.db-book.com/toc-dir/toc.pdf)
- Documentação do PostgreSQL, seção 7.2.1.1, Joined Tables. [Ler](https://www.postgresql.org/docs/current/queries-table-expressions.html#QUERIES-JOIN)
- Documentação do PostgreSQL, tutorial, seção 2.6, Joins Between Tables. [Ler](https://www.postgresql.org/docs/current/tutorial-join.html)
- Universidade Harvard, CS50's Introduction to Databases with SQL, notas da aula 1, partes Keys e JOIN. [Ler](https://cs50.harvard.edu/sql/notes/1/)
