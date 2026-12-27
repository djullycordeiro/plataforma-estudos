---
de: EDO
assunto: Existência e unicidade
resumo: Quando uma equação com condição inicial tem uma resposta, e só uma, e como saber até onde ela vale.
conferida: 2026-12-26
---

## O balde furado {#problema}

Você encontra um balde furado, vazio, no chão. A que horas ele secou? Pode ter sido há um minuto ou há um ano. O balde vazio de agora não guarda essa informação.

A altura da água em um balde assim obedece a uma equação simples. Com unidades bem escolhidas, ela é $h' = -\sqrt{h}$: quanto menos água, mais devagar ela sai. Todas estas funções a resolvem:

- $h = \frac{(c - t)^2}{4}$ até o instante $c$, e $h = 0$ depois dele, para **qualquer** $c$.
- $h = 0$ o tempo todo.

Todas chegam ao mesmo balde vazio. A condição “hoje $h = 0$” não escolhe uma só.

![À esquerda, curvas que nunca se tocam. À direita, curvas que descem e se juntam no zero](unicidade.svg "À esquerda, cada ponto tem uma curva só. À direita, elas se juntam no chão.")

Isso é estranho, porque estamos acostumados a “uma condição, uma resposta”. Esta aula mostra quando isso é garantido, e como perceber que não é, antes de perder tempo com a conta.

## Duas perguntas {#perguntas}

Um **problema de valor inicial** é uma equação mais um ponto de partida: $y' = f(x, y)$ com $y(x_0) = y_0$. Sobre ele se perguntam duas coisas:

1. **Existência.** Há alguma solução que passe por aquele ponto?
2. **Unicidade.** Há só uma?

Na prática, isso importa mais do que parece. Um computador sempre devolve algum número. Se o problema não tem solução, ou tem várias, o número não quer dizer nada, e ele não avisa.

Pense no desenho. A equação dá uma inclinação para cada ponto do plano. Se as inclinações mudam aos poucos, de um ponto para o vizinho, só há um caminho a seguir. Se elas mudam de repente, dois caminhos podem sair do mesmo lugar.

## O teorema {#teorema}

