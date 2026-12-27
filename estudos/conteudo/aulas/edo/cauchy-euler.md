---
de: EDO
assunto: Cauchy-Euler
resumo: Como resolver a equação em que cada derivada vem com a potência de x do mesmo tamanho, usando y igual a x elevado a r.
conferida: 2026-12-26
---

## A parede do cano {#problema}

Um cano leva água a 80 °C. A parede dele começa a 1 cm do centro e termina a 3 cm, onde está a 30 °C. Qual é a temperatura no meio da parede, a 2 cm?

A resposta rápida é 55 °C, a média. Está errada. O calor sai em todas as direções e, quanto mais longe do centro, maior é a área por onde ele passa. A temperatura cai depressa no começo e devagar depois.

![À esquerda, o corte do cano, com 80 graus dentro e 30 fora. À direita, uma curva que cai de 80 a 30 e passa abaixo da reta](cano.svg "A linha reta seria a média. A temperatura de verdade é a curva.")

Com o calor já estabilizado, a física diz que a temperatura $T$ obedece a

$$ x^2\,T'' + x\,T' = 0 $$

onde $x$ é a distância até o centro. Os coeficientes têm $x$, então a [equação característica](edo/homogenea#ideia) não serve. Mas repare no desenho da equação: $x^2$ com a segunda derivada, $x$ com a primeira.

## A ideia: potências {#ideia}

Com coeficientes numéricos, a exponencial funcionava porque derivar não muda o tipo dela. Aqui, quem funciona é a **potência** $x^r$. Cada derivada baixa o expoente em um, e o $x$ da frente o sobe de volta:

- $x \cdot (x^r)' = x \cdot r x^{r-1} = r\,x^r$
- $x^2 \cdot (x^r)'' = x^2 \cdot r(r - 1) x^{r-2} = r(r - 1)\,x^r$

Todas as parcelas viram números vezes o mesmo $x^r$. Ponha em evidência, e o parêntese tem que ser zero.

::: formula Equação de Cauchy-Euler {#equacao}
$$
\begin{aligned}
ax^2 y'' + bxy' + cy &= 0 \\
a\,r(r - 1) + b\,r + c &= 0
\end{aligned}
$$
representa: A tentativa $y = x^r$ transforma a equação diferencial em uma de segundo grau.
letras:
- $a$, $b$, $c$ | números, com $a$ diferente de zero
- $r$ | o expoente de $x$, que se quer achar
usar: Quando cada derivada vem com a potência de $x$ do mesmo tamanho.
condicoes: $x > 0$. Em $x = 0$, o termo com $y''$ some, e as soluções podem não existir ali.
reconhecer: $x^2$ com $y''$, $x$ com $y'$ e um número com $y$.
relacoes: Abrindo o parêntese, fica $ar^2 + (b - a)r + c = 0$. É quase a [característica](edo/homogenea#caracteristica), com $b - a$ no meio.
:::

::: cuidado O meio é b − a
O $y''$ não vira $r^2$: vira $r(r - 1)$, que é $r^2 - r$. Quem escreve $ar^2 + br + c = 0$, como na característica comum, acha as raízes erradas.
:::

## Os três casos {#casos}

::: formula As formas da solução {#formas}
$$
\begin{aligned}
&\text{reais: } \; c_1 x^{r_1} + c_2 x^{r_2} \\
&\text{dupla: } \; (c_1 + c_2 \ln x)\,x^r \\
&\text{complexas: } \; x^\alpha (c_1 C + c_2 S)
\end{aligned}
$$
representa: As mesmas três formas de sempre, com $x^r$ no lugar da exponencial e $\ln x$ no lugar de $x$.
letras:
- $r_1$, $r_2$, $r$ | as raízes da equação de segundo grau
- $\alpha$ e $\beta$ | as partes de $r = \alpha \pm \beta i$
- $C$ e $S$ | $\cos(\beta \ln x)$ e $\text{sen}(\beta \ln x)$
usar: Depois de achar as raízes. Quem decide o caso é o que está dentro da raiz quadrada.
condicoes: $x > 0$, para o logaritmo existir.
reconhecer: Duas raízes, uma só ou raiz de número negativo.
relacoes: Compare com os [casos dos coeficientes numéricos](edo/homogenea#casos).
:::

### Por que aparece o logaritmo {#logaritmo}

Troque a variável: chame $t = \ln x$, ou seja, $x = e^t$. Então $x^r = e^{rt}$. A equação de Cauchy-Euler, escrita em $t$, vira uma de coeficientes **numéricos**, e cada solução tem uma tradução:

| Em $t$ | Em $x$ |
|---|---|
| $e^{rt}$ | $x^r$ |
| $t\,e^{rt}$ | $x^r \ln x$ |
| $\cos \beta t$ | $\cos(\beta \ln x)$ |

Não há nada novo para decorar. É a aula de [segunda ordem](edo/homogenea), traduzida.

## Passo a passo {#passos}

Resolva $x^2 y'' + 2xy' - 6y = 0$, com $y(1) = 3$ e $y'(1) = 1$.

1. **Confira o tipo.** $x^2$ com $y''$ e $x$ com $y'$. É Cauchy-Euler, com $a = 1$, $b = 2$ e $c = -6$.
2. **Monte a equação de $r$.** $r(r - 1) + 2r - 6 = r^2 + r - 6 = 0$.
3. **Raízes.** $(r - 2)(r + 3) = 0$: $r = 2$ e $r = -3$.
4. **Forma geral.** $y = c_1 x^2 + c_2 x^{-3}$.
5. **As condições.** $y' = 2c_1 x - 3c_2 x^{-4}$. Em $x = 1$: $c_1 + c_2 = 3$ e $2c_1 - 3c_2 = 1$. Sai $c_1 = 2$ e $c_2 = 1$.

Resposta: $y = 2x^2 + \frac{1}{x^3}$.

As condições costumam vir em $x = 1$, e não em zero. É porque $\ln 1 = 0$ e todas as potências de 1 valem 1.

## Com algo do lado direito {#lado-direito}

A solução continua sendo [homogênea mais particular](edo/coeficientes#geral). Para a particular há dois caminhos:

**Potência à direita.** Se $f = x^k$ e $k$ não é raiz, chute $y_p = Kx^k$. Todas as parcelas viram $x^k$, e sai o $K$. Se $k$ é raiz simples, chute $Kx^k \ln x$.

**Qualquer outra coisa.** Use [variação de parâmetros](edo/variacao#formula). Antes, **divida tudo por $ax^2$**, porque a fórmula exige $y''$ sozinho.

::: confira
Qual é a equação de $r$ em $x^2 y'' + 5xy' + 4y = 0$? E a solução geral?
resposta:
$r(r - 1) + 5r + 4 = r^2 + 4r + 4 = (r + 2)^2$. Raiz dupla $-2$. A solução é $y = \frac{c_1 + c_2 \ln x}{x^2}$.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| $x^2 y''$, $xy'$ e $y$, zero à direita | [$y = x^r$](#ideia) |
| falta o termo com $y'$ ou com $y$ | é o mesmo tipo, com $b = 0$ ou $c = 0$ |
| $x^3 y'''$ | $r(r - 1)(r - 2)$ no lugar dele |
| potência de $x$ à direita | [chute uma potência](#lado-direito) |
| $x^2 e^x$ ou outra função à direita | [variação](edo/variacao), depois de dividir |
| $(x^2 + 1)y''$ ou $xy''$ com $y$ | não é deste tipo: [séries](edo/series) |

## Exemplos resolvidos {#exemplos}

::: exemplo A temperatura no meio do cano
Resolva $x^2 T'' + xT' = 0$, com $T(1) = 80$ e $T(3) = 30$, e ache $T(2)$.
resolucao:
1. **Equação de $r$.** $r(r - 1) + r = r^2 = 0$. Raiz dupla $r = 0$.
2. **Forma geral.** $T = (c_1 + c_2 \ln x)\,x^0 = c_1 + c_2 \ln x$.
3. **Por dentro.** $T(1) = c_1 = 80$, porque $\ln 1 = 0$.
4. **Por fora.** $80 + c_2 \ln 3 = 30$, então $c_2 = -\frac{50}{\ln 3} \approx -45{,}5$.
5. **No meio.** $T(2) = 80 - 45{,}5 \cdot 0{,}693$, perto de 48 °C.

Fica abaixo da média de 55 °C, como a figura mostra: a queda maior acontece perto da água.
:::

::: exemplo Raiz dupla com fração
Ache a solução geral de $4x^2 y'' + 8xy' + y = 0$, com $x > 0$.
resolucao:
1. **Equação de $r$.** $4r(r - 1) + 8r + 1 = 0$, que é $4r^2 + 4r + 1 = 0$.
2. **Raízes.** É $(2r + 1)^2$, então $r = -\frac{1}{2}$, dupla.

Resposta: $y = \frac{c_1 + c_2 \ln x}{\sqrt{x}}$, porque $x^{-1/2} = \frac{1}{\sqrt{x}}$.
:::

::: exemplo Raízes complexas
Ache a solução geral de $x^2 y'' + 3xy' + 10y = 0$, com $x > 0$.
resolucao:
1. **Equação de $r$.** $r(r - 1) + 3r + 10 = 0$, que é $r^2 + 2r + 10 = 0$.
2. **Raízes.** Dentro da raiz: $4 - 40 = -36$. Então $r = \frac{-2 \pm 6i}{2} = -1 \pm 3i$.
3. **Leia.** $\alpha = -1$ e $\beta = 3$.

Resposta:

$$
\begin{aligned}
y &= \frac{c_1}{x} \cos(3 \ln x) \\
  &\quad + \frac{c_2}{x}\,\text{sen}(3 \ln x)
\end{aligned}
$$

O logaritmo fica **dentro** do cosseno. Escrever $\cos 3x$ é misturar os dois métodos.
:::

::: exemplo Uma potência à direita
Resolva $x^2 y'' - 4xy' + 6y = 4x$, com $x > 0$.
resolucao:
1. **Homogênea.** $r^2 - 5r + 6 = 0$: raízes 2 e 3. $y_h = c_1 x^2 + c_2 x^3$.
2. **Chute.** O expoente à direita é 1, que não é raiz. $y_p = Kx$.
3. **Ponha na equação.** $y_p'' = 0$ e $y_p' = K$: $-4Kx + 6Kx = 4x$. Então $K = 2$.

Resposta: $y = c_1 x^2 + c_2 x^3 + 2x$.

**Se fosse $2x^2$ à direita**, o 2 é raiz, e o chute seria $Kx^2 \ln x$. A conta dá $K = -2$.
:::

::: exemplo Ordem três
Ache a solução geral de $x^3 y''' - 3x^2 y'' + 6xy' - 6y = 0$, com $x > 0$.
resolucao:
1. **Equação de $r$.**

   $$
   \begin{aligned}
   &r(r - 1)(r - 2) - 3r(r - 1) \\
   &\quad + 6r - 6 = 0
   \end{aligned}
   $$

2. **Fator comum.** $6r - 6 = 6(r - 1)$, então $r - 1$ está em tudo. Tirando ele, sobra $r(r - 2) - 3r + 6$.
3. **Arrume o que sobrou:** $r^2 - 5r + 6 = (r - 2)(r - 3)$. As raízes são 1, 2 e 3.

Resposta: $y = c_1 x + c_2 x^2 + c_3 x^3$.

Antes de abrir tudo, procure o fator comum. Ele quase sempre existe.
:::

## Resumo {#resumo}

- Cada derivada com a potência de $x$ do mesmo tamanho: teste $y = x^r$.
- $a\,r(r - 1) + b\,r + c = 0$. O número do meio é $b - a$.
- Reais: $x^{r_1}$ e $x^{r_2}$. Dupla: $x^r$ e $x^r \ln x$. Complexas: $x^\alpha$ com $\cos$ e $\text{sen}$ de $\beta \ln x$.
- É a segunda ordem comum, com $\ln x$ no lugar de $x$.
- Para variação de parâmetros, divida tudo por $ax^2$ antes.

## Fontes {#fontes}

- Boyce e DiPrima, *Equações diferenciais elementares e problemas de valores de contorno*, 10. ed., LTC, 2015, seção 5.4 (equações de Euler e pontos singulares regulares). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/boycediffeqbr10/details.html)
- Paul Dawkins, *Paul’s Online Math Notes*, Universidade Lamar: [Euler Equations](https://tutorial.math.lamar.edu/Classes/DE/EulerEquations.aspx), com os três casos resolvidos.
- William Trench, *Elementary Differential Equations with Boundary Value Problems*, [seção 7.5](https://math.libretexts.org/Bookshelves/Differential_Equations/Elementary_Differential_Equations_with_Boundary_Value_Problems_(Trench)/07%3A_Series_Solutions_of_Linear_Second_Order_Equations/7.05%3A_Regular_Singular_Points_Euler_Equations). Livro aberto, com a troca $x = e^t$.
- Jiří Lebl, *Notes on Diffy Qs*, [seção 4.10](https://www.jirka.org/diffyqs/html/dirichdisc_section.html). Livro aberto. É de um capítulo mais adiante, e lá a equação aparece no calor de um disco.
