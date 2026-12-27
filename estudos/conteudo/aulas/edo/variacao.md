---
de: EDO
assunto: Variação de parâmetros
resumo: O método que acha a solução particular quando nenhum chute serve, trocando as constantes por funções.
conferida: 2026-12-26
---

## Quando nenhum chute serve {#problema}

Resolver $y'' + y = \frac{1}{\cos x}$ por [chute](edo/coeficientes) não dá. A derivada de $\frac{1}{\cos x}$ é $\frac{\text{sen}\, x}{\cos^2 x}$, a segunda é mais feia ainda, e a família nunca se fecha.

Mas a parte homogênea é fácil: $y_h = c_1 \cos x + c_2\,\text{sen}\, x$. Pense nela como uma mesa de som com dois canais. O cosseno e o seno são os sons, e $c_1$ e $c_2$ são os volumes. Com os volumes **parados**, só saem soluções com zero à direita.

E se você puder mexer nos botões durante a música? Em vez de dois números, duas funções, $u_1(x)$ e $u_2(x)$. Com os dois sons certos e o volume variando, dá para produzir qualquer lado direito. É daí que vem o nome: os parâmetros, que eram constantes, passam a variar.

## A conta por trás {#ideia}

Sejam $y_1$ e $y_2$ as duas soluções da homogênea. Procuramos

$$ y_p = u_1 y_1 + u_2 y_2 $$

A derivada tem quatro parcelas:

$$
\begin{aligned}
y_p' &= u_1 y_1' + u_2 y_2' \\
&\quad + (u_1' y_1 + u_2' y_2)
\end{aligned}
$$

São duas funções para achar e uma equação só. Sobra liberdade para impor mais uma condição, e a melhor é a que simplifica: **o parêntese vale zero**. Derive de novo e ponha tudo em $y'' + py' + qy = f$. O que tem $u_1$ sem derivada soma zero, porque $y_1$ resolve a homogênea. Com $u_2$ é igual. Sobra pouca coisa:

$$
\begin{aligned}
u_1' y_1 + u_2' y_2 &= 0 \\
u_1' y_1' + u_2' y_2' &= f
\end{aligned}
$$

É um sistema comum, de duas equações, em que as incógnitas são $u_1'$ e $u_2'$. O número que aparece embaixo, ao resolver, tem nome.

