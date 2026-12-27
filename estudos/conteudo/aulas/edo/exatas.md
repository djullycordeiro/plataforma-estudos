---
de: EDO
assunto: Exatas e fator integrante
resumo: Como resolver uma equação que é a variação de uma função escondida, e como consertar a que quase é.
conferida: 2026-12-26
---

## Andar sem subir nem descer {#problema}

Em um mapa de montanha, cada linha liga pontos da mesma altura. São as **curvas de nível**. Quem anda sobre uma delas não sobe nem desce.

![Três curvas fechadas, uma dentro da outra, marcadas 100, 200 e 300 metros. Uma seta anda sobre a do meio](curvas.svg "Sobre a linha de 200 m, a altura não muda.")

Chame a altura de $F(x, y)$, porque ela depende de onde você está. Andar sobre uma linha do mapa é manter $F(x, y) = C$, com $C$ fixo.

Agora pense em um passo pequeno. Você anda $dx$ para o leste e $dy$ para o norte, e cada pedaço muda um pouco a altura. Sobre a linha, as duas mudanças se cancelam. Escrita com letras, essa soma igual a zero é uma equação diferencial, e a resposta dela nós já temos: $F(x, y) = C$.

Na questão, o caminho é ao contrário. Você recebe a equação e tem que descobrir a altura $F$.

## Derivar em uma letra de cada vez {#parcial}

Uma função de duas letras tem duas derivadas. A **derivada parcial** em $x$, escrita $\frac{\partial F}{\partial x}$, trata o $y$ como se fosse um número. Em $y$, é o contrário.

Com $F = x^2 y + y^3$:

- $\frac{\partial F}{\partial x} = 2xy$. O $y^3$ sumiu, porque para o $x$ ele é uma constante.
- $\frac{\partial F}{\partial y} = x^2 + 3y^2$. O $x^2$ ficou, porque é o número que multiplica $y$.

A mudança da altura em um passo é a derivada em cada letra, vezes o passo naquela letra:

$$ dF = \frac{\partial F}{\partial x}\,dx + \frac{\partial F}{\partial y}\,dy $$

Sobre a curva de nível, $dF = 0$. Com esta $F$, isso é $2xy\,dx + (x^2 + 3y^2)\,dy = 0$, e a solução é $x^2 y + y^3 = C$. Uma equação que nasce assim se chama **exata**.

## O teste {#teste}

