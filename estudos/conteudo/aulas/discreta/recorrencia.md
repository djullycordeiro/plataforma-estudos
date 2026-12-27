---
de: Discreta
assunto: Relações de recorrência
resumo: Como descrever uma sequência pela regra que leva de um termo ao próximo, e como trocar essa regra por uma fórmula direta.
conferida: 2026-12-26
---

## De quantos jeitos se sobe uma escada? {#problema}

Uma escada tem 5 degraus. A cada passo você sobe 1 ou 2. De quantos jeitos dá para chegar no alto?

Listar tudo é cansativo. Pense no **último passo**. Ou você estava no degrau 4 e subiu 1, ou estava no 3 e subiu 2. Então os jeitos de chegar no 5 são os de chegar no 4 mais os de chegar no 3. Chamando de $a_n$ os jeitos de subir $n$ degraus:

$$ a_n = a_{n - 1} + a_{n - 2} $$

Com 1 degrau há 1 jeito, e com 2 há 2. Daí em diante é só somar: 1, 2, 3, 5, **8**.

Essa regra é uma **relação de recorrência**. Ela é fácil de descobrir e lenta de usar: para o degrau 50, você precisa dos 49 anteriores. Esta aula ensina a escrever a regra e depois a achar a **fórmula fechada**, que vai direto ao $n$.

## A regra e o começo {#o-que-e}

