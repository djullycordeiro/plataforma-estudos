---
de: SQL
assunto: NULL
resumo: O que é um campo vazio no banco, por que comparar com ele não funciona e o que fazer no lugar.
conferida: 2026-12-26
---

## O problema: e quando a informação não existe? {#problema}

Diego se cadastrou e não informou a cidade. O que guardar no lugar? Um texto vazio `''` diria que a cidade se chama “”. Um zero nem faz sentido. O banco tem uma marca só para isso: **NULL**, que quer dizer “não há valor aqui”.

```sql mostra
SELECT nome, cidade
  FROM clientes
 WHERE id IN (3, 4, 5);
```

São três coisas diferentes, e misturar duas delas é um erro comum:

| O valor | Quer dizer |
| `0` | um número: o estoque existe e é zero |
| `''` | um texto que existe e não tem letras |
| `NULL` | não se sabe, ou não se aplica |

## NULL não é igual a nada, nem a outro NULL {#comparar}

Pense no NULL como “não sei”. A cidade de Diego é igual a Natal? Não sei. É diferente de Natal? Também não sei. A cidade de Diego é igual à de Hugo? Continuo sem saber.

É assim que o banco responde. Qualquer comparação com NULL dá NULL, e não verdadeiro nem falso:

```sql mostra
SELECT NULL = 'Natal'  AS igual,
       NULL <> 'Natal' AS diferente,
       NULL = NULL     AS entre_si;
```

Lembre da regra do [WHERE](sql/where): só fica a linha em que a condição dá **verdadeiro**. “Não sei” não é verdadeiro, então a linha sai. Isto não encontra ninguém:

```sql mostra
SELECT nome
  FROM clientes
 WHERE cidade = NULL;
```

E não há mensagem de erro para avisar. A consulta só volta vazia.

