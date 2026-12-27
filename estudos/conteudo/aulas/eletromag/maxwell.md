---
de: Eletromag
assunto: Equações de Maxwell
resumo: A peça que faltava na lei de Ampère, as quatro equações que resumem tudo e por que a luz sai delas.
conferida: 2026-12-26
---

## Um buraco na lei de Ampère {#problema}

Um fio leva corrente até um capacitor que está carregando. Você quer o campo magnético em volta do fio e usa a [lei de Ampère](eletromag/campo-de-fios#lei-de-ampere): trace uma volta em torno dele e conte a corrente que **atravessa a área** da volta.

Mas que área? A volta é só uma borda. Pense em um aro com uma película de sabão. A película pode estar lisa ou inflada, e a borda é a mesma. As duas deveriam servir.

![Um fio chega a uma placa de capacitor. Em volta do fio há um aro. Uma película lisa é atravessada pelo fio. Uma película inflada passa entre as duas placas, onde não há fio](pelicula.svg "A mesma borda, duas películas. A lisa é furada pelo fio. A inflada passa entre as placas.")

- A película **lisa** é furada pelo fio. A corrente que atravessa é $I$.
- A película **inflada** passa entre as placas, onde nenhuma carga atravessa. A corrente é zero.

A mesma volta dá duas respostas diferentes. A lei, como estava, serve para correntes constantes, mas falha enquanto o capacitor carrega. No século 19, James Clerk Maxwell achou o pedaço que faltava.

## Corrente de deslocamento {#deslocamento}

Entre as placas nenhuma carga passa, mas alguma coisa **muda**: o campo elétrico cresce. Calcule o fluxo dele. Entre [placas paralelas](eletromag/capacitores#placas), $E = \frac{Q}{\varepsilon_0 A}$, então $\Phi_E = EA = \frac{Q}{\varepsilon_0}$. Derive no tempo:

$$ \frac{d\Phi_E}{dt} = \frac{1}{\varepsilon_0}\,\frac{dQ}{dt} = \frac{I}{\varepsilon_0} $$

Passe o $\varepsilon_0$ para o outro lado: $\varepsilon_0\,\frac{d\Phi_E}{dt}$ é **igual à corrente do fio**. É essa a peça. Somada à corrente comum, as duas películas dão a mesma resposta.

::: formula Corrente de deslocamento {#formula-do-deslocamento}
$$ I_d = \varepsilon_0\,\frac{d\Phi_E}{dt} $$
representa: O efeito magnético de um campo elétrico que muda. É medido em ampères, como se fosse uma corrente.
letras:
- $I_d$ | corrente de deslocamento | A
- $\varepsilon_0$ | constante do vácuo, $8,85 \times 10^{-12}$ | F/m
- $\Phi_E$ | fluxo do campo elétrico | V·m
- $t$ | tempo | s
usar: Entre as placas de um capacitor que carrega ou descarrega, ou em qualquer lugar com um campo elétrico que muda.
condicoes: Vácuo ou ar. Se o campo é constante, por maior que seja, ela é zero.
reconhecer: “Corrente de deslocamento”, “dE/dt”, “campo magnético entre as placas”.
relacoes: Apesar do nome, **nada se desloca** ali. Em um capacitor, ela é igual à corrente do fio em cada instante: $I_d = C\,\frac{dV}{dt}$.
:::

::: confira
Muito tempo depois de ligar a bateria, o capacitor está cheio, e o campo entre as placas é o maior possível. Quanto vale a corrente de deslocamento?
resposta:
**Zero.** O campo é grande, mas não muda mais. O que conta é a taxa, e não o tamanho. A corrente do fio também é zero.
:::

### O campo entre as placas {#entre-as-placas}

Em placas redondas, a corrente de deslocamento se espalha por igual na área toda. É o mesmo problema do [fio grosso](eletromag/campo-de-fios#fio-grosso), e a resposta é a mesma:

::: formula Campo magnético entre as placas {#campo-entre-as-placas}
$$
\begin{aligned}
r \le R: \quad B &= \frac{\mu_0 I\,r}{2\pi R^2} \\
r \ge R: \quad B &= \frac{\mu_0 I}{2\pi r}
\end{aligned}
$$
representa: O campo magnético à distância $r$ do eixo, enquanto o capacitor carrega.
letras:
- $B$ | campo magnético | T
- $\mu_0$ | constante magnética, $4\pi \times 10^{-7}$ | T·m/A
- $I$ | corrente que chega pelo fio | A
- $r$ | distância ao eixo das placas | m
- $R$ | raio das placas | m
usar: Quando a questão pede $B$ dentro do capacitor.
condicoes: Placas redondas e próximas, com o campo elétrico igual em todos os pontos.
reconhecer: “Placas circulares de raio R”, “a uma distância r do centro”.
relacoes: Se o enunciado dá $dE/dt$ em vez da corrente, troque $I$ por $\varepsilon_0 \pi R^2\,\frac{dE}{dt}$. Dentro, fica $B = \frac{\mu_0 \varepsilon_0\,r}{2}\,\frac{dE}{dt}$.
:::

## As quatro equações {#quatro}

Tudo o que as aulas anteriores disseram cabe em quatro linhas. As duas primeiras falam de superfícies fechadas. As duas últimas, de voltas fechadas.

::: formula Equações de Maxwell {#maxwell}
$$
\begin{aligned}
\oint \vec{E} \cdot d\vec{A} &= \frac{Q_{\text{dentro}}}{\varepsilon_0} \\
\oint \vec{B} \cdot d\vec{A} &= 0 \\
\oint \vec{E} \cdot d\vec{l} &= -\frac{d\Phi_B}{dt} \\
\oint \vec{B} \cdot d\vec{l} &= \mu_0 I + \mu_0 \varepsilon_0\,\frac{d\Phi_E}{dt}
\end{aligned}
$$
representa: De onde vêm os campos elétrico e magnético. Todo o resto do eletromagnetismo sai daqui, junto com a força $q\,(\vec{E} + \vec{v} \times \vec{B})$.
letras:
- $E$, $B$ | campos elétrico e magnético | V/m, T
- $d\vec{A}$ | pedacinho de uma superfície fechada | m²
- $d\vec{l}$ | pedacinho de uma volta fechada | m
- $Q_{\text{dentro}}$ | carga dentro da superfície | C
- $I$ | corrente que atravessa a volta | A
- $\Phi_B$, $\Phi_E$ | fluxos que atravessam a volta | Wb, V·m
usar: Para dizer qual lei explica um fenômeno, e como ponto de partida das contas com simetria.
condicoes: Vácuo ou ar. Em outros materiais, as constantes mudam.
reconhecer: “Qual das equações de Maxwell explica…”.
relacoes: A tabela abaixo liga cada uma à aula em que ela aparece.
:::

| Equação | Em palavras | Aula |
|---|---|---|
| 1ª, Gauss | cargas criam campo elétrico, e as linhas começam e terminam nelas | [Gauss](eletromag/gauss#lei-de-gauss) |
| 2ª, Gauss do magnetismo | não existe polo magnético sozinho | [abaixo](#gauss-magnetico) |
| 3ª, Faraday | campo magnético que muda cria campo elétrico | [indução](eletromag/inducao#campo-induzido) |
| 4ª, Ampère e Maxwell | corrente cria campo magnético, e campo elétrico que muda também | [Ampère](eletromag/campo-de-fios#ampere) e esta |

### Nenhum polo sozinho {#gauss-magnetico}

Corte um ímã ao meio para separar o norte do sul. Não dá certo: aparecem dois ímãs menores, cada um com os dois polos. Ninguém nunca encontrou um polo magnético sozinho.

Por isso as linhas do campo magnético não começam nem terminam em lugar nenhum: são voltas fechadas. Toda linha que entra em uma caixa sai dela por outro lado. O fluxo magnético total através de **qualquer superfície fechada** é zero, mesmo com um ímã inteiro dentro.

::: cuidado Superfície fechada, e não espira
A segunda equação fala de uma caixa, sem abertura. O fluxo através de uma **espira**, que é aberta, pode ter qualquer valor. É esse que entra na lei de Faraday.
:::

## A luz sai da conta {#onda}

Compare a terceira linha com a quarta. Um campo magnético que muda cria campo elétrico. Um campo elétrico que muda cria campo magnético. Então, mesmo longe de qualquer carga ou fio, um campo que oscila cria o outro, que cria o primeiro de novo. Os dois se sustentam e **viajam** juntos.

Maxwell calculou com que velocidade. Só entram as duas constantes, a dos capacitores e a dos fios:

::: formula Velocidade da onda eletromagnética {#velocidade}
$$ c = \frac{1}{\sqrt{\mu_0\,\varepsilon_0}} $$
representa: A rapidez com que os campos se propagam no vácuo.
letras:
- $c$ | velocidade | m/s
- $\mu_0$ | constante magnética | T·m/A
- $\varepsilon_0$ | constante elétrica do vácuo | F/m
usar: Em ondas no vácuo ou no ar.
condicoes: Em outros materiais, a onda anda mais devagar.
reconhecer: “Onda eletromagnética”, “velocidade da luz”, “comprimento de onda”.
relacoes: Na onda, os dois campos são perpendiculares entre si, e $E = cB$. O comprimento de onda e a frequência se ligam por $c = \lambda f$.
:::

A conta dá $3,00 \times 10^8$ m/s. É a **velocidade da luz**. Duas constantes medidas com capacitores e fios davam a velocidade de uma coisa que ninguém ligava à eletricidade. A conclusão de Maxwell: a luz **é** uma onda eletromagnética. Rádio, micro-ondas e raios X são a mesma coisa, com outras frequências.

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que usar |
|---|---|
| capacitor carregando, corrente entre as placas | [$I_d$](#formula-do-deslocamento), igual à do fio |
| campo magnético entre as placas | [a fórmula do fio grosso](#campo-entre-as-placas) |
| $dE/dt$ e a área | $I_d = \varepsilon_0 A\,\frac{dE}{dt}$ |
| tensão que varia em um capacitor | $I_d = C\,\frac{dV}{dt}$ |
| fluxo magnético em uma caixa fechada | [soma zero](#gauss-magnetico) |
| “qual equação explica” | [a tabela](#quatro) |
| onda no vácuo | [$c$](#velocidade), $E = cB$ e $c = \lambda f$ |

## Exemplos resolvidos {#exemplos}

::: exemplo Dentro de um capacitor redondo
Um capacitor de placas redondas, de raio 5,0 cm, é carregado com 2,0 A. Ache a corrente de deslocamento, a taxa do campo elétrico e o campo magnético a 2,5 cm e a 10 cm do eixo.
resolucao:
1. **A corrente de deslocamento** entre as placas é igual à do fio: 2,0 A.
2. **A taxa do campo.** De $I_d = \varepsilon_0 A\,\frac{dE}{dt}$, com $A = \pi \cdot 0,050^2 = 7,9 \times 10^{-3}$ m²:

   $$
   \begin{aligned}
   \frac{dE}{dt} &= \frac{2,0}{8,85 \times 10^{-12} \cdot 7,9 \times 10^{-3}} \\
     &= 2,9 \times 10^{13}\un{V/(m·s)}
   \end{aligned}
   $$

3. **Dentro**, a 2,5 cm: $B = \frac{2 \times 10^{-7} \cdot 2,0 \cdot 0,025}{0,050^2} = 4,0 \times 10^{-6}$ T.
4. **Fora**, a 10 cm: $B = \frac{2 \times 10^{-7} \cdot 2,0}{0,10} = 4,0 \times 10^{-6}$ T.

Os dois são iguais por coincidência: metade do raio e o dobro do raio dão o mesmo valor, metade do máximo. O máximo, na beirada das placas, é $8,0 \times 10^{-6}$ T.
:::

::: exemplo A sexta face
Em uma caixa cúbica fechada, os fluxos magnéticos que saem de cinco faces são +3,0, −5,0, +2,0, −4,0 e +1,0 mWb. Qual é o fluxo na sexta? Há um ímã dentro da caixa?
resolucao:
1. **A lei.** O fluxo total em uma superfície fechada é zero.
2. **Some as cinco:** $3,0 - 5,0 + 2,0 - 4,0 + 1,0$ dá $-3,0$ mWb.
3. **A sexta** precisa cancelar: **+3,0 mWb**.
4. **O ímã.** Não dá para saber. Com ou sem ímã, a soma é zero.

Se o campo fosse **elétrico**, a soma diria quanta carga há dentro. No magnetismo, ela nunca diz nada sobre o que está dentro.
:::

::: exemplo Um capacitor em corrente alternada
A tensão em um capacitor de 2,0 µF é $v = 100\,\sen(1000\,t)$, em volts. Qual é a maior corrente de deslocamento entre as placas? Quando ela acontece?
resolucao:
1. **A forma prática.** $I_d = C\,\frac{dv}{dt}$.
2. **Derive.** $\frac{dv}{dt} = 100 \cdot 1000 \cos(1000\,t) = 10^5 \cos(1000\,t)$, em V/s.
3. **O máximo.** $I_d = 2,0 \times 10^{-6} \cdot 10^5 = 0,20$ A.
4. **Quando.** No máximo do cosseno, quando $v = 0$: a tensão passa pelo zero, e é ali que muda mais depressa.

É a mesma corrente que a aula de [corrente alternada](eletromag/alternada#pecas) acha para o fio. A corrente “atravessa” o capacitor sem que nenhuma carga pule de uma placa para a outra.
:::

::: exemplo Uma onda de rádio
Uma estação transmite em 100 MHz. Perto da sua casa, o campo elétrico da onda tem amplitude de 30 mV/m. Ache o comprimento de onda e a amplitude do campo magnético.
resolucao:
1. **O comprimento de onda.** $\lambda = c/f = \frac{3,0 \times 10^8}{100 \times 10^6} = 3,0$ m.
2. **O campo magnético.** $B = E/c = \frac{30 \times 10^{-3}}{3,0 \times 10^8} = 1,0 \times 10^{-10}$ T.

É quinhentas mil vezes menor que o campo da Terra. O rádio percebe porque ele **oscila** no ritmo certo, e o circuito está em [ressonância](eletromag/alternada#ressonancia) com ele.
:::

## Resumo {#resumo}

- A lei de Ampère falhava com capacitor carregando. Faltava $\varepsilon_0\,\frac{d\Phi_E}{dt}$, a corrente de deslocamento.
- Entre as placas, ela é igual à corrente do fio. Com campo constante, é zero.
- Gauss: cargas criam $\vec{E}$. Gauss do magnetismo: não há polo sozinho, fluxo zero em caixa fechada.
- Faraday: $\vec{B}$ que muda cria $\vec{E}$. Ampère e Maxwell: corrente e $\vec{E}$ que muda criam $\vec{B}$.
- Os dois campos se sustentam e viajam a $1/\sqrt{\mu_0 \varepsilon_0}$, a velocidade da luz.

## Fontes {#fontes}

- Halliday, Resnick e Walker, *Fundamentos de física*, v. 3, 9. ed., LTC, 2009, capítulo 32: seções 32-2 (lei de Gauss para campos magnéticos), 32-3 (campos magnéticos induzidos), 32-4 (corrente de deslocamento) e 32-5 (equações de Maxwell). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/hrw9/details.html)
- Liao, Dourmashkin e Belcher, notas de aula do MIT 8.02, capítulo 13, Maxwell's Equations and Electromagnetic Waves: 13.1 (corrente de deslocamento), 13.2 (Gauss para o magnetismo), 13.3 (as quatro equações) e 13.4 (ondas planas). [PDF](https://web.mit.edu/8.02t/www/802TEAL3D/visualizations/coursenotes/modules/guide13.pdf)
- Ling, Moebs e Sanny, *University Physics*, v. 2, OpenStax, 2016, [seção 16.1](https://openstax.org/books/university-physics-volume-2/pages/16-1-maxwells-equations-and-electromagnetic-waves). Para ler outra explicação.
