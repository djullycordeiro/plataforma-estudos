---
de: EDO
assunto: Bernoulli e substituição
resumo: Como trocar a variável para que uma equação difícil vire linear ou separável, e como saber qual troca fazer.
conferida: 2026-12-26
---

## Um lago com limite {#problema}

Dez peixes são soltos em um lago vazio. No começo eles se multiplicam à vontade, e nascem $0{,}5\,y$ por ano, onde $y$ é a quantidade de peixes. Depois a comida aperta. As disputas dependem de encontros entre dois peixes, e o número de encontros cresce com $y^2$. Juntando as duas coisas:

$$ y' = 0{,}5\,y - 0{,}01\,y^2 $$

![Curva em forma de S que começa em 10, passa por 25 e se aproxima de 50](lago.svg "O lago cresce rápido, freia e para perto de 50.")

O limite já se vê na equação. O crescimento para quando $y' = 0$, ou seja, $0{,}5\,y = 0{,}01\,y^2$, que dá $y = 50$. Mas quantos peixes há depois de 3 anos?

O $y^2$ impede o uso do [fator integrante](edo/linear#fator). Separar é possível, só que a integral pede frações parciais. Existe um caminho mais curto: mudar a pergunta.

## A ideia: contar outra coisa {#ideia}

Em vez de contar **peixes por lago**, conte **lago por peixe**: $v = \frac{1}{y}$. Com 10 peixes, cada um tem $\frac{1}{10}$ do lago. A informação é a mesma, e a equação fica mais simples.

Para trocar, falta escrever $y'$ com a nova letra. Como $y$ depende do tempo, a derivada de $v = y^{-1}$ usa a regra da cadeia: $v' = -y^{-2} y'$. Agora multiplique a equação inteira por $-y^{-2}$:

$$
\begin{aligned}
-y^{-2} y' &= -0{,}5\,y^{-1} + 0{,}01 \\
v' &= -0{,}5\,v + 0{,}01
\end{aligned}
$$

O quadrado sumiu, e a equação ficou linear. Pelo fator integrante, $v = 0{,}02 + Ce^{-0{,}5t}$. No começo $v = 0{,}1$, então $C = 0{,}08$. Voltando para os peixes:

$$ y = \frac{1}{0{,}02 + 0{,}08\,e^{-0{,}5t}} $$

Toda substituição tem os mesmos passos:

1. **Escolha** a letra nova, $v$.
2. **Derive** a troca, para saber quanto vale $y'$.
3. **Reescreva tudo.** Não pode sobrar nenhum $y$.
4. **Resolva** para $v$ e **volte** para $y$.

## A equação de Bernoulli {#formula}

O lago é um caso de uma família inteira, em que a troca certa já é conhecida.

::: formula Equação de Bernoulli {#bernoulli}
$$
\begin{aligned}
y' + P(x)\,y &= Q(x)\,y^n \\
v &= y^{1 - n} \\
v' + (1 - n)P\,v &= (1 - n)Q
\end{aligned}
$$
representa: Uma equação que seria linear, se não fosse o $y^n$. A troca $v = y^{1-n}$ a torna linear.
letras:
- $n$ | a potência de $y$ do lado direito. Pode ser fração ou negativa
- $P$ e $Q$ | funções só de $x$, com os sinais
- $v$ | a nova incógnita
usar: Quando aparecem $y'$, $y$ e uma única outra potência de $y$.
condicoes: Forma padrão, com $y'$ sozinho. $n$ diferente de 0 e de 1, porque nesses casos a equação já é linear.
reconhecer: $y^2$, $y^3$, $\sqrt{y}$ ou $\frac{1}{y}$ do lado direito, multiplicando uma função de $x$.
relacoes: A terceira linha se resolve com o [fator integrante](edo/linear#passos). A curva do lago, chamada **logística**, é o caso $n = 2$.
:::

**De onde vem o $1 - n$?** Divida a equação por $y^n$: fica $y^{-n}y' + P\,y^{1-n} = Q$. A derivada de $y^{1-n}$ é $(1 - n)\,y^{-n}y'$, que é o primeiro termo, a menos de um número. É a única potência em que isso acontece.

## Passo a passo {#passos}

Resolva $y' + y = x y^2$.

1. **Ache o $n$.** $n = 2$, então $v = y^{-1}$ e $1 - n = -1$.
2. **Escreva a linear.** Multiplique $P = 1$ e $Q = x$ por $-1$: $v' - v = -x$.
3. **Resolva.** Com $\mu = e^{-x}$, fica $(e^{-x} v)' = -xe^{-x}$. Por partes, $e^{-x} v = xe^{-x} + e^{-x} + C$. Logo $v = x + 1 + Ce^x$.
4. **Volte.** Como $v = \frac{1}{y}$, $y = \frac{1}{x + 1 + Ce^x}$.
5. **Confira.** Chame o denominador de $D$. Então $y' = -\frac{1 + Ce^x}{D^2}$, e somar $y = \frac{D}{D^2}$ dá $\frac{x}{D^2}$. É o mesmo que $xy^2$. Certo.

::: cuidado Três descuidos
- Multiplicar só o $P$ por $1 - n$. O $Q$ também leva.
- Parar em $v$. A questão pede $y$.
- Esquecer $y = 0$. Dividir por $y^n$ joga fora essa solução quando $n$ é positivo. É a [solução perdida](edo/separaveis#perdida).
:::

## Quando só importa a razão {#homogenea}

Olhe para $y' = \frac{x^2 + y^2}{xy}$. Troque $x$ por $2x$ e $y$ por $2y$: em cima e embaixo aparece um 4, e a fração não muda. A inclinação só depende da **razão** $\frac{y}{x}$. Então é ela que vale a pena acompanhar.

::: formula Equação homogênea de primeira ordem {#razao}
$$
\begin{aligned}
y' &= F\left( \frac{y}{x} \right) \\
y &= vx, \quad y' = v + xv' \\
xv' &= F(v) - v
\end{aligned}
$$
representa: A inclinação é a mesma ao longo de cada reta que passa pela origem.
letras:
- $v$ | a razão $\frac{y}{x}$, que também muda com $x$
- $F$ | a conta que dá a inclinação, usando só a razão
usar: Frações em que todos os termos têm o mesmo grau.
condicoes: $x$ diferente de zero. Se algum número $v$ faz $F(v) = v$, a reta $y = vx$ também é solução.
reconhecer: Some os expoentes de cada termo. $x^2$, $xy$ e $y^2$ têm todos grau 2.
relacoes: A terceira linha é [separável](edo/separaveis#passos). O nome é o mesmo da [homogênea de segunda ordem](edo/homogenea), mas lá quer dizer outra coisa: zero do lado direito.
:::

O $y' = v + xv'$ é a regra do produto em $y = vx$, porque o $v$ também muda. Escrever só $y' = v$ é o erro que mais aparece.

## Quando só importa a soma {#combinacao}

Em $y' = (x + y)^2$, o $x$ e o $y$ só aparecem juntos, sempre na mesma soma. Troque a soma inteira por uma letra.

::: formula Troca de uma soma {#soma}
$$
\begin{aligned}
y' &= f(ax + by + c) \\
v &= ax + by + c \\
v' &= a + b\,f(v)
\end{aligned}
$$
representa: A inclinação só depende de uma combinação de $x$ e $y$. Ela vira a nova letra, e o $x$ some da conta.
letras:
- $a$, $b$ e $c$ | números, com $b$ diferente de zero
- $f$ | a conta feita com a soma
- $v$ | a soma inteira
usar: Quando a mesma soma se repete, ou aparece multiplicada por um número, como $x + 2y$ e $3x + 6y$.
condicoes: Não pode sobrar nenhum $x$ sozinho depois da troca.
reconhecer: Uma soma dentro de um quadrado, de uma raiz ou nos dois andares de uma fração.
relacoes: A terceira linha é [separável](edo/separaveis#passos): só tem $v$.
:::

## Qual troca escolher {#escolher}

| Você vê | Troque por |
|---|---|
| $y' + Py = Qy^n$ | $v = y^{1-n}$ |
| só a razão $\frac{y}{x}$ | $v = \frac{y}{x}$ |
| só a soma $ax + by + c$ | $v = ax + by + c$ |
| $y''$ e $y'$, sem $y$ | [$v = y'$](edo/linear#sem-y) |

Se a troca não simplificou, tente outra. Substituir é um chute educado, como nas integrais.

::: confira
Que troca você faria em $y' = \frac{x + y}{x}$? E em $xy' + y = y^3$?
resposta:
Na primeira, $v = \frac{y}{x}$, porque $y' = 1 + \frac{y}{x}$. Ela também é linear, e os dois caminhos servem. Na segunda, divida por $x$: $y' + \frac{1}{x} y = \frac{1}{x} y^3$. É Bernoulli com $n = 3$, e a troca é $v = y^{-2}$.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| $y'$, $y$ e uma potência de $y$ | [Bernoulli](#formula) |
| fração com termos do mesmo grau | [razão](#homogenea) |
| a mesma soma repetida | [troca da soma](#combinacao) |
| “cresce até um limite” | logística, que é [Bernoulli](#ideia) com $n = 2$ |
| $y$ só na primeira potência | não troque nada: é [linear](edo/linear#forma) |

## Exemplos resolvidos {#exemplos}

::: exemplo Quando o lago chega à metade?
No lago do começo, em quanto tempo há 25 peixes?
resolucao:
1. **Simplifique.** Multiplicando em cima e embaixo por 50: $y = \frac{50}{1 + 4e^{-0{,}5t}}$.
2. **Iguale a 25.** $1 + 4e^{-0{,}5t} = 2$, então $e^{-0{,}5t} = \frac{1}{4}$.
3. **Logaritmo.** $0{,}5\,t = \ln 4$, e $t = 2 \ln 4 \approx 2{,}8$ anos.

**Confira:** no gráfico, a curva passa por 25 pouco antes do 3. E em $t = 0$ a fórmula dá $\frac{50}{5} = 10$, como devia.
:::

::: exemplo Uma raiz no lugar da potência
Resolva $y' + 2y = 4\sqrt{y}$, com $y(0) = 9$.
resolucao:
1. **O $n$.** A raiz é $y^{1/2}$. Então $n = \frac{1}{2}$, $1 - n = \frac{1}{2}$ e $v = \sqrt{y}$.
2. **A linear.** $P = 2$ e $Q = 4$, os dois vezes $\frac{1}{2}$: $v' + v = 2$.
3. **Resolva.** $v = 2 + Ce^{-x}$. Com $v(0) = \sqrt{9} = 3$, $C = 1$.
4. **Volte.** $y = v^2$.

Resposta: $y = (2 + e^{-x})^2$.

**Confira em $x = 0$:** $y' = -2e^{-x}(2 + e^{-x})$ dá $-6$. Do outro lado, $4\sqrt{9} - 2 \cdot 9 = -6$. Certo.
:::

::: exemplo Potência três
Ache a solução geral de $y' + \frac{1}{x} y = x^2 y^3$, com $x > 0$.
resolucao:
1. **O $n$.** $n = 3$, então $v = y^{-2}$ e $1 - n = -2$.
2. **A linear.** $v' - \frac{2}{x} v = -2x^2$.
3. **Fator integrante.** $\mu = e^{-2 \ln x} = x^{-2}$. Fica $\left( \frac{v}{x^2} \right)' = -2$.
4. **Integre.** $\frac{v}{x^2} = -2x + C$, então $v = Cx^2 - 2x^3$.

Resposta: $\frac{1}{y^2} = Cx^2 - 2x^3$. E também $y = 0$.
:::

::: exemplo Só a razão importa
Resolva $y' = \frac{x^2 + y^2}{xy}$, com $y(1) = 2$.
resolucao:
1. **Escreva com a razão.** Dividindo cada termo: $y' = \frac{x}{y} + \frac{y}{x}$, que é $\frac{1}{v} + v$.
2. **Troque.** $v + xv' = \frac{1}{v} + v$. O $v$ se cancela: $xv' = \frac{1}{v}$.
3. **Separe e integre.** $v\,dv = \frac{dx}{x}$, então $\frac{v^2}{2} = \ln x + C$.
4. **A condição.** Em $x = 1$, $v = \frac{2}{1} = 2$. Logo $C = 2$, e $v^2 = 2 \ln x + 4$.
5. **Volte.** $y^2 = x^2 v^2$.

Resposta: $y^2 = x^2 (2 \ln x + 4)$, com $y > 0$.
:::

::: exemplo Só a soma importa
Resolva $y' = (x + y)^2$.
resolucao:
1. **Troque.** $v = x + y$, e então $v' = 1 + y'$.
2. **Reescreva.** $v' = 1 + v^2$. O $x$ sumiu.
3. **Separe e integre.** $\frac{dv}{1 + v^2} = dx$ dá $\arctan v = x + C$.
4. **Volte.** $x + y = \text{tg}(x + C)$.

Resposta: $y = \text{tg}(x + C) - x$.
:::

::: exemplo A mesma soma nos dois andares
Resolva $y' = \frac{x + y + 1}{x + y - 1}$.
resolucao:
1. **Troque.** Com $v = x + y$:

   $$ v' = 1 + \frac{v + 1}{v - 1} = \frac{2v}{v - 1} $$

2. **Separe.** $\frac{v - 1}{v}\,dv = 2\,dx$, que é $\left( 1 - \frac{1}{v} \right) dv = 2\,dx$.
3. **Integre.** $v - \ln |v| = 2x + C$.
4. **Volte.** $x + y - \ln |x + y| = 2x + C$.

Resposta: $y - x - \ln |x + y| = C$. Fica implícita, porque o $y$ está dentro e fora do logaritmo.

Repare no passo 2: quebrar a fração em duas é o que deixa a integral fácil.
:::

## Resumo {#resumo}

- Substituir é escolher uma letra nova, derivar a troca, reescrever tudo e depois voltar.
- Bernoulli: $y' + Py = Qy^n$ vira linear com $v = y^{1-n}$. Multiplique $P$ **e** $Q$ por $1 - n$.
- Só a razão: $y = vx$ e $y' = v + xv'$. Vira separável.
- Só a soma: $v = ax + by + c$ e $v' = a + by'$. Vira separável.
- Com $n$ positivo, $y = 0$ também é solução.

## Fontes {#fontes}

- Boyce e DiPrima, *Equações diferenciais elementares e problemas de valores de contorno*, 10. ed., LTC, 2015, seção 2.5 (população com limite, a curva do lago). As trocas desta aula não têm seção própria nele. [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/boycediffeqbr10/details.html)
- Jiří Lebl, *Notes on Diffy Qs*, [seção 1.5](https://www.jirka.org/diffyqs/html/substitution_section.html). Livro aberto, com uma tabela de trocas para tentar.
- Paul Dawkins, *Paul’s Online Math Notes*, Universidade Lamar: [Bernoulli](https://tutorial.math.lamar.edu/Classes/DE/Bernoulli.aspx) e [Substitutions](https://tutorial.math.lamar.edu/Classes/DE/Substitutions.aspx).
- William Trench, *Elementary Differential Equations with Boundary Value Problems*, [seção 2.4](https://math.libretexts.org/Bookshelves/Differential_Equations/Elementary_Differential_Equations_with_Boundary_Value_Problems_(Trench)/02%3A_First_Order_Equations/2.04%3A_Transformation_of_Nonlinear_Equations_into_Separable_Equations). Livro aberto.
