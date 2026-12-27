---
de: SQL
assunto: Expressões
resumo: Como calcular, arredondar, juntar textos e classificar linhas dentro da própria consulta.
conferida: 2026-12-26
---

## O problema: nem tudo o que se pede está guardado {#problema}

A tabela `itens` guarda a quantidade e o preço de uma unidade. O total da linha não está lá, e não deveria estar: ele é a multiplicação dos dois. Se alguém corrigisse a quantidade e esquecesse o total, o banco ficaria mentindo.

Por isso, o que dá para calcular a gente calcula na consulta. Uma **expressão** é qualquer pedaço de SQL que resulta em um valor: uma conta, um texto montado, uma escolha entre opções.

## Contas {#contas}

Os sinais são `+`, `-`, `*`, `/` e `%`, o resto da divisão. A multiplicação e a divisão vêm antes da soma, como na matemática. Os parênteses mudam a ordem.

```sql mostra
SELECT nome, salario,
       salario * 1.05 AS com_5_por_cento
  FROM funcionarios
 WHERE setor_id = 3;
```

Aumentar 5% é ficar com 100% + 5%, ou seja, multiplicar por 1,05. Dar 10% de desconto é ficar com 90%: multiplicar por 0,90.

::: cuidado Divisão entre inteiros perde a parte quebrada
No SQLite e no PostgreSQL, inteiro dividido por inteiro dá inteiro:

```sql mostra
SELECT 5 / 2   AS inteiro,
       5 / 2.0 AS com_casas;
```

Para calcular uma porcentagem, ponha o decimal **antes** da divisão: `100.0 * certas / total`. Escrever `certas / total * 100` daria 0 sempre que certas fosse menor que total.
:::

## Arredondar {#arredondar}

`ROUND(valor, casas)` arredonda para a quantidade de casas pedida:

```sql mostra
SELECT ROUND(149.9 / 7, 2) AS parcela;
```

Arredonde só no fim, no valor que vai aparecer. Arredondar no meio da conta acumula diferença.

## Juntar textos {#textos}

O sinal `||` cola um texto no outro. Os espaços também precisam ser colados:

```sql mostra
SELECT nome || ', de ' || cidade
       AS pessoa
  FROM clientes
 WHERE cidade IS NOT NULL
 LIMIT 3;
```

Se um dos pedaços for [NULL](sql/null), o resultado inteiro é NULL.

## Escolher entre opções: CASE {#case}

O `CASE` é o “se, senão se, senão” do SQL. Ele testa as condições de cima para baixo e para na **primeira** que der verdadeiro.

