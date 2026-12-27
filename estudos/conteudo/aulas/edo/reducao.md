---
de: EDO
assunto: Redução de ordem e wronskiano
resumo: Como saber se duas soluções são mesmo diferentes e como achar a segunda quando só se conhece a primeira.
conferida: 2026-12-26
---

## Duas testemunhas {#problema}

Uma investigação precisa de duas testemunhas. Se a segunda só repete a primeira, com outras palavras, há duas pessoas e um depoimento só.

Com uma equação de segunda ordem é igual. A solução geral $y = c_1 y_1 + c_2 y_2$ precisa de duas soluções que tragam informações diferentes. Surgem duas perguntas:

1. Tenho duas soluções. Elas são mesmo diferentes, ou uma repete a outra?
2. Tenho só uma. Como achar a outra?

A segunda pergunta aparece muito quando os coeficientes têm $x$, porque aí a [equação característica](edo/homogenea#ideia) não serve. O enunciado entrega uma solução e pede a que falta.

## Diferentes de verdade {#independentes}

Duas funções são **independentes** quando nenhuma é a outra vezes um número. O jeito rápido de ver é dividir uma pela outra: se der uma constante, são a mesma coisa.

| Par | Divisão | Independentes? |
|---|---|---|
| $e^{2x}$ e $5e^{2x}$ | $5$ | não |
| $x$ e $x^2$ | $x$ | sim |
| $\cos x$ e $\text{sen}\, x$ | $\text{tg}\, x$ | sim |

Por que isso importa? Com $e^{2x}$ e $5e^{2x}$, a “solução geral” seria $(c_1 + 5c_2)e^{2x}$, que é uma constante só. Não daria para acertar $y(0)$ e $y'(0)$ ao mesmo tempo.

## O wronskiano {#wronskiano}

Uma função é constante quando sua derivada é zero. Então derive a divisão, pela regra do quociente:

$$ \left( \frac{y_2}{y_1} \right)' = \frac{y_1 y_2' - y_2 y_1'}{y_1^2} $$

O que está em cima é que decide. Ele se chama **wronskiano**.

::: formula Teste do wronskiano {#teste}
$$
\begin{aligned}
W &= \begin{vmatrix} y_1 & y_2 \\ y_1' & y_2' \end{vmatrix} \\
&= y_1 y_2' - y_2 y_1'
\end{aligned}
$$
representa: Mede se a divisão entre as duas soluções muda. Se $W$ não é zero, elas são independentes.
letras:
- $y_1$ e $y_2$ | as duas soluções
- $W$ | uma função de $x$, ou um número
usar: Para provar que $c_1 y_1 + c_2 y_2$ é a solução geral.
condicoes: As duas têm que resolver a **mesma** equação linear, com coeficientes contínuos no intervalo.
reconhecer: “Verifique se formam um conjunto fundamental”, “são linearmente independentes?”.
relacoes: É também o determinante do sistema que acha $c_1$ e $c_2$ a partir de $y(x_0)$ e $y'(x_0)$. Volta na [variação de parâmetros](edo/variacao).
:::

Com três funções, o determinante tem três linhas: as funções, as derivadas e as segundas derivadas.

::: cuidado W diferente de zero basta em um ponto
Para provar independência, ache um ponto em que $W$ não é zero. Já $W = 0$ só prova que as funções são dependentes se elas resolvem a mesma equação linear. Para funções quaisquer, o teste falha nesse sentido.
:::

## O wronskiano sem as soluções {#abel}

Derive $W$ e use a equação para trocar $y_1''$ e $y_2''$. Quase tudo se cancela, e sobra $W' = -pW$, uma equação [separável](edo/separaveis#passos). A solução é uma exponencial.

::: formula Fórmula de Abel {#formula-abel}
$$
\begin{aligned}
&y'' + p(x)\,y' + q(x)\,y = 0 \\
&W = C\,e^{-\int p(x)\,dx}
\end{aligned}
$$
representa: O wronskiano depende só de $p$. Dá para calculá-lo sem resolver a equação.
letras:
- $p$ | o que multiplica $y'$, com $y''$ **sozinho**
- $C$ | uma constante, que depende das duas soluções escolhidas
usar: Quando se pede $W$ sem dar as soluções, ou para achar a segunda solução.
condicoes: Forma padrão, e $p$ contínua no intervalo.
reconhecer: “Sem resolver a equação, determine o wronskiano”.
relacoes: A exponencial nunca vale zero. Então $W$ ou é zero **sempre**, ou não é zero **nunca**.
:::

## A segunda solução {#segunda}

Agora a outra pergunta. Conhecemos $y_1$. A segunda não pode ser um número vezes $y_1$, então que seja uma **função** vezes $y_1$: escreva $y_2 = u\,y_1$.

O $u$ é a divisão $\frac{y_2}{y_1}$, e já sabemos a derivada dela: $u' = \frac{W}{y_1^2}$. E o $W$ sai pela fórmula de Abel. Falta só integrar.

::: formula Redução de ordem {#formula}
$$ y_2 = y_1 \int \frac{e^{-\int p(x)\,dx}}{y_1^2}\,dx $$
representa: A solução que falta, a partir da que já se conhece.
letras:
- $y_1$ | a solução conhecida
- $p$ | o que multiplica $y'$, com $y''$ **sozinho**
- $y_2$ | a segunda solução
usar: Quando o enunciado dá uma solução e pede a outra, ou a solução geral.
condicoes: Forma padrão, e $y_1$ diferente de zero no intervalo.
reconhecer: “Sabendo que $y_1$ é solução, encontre uma segunda solução”.
relacoes: O nome vem do caminho longo. Pondo $y_2 = u\,y_1$ na equação, sobra uma conta só com $u'$ e $u''$, que é de [primeira ordem em $u'$](edo/linear#sem-y).
:::

As constantes das duas integrais podem ser ignoradas. Uma só multiplica $y_2$ por um número, e a outra só soma um múltiplo de $y_1$.

## Passo a passo {#passos}

Sabendo que $y_1 = x^2$ resolve $x^2 y'' - 3xy' + 4y = 0$, com $x > 0$, ache a solução geral.

1. **Forma padrão.** Divida por $x^2$: $y'' - \frac{3}{x} y' + \frac{4}{x^2} y = 0$. Então $p = -\frac{3}{x}$.
2. **A exponencial.** $-\int p\,dx = 3 \ln x$, e $e^{3 \ln x} = x^3$.
3. **Divida por $y_1^2$.** $\frac{x^3}{x^4} = \frac{1}{x}$.
4. **Integre.** $\ln x$.
5. **Multiplique por $y_1$.** $y_2 = x^2 \ln x$.
6. **Solução geral.** $y = c_1 x^2 + c_2 x^2 \ln x$.

**Confira:** $y_2' = 2x \ln x + x$ e $y_2'' = 2 \ln x + 3$. Na equação, os termos com logaritmo dão $2 - 6 + 4 = 0$, e os outros, $3x^2 - 3x^2 = 0$. Certo.

::: confira
Quanto vale o wronskiano de $e^{3x}$ e $e^{-x}$? Elas podem formar a solução geral de alguma equação?
resposta:
$W = e^{3x} \cdot (-e^{-x}) - e^{-x} \cdot 3e^{3x} = -4e^{2x}$, que nunca é zero. São independentes. A equação tem raízes 3 e $-1$: $y'' - 2y' - 3y = 0$. E Abel confirma: com $p = -2$, $W = Ce^{2x}$.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “são linearmente independentes?” | [wronskiano](#wronskiano), ou a divisão |
| “sabendo que $y_1$ é solução” | [redução de ordem](#segunda) |
| “determine $W$ sem resolver” | [Abel](#abel) |
| três funções | determinante de três linhas |
| falta o $y$ na equação | [troque $v = y'$](edo/linear#sem-y) |
| tem algo à direita | ache $y_2$ e siga com [variação](edo/variacao) |

## Exemplos resolvidos {#exemplos}

::: exemplo Independentes ou não?
Decida: (a) $e^{2x}$ e $e^{-x}$; (b) $x^2$ e $3x^2$; (c) $\text{sen}\, 2x$ e $\text{sen}\, x \cos x$.
resolucao:
**(a) Sim.** $W = e^{2x} (-e^{-x}) - e^{-x} (2e^{2x}) = -3e^x$, que nunca é zero.

**(b) Não.** A divisão dá 3. E $W = x^2 \cdot 6x - 3x^2 \cdot 2x = 0$.

**(c) Não.** Como $\text{sen}\, 2x = 2\,\text{sen}\, x \cos x$, a primeira é o dobro da segunda. As fórmulas parecem diferentes, mas a função é a mesma.
:::

::: exemplo Uma exponencial dada
Sabendo que $y_1 = e^x$ resolve $xy'' - (x + 1)y' + y = 0$, com $x > 0$, ache a segunda solução.
resolucao:
1. **Forma padrão.** $p = -\frac{x + 1}{x} = -1 - \frac{1}{x}$.
2. **A exponencial.** $-\int p\,dx = x + \ln x$, e $e^{x + \ln x} = xe^x$.
3. **Divida por $y_1^2$.** $\frac{xe^x}{e^{2x}} = xe^{-x}$.
4. **Integre por partes.** $\int xe^{-x}\,dx = -(x + 1)e^{-x}$.
5. **Multiplique por $y_1$.** $-(x + 1)$. O sinal é só um número na frente, e pode sair.

Resposta: $y_2 = x + 1$.

**Confira:** $y_2' = 1$ e $y_2'' = 0$. A equação dá $0 - (x + 1) + (x + 1) = 0$. Certo.
:::

::: exemplo O wronskiano sem resolver
Duas soluções de $(1 + x^2)y'' + 2xy' + 5y = 0$ têm $W = 3$ em $x = 0$. Quanto vale $W$ em $x = 2$?
resolucao:
1. **Forma padrão.** $p = \frac{2x}{1 + x^2}$.
2. **Abel.** $\int p\,dx = \ln(1 + x^2)$, então $W = \frac{C}{1 + x^2}$.
3. **A constante.** Em zero, $W = C = 3$.
4. **Em 2:** $W = \frac{3}{5}$.

Ninguém precisou achar as soluções, e o 5 que multiplica $y$ nem entrou na conta.
:::

::: exemplo De onde vem o x da raiz dupla
Em $y'' - 6y' + 9y = 0$, a característica só dá $y_1 = e^{3x}$. Ache a outra solução.
resolucao:
1. $p = -6$, então $e^{-\int p\,dx} = e^{6x}$.
2. $y_1^2 = e^{6x}$. A divisão dá 1.
3. A integral de 1 é $x$.

Resposta: $y_2 = xe^{3x}$. É a [regra da raiz dupla](edo/homogenea#dupla), agora com a prova. A conta é igual para qualquer raiz dupla.
:::

::: exemplo Duas soluções que se aproximam
Calcule o wronskiano de $e^{ax}$ e $e^{bx}$. O que acontece quando $b$ chega perto de $a$?
resolucao:
**A conta:** $W = e^{ax} \cdot be^{bx} - e^{bx} \cdot ae^{ax} = (b - a)\,e^{(a + b)x}$.

**O limite:** quando $b$ tende a $a$, o fator $b - a$ vai a zero, e $W$ também.

Faz sentido: as duas funções vão virando a mesma. É por isso que a raiz dupla precisa de uma segunda solução de outro tipo.
:::

::: exemplo Três funções
$1$, $e^x$ e $e^{-x}$ formam a solução geral de $y''' - y' = 0$?
resolucao:
**São soluções:** a característica é $r^3 - r = r(r - 1)(r + 1)$, com raízes 0, 1 e $-1$.

**São independentes?** Monte o determinante e abra pela primeira coluna, que é $1$, $0$, $0$:

$$ W = \begin{vmatrix} e^x & -e^{-x} \\ e^x & e^{-x} \end{vmatrix} = 1 + 1 = 2 $$

Não é zero. Então sim: $y = c_1 + c_2 e^x + c_3 e^{-x}$.
:::

## Resumo {#resumo}

- Independentes: a divisão de uma pela outra não é constante.
- $W = y_1 y_2' - y_2 y_1'$. Se não é zero, $c_1 y_1 + c_2 y_2$ é a solução geral.
- Abel: $W = Ce^{-\int p\,dx}$, com $y''$ sozinho. Ou é sempre zero, ou nunca.
- Segunda solução: divida $e^{-\int p\,dx}$ por $y_1^2$, integre e multiplique por $y_1$.
- Leia o $p$ só depois da forma padrão, com o sinal.

## Fontes {#fontes}

- Boyce e DiPrima, *Equações diferenciais elementares e problemas de valores de contorno*, 10. ed., LTC, 2015, seções 3.2 (o wronskiano) e 3.4 (raízes repetidas e redução de ordem). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/boycediffeqbr10/details.html)
- Paul Dawkins, *Paul’s Online Math Notes*, Universidade Lamar: [Reduction of Order](https://tutorial.math.lamar.edu/Classes/DE/ReductionofOrder.aspx), [Fundamental Sets of Solutions](https://tutorial.math.lamar.edu/Classes/DE/FundamentalSetsofSolutions.aspx) e [More on the Wronskian](https://tutorial.math.lamar.edu/Classes/DE/Wronskian.aspx), que mostra onde o teste falha.
- Jiří Lebl, *Notes on Diffy Qs*, [seção 2.1](https://www.jirka.org/diffyqs/html/solinear_section.html). Livro aberto.
- William Trench, *Elementary Differential Equations with Boundary Value Problems*, seções [5.1](https://math.libretexts.org/Bookshelves/Differential_Equations/Elementary_Differential_Equations_with_Boundary_Value_Problems_(Trench)/05%3A_Linear_Second_Order_Equations/5.01%3A_Homogeneous_Linear_Equations) e [5.6](https://math.libretexts.org/Bookshelves/Differential_Equations/Elementary_Differential_Equations_with_Boundary_Value_Problems_(Trench)/05%3A_Linear_Second_Order_Equations/5.06%3A_Reduction_of_Order). Livro aberto.
