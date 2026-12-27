---
de: EDO
assunto: Coeficientes a determinar
resumo: Como achar a solução quando há algo do lado direito, com um chute que imita esse lado e uma correção para quando ele repete.
conferida: 2026-12-26
---

## Empurrar o balanço {#problema}

Um balanço, solto, vai e volta no ritmo dele. Agora alguém o empurra. O movimento passa a ter duas partes: a do balanço sozinho e a que o empurrão impõe.

A equação do balanço solto tem zero do lado direito, e já sabemos [resolver](edo/homogenea). O empurrão entra no lugar do zero:

$$ ay'' + by' + cy = f(x) $$

E se o empurrão vier bem no ritmo do balanço? Aí cada volta soma com a anterior, e ele vai cada vez mais alto.

![Um vaivém que começa pequeno e fica cada vez maior, entre duas retas que se abrem](balanco.svg "Empurrar no ritmo certo faz a altura crescer sem parar.")

Esta aula resolve os dois casos. No segundo, a conta normal falha, e a falha avisa que algo especial está acontecendo.

## A resposta tem duas partes {#partes}

::: formula Solução da não homogênea {#geral}
$$ y = y_h + y_p $$
representa: Toda solução é a parte livre mais **uma** solução qualquer da equação completa.
letras:
- $y_h$ | a solução geral com zero à direita, com as constantes
- $y_p$ | uma solução **particular** da equação completa, sem constantes
usar: Em toda equação linear com algo do lado direito.
condicoes: A equação tem que ser linear.
reconhecer: $y$, $y'$ e $y''$ de um lado, e uma função só de $x$ do outro.
relacoes: $y_h$ sai da [equação característica](edo/homogenea#ideia). Esta aula e a de [variação de parâmetros](edo/variacao) são dois jeitos de achar $y_p$.
:::

**Por que basta uma?** Pegue duas soluções da equação completa e subtraia uma da outra. À esquerda fica a diferença. À direita, $f - f = 0$. Então duas soluções só diferem por uma solução da homogênea, e essas já estão todas em $y_h$.

## A ideia: imitar o lado direito {#ideia}

Que função, somada com suas derivadas, dá $4x^2$? Um polinômio. Dá $e^{3x}$? Uma exponencial igual. Dá $\cos x$? Uma mistura de cosseno e seno, porque um é a derivada do outro.

Essas funções têm uma propriedade rara: ao derivar, elas **continuam na mesma família**. Por isso dá para chutar a forma e deixar os números em aberto, para achar depois. São os coeficientes a determinar.

| $f(x)$ tem | O chute para $y_p$ |
|---|---|
| polinômio de grau 2 | $Ax^2 + Bx + C$ |
| $e^{kx}$ | $Ae^{kx}$ |
| $\cos kx$ ou $\text{sen}\, kx$ | $A \cos kx + B\,\text{sen}\, kx$ |
| $x\,e^{kx}$ | $(Ax + B)\,e^{kx}$ |
| $e^{kx} \cos mx$ | $e^{kx}(A \cos mx + B\,\text{sen}\, mx)$ |
| uma soma | um chute para cada parcela |

::: cuidado O chute tem que ser completo
- Se $f = 4x^2$, chute $Ax^2 + Bx + C$, mesmo sem $x$ e sem número em $f$. As derivadas do $x^2$ criam os dois.
- Se $f = \cos x$, ponha também o seno. O $y'$ vai criá-lo.
- O $k$ do chute é o mesmo de $f$. O que se procura são só os números da frente.
:::

## Quando o chute repete a homogênea {#repete}

Tente resolver $y'' - y' - 2y = 6e^{2x}$ com $y_p = Ae^{2x}$. A conta dá $4A - 2A - 2A = 0$. O lado esquerdo **sumiu**, e nenhum $A$ faz zero ser $6e^{2x}$.

Era de se esperar. As raízes da característica são 2 e $-1$, então $e^{2x}$ já é solução com zero à direita. Ela nunca vai dar outra coisa. É o empurrão no ritmo do balanço.

O conserto é o mesmo da [raiz dupla](edo/homogenea#dupla): multiplicar por $x$.

::: formula Correção do chute {#correcao}
$$ y_p = x^s \cdot (\text{chute}) $$
representa: Um $x$ para cada vez que o chute já aparece na homogênea.
letras:
- $s$ | 0 se não repete, 1 se repete uma raiz simples, 2 se repete uma raiz dupla
usar: Sempre depois de comparar o chute com $y_h$. É a primeira coisa a conferir.
condicoes: Multiplique o chute **inteiro**, e só o necessário para nenhuma parte repetir.
reconhecer: O $k$ de $e^{kx}$ é raiz da característica. Em $\cos kx$ e $\text{sen}\, kx$, compare $\pm ki$ com as raízes. Em polinômio, compare com $r = 0$.
relacoes: Na física, repetir se chama **ressonância**: a força externa tem o ritmo natural do sistema.
:::

Por isso a ordem importa: **primeiro $y_h$, depois o chute**.

## Passo a passo {#passos}

Resolva $y'' + 3y' + 2y = 4x^2$.

1. **Homogênea.** $r^2 + 3r + 2 = (r + 1)(r + 2)$. Então $y_h = c_1 e^{-x} + c_2 e^{-2x}$.
2. **Chute.** $y_p = Ax^2 + Bx + C$. Zero não é raiz, então não repete.
3. **Derive.** $y_p' = 2Ax + B$ e $y_p'' = 2A$.
4. **Ponha na equação** e junte por potência de $x$:

$$
\begin{aligned}
&2A\,x^2 + (6A + 2B)\,x \\
&\quad + (2A + 3B + 2C) = 4x^2
\end{aligned}
$$

5. **Compare.** O que está na frente de cada potência tem que ser igual dos dois lados:
   - $x^2$: $2A = 4$, então $A = 2$.
   - $x$: $12 + 2B = 0$, então $B = -6$.
   - número: $4 - 18 + 2C = 0$, então $C = 7$.
6. **Some as partes.** $y = c_1 e^{-x} + c_2 e^{-2x} + 2x^2 - 6x + 7$.

::: cuidado As condições iniciais são do y inteiro
Só ache $c_1$ e $c_2$ **depois** de somar $y_p$. Quem usa $y(0)$ só na homogênea erra as duas constantes.
:::

## Quando o chute não serve {#nao-serve}

O método só funciona se as duas coisas valem:

- Os coeficientes são **números**. Com $x^2 y''$, não.
- $f(x)$ é feita de polinômios, exponenciais, senos e cossenos, somados ou multiplicados.

Com $\text{tg}\, x$, $\ln x$, $\frac{1}{x}$ ou $\frac{1}{\cos x}$, derivar cria funções novas sem parar, e nenhum chute fecha. Use [variação de parâmetros](edo/variacao).

::: confira
Que chute você faria em $y'' - 6y' + 9y = e^{3x}$?
resposta:
$Ax^2 e^{3x}$. A característica é $(r - 3)^2$, com raiz dupla 3. Então $e^{3x}$ e $xe^{3x}$ já estão na homogênea, e é preciso multiplicar por $x$ duas vezes.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| polinômio, exponencial, seno ou cosseno à direita | [chute](#ideia) |
| $k$ do chute é raiz da característica | [multiplique por $x$](#repete) |
| $f$ é uma soma | ache um $y_p$ para cada parcela e some |
| “força externa”, “fonte” no circuito | é o $f(x)$ |
| “ressonância” | a força tem o ritmo natural |
| $\text{tg}$, $\ln$ ou $\frac{1}{x}$ à direita | [variação de parâmetros](edo/variacao) |

## Exemplos resolvidos {#exemplos}

::: exemplo O chute que repete
Ache uma solução particular de $y'' - y' - 2y = 6e^{2x}$.
resolucao:
1. **Homogênea.** Raízes 2 e $-1$. O 2 repete, e é simples.
2. **Chute corrigido.** $y_p = Axe^{2x}$.
3. **Derive.** $y_p' = A(1 + 2x)e^{2x}$ e $y_p'' = A(4 + 4x)e^{2x}$.
4. **Ponha na equação** e divida por $e^{2x}$. À esquerda fica $A$ vezes $(4 + 4x) - (1 + 2x) - 2x$. À direita, 6.
5. **Compare.** Os termos com $x$ se cancelam, e sobra $3A = 6$.

Resposta: $y_p = 2xe^{2x}$.

O sumiço dos termos com $x$ é um bom sinal. Se eles não sumirem, há erro na derivada ou o chute não precisava do $x$.
:::

::: exemplo Um cosseno pede os dois
Ache uma solução particular de $y'' + 2y' + 5y = 10 \cos x$.
resolucao:
1. **Homogênea.** $r = -1 \pm 2i$. O chute tem $\pm i$, que não é raiz. Não repete.
2. **Chute.** $y_p = A \cos x + B\,\text{sen}\, x$.
3. **Derive.** $y_p' = -A\,\text{sen}\, x + B \cos x$, e $y_p'' = -y_p$.
4. **Compare os cossenos:** $-A + 2B + 5A = 10$, que é $4A + 2B = 10$.
5. **Compare os senos:** $-B - 2A + 5B = 0$, que é $A = 2B$.
6. **Resolva.** $10B = 10$, então $B = 1$ e $A = 2$.

Resposta: $y_p = 2 \cos x + \text{sen}\, x$.
:::

::: exemplo O balanço que cresce
Resolva $y'' + 4y = 8 \cos 2x$, com $y(0) = 0$ e $y'(0) = 0$.
resolucao:
1. **Homogênea.** $r = \pm 2i$, então $y_h = c_1 \cos 2x + c_2\,\text{sen}\, 2x$.
2. **Repete.** O empurrão tem o mesmo ritmo, 2. Chute $y_p = x(A \cos 2x + B\,\text{sen}\, 2x)$.
3. **Ponha na equação.** As partes com $x$ se cancelam. Sobra $4B \cos 2x - 4A\,\text{sen}\, 2x$, que tem que ser $8 \cos 2x$. Então $A = 0$ e $B = 2$.
4. **Some.** $y = y_h + 2x\,\text{sen}\, 2x$, com $c_1$ e $c_2$ ainda livres.
5. **As condições.** $y(0) = c_1 = 0$. E $y'(0) = 2c_2 = 0$.

Resposta: $y = 2x\,\text{sen}\, 2x$. O $2x$ na frente é a altura, que cresce sem parar. É a figura do começo da aula.
:::

::: exemplo Uma raiz dupla no caminho
Ache uma solução particular de $y'' - 2y' + y = 6xe^x$.
resolucao:
1. **Homogênea.** $(r - 1)^2$: raiz dupla 1. O chute para $6xe^x$ é $(Ax + B)e^x$, e repete duas vezes.
2. **Chute corrigido.** $y_p = x^2 (Ax + B)e^x$.
3. **Um atalho.** Escreva $y_p = u\,e^x$. Ao pôr na equação, tudo o que não é $u''$ se cancela, porque 1 é raiz dupla. Sobra $u'' = 6x$.
4. **Integre duas vezes.** $u = x^3$.

Resposta: $y_p = x^3 e^x$. É o chute com $A = 1$ e $B = 0$.

**Confira:** $y_p'' = (x^3 + 6x^2 + 6x)e^x$ e $y_p' = (x^3 + 3x^2)e^x$. Então $y_p'' - 2y_p' + y_p = 6xe^x$. Certo.
:::

::: exemplo Uma soma, com condições
Resolva $y'' - y = 2x$, com $y(0) = 0$ e $y'(0) = 0$.
resolucao:
1. **Homogênea.** $y_h = c_1 e^x + c_2 e^{-x}$.
2. **Chute.** $y_p = Ax + B$. Como $y_p'' = 0$, fica $-Ax - B = 2x$: $A = -2$ e $B = 0$.
3. **Some.** $y = c_1 e^x + c_2 e^{-x} - 2x$.
4. **As condições.** $c_1 + c_2 = 0$ e $c_1 - c_2 - 2 = 0$. Então $c_1 = 1$ e $c_2 = -1$.

Resposta: $y = e^x - e^{-x} - 2x$.

Usando as condições só na homogênea, sairia $c_1 = c_2 = 0$ e $y = -2x$. A derivada em zero seria $-2$, e não 0.
:::

::: exemplo Só a forma do chute
Sem achar os números, escreva o chute para $y'' - 4y = f(x)$, com (a) $f = x^2$; (b) $f = e^{2x}$; (c) $f = xe^{2x}$; (d) $f = e^x + \text{sen}\, 2x$.
resolucao:
As raízes são 2 e $-2$.

- **(a)** $Ax^2 + Bx + C$. Zero não é raiz.
- **(b)** $Axe^{2x}$. O 2 é raiz simples.
- **(c)** $x(Ax + B)\,e^{2x}$. Multiplica-se o chute inteiro.
- **(d)** $Ae^x + B \cos 2x + C\,\text{sen}\, 2x$. O ritmo 2 do seno é a raiz $\pm 2i$, que não é a raiz 2. Não repete.

A letra (d) engana muita gente: $e^{2x}$ e $\text{sen}\, 2x$ têm o mesmo número, mas raízes diferentes.
:::

## Resumo {#resumo}

- $y = y_h + y_p$. Ache $y_h$ primeiro.
- O chute imita o lado direito e tem que ser completo: polinômio inteiro, cosseno com seno.
- Repetiu a homogênea? Multiplique o chute inteiro por $x$. Raiz dupla, por $x^2$.
- Ponha na equação e compare os números na frente de cada função.
- As condições iniciais vão no $y$ completo.
- Coeficientes que não são números, ou $f$ como $\text{tg}\, x$: use variação de parâmetros.

## Fontes {#fontes}

- Boyce e DiPrima, *Equações diferenciais elementares e problemas de valores de contorno*, 10. ed., LTC, 2015, seções 3.5 (coeficientes indeterminados), 3.8 (vibrações forçadas) e 4.3 (ordem maior). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/boycediffeqbr10/details.html)
- Paul Dawkins, *Paul’s Online Math Notes*, Universidade Lamar: [Undetermined Coefficients](https://tutorial.math.lamar.edu/Classes/DE/UndeterminedCoefficients.aspx), com muitos chutes resolvidos.
- Jiří Lebl, *Notes on Diffy Qs*, seções [2.5](https://www.jirka.org/diffyqs/html/sec_nonhom.html) e [2.6](https://www.jirka.org/diffyqs/html/forcedo_section.html). Livro aberto. A 2.6 explica a ressonância.
- MIT OpenCourseWare 18.03SC, [Undetermined Coefficients](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-ii-second-order-constant-coefficient-linear-equations/undetermined-coefficients/) e [Pure Resonance](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-ii-second-order-constant-coefficient-linear-equations/pure-resonance/).