::: comando CASE WHEN … THEN … ELSE … END {#case-when}
```sql
CASE WHEN condicao1 THEN valor1
     WHEN condicao2 THEN valor2
     ELSE outro
END
```
representa: Devolve um valor diferente conforme a condição que a linha atende.
letras:
- `WHEN … THEN …` | Se a condição for verdadeira, o resultado é este valor.
- `ELSE outro` | O valor de quem não caiu em nenhuma condição. Sem o ELSE, sai NULL.
- `END` | Fecha o CASE. Esquecê-lo dá erro de sintaxe.
usar: Para criar faixas, traduzir códigos e contar só parte das linhas.
condicoes: A ordem importa, porque a primeira condição verdadeira ganha.
reconhecer: O enunciado traz uma lista de regras: “até 10 é barato, de 10 a 50 é médio”.
relacoes: Dentro de um SUM, vira contagem com condição. Veja em [GROUP BY](sql/group-by).
:::

```sql mostra
SELECT nome, estoque,
  CASE WHEN estoque = 0
       THEN 'em falta'
       WHEN estoque < 20
       THEN 'acabando'
       ELSE 'normal'
  END AS situacao
  FROM produtos
 ORDER BY estoque
 LIMIT 5;
```

O Estojo tem estoque 0, que também é menor que 20. Ele saiu como “em falta” porque essa condição vem primeiro. Com as duas trocadas, ele seria “acabando”.

Isso traz uma facilidade: quando a segunda condição é testada, você já sabe que a primeira falhou. Não precisa escrever `estoque > 0 AND estoque < 20`.

## Pedaços de data {#datas}

As datas do treino são textos, como `2026-03-15`. `substr(dia, 1, 7)` pega 7 letras a partir da primeira e devolve o ano e o mês:

```sql mostra
SELECT id, substr(dia, 1, 7) AS mes
  FROM pedidos
 LIMIT 3;
```

O SQLite também tem `strftime('%Y-%m', dia)`, que faz o mesmo entendendo que aquilo é uma data. Em outros bancos o nome muda. No PostgreSQL, por exemplo, usa-se `to_char`.

::: confira
Quanto dá esta expressão para um produto que custa 8 reais?

```sql
CASE WHEN preco < 50 THEN 'até 50'
     WHEN preco < 10 THEN 'até 10'
     ELSE 'mais' END
```
resposta:
“até 50”. O 8 passa na primeira condição, e o CASE para ali. A segunda nunca é alcançada por ninguém. As faixas precisam ir da mais apertada para a mais larga.
:::

## Como reconhecer na questão {#reconhecer}

- **“Valor total”, “com desconto”, “diferença entre”:** é uma conta na lista do SELECT.
- **“Arredonde para 2 casas”:** `ROUND(…, 2)` por fora de tudo.
- **“Chame a coluna de X”:** `AS x`.
- **Uma lista de faixas ou regras:** `CASE`.
- **“Por mês”, “no formato 2026-01”:** um pedaço da data.

## Exemplos resolvidos {#exemplos}

::: exemplo Tempo de casa em faixas
Mostre o nome de cada cliente e uma coluna chamada “tipo”: “antigo” para quem se cadastrou antes de julho de 2025, “recente” para quem se cadastrou a partir de 2026 e “intermediário” para os outros.

resolucao:
1. A data de cadastro está em `desde`, como texto no formato ano, mês e dia. Comparar os textos funciona.
2. São três faixas. As duas das pontas têm condição simples, e a do meio fica para o ELSE.

```sql mostra
SELECT nome,
  CASE WHEN desde < '2025-07-01'
       THEN 'antigo'
       WHEN desde >= '2026-01-01'
       THEN 'recente'
       ELSE 'intermediário'
  END AS tipo
  FROM clientes;
```
:::

::: exemplo Quanto baixou o preço
Em `itens` está o preço cobrado no dia do pedido. Em `produtos`, o preço de hoje. Para cada item do pedido 2, mostre o nome do produto e em quantos por cento o preço de hoje está acima do cobrado, com 1 casa.

resolucao:
1. São duas tabelas, ligadas por `produto_id`: precisa de [JOIN](sql/inner-join).
2. A variação em por cento é a diferença dividida pelo valor antigo, vezes 100.
3. Os preços já têm casas decimais, então a divisão não perde nada. Mesmo assim, começar por `100.0 *` é um bom hábito.
4. O ROUND vai por fora de tudo.

```sql mostra
SELECT pr.nome,
       ROUND(100.0
         * (pr.preco - i.preco)
         / i.preco, 1) AS subiu
  FROM itens i
  JOIN produtos pr
    ON pr.id = i.produto_id
 WHERE i.pedido_id = 2;
```

Confira o Lápis à mão: foi de 1,00 para 1,20. A diferença é 0,20, e 0,20 dividido por 1,00 é 20%.
:::

## Resumo {#resumo}

- O que dá para calcular não se guarda, se calcula.
- Inteiro dividido por inteiro perde as casas. Ponha um `.0` antes de dividir.
- `ROUND` por fora, só no fim.
- `||` cola textos.
- `CASE` para na primeira condição verdadeira. Sem ELSE, o resto vira NULL.

## Fontes {#fontes}

- Silberschatz, Korth e Sudarshan, *Database System Concepts*, 7. ed., McGraw-Hill, 2019, seção 3.4, Additional Basic Operations. [Índice oficial](https://www.db-book.com/toc-dir/toc.pdf)
- Documentação do SQLite, SQL Language Expressions, seção 7, The CASE expression. [Ler](https://www.sqlite.org/lang_expr.html#the_case_expression)
- Documentação do SQLite, funções `round` e `substr`. [Ler](https://www.sqlite.org/lang_corefunc.html#round)
- Documentação do PostgreSQL, seção 9.19, Conditional Expressions. [Ler](https://www.postgresql.org/docs/current/functions-conditional.html)
- Documentação do PostgreSQL, seção 9.3, Mathematical Functions and Operators. [Ler](https://www.postgresql.org/docs/current/functions-math.html)
