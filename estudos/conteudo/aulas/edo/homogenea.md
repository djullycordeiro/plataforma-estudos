---
de: EDO
assunto: 2ª ordem homogênea
resumo: Por que as soluções são exponenciais, como a equação característica as encontra e o que muda em cada caso de raízes.
conferida: 2026-12-26
---

## A porta que fecha sozinha {#problema}

Uma porta de vaivém tem uma mola, que a puxa para o lugar, e um freio, que segura o movimento. Seja $x$ a abertura. A mola puxa mais quanto mais aberta a porta está. O freio segura mais quanto mais rápido ela anda. A força total faz a velocidade mudar:

$$ 2x'' = -8x - bx' $$

O número $b$ é o aperto do freio. Com tudo de um lado, $2x'' + bx' + 8x = 0$.

![Três curvas que saem da mesma abertura. A 1 passa do zero e volta, a 2 desce rápido até o zero, e a 3 desce devagar](portas.svg "1: freio fraco. 2: freio na medida. 3: freio forte demais.")

Com pouco freio, a porta passa do ponto e volta. Com freio demais, demora a fechar. Existe um valor de $b$ que a fecha o mais rápido possível, sem bater do outro lado. Esta aula acha esse valor.

## A ideia: quem se parece com a própria derivada {#ideia}

Procuramos uma função que, somada com suas derivadas, dê zero:

$$ ay'' + by' + cy = 0 $$

Para as três parcelas se cancelarem, elas têm que ser do mesmo tipo. Um polinômio quase nunca serve, porque cada derivada baixa o grau. A **exponencial** serve: derivar $e^{rx}$ só a multiplica por $r$.

Teste $y = e^{rx}$, sem saber ainda quanto vale $r$. As derivadas são $re^{rx}$ e $r^2 e^{rx}$:

$$ (ar^2 + br + c)\,e^{rx} = 0 $$

A exponencial nunca vale zero. Então quem tem que ser zero é o parêntese.

