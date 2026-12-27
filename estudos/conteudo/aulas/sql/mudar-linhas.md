---
de: SQL
assunto: Mudar linhas
resumo: Como inserir, corrigir e apagar linhas, e como conferir antes para não atingir as erradas.
conferida: 2026-12-26
---

## O problema: agora a consulta deixa marca {#problema}

O `SELECT` só olha. Você pode errar mil vezes, e a tabela continua igual. Os três comandos desta aula **mudam** a tabela:

| Comando | Faz |
| `INSERT` | acrescenta linhas |
| `UPDATE` | troca valores em linhas que já existem |
| `DELETE` | apaga linhas inteiras |

Um erro aqui não aparece como mensagem. O banco obedece e responde que deu certo. Por isso, metade da aula é sobre os comandos, e a outra metade é sobre **conferir antes**.

## INSERT: acrescentar {#inserir}

Você diz a tabela, as colunas e os valores, na mesma ordem:

```sql mostra
INSERT INTO setores (nome)
VALUES ('Entregas');

SELECT * FROM setores;
```

O `id` não foi informado, e o SQLite usou o próximo número. Toda coluna que você não cita recebe o valor padrão dela. Se não houver um padrão, fica NULL. Se for obrigatória, o comando é recusado.

Dá para inserir várias de uma vez, com vírgula entre os parênteses:

```sql
INSERT INTO setores (nome)
VALUES ('Entregas'), ('Compras');
```

