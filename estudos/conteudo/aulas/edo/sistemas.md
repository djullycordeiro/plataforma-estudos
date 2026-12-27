---
de: EDO
assunto: Sistemas de EDOs
resumo: Como resolver várias equações presas umas às outras, achando as misturas que crescem sem mudar de proporção.
conferida: 2026-12-26
---

## Dois aplicativos disputam gente {#problema}

Dois aplicativos fazem a mesma coisa. Todo mês, 10% das pessoas do primeiro trocam para o segundo, e 20% das do segundo trocam para o primeiro. Hoje o primeiro tem 30 mil pessoas, e o segundo, 60 mil. Para onde isso vai?

Seja $x$ o número de pessoas no primeiro e $y$ no segundo, em milhares. Cada um muda com o que entra menos o que sai:

$$
\begin{aligned}
x' &= -0{,}1\,x + 0{,}2\,y \\
y' &= 0{,}1\,x - 0{,}2\,y
\end{aligned}
$$

![Duas curvas. A do primeiro sobe de 30 e se aproxima de 60. A do segundo desce de 60 e se aproxima de 30](apps.svg "Eles trocam de lugar, e depois quase nada muda.")

A dificuldade é nova. Para saber $x$ é preciso saber $y$, e para saber $y$ é preciso saber $x$. Nenhuma das duas equações se resolve sozinha.

## Escrever com uma matriz {#matriz}

Junte $x$ e $y$ em uma coluna só e chame de $X$. As duas equações viram uma:

$$ X' = AX, \quad X = \begin{pmatrix} x \\ y \end{pmatrix} $$

A matriz $A$ guarda só os números da frente, cada um no seu lugar:

$$ A = \begin{pmatrix} -0{,}1 & 0{,}2 \\ 0{,}1 & -0{,}2 \end{pmatrix} $$