::: formula Wronskiano {#wronskiano}
$$
\begin{aligned}
W &= \begin{vmatrix} y_1 & y_2 \\ y_1' & y_2' \end{vmatrix} \\
&= y_1 y_2' - y_2 y_1'
\end{aligned}
$$
representa: O determinante do sistema. Diz se as duas soluções são diferentes o bastante para o sistema ter resposta.
letras:
- $y_1$ e $y_2$ | as soluções da homogênea, na ordem que você escolheu
- $W$ | uma função de $x$, muitas vezes simples
usar: Antes de achar $u_1'$ e $u_2'$.
condicoes: Se $W = 0$, uma solução é múltipla da outra, e o método não anda.
reconhecer: “Calcule o wronskiano”, ou o primeiro passo da variação de parâmetros.
relacoes: A primeira linha tem as funções, e a segunda, as derivadas. Veja [o que ele diz](edo/reducao#wronskiano) sobre independência.
:::

::: formula Variação de parâmetros {#formula}
$$
\begin{aligned}
u_1' &= -\frac{y_2\,f}{W}, \quad u_2' = \frac{y_1\,f}{W} \\
y_p &= u_1 y_1 + u_2 y_2
\end{aligned}
$$
representa: Quanto cada volume tem que mudar, a cada instante, para produzir o lado direito.
letras:
- $u_1$ e $u_2$ | os volumes. Integre as linhas de cima para achar
- $f$ | o lado direito, **com $y''$ sozinho**
- $W$ | o wronskiano
usar: Quando o chute não serve: $\text{tg}\, x$, $\ln x$, $\frac{1}{x}$, ou coeficientes com $x$.
condicoes: Forma padrão, $y'' + py' + qy = f$. É preciso já conhecer $y_1$ e $y_2$.
reconhecer: “Use variação de parâmetros”, ou uma fração, um logaritmo ou uma tangente à direita.
relacoes: Cada $u'$ usa a **outra** solução, e o menos fica no $u_1$. Funciona também onde o chute funcionaria, só que com mais conta.
:::

## Passo a passo {#passos}

Resolva $y'' + y = \frac{1}{\cos x}$.

1. **Homogênea.** $r = \pm i$, então $y_1 = \cos x$ e $y_2 = \text{sen}\, x$.
2. **Forma padrão.** O $y''$ já está sozinho: $f = \frac{1}{\cos x}$.
3. **Wronskiano.** $\cos x \cdot \cos x - \text{sen}\, x \cdot (-\text{sen}\, x) = 1$.
4. **As derivadas dos volumes.** $u_1' = -\frac{\text{sen}\, x}{\cos x}$ e $u_2' = \frac{\cos x}{\cos x} = 1$.
5. **Integre.** $u_1 = \ln |\cos x|$ e $u_2 = x$.
6. **Monte.** $y_p = \cos x \ln |\cos x| + x\,\text{sen}\, x$.
7. **Some a homogênea.** $y = c_1 \cos x + c_2\,\text{sen}\, x + y_p$.

No passo 5 não precisa de constantes. Elas dariam $C_1 y_1 + C_2 y_2$, que já está na homogênea.

::: cuidado Divida antes de começar
O $f$ da fórmula é o lado direito com $y''$ **sozinho**. Em $x^2 y'' - 2xy' + 2y = x^2$, o $f$ é 1, e não $x^2$. É o erro que mais derruba esta conta, porque tudo depois dele parece certo.
:::

### Quando a integral não sai {#integral}

Algumas integrais não têm resposta com as funções conhecidas, como $\int e^{x^2} dx$. Nesse caso, deixe a integral indicada na resposta. Ela continua sendo uma solução completa.

## Ordem 3 {#ordem-3}

Com três soluções, há três volumes e um wronskiano de três linhas: as funções, as derivadas e as segundas derivadas.

$$ W = \begin{vmatrix} y_1 & y_2 & y_3 \\ y_1' & y_2' & y_3' \\ y_1'' & y_2'' & y_3'' \end{vmatrix} $$

Para cada volume, $u_i' = \frac{f\,W_i}{W}$. O $W_i$ é o mesmo determinante com a coluna $i$ trocada por $0$, $0$, $1$. Fica só um determinante pequeno, das outras duas soluções:

- $W_1 = y_2 y_3' - y_3 y_2'$
- $W_2 = -(y_1 y_3' - y_3 y_1')$
- $W_3 = y_1 y_2' - y_2 y_1'$

O sinal do meio é negativo, como em todo determinante de três linhas.

::: confira
Em $4y'' + y = \frac{4}{\text{sen}\,(x/2)}$, qual é o $f$ da fórmula?
resposta:
$f = \frac{1}{\text{sen}\,(x/2)}$. Divide-se tudo por 4, para o $y''$ ficar sozinho. A equação vira $y'' + \frac{1}{4} y = f$, com $y_1 = \cos \frac{x}{2}$ e $y_2 = \text{sen}\, \frac{x}{2}$.
:::

## Chute ou variação? {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| polinômio, exponencial, seno ou cosseno, com coeficientes numéricos | [chute](edo/coeficientes#ideia), é mais curto |
| $\text{tg}\, x$, $\ln x$, $\frac{1}{x}$, $\frac{1}{\cos x}$ | [variação](#passos) |
| $x^2 y''$ e $xy'$, com algo à direita | ache [$y_1$ e $y_2$](edo/cauchy-euler#casos), divida e use variação |
| dá $y_1$ e $y_2$ prontos | pule para o wronskiano |
| $y'''$ | [wronskiano de três linhas](#ordem-3) |

## Exemplos resolvidos {#exemplos}

::: exemplo Raiz dupla com uma divisão
Resolva $y'' + 4y' + 4y = \frac{e^{-2x}}{x^2}$, para $x > 0$.
resolucao:
1. **Homogênea.** $(r + 2)^2$: $y_1 = e^{-2x}$ e $y_2 = xe^{-2x}$.
2. **Wronskiano.** $y_2' = (1 - 2x)e^{-2x}$. Então $W = e^{-4x} (1 - 2x + 2x) = e^{-4x}$.
3. **Volumes.** As exponenciais se cancelam:

   $$
   \begin{aligned}
   u_1' &= -\frac{x}{x^2} = -\frac{1}{x} \\
   u_2' &= \frac{1}{x^2}
   \end{aligned}
   $$

4. **Integre.** $u_1 = -\ln x$ e $u_2 = -\frac{1}{x}$.
5. **Monte.** $y_p = -e^{-2x} \ln x - e^{-2x}$.

O último termo já está na homogênea, e pode sair.

Resposta: $y = (c_1 + c_2 x - \ln x)\,e^{-2x}$.
:::

::: exemplo Coeficientes com x
Resolva $x^2 y'' - 2xy' + 2y = x^2$, para $x > 0$, sabendo que $y_1 = x$ e $y_2 = x^2$ resolvem a homogênea.
resolucao:
1. **Divida por $x^2$.** $y'' - \frac{2}{x} y' + \frac{2}{x^2} y = 1$. Logo $f = 1$.
2. **Wronskiano.** $x \cdot 2x - x^2 \cdot 1 = x^2$.
3. **Volumes.** $u_1' = -\frac{x^2}{x^2} = -1$ e $u_2' = \frac{x}{x^2} = \frac{1}{x}$.
4. **Integre.** $u_1 = -x$ e $u_2 = \ln x$.
5. **Monte.** $y_p = -x^2 + x^2 \ln x$. O $-x^2$ é múltiplo de $y_2$, e pode sair.

Resposta: $y = c_1 x + c_2 x^2 + x^2 \ln x$.

**Confira** com $y_p = x^2 \ln x$: $y_p' = 2x \ln x + x$ e $y_p'' = 2 \ln x + 3$. Então $x^2 y_p'' - 2xy_p' + 2y_p = 3x^2 - 2x^2 = x^2$. Certo.
:::

::: exemplo O mesmo problema pelos dois caminhos
Ache $y_p$ para $y'' - y = 3e^{2x}$, por variação e por chute.
resolucao:
**Por variação:** $y_1 = e^x$, $y_2 = e^{-x}$ e $W = -1 - 1 = -2$.

- $u_1' = -\frac{e^{-x} \cdot 3e^{2x}}{-2} = \frac{3}{2} e^x$, então $u_1 = \frac{3}{2} e^x$.
- $u_2' = \frac{e^x \cdot 3e^{2x}}{-2} = -\frac{3}{2} e^{3x}$, então $u_2 = -\frac{1}{2} e^{3x}$.

Juntando: $y_p = \frac{3}{2} e^{2x} - \frac{1}{2} e^{2x} = e^{2x}$.

**Por chute:** $y_p = Ae^{2x}$ dá $4A - A = 3$, e $A = 1$.

A resposta é a mesma. O chute levou uma linha, e por isso ele vem primeiro quando serve.
:::

::: exemplo Uma integral com troca de letra
Ache $y_p$ para $y'' - 3y' + 2y = \frac{1}{1 + e^{-x}}$.
resolucao:
1. **Homogênea.** Raízes 1 e 2: $y_1 = e^x$ e $y_2 = e^{2x}$.
2. **Wronskiano.** $e^x \cdot 2e^{2x} - e^{2x} \cdot e^x = e^{3x}$.
3. **Volumes.**

   $$
   \begin{aligned}
   u_1' &= -\frac{e^{-x}}{1 + e^{-x}} \\
   u_2' &= \frac{e^{-2x}}{1 + e^{-x}}
   \end{aligned}
   $$

4. **O primeiro.** O de cima é a derivada do de baixo: $u_1 = \ln(1 + e^{-x})$.
5. **O segundo.** Com $s = e^{-x}$ e $ds = -s\,dx$, vira $-\int \frac{s}{1 + s}\,ds = -s + \ln(1 + s)$. Logo $u_2 = \ln(1 + e^{-x}) - e^{-x}$.
6. **Monte.** $u_2 y_2$ traz um $-e^x$, que está na homogênea e sai.

Resposta: $y_p = (e^x + e^{2x}) \ln(1 + e^{-x})$.
:::

::: exemplo Ordem três
Ache $y_p$ para $y''' + 4y' = \frac{8}{\cos 2x}$.
resolucao:
1. **Homogênea.** $r^3 + 4r = r(r^2 + 4)$. Raízes $0$ e $\pm 2i$: $y_1 = 1$, $y_2 = \cos 2x$ e $y_3 = \text{sen}\, 2x$.
2. **Wronskiano.** A primeira coluna é $1$, $0$, $0$, então sobra só um determinante pequeno. Com $c = \cos 2x$ e $s = \text{sen}\, 2x$, para encurtar:

   $$
   \begin{aligned}
   W &= \begin{vmatrix} -2s & 2c \\ -4c & -4s \end{vmatrix} \\
   &= 8s^2 + 8c^2 = 8
   \end{aligned}
   $$

3. **Os três menores.** $W_1 = 2$, $W_2 = -2 \cos 2x$ e $W_3 = -2\,\text{sen}\, 2x$.
4. **Volumes.** Como $\frac{f}{W} = \frac{1}{\cos 2x}$:
   - $u_1' = \frac{2}{\cos 2x}$
   - $u_2' = -2$
   - $u_3' = -2\,\text{tg}\, 2x$
5. **Integre.** $u_1 = \ln \left| \frac{1}{\cos 2x} + \text{tg}\, 2x \right|$, $u_2 = -2x$ e $u_3 = \ln |\cos 2x|$.

Resposta, com o $u_1$ do passo 5:

$$
\begin{aligned}
y_p &= u_1 - 2x \cos 2x \\
&\quad + \text{sen}\, 2x \ln |\cos 2x|
\end{aligned}
$$
:::

## Resumo {#resumo}

- $y_p = u_1 y_1 + u_2 y_2$: as constantes viram funções.
- Primeiro a homogênea, depois a forma padrão, depois $W$.
- $u_1' = -\frac{y_2 f}{W}$ e $u_2' = \frac{y_1 f}{W}$. Integre sem constantes.
- O $f$ é o lado direito com $y''$ sozinho.
- O que repetir a homogênea pode sair da resposta.
- Se a integral não sai, deixe indicada.

## Fontes {#fontes}

- Boyce e DiPrima, *Equações diferenciais elementares e problemas de valores de contorno*, 10. ed., LTC, 2015, seções 3.6 (variação dos parâmetros) e 4.4 (ordem maior). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/boycediffeqbr10/details.html)
- Paul Dawkins, *Paul’s Online Math Notes*, Universidade Lamar: [Variation of Parameters](https://tutorial.math.lamar.edu/Classes/DE/VariationofParameters.aspx) e a versão para [ordem maior](https://tutorial.math.lamar.edu/Classes/DE/HOVariationOfParam.aspx).
- Jiří Lebl, *Notes on Diffy Qs*, [seção 2.5](https://www.jirka.org/diffyqs/html/sec_nonhom.html). Livro aberto, com o chute e a variação lado a lado.
- William Trench, *Elementary Differential Equations with Boundary Value Problems*, seções [5.7](https://math.libretexts.org/Bookshelves/Differential_Equations/Elementary_Differential_Equations_with_Boundary_Value_Problems_(Trench)/05%3A_Linear_Second_Order_Equations/5.07%3A_Variation_of_Parameters) e [9.4](https://math.libretexts.org/Bookshelves/Differential_Equations/Elementary_Differential_Equations_with_Boundary_Value_Problems_(Trench)/09%3A_Linear_Higher_Order_Differential_Equations/9.04%3A_Variation_of_Parameters_for_Higher_Order_Equations). Livro aberto.
