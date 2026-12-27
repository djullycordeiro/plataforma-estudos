---
de: EDO
assunto: Pontos singulares e Frobenius
resumo: Como classificar os pontos em que a série comum falha e como consertá-la com um x elevado a r na frente.
conferida: 2026-12-26
---

## Onde a série comum falha {#problema}

A equação $4xy'' + 2y' + y = 0$ parece inofensiva. Uma das soluções dela é $\text{sen}\, \sqrt{x}$. Tente escrever essa função como um [polinômio sem fim](edo/series): não dá. Perto do zero, $\sqrt{x}$ sobe quase na vertical, e nenhum polinômio faz isso.

O problema está no $4x$ que multiplica $y''$. Em $x = 0$ ele vale zero, e não dá para isolar $y''$. O ponto é **singular**.

O conserto é pequeno. Se a solução se comporta como $\sqrt{x}$ perto do zero, ponha um $\sqrt{x}$ na frente e use a série para o resto. Em geral, ponha $x^r$ e deixe a equação dizer quanto vale $r$. É o **método de Frobenius**.

Antes, porém, é preciso saber se o ponto aceita conserto.

## Classificar o ponto {#classificar}

![Um mapa de decisão. Se P não vale zero, o ponto é ordinário. Se vale, e os dois limites são finitos, é singular regular. Se não, é singular irregular](frob-mapa.svg "P é o que multiplica y″.")