A primeira linha é a equação de $x'$, e a segunda, a de $y'$. Para conferir, faça a conta de volta, com o [produto linha por coluna](discreta/matrizes#produto).

::: cuidado Um termo que falta é zero
Em $x' = 3y$, não há $x$ do lado direito, então a primeira linha é $0$ e $3$. E cuidado com a ordem: em $x' = 5y - 2x$, a linha é $-2$ e $5$, porque o $x$ vem sempre na primeira coluna.
:::

## A ideia: misturas que não mudam de proporção {#ideia}

Uma equação sozinha, $x' = kx$, tem como solução uma [exponencial](edo/separaveis#exponencial). Será que o sistema também aceita uma?

Pense em uma mistura inicial em que o segundo aplicativo tem sempre **metade** das pessoas do primeiro. Se $x$ e $y$ crescerem no mesmo ritmo, essa proporção se mantém, e basta uma exponencial para os dois. Então teste $X = v\,e^{\lambda t}$, em que $v$ é uma coluna de números, a mistura, e $\lambda$ é o ritmo.

A derivada é $\lambda v\,e^{\lambda t}$. Ponha na equação e corte a exponencial:

$$ Av = \lambda v $$

É uma pergunta sobre a matriz: existe uma coluna $v$ que ela só **estica**, sem mudar de direção?

![Duas setas e o que a matriz faz com elas. A seta u muda de direção. A seta v fica na mesma direção, três vezes maior](autovetor.svg "A matriz desta figura tem 2 na diagonal e 1 fora dela. Ela gira o u, mas só estica o v.")

Quase toda seta muda de direção. As poucas que não mudam se chamam **autovetores**, e o número que diz quanto cada uma estica é o seu **autovalor**.

## Achar os autovalores {#autovalores}

Passe tudo para um lado: $(A - \lambda I)\,v = 0$. O $I$ é a [matriz identidade](discreta/matrizes#identidade), que só está ali para a subtração fazer sentido.

A coluna $v = 0$ sempre resolve, mas não serve para nada. Para existir outra, as linhas de $A - \lambda I$ têm que ser múltiplas uma da outra, e isso acontece quando o **determinante é zero**.

::: formula Equação dos autovalores {#autovalor}
$$
\begin{aligned}
\begin{vmatrix} a - \lambda & b \\ c & d - \lambda \end{vmatrix} &= 0 \\
\lambda^2 - (a + d)\,\lambda + (ad - bc) &= 0
\end{aligned}
$$
representa: Os ritmos possíveis das misturas que não mudam de proporção.
letras:
- $a$, $b$, $c$, $d$ | os números da matriz: $a$ e $b$ em cima, $c$ e $d$ embaixo
- $\lambda$ | o autovalor
usar: É sempre a primeira conta do sistema.
condicoes: Coeficientes constantes. O $\lambda$ sai **só da diagonal**.
reconhecer: “Calcule os autovalores”, ou qualquer sistema $X' = AX$.
relacoes: É a [equação característica](edo/homogenea#caracteristica) do sistema. Para conferir: as raízes somadas dão $a + d$, e multiplicadas dão $ad - bc$.
:::

## Achar os autovetores {#autovetores}

Para **cada** $\lambda$, monte $A - \lambda I$ e procure a coluna que ela zera. Com duas linhas, uma é múltipla da outra. Basta usar uma.

Um atalho: se a linha é $p$ e $q$, a coluna $(q, -p)$ serve, porque $p \cdot q + q \cdot (-p) = 0$. Aqui a coluna está escrita deitada, só para caber na linha.

Um autovetor nunca é único. Vezes qualquer número diferente de zero, ele continua servindo, e isso permite **fugir das frações**: se deu $(1, \frac{1}{2})$, use $(2, 1)$.

::: cuidado Se as linhas não forem múltiplas
Então o único $v$ seria zero, e isso significa que o $\lambda$ está errado. É uma ótima conferência: confira as duas linhas antes de seguir.
:::

## Passo a passo {#passos}

Resolva $x' = 4x + y$ e $y' = -2x + y$, com $x(0) = 1$ e $y(0) = 0$.

1. **Matriz.** Primeira linha: 4 e 1. Segunda: $-2$ e 1.
2. **Autovalores.** A soma da diagonal é 5, e o determinante, $4 + 2 = 6$. Então $\lambda^2 - 5\lambda + 6 = 0$: $\lambda = 2$ e $\lambda = 3$.
3. **Autovetor de 2.** A primeira linha de $A - 2I$ é 2 e 1. Serve $(1, -2)$. Na segunda linha, $-2 \cdot 1 - 1 \cdot (-2) = 0$. Certo.
4. **Autovetor de 3.** A primeira linha é 1 e 1. Serve $(1, -1)$.
5. **Solução geral.** Some as duas misturas, cada uma com sua exponencial:

$$ X = c_1 \begin{pmatrix} 1 \\ -2 \end{pmatrix} e^{2t} + c_2 \begin{pmatrix} 1 \\ -1 \end{pmatrix} e^{3t} $$

6. **As condições.** Em $t = 0$ as exponenciais valem 1: $c_1 + c_2 = 1$ e $-2c_1 - c_2 = 0$. Sai $c_1 = -1$ e $c_2 = 2$.
7. **Leia cada linha.** $x = -e^{2t} + 2e^{3t}$ e $y = 2e^{2t} - 2e^{3t}$.

**Confira** na primeira equação: $x' = -2e^{2t} + 6e^{3t}$, e $4x + y = -4e^{2t} + 8e^{3t} + 2e^{2t} - 2e^{3t}$. Dá o mesmo.

## Os três casos {#casos}

::: formula Autovalores reais e diferentes {#reais}
$$ X = c_1 v_1 e^{\lambda_1 t} + c_2 v_2 e^{\lambda_2 t} $$
representa: Qualquer situação é uma soma das duas misturas, cada uma no seu ritmo.
letras:
- $\lambda_1$ e $\lambda_2$ | os autovalores
- $v_1$ e $v_2$ | os autovetores, cada um com o seu $\lambda$
- $c_1$ e $c_2$ | saem das condições iniciais
usar: Quando a equação de segundo grau tem duas raízes reais.
condicoes: Cada autovetor vai com o **seu** autovalor. Trocar os pares é um erro comum.
reconhecer: O que está dentro da raiz quadrada é positivo.
relacoes: Com três equações, some três parcelas. Com $\lambda = 0$, a exponencial vale 1 e aquela parte fica parada.
:::

::: formula Autovalores complexos {#complexos}
$$
\begin{aligned}
\lambda &= \alpha + \beta i, \quad v = p + q\,i \\
X_1 &= e^{\alpha t}(p \cos \beta t - q\,\text{sen}\, \beta t) \\
X_2 &= e^{\alpha t}(p\,\text{sen}\, \beta t + q \cos \beta t)
\end{aligned}
$$
representa: As duas quantidades vão e voltam, uma atrás da outra.
letras:
- $\alpha$ | a parte real de $\lambda$: positiva cresce, negativa some
- $\beta$ | a parte com $i$: a rapidez do vaivém
- $p$ e $q$ | a parte real do autovetor e a que multiplica $i$. São colunas de números
usar: Quando aparece raiz quadrada de número negativo.
condicoes: Use **um** só dos dois autovalores. O outro daria as mesmas duas soluções.
reconhecer: $(a + d)^2$ menor que $4(ad - bc)$.
relacoes: Vem de $e^{i\beta t} = \cos \beta t + i\,\text{sen}\, \beta t$, como na [segunda ordem](edo/homogenea#complexas). A resposta é $c_1 X_1 + c_2 X_2$.
:::

Não é preciso decorar o $X_1$ e o $X_2$. Multiplique o autovetor por $\cos \beta t + i\,\text{sen}\, \beta t$ e separe: o que não tem $i$ é uma solução, e o que multiplica $i$ é a outra.

::: formula Autovalor repetido {#repetido}
$$
\begin{aligned}
X_1 &= v\,e^{\lambda t} \\
X_2 &= (t\,v + w)\,e^{\lambda t} \\
(A - \lambda I)\,w &= v
\end{aligned}
$$
representa: Um só autovetor para dois lugares. A segunda solução ganha um $t$ e uma coluna extra, $w$.
letras:
- $v$ | o autovetor
- $w$ | uma coluna que a matriz $A - \lambda I$ leva em $v$
usar: Quando a raiz é dupla e só aparece um autovetor.
condicoes: Se a matriz já for diagonal, com o mesmo número duas vezes, há dois autovetores e nada disso é preciso.
reconhecer: A equação é um quadrado perfeito, como $(\lambda - 2)^2 = 0$.
relacoes: É o $x$ da [raiz dupla](edo/homogenea#dupla). Mas aqui só $t\,v\,e^{\lambda t}$ não basta: falta o $w$.
:::

## Três equações {#tres}

A ideia não muda. A conta é que cresce. Para a matriz $3 \times 3$, a equação dos autovalores é

$$ \lambda^3 - S\lambda^2 + M\lambda - D = 0 $$

- $S$ é a soma da diagonal.
- $M$ é a soma de três determinantes $2 \times 2$: os que sobram ao tapar a linha 1 e a coluna 1, depois a 2 e a 2, depois a 3 e a 3.
- $D$ é o determinante inteiro.

Para as raízes, ache uma [no olho](edo/homogenea#ordem-maior), entre os divisores de $D$, e divida. Muitas vezes o enunciado já dá uma. Se o que sobrar tiver raízes complexas, a raiz real dá uma solução, e o par complexo dá as outras duas.

## Conferir uma solução dada {#verificar}

Uma questão pode só perguntar se uma coluna é solução. Não resolva o sistema. Faça as duas contas e compare, linha por linha:

1. **De um lado:** derive cada linha de $X$.
2. **Do outro:** calcule $AX$. Se o sistema tem mais uma coluna somada, some-a também.

Se todas as linhas batem, para todo $t$, é solução. Se uma só falha, não é.

::: confira
Quais são os autovalores e autovetores da matriz da figura, com 2 na diagonal e 1 fora dela?
resposta:
$\lambda^2 - 4\lambda + 3 = 0$, então $\lambda = 1$ e $\lambda = 3$. Para 3, a linha é $-1$ e 1, e serve $(1, 1)$: é a seta $v$ da figura, que ficou três vezes maior. Para 1, a linha é 1 e 1, e serve $(1, -1)$.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “escreva na forma vetorial” | [monte a matriz](#matriz) |
| “solução geral do sistema” | [os sete passos](#passos), sem o 6 |
| raiz de número negativo | [caso complexo](#casos) |
| raiz dupla | [ache o $w$](#casos) |
| “sabendo que um autovalor é…” | [divida por $\lambda$ menos ele](#tres) |
| “evite frações” | escolha a letra livre que cancela os denominadores |
| “verifique se é solução”, “prove” | [derive e compare](#verificar) |
| dois tanques, duas populações | entra menos sai, para cada um |

## Exemplos resolvidos {#exemplos}

::: exemplo Os dois aplicativos
Resolva o sistema do começo, com $x(0) = 30$ e $y(0) = 60$.
resolucao:
1. **Autovalores.** A soma da diagonal é $-0{,}3$, e o determinante, $0{,}02 - 0{,}02 = 0$. Então $\lambda^2 + 0{,}3\lambda = 0$: $\lambda = 0$ e $\lambda = -0{,}3$.
2. **Autovetor de 0.** A linha é $-0{,}1$ e $0{,}2$: $x = 2y$, e serve $(2, 1)$.
3. **Autovetor de $-0{,}3$.** A linha é $0{,}2$ e $0{,}2$: serve $(1, -1)$.
4. **Solução geral.** $x = 2c_1 + c_2 e^{-0{,}3t}$ e $y = c_1 - c_2 e^{-0{,}3t}$.
5. **As condições.** $2c_1 + c_2 = 30$ e $c_1 - c_2 = 60$. Somando, $3c_1 = 90$: $c_1 = 30$ e $c_2 = -30$.

Resposta: $x = 60 - 30e^{-0{,}3t}$ e $y = 30 + 30e^{-0{,}3t}$.

A exponencial some, e sobram 60 mil e 30 mil. É a mistura $(2, 1)$, do autovalor zero: nela, o que sai de um é igual ao que sai do outro. E a soma é sempre 90, porque ninguém entra nem sai do total.
:::

::: exemplo Dois tanques
Dois tanques têm 100 L cada. No primeiro entram 3 L/min de água pura. Do primeiro para o segundo passam 4 L/min, e 1 L/min volta. Do segundo saem 3 L/min para fora. No começo há 50 g de sal no primeiro e nada no segundo. Quanto sal há em cada um, depois de $t$ minutos?
resolucao:
**Montar.** Cada vazão leva a concentração do tanque de onde sai. Os volumes não mudam, porque em cada tanque entra o mesmo que sai.

$$
\begin{aligned}
x' &= -\frac{4x}{100} + \frac{y}{100} \\
y' &= \frac{4x}{100} - \frac{4y}{100}
\end{aligned}
$$

**Autovalores.** $\lambda^2 + 0{,}08\lambda + 0{,}0012 = 0$ dá $-0{,}02$ e $-0{,}06$.

**Autovetores.** Para $-0{,}02$, a linha é $-0{,}02$ e $0{,}01$: serve $(1, 2)$. Para $-0{,}06$, é $0{,}02$ e $0{,}01$: serve $(1, -2)$.

**Condições.** $c_1 + c_2 = 50$ e $2c_1 - 2c_2 = 0$, então os dois valem 25.

Resposta:

$$
\begin{aligned}
x &= 25e^{-0{,}02t} + 25e^{-0{,}06t} \\
y &= 50e^{-0{,}02t} - 50e^{-0{,}06t}
\end{aligned}
$$

**Faz sentido?** Os dois autovalores são negativos: a água pura vai lavando tudo, e o sal some dos dois tanques.
:::

::: exemplo Autovalores complexos
Ache a solução geral de $x' = x - 5y$, $y' = 2x - y$.
resolucao:
1. **Autovalores.** A soma da diagonal é 0, e o determinante, $-1 + 10 = 9$. $\lambda^2 + 9 = 0$, então $\lambda = \pm 3i$.
2. **Autovetor de $3i$.** A primeira linha é $1 - 3i$ e $-5$. Serve $(5, 1 - 3i)$, porque $(1 - 3i) \cdot 5 - 5 \cdot (1 - 3i) = 0$.
3. **Multiplique** por $\cos 3t + i\,\text{sen}\, 3t$. A primeira linha dá $5 \cos 3t + 5i\,\text{sen}\, 3t$. Na segunda, $-3i \cdot i = 3$:

$$
\begin{aligned}
&(\cos 3t + 3\,\text{sen}\, 3t) \\
&\quad + i\,(\text{sen}\, 3t - 3 \cos 3t)
\end{aligned}
$$

4. **Separe** o que tem $i$ do que não tem.

Resposta:

$$
\begin{aligned}
x &= 5c_1 \cos 3t + 5c_2\,\text{sen}\, 3t \\
y &= c_1 (\cos 3t + 3\,\text{sen}\, 3t) \\
  &\quad + c_2 (\text{sen}\, 3t - 3 \cos 3t)
\end{aligned}
$$

Aqui $\alpha = 0$, e as duas vão e voltam para sempre. Se fosse $\lambda = 1 \pm 3i$, bastaria multiplicar tudo por $e^t$.
:::

::: exemplo Autovalor repetido
Ache a solução geral de $x' = 3x - y$, $y' = x + y$.
resolucao:
1. **Autovalores.** $\lambda^2 - 4\lambda + 4 = (\lambda - 2)^2$. O 2 é duplo.
2. **Autovetor.** A linha de $A - 2I$ é 1 e $-1$: $v = (1, 1)$. Não há outro.
3. **A coluna extra.** $(A - 2I)\,w = v$ pede $w_1 - w_2 = 1$. Escolha a mais simples: $w = (1, 0)$.
4. **Segunda solução.** $t\,v + w = (t + 1, t)$, vezes $e^{2t}$.

Resposta:

$$
\begin{aligned}
x &= [c_1 + c_2 (t + 1)]\,e^{2t} \\
y &= [c_1 + c_2 t]\,e^{2t}
\end{aligned}
$$

**Confira** a parte do $c_2$ na segunda equação: $y' = (1 + 2t)e^{2t}$, e $x + y = (2t + 1)e^{2t}$. Certo.
:::

::: exemplo Três equações, sem frações
Resolva $X' = AX$, com

$$ A = \begin{pmatrix} -3 & 1 & 3 \\ -2 & 3 & 0 \\ -2 & 1 & 2 \end{pmatrix} $$
resolucao:
**A equação.** $S = -3 + 3 + 2 = 2$. Os três determinantes são $6$, $0$ e $-7$, então $M = -1$. E $D = -2$. Fica $\lambda^3 - 2\lambda^2 - \lambda + 2 = 0$.

**As raízes.** $\lambda = 1$ serve: $1 - 2 - 1 + 2 = 0$. Dividindo por $\lambda - 1$, sobra $\lambda^2 - \lambda - 2 = (\lambda - 2)(\lambda + 1)$. Autovalores: 1, 2 e $-1$.

**Os autovetores.** Chame a coluna de $(p, q, r)$ e use a linha mais simples primeiro, que é a segunda: $-2p + (3 - \lambda)q = 0$. Depois use a primeira: $(-3 - \lambda)p + q + 3r = 0$.

- $\lambda = 1$: $q = p$ e $r = p$. Serve $(1, 1, 1)$.
- $\lambda = 2$: $q = 2p$ e $r = p$. Serve $(1, 2, 1)$.
- $\lambda = -1$: $p = 2q$ e $r = q$. Com $q = 1$, serve $(2, 1, 1)$. Com $p = 1$ apareceriam frações.

Resposta:

$$
\begin{aligned}
x_1 &= c_1 e^t + c_2 e^{2t} + 2c_3 e^{-t} \\
x_2 &= c_1 e^t + 2c_2 e^{2t} + c_3 e^{-t} \\
x_3 &= c_1 e^t + c_2 e^{2t} + c_3 e^{-t}
\end{aligned}
$$
:::

::: exemplo É solução ou não?
Verifique se $x = \cos 2t$, $y = \text{sen}\, 2t$ resolve $x' = y - 3\,\text{sen}\, 2t$, $y' = 3x - \cos 2t$.
resolucao:
**Primeira linha.** A derivada é $x' = -2\,\text{sen}\, 2t$. O lado direito é $\text{sen}\, 2t - 3\,\text{sen}\, 2t = -2\,\text{sen}\, 2t$. Bate.

**Segunda linha.** $y' = 2 \cos 2t$. O lado direito é $3 \cos 2t - \cos 2t = 2 \cos 2t$. Bate.

As duas batem para todo $t$. É solução.

Ninguém achou autovalor nenhum. Para verificar, basta derivar e trocar.
:::

::: exemplo O caminho sem matriz
Resolva de novo $x' = 4x + y$, $y' = -2x + y$, eliminando uma das letras.
resolucao:
1. **Isole $y$** na primeira: $y = x' - 4x$. Derivando, $y' = x'' - 4x'$.
2. **Troque na segunda:** $x'' - 4x' = -2x + (x' - 4x)$.
3. **Junte:** $x'' - 5x' + 6x = 0$. É uma [segunda ordem](edo/homogenea), com raízes 2 e 3.
4. **Volte.** Com $x = c_1 e^{2t} + c_2 e^{3t}$, $y = x' - 4x = -2c_1 e^{2t} - c_2 e^{3t}$.

É a mesma resposta. Repare que a equação das raízes também é a mesma: os autovalores são as raízes dela. Com duas letras, os dois caminhos servem. Com três, a matriz ganha.
:::

## Resumo {#resumo}

- Escreva $X' = AX$ e procure $X = v\,e^{\lambda t}$, com $Av = \lambda v$.
- $2 \times 2$: $\lambda^2 - S\lambda + D = 0$, em que $S$ é a soma da diagonal e $D$, o determinante.
- Para cada $\lambda$, uma linha de $A - \lambda I$ dá o autovetor. A outra confere.
- Reais: some $c\,v\,e^{\lambda t}$. Complexos: separe o que tem $i$. Repetido: $(t\,v + w)\,e^{\lambda t}$.
- Em $t = 0$, as exponenciais valem 1, e sobra um sistema comum para as constantes.
- Para verificar uma solução, derive e compare linha por linha.

## Fontes {#fontes}

- Boyce e DiPrima, *Equações diferenciais elementares e problemas de valores de contorno*, 10. ed., LTC, 2015, seções 7.3 (autovalores e autovetores), 7.5 (reais), 7.6 (complexos) e 7.8 (repetidos). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/boycediffeqbr10/details.html)
- Jiří Lebl, *Notes on Diffy Qs*, seções [3.1](https://www.jirka.org/diffyqs/html/sec_introtosys.html), [3.4](https://www.jirka.org/diffyqs/html/eigenmethod_section.html) e [3.7](https://www.jirka.org/diffyqs/html/sec_multeigen.html). Livro aberto. A 3.1 trata de tanques ligados.
- Paul Dawkins, *Paul’s Online Math Notes*, Universidade Lamar: [Real Eigenvalues](https://tutorial.math.lamar.edu/Classes/DE/RealEigenvalues.aspx), [Complex Eigenvalues](https://tutorial.math.lamar.edu/Classes/DE/ComplexEigenvalues.aspx) e [Repeated Eigenvalues](https://tutorial.math.lamar.edu/Classes/DE/RepeatedEigenvalues.aspx).
- MIT OpenCourseWare 18.03SC, [Matrix Methods: Eigenvalues and Normal Modes](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/pages/unit-iv-first-order-systems/matrix-methods-eigenvalues-and-normal-modes/). Vídeos e exercícios com gabarito.
