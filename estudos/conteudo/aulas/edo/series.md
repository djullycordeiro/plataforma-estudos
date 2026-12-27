---
de: EDO
assunto: Séries de potências
resumo: Como resolver uma equação supondo que a resposta é um polinômio sem fim e deixando a equação ditar cada coeficiente.
conferida: 2026-12-26
---

## Uma calculadora que só soma e multiplica {#problema}

Por dentro, uma calculadora sabe somar e multiplicar. Como ela sabe quanto é $e^{0{,}1}$?

A função $e^x$ é a única que resolve $y' = y$ com $y(0) = 1$. Suponha que ela seja um polinômio sem fim, com coeficientes que ainda não conhecemos:

$$ y = a_0 + a_1 x + a_2 x^2 + a_3 x^3 + \ldots $$

Derive, termo a termo:

$$ y' = a_1 + 2a_2 x + 3a_3 x^2 + \ldots $$

A equação diz que as duas linhas são iguais. Então o que está na frente de cada potência é igual: $a_1 = a_0$, depois $2a_2 = a_1$, depois $3a_3 = a_2$, e assim por diante. Como $a_0 = y(0) = 1$, sai tudo: $1$, $1$, $\frac{1}{2}$, $\frac{1}{6}$, $\frac{1}{24}$…

Com só quatro termos, $e^{0{,}1} \approx 1 + 0{,}1 + 0{,}005 + 0{,}00017 = 1{,}10517$. É o que a calculadora mostra.

Esse é o método inteiro. A equação dita os coeficientes, um depois do outro. Ele funciona até quando a resposta não tem fórmula, e é o caminho quando os coeficientes têm $x$ e nenhum outro método serve.

![A curva do cosseno e quatro aproximações, que a acompanham por um trecho e depois se afastam](parciais.svg "O cosseno, em rosa, e as somas com 2, 3, 4 e 6 termos. Cada termo a mais acompanha a curva por mais tempo.")

## As derivadas da série {#derivadas}

