---
de: Discreta
assunto: Estruturas algébricas
resumo: O que faz de um conjunto com uma operação um semigrupo, um monoide ou um grupo, e como testar cada exigência.
conferida: 2026-12-26
---

## Somar números e juntar palavras {#problema}

Some 2, 3 e 4. Tanto faz começar por $2 + 3$ ou por $3 + 4$. Agora junte “gu”, “arda” e “chuva”. Também tanto faz por onde começar: dá “guardachuva”.

Isso parece óbvio, e é o que permite a um computador somar um bilhão de números depressa: ele divide a lista em pedaços, manda cada um para uma máquina e junta os resultados. Só funciona porque a ordem dos **parênteses** não importa. Com a subtração daria errado: $(5 - 3) - 1 = 1$, e $5 - (3 - 1) = 3$.

A álgebra estuda isso em geral. Em vez de provar tudo de novo para cada tipo de coisa, ela pergunta: **que regras esta operação cumpre?** Quem cumpre as mesmas regras se comporta igual, sejam números, palavras, matrizes ou giros de um cubo mágico.

## Uma operação em um conjunto {#operacao}

Uma **operação** em um conjunto $A$ pega dois elementos de $A$ e devolve um elemento **de $A$**. Essa última parte tem nome: o conjunto é **fechado** para a operação.

- A soma é uma operação nos naturais: natural mais natural é natural.
- A subtração **não** é: $2 - 5$ sai dos naturais. Nos inteiros, já é.
- A divisão não é uma operação nos inteiros: $1 / 2$ sai deles.

Para falar de uma operação qualquer, usa-se o sinal $*$. Leia sempre a definição: em um exercício, $a * b$ pode querer dizer $a + b - 3$.

## As quatro exigências {#propriedades}