::: formula Ponto singular regular {#regular}
$$
\begin{aligned}
&P\,y'' + Q\,y' + R\,y = 0 \\
&p_0 = \lim_{x \to x_0} (x - x_0)\,\frac{Q}{P} \\
&q_0 = \lim_{x \to x_0} (x - x_0)^2\,\frac{R}{P}
\end{aligned}
$$
representa: A divisão por zero é fraca o bastante para ser compensada. Os dois limites têm que dar números.
letras:
- $x_0$ | o ponto em que $P$ vale zero
- $p_0$ e $q_0$ | os dois limites, que voltam a ser usados logo depois
- $P$, $Q$, $R$ | polinômios sem fator em comum
usar: Em cada ponto em que $P = 0$, um de cada vez.
condicoes: Simplifique antes os fatores que aparecem nos três.
reconhecer: “Classifique os pontos singulares”.
relacoes: Se um dos limites for infinito, o ponto é **irregular**, e o método de Frobenius não garante nada.
:::

| Equação | Em $x = 0$ | Tipo |
|---|---|---|
| $(1 + x)y'' + y = 0$ | $P = 1$ | ordinário |
| $x^2 y'' + 3xy' + y = 0$ | $p_0 = 3$, $q_0 = 1$ | regular |
| $xy'' + y = 0$ | $p_0 = 0$, $q_0 = 0$ | regular |
| $x^3 y'' + xy' + y = 0$ | $\frac{x \cdot x}{x^3}$ explode | irregular |

Um jeito rápido: em $\frac{Q}{P}$, o fator $x - x_0$ pode aparecer embaixo no máximo **uma** vez. Em $\frac{R}{P}$, no máximo **duas**.

## A equação indicial {#indicial}

Bem perto do ponto, $\frac{Q}{P}$ se parece com $\frac{p_0}{x}$, e $\frac{R}{P}$, com $\frac{q_0}{x^2}$. A equação toda fica quase igual a

$$ x^2 y'' + p_0\,xy' + q_0\,y = 0 $$

que é uma [Cauchy-Euler](edo/cauchy-euler#ideia). As soluções dela são $x^r$, e é esse $r$ que vai na frente da série.

::: formula Equação indicial {#equacao}
$$ r(r - 1) + p_0\,r + q_0 = 0 $$
representa: Diz como a solução começa, bem perto do ponto singular.
letras:
- $r$ | o expoente que vai na frente da série
- $p_0$ e $q_0$ | os dois limites da classificação
usar: Logo depois de classificar o ponto como regular.
condicoes: Ponto singular regular. Cada ponto tem a sua equação indicial.
reconhecer: “Determine a equação indicial”, “expoentes na singularidade”.
relacoes: É a equação de $r$ da [Cauchy-Euler](edo/cauchy-euler#equacao), com $a = 1$.
:::

Muitas questões param aqui: classificar, escrever a equação indicial e achar as raízes. Só com os dois limites já se responde.

## A série de Frobenius {#serie}

::: formula Série com expoente livre {#frobenius}
$$
\begin{aligned}
y &= \sum_{n=0}^{\infty} a_n x^{m}, \quad m = n + r \\
y' &= \sum_{n=0}^{\infty} m\,a_n x^{m-1} \\
y'' &= \sum_{n=0}^{\infty} m(m - 1)\,a_n x^{m-2}
\end{aligned}
$$
representa: A série comum, multiplicada por $x^r$.
letras:
- $a_n$ | os coeficientes, com $a_0$ diferente de zero
- $m$ | o expoente de cada termo, que pode não ser inteiro
- $r$ | a raiz da equação indicial
usar: Uma vez para cada raiz.
condicoes: $x > 0$, porque $x^r$ pode ser uma raiz.
reconhecer: “Use o método de Frobenius”, “em torno do ponto singular regular”.
relacoes: As três somas começam em 0. Na [série comum](edo/series#serie), a derivada apaga a constante. Aqui, o primeiro termo é $x^r$, e ele não some.
:::

## Passo a passo {#passos}

Resolva $4xy'' + 2y' + y = 0$ perto de $x = 0$.

1. **Classifique.** $p_0 = \lim x \cdot \frac{2}{4x} = \frac{1}{2}$ e $q_0 = \lim x^2 \cdot \frac{1}{4x} = 0$. É singular regular.
2. **Equação indicial.** $r(r - 1) + \frac{1}{2} r = r\left( r - \frac{1}{2} \right) = 0$. Raízes $r = 0$ e $r = \frac{1}{2}$.
3. **Deixe tudo em $x^m$.** O $xy''$ e o $y'$ têm um grau a menos, então usam $a_{n+1}$, com $m + 1$ no lugar de $m$:

   $$
   \begin{aligned}
   &4(m + 1)m\,a_{n+1} \\
   &\quad + 2(m + 1)\,a_{n+1} + a_n = 0
   \end{aligned}
   $$

4. **Recorrência.** Com $m + 1$ em evidência, $a_{n+1} = -\frac{a_n}{(m + 1)(4m + 2)}$.
5. **Primeira raiz, $r = 0$.** Aqui $m = n$: $a_1 = -\frac{1}{2}$, $a_2 = \frac{1}{24}$, $a_3 = -\frac{1}{720}$.
6. **Segunda raiz, $r = \frac{1}{2}$.** O de baixo vira $(2n + 3)(2n + 2)$: $a_1 = -\frac{1}{6}$, $a_2 = \frac{1}{120}$.

$$
\begin{aligned}
y_1 &= 1 - \frac{x}{2} + \frac{x^2}{24} - \frac{x^3}{720} + \ldots \\
y_2 &= \sqrt{x} \left( 1 - \frac{x}{6} + \frac{x^2}{120} - \ldots \right)
\end{aligned}
$$

São as séries de $\cos \sqrt{x}$ e $\text{sen}\, \sqrt{x}$. A solução geral é $y = c_1 y_1 + c_2 y_2$.

Usamos $a_0 = 1$ nas duas. Qualquer outro número só mudaria $c_1$ e $c_2$.

## O que as raízes prometem {#raizes}

Nem sempre as duas raízes dão duas séries. Olhe a **diferença** entre elas:

| A diferença | O que esperar |
|---|---|
| não é inteira | uma série para cada raiz |
| zero | uma série só. A outra solução tem $\ln x$ |
| inteira | a raiz **maior** sempre serve. A menor pode falhar e pedir $\ln x$ |

Com raiz dupla, a segunda solução é $y_1 \ln x$ mais outra série. É o mesmo logaritmo da [raiz dupla em Cauchy-Euler](edo/cauchy-euler#logaritmo). Ela também sai por [redução de ordem](edo/reducao#segunda).

::: cuidado Comece pela raiz maior
Quando a diferença é inteira, a raiz menor pode levar a uma divisão por zero na recorrência. Isso não é erro de conta. É a equação avisando que a segunda solução tem um logaritmo.
:::

::: confira
Em $x^2 y'' + xy' + (x^2 - 4)y = 0$, qual é a equação indicial no zero? E as raízes?
resposta:
$p_0 = 1$ e $q_0 = \lim (x^2 - 4) = -4$. Então $r(r - 1) + r - 4 = r^2 - 4 = 0$, com raízes 2 e $-2$. A diferença é 4, inteira: só a raiz 2 garante uma série.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “ache e classifique os pontos singulares” | $P = 0$, e [dois limites](#classificar) para cada ponto |
| “equação indicial”, “expoentes” | [use $p_0$ e $q_0$](#indicial) |
| “pelo método de Frobenius” | [os seis passos](#passos) |
| “a forma da segunda solução” | [a diferença das raízes](#raizes) |
| $P(x_0)$ não é zero | [série comum](edo/series) |
| $ax^2 y'' + bxy' + cy = 0$ | [Cauchy-Euler](edo/cauchy-euler), sem série |

## Exemplos resolvidos {#exemplos}

::: exemplo Dois pontos, dois tipos
Classifique os pontos singulares de $(x^2 - 9)^2 y'' + (x - 3)y' + 2y = 0$.
resolucao:
**Onde $P = 0$:** em $x = 3$ e $x = -3$. Fatore: $P = (x - 3)^2 (x + 3)^2$.

**Em $x = 3$:**
- $(x - 3) \cdot \frac{Q}{P} = \frac{1}{(x + 3)^2}$, que tende a $\frac{1}{36}$.
- $(x - 3)^2 \cdot \frac{R}{P} = \frac{2}{(x + 3)^2}$, que tende a $\frac{1}{18}$.

Os dois são números: **regular**.

**Em $x = -3$:**
- $(x + 3) \cdot \frac{Q}{P} = \frac{1}{(x - 3)(x + 3)}$, que explode.

Basta um: **irregular**. Todos os outros pontos são ordinários.
:::

::: exemplo Uma equação indicial para cada ponto
Em $x(1 - x)y'' + (1 - 3x)y' - y = 0$, ache as raízes indiciais em cada ponto singular.
resolucao:
**Em $x = 0$:** $p_0 = \lim \frac{1 - 3x}{1 - x} = 1$ e $q_0 = \lim \frac{-x}{1 - x} = 0$. Então $r(r - 1) + r = r^2 = 0$. Raiz dupla 0.

**Em $x = 1$:** como $\frac{x - 1}{1 - x} = -1$,

- $p_0 = \lim -\frac{1 - 3x}{x} = 2$
- $q_0 = \lim \frac{x - 1}{x} = 0$

Então $r(r - 1) + 2r = r(r + 1) = 0$. Raízes 0 e $-1$.

O sinal do $x - 1$ contra $1 - x$ é onde mais se erra.
:::

::: exemplo Só a primeira parte
Em $x^2 y'' + x(x - 3)y' + (3 + x)y = 0$, determine os pontos singulares, a equação indicial e as raízes.
resolucao:
1. **Ponto singular.** $P = x^2$ só zera em $x = 0$.
2. **Limites.** $p_0 = \lim \frac{x \cdot x(x - 3)}{x^2} = -3$ e $q_0 = \lim (3 + x) = 3$. É regular.
3. **Indicial.** $r(r - 1) - 3r + 3 = 0$, que é $r^2 - 4r + 3 = 0$.
4. **Raízes.** $r = 1$ e $r = 3$.

A diferença é 2, inteira. A raiz 3 com certeza dá uma série.
:::

::: exemplo Duas séries completas
Ache as duas soluções de $3xy'' + 2y' + y = 0$ perto de zero, com quatro termos na primeira e três na segunda.
resolucao:
1. **Indicial.** $p_0 = \frac{2}{3}$ e $q_0 = 0$: $r(r - 1) + \frac{2}{3} r = r\left( r - \frac{1}{3} \right)$. Raízes 0 e $\frac{1}{3}$.
2. **Recorrência.** É a conta de antes, com 3 no lugar do 4:

   $$ a_{n+1} = -\frac{a_n}{(m + 1)(3m + 2)} $$

3. **Com $r = 0$:** divide-se por $1 \cdot 2$, depois $2 \cdot 5$, depois $3 \cdot 8$. Sai $-\frac{1}{2}$, $\frac{1}{20}$, $-\frac{1}{480}$.
4. **Com $r = \frac{1}{3}$:** o de baixo vira $(3n + 4)(n + 1)$: 4, depois 14. Sai $-\frac{1}{4}$, $\frac{1}{56}$.

$$
\begin{aligned}
y_1 &= 1 - \frac{x}{2} + \frac{x^2}{20} - \frac{x^3}{480} + \ldots \\
y_2 &= x^{1/3} \left( 1 - \frac{x}{4} + \frac{x^2}{56} - \ldots \right)
\end{aligned}
$$
:::

::: exemplo Raiz dupla
Ache uma solução de $xy'' + y' + 2y = 0$ perto de zero. Que forma tem a outra?
resolucao:
1. **Indicial.** $p_0 = 1$ e $q_0 = 0$: $r^2 = 0$. Raiz dupla 0.
2. **Recorrência.** Com $m = n$, o $xy''$ dá $(n + 1)n\,a_{n+1}$, e o $y'$ dá $(n + 1)\,a_{n+1}$. Juntos, $(n + 1)^2 a_{n+1}$. Então $(n + 1)^2 a_{n+1} = -2a_n$.
3. **Coeficientes.** $a_1 = -2$, $a_2 = \frac{4}{4} = 1$, $a_3 = -\frac{2}{9}$.

Resposta: $y_1 = 1 - 2x + x^2 - \frac{2}{9} x^3 + \ldots$

A outra é $y_2 = y_1 \ln x$ mais uma série. Perto de zero ela explode, por causa do logaritmo. Se o problema pede uma solução que não exploda, sobra só $y_1$.
:::

## Resumo {#resumo}

- Singular: onde o que multiplica $y''$ vale zero.
- Regular: $(x - x_0)\frac{Q}{P}$ e $(x - x_0)^2 \frac{R}{P}$ têm limite finito.
- Indicial: $r(r - 1) + p_0 r + q_0 = 0$, com esses dois limites.
- A série é a comum, com $x^r$ na frente. As somas começam em 0.
- Diferença não inteira: duas séries. Zero: uma série e um logaritmo. Inteira: garanta a raiz maior.

## Fontes {#fontes}

- Boyce e DiPrima, *Equações diferenciais elementares e problemas de valores de contorno*, 10. ed., LTC, 2015, seções 5.4 (pontos singulares regulares), 5.5 e 5.6 (soluções em série perto deles). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/boycediffeqbr10/details.html)
- Jiří Lebl, *Notes on Diffy Qs*, [seção 7.3](https://www.jirka.org/diffyqs/html/frobenius_section.html). Livro aberto. Separa os casos das raízes, com o que cada um garante.
- William Trench, *Elementary Differential Equations with Boundary Value Problems*, seções [7.6](https://math.libretexts.org/Bookshelves/Differential_Equations/Elementary_Differential_Equations_with_Boundary_Value_Problems_(Trench)/07%3A_Series_Solutions_of_Linear_Second_Order_Equations/7.06%3A_The_Method_of_Frobenius_I), [7.7](https://math.libretexts.org/Bookshelves/Differential_Equations/Elementary_Differential_Equations_with_Boundary_Value_Problems_(Trench)/07%3A_Series_Solutions_of_Linear_Second_Order_Equations/7.07%3A_The_Method_of_Frobenius_II) e [7.8](https://math.libretexts.org/Bookshelves/Differential_Equations/Elementary_Differential_Equations_with_Boundary_Value_Problems_(Trench)/07%3A_Series_Solutions_of_Linear_Second_Order_Equations/7.08%3A_The_Method_of_Frobenius_III). Livro aberto, com uma seção para cada caso.