::: formula Teste da equação exata {#exata}
$$
\begin{aligned}
M\,dx + N\,dy &= 0 \\
\frac{\partial M}{\partial y} &= \frac{\partial N}{\partial x}
\end{aligned}
$$
representa: A segunda linha diz se existe uma função $F$ por trás da primeira. Se existe, a solução é $F(x, y) = C$.
letras:
- $M$ | o que multiplica $dx$. Tem que ser $\frac{\partial F}{\partial x}$
- $N$ | o que multiplica $dy$. Tem que ser $\frac{\partial F}{\partial y}$
- $F$ | a função escondida
- $C$ | a constante da solução
usar: Quando a equação não separa, não é linear, e $x$ e $y$ aparecem misturados.
condicoes: Tudo de um lado só, com o **mais** no meio e o **zero** do outro lado. $M$, $N$ e as derivadas têm que ser contínuas em uma região sem buracos.
reconhecer: “Verifique se é exata”, ou uma equação já escrita com $dx$ e $dy$.
relacoes: Uma equação [separada](edo/separaveis#separar) é sempre exata: $M$ só tem $x$, $N$ só tem $y$, e as duas derivadas do teste dão zero.
:::

**Por que funciona?** Derivar $F$ em $x$ e depois em $y$ dá o mesmo que derivar em $y$ e depois em $x$. No exemplo, $2xy$ derivado em $y$ dá $2x$, e $x^2 + 3y^2$ derivado em $x$ também. Então, se $M$ e $N$ vieram da mesma $F$, as derivadas **cruzadas** são iguais. A volta também vale: se elas são iguais, a $F$ existe.

Repare no “cruzadas”. O $M$ acompanha $dx$, mas é derivado em $y$. Derivar cada um na própria letra é o erro mais comum.

::: cuidado Arrume os sinais antes do teste
Se vier $y' = \frac{2x - y}{x + 3y^2}$, escreva $\frac{dy}{dx}$ no lugar de $y'$, multiplique em cruz e passe tudo para um lado: $(y - 2x)\,dx + (x + 3y^2)\,dy = 0$. O $M$ é $y - 2x$. Quem usa $2x - y$ acha $-1$ de um lado e $1$ do outro, e conclui errado que não é exata.
:::

## Achar a função escondida {#achar}

Resolva $(2xy + 3)\,dx + (x^2 + 4y)\,dy = 0$.

1. **Teste.** $\frac{\partial M}{\partial y} = 2x$ e $\frac{\partial N}{\partial x} = 2x$. É exata.
2. **Integre $M$ em $x$**, tratando o $y$ como número: $F = x^2 y + 3x + g(y)$.
3. **Derive em $y$** e iguale a $N$: $x^2 + g'(y) = x^2 + 4y$. Sobra $g'(y) = 4y$.
4. **Integre**: $g(y) = 2y^2$.
5. **Responda:** $x^2 y + 3x + 2y^2 = C$.
6. **Confira**, derivando a resposta em cada letra: $2xy + 3$ e $x^2 + 4y$. Certo.

**Por que $g(y)$, e não uma constante?** Toda integral em $x$ traz uma constante. Mas, para o $x$, é constante tudo o que não tem $x$, e isso inclui qualquer conta só com $y$. Sem o $g(y)$, o $2y^2$ da resposta se perde.

O passo 3 também avisa quando algo deu errado: o $x$ tem que **sumir**, porque $g'$ só pode ter $y$. Se sobrar um $x$, há erro de conta, ou a equação não era exata.

A resposta fica assim, com $x$ e $y$ misturados. É uma solução **implícita**. Isole o $y$ só se a questão pedir. Também dá para começar integrando $N$ em $y$, e aí a “constante” é $h(x)$. Comece pela integral mais fácil.

## Quando não é exata {#fator}

Às vezes a equação só perdeu um pedaço no caminho. Alguém dividiu tudo por $x$, e ela deixou de ser exata. Multiplicar de volta conserta. É a ideia do [fator integrante das lineares](edo/linear#ideia): procurar uma função $\mu$ que arrume a equação.

Como achar $\mu$? Suponha que ela só tenha $x$, e exija que $\mu M\,dx + \mu N\,dy = 0$ passe no teste. À direita se deriva um produto em $x$, e por isso aparece $\mu'$:

$$
\begin{aligned}
\mu \frac{\partial M}{\partial y} &= \mu' N + \mu \frac{\partial N}{\partial x} \\
\frac{\mu'}{\mu} &= \frac{1}{N} \left( \frac{\partial M}{\partial y} - \frac{\partial N}{\partial x} \right)
\end{aligned}
$$

O lado esquerdo só tem $x$, então o direito também só pode ter $x$. Se for assim, integre: à esquerda sai $\ln \mu$. Trocando os papéis de $x$ e $y$, sai o caso em que $\mu$ só tem $y$.

::: formula Fator que torna exata {#fator-exato}
$$
\begin{aligned}
p(x) &= \frac{1}{N} \left( \frac{\partial M}{\partial y} - \frac{\partial N}{\partial x} \right) \\
\mu(x) &= e^{\int p(x)\,dx} \\
q(y) &= \frac{1}{M} \left( \frac{\partial N}{\partial x} - \frac{\partial M}{\partial y} \right) \\
\mu(y) &= e^{\int q(y)\,dy}
\end{aligned}
$$
representa: Uma função que, multiplicada pela equação inteira, faz com que ela passe no teste.
letras:
- $p(x)$ | a primeira conta, se nela só sobrar $x$
- $q(y)$ | a segunda conta, se nela só sobrar $y$
- $\mu$ | o fator integrante
usar: Quando o teste falha. Tente $p$. Se sobrar $y$, tente $q$.
condicoes: A letra errada tem que **sumir** da fração. Se nenhuma das duas der certo, não existe um fator de uma letra só.
reconhecer: “Encontre um fator integrante”, “torne a equação exata”.
relacoes: Na linear $y' + Py = Q$, a primeira conta dá $p = P$. O [fator da linear](edo/linear#fator) é um caso deste.
:::

**Para não trocar o sinal:** quem está dividindo leva o menos. Na conta de $p$ divide-se por $N$, e é a derivada do $N$ que vem subtraindo. Na de $q$, tudo com $M$.

Achado o $\mu$, multiplique a equação toda, faça o teste **de novo** e resolva como exata. Se o fator for uma divisão, como $\frac{1}{y}$, olhe à parte o caso $y = 0$: ele pode ser uma [solução perdida](edo/separaveis#perdida).

::: confira
$(2x + y)\,dx + (x - 2y)\,dy = 0$ é exata? Qual é a solução?
resposta:
É: as duas derivadas cruzadas dão 1. Integrando $2x + y$ em $x$, sai $x^2 + xy + g(y)$. A derivada em $y$ é $x + g'(y)$, que tem que ser $x - 2y$. Então $g = -y^2$, e a solução é $x^2 + xy - y^2 = C$.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “é exata?” | [derivadas cruzadas](#teste) |
| $M\,dx + N\,dy = 0$ | teste e, se passar, [ache a $F$](#achar) |
| “ache um fator integrante” | [tente só com $x$, depois só com $y$](#fator) |
| “para que valor de $k$ é exata?” | iguale as cruzadas e compare os termos |
| $y'$ igual a uma fração misturada | [arrume a forma](#teste) e teste |
| “passa por $(1, 2)$” | troque na resposta e ache $C$ |

Antes de tudo, olhe se ela [separa](edo/separaveis#separar) ou se é [linear](edo/linear#forma). Costuma ser mais rápido.

## Exemplos resolvidos {#exemplos}

::: exemplo Com uma condição
Resolva $(3x^2 + y)\,dx + (x + 2y)\,dy = 0$, com $y(1) = 2$.
resolucao:
1. **Teste.** As duas cruzadas dão 1. É exata.
2. **Integre $M$ em $x$:** $F = x^3 + xy + g(y)$.
3. **Compare com $N$:** $x + g'(y) = x + 2y$, então $g(y) = y^2$.
4. **Solução geral:** $x^3 + xy + y^2 = C$.
5. **A condição.** Com $x = 1$ e $y = 2$: $C = 1 + 2 + 4 = 7$.

Resposta: $x^3 + xy + y^2 = 7$.
:::

::: exemplo Com uma exponencial
Resolva $(y e^x + 2x)\,dx + (e^x - 2y)\,dy = 0$.
resolucao:
1. **Teste.** $\frac{\partial M}{\partial y} = e^x$, porque o $e^x$ é o número que multiplica $y$. E $\frac{\partial N}{\partial x} = e^x$. É exata.
2. **Integre $M$ em $x$:** $F = y e^x + x^2 + g(y)$.
3. **Compare com $N$:** $e^x + g'(y) = e^x - 2y$, então $g(y) = -y^2$.

Resposta: $y e^x + x^2 - y^2 = C$.

**Confira:** em $x$, a derivada é $y e^x + 2x$. Em $y$, é $e^x - 2y$. São o $M$ e o $N$.
:::

::: exemplo Que valor torna exata?
Ache $k$ para a equação ser exata, e resolva.

$$
\begin{aligned}
&(2xy^3 + kx^2 y)\,dx \\
&\quad + (3x^2 y^2 + 2x^3)\,dy = 0
\end{aligned}
$$

resolucao:
**As cruzadas:**

$$
\begin{aligned}
\frac{\partial M}{\partial y} &= 6xy^2 + kx^2 \\
\frac{\partial N}{\partial x} &= 6xy^2 + 6x^2
\end{aligned}
$$

Têm que ser iguais para todo $x$ e todo $y$. Os termos com $xy^2$ já batem. Nos termos com $x^2$, $k = 6$.

**A função:** integrando $2xy^3 + 6x^2 y$ em $x$, sai $x^2 y^3 + 2x^3 y + g(y)$. Derivando em $y$: $3x^2 y^2 + 2x^3 + g'(y)$. Já é o $N$, então $g' = 0$.

Resposta: $k = 6$ e $x^2 y^3 + 2x^3 y = C$.
:::

::: exemplo Um fator só com x
Resolva $(3y^2 + 4x)\,dx + 2xy\,dy = 0$, para $x > 0$.
resolucao:
1. **Teste.** $6y$ de um lado e $2y$ do outro. Não é exata.
2. **A primeira conta:** $p = \frac{6y - 2y}{2xy} = \frac{2}{x}$. O $y$ sumiu, então serve.
3. **O fator:** $\mu = e^{2 \ln x} = x^2$.
4. **Multiplique tudo.** O novo $M$ é $3x^2 y^2 + 4x^3$, e o novo $N$ é $2x^3 y$.
5. **Teste de novo:** $6x^2 y$ dos dois lados. Agora é exata.
6. **Integre em $x$:** $F = x^3 y^2 + x^4 + g(y)$. A derivada em $y$ é $2x^3 y + g'(y)$, e então $g' = 0$.

Resposta: $x^3 y^2 + x^4 = C$.
:::

::: exemplo Um fator só com y
Resolva $y\,dx + (3x + 4y)\,dy = 0$.
resolucao:
1. **Teste.** $1$ de um lado e $3$ do outro. Não é exata.
2. **A primeira conta:** $\frac{1 - 3}{3x + 4y}$ ainda tem $x$ e $y$. Não serve.
3. **A segunda:** $q = \frac{3 - 1}{y} = \frac{2}{y}$. Só tem $y$. O fator é $\mu = y^2$.
4. **Multiplique tudo:** $y^3\,dx + (3xy^2 + 4y^3)\,dy = 0$. As cruzadas dão $3y^2$ e $3y^2$.
5. **Integre em $x$:** $F = xy^3 + g(y)$. Derivando em $y$: $3xy^2 + g'(y)$, então $g(y) = y^4$.

Resposta: $xy^3 + y^4 = C$.
:::

::: exemplo Começando de uma fração
Resolva $y' = \frac{2x - y}{x + 3y^2}$.
resolucao:
1. **Arrume a forma:** $(y - 2x)\,dx + (x + 3y^2)\,dy = 0$.
2. **Teste.** As duas cruzadas dão 1. É exata.
3. **Integre $M$ em $x$:** $F = xy - x^2 + g(y)$.
4. **Compare com $N$:** $x + g'(y) = x + 3y^2$, então $g(y) = y^3$.

Resposta: $xy - x^2 + y^3 = C$.

Não dá para isolar o $y$ sem uma conta enorme, e nem é preciso. A resposta implícita já é a solução.
:::

## Resumo {#resumo}

- Forma certa: $M\,dx + N\,dy = 0$, tudo de um lado.
- Teste: $M$ derivado em $y$ igual a $N$ derivado em $x$.
- Integre $M$ em $x$, some $g(y)$, derive em $y$ e compare com $N$.
- A resposta é $F(x, y) = C$, e pode ficar implícita.
- Não passou? Tente um fator só com $x$ e depois um só com $y$. A letra errada tem que sumir.
- Com o fator, teste de novo antes de integrar.

## Fontes {#fontes}

- Boyce e DiPrima, *Equações diferenciais elementares e problemas de valores de contorno*, 10. ed., LTC, 2015, seção 2.6 (equações exatas e fatores integrantes). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/boycediffeqbr10/details.html)
- Jiří Lebl, *Notes on Diffy Qs*, [seção 1.8](https://www.jirka.org/diffyqs/html/exact_section.html). Livro aberto. Explica por que a região não pode ter buracos.
- Paul Dawkins, *Paul’s Online Math Notes*, Universidade Lamar: [Exact Equations](https://tutorial.math.lamar.edu/Classes/DE/Exact.aspx), com vários exemplos passo a passo.
- William Trench, *Elementary Differential Equations with Boundary Value Problems*, seções [2.5](https://math.libretexts.org/Bookshelves/Differential_Equations/Elementary_Differential_Equations_with_Boundary_Value_Problems_(Trench)/02%3A_First_Order_Equations/2.05%3A_Exact_Equations) e [2.6](https://math.libretexts.org/Bookshelves/Differential_Equations/Elementary_Differential_Equations_with_Boundary_Value_Problems_(Trench)/02%3A_First_Order_Equations/2.06%3A_Integrating_Factors). Livro aberto, com o fator de uma letra e outros casos.