::: formula Equação característica {#caracteristica}
$$
\begin{aligned}
ay'' + by' + cy &= 0 \\
ar^2 + br + c &= 0
\end{aligned}
$$
representa: A equação diferencial vira uma equação de segundo grau. Cada raiz $r$ dá uma solução $e^{rx}$.
letras:
- $a$, $b$, $c$ | números, com $a$ diferente de zero
- $r$ | a taxa da exponencial, que se quer achar
usar: Sempre que os coeficientes forem **números** e o lado direito for zero.
condicoes: Coeficientes constantes. Se houver um $x$ na frente de $y''$ ou de $y'$, o caminho é outro: [Cauchy-Euler](edo/cauchy-euler) ou [séries](edo/series).
reconhecer: $y''$, $y'$ e $y$ com números na frente, e zero do outro lado.
relacoes: Leia $y''$ como $r^2$, $y'$ como $r$ e $y$ como 1. É a mesma ideia da [recorrência com dois termos](discreta/recorrencia#caracteristica).
:::

## Por que a resposta tem duas constantes {#duas}

**Somar soluções dá solução.** Ponha $y = c_1 y_1 + c_2 y_2$ na equação e separe as partes. A de $y_1$ dá zero, a de $y_2$ dá zero, e zero mais zero é zero. Isso se chama **superposição**, e só vale em equação linear com zero do lado direito.

**E são necessárias duas.** Para saber como a porta vai andar, não basta a abertura inicial. É preciso saber também a velocidade inicial. Duas informações, duas constantes.

Só há um cuidado: as duas soluções têm que ser diferentes de verdade. Se uma é a outra vezes um número, é uma só, repetida. A aula de [wronskiano](edo/reducao#independentes) trata disso.

## Os três casos {#casos}

Quem decide é o que está dentro da raiz quadrada, $b^2 - 4ac$:

| $b^2 - 4ac$ | As raízes | A porta |
|---|---|---|
| positivo | duas, reais | fecha devagar |
| zero | uma, dupla | fecha na medida |
| negativo | duas, complexas | vai e volta |

::: formula Duas raízes reais {#reais}
$$ y = c_1 e^{r_1 x} + c_2 e^{r_2 x} $$
representa: Uma mistura de duas exponenciais, cada uma com sua taxa.
letras:
- $r_1$ e $r_2$ | as raízes da característica
- $c_1$ e $c_2$ | ajustadas pelas condições iniciais
usar: Quando $b^2 - 4ac$ é positivo.
condicoes: Raízes diferentes.
reconhecer: A característica fatora, como $(r - 3)(r + 2)$, ou sobra uma raiz quadrada, como $-2 \pm \sqrt{3}$.
relacoes: Raiz negativa some com o tempo, e raiz positiva cresce sem parar. Raiz zero dá uma constante.
:::

::: formula Raiz dupla {#dupla}
$$ y = (c_1 + c_2 x)\,e^{rx} $$
representa: A mesma exponencial, multiplicada por uma reta.
letras:
- $r$ | a raiz repetida, $-\frac{b}{2a}$
usar: Quando $b^2 - 4ac = 0$.
condicoes: A raiz é a mesma nas duas vezes.
reconhecer: A característica é um quadrado perfeito, como $(r + 3)^2$.
relacoes: É a fronteira entre vaivém e fechar devagar. O $x$ na frente aparece também nas [recorrências](discreta/recorrencia#raiz-dupla).
:::

**De onde vem o $x$?** Com uma raiz só, $c_1 e^{rx} + c_2 e^{rx}$ é uma constante só, e faltaria a segunda solução. Teste $y = xe^{rx}$. As derivadas são $(1 + rx)e^{rx}$ e $(2r + r^2 x)e^{rx}$. Na equação, fica:

$$ \left[ (ar^2 + br + c)\,x + (2ar + b) \right] e^{rx} $$

O primeiro parêntese é zero, porque $r$ é raiz. O segundo também, porque a raiz dupla é $r = -\frac{b}{2a}$. Funciona, e só funciona quando a raiz é dupla.

::: formula Raízes complexas {#complexas}
$$
\begin{aligned}
r &= \alpha \pm \beta i \\
y &= e^{\alpha x} (c_1 \cos \beta x + c_2 \,\text{sen}\, \beta x)
\end{aligned}
$$
representa: Um vaivém, com o tamanho mudando conforme $e^{\alpha x}$.
letras:
- $\alpha$ | a parte real, que faz crescer ou sumir
- $\beta$ | a parte com $i$, sem sinal: a rapidez do vaivém
- $i$ | o número com $i^2 = -1$
usar: Quando $b^2 - 4ac$ é negativo.
condicoes: Coeficientes reais. As raízes vêm sempre em par, com $+$ e $-$.
reconhecer: Raiz quadrada de número negativo. $\sqrt{-36} = 6i$.
relacoes: Com $\alpha = 0$, o vaivém não perde força. É a oscilação do [circuito LC](eletromag/lc).
:::

**De onde vêm o cosseno e o seno?** Da fórmula de Euler, $e^{i\beta x} = \cos \beta x + i\,\text{sen}\, \beta x$. As duas soluções complexas são iguais, menos no sinal do seno. Somando as duas, sobra o cosseno. Subtraindo, sobra o seno. Pela superposição, os dois também são soluções, e são reais.

## Passo a passo {#passos}

Resolva $y'' - y' - 6y = 0$, com $y(0) = 1$ e $y'(0) = 8$.

1. **Característica.** $r^2 - r - 6 = 0$.
2. **Raízes.** $(r - 3)(r + 2) = 0$, então $r = 3$ e $r = -2$.
3. **Forma geral.** $y = c_1 e^{3x} + c_2 e^{-2x}$.
4. **Derive antes de usar as condições.** $y' = 3c_1 e^{3x} - 2c_2 e^{-2x}$.
5. **Troque $x$ por 0.** $c_1 + c_2 = 1$ e $3c_1 - 2c_2 = 8$. Sai $c_1 = 2$ e $c_2 = -1$.

Resposta: $y = 2e^{3x} - e^{-2x}$. Confira: $2 - 1 = 1$, e $6 + 2 = 8$.

::: cuidado A derivada do produto
Na raiz dupla e nas complexas, $y$ é um **produto**. Para usar $y'(0)$, derive com a regra do produto. Em $(c_1 + c_2 x)e^{rx}$, a derivada em zero é $c_2 + rc_1$, e não só $c_2$.
:::

## Ordem 3 ou mais {#ordem-maior}

A ideia é a mesma, com um polinômio de grau maior. Em $y''' - 3y'' + 4y = 0$, a característica é $r^3 - 3r^2 + 4 = 0$.

1. **Ache uma raiz no olho.** As inteiras dividem o último número: tente $\pm 1$, $\pm 2$, $\pm 4$. Com $r = -1$: $-1 - 3 + 4 = 0$. Serve.
2. **Divida** por $r + 1$. Sobra $r^2 - 4r + 4 = (r - 2)^2$.
3. **Monte.** A raiz $-1$ é simples, e a raiz 2 é dupla: $y = c_1 e^{-x} + (c_2 + c_3 x)\,e^{2x}$.

Uma raiz tripla ganha $1$, $x$ e $x^2$ na frente. São sempre tantas constantes quanto a ordem.

::: confira
Qual é a solução geral de $y'' + 9y = 0$? E de $y'' - 9y = 0$?
resposta:
Na primeira, $r^2 = -9$ e $r = \pm 3i$: $y = c_1 \cos 3x + c_2\,\text{sen}\,3x$. Na segunda, $r = \pm 3$: $y = c_1 e^{3x} + c_2 e^{-3x}$. O sinal muda tudo: uma vai e volta, a outra dispara.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| coeficientes numéricos e zero à direita | [característica](#ideia) e [os três casos](#casos) |
| $y(0)$ e $y'(0)$ dados | [derive e monte o sistema](#passos) |
| “sem oscilar”, “amortecimento crítico” | raiz dupla: $b^2 = 4ac$ |
| “oscila” | $b^2$ menor que $4ac$ |
| tem algo do lado direito | [coeficientes a determinar](edo/coeficientes) ou [variação](edo/variacao) |
| $x^2 y''$ e $xy'$ | [Cauchy-Euler](edo/cauchy-euler) |

## Exemplos resolvidos {#exemplos}

::: exemplo Raiz dupla, com duas condições
Resolva $y'' + 6y' + 9y = 0$, com $y(0) = 2$ e $y'(0) = -1$.
resolucao:
1. **Característica.** $r^2 + 6r + 9 = (r + 3)^2$. Raiz dupla, $r = -3$.
2. **Forma geral.** $y = (c_1 + c_2 x)\,e^{-3x}$.
3. **Primeira condição.** $y(0) = c_1 = 2$.
4. **Derive.** $y' = c_2 e^{-3x} - 3(c_1 + c_2 x)\,e^{-3x}$. Em zero, $c_2 - 3c_1 = -1$, e $c_2 = 5$.

Resposta: $y = (2 + 5x)\,e^{-3x}$.
:::

::: exemplo Raízes complexas
Ache a solução geral de $y'' - 4y' + 13y = 0$.
resolucao:
1. **Característica.** $r^2 - 4r + 13 = 0$.
2. **Dentro da raiz:** $16 - 52 = -36$, e $\sqrt{-36} = 6i$.
3. **Raízes.** $r = \frac{4 \pm 6i}{2} = 2 \pm 3i$. Então $\alpha = 2$ e $\beta = 3$.

Resposta: $y = e^{2x} (c_1 \cos 3x + c_2\,\text{sen}\, 3x)$.

O 4 e o 6 são **ambos** divididos por 2. Dividir só um deles é um erro comum.
:::

::: exemplo Quando não fatora
Ache a solução geral de $y'' + 4y' + y = 0$.
resolucao:
1. **Característica.** $r^2 + 4r + 1 = 0$. Dentro da raiz: $16 - 4 = 12$.
2. **Raízes.** $r = \frac{-4 \pm \sqrt{12}}{2}$. Como $\sqrt{12} = 2\sqrt{3}$, $r = -2 \pm \sqrt{3}$.

Resposta: $y = c_1 e^{(-2 + \sqrt{3})x} + c_2 e^{(-2 - \sqrt{3})x}$.

São reais, mesmo com a raiz quadrada: $-0{,}27$ e $-3{,}73$. O caso complexo só aparece quando o número dentro da raiz é negativo.
:::

::: exemplo O freio certo da porta
Em $2x'' + bx' + 8x = 0$, que $b$ fecha a porta mais rápido, sem passar do ponto? E o que acontece com $b = 4$ e $b = 20$?
resolucao:
**Na medida** é a raiz dupla: $b^2 - 4 \cdot 2 \cdot 8 = 0$. Então $b^2 = 64$ e $b = 8$. A raiz é $r = -\frac{8}{4} = -2$, e $x = (c_1 + c_2 t)\,e^{-2t}$.

**Com $b = 4$:** $16 - 64 = -48$, negativo. As raízes são $-1 \pm \sqrt{3}\,i$, e a porta vai e volta.

**Com $b = 20$:** $400 - 64 = 336$, positivo. As raízes são $-0{,}42$ e $-9{,}58$. A parte com $-0{,}42$ demora a sumir, e a porta fecha devagar.

O freio mais forte deixou a porta **mais lenta**. É por isso que ele precisa de regulagem.
:::

::: exemplo Da solução para a equação
Que equação tem a solução geral $y = e^{-x}(c_1 \cos 2x + c_2\,\text{sen}\, 2x)$?
resolucao:
1. **Leia as raízes.** $\alpha = -1$ e $\beta = 2$: $r = -1 \pm 2i$.
2. **Monte a característica.** $r + 1 = \pm 2i$, então $(r + 1)^2 = -4$, que é $r^2 + 2r + 5 = 0$.
3. **Traduza.** $r^2$ é $y''$, $r$ é $y'$ e 1 é $y$.

Resposta: $y'' + 2y' + 5y = 0$.
:::

## Resumo {#resumo}

- Troque $y''$, $y'$ e $y$ por $r^2$, $r$ e 1, e ache as raízes.
- Reais e diferentes: $c_1 e^{r_1 x} + c_2 e^{r_2 x}$.
- Dupla: $(c_1 + c_2 x)\,e^{rx}$.
- Complexas $\alpha \pm \beta i$: $e^{\alpha x}(c_1 \cos \beta x + c_2\,\text{sen}\, \beta x)$.
- As condições entram no fim: em $y$ e em $y'$.
- Só serve com coeficientes constantes e zero do lado direito.

## Fontes {#fontes}

- Boyce e DiPrima, *Equações diferenciais elementares e problemas de valores de contorno*, 10. ed., LTC, 2015, seções 3.1 (coeficientes constantes), 3.3 (raízes complexas), 3.4 (raízes repetidas), 3.7 (vibrações) e 4.2 (ordem maior). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/boycediffeqbr10/details.html)
- Paul Dawkins, *Paul’s Online Math Notes*, Universidade Lamar: [Real Roots](https://tutorial.math.lamar.edu/Classes/DE/RealRoots.aspx), [Complex Roots](https://tutorial.math.lamar.edu/Classes/DE/ComplexRoots.aspx) e [Repeated Roots](https://tutorial.math.lamar.edu/Classes/DE/RepeatedRoots.aspx).
- Jiří Lebl, *Notes on Diffy Qs*, seções [2.1](https://www.jirka.org/diffyqs/html/solinear_section.html), [2.2](https://www.jirka.org/diffyqs/html/sec_ccsol.html) e [2.4](https://www.jirka.org/diffyqs/html/sec_mv.html). Livro aberto. A 2.4 trata de molas e freios.
- MIT OpenCourseWare 18.03SC, [Modes and the Characteristic Equation](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-ii-second-order-constant-coefficient-linear-equations/modes-and-the-characteristic-equation/) e [Damped Harmonic Oscillators](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-ii-second-order-constant-coefficient-linear-equations/damped-harmonic-oscillators/). Vídeos e exercícios com gabarito.
