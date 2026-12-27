---
de: Discreta
assunto: Matrizes
resumo: Tabelas de números com contas próprias. Como somar, como multiplicar e por que o produto não é o que parece.
conferida: 2026-12-26
---

## Duas listas, duas lojas {#problema}

Você precisa comprar material em duas viagens e pode escolher entre duas lojas:

| Lista | Cadernos | Canetas |
|---|---|---|
| 1 | 2 | 3 |
| 2 | 1 | 5 |

| Preço, em reais | Loja A | Loja B |
|---|---|---|
| Caderno | 10 | 9 |
| Caneta | 2 | 3 |

Quanto custa cada lista em cada loja? A lista 1, na loja A: $2 \cdot 10 + 3 \cdot 2 = 26$. São quatro contas assim, e o resultado é outra tabela:

$$ \begin{pmatrix} 2 & 3 \\ 1 & 5 \end{pmatrix} \begin{pmatrix} 10 & 9 \\ 2 & 3 \end{pmatrix} = \begin{pmatrix} 26 & 27 \\ 20 & 24 \end{pmatrix} $$

Você acabou de multiplicar duas **matrizes**. A regra do produto parece estranha quando aparece sem motivo. O motivo é este: linha da primeira com coluna da segunda, multiplicando o que combina e somando.

## O que é uma matriz {#o-que-e}

Uma **matriz** $m \times n$ é uma tabela de números com $m$ linhas e $n$ colunas. Primeiro as linhas, sempre. O elemento $a_{ij}$ está na linha $i$ e na coluna $j$.

$$ A = \begin{pmatrix} 1 & 0 & 2 \\ -1 & 3 & 1 \end{pmatrix} $$

Esta é $2 \times 3$. Nela, $a_{13} = 2$ e $a_{22} = 3$. **Quadrada** é a que tem $m = n$. Duas matrizes são iguais quando têm o mesmo tamanho e cada elemento é igual ao da mesma posição.

A **transposta** $A^T$ troca linhas por colunas: a primeira linha vira a primeira coluna.

## Somar e multiplicar por um número {#soma}