::: formula Série de potências e derivadas {#serie}
$$
\begin{aligned}
y &= \sum_{n=0}^{\infty} a_n x^n \\
y' &= \sum_{n=1}^{\infty} n\,a_n x^{n-1} \\
y'' &= \sum_{n=2}^{\infty} n(n - 1)\,a_n x^{n-2}
\end{aligned}
$$
representa: Um polinômio com infinitos termos, e o que acontece com ele a cada derivada.
letras:
- $a_n$ | o coeficiente de $x^n$, que se quer achar
- $n$ | o número do termo: 0, 1, 2…
- $\sum$ | “some todos”, começando do número de baixo
usar: Equações lineares com $x$ nos coeficientes.
condicoes: Perto de um [ponto ordinário](#ordinario).
reconhecer: “Resolva por série de potências”, “relação de recorrência”, “primeiros termos”.
relacoes: $a_0 = y(0)$ e $a_1 = y'(0)$. São as duas constantes da solução geral.
:::

A soma de $y'$ começa em 1 porque a derivada apaga o termo constante. A de $y''$ começa em 2 porque apaga também o termo com $x$.

## Deixar tudo em x elevado a n {#indice}

Para juntar as parcelas, todas precisam da **mesma** potência. Em $y''$ está escrito $x^{n-2}$. Troque $n$ por $n + 2$ em todo lugar: a potência vira $x^n$, e a soma passa a começar em 0. É só mudar o nome do contador:

$$ y'' = \sum_{n=0}^{\infty} (n + 2)(n + 1)\,a_{n+2}\,x^n $$

Multiplicar por $x$ faz o contrário. Em $x\,y$ aparece $x^{n+1}$, então troque $n$ por $n - 1$, e o coeficiente de $x^n$ é $a_{n-1}$.

Faça essa conta uma vez para cada tipo de termo, e use a tabela daí em diante:

| Na equação | Na frente de $x^n$ |
|---|---|
| $y$ | $a_n$ |
| $y'$ | $(n + 1)\,a_{n+1}$ |
| $y''$ | $(n + 2)(n + 1)\,a_{n+2}$ |
| $x\,y$ | $a_{n-1}$ |
| $x^2 y$ | $a_{n-2}$ |
| $x\,y'$ | $n\,a_n$ |
| $x\,y''$ | $(n + 1)\,n\,a_{n+1}$ |
| $x^2 y''$ | $n(n - 1)\,a_n$ |

Coeficiente com número negativo, como $a_{-1}$, vale zero: esse termo não existe.

## Passo a passo {#passos}

Ache a solução geral de $y'' + xy' + 2y = 0$, em torno de $x = 0$.

1. **Escreva em $x^n$**, com a tabela:

   $$
   \begin{aligned}
   &(n + 2)(n + 1)\,a_{n+2} \\
   &\quad + n\,a_n + 2a_n = 0
   \end{aligned}
   $$

2. **Isole o de número maior.** É a **relação de recorrência**:

   $$
   \begin{aligned}
   a_{n+2} &= -\frac{(n + 2)\,a_n}{(n + 2)(n + 1)} \\
   &= -\frac{a_n}{n + 1}
   \end{aligned}
   $$

3. **Calcule os pares**, a partir de $a_0$:
   - $a_2 = -a_0$
   - $a_4 = -\frac{a_2}{3} = \frac{a_0}{3}$
   - $a_6 = -\frac{a_4}{5} = -\frac{a_0}{15}$
4. **Calcule os ímpares**, a partir de $a_1$:
   - $a_3 = -\frac{a_1}{2}$
   - $a_5 = -\frac{a_3}{4} = \frac{a_1}{8}$
   - $a_7 = -\frac{a_5}{6} = -\frac{a_1}{48}$
5. **Separe** o que tem $a_0$ do que tem $a_1$:

$$
\begin{aligned}
y_1 &= 1 - x^2 + \frac{x^4}{3} - \frac{x^6}{15} + \ldots \\
y_2 &= x - \frac{x^3}{2} + \frac{x^5}{8} - \frac{x^7}{48} + \ldots
\end{aligned}
$$

A solução geral é $y = a_0 y_1 + a_1 y_2$.

As duas são [independentes](edo/reducao#independentes): uma começa em 1 e a outra em $x$, então nenhuma é múltipla da outra.

::: cuidado Onde os pontos se perdem
- Somar parcelas com potências diferentes. Primeiro, tudo em $x^n$.
- Dar valor a $a_0$ e $a_1$ sem condição inicial. Eles são livres.
- Usar a regra com $n = 0$ e achar $a_0$. Com $n = 0$, ela dá o $a_2$.
:::

## Onde o método vale {#ordinario}

::: formula Ponto ordinário {#ponto}
$$
\begin{aligned}
P(x)\,y'' + Q(x)\,y' + R(x)\,y &= 0 \\
P(x_0) &\ne 0
\end{aligned}
$$
representa: Um ponto em que dá para isolar $y''$ sem dividir por zero. Ali a série comum funciona.
letras:
- $P$, $Q$, $R$ | polinômios sem fator em comum
- $x_0$ | o centro da série, quase sempre zero
usar: Antes de começar. É a verificação que autoriza o método.
condicoes: Se $P(x_0) = 0$, o ponto é **singular**, e o método é o de [Frobenius](edo/frobenius).
reconhecer: “Em torno do ponto ordinário”.
relacoes: A série converge pelo menos até o ponto singular mais próximo, contando os complexos.
:::

**Até onde ela vale?** Em $(1 + x^2)y'' + 4xy' + 2y = 0$, o $P$ vale zero em $x = \pm i$, que está à distância 1 do zero. Então a série vale pelo menos para $x$ entre $-1$ e 1. Em $y'' + xy' + 2y = 0$, o $P$ é 1 e nunca zera: ela vale para todo $x$.

**Se a condição vem em $x = 1$**, use potências de $x - 1$. O jeito prático é trocar a variável: $t = x - 1$, e depois resolver em torno de $t = 0$. Não se esqueça de trocar também o $x$ dos coeficientes por $t + 1$.

## Pela derivada, sem recorrência {#derivando}

Quando há condição inicial e só se pedem os primeiros termos, há um atalho. O coeficiente é a derivada no ponto, dividida pelo fatorial:

::: formula Coeficiente pela derivada {#taylor}
$$ a_n = \frac{y^{(n)}(x_0)}{n!} $$
representa: A série de Taylor. As derivadas em um só ponto determinam a função inteira.
letras:
- $y^{(n)}(x_0)$ | a derivada de ordem $n$, calculada no centro
- $n!$ | o fatorial: $1 \cdot 2 \cdot 3 \cdots n$
usar: Com condição inicial e poucos termos pedidos. Serve até em equação **não linear**.
condicoes: Dá para derivar a equação quantas vezes for preciso.
reconhecer: “Determine os primeiros termos”, com $y(0)$ dado.
relacoes: Não dá a regra geral. Para isso, use a [recorrência](#passos).
:::

A equação dá a primeira derivada. Derive a **equação** para achar a seguinte, e assim por diante.

::: confira
Em $y'' - x\,y' - y = 0$, qual é a relação de recorrência?
resposta:
Pela tabela, $(n + 2)(n + 1)\,a_{n+2}$ menos $n\,a_n$ menos $a_n$ dá zero. Então $a_{n+2} = \frac{(n + 1)\,a_n}{(n + 2)(n + 1)} = \frac{a_n}{n + 2}$.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “por série de potências”, em $x = 0$ | [tabela e recorrência](#passos) |
| “relação de recorrência” | pare no passo 2 |
| “duas soluções independentes” | a que tem $a_0$ e a que tem $a_1$ |
| $y(0)$ e $y'(0)$ dados | são o $a_0$ e o $a_1$ |
| “os primeiros termos”, com condição | [derive a equação](#derivando) |
| condição em $x = 1$ | potências de $x - 1$ |
| o que multiplica $y''$ zera no ponto | [Frobenius](edo/frobenius) |

## Exemplos resolvidos {#exemplos}

::: exemplo Quando a regra pula termos
Ache a solução geral de $y'' + x^2 y = 0$, até $x^9$.
resolucao:
1. **Em $x^n$,** o $y''$ dá $(n + 2)(n + 1)\,a_{n+2}$, e o $x^2 y$ dá $a_{n-2}$. A soma é zero.
2. **Recorrência:** $a_{n+2} = -\frac{a_{n-2}}{(n + 2)(n + 1)}$.
3. **Os primeiros.** Com $n = 0$ e $n = 1$ aparecem $a_{-2}$ e $a_{-1}$, que são zero. Então $a_2 = 0$ e $a_3 = 0$.
4. **De quatro em quatro.** Com $n = 2$, $a_4 = -\frac{a_0}{12}$. Com $n = 3$, $a_5 = -\frac{a_1}{20}$. E $a_6 = a_7 = 0$, porque vêm de $a_2$ e $a_3$.
5. **Mais uma volta.** $a_8 = -\frac{a_4}{56} = \frac{a_0}{672}$ e $a_9 = -\frac{a_5}{72} = \frac{a_1}{1440}$.

Resposta: $y = a_0 y_1 + a_1 y_2$, com

$$
\begin{aligned}
y_1 &= 1 - \frac{x^4}{12} + \frac{x^8}{672} - \ldots \\
y_2 &= x - \frac{x^5}{20} + \frac{x^9}{1440} - \ldots
\end{aligned}
$$
:::

::: exemplo Com condições iniciais
Em $y'' + xy' + 2y = 0$, com $y(0) = 2$ e $y'(0) = -1$, estime $y(0{,}5)$ com os termos até $x^5$.
resolucao:
1. **As constantes.** $a_0 = 2$ e $a_1 = -1$.
2. **Os outros**, com $a_{n+2} = -\frac{a_n}{n + 1}$: $a_2 = -2$, $a_3 = \frac{1}{2}$, $a_4 = \frac{2}{3}$ e $a_5 = -\frac{1}{8}$.
3. **Troque $x$ por 0,5**, um termo de cada vez:

$$
\begin{aligned}
y &\approx 2 - 0{,}5 - 0{,}5 + 0{,}0625 \\
&\quad + 0{,}0417 - 0{,}0039
\end{aligned}
$$

Resposta: $y(0{,}5) \approx 1{,}10$.

Os termos encolhem depressa, e isso mostra que poucos bastam. Com muitos mais, o valor é $1{,}098$.
:::

::: exemplo Um polinômio na frente de y″
Resolva $(1 + x^2)y'' + 4xy' + 2y = 0$.
resolucao:
1. **Em $x^n$.** O $x^2 y''$ entra com $n(n - 1)\,a_n$. Juntando tudo o que tem $a_n$:

   $$
   \begin{aligned}
   &n(n - 1) + 4n + 2 \\
   &\quad = n^2 + 3n + 2
   \end{aligned}
   $$

2. **Fatore.** É $(n + 1)(n + 2)$, igual ao que multiplica $a_{n+2}$.
3. **Recorrência.** $a_{n+2} = -a_n$. Só o sinal troca.

$$
\begin{aligned}
y_1 &= 1 - x^2 + x^4 - x^6 + \ldots \\
y_2 &= x - x^3 + x^5 - x^7 + \ldots
\end{aligned}
$$

São progressões geométricas de razão $-x^2$. A soma é conhecida, e a solução tem fórmula: $y = \frac{a_0 + a_1 x}{1 + x^2}$.

A progressão só soma um número finito com $x$ entre $-1$ e 1. É o alcance que o ponto singular $\pm i$ previa.
:::

::: exemplo A série que acaba
Em $y'' - xy' + my = 0$, ache a recorrência. O que acontece com $m = 4$?
resolucao:
1. **Em $x^n$,** o $y''$ dá $(n + 2)(n + 1)\,a_{n+2}$. O resto dá $-n\,a_n + m\,a_n$, que passa para o outro lado como $(n - m)\,a_n$.
2. **Recorrência:** $a_{n+2} = \frac{(n - m)\,a_n}{(n + 2)(n + 1)}$.
3. **Com $m = 4$:** $a_2 = \frac{-4a_0}{2} = -2a_0$ e $a_4 = \frac{-2a_2}{12} = \frac{a_0}{3}$.
4. **O seguinte:** com $n = 4$, o de cima é zero. $a_6 = 0$, e todos os pares depois dele também.

Uma das soluções é o polinômio $1 - 2x^2 + \frac{x^4}{3}$. Sempre que $m$ é um natural, uma das duas séries termina.
:::

::: exemplo Uma equação não linear
Ache os termos até $x^3$ da solução de $y' = x + y^2$, com $y(0) = 1$.
resolucao:
1. **A primeira derivada** sai da equação: $y'(0) = 0 + 1 = 1$.
2. **Derive a equação.** $y'' = 1 + 2yy'$. Em zero: $1 + 2 \cdot 1 \cdot 1 = 3$.
3. **De novo.** $y''' = 2(y')^2 + 2yy''$. Em zero: $2 + 6 = 8$.
4. **Divida pelos fatoriais.** $\frac{3}{2!} = \frac{3}{2}$ e $\frac{8}{3!} = \frac{4}{3}$.

Resposta: $y = 1 + x + \frac{3}{2} x^2 + \frac{4}{3} x^3 + \ldots$

Não há recorrência simples aqui, por causa do $y^2$. A derivada resolve.
:::

## Resumo {#resumo}

- Suponha $y = \sum a_n x^n$ e deixe tudo na mesma potência.
- Isole o coeficiente de número maior: é a recorrência.
- $a_0$ e $a_1$ são livres e valem $y(0)$ e $y'(0)$.
- Uma solução junta o que tem $a_0$, e a outra, o que tem $a_1$.
- Só vale em ponto ordinário, onde o que multiplica $y''$ não zera.
- Poucos termos e condição dada: derive a equação e divida pelos fatoriais.

## Fontes {#fontes}

- Boyce e DiPrima, *Equações diferenciais elementares e problemas de valores de contorno*, 10. ed., LTC, 2015, seções 5.1 (revisão de séries), 5.2 e 5.3 (perto de um ponto ordinário). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/boycediffeqbr10/details.html)
- Paul Dawkins, *Paul’s Online Math Notes*, Universidade Lamar: [Power Series](https://tutorial.math.lamar.edu/Classes/DE/PowerSeries.aspx) e [Series Solutions](https://tutorial.math.lamar.edu/Classes/DE/SeriesSolutions.aspx), com a troca de índice explicada devagar.
- Jiří Lebl, *Notes on Diffy Qs*, seções [7.1](https://www.jirka.org/diffyqs/html/powerseries_section.html) e [7.2](https://www.jirka.org/diffyqs/html/seriessols_section.html). Livro aberto.
- William Trench, *Elementary Differential Equations with Boundary Value Problems*, seções [7.3](https://math.libretexts.org/Bookshelves/Differential_Equations/Elementary_Differential_Equations_with_Boundary_Value_Problems_(Trench)/07%3A_Series_Solutions_of_Linear_Second_Order_Equations/7.03%3A_Series_Solutions_Near_an_Ordinary_Point_I) e [7.4](https://math.libretexts.org/Bookshelves/Differential_Equations/Elementary_Differential_Equations_with_Boundary_Value_Problems_(Trench)/07%3A_Series_Solutions_of_Linear_Second_Order_Equations/7.04%3A_Series_Solutions_Near_an_Ordinary_Point_II). Livro aberto.
