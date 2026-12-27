---
de: SQL
assunto: Chaves
resumo: Como uma linha aponta para outra, onde guardar essa ligação e o que o banco protege por você.
conferida: 2026-12-26
---

## O problema: de quem é este pedido? {#problema}

Imagine a tabela de pedidos com o **nome** do cliente escrito em cada linha. Funciona até aparecer a segunda Ana. Ou até a Ana mudar de nome, e metade dos pedidos ficar com o antigo. Ou até alguém digitar “Ana ” com um espaço no fim.

Um nome serve para gente. Para o banco, cada linha precisa de um identificador que **não se repita** e **não mude**. Com ele, a tabela de pedidos guarda só o número do cliente, e o resto se busca com [JOIN](sql/inner-join).

São duas ideias com nomes parecidos:

- **Chave primária:** o identificador da própria linha.
- **Chave estrangeira:** o identificador de uma linha **de outra tabela**, guardado aqui.

## Chave primária: quem é esta linha {#primaria}

A chave primária é a coluna que identifica a linha. O banco cobra duas coisas: não repete e não fica vazia.

Por que quase toda tabela usa um `id` inventado, e não o CPF ou o e-mail? Porque esses dados vêm do mundo de fora. E-mail muda. CPF pode ser digitado errado e corrigido depois. Se dez tabelas apontam para ele, a correção tem de acontecer em dez lugares. Um número sem significado nenhum não tem motivo para mudar.