::: comando IS NULL e IS NOT NULL {#is-null}
```sql
WHERE coluna IS NULL
WHERE coluna IS NOT NULL
```
representa: Pergunta se o campo está vazio. A resposta é sempre verdadeiro ou falso, nunca “não sei”.
letras:
- `IS NULL` | Verdadeiro quando não há valor.
- `IS NOT NULL` | Verdadeiro quando há algum valor.
usar: Sempre que o pedido falar em “sem cidade”, “não informado”, “ainda não tem”.
condicoes: Vale para qualquer tipo de coluna. Não confunda com texto vazio: `''` não é NULL.
reconhecer: “que não têm X cadastrado”, “deixe de fora quem não tem X”.
relacoes: É a peça que faz o [LEFT JOIN](sql/left-join) achar quem não tem par.
:::

## O “diferente” que esquece os vazios {#diferente}

Quem não é de Natal? A primeira ideia é usar `<>`:

```sql mostra
SELECT nome, cidade
  FROM clientes
 WHERE cidade <> 'Natal';
```

Diego e Hugo não apareceram. Para eles, a pergunta “a cidade é diferente de Natal?” deu “não sei”. Se o enunciado quer incluir quem não informou, isso precisa ser dito:

```sql mostra
SELECT nome, cidade
  FROM clientes
 WHERE cidade <> 'Natal'
    OR cidade IS NULL;
```

Repare que as duas respostas podem estar certas. Depende do que o pedido quer. Em um teste, vale perguntar ou deixar escrito o que você decidiu.

## Contas com NULL {#contas}

Uma conta com um valor desconhecido dá um resultado desconhecido: `10 + NULL` é NULL. O mesmo vale para juntar textos.

As condições com AND e OR seguem a mesma lógica do “não sei”:

| Condição | Resultado | Por quê |
| falso AND NULL | falso | um falso já decide, seja qual for o outro |
| verdadeiro AND NULL | NULL | depende do que não se sabe |
| verdadeiro OR NULL | verdadeiro | um verdadeiro já decide |
| falso OR NULL | NULL | depende do que não se sabe |
| NOT NULL | NULL | o contrário de “não sei” é “não sei” |

Não decore a tabela. Troque o NULL por verdadeiro e depois por falso. Se o resultado muda, a resposta é NULL.

## Trocar o vazio por outra coisa: COALESCE {#coalesce}

`COALESCE(a, b)` devolve o primeiro valor que não é NULL. Serve para mostrar um texto no lugar do vazio:

```sql mostra
SELECT nome,
       COALESCE(setor_id, 0) AS setor
  FROM funcionarios
 WHERE id >= 7;
```

Aceita quantos valores você quiser: `COALESCE(celular, telefone, 'sem contato')` tenta um de cada vez, da esquerda para a direita.

## O que as funções de resumo fazem {#resumos}

`COUNT(*)` conta linhas. Já `COUNT(coluna)`, `SUM`, `AVG`, `MIN` e `MAX` **pulam os vazios**:

```sql mostra
SELECT COUNT(*)      AS clientes,
       COUNT(cidade) AS com_cidade
  FROM clientes;
```

Isso muda uma média. Se três alunos tiraram 10, 6 e “não fez”, o `AVG` dá 8, e não 5,33, porque o NULL não entra nem na soma nem na contagem. Para contar o vazio como zero, seria `AVG(COALESCE(nota, 0))`.

::: cuidado NOT IN com um NULL na lista
Quem não chefia ninguém? Parece simples:

```sql mostra
SELECT nome
  FROM funcionarios
 WHERE id NOT IN (
       SELECT chefe_id
         FROM funcionarios);
```

Veio vazio. A lista de chefes tem um NULL, porque a Rita não tem chefe. O banco pergunta “o id é diferente de 1, de 4, de 7 **e** de não sei?”. A última parte nunca é verdadeira. Tire os vazios da lista:

```sql mostra
SELECT nome
  FROM funcionarios
 WHERE id NOT IN (
       SELECT chefe_id
         FROM funcionarios
        WHERE chefe_id IS NOT NULL);
```
:::

::: confira
Uma tabela tem 100 linhas. Uma consulta com `WHERE valor > 50` devolve 60, e outra com `WHERE valor <= 50` devolve 30. Onde estão as 10 que faltam?
resposta:
Nelas, `valor` é NULL. As duas perguntas dão “não sei”, e a linha fica fora das duas respostas.
:::

## Como reconhecer na questão {#reconhecer}

- **O enunciado cita ausência:** “sem”, “que não têm”, “não informado”. Use `IS NULL`.
- **O enunciado manda deixar de fora os vazios:** use `IS NOT NULL`.
- **Pede um texto ou um zero no lugar do vazio:** use `COALESCE`.
- **A condição é “diferente de” ou “não está em”:** pare e pergunte o que fazer com quem não tem valor.

## Exemplos resolvidos {#exemplos}

::: exemplo Quem não tem chefe
Mostre o nome e o salário de quem não responde a ninguém.

resolucao:
1. **Onde está a informação:** `chefe_id`, em `funcionarios`. “Não responde a ninguém” quer dizer que esse campo está vazio.
2. **O teste:** `chefe_id IS NULL`. Escrever `= NULL` devolveria nada.

```sql mostra
SELECT nome, salario
  FROM funcionarios
 WHERE chefe_id IS NULL;
```
:::

::: exemplo Fora de um setor
Mostre o nome de quem não trabalha no setor 1. Quem ainda não tem setor também conta.

resolucao:
1. A primeira parte é `setor_id <> 1`.
2. Zeca não tem setor. Para ele, a comparação dá NULL e a linha sairia. O enunciado diz que ele conta, então é preciso acrescentar `OR setor_id IS NULL`.

```sql mostra
SELECT nome, setor_id
  FROM funcionarios
 WHERE setor_id <> 1
    OR setor_id IS NULL;
```
:::

## Resumo {#resumo}

- NULL é “não há valor”. Não é zero nem texto vazio.
- Comparar com NULL dá NULL, e o WHERE joga a linha fora sem avisar.
- O teste certo é `IS NULL` ou `IS NOT NULL`.
- `<>` e `NOT IN` esquecem quem está vazio.
- `COALESCE` troca o vazio por outro valor.
- `COUNT(*)` conta tudo. As outras funções pulam os vazios.

## Fontes {#fontes}

- Silberschatz, Korth e Sudarshan, *Database System Concepts*, 7. ed., McGraw-Hill, 2019, seções 3.6, Null Values, e 3.7, Aggregate Functions. [Índice oficial](https://www.db-book.com/toc-dir/toc.pdf)
- Documentação do PostgreSQL, seção 9.2, Comparison Functions and Operators. [Ler](https://www.postgresql.org/docs/current/functions-comparison.html)
- Documentação do SQLite, NULL Handling in SQLite. [Ler](https://www.sqlite.org/nulls.html)
- Documentação do SQLite, SQL Language Expressions, seção 8, com a tabela do IN e do NOT IN quando há NULL. [Ler](https://www.sqlite.org/lang_expr.html#the_in_and_not_in_operators)
- Documentação do SQLite, Built-in Aggregate Functions. [Ler](https://www.sqlite.org/lang_aggfunc.html)
- Universidade Harvard, CS50's Introduction to Databases with SQL, notas da aula 0, parte NULL. [Ler](https://cs50.harvard.edu/sql/notes/0/)