::: formula Soma e produto por número {#formula-soma}
$$
\begin{aligned}
(A + B)_{ij} &= a_{ij} + b_{ij} \\
(k A)_{ij} &= k \cdot a_{ij}
\end{aligned}
$$
representa: As duas contas são feitas posição por posição.
letras:
- $a_{ij}$, $b_{ij}$ | os elementos na linha $i$ e na coluna $j$
- $k$ | um número comum
usar: Para juntar tabelas do mesmo formato, como as vendas de dois meses.
condicoes: As duas matrizes têm que ter **o mesmo tamanho**.
reconhecer: $A + B$, $2A - 3B$, “ache $X$ tal que $2A + X = B$”.
relacoes: Aqui valem as regras dos números: a ordem não importa, e a conta se resolve como uma equação comum.
:::

A **matriz nula**, $0$, tem zero em todas as posições. Ela não muda nada na soma: $A + 0 = A$. E $A + (-A) = 0$.

## Multiplicar {#produto}

::: formula Produto de matrizes {#formula-produto}
$$ (AB)_{ij} = \sum_{k = 1}^{n} a_{ik} \cdot b_{kj} $$
representa: Cada elemento do resultado vem de uma **linha de A** com uma **coluna de B**: multiplique os pares e some.
letras:
- $i$ | a linha de $A$, que dá a linha do resultado
- $j$ | a coluna de $B$, que dá a coluna do resultado
- $k$ | percorre as duas ao mesmo tempo
- $n$ | quantas colunas tem $A$, e quantas linhas tem $B$
usar: Para combinar duas tabelas em que as colunas de uma são as linhas da outra.
condicoes: O número de **colunas de A** tem que ser igual ao de **linhas de B**. Uma $m \times n$ por uma $n \times p$ dá uma $m \times p$.
reconhecer: $AB$, $A^2$, sistemas de equações, caminhos em um grafo.
relacoes: $A^2$ é $A \cdot A$, e não cada elemento ao quadrado.
:::

![Duas matrizes e o resultado. A primeira linha da matriz A e a segunda coluna da matriz B estão marcadas, e no resultado o elemento da linha 1 e coluna 2](mat-produto.svg "Linha 1 com coluna 2 dá o elemento (1, 2): 1 vezes 1, mais 0 vezes 1, mais 2 vezes 0.")

**Antes de começar, escreva os tamanhos lado a lado:** $(2 \times 3)(3 \times 2)$. Os dois do meio têm que ser iguais, e os dois de fora dão o tamanho do resultado, $2 \times 2$.

**Por que não multiplicar posição por posição?** Porque não responderia a nenhuma pergunta útil. O produto linha por coluna é o que faz sentido no preço das listas. É também o que junta duas transformações em uma: se $B$ leva $x$ em $Bx$, e $A$ leva o resultado em $A(Bx)$, a matriz que faz as duas coisas de uma vez é $AB$.

## A identidade {#identidade}

::: formula Matriz identidade {#formula-identidade}
$$ A \cdot I = I \cdot A = A, \quad I = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} $$
representa: $I$ faz no produto o papel do número 1. Tem 1 na diagonal e 0 no resto.
letras:
- $I$ | a identidade, sempre quadrada. A de cima é a $2 \times 2$
- $A$ | uma matriz qualquer, de tamanho compatível
usar: Para simplificar contas e para definir a inversa.
condicoes: O tamanho de $I$ acompanha o de $A$. Se $A$ é $2 \times 3$, à esquerda vai a $2 \times 2$ e à direita, a $3 \times 3$.
reconhecer: “Matriz identidade”, $A^0 = I$.
relacoes: A nula é o neutro da **soma**. A identidade é o neutro do **produto**. São a base das [estruturas algébricas](discreta/algebra).
:::

**Por que funciona?** Na linha $i$ de $I$ só há um 1, na posição $i$. Ao multiplicar por uma coluna de $A$, ele escolhe exatamente o elemento $i$ e descarta o resto.

## O que deixa de valer {#diferencas}

| Com números | Com matrizes |
|---|---|
| $ab = ba$ | quase nunca |
| se $ab = 0$, um dos dois é 0 | falso |
| se $ab = ac$ e $a \ne 0$, então $b = c$ | falso |
| em $(a + b)^2$ aparece $2ab$ | aparece $AB + BA$ |

O que **continua** valendo: $(AB)C = A(BC)$, $A(B + C) = AB + AC$ e $(A + B)C = AC + BC$. E a transposta troca a ordem: $(AB)^T = B^T A^T$.

::: cuidado De que lado?
Como $AB$ e $BA$ são diferentes, “multiplique os dois lados por $C$” não basta. É preciso dizer se é pela esquerda ou pela direita, e fazer igual dos dois lados.
:::

## A inversa {#inversa}

::: formula Inversa de uma 2 × 2 {#formula-inversa}
$$
\begin{aligned}
A &= \begin{pmatrix} a & b \\ c & d \end{pmatrix} \\
A^{-1} &= \frac{1}{ad - bc} \begin{pmatrix} d & -b \\ -c & a \end{pmatrix}
\end{aligned}
$$
representa: A matriz que desfaz $A$: $A \cdot A^{-1} = I$. Troque os da diagonal principal de lugar, mude o sinal dos outros dois e divida pelo determinante.
letras:
- $a$, $b$, $c$, $d$ | os elementos de $A$
- $ad - bc$ | o **determinante** de $A$
usar: Para isolar $X$ em $AX = B$: $X = A^{-1} B$.
condicoes: O determinante não pode ser zero. Só matriz quadrada pode ter inversa.
reconhecer: “É inversível?”, “resolva o sistema por matrizes”.
relacoes: Não existe “dividir por uma matriz”. O que existe é multiplicar pela inversa, do lado certo.
:::

## Matrizes de 0 e 1 {#zero-um}

Uma [relação](discreta/relacoes) ou um [grafo](aed/grafos#guardar) cabe em uma matriz: 1 se há a ligação, 0 se não há. O produto ganha um sentido novo. Em $\sum a_{ik} b_{kj}$, cada parcela vale 1 quando dá para ir de $i$ até $k$ **e** de $k$ até $j$. A soma conta os caminhos:

- $A^2$ diz **quantos** caminhos de 2 passos há entre cada par. $A^k$, quantos de $k$ passos.
- Se só interessa **se há** caminho, troque todo número maior que 1 por 1. É o **produto booleano**: “e” no lugar de vezes, “ou” no lugar de mais.

::: cuidado A ordem se inverte
A matriz de $S \circ R$ é $M_R \cdot M_S$, com a de $R$ na **esquerda**. Na composição, $R$ vem primeiro, e no produto quem dá as linhas, ou seja, o ponto de partida, é a matriz da esquerda.
:::

::: confira
Se $A$ é $3 \times 4$ e $B$ é $4 \times 2$, qual é o tamanho de $AB$? E de $BA$?
resposta:
$AB$ é $3 \times 2$. $BA$ **não existe**: $B$ tem 2 colunas e $A$ tem 3 linhas.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “calcule $AB$” | [escreva os tamanhos](#produto) antes. Pode não existir |
| “ache $x$ e $y$ para que as matrizes sejam iguais” | uma equação por posição |
| “ache $X$ tal que $2A + X = B$” | isole como em uma equação comum: só há [soma](#soma) |
| “ache $X$ tal que $AX = B$” | [inversa](#inversa), pela esquerda |
| “mostre que $AB \ne BA$” | calcule os dois |
| “calcule $A^n$” | faça $A^2$ e $A^3$, ache o padrão e prove por [indução](discreta/inducao) |
| “matriz da relação composta” | [produto booleano](#zero-um), com a primeira relação à esquerda |

## Exemplos resolvidos {#exemplos}

::: exemplo Um produto, elemento por elemento
Calcule $AB$, com $A = \begin{pmatrix} 1 & 0 & 2 \\ -1 & 3 & 1 \end{pmatrix}$ e $B = \begin{pmatrix} 3 & 1 \\ 2 & 1 \\ 1 & 0 \end{pmatrix}$. E $BA$, que tamanho tem?
resolucao:
**Tamanhos:** $(2 \times 3)(3 \times 2)$. Dá $2 \times 2$.

| Posição | Conta | Valor |
|---|---|---|
| linha 1, coluna 1 | $1 \cdot 3 + 0 \cdot 2 + 2 \cdot 1$ | 5 |
| linha 1, coluna 2 | $1 \cdot 1 + 0 \cdot 1 + 2 \cdot 0$ | 1 |
| linha 2, coluna 1 | $-1 \cdot 3 + 3 \cdot 2 + 1 \cdot 1$ | 4 |
| linha 2, coluna 2 | $-1 \cdot 1 + 3 \cdot 1 + 1 \cdot 0$ | 2 |

$$ AB = \begin{pmatrix} 5 & 1 \\ 4 & 2 \end{pmatrix} $$

**$BA$** é $(3 \times 2)(2 \times 3)$, ou seja, $3 \times 3$. Nem o tamanho é o mesmo.
:::

::: exemplo Uma equação com matrizes
Ache $X$ tal que $2A + X = B$, com $A = \begin{pmatrix} 1 & 2 \\ -1 & 3 \end{pmatrix}$ e $B = \begin{pmatrix} 5 & 0 \\ 1 & 7 \end{pmatrix}$.
resolucao:
1. **Isole:** $X = B - 2A$. Na soma, isso é permitido como nos números.
2. **Dobre:** $2A = \begin{pmatrix} 2 & 4 \\ -2 & 6 \end{pmatrix}$.
3. **Subtraia:**

$$
\begin{aligned}
X &= \begin{pmatrix} 5 - 2 & 0 - 4 \\ 1 + 2 & 7 - 6 \end{pmatrix} \\
&= \begin{pmatrix} 3 & -4 \\ 3 & 1 \end{pmatrix}
\end{aligned}
$$

**Confira** uma posição: $2 \cdot 2 + (-4) = 0$, que é o $b_{12}$.
:::

::: exemplo Três surpresas
Mostre, com exemplos, que: (a) $AB$ pode ser diferente de $BA$; (b) $AB$ pode ser nula sem que $A$ ou $B$ seja.
resolucao:
**(a)** Com $A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ e $B = \begin{pmatrix} 1 & 0 \\ 3 & 1 \end{pmatrix}$:

$$
\begin{aligned}
AB &= \begin{pmatrix} 7 & 2 \\ 3 & 1 \end{pmatrix} \\
BA &= \begin{pmatrix} 1 & 2 \\ 3 & 7 \end{pmatrix}
\end{aligned}
$$

**(b)** Com $A = \begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}$ e $B = \begin{pmatrix} 2 & -6 \\ -1 & 3 \end{pmatrix}$, a primeira posição dá $1 \cdot 2 + 2 \cdot (-1) = 0$, e as outras três também dão 0.

**A terceira** vem de brinde: se $AB = 0$ e também $A \cdot 0 = 0$, então $AB = A \cdot 0$ sem que $B$ seja 0. Não se pode cortar o $A$. O determinante dele é $1 \cdot 4 - 2 \cdot 2 = 0$, e por isso não há inversa.
:::

::: exemplo Um sistema pela inversa
Resolva $2x + y = 4$ e $5x + 3y = 11$ usando matrizes.
resolucao:
1. **Escreva como $AX = B$:** $A = \begin{pmatrix} 2 & 1 \\ 5 & 3 \end{pmatrix}$ e $B = \begin{pmatrix} 4 \\ 11 \end{pmatrix}$.
2. **Determinante:** $2 \cdot 3 - 1 \cdot 5 = 1$. Tem inversa.
3. **Inversa:** $A^{-1} = \begin{pmatrix} 3 & -1 \\ -5 & 2 \end{pmatrix}$.
4. **Multiplique pela esquerda:**

$$
\begin{aligned}
X &= \begin{pmatrix} 3 \cdot 4 - 1 \cdot 11 \\ -5 \cdot 4 + 2 \cdot 11 \end{pmatrix} \\
&= \begin{pmatrix} 1 \\ 2 \end{pmatrix}
\end{aligned}
$$

**Confira:** $2 \cdot 1 + 2 = 4$ e $5 \cdot 1 + 3 \cdot 2 = 11$.
:::

::: exemplo Uma potência por indução
Com $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, ache $A^n$ e prove.
resolucao:
**O padrão.** $A^2 = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$ e $A^3 = \begin{pmatrix} 1 & 3 \\ 0 & 1 \end{pmatrix}$. Parece que o canto é o próprio $n$.

**Base,** $n = 1$: é a própria $A$.

**Passo.** Supondo que vale para $k$:

$$
\begin{aligned}
A^{k + 1} &= \begin{pmatrix} 1 & k \\ 0 & 1 \end{pmatrix} \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} \\
&= \begin{pmatrix} 1 & k + 1 \\ 0 & 1 \end{pmatrix}
\end{aligned}
$$

O canto deu $1 \cdot 1 + k \cdot 1 = k + 1$. **Conclusão:** $A^n = \begin{pmatrix} 1 & n \\ 0 & 1 \end{pmatrix}$ para todo $n \ge 1$.
:::

::: exemplo Uma composição por matrizes
Em $\{1, 2, 3, 4\}$, $R = \{(1, 2),\, (2, 3),\, (3, 3),\, (4, 1)\}$ e $S = \{(1, 1),\, (2, 4),\, (3, 2)\}$. Ache a matriz de $S \circ R$.
resolucao:
A de $R$ fica à esquerda:

$$ M_R = \begin{pmatrix} 0 & 1 & 0 & 0 \\ 0 & 0 & 1 & 0 \\ 0 & 0 & 1 & 0 \\ 1 & 0 & 0 & 0 \end{pmatrix} $$

$$ M_S = \begin{pmatrix} 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 \\ 0 & 1 & 0 & 0 \\ 0 & 0 & 0 & 0 \end{pmatrix} $$

**Um atalho:** a linha 1 de $M_R$ tem um 1 só, na coluna 2. Então a linha 1 do produto é a **linha 2** de $M_S$. Faça igual com as outras:

$$ M_R M_S = \begin{pmatrix} 0 & 0 & 0 & 1 \\ 0 & 1 & 0 & 0 \\ 0 & 1 & 0 & 0 \\ 1 & 0 & 0 & 0 \end{pmatrix} $$

Lendo os 1: $\{(1, 4),\, (2, 2),\, (3, 2),\, (4, 1)\}$. É o mesmo resultado que saiu seguindo os pares, na aula de [relações](discreta/relacoes#exemplos).
:::

## Resumo {#resumo}

- Tamanho: linhas × colunas. $a_{ij}$: linha $i$, coluna $j$.
- Soma: posição por posição, no mesmo tamanho. A nula é o neutro.
- Produto: linha por coluna. $(m \times n)(n \times p)$ dá $m \times p$. A identidade é o neutro.
- $AB \ne BA$, em geral. Produto nulo não obriga fator nulo.
- Inversa $2 \times 2$: troque a diagonal, mude os outros sinais, divida por $ad - bc$.
- Em matrizes de 0 e 1, $A^k$ conta caminhos de $k$ passos.

## Fontes {#fontes}

- Rosen, *Matemática discreta e suas aplicações*, 6. ed., McGraw-Hill, 2009, seções 3.8 (matrizes) e 8.3 (matrizes de relações). [Sumário da edição em inglês](https://highered.mheducation.com/sites/0072880082/information_center_view0/table_of_contents.html)
- Doerr e Levasseur, *Applied Discrete Structures*, seções [5.1](https://discretemath.org/ads/s-basic-matrix-definitions.html) (definições), [5.2](https://discretemath.org/ads/s-special-matrices.html) (matrizes especiais), [5.3](https://discretemath.org/ads/s-laws-of-matrix-algebra.html) (leis) e [5.4](https://discretemath.org/ads/s-matrix-oddities.html) (o que deixa de valer).
- Margalit e Rabinoff, *Interactive Linear Algebra*, Georgia Tech, seção [3.4](https://textbooks.math.gatech.edu/ila/matrix-multiplication.html) (multiplicação de matrizes), com desenhos que se mexem.