O e-mail ainda pode ser único: basta [UNIQUE](sql/criar-tabelas#restricoes). Uma tabela tem uma chave primária só, e quantas colunas únicas forem precisas.

## Chave estrangeira: para quem ela aponta {#estrangeira}

![Quatro tabelas. Pedidos tem cliente_id, que aponta para o id de clientes. Itens tem pedido_id, que aponta para pedidos, e produto_id, que aponta para produtos. Em cada seta há um N do lado de quem aponta e um 1 do lado apontado.](chaves.svg "Cada seta sai da chave estrangeira e chega à chave primária.")

Leia uma seta assim: **muitos** pedidos (N) para **um** cliente (1). O `cliente_id` de cada pedido é o `id` de uma linha de `clientes`.

Guardar o número já permite o JOIN. Mas, se a coluna for só um número, nada impede um pedido do cliente 99, que não existe. Com `REFERENCES`, o banco passa a conferir:

```sql erro
INSERT INTO pedidos
  (cliente_id, dia, situacao)
VALUES (99, '2026-06-01', 'aberto');
```

A proteção vale para os dois lados. Também não dá para apagar uma cliente que tem pedidos:

```sql erro
DELETE FROM clientes
 WHERE id = 1;
```

Essa garantia tem nome: **integridade referencial**. Toda seta chega a algum lugar.

::: comando REFERENCES {#references}
```sql
coluna INTEGER NOT NULL
  REFERENCES outra(id)
  ON DELETE CASCADE
```
representa: Diz que o valor da coluna precisa existir na chave de outra tabela.
letras:
- `NOT NULL` | A ligação é obrigatória. Sem ele, a linha pode não apontar para ninguém.
- `REFERENCES outra(id)` | A tabela e a coluna apontadas. A coluna precisa ser chave primária ou única.
- `ON DELETE CASCADE` | O que fazer se a linha apontada for apagada. É opcional, e o padrão é recusar.
usar: Em toda coluna que guarda o número de uma linha de outra tabela.
condicoes: A tabela apontada precisa existir. O valor pode ser NULL, a menos que haja `NOT NULL`.
reconhecer: “Pertence a”, “aponta para”, “de qual cliente”, “cada X tem um Y”.
relacoes: É a coluna que aparece no ON do [JOIN](sql/inner-join).
:::

::: cuidado O SQLite só confere se você pedir
Por compatibilidade com programas antigos, o SQLite começa com a conferência **desligada**. Cada conexão precisa rodar `PRAGMA foreign_keys = ON`. Este site faz isso em `banco.py`. No PostgreSQL ela está sempre ligada.
:::

## De que lado fica a chave? {#onde}

Faça duas perguntas, uma em cada sentido. Um cliente pode ter vários pedidos? Sim. Um pedido pode ser de vários clientes? Não.

**Um para muitos.** A chave fica do lado do **muitos**: em `pedidos`. O motivo é o espaço: um pedido tem um cliente só, e um número cabe em uma coluna. Ao contrário, a linha da Ana precisaria guardar uma lista de pedidos, e uma célula guarda um valor.

**Muitos para muitos.** Um pedido tem vários produtos, e um produto está em vários pedidos. Nenhum dos lados serve, porque os dois precisariam de lista. A saída é uma **terceira tabela**, com uma linha para cada par. Aqui, é a tabela `itens`.

**Um para um.** Cada funcionário tem um crachá, e cada crachá é de uma pessoa. A chave fica em um dos lados, com `UNIQUE`, para não haver dois crachás da mesma pessoa.

| Um A tem vários B? | Um B tem vários A? | Onde fica a chave |
| sim | não | em B |
| não | sim | em A |
| sim | sim | em uma terceira tabela, com as duas |
| não | não | em um dos dois, com `UNIQUE` |

## A chave de duas colunas {#composta}

Quem identifica uma linha de `itens`? O pedido não serve, porque se repete: ele tem vários itens. O produto também se repete. O que não se repete é o **par**: o mesmo produto não aparece duas vezes no mesmo pedido.

```sql
CREATE TABLE itens (
  pedido_id INTEGER NOT NULL
    REFERENCES pedidos(id),
  produto_id INTEGER NOT NULL
    REFERENCES produtos(id),
  quantidade INTEGER NOT NULL,
  PRIMARY KEY
    (pedido_id, produto_id)
);
```

A chave composta vai no fim, como regra da tabela. Escrever `PRIMARY KEY` em cada uma das colunas não funciona: a tabela só pode ter uma chave, e aqui ela é o par.

A quantidade e o preço pago ficam nesta tabela porque não são do pedido nem do produto. São **do encontro** dos dois.

## A tabela que aponta para ela mesma {#mesma}

A chefe de uma funcionária também é funcionária. Então `chefe_id` aponta para o `id` da própria tabela. Na consulta, use a tabela duas vezes, com dois apelidos: um para quem é chefiado, outro para quem chefia.

```sql mostra
SELECT c.nome AS chefia,
       COUNT(*) AS equipe
  FROM funcionarios f
  JOIN funcionarios c
    ON c.id = f.chefe_id
 GROUP BY c.id, c.nome;
```

## O que fazer quando a linha apontada some {#apagar}

Pergunte: **a linha que aponta faz sentido sozinha?**

| Escreva | Ao apagar a apontada | Bom para |
| nada | o banco recusa | não perder dados sem querer |
| `ON DELETE CASCADE` | as que apontam vão junto | partes que não existem sem o todo |
| `ON DELETE SET NULL` | elas ficam, com a chave vazia | uma ligação opcional |

```sql mostra
CREATE TABLE turmas (
  id INTEGER PRIMARY KEY, nome TEXT
);
CREATE TABLE avisos (
  id INTEGER PRIMARY KEY,
  texto TEXT,
  turma_id INTEGER
    REFERENCES turmas(id)
    ON DELETE CASCADE
);
INSERT INTO turmas VALUES
  (1, 'Manhã'), (2, 'Tarde');
INSERT INTO avisos VALUES
  (1, 'Prova', 1), (2, 'Feira', 2),
  (3, 'Trabalho', 1);

DELETE FROM turmas WHERE id = 1;
SELECT * FROM avisos;
```

Um comando apagou três linhas, em duas tabelas. O `CASCADE` é prático e merece respeito: ele pode seguir de tabela em tabela. Na dúvida, não escreva nada. O banco recusa, e você decide.

::: confira
De que lado fica a chave, ou é preciso uma terceira tabela?

1. Um professor dá várias turmas. Cada turma tem um professor.
2. Um filme tem vários atores. Um ator faz vários filmes.
3. Um país tem uma capital. Uma capital é de um país.
resposta:
1. Em `turmas`: `professor_id`. É o lado do muitos.
2. Terceira tabela, `elenco`, com `filme_id` e `ator_id`. O nome do personagem ficaria nela, porque é do encontro.
3. Um para um. Pode ser `pais_id UNIQUE` em `capitais`, ou só uma coluna `capital` em `paises`, se da capital só interessa o nome.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | Faça |
| cada X **tem um** Y, e Y tem vários X | `y_id` na tabela X |
| um X pode ter vários Y, **e** um Y vários X | terceira tabela com as duas chaves |
| o mesmo par não pode se repetir | `PRIMARY KEY (x_id, y_id)` |
| opcional, pode não ter | a chave sem `NOT NULL` |
| ao apagar X, apague os Y | `ON DELETE CASCADE` |
| o chefe, a categoria-mãe, a resposta de um comentário | chave para a própria tabela |

## Exemplos resolvidos {#exemplos}

::: exemplo Fornecedores de cada produto
Um produto pode ser comprado de vários fornecedores, e um fornecedor vende vários produtos. Cada um cobra um preço pelo mesmo produto. Desenhe as tabelas.

resolucao:
1. **As duas perguntas:** um produto tem vários fornecedores? Sim. Um fornecedor tem vários produtos? Sim. É muitos para muitos: terceira tabela.
2. **De quem é o preço de custo?** Não é do produto, porque varia com o fornecedor. Não é do fornecedor, porque varia com o produto. É do par, então fica na terceira tabela.
3. **A chave** é o par. O mesmo fornecedor não aparece duas vezes para o mesmo produto.

```sql mostra
CREATE TABLE fornecedores (
  id   INTEGER PRIMARY KEY,
  nome TEXT NOT NULL
);
CREATE TABLE ofertas (
  produto_id INTEGER NOT NULL
    REFERENCES produtos(id),
  fornecedor_id INTEGER
    NOT NULL REFERENCES
    fornecedores(id),
  custo REAL NOT NULL
    CHECK (custo > 0),
  PRIMARY KEY
    (produto_id, fornecedor_id)
);
INSERT INTO fornecedores VALUES
  (1, 'Papéis do Norte'),
  (2, 'Tudo Escolar');
INSERT INTO ofertas VALUES
  (1, 1, 15.0), (1, 2, 13.5),
  (7, 1, 28.0);

SELECT p.nome,
       f.nome AS fornecedor,
       o.custo
  FROM ofertas o
  JOIN produtos p
    ON p.id = o.produto_id
  JOIN fornecedores f
    ON f.id = o.fornecedor_id
 ORDER BY p.nome, o.custo;
```
:::

::: exemplo As tabelas deste site
Este é um pedaço do banco que guarda o seu plano de estudos, do arquivo `estudos/migracoes/001_inicio.sql`. Desenhe as setas e diga o que acontece ao apagar uma trilha, um conteúdo e uma tarefa.

```sql
CREATE TABLE conteudos (
  id INTEGER PRIMARY KEY,
  trilha_id INTEGER
    REFERENCES trilhas(id)
    ON DELETE CASCADE,
  …
);
CREATE TABLE tarefas (
  id INTEGER PRIMARY KEY,
  conteudo_id INTEGER
    REFERENCES conteudos(id)
    ON DELETE SET NULL,
  …
);
CREATE TABLE sessoes (
  id INTEGER PRIMARY KEY,
  tarefa_id INTEGER NOT NULL
    REFERENCES tarefas(id)
    ON DELETE CASCADE,
  …
);
```

resolucao:
1. **As setas:** `sessoes` aponta para `tarefas`, que aponta para `conteudos`, que aponta para `trilhas`. Uma trilha tem muitos conteúdos, um conteúdo tem muitas tarefas, e uma tarefa tem muitas sessões de cronômetro.
2. **Apagar uma trilha:** os conteúdos vão junto. “GROUP BY” como assunto da trilha de SQL não faz sentido sem a trilha.
3. **Apagar um conteúdo:** as tarefas **ficam**, com `conteudo_id` vazio. O bloco de estudo aconteceu, e o tempo gasto nele é história. Perder isso seria pior do que ficar sem a ligação.
4. **Apagar uma tarefa:** as sessões vão junto, porque só medem o tempo daquela tarefa. Repare no `NOT NULL`: sessão sem tarefa não pode existir, então `SET NULL` nem seria possível.

São três decisões, e nenhuma é obrigatória pelo SQL. Cada uma responde à mesma pergunta: a linha que aponta faz sentido sozinha?
:::

## Resumo {#resumo}

- Chave primária identifica a linha. Chave estrangeira guarda o identificador de uma linha de outra tabela.
- Prefira um `id` sem significado: ele não tem motivo para mudar.
- Um para muitos: a chave fica no lado do muitos. Muitos para muitos: terceira tabela, com o par como chave.
- `REFERENCES` não deixa apontar para o nada nem apagar quem ainda é usado.
- `CASCADE` leva junto, `SET NULL` solta, e sem nada o banco recusa.

## Fontes {#fontes}

- Silberschatz, Korth e Sudarshan, *Database System Concepts*, 7. ed., McGraw-Hill, 2019, seções 2.3, Keys, 4.4, Integrity Constraints, e 6.4, Mapping Cardinalities. [Índice oficial](https://www.db-book.com/toc-dir/toc.pdf)
- Documentação do PostgreSQL, seções 5.5.4, Primary Keys, e 5.5.5, Foreign Keys, com o critério para escolher o ON DELETE. [Ler](https://www.postgresql.org/docs/current/ddl-constraints.html#DDL-CONSTRAINTS-FK)
- Documentação do SQLite, SQLite Foreign Key Support, sobre a conferência que começa desligada. [Ler](https://www.sqlite.org/foreignkeys.html)
- Universidade Harvard, CS50's Introduction to Databases with SQL, notas da aula 1, partes Entity Relationship Diagrams e Keys. [Ler](https://cs50.harvard.edu/sql/notes/1/)