::: formula Existência e unicidade {#picard}
$$
\begin{aligned}
y' &= f(x, y), \quad y(x_0) = y_0 \\
f &\text{ e } \frac{\partial f}{\partial y} \text{ contínuas perto do ponto} \\
\implies &\text{ uma solução, e só uma}
\end{aligned}
$$
representa: Uma garantia. Com as duas contas bem-comportadas em volta do ponto, existe exatamente uma solução perto dele.
letras:
- $f$ | tudo o que sobra ao isolar $y'$
- $\frac{\partial f}{\partial y}$ | a [derivada só em $y$](edo/exatas#parcial), que mede se a inclinação muda aos poucos
- $(x_0, y_0)$ | o ponto de partida
usar: Antes de resolver, ou quando a questão só pergunta se há solução única.
condicoes: As duas contínuas em um retângulo que tenha o ponto **dentro**, e não na borda.
reconhecer: “Sem resolver, diga se há solução única”.
relacoes: Só com $f$ contínua, a solução existe, mas pode não ser única. A segunda condição é a que garante a unicidade.
:::

**No balde:** $f = -\sqrt{h}$, e a derivada em $h$ é $-\frac{1}{2\sqrt{h}}$. Em $h = 0$ há uma divisão por zero. O teorema não garante nada ali, e de fato há várias soluções. Com $h = 4$, as duas contas são contínuas em volta, e a solução é uma só enquanto houver água.

::: cuidado O teorema só garante em um sentido
Se as condições valem, a solução é única. Se elas falham, **não dá para concluir nada**: pode haver uma, várias ou nenhuma. Nesse caso é preciso resolver e olhar.
:::

## Duas curvas nunca se cruzam {#cruzar}

Suponha que duas soluções diferentes passassem pelo mesmo ponto. Esse ponto, como condição inicial, teria duas respostas. O teorema proíbe. Então, na região em que as condições valem, as curvas **não se tocam**.

Isso dá informação de graça. Em $y' = y(3 - y)$, as funções constantes $y = 0$ e $y = 3$ são soluções. Uma solução que começa em $y = 1$ fica presa entre as duas para sempre. Nem foi preciso resolver.

## Nas lineares, a garantia é maior {#lineares}

O teorema geral só promete uma solução **perto** do ponto. Quão perto, ele não diz. Nas [lineares](edo/linear#forma), dá para dizer o intervalo inteiro, só de olhar.

::: formula O intervalo garantido {#intervalo}
$$ y' + P(x)\,y = Q(x), \quad y(x_0) = y_0 $$
representa: Há uma única solução, e ela vale em todo o maior intervalo em volta de $x_0$ onde $P$ e $Q$ são contínuas.
letras:
- $P$ e $Q$ | as funções da forma padrão, com $y'$ sozinho
- $x_0$ | o ponto da condição inicial. É ele que escolhe o intervalo
usar: Para achar onde a solução vale, sem resolver.
condicoes: A equação tem que ser linear e estar na forma padrão.
reconhecer: “Determine o maior intervalo em que a solução existe”.
relacoes: Vale também na segunda ordem: $p$, $q$ e o lado direito contínuos, com $y(x_0)$ e $y'(x_0)$ dados.
:::

O caminho é sempre o mesmo:

1. Divida para deixar a derivada maior sozinha.
2. Marque na reta todos os $x$ que dão divisão por zero, raiz de número negativo ou logaritmo de número que não é positivo.
3. Fique com o pedaço que contém $x_0$.

## Nas outras, a solução pode explodir {#explode}

Em $y' = y^2$, tudo é contínuo em toda parte. Mesmo assim, com $y(0) = 1$, a solução é $y = \frac{1}{1 - x}$, que vai ao infinito em $x = 1$. Nada na equação avisava.

O número em que ela explode depende da **condição inicial**. Com $y(0) = 2$, a solução é $\frac{2}{1 - 2x}$, e a explosão vem antes, em $x = \frac{1}{2}$. Nas lineares isso nunca acontece: os pontos ruins já estão à vista, em $P$ e $Q$.

::: confira
Em $y' = \frac{y}{x - 2}$ com $y(0) = 5$, há solução única? Em que intervalo?
resposta:
Há. É linear, com $P = -\frac{1}{x - 2}$, que só falha em $x = 2$. O pedaço que contém o 0 é o que vem antes do 2: a solução vale para todo $x$ menor que 2.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “sem resolver, há solução única?” | [confira $f$ e a derivada em $y$](#teorema) |
| “maior intervalo” e a equação é linear | [os três passos](#lineares) |
| “maior intervalo” e não é linear | resolva e veja onde [explode](#explode) |
| “mostre duas soluções” | procure uma constante e a que sai [separando](edo/separaveis#perdida) |
| “por que as curvas não se cruzam?” | [unicidade](#cruzar) |

## Exemplos resolvidos {#exemplos}

::: exemplo A mesma equação, dois pontos
Em $y' = x\sqrt{y}$, o teorema garante solução única com (a) $y(0) = 1$? (b) $y(2) = 0$?
resolucao:
As duas contas: $f = x\sqrt{y}$ e $\frac{\partial f}{\partial y} = \frac{x}{2\sqrt{y}}$. São contínuas para $y > 0$.

**(a) Sim.** Em volta de $y = 1$, tudo é contínuo.

**(b) Não garante.** Em $y = 0$ há divisão por zero. Vale a pena procurar duas soluções:
- $y = 0$ resolve.
- Separando, $2\sqrt{y} = \frac{x^2}{2} + C$. Com $y(2) = 0$, $C = -2$, e sai $y = \frac{(x^2 - 4)^2}{16}$, que vale para $x \ge 2$.

As duas passam pelo mesmo ponto. A unicidade falhou de verdade.
:::

::: exemplo Nenhuma ou infinitas
Quantas soluções tem $xy' = 2y$, com (a) $y(0) = 1$? (b) $y(0) = 0$?
resolucao:
**Na forma padrão,** $y' = \frac{2y}{x}$, que não é contínua em $x = 0$. O teorema não ajuda ali, então resolva.

**Separando:** $y = Cx^2$. Em $x = 0$, isso vale 0, seja qual for o $C$.

**(a) Nenhuma.** Nada na família vale 1 em $x = 0$. Direto na equação: com $x = 0$, ela diz $0 = 2y$.

**(b) Infinitas.** Todas passam por $(0, 0)$.

A mesma equação tem os dois defeitos possíveis no mesmo $x$.
:::

::: exemplo O maior intervalo
Onde vale a solução de $(x^2 - 4)y' + xy = \frac{1}{x - 5}$, com $y(3) = 1$?
resolucao:
1. **Forma padrão.** $P = \frac{x}{x^2 - 4}$ e $Q = \frac{1}{(x - 5)(x^2 - 4)}$.
2. **Pontos ruins.** $x = -2$, $x = 2$ e $x = 5$.
3. **O pedaço que contém o 3** está entre 2 e 5.

Resposta: a solução existe, é única e vale para $2 < x < 5$.

Com $y(0) = 1$, a mesma equação daria o intervalo entre $-2$ e 2.
:::

::: exemplo Quando a solução acaba antes
Até onde vale a solução de $y' = 1 + y^2$, com $y(0) = 0$?
resolucao:
**A garantia.** $f = 1 + y^2$ e $\frac{\partial f}{\partial y} = 2y$ são contínuas em todo lugar. Há uma única solução, perto de $x = 0$.

**Resolva para saber até onde.** Separando, $\arctan y = x$, então $y = \text{tg}\, x$.

**O fim.** A tangente explode em $x = \pm \frac{\pi}{2}$. A solução vale entre $-1{,}57$ e $1{,}57$, embora a equação não mostre nada de especial ali.
:::

::: exemplo Segunda ordem
Onde vale a solução de $(x - 3)y'' + xy' + (\ln x)\,y = 0$, com $y(1) = 0$ e $y'(1) = 1$?
resolucao:
1. **Deixe $y''$ sozinho.** $p = \frac{x}{x - 3}$ e $q = \frac{\ln x}{x - 3}$.
2. **Pontos ruins.** Em $x = 3$ há divisão por zero. O logaritmo só existe para $x > 0$.
3. **O pedaço que contém o 1** está entre 0 e 3.

Resposta: $0 < x < 3$.
:::

## Resumo {#resumo}

- Se $f$ e sua derivada em $y$ são contínuas em volta do ponto, há uma solução e só uma, perto dele.
- Se falham, nada se conclui. Resolva e olhe.
- Onde há unicidade, as curvas nunca se cruzam.
- Linear: vale no maior intervalo em volta de $x_0$ em que $P$ e $Q$ são contínuas.
- Não linear: a solução pode explodir em um lugar que a equação não mostra.

## Fontes {#fontes}

- Boyce e DiPrima, *Equações diferenciais elementares e problemas de valores de contorno*, 10. ed., LTC, 2015, seções 2.4 (diferenças entre lineares e não lineares), 2.8 (o teorema de existência e unicidade) e 3.2 (segunda ordem). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/boycediffeqbr10/details.html)
- William Trench, *Elementary Differential Equations with Boundary Value Problems*, [seção 2.3](https://math.libretexts.org/Bookshelves/Differential_Equations/Elementary_Differential_Equations_with_Boundary_Value_Problems_(Trench)/02%3A_First_Order_Equations/2.03%3A_Existence_and_Uniqueness_of_Solutions_of_Nonlinear_Equations). Livro aberto. Separa o que garante existir do que garante ser única.
- Jiří Lebl, *Notes on Diffy Qs*, [seção 1.2](https://www.jirka.org/diffyqs/html/slopefields_section.html). Livro aberto, com os campos de inclinações.
- Paul Dawkins, *Paul’s Online Math Notes*, Universidade Lamar: [Intervals of Validity](https://tutorial.math.lamar.edu/Classes/DE/IoV.aspx), com muitos intervalos resolvidos.
