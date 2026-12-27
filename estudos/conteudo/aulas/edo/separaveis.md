---
de: EDO
assunto: Equações separáveis
resumo: O que é uma equação diferencial e como resolver as que deixam separar as letras, com crescimento, decaimento e resfriamento.
conferida: 2026-12-26
---

## Um café esfriando {#problema}

Um café a 90 °C fica em cima da mesa, em uma sala a 20 °C. Ele esfria depressa no começo e devagar depois. Quando chega a 40 °C?

Ninguém tem de cabeça a fórmula da temperatura. Mas dá para dizer a **regra** de como ela muda: quanto mais quente o café está em relação à sala, mais rápido ele esfria.

Uma **equação diferencial** é isso: uma regra que diz como algo muda. Resolver a equação é descobrir a função que obedece à regra. Repare na diferença para as equações que você já conhece: a resposta não é um número, é uma **função**.

## O que é uma equação diferencial {#edo}

É uma equação em que aparece a derivada de uma função que você ainda não conhece. Comece por uma fácil:

$$ y' = 2x $$

Ela pergunta: que função tem derivada $2x$? Basta integrar: $y = x^2 + C$. O $C$ pode ser qualquer número, então a resposta é uma **família** de funções, e não uma só.

Agora uma em que integrar direto não funciona:

$$ y' = \frac{y}{2} $$

A derivada depende de $y$, que é justamente o que falta descobrir. É para esse tipo de equação que existem os métodos deste curso.

Três nomes que aparecem em todo enunciado:

- **Ordem** é a da maior derivada. Com $y'$ só, é de primeira ordem. Com $y''$, de segunda.
- **Solução geral** é a família inteira, com o $C$.
- **Condição inicial** é um ponto por onde a solução passa, como $y(0) = 2$. Ela escolhe uma função da família. Equação e condição juntas formam um **problema de valor inicial**, ou PVI.

![Várias curvas da mesma família, e uma delas em destaque, passando pelo ponto (0, 2)](familia.svg "Soluções de y′ = y/2. A condição y(0) = 2 escolhe uma.")

A melhor notícia: **toda resposta pode ser conferida**. Derive a sua função e ponha na equação. Se os dois lados ficarem iguais, está certa. Leva um minuto na prova.

::: confira
$y = 5e^{x/2}$ é solução de $y' = y/2$?
resposta:
É. A derivada é $5 \cdot \frac{1}{2} e^{x/2}$, que é a metade de $y$. Os dois lados ficam iguais.
:::

## Separar as letras {#separar}

Escreva $y'$ como $\frac{dy}{dx}$. Se o outro lado for um **produto** de uma parte só com $x$ por uma parte só com $y$, dá para juntar cada letra de um lado do igual e integrar:

::: formula Equação separável {#separavel}
$$
\begin{aligned}
\frac{dy}{dx} &= g(x)\,h(y) \\
\int \frac{dy}{h(y)} &= \int g(x)\,dx
\end{aligned}
$$
representa: Uma regra de mudança que se divide em dois fatores. Por isso cada letra pode ir para um lado.
letras:
- $y$ | a função procurada, que depende de $x$
- $g(x)$ | o fator que só tem $x$
- $h(y)$ | o fator que só tem $y$
- $\frac{dy}{dx}$ | a derivada, outro jeito de escrever $y'$
usar: Quando, depois de arrumar, o lado direito é um produto ou um quociente das duas partes.
condicoes: $h(y)$ não pode ser zero, porque você divide por ele. Olhe à parte os valores de $y$ que o zeram: eles podem ser [soluções que somem](#perdida).
reconhecer: Tente fatorar. Se sobrar uma **soma** de $x$ com $y$, não separa.
relacoes: Se não separa, veja se é [linear](edo/linear). Crescimento, decaimento e resfriamento são casos separáveis.
:::

### Por que isso é permitido

$\frac{dy}{dx}$ não é uma fração, então mover o $dx$ de lado parece trapaça. O que garante o atalho é a regra da cadeia. Seja $H(y)$ uma função cuja derivada é $\frac{1}{h(y)}$. Então:

$$ \frac{d}{dx} H(y(x)) = \frac{1}{h(y)} \cdot y' = g(x) $$

A derivada de $H(y)$ em relação a $x$ é $g(x)$. Logo $H(y)$ é a integral de $g(x)$, mais uma constante. É exatamente o que a conta com $dy$ e $dx$ dá.

### Separa ou não separa?

| Equação | Arrumada | Separa? |
|---|---|---|
| $y' = xy$ | $x \cdot y$ | sim |
| $y' = \frac{x^2 + 1}{y}$ | $(x^2 + 1) \cdot \frac{1}{y}$ | sim |
| $y' = e^{x + y}$ | $e^x \cdot e^y$ | sim |
| $y' = y - xy$ | $(1 - x) \cdot y$ | sim |
| $y' = x + y$ | não fatora | não |
| $y' = 1 + xy$ | não fatora | não |

### Passo a passo {#passos}

Resolva $y' = 3x^2 y$.

1. **Separe.** $\frac{dy}{y} = 3x^2\,dx$.
2. **Integre os dois lados.** $\ln|y| = x^3 + C$. Uma constante só basta: a do outro lado se juntaria com esta.
3. **Isole $y$.** Aplique a exponencial: $|y| = e^{x^3 + C} = e^C e^{x^3}$.
4. **Limpe a constante.** Tirando o módulo, $y = \pm e^C e^{x^3}$. Como $\pm e^C$ é só um número, dê um nome a ele: $y = A e^{x^3}$.
5. **Olhe o que você dividiu.** Ao dividir por $y$, ficou de fora $y = 0$. Ela é solução, porque os dois lados dão zero, e cabe na fórmula com $A = 0$.
6. **Confira.** $y' = A \cdot 3x^2 e^{x^3} = 3x^2 y$. Certo.

::: cuidado A constante entra na hora de integrar
O $C$ nasce no passo 2, junto com a integral. Quem deixa para o fim escreve $y = e^{x^3} + C$, que está errado: aqui o $C$ **multiplica**, porque veio de dentro da exponencial.
:::

### A solução que some {#perdida}

Em $y' = 2xy^2$, separar dá $\frac{dy}{y^2} = 2x\,dx$, e daí $-\frac{1}{y} = x^2 + C$, ou seja:

$$ y = -\frac{1}{x^2 + C} $$

Nenhum valor de $C$ faz essa fração ser zero. Mas $y = 0$ também é solução: os dois lados da equação dão zero. Ela sumiu quando você dividiu por $y^2$. Por isso, antes de separar, pergunte: que valores de $y$ zeram o que vou dividir? Cada um deles é uma solução constante, e precisa entrar na resposta.

## Crescimento e decaimento {#crescimento}

Uma bactéria se divide a cada vinte minutos. Duas bactérias dão duas divisões, mil dão mil. A velocidade com que a população cresce é **proporcional ao tamanho que ela já tem**. Em símbolos, $\frac{dN}{dt} = kN$. É separável, e o caminho é o de cima, com $k$ no lugar de $3x^2$:

::: formula Crescimento ou decaimento exponencial {#exponencial}
$$ N(t) = N_0\, e^{kt} $$
representa: Uma quantidade que muda em um ritmo proporcional ao valor dela.
letras:
- $N(t)$ | quantidade no instante $t$ | a do enunciado
- $N_0$ | quantidade no instante zero | a mesma de $N$
- $k$ | ritmo: positivo cresce, negativo diminui | 1/tempo
- $t$ | tempo | a que você escolher
usar: População, bactérias, juros contínuos, material radioativo.
condicoes: O ritmo $k$ não muda com o tempo, e nada limita o crescimento, como falta de comida ou de espaço.
reconhecer: “A uma taxa proporcional à quantidade presente”, “triplica em 10 anos”, “meia-vida”.
relacoes: O tempo para dobrar é $\frac{\ln 2}{k}$. A meia-vida, em um decaimento, é $\frac{\ln 2}{|k|}$. Nenhum dos dois depende de $N_0$.
:::

### Quando dão dois tamanhos, e nenhum é o inicial {#dois-tamanhos}

É um pedido comum: “havia tantas em $t_1$ e tantas em $t_2$, quantas havia no começo?”. Escreva a fórmula duas vezes e **divida uma pela outra**. O $N_0$ se cancela, e sobra só o $k$:

$$ \frac{N_2}{N_1} = \frac{N_0 e^{k t_2}}{N_0 e^{k t_1}} = e^{k(t_2 - t_1)} $$

Aplicando o logaritmo, $k = \frac{\ln(N_2/N_1)}{t_2 - t_1}$. Depois volte em qualquer um dos dois pontos para achar o $N_0$.

## Resfriamento {#resfriamento}

De volta ao café. O que manda não é a temperatura $T$, e sim a **diferença** para a sala, $T - T_a$. A regra é $\frac{dT}{dt} = -k(T - T_a)$. O sinal de menos diz que, se o café está mais quente, a temperatura cai.

Separe: $\frac{dT}{T - T_a} = -k\,dt$. Integrando, $\ln|T - T_a| = -kt + C$, e o resto você já conhece:

::: formula Lei de resfriamento de Newton {#newton}
$$ T(t) = T_a + (T_0 - T_a)\,e^{-kt} $$
representa: Um corpo que troca calor com o ambiente. A diferença de temperatura cai como uma exponencial, até ele ficar igual ao ambiente.
letras:
- $T(t)$ | temperatura do corpo no instante $t$ | °C ou K
- $T_a$ | temperatura do ambiente, que não muda | a mesma de $T$
- $T_0$ | temperatura do corpo no começo | a mesma de $T$
- $k$ | ritmo da troca de calor, positivo | 1/tempo
- $t$ | tempo | min, s ou h
usar: Corpo esfriando ou esquentando em um ambiente de temperatura fixa.
condicoes: O ambiente é grande e não muda de temperatura.
reconhecer: “Temperatura ambiente”, “retirado do forno”, “lei de Newton do resfriamento”.
relacoes: Troque $u = T - T_a$, e a equação vira $u' = -ku$, o decaimento de cima. Serve também para esquentar: aí $T_0 - T_a$ é negativo.
:::

::: cuidado A exponencial é da diferença
O erro mais comum é escrever $T = T_0 e^{-kt}$. Essa fórmula levaria o café a 0 °C, abaixo da temperatura da sala. Subtraia o ambiente primeiro, faça a conta, e some de volta no fim.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| $y'$ igual a um produto ou quociente | [separe](#passos) |
| soma que não fatora | não separa: teste se é [linear](edo/linear) |
| “taxa proporcional à quantidade” | $N' = kN$ |
| dois tamanhos, nenhum em $t = 0$ | [divida um pelo outro](#dois-tamanhos) |
| “dobra”, “triplica”, “meia-vida” | use $N/N_0 = 2$, $3$ ou $\frac{1}{2}$ para achar $k$ |
| temperatura e ambiente | [Newton](#newton), com a diferença |
| “$y(0) = \ldots$” | é um PVI: ache o $C$ logo depois de integrar |

## Exemplos resolvidos {#exemplos}

::: exemplo Um PVI em que aparece mais ou menos
Resolva $y' = \frac{x^2 + 1}{y}$, com $y(0) = 2$.
resolucao:
1. **Separe.** $y\,dy = (x^2 + 1)\,dx$.
2. **Integre.** $\frac{y^2}{2} = \frac{x^3}{3} + x + C$.
3. **Use a condição já aqui.** Com $x = 0$ e $y = 2$, sai $C = 2$. É mais fácil agora do que depois de isolar $y$.
4. **Isole.** $y^2 = \frac{2x^3}{3} + 2x + 4$, então $y = \pm\sqrt{\frac{2x^3}{3} + 2x + 4}$.
5. **Escolha o sinal.** $y(0) = 2$ é positivo, então vale o **mais**.

Resposta: $y = \sqrt{\frac{2x^3}{3} + 2x + 4}$. A condição inicial serviu duas vezes: para o $C$ e para o sinal.
:::

::: exemplo Bactérias em dois horários
Uma cultura cresce a uma taxa proporcional ao número de bactérias. Às 2 h havia 800, e às 6 h, 3.200. Quantas havia no começo? Quando serão 10.000?
resolucao:
1. **O modelo.** “Taxa proporcional ao número” é $N' = kN$, então $N = N_0 e^{kt}$.
2. **Divida.** $\frac{3.200}{800} = 4 = e^{k(6 - 2)}$.
3. **Ache o ritmo.** $k = \frac{\ln 4}{4} \approx 0,347$ por hora.
4. **Volte em um dos pontos.** $800 = N_0 e^{2k}$. Como $e^{4k} = 4$, vale $e^{2k} = 2$, e $N_0 = 400$.
5. **Os 10.000.** $e^{kt} = \frac{10.000}{400} = 25$, então $t = \frac{\ln 25}{0,347} \approx 9,3$ h.

Teste de bom senso: em 4 horas a população quadruplica, então dobra a cada 2 horas. De 400 no começo para 800 às 2 h: confere.
:::

::: exemplo O café
O café sai a 90 °C, em uma sala a 20 °C. Depois de 5 minutos está a 60 °C. Quando chega a 40 °C?

![Gráfico da temperatura pelo tempo: cai depressa no começo e se aproxima de 20 graus sem passar](resfriamento.svg "A curva encosta na temperatura da sala, sem passar dela.")

resolucao:
1. **Troque por diferenças.** Em relação à sala, o café vai de $90 - 20 = 70$ para $60 - 20 = 40$. O alvo é $40 - 20 = 20$.
2. **Ache o ritmo.** $40 = 70 e^{-5k}$, então $k = \frac{\ln(70/40)}{5} \approx 0,112$ por minuto.
3. **O alvo.** $20 = 70 e^{-kt}$, então $t = \frac{\ln(70/20)}{0,112} \approx 11$ min.

Os primeiros 30 graus levaram 5 minutos, e os 20 seguintes, mais 6. A queda perde força quando a diferença diminui. Uma regra de três daria 8 minutos, e estaria errada.
:::

::: exemplo A mesma equação, duas condições
Resolva $y' = 2xy^2$ com $y(0) = 1$, e depois com $y(0) = 0$.
resolucao:
1. **Separe e integre.** Como acima, $y = -\frac{1}{x^2 + C}$.
2. **Com $y(0) = 1$.** $1 = -\frac{1}{C}$, então $C = -1$ e $y = \frac{1}{1 - x^2}$.
3. **Até onde ela vale.** Em $x = 1$ e em $x = -1$ o denominador zera. A solução que passa por $x = 0$ só existe **entre** esses dois valores.
4. **Com $y(0) = 0$.** A fração nunca é zero, então a família não serve. A resposta é a solução que tinha sumido: $y = 0$.

Quem esquece de olhar a solução constante não acha resposta nenhuma para a segunda parte.
:::

## Resumo {#resumo}

- A resposta de uma equação diferencial é uma função. Derive e substitua para conferir.
- Separável é a que vira $g(x) \cdot h(y)$. Cada letra de um lado, e integre.
- O $C$ entra na integral, antes de isolar $y$.
- Antes de dividir por $h(y)$, anote os valores que o zeram.
- Taxa proporcional à quantidade: $N = N_0 e^{kt}$. Com dois tamanhos, divida.
- Resfriamento: a exponencial é da diferença para o ambiente.

## Fontes {#fontes}

- Boyce e DiPrima, *Equações diferenciais elementares e problemas de valores de contorno*, 10. ed., LTC, 2015, seções 2.2 (equações separáveis) e 2.3 (modelagem com equações de primeira ordem). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/boycediffeqbr10/details.html)
- Paul Dawkins, *Paul’s Online Math Notes*, Universidade Lamar: [Separable Equations](https://tutorial.math.lamar.edu/Classes/DE/Separable.aspx), [Intervals of Validity](https://tutorial.math.lamar.edu/Classes/DE/IoV.aspx) e [Modeling](https://tutorial.math.lamar.edu/Classes/DE/Modeling.aspx). Tem muitos exercícios resolvidos.
- Jiří Lebl, *Notes on Diffy Qs*, [seção 1.3](https://www.jirka.org/diffyqs/html/separable_section.html). Livro aberto. Mostra por que a solução $y = 0$ se perde.
- William Trench, *Elementary Differential Equations with Boundary Value Problems*, [seção 2.2](https://math.libretexts.org/Bookshelves/Differential_Equations/Elementary_Differential_Equations_with_Boundary_Value_Problems_(Trench)/02%3A_First_Order_Equations/2.02%3A_Separable_Equations). Livro aberto.
