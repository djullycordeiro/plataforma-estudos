---
de: SQL
assunto: Criar tabelas
resumo: Como transformar uma descrição em uma tabela com tipos certos e regras que o banco cobra sozinho.
conferida: 2026-12-26
---

## O problema: a tabela ainda não existe {#problema}

Até aqui as tabelas já estavam prontas. Alguém decidiu quais colunas elas teriam, o que cabe em cada uma e o que é proibido. Agora é a sua vez.

A papelaria quer guardar os fornecedores: nome, e-mail, prazo de entrega em dias e país. Antes de escrever, responda a três perguntas:

1. **Uma linha é o quê?** Aqui, um fornecedor.
2. **Que colunas ela tem, e de que tipo?** Texto, número inteiro, número com vírgula?
3. **O que não pode acontecer?** Fornecedor sem nome, prazo negativo, dois com o mesmo e-mail.

A terceira é a que mais se esquece, e é a mais importante. Uma regra que vive só na cabeça de quem digita é quebrada na primeira pressa. Uma regra escrita na tabela vale para todo mundo, inclusive para um programa com defeito.

## O primeiro CREATE TABLE {#primeiro}

Comece só com nomes e tipos:

```sql
CREATE TABLE fornecedores (
  id    INTEGER,
  nome  TEXT,
  email TEXT,
  prazo INTEGER,
  pais  TEXT
);
```

Lê-se: “crie a tabela fornecedores, com estas cinco colunas”. Cada coluna é **nome e tipo**, separadas por vírgula. A última não leva vírgula: é o erro de digitação mais comum aqui.

## Que tipo escolher {#tipos}

O tipo diz o que a coluna guarda e o que dá para fazer com ela.

| O dado | No SQLite | No PostgreSQL |
| contagem, idade, id | `INTEGER` | `integer` |
| medida com casas decimais | `REAL` | `double precision` |
| dinheiro | centavos em `INTEGER` | `numeric(10, 2)` |
| nome, código, CEP, telefone | `TEXT` | `text` |
| data | `TEXT`, como `'2026-06-01'` | `date` |
| sim ou não | `INTEGER`, 0 ou 1 | `boolean` |

Duas escolhas pedem explicação.

**Telefone e CEP são texto.** Têm dígitos, mas não são quantidades: ninguém soma dois CEPs. Guardado como número, o CEP 01310 perderia o zero da frente.

**Dinheiro não combina com `REAL`.** Esse tipo guarda números em binário, e 0,1 em binário é uma dízima, como 1/3 na nossa escrita. O computador arredonda, e a sobra aparece:

```sql mostra
SELECT 0.1 + 0.2 = 0.3 AS igual,
       10 + 20 = 30 AS centavos;
```

A resposta 0 quer dizer falso. As tabelas de treino usam `REAL` no preço para o exercício ficar simples. Em um sistema de verdade, guarde centavos em um inteiro ou use um tipo decimal exato.

::: cuidado O SQLite aceita texto em coluna de número
Nos outros bancos, o tipo é uma regra. No SQLite, é uma preferência: ele converte o que der e guarda o resto como veio.

```sql mostra
CREATE TABLE teste (n INTEGER);
INSERT INTO teste
VALUES ('10'), ('dez');
SELECT n, typeof(n) AS guardou
  FROM teste;
```

Para ele cobrar o tipo como os outros, escreva `STRICT` depois do último parêntese do CREATE TABLE.
:::

## As regras: restrições {#restricoes}

Uma **restrição** é uma condição que toda linha precisa cumprir. Ela vem depois do tipo:

| Restrição | Garante que |
| `PRIMARY KEY` | a coluna identifica a linha: não repete e não fica vazia |
| `NOT NULL` | o valor é obrigatório |
| `UNIQUE` | não há duas linhas com o mesmo valor |
| `CHECK (condição)` | a condição não pode dar falso |
| `DEFAULT valor` | se ninguém informar, entra este valor |
| `REFERENCES tabela(id)` | o valor existe na outra tabela, assunto de [Chaves](sql/chaves) |

O `DEFAULT` não proíbe nada: só preenche. Os outros recusam a linha.

Agora a tabela de verdade:

```sql mostra
CREATE TABLE fornecedores (
  id    INTEGER PRIMARY KEY,
  nome  TEXT NOT NULL,
  email TEXT UNIQUE,
  prazo INTEGER NOT NULL
        CHECK (prazo > 0),
  pais  TEXT NOT NULL
        DEFAULT 'Brasil'
);
INSERT INTO fornecedores
       (nome, prazo)
VALUES ('Papéis do Norte', 7);
SELECT * FROM fornecedores;
```