::: conceito Relação de recorrência {#definicao}
```texto
regra:   a(n) pelos anteriores
começo:  os primeiros valores
```
representa: Uma sequência descrita por como ela cresce. É uma função [recursiva](aed/recursao), escrita em linguagem de matemática.
letras:
- `regra` | como calcular um termo a partir dos que vieram antes
- `começo` | as condições iniciais, em que a regra não se aplica
usar: Quando é mais fácil dizer o que muda de um passo para o outro do que dizer o total.
condicoes: São necessários tantos valores iniciais quantos termos a regra olha para trás. Sem eles, infinitas sequências cumprem a mesma regra.
reconhecer: $a_n$ escrito com $a_{n - 1}$, “a cada mês”, “cada termo é”.
relacoes: O custo de um algoritmo recursivo também é uma [recorrência](aed/complexidade#recursao).
:::

**Para escrever a regra,** imagine que alguém já resolveu todos os tamanhos menores. O que falta para o tamanho $n$?

| Situação | Regra |
|---|---|
| poupança que rende 1% ao mês, com depósito de 100 | $a_n = 1{,}01 \, a_{n - 1} + 100$ |
| apertos de mão: chega a pessoa $n$ e cumprimenta as outras | $a_n = a_{n - 1} + (n - 1)$ |
| torre de Hanói: tira $n - 1$, move o maior, põe $n - 1$ de volta | $a_n = 2a_{n - 1} + 1$ |
| a escada | $a_n = a_{n - 1} + a_{n - 2}$ |

## Primeiro jeito: abrir a regra {#abrir}

Troque $a_{n - 1}$ pela própria regra, depois $a_{n - 2}$, e veja o que se forma. Dois casos saem logo:

| Regra | Abrindo | Fórmula fechada |
|---|---|---|
| $a_n = a_{n - 1} + d$ | soma $d$, $n$ vezes | $a_0 + n d$ |
| $a_n = r \, a_{n - 1}$ | multiplica por $r$, $n$ vezes | $a_0 \, r^n$ |

São as progressões aritmética e geométrica. Se o que se soma muda a cada passo, a fórmula vira uma **soma**. Nos apertos de mão, com $a_1 = 0$:

$$ a_n = 1 + 2 + \ldots + (n - 1) = \frac{n(n - 1)}{2} $$

Abrir a regra mostra o padrão, mas não prova. Para ter certeza, prove por [indução](discreta/inducao): a base é o começo, e o passo é a própria regra.

## Um termo para trás, com constante {#ordem-1}

::: formula Recorrência de primeira ordem {#primeira-ordem}
$$
\begin{aligned}
& a_n = r \cdot a_{n - 1} + c \\
& \to \; a_n = (a_0 - p) \, r^n + p, \\
& \text{com } p = \frac{c}{1 - r}
\end{aligned}
$$
representa: A sequência é um valor parado, $p$, mais uma distância até ele, que é multiplicada por $r$ a cada passo.
letras:
- $r$ | o que multiplica o termo anterior
- $c$ | o que se soma em todo passo
- $p$ | o ponto fixo: o valor que se repete se você começar nele
- $a_0$ | o valor inicial
usar: Juros com depósito, remédio que o corpo elimina, dívida com parcela, torre de Hanói.
condicoes: $r \ne 1$. Se $r = 1$, é uma progressão aritmética.
reconhecer: Cada termo é o anterior vezes um número, mais outro número.
relacoes: Se $r$ está entre −1 e 1, $r^n$ vai a zero, e a sequência se **estabiliza** em $p$.
:::

**De onde vem.** O ponto fixo cumpre $p = rp + c$. Subtraia isso da regra, e o $c$ some: $a_n - p = r(a_{n - 1} - p)$. A **distância** até $p$ é uma progressão geométrica, e dessa você já sabe a fórmula.

**Hanói:** $r = 2$, $c = 1$ e $a_0 = 0$. O ponto fixo é $p = \frac{1}{1 - 2} = -1$. Então $a_n = (0 + 1) \cdot 2^n - 1 = 2^n - 1$. Com 3 discos, 7 movimentos.

## Dois termos para trás {#caracteristica}

Agora $a_n = c_1 a_{n - 1} + c_2 a_{n - 2}$. As regras de um termo davam potências. Então **teste** uma potência, $a_n = x^n$:

$$ x^n = c_1 x^{n - 1} + c_2 x^{n - 2} $$

Divida tudo por $x^{n - 2}$, e sobra uma equação de segundo grau, a **equação característica**:

$$ x^2 = c_1 x + c_2 $$

Cada raiz dela dá uma sequência que cumpre a regra. E a soma de duas sequências que cumprem a regra também cumpre. Por isso a resposta geral mistura as duas:

::: formula Duas raízes diferentes {#raizes-diferentes}
$$ a_n = A \cdot r_1^{\,n} + B \cdot r_2^{\,n} $$
representa: Toda sequência que cumpre a regra é uma mistura de duas progressões geométricas.
letras:
- $r_1$, $r_2$ | as raízes de $x^2 = c_1 x + c_2$
- $A$, $B$ | números que se ajustam ao começo da sequência
usar: Quando a regra olha dois termos para trás, só multiplica por constantes, e as raízes são diferentes.
condicoes: Sem termo solto na regra, e com $c_1$ e $c_2$ que não dependem de $n$.
reconhecer: $a_n$ em função de $a_{n - 1}$ e $a_{n - 2}$.
relacoes: $A$ e $B$ saem de um sistema: troque $n$ por 0 e por 1.
:::

::: formula Raiz dupla {#raiz-dupla}
$$ a_n = (A + B n) \cdot r^{\,n} $$
representa: Quando as duas raízes são iguais, falta uma das duas sequências. A que falta é $n \cdot r^n$.
letras:
- $r$ | a raiz, que aparece duas vezes
- $A$, $B$ | ajustados pelo começo
usar: Quando o discriminante da equação característica é zero.
condicoes: Só na raiz **dupla**. Com raízes diferentes, o $n$ não aparece.
reconhecer: A equação característica é um quadrado perfeito, como $(x - 3)^2 = 0$.
relacoes: O mesmo truque de multiplicar pela variável volta nas [equações diferenciais](edo/homogenea#dupla).
:::

**O roteiro:**

1. **Troque** $a_n$ por $x^2$, $a_{n - 1}$ por $x$ e $a_{n - 2}$ por 1.
2. **Ache as raízes.**
3. **Escreva a forma** certa, com $A$ e $B$.
4. **Use o começo:** $n = 0$ e $n = 1$ dão duas equações.
5. **Confira** com o termo seguinte, calculado pela regra.

**E a escada?** $x^2 = x + 1$ tem raízes $\frac{1 + \sqrt{5}}{2} \approx 1{,}618$ e $\frac{1 - \sqrt{5}}{2} \approx -0{,}618$. A segunda, elevada a $n$, some depressa. Então cada termo é quase 1,618 vezes o anterior. É a sequência de **Fibonacci**, e 1,618 é o número de ouro.

::: confira
A sequência 2, 6, 18, 54, … tem que regra? E que fórmula fechada?
resposta:
Cada termo é o triplo do anterior: $a_n = 3a_{n - 1}$, com $a_0 = 2$. A fórmula é $a_n = 2 \cdot 3^n$.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “escreva uma recorrência para” | pense no [último passo](#problema), e não esqueça o começo |
| “calcule os primeiros termos” | use a regra, um por um |
| $a_n = a_{n - 1} + \ldots$ | [abra a regra](#abrir): vira uma soma |
| $a_n = r \, a_{n - 1} + c$ | [ponto fixo](#primeira-ordem) |
| $a_n = c_1 a_{n - 1} + c_2 a_{n - 2}$ | [equação característica](#caracteristica) |
| “prove que a fórmula vale” | [indução](discreta/inducao), usando a regra no passo |
| “para que valor tende?” | o ponto fixo, se $r$ está entre −1 e 1 |

## Exemplos resolvidos {#exemplos}

::: exemplo Um remédio no corpo
Uma pessoa toma 100 mg de um remédio por dia. Em um dia, o corpo elimina 60% do que havia. Quanto há no corpo logo depois de cada dose, e onde isso estabiliza?
resolucao:
1. **A regra.** Sobram 40%, e entram 100: $a_n = 0{,}4 \, a_{n - 1} + 100$, com $a_0 = 100$.
2. **O ponto fixo:** $p = \frac{100}{1 - 0{,}4} = 166{,}7$.
3. **A fórmula:** $a_n = (100 - p) \cdot 0{,}4^n + p$, ou seja, $a_n = 166{,}7 - 66{,}7 \cdot 0{,}4^n$.
4. **Estabiliza?** $0{,}4^n$ vai a zero, então a quantidade se aproxima de **167 mg**.

**Confira:** pela regra, $a_1 = 40 + 100 = 140$. Pela fórmula, $166{,}7 - 26{,}7 = 140$.

O ponto fixo tem um sentido: é a quantidade em que o corpo elimina, por dia, exatamente uma dose. 60% de 166,7 são 100.
:::

::: exemplo Duas raízes
Ache a fórmula fechada de $a_n = a_{n - 1} + 6a_{n - 2}$, com $a_0 = 3$ e $a_1 = 4$.
resolucao:
1. **Característica:** $x^2 = x + 6$, ou $x^2 - x - 6 = 0$. Raízes: **3** e **−2**.
2. **Forma:** $a_n = A \cdot 3^n + B \cdot (-2)^n$.
3. **O começo:**
   - $n = 0$: $A + B = 3$
   - $n = 1$: $3A - 2B = 4$
4. **Resolva.** Da primeira, $B = 3 - A$. Na segunda, $3A - 6 + 2A = 4$, então $A = 2$ e $B = 1$.
5. **Resposta:** $a_n = 2 \cdot 3^n + (-2)^n$.

**Confira com $n = 2$.** Pela regra: $4 + 6 \cdot 3 = 22$. Pela fórmula: $2 \cdot 9 + 4 = 22$.
:::

::: exemplo Raiz dupla
Ache a fórmula fechada de $a_n = 6a_{n - 1} - 9a_{n - 2}$, com $a_0 = 2$ e $a_1 = 9$.
resolucao:
1. **Característica:** $x^2 - 6x + 9 = 0$, ou $(x - 3)^2 = 0$. A raiz 3 é dupla.
2. **Forma:** $a_n = (A + Bn) \cdot 3^n$.
3. **O começo.** Com $n = 0$: $A = 2$. Com $n = 1$: $(2 + B) \cdot 3 = 9$, então $B = 1$.
4. **Resposta:** $a_n = (2 + n) \cdot 3^n$.

**Confira com $n = 2$.** Pela regra: $6 \cdot 9 - 9 \cdot 2 = 36$. Pela fórmula: $4 \cdot 9 = 36$.

**O erro comum** é escrever $A \cdot 3^n + B \cdot 3^n$. Isso é $(A + B) \cdot 3^n$, uma constante só, e não dá para acertar os dois valores do começo.
:::

::: exemplo Montar a regra e resolver
Um corredor tem $2$ m de largura e $n$ m de comprimento. Há peças de $1$ m por $2$ m e peças de $2$ m por $2$ m. De quantos jeitos dá para cobrir o piso?
resolucao:
**A regra.** Olhe para o **fim** do corredor:

![Três finais de um corredor: uma peça em pé, que ocupa 1 metro; duas peças deitadas, que ocupam 2 metros; e uma peça quadrada, que ocupa 2 metros](rec-ladrilhos.svg "Os três finais possíveis. O que sobra à esquerda é um corredor menor.")

- Uma peça em pé cobre $1$ m, e sobra um corredor de $n - 1$.
- Duas peças deitadas cobrem $2$ m, e sobra um de $n - 2$.
- Uma peça quadrada também cobre $2$ m.

Então $a_n = a_{n - 1} + 2a_{n - 2}$, com $a_0 = 1$ (não pôr nada) e $a_1 = 1$.

**A fórmula.** $x^2 = x + 2$ tem raízes 2 e −1. De $A + B = 1$ e $2A - B = 1$ sai $A = \frac{2}{3}$ e $B = \frac{1}{3}$:

$$ a_n = \frac{2 \cdot 2^n + (-1)^n}{3} $$

**Confira com $n = 3$.** Pela regra, os termos são 1, 1, 3, 5. Pela fórmula: $\frac{16 - 1}{3} = 5$.
:::

::: exemplo Provar a fórmula por indução
Mostre que $a_n = 2^n - 1$ resolve $a_n = 2a_{n - 1} + 1$, com $a_0 = 0$.
resolucao:
**Base,** $n = 0$: $2^0 - 1 = 0$. Certo.

**Hipótese:** $a_k = 2^k - 1$.

**Passo.** Use a regra para subir um termo, e a hipótese para trocar o $a_k$:

$$
\begin{aligned}
a_{k + 1} &= 2a_k + 1 \\
&= 2(2^k - 1) + 1 \\
&= 2^{k + 1} - 2 + 1 \\
&= 2^{k + 1} - 1
\end{aligned}
$$

É a fórmula com $k + 1$. **Conclusão:** vale para todo $n \ge 0$.

Isso serve para **qualquer** fórmula, até para uma que você adivinhou olhando os primeiros termos.
:::

## Resumo {#resumo}

- Recorrência: uma regra e o começo. Os dois são obrigatórios.
- Para escrever a regra, pense no último passo.
- $a_{n - 1} + d$ dá $a_0 + nd$. $r \, a_{n - 1}$ dá $a_0 r^n$.
- $r \, a_{n - 1} + c$: ache o ponto fixo $p$. A distância até ele é geométrica.
- Dois termos: equação característica. Raízes diferentes, duas potências. Raiz dupla, $(A + Bn) r^n$.
- Confira sempre com o termo seguinte.

## Fontes {#fontes}

- Rosen, *Matemática discreta e suas aplicações*, 6. ed., McGraw-Hill, 2009, seções 7.1 (relações de recorrência) e 7.2 (solução de recorrências lineares). [Sumário da edição em inglês](https://highered.mheducation.com/sites/0072880082/information_center_view0/table_of_contents.html)
- Oscar Levin, *Discrete Mathematics: An Open Introduction*, 4. ed., seção [4.4](https://discrete.openmathbooks.org/dmoi4/sec_seq-exponential.html) (sequências exponenciais e raiz característica).
- Doerr e Levasseur, *Applied Discrete Structures*, seções [8.3](https://discretemath.org/ads/s-recurrence-relations.html) (relações de recorrência) e [8.4](https://discretemath.org/ads/s-some-common-rrs.html) (as mais comuns).