::: comando INSERT INTO … VALUES {#insert}
```sql
INSERT INTO tabela (a, b)
VALUES (1, 'x'), (2, 'y');
```
representa: Acrescenta linhas novas à tabela.
letras:
- `(a, b)` | As colunas que você vai preencher.
- `VALUES (1, 'x')` | Uma linha, com os valores na ordem das colunas.
- `INSERT INTO … SELECT …` | No lugar de VALUES, uma consulta: insere tudo o que ela devolver.
usar: Para cadastrar, registrar um acontecimento ou copiar linhas de outra tabela.
condicoes: A linha precisa passar em todas as [restrições](sql/criar-tabelas#restricoes) da tabela.
reconhecer: “Cadastre”, “registre”, “acrescente uma linha”.
relacoes: Se a linha já existe e só mudou, o comando é [UPDATE](#update).
:::

Sempre escreva a lista de colunas. Sem ela, `INSERT INTO setores VALUES (…)` depende da ordem em que a tabela foi criada, e quebra no dia em que alguém acrescentar uma coluna.

## UPDATE: corrigir {#corrigir}

O setor de estoque, número 2, vai receber 200 a mais:

```sql mostra
UPDATE funcionarios
   SET salario = salario + 200
 WHERE setor_id = 2;

SELECT nome, setor_id, salario
  FROM funcionarios
 WHERE id BETWEEN 3 AND 7;
```

Tina, do setor 1, e Ximena, do 3, não mudaram. Leia o comando de trás para a frente, que é como o banco trabalha: **acha** as linhas do WHERE e, em cada uma, **calcula** o valor novo com o antigo dela.

O sinal `=` tem dois sentidos aqui. No `SET` ele **atribui**, como em Python: “passa a valer”. No `WHERE` ele **compara**: “é igual a?”. Isso explica por que `SET cidade = NULL` funciona e `WHERE cidade = NULL` [não acha ninguém](sql/null#comparar).

::: comando UPDATE … SET … WHERE {#update}
```sql
UPDATE tabela
   SET a = valor, b = valor
 WHERE condição;
```
representa: Troca o valor de colunas nas linhas que passam na condição.
letras:
- `SET a = valor` | A coluna e o valor novo. Pode ser uma conta com o valor atual ou uma subconsulta.
- `WHERE condição` | Quais linhas mudam. Sem ele, **todas**.
usar: Quando a linha continua existindo e só um dado dela mudou.
condicoes: O valor novo também passa pelas restrições. Se uma linha falhar, nenhuma muda.
reconhecer: “Corrija”, “aumente em 10%”, “marque como entregue”, “preencha os vazios com”.
relacoes: O WHERE é o mesmo [WHERE](sql/where) do SELECT, com as mesmas regras.
:::

## DELETE: apagar {#apagar}

O `DELETE` apaga a linha inteira. Não existe apagar uma coluna de uma linha: para esvaziar um campo, use `UPDATE … SET coluna = NULL`.

```sql mostra
DELETE FROM itens
 WHERE pedido_id = 11;

SELECT COUNT(*) AS restaram
  FROM itens;
```

E se outra tabela usa a linha? Os itens apontam para o pedido. Apagar o pedido 1 deixaria itens apontando para o nada, e o banco não deixa:

```sql erro
DELETE FROM pedidos
 WHERE id = 1;
```

A saída é apagar de fora para dentro: primeiro quem aponta, depois quem é apontado. O porquê está em [Chaves](sql/chaves#apagar).

::: comando DELETE FROM … WHERE {#delete}
```sql
DELETE FROM tabela
 WHERE condição;
```
representa: Apaga as linhas que passam na condição.
letras:
- `DELETE FROM tabela` | De onde sair. Não se lista coluna, porque a linha sai inteira.
- `WHERE condição` | Quais linhas saem. Sem ele, **todas**. A tabela continua existindo, vazia.
usar: Quando a informação não devia existir, como um cadastro repetido.
condicoes: Nenhuma outra tabela pode depender da linha, a não ser que a chave diga o que fazer.
reconhecer: “Apague”, “remova”, “limpe os cancelados”.
relacoes: Para apagar a tabela, e não as linhas, [DROP TABLE](sql/mudar-tabelas#apagar).
:::

## O WHERE esquecido {#sem-where}

Este é o erro mais caro do SQL:

```sql mostra
UPDATE produtos
   SET preco = 10;

SELECT id, nome, preco
  FROM produtos
 WHERE id <= 4;
```

Sem WHERE, a mudança vale para a tabela inteira. O banco não estranha: para ele, é um pedido como outro qualquer. Existem dois cuidados, e o segundo salva quando o primeiro falha.

**1. Escreva como SELECT primeiro.** O WHERE é o mesmo nos dois comandos. Olhe as linhas e, quando forem as certas, troque o começo:

```sql mostra
SELECT id, nome, estoque
  FROM produtos
 WHERE categoria = 'acessórios';
```

São três linhas, e são as que você queria? Então `SELECT … FROM produtos` vira `UPDATE produtos SET …`, com o WHERE **intocado**.

**2. Use uma transação.** Uma **transação** é um pacote de comandos que vale inteiro ou não vale nada. Entre o `BEGIN` e o fim, as mudanças são um rascunho:

```sql mostra
BEGIN;
DELETE FROM itens;
ROLLBACK;

SELECT COUNT(*) AS itens
  FROM itens;
```

A tabela foi esvaziada e voltou. `ROLLBACK` desfaz tudo desde o `BEGIN`. `COMMIT`, no lugar dele, confirma, e aí não há mais volta. Sem `BEGIN`, cada comando se confirma sozinho.

A transação não serve só para arrependimento. Transferir dinheiro são dois comandos: tirar de uma conta e pôr na outra. Se a luz cair entre eles, o dinheiro some. Dentro de uma transação, ou acontecem os dois, ou nenhum.

::: confira
Quantas linhas cada comando atinge? Lembre que a tabela de clientes tem 8 linhas, e que Diego e Hugo não têm cidade.

1. `UPDATE clientes SET cidade = 'Natal' WHERE cidade = NULL`
2. `UPDATE clientes SET cidade = 'Natal' WHERE cidade IS NULL`
3. `DELETE FROM clientes WHERE cidade <> 'Natal'`
resposta:
1. Nenhuma. Comparar com `= NULL` nunca dá verdadeiro.
2. Duas: Diego e Hugo.
3. Tentaria apagar quatro: Bruno, Elisa, Fábio e Gabi. Diego e Hugo não entram, porque `NULL <> 'Natal'` também não é verdadeiro. E seria recusado, porque alguns deles têm pedidos.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | Comando | Confira |
| cadastre, registre | `INSERT` | a lista de colunas e a ordem dos valores |
| corrija, reajuste, marque | `UPDATE` | o WHERE, rodando como SELECT |
| apague, remova | `DELETE` | o WHERE e quem aponta para a linha |
| “os outros não podem mudar” | qualquer um | que existe um WHERE |
| duas mudanças que dependem uma da outra | os dois em uma transação | a ordem |

## Exemplos resolvidos {#exemplos}

::: exemplo Registrar uma venda inteira
Gabi, cliente 7, comprou 2 agendas, produto 7, a 45 reais, no dia 2026-06-02. Registre o pedido e o item, e baixe o estoque.

resolucao:
1. **São três mudanças:** um pedido novo, um item novo e um estoque menor.
2. **A ordem:** o item aponta para o pedido, então o pedido precisa existir antes.
3. **Que número o pedido terá?** Os pedidos vão até 12, então este será o 13. Aqui escrevemos o número. Em um programa, a biblioteca do banco informa o `id` que acabou de ser criado.
4. **Tudo ou nada:** se o estoque falhar, a venda não pode ficar registrada pela metade. Por isso, transação.

```sql mostra
BEGIN;
INSERT INTO pedidos
  (id, cliente_id,
   dia, situacao)
VALUES (13, 7, '2026-06-02',
        'aberto');
INSERT INTO itens
  (pedido_id, produto_id,
   quantidade, preco)
VALUES (13, 7, 2, 45.0);
UPDATE produtos
   SET estoque = estoque - 2
 WHERE id = 7;
COMMIT;

SELECT nome, estoque
  FROM produtos
 WHERE id = 7;
```

O estoque era 12 e ficou 10. Repare que escrevemos `estoque - 2`, e não `10`. Se outra venda acontecer no mesmo minuto, a conta continua certa.
:::

::: exemplo Fechar um setor que tem gente
O setor 3, Financeiro, vai acabar. As pessoas passam para o setor 1.

resolucao:
1. **Direto não dá:** `DELETE FROM setores WHERE id = 3` é recusado, porque há funcionários apontando para ele.
2. **Quem aponta?** Confira com SELECT: `SELECT nome FROM funcionarios WHERE setor_id = 3` mostra Ximena e Yara.
3. **Primeiro muda quem aponta, depois apaga quem é apontado.**

```sql mostra
UPDATE funcionarios
   SET setor_id = 1
 WHERE setor_id = 3;
DELETE FROM setores
 WHERE id = 3;

SELECT s.nome,
       COUNT(f.id) AS pessoas
  FROM setores s
  LEFT JOIN funcionarios f
    ON f.setor_id = s.id
 GROUP BY s.id, s.nome;
```

Vendas tinha três pessoas e ficou com cinco. Na ordem contrária, o primeiro comando falharia e nada teria mudado: a chave estrangeira protegeu você.
:::

## Resumo {#resumo}

- `INSERT` acrescenta, `UPDATE` corrige, `DELETE` apaga a linha inteira.
- No INSERT, escreva sempre a lista de colunas.
- `UPDATE` e `DELETE` sem WHERE atingem a tabela toda, sem aviso.
- Antes de mudar, rode o mesmo WHERE com `SELECT` e veja as linhas.
- `BEGIN` abre um rascunho. `ROLLBACK` desfaz, e `COMMIT` confirma.
- Para apagar, comece por quem aponta.

## Fontes {#fontes}

- Silberschatz, Korth e Sudarshan, *Database System Concepts*, 7. ed., McGraw-Hill, 2019, seção 3.9, Modification of the Database. [Índice oficial](https://www.db-book.com/toc-dir/toc.pdf)
- Documentação do PostgreSQL, seções 6.1, Inserting Data, [aqui](https://www.postgresql.org/docs/current/dml-insert.html), 6.2, Updating Data, [aqui](https://www.postgresql.org/docs/current/dml-update.html), e 6.3, Deleting Data, [aqui](https://www.postgresql.org/docs/current/dml-delete.html)
- Documentação do PostgreSQL, seção 3.4, Transactions. [Ler](https://www.postgresql.org/docs/current/tutorial-transactions.html)
- Documentação do SQLite, INSERT, [aqui](https://www.sqlite.org/lang_insert.html), UPDATE, [aqui](https://www.sqlite.org/lang_update.html), DELETE, [aqui](https://www.sqlite.org/lang_delete.html), e Transaction, [aqui](https://www.sqlite.org/lang_transaction.html)
- Universidade Harvard, CS50's Introduction to Databases with SQL, notas da aula 3, partes Inserting, Deleting e Updating Data. [Ler](https://cs50.harvard.edu/sql/notes/3/)