::: formula As propriedades de uma operação {#quatro}
$$
\begin{aligned}
& (a * b) * c = a * (b * c) \\
& a * e = e * a = a \\
& a * a' = a' * a = e \\
& a * b = b * a
\end{aligned}
$$
representa: Na ordem: **associativa**, existência do **neutro**, existência do **inverso** e **comutativa**.
letras:
- $a$, $b$, $c$ | elementos quaisquer do conjunto
- $*$ | a operação
- $e$ | o neutro: **um só**, que serve para todos
- $a'$ | o inverso de $a$: cada elemento tem o seu
usar: Para classificar a estrutura.
condicoes: Só faz sentido testar depois de conferir que a operação é fechada.
reconhecer: “Verifique se é grupo”, “tem elemento neutro?”, “é abeliano?”.
relacoes: Na soma, o neutro é 0 e o inverso é o oposto, $-a$. No produto, o neutro é 1 e o inverso é $1/a$.
:::

::: cuidado Associativa não é comutativa
A **associativa** é sobre os parênteses, e a ordem dos elementos fica a mesma. A **comutativa** é sobre a ordem. Juntar palavras é associativo e não é comutativo: “guarda” + “chuva” não é “chuva” + “guarda”.
:::

## A escada {#escada}

::: conceito Semigrupo, monoide e grupo {#estruturas}
```texto
semigrupo: fechada, associativa
monoide:   + neutro
grupo:     + inverso de todos
abeliano:  + comutativa
```
representa: Uma escada. Cada degrau exige tudo o que veio antes e mais uma coisa.
letras:
- `fechada` | o resultado não sai do conjunto
- `associativa` | os parênteses podem mudar de lugar
- `neutro` | existe um elemento que não muda ninguém
- `inverso` | cada elemento tem quem o desfaça
- `comutativa` | a ordem dos dois não importa
usar: Suba um degrau por vez e pare no primeiro que falhar.
condicoes: Depende do conjunto **e** da operação. O mesmo conjunto com outra operação é outra estrutura.
reconhecer: “Que estrutura algébrica é $(A, *)$?”.
relacoes: Em um grupo, toda equação $a * x = b$ tem exatamente uma solução: $x = a' * b$.
:::

| Conjunto e operação | Para em | O que falta |
|---|---|---|
| inteiros positivos, + | semigrupo | o 0 não está lá |
| naturais com 0, + | monoide | o 2 não tem oposto |
| inteiros, + | grupo abeliano | nada |
| inteiros, × | monoide | só 1 e −1 têm inverso |
| reais sem o 0, × | grupo abeliano | nada |
| textos, juntar | monoide | o neutro é o texto vazio, e não dá para “desjuntar” |
| matrizes $2 \times 2$, com × | monoide | as de determinante 0 não têm inversa |
| inteiros, − | nem semigrupo | não é associativa |

## Ler a tabela {#tabela}

Em um conjunto pequeno, a operação cabe em uma tabela. Esta é a do **produto módulo 5**, com 1, 2, 3 e 4:

| × mod 5 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| 1 | 1 | 2 | 3 | 4 |
| 2 | 2 | 4 | 1 | 3 |
| 3 | 3 | 1 | 4 | 2 |
| 4 | 4 | 3 | 2 | 1 |

O que se vê nela:

- **Fechada:** não aparece nenhum elemento de fora.
- **Neutro:** a linha e a coluna dele repetem o cabeçalho. É o 1.
- **Inversos:** procure o neutro dentro da tabela. O 1 aparece no cruzamento de 2 com 3, então um é o inverso do outro. O 4 é o inverso dele mesmo.
- **Comutativa:** a tabela é um espelho em volta da diagonal.
- **Associativa:** **não se vê** na tabela. Justifique por outro caminho: aqui, ela vem da associativa do produto comum.

É um grupo abeliano. Em um grupo, cada linha tem **todos** os elementos, sem repetir nenhum. Se alguma repete, não é grupo.

## Fatos que valem em qualquer grupo {#fatos}

A vantagem de trabalhar com as regras é provar uma vez só. Estas provas valem para números, matrizes e o que mais for grupo:

**O neutro é único.** Suponha dois, $e$ e $f$. Então $e = e * f$, porque $f$ é neutro. E $e * f = f$, porque $e$ é neutro. Logo, $e = f$.

**Pode-se cortar.** Se $a * b = a * c$, opere $a'$ pela esquerda nos dois lados: $a' * a * b = a' * a * c$, e sobra $b = c$.

**O inverso de um produto troca a ordem:** $(a * b)' = b' * a'$. Confira: $(a * b) * (b' * a') = a * e * a' = e$. É a regra da meia e do sapato, a mesma das [funções](discreta/funcoes#inversa) e das [matrizes](discreta/matrizes#inversa).

**Subgrupo** é um pedaço do grupo que, com a mesma operação, também é grupo. Basta conferir três coisas: tem o neutro, é fechado, e o inverso de cada um está lá. Os pares são um subgrupo dos inteiros com a soma. Os ímpares não: falta o 0, e $1 + 1$ não é ímpar.

::: confira
Os números de 0 a 5, com a soma módulo 6, formam um grupo? E os de 1 a 5, com o produto módulo 6?
resposta:
O primeiro **sim**: o neutro é 0, e o inverso de $a$ é $6 - a$. O 2 e o 4 se desfazem, e o 3 desfaz a si mesmo. O segundo **não**: nem é fechado, porque $2 \cdot 3 = 6$ dá 0, que não está no conjunto. Com o produto, dá certo quando o módulo é **primo**.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “que estrutura é?” | [a escada](#estruturas), um degrau por vez |
| “prove que é associativa” | calcule $(a * b) * c$ e $a * (b * c)$ com letras, e compare |
| “ache o neutro” | resolva $a * e = a$. O $e$ não pode depender de $a$ |
| “ache o inverso” | resolva $a * a' = e$, e confira se o $a'$ está no conjunto |
| “mostre que não é” | um exemplo com números basta |
| uma tabela pronta | [neutro, inversos, espelho](#tabela) |
| “é subgrupo?” | [neutro, fechado, inversos](#fatos) |

## Exemplos resolvidos {#exemplos}

::: exemplo Uma soma com desconto
Nos inteiros, $a * b = a + b - 3$. Que estrutura é?
resolucao:
**Fechada: sim.** Somar e subtrair inteiros dá inteiro.

**Associativa: sim.**

- $(a * b) * c = (a + b - 3) + c - 3 = a + b + c - 6$
- $a * (b * c) = a + (b + c - 3) - 3 = a + b + c - 6$

**Neutro.** Resolva $a + e - 3 = a$: dá $e = 3$. Ele serve para todo $a$. O neutro não é 0!

**Inverso.** Resolva $a + a' - 3 = 3$: dá $a' = 6 - a$, que é inteiro. **Confira** com o 10: o inverso é $-4$, e $10 + (-4) - 3 = 3$, o neutro.

**Comutativa: sim,** porque $a + b = b + a$.

É um **grupo abeliano**.
:::

::: exemplo Quase um grupo
Nos inteiros, $a * b = a + b + ab$. Que estrutura é?
resolucao:
**Fechada: sim.**

**Associativa.** Um atalho: $a * b = (a + 1)(b + 1) - 1$. Então $(a * b) * c$ e $a * (b * c)$ dão os dois $(a + 1)(b + 1)(c + 1) - 1$. **Sim.**

**Neutro.** $a + e + ae = a$ pede $e(1 + a) = 0$ para todo $a$. Então $e = 0$.

**Inverso.** $a + a' + aa' = 0$ dá $a' = \frac{-a}{1 + a}$. Com $a = 1$, seria $-\frac{1}{2}$, que não é inteiro. **Falha.**

Para no **monoide**, e é comutativo. Só 0 e −2 têm inverso.
:::

::: exemplo Uma que nem começa
Nos inteiros, $a * b = 2a + b$. Que estrutura é?
resolucao:
1. **Fechada: sim.**
2. **Associativa?** Teste com 1, 1 e 1:
   - $(1 * 1) * 1 = 3 * 1 = 7$
   - $1 * (1 * 1) = 1 * 3 = 5$

**Não é associativa**, então **nem semigrupo** é. Um exemplo encerra a questão.

Antes de tentar provar a associativa com letras, gaste dez segundos com um teste desses. Evite o 0, que esconde falhas: com $a = 0$, os dois lados dão sempre o mesmo.
:::

::: exemplo O maior dos dois
A operação “o maior dos dois números”, nos naturais com o 0 e nos inteiros. Que estrutura é em cada um?
resolucao:
**Fechada e associativa,** nos dois: o maior dos três é o mesmo, qualquer que seja a dupla que se compara antes.

**Neutro nos naturais:** o maior entre $a$ e 0 é $a$. O **0** é neutro. **Neutro nos inteiros:** teria que ser menor que todos, e não existe o menor inteiro.

**Inverso nos naturais:** o maior entre 5 e alguém teria que ser 0. Impossível.

**Resposta:** nos naturais, **monoide** comutativo. Nos inteiros, só **semigrupo**. O conjunto muda a resposta.
:::

::: exemplo Uma tabela com letras
Que estrutura tem $\{p, q, r, s\}$ com esta tabela, sabendo que ela é associativa?

| $*$ | $p$ | $q$ | $r$ | $s$ |
|---|---|---|---|---|
| $p$ | $q$ | $r$ | $s$ | $p$ |
| $q$ | $r$ | $s$ | $p$ | $q$ |
| $r$ | $s$ | $p$ | $q$ | $r$ |
| $s$ | $p$ | $q$ | $r$ | $s$ |
resolucao:
1. **Fechada:** só aparecem $p$, $q$, $r$ e $s$.
2. **Neutro:** a linha que repete o cabeçalho é a do $s$, e a coluna do $s$ também repete. O neutro é **$s$**.
3. **Inversos:** procure o $s$ na tabela. $p * r = s$ e $r * p = s$: $p$ e $r$ se desfazem. $q * q = s$: o $q$ desfaz a si mesmo.
4. **Comutativa:** a tabela é um espelho.

**Grupo abeliano.** Trocando $s, p, q, r$ por 0, 1, 2, 3, é a soma módulo 4 com outros nomes: $p * p = q$ é $1 + 1 = 2$. Quando só os nomes mudam, os grupos se dizem **isomorfos**.
:::

## Resumo {#resumo}

- Fechada: o resultado fica no conjunto. Confira antes de tudo.
- Semigrupo: associativa. Monoide: mais o neutro. Grupo: mais o inverso de todos. Abeliano: mais a comutativa.
- Suba a escada e pare no primeiro degrau que falhar.
- Neutro: resolva $a * e = a$. Inverso: resolva $a * a' = e$, e veja se está no conjunto.
- Na tabela se vê tudo, menos a associativa.
- Em um grupo, pode-se cortar, e $(a * b)' = b' * a'$.

## Fontes {#fontes}

- Doerr e Levasseur, *Applied Discrete Structures*, seções [11.1](https://discretemath.org/ads/s-Operations.html) (operações), [11.2](https://discretemath.org/ads/s-algebraic-systems.html) (sistemas algébricos), [11.3](https://discretemath.org/ads/s-general-properties-of-groups.html) (propriedades dos grupos), [11.4](https://discretemath.org/ads/s-gcds-and-zsubn.html) (inteiros módulo $n$), [11.5](https://discretemath.org/ads/s-Subsystems.html) (subgrupos), [11.7](https://discretemath.org/ads/s-isomorphisms.html) (isomorfismos) e [14.1](https://discretemath.org/ads/s-Monoids.html) (monoides).
- James Aspnes, notas de aula de Yale, [Algebraic Structures](https://cs.yale.edu/homes/aspnes/pinewiki/AlgebraicStructures.html): semigrupos, monoides e grupos. É uma cópia antiga, com algumas fórmulas quebradas.
- Python, documentação de [`functools.reduce`](https://docs.python.org/3/library/functools.html#functools.reduce): juntar uma lista com uma operação, com o neutro como valor inicial.