Só o nome e o prazo foram informados. O `id` saiu sozinho, porque no SQLite uma coluna `INTEGER PRIMARY KEY` recebe o próximo número. O país veio do `DEFAULT`. O e-mail ficou NULL, porque nada o obriga.

::: comando CREATE TABLE {#create-table}
```sql
CREATE TABLE nome (
  coluna TIPO restrições,
  coluna TIPO restrições,
  regra da tabela
);
```
representa: Cria uma tabela vazia com as colunas, os tipos e as regras descritos.
letras:
- `coluna TIPO` | O nome e o que ela guarda.
- `restrições` | As regras daquela coluna, uma depois da outra, sem vírgula entre elas.
- `regra da tabela` | Uma regra que envolve mais de uma coluna. Vem no fim, como se fosse outra coluna.
usar: Quando há um tipo novo de coisa para guardar, que não é uma característica do que já existe.
condicoes: O nome não pode estar em uso. `CREATE TABLE IF NOT EXISTS` não faz nada se ela já existir.
reconhecer: “Crie a tabela X com estas colunas”, “modele”, “proponha um esquema”.
relacoes: Para mudar uma tabela que já tem dados, [ALTER TABLE](sql/mudar-tabelas).
:::

## Ver a regra funcionar {#testar}

Uma regra que você nunca viu recusar pode estar escrita errado. Teste com uma linha que **deveria** ser barrada:

```sql erro
CREATE TABLE fornecedores (
  id    INTEGER PRIMARY KEY,
  nome  TEXT NOT NULL,
  prazo INTEGER NOT NULL
        CHECK (prazo > 0)
);
INSERT INTO fornecedores
       (nome, prazo)
VALUES ('Papéis do Norte', 0);
```

A mensagem diz qual regra foi quebrada. Leia os erros assim:

| Mensagem | O que houve |
| `NOT NULL constraint failed: fornecedores.nome` | faltou um valor obrigatório |
| `UNIQUE constraint failed: fornecedores.email` | esse valor já existe |
| `CHECK constraint failed: prazo > 0` | a condição deu falso |
| `FOREIGN KEY constraint failed` | aponta para uma linha que não existe |

::: cuidado O CHECK deixa o NULL passar
`CHECK (prazo > 0)` só recusa quando a condição dá **falso**. Com o prazo vazio, `NULL > 0` dá NULL, que não é falso, e a linha entra. Se a coluna é obrigatória, escreva `NOT NULL` também.

Há outra surpresa, só do SQLite: uma chave primária de **texto** aceita NULL, por um defeito antigo que ele manteve de propósito. Escreva `TEXT PRIMARY KEY NOT NULL`.
:::

## Uma regra com duas colunas {#duas-colunas}

A promoção não pode terminar antes de começar. A regra compara duas colunas, então não pertence a nenhuma delas. Ela vai no fim, separada por vírgula:

```sql erro
CREATE TABLE promocoes (
  nome   TEXT NOT NULL,
  inicio TEXT NOT NULL,
  fim    TEXT NOT NULL,
  CHECK (fim >= inicio)
);
INSERT INTO promocoes VALUES
  ('Volta às aulas',
   '2026-02-10', '2026-01-10');
```

Comparar texto funcionou porque a data está em ano-mês-dia: nesse formato, a ordem alfabética é a ordem do tempo.

::: confira
Qual restrição resolve cada pedido?

1. O CPF não pode se repetir, e toda pessoa tem um.
2. O estoque nunca fica negativo.
3. A situação só pode ser “aberto”, “pago” ou “cancelado”, e começa em “aberto”.
resposta:
1. `UNIQUE NOT NULL`. Só `UNIQUE` deixaria várias pessoas com o CPF vazio, porque dois NULL não contam como repetidos.
2. `CHECK (estoque >= 0)`, junto com `NOT NULL`.
3. `NOT NULL DEFAULT 'aberto' CHECK (situacao IN ('aberto', 'pago', 'cancelado'))`.
:::

## Como reconhecer na questão {#reconhecer}

Traduza o enunciado palavra por palavra:

| O enunciado diz | Escreva |
| identifica, código único da linha | `PRIMARY KEY` |
| obrigatório, sempre tem | `NOT NULL` |
| pode ficar vazio, opcional | nada: o padrão já é aceitar NULL |
| não pode repetir | `UNIQUE` |
| só aceita de A a B, entre, no máximo | `CHECK (coluna BETWEEN A AND B)` |
| vale X quando ninguém informa | `DEFAULT X` |
| aponta para, pertence a | `REFERENCES tabela(id)` |

## Exemplos resolvidos {#exemplos}

::: exemplo Da descrição à tabela
“Registramos cada entrega. Ela é de um pedido, tem um código de rastreio que não se repete, um peso em gramas maior que zero e a data de saída. A data de chegada só existe depois. Se ninguém disser a transportadora, é a própria loja.”

resolucao:
1. **Uma linha é** uma entrega. A tabela se chama `entregas`.
2. **Colunas e tipos:** pedido (inteiro, aponta para `pedidos`), rastreio (texto), peso (inteiro, em gramas), saída e chegada (datas em texto), transportadora (texto).
3. **Regras:** “de um pedido”: obrigatório e com `REFERENCES`. “Não se repete”: `UNIQUE`. “Maior que zero”: `CHECK`. “Só existe depois”: pode ser NULL. “Se ninguém disser”: `DEFAULT`.
4. **Uma regra que ninguém falou:** a chegada não vem antes da saída. Vale perguntar e escrever.

```sql mostra
CREATE TABLE entregas (
  id INTEGER PRIMARY KEY,
  pedido_id INTEGER NOT NULL
    REFERENCES pedidos(id),
  rastreio TEXT NOT NULL UNIQUE,
  peso INTEGER NOT NULL
    CHECK (peso > 0),
  saida TEXT NOT NULL,
  chegada TEXT,
  empresa TEXT NOT NULL
    DEFAULT 'a loja',
  CHECK (chegada >= saida)
);
INSERT INTO entregas
  (pedido_id, rastreio,
   peso, saida)
VALUES (8, 'BR-001',
        900, '2026-04-07');
SELECT rastreio, chegada,
       empresa
  FROM entregas;
```

O `CHECK (chegada >= saida)` não atrapalha enquanto a chegada está vazia: dá NULL, e NULL passa. Aqui esse comportamento ajuda.
:::

::: exemplo Achar os defeitos de uma tabela
Alguém escreveu isto para guardar as notas dos alunos. O que dá errado no uso?

```sql
CREATE TABLE notas (
  aluno      TEXT,
  disciplina TEXT,
  nota       TEXT
);
```

resolucao:
1. **Nota como texto.** `'10' < '9'` é verdadeiro, porque a comparação de textos olha a primeira letra. Ordenar e achar a maior nota sairia errado. Troque por `REAL` ou `INTEGER`.
2. **Tudo pode ser vazio.** Uma nota sem aluno não serve para nada: `NOT NULL` nas três.
3. **Nota 11 entra.** Falta `CHECK (nota BETWEEN 0 AND 10)`.
4. **A mesma nota pode ser lançada duas vezes.** Se cada aluno tem uma nota por disciplina, quem não pode repetir é o **par**: `UNIQUE (aluno, disciplina)`.
5. **Aluno pelo nome.** Duas pessoas podem se chamar Ana. O certo é apontar para uma tabela de alunos, assunto de [Chaves](sql/chaves).

```sql mostra
SELECT '10' < '9' AS texto,
        10 < 9 AS numero;
```
:::

## Resumo {#resumo}

- Antes de escrever: uma linha é o quê, que colunas e tipos, o que não pode acontecer.
- Código, CEP e telefone são texto. Dinheiro vai em centavos inteiros ou em um tipo decimal exato.
- `NOT NULL` obriga, `UNIQUE` não deixa repetir, `CHECK` testa, `DEFAULT` preenche.
- `CHECK` não barra NULL: some um `NOT NULL`.
- Teste cada regra com uma linha que deveria ser recusada.

## Fontes {#fontes}

- Silberschatz, Korth e Sudarshan, *Database System Concepts*, 7. ed., McGraw-Hill, 2019, seção 3.2, SQL Data Definition. [Índice oficial](https://www.db-book.com/toc-dir/toc.pdf)
- Documentação do PostgreSQL, seções 5.1, Table Basics, [aqui](https://www.postgresql.org/docs/current/ddl-basics.html), 5.2, Default Values, [aqui](https://www.postgresql.org/docs/current/ddl-default.html), e 5.5, Constraints, [aqui](https://www.postgresql.org/docs/current/ddl-constraints.html)
- Documentação do SQLite, CREATE TABLE, sobre as restrições e sobre NULL em chave primária. [Ler](https://www.sqlite.org/lang_createtable.html)
- Documentação do SQLite, Datatypes In SQLite, [aqui](https://www.sqlite.org/datatype3.html), e STRICT Tables, [aqui](https://www.sqlite.org/stricttables.html)
- Universidade Harvard, CS50's Introduction to Databases with SQL, notas da aula 2, partes CREATE TABLE, Type Affinities e Column Constraints. [Ler](https://cs50.harvard.edu/sql/notes/2/)
