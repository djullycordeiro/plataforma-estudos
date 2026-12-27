---
de: Eletromag
assunto: Circuitos RC e RL
resumo: Por que capacitores e indutores levam tempo para responder, e como saber o que acontece no começo, no fim e no meio.
conferida: 2026-12-26
---

## A luzinha que se apaga devagar {#problema}

Tire da tomada um carregador com uma luzinha acesa. Em muitos deles, ela não se apaga na hora: vai enfraquecendo. Dentro do carregador há um [capacitor](eletromag/capacitores) que ainda tem carga para dar.

Em um circuito só com resistores, tudo muda no instante em que você mexe na chave. Com um capacitor ou um indutor, o circuito **leva tempo**. Esta aula responde a duas perguntas: quanto tempo, e o que acontece no caminho.

## O capacitor que enche {#rc}

![Uma bateria, uma chave, um resistor e um capacitor, todos no mesmo caminho](rc.svg "Um circuito RC em série.")

Feche a chave com o capacitor vazio. Sem carga, ele não tem tensão, e a bateria inteira fica no resistor: a corrente é a maior possível, $V/R$. Conforme a carga chega, a tensão do capacitor sobe e **sobra menos para o resistor**. A corrente cai, e o capacitor enche cada vez mais devagar. É como encher um tanque por baixo: quanto mais cheio, mais a água de dentro empurra contra.

A [lei das malhas](eletromag/circuitos#malhas) diz isso com símbolos. A bateria é igual à queda no resistor mais a do capacitor, e a corrente é a rapidez com que a carga cresce, $i = dq/dt$:

$$ V = R\,\frac{dq}{dt} + \frac{q}{C} $$

É uma equação diferencial [separável](edo/separaveis#separar). Passe tudo de $q$ para um lado e o tempo para o outro, integre a partir de $q = 0$, e sai uma exponencial.

::: formula Capacitor carregando {#carga-do-capacitor}
$$
\begin{aligned}
q &= C V \left( 1 - e^{-t/RC} \right) \\
i &= \frac{V}{R}\,e^{-t/RC}
\end{aligned}
$$
representa: A carga, que sobe até o valor final $CV$, e a corrente, que começa em $V/R$ e some.
letras:
- $q$ | carga no instante $t$ | C
- $i$ | corrente no instante $t$ | A
- $V$ | tensão da bateria | V
- $R$ | resistência em série | Ω
- $C$ | capacitância | F
- $t$ | tempo desde que a chave fechou | s
usar: Quando a chave **liga** a bateria a um capacitor vazio.
condicoes: Capacitor vazio em $t = 0$, e tudo em uma malha só.
reconhecer: “Inicialmente descarregado”, “a chave é fechada em t = 0”.
relacoes: A tensão no capacitor é $q/C$, e a do resistor é $Ri$. Em qualquer instante, as duas somam $V$. A energia final é a da aula de [capacitores](eletromag/capacitores#formula-da-energia).
:::

::: formula Capacitor descarregando {#descarga}
$$ q = Q_0\,e^{-t/RC} $$
representa: A carga que ainda resta, caindo sempre pela mesma fração em tempos iguais.
letras:
- $q$ | carga no instante $t$ | C
- $Q_0$ | carga em $t = 0$ | C
- $R$ | resistência por onde ele descarrega | Ω
- $C$ | capacitância | F
usar: Quando um capacitor carregado é ligado só a resistores, sem bateria.
condicoes: Uma malha só. Com vários resistores, use o equivalente visto do capacitor.
reconhecer: “É ligado a um resistor”, “tempo para cair à metade”.
relacoes: A tensão e a corrente caem com a mesma exponencial. A energia depende de $q^2$, então cai com $e^{-2t/RC}$, mais depressa.
:::

## A constante de tempo {#constante}

O produto $RC$ tem unidade de segundos e se chama **constante de tempo**, $\tau$. É o relógio do circuito. Mais resistência deixa passar menos carga por segundo. Mais capacitância pede mais carga para encher. Os dois deixam tudo mais lento.

![A curva da carga sobe depressa no começo e vai se deitando perto do valor final. Em um tau, chega a 63 por cento](exponencial.svg "A cada τ, o que falta cai para pouco mais de um terço.")

| Tempo | Quanto já encheu | Quanto falta |
|---|---|---|
| $1\tau$ | 63% | 37% |
| $2\tau$ | 86% | 14% |
| $3\tau$ | 95% | 5% |
| $5\tau$ | 99,3% | 0,7% |

Em teoria, o capacitor nunca enche. Na prática, depois de $5\tau$ ninguém nota a diferença.

::: cuidado Para achar o tempo, isole a exponencial antes
Em $0,75 = 1 - e^{-t/\tau}$, passe o 1 primeiro: $e^{-t/\tau} = 0,25$. Só então aplique o logaritmo: $t = -\tau \ln 0,25$. O logaritmo de uma soma não se separa.
:::

## O indutor {#indutor}

Um **indutor** é uma bobina de fio. Se a corrente nela muda, o campo muda, e a [lei de Faraday](eletromag/inducao#lei-de-faraday) cria uma fem na própria bobina. Pela lei de Lenz, essa fem é contra a mudança. O indutor é a **inércia** do circuito: como um carrinho pesado, resiste para arrancar e resiste para parar.

::: formula Tensão no indutor {#lei-do-indutor}
$$ V_L = L\,\frac{di}{dt} $$
representa: Quanta tensão é preciso para mudar a corrente em um certo ritmo.
letras:
- $V_L$ | tensão no indutor | V
- $L$ | indutância, o quanto ele resiste à mudança | henry, H, igual a V·s/A
- $di/dt$ | rapidez com que a corrente muda | A/s
usar: Para escrever a lei das malhas com indutor, ou achar a taxa da corrente em um instante.
condicoes: Bobina ideal, sem resistência. Uma real se comporta como um indutor em série com um resistor.
reconhecer: “Taxa de variação da corrente”, “bobina de indutância L”.
relacoes: Corrente constante, tensão zero: o indutor vira um fio. Um solenoide de $N$ voltas, área $A$ e comprimento $\ell$ tem $L = \mu_0 N^2 A/\ell$. A letra $L$ também é usada para comprimento: veja a unidade.
:::

::: formula Energia do indutor {#energia-do-indutor}
$$ U = \frac{1}{2}\,L\,i^2 \qquad u = \frac{B^2}{2\mu_0} $$
representa: O trabalho para estabelecer a corrente, que fica guardado no campo magnético. A segunda é a energia em cada metro cúbico de campo.
letras:
- $U$ | energia | J
- $L$ | indutância | H
- $i$ | corrente naquele instante | A
- $u$ | energia por volume | J/m³
- $B$ | campo magnético | T
usar: Quando a questão pede a energia guardada na bobina ou no campo.
condicoes: Bobina com ar dentro, sem ferro.
reconhecer: “Energia armazenada no indutor”, “densidade de energia magnética”.
relacoes: É a irmã de $\frac{1}{2}CV^2$ e de $\frac{1}{2}mv^2$. A densidade é a irmã da do [campo elétrico](eletromag/capacitores#densidade).
:::

### A corrente que cresce {#rl}

Uma bateria, um resistor e um indutor em série. A lei das malhas fica $V = Ri + L\,\frac{di}{dt}$. Compare com a do capacitor: é a **mesma equação**, com outros nomes. A solução é a mesma curva.

::: formula Circuito RL {#formula-do-rl}
$$
\begin{aligned}
\text{ligando:} \quad i &= \frac{V}{R} \left( 1 - e^{-t/\tau} \right) \\
\text{desligando:} \quad i &= I_0\,e^{-t/\tau} \\
\tau &= \frac{L}{R}
\end{aligned}
$$
representa: A corrente subindo até $V/R$, ou caindo a partir de $I_0$ quando a bateria sai do circuito.
letras:
- $i$ | corrente no instante $t$ | A
- $V$ | tensão da bateria | V
- $R$ | resistência em série com o indutor | Ω
- $L$ | indutância | H
- $\tau$ | constante de tempo | s
- $I_0$ | corrente quando a bateria sai | A
usar: Chave e bobina com resistor.
condicoes: Uma malha só. Com vários resistores, ache o equivalente visto do indutor.
reconhecer: “Taxa inicial da corrente”, “corrente depois de duas constantes de tempo”.
relacoes: A taxa é a derivada: $\frac{di}{dt} = \frac{V}{L}\,e^{-t/\tau}$. No começo, ela vale $V/L$, seja qual for a resistência. Aqui, $R$ grande deixa o circuito mais **rápido**, ao contrário do RC.
:::

## Só o começo e o fim {#comeco-e-fim}

Muitas questões não pedem a curva: querem só o instante em que a chave fecha e o que sobra **muito tempo depois**. Para isso não precisa de exponencial. Basta saber o que cada peça não deixa mudar de repente:

- no capacitor, a **carga** não dá saltos, e a tensão também não;
- no indutor, a **corrente** não dá saltos.

| Peça | Logo depois de fechar a chave | Muito tempo depois |
|---|---|---|
| capacitor vazio | um fio, com tensão zero | um corte, sem corrente |
| indutor sem corrente | um corte, sem corrente | um fio, com tensão zero |

Um é o contrário do outro. Troque a peça pelo que ela imita, redesenhe, e resolva só com [resistores](eletromag/circuitos#equivalente).

::: confira
Uma bateria está ligada a um resistor em série com um capacitor. Muito tempo depois, qual é a corrente? E a tensão no capacitor?
resposta:
A corrente é **zero**: o capacitor cheio é um corte no fio. Sem corrente, o resistor não tem tensão, então o capacitor fica com a **tensão inteira** da bateria.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que usar |
|---|---|
| capacitor e resistor, com uma chave | $\tau = RC$ e a [carga](#carga-do-capacitor) ou a [descarga](#descarga) |
| indutor e resistor, com uma chave | $\tau = L/R$ e a [corrente](#formula-do-rl) |
| “taxa inicial da corrente” | $V/L$ |
| “tempo para atingir 90%” | isole a exponencial e use o logaritmo |
| “após duas constantes de tempo” | troque $t/\tau$ por 2 |
| “logo após” ou “muito tempo depois” | [a tabela](#comeco-e-fim), sem exponencial |
| energia na bobina ou no capacitor | $\frac{1}{2}Li^2$ ou $\frac{q^2}{2C}$, com o valor do instante |

## Exemplos resolvidos {#exemplos}

::: exemplo Quanto tempo até 9 volts
Um capacitor vazio de 10 µF é ligado a 12 V por um resistor de 100 kΩ. Ache a corrente inicial e o tempo até o capacitor chegar a 9,0 V.
resolucao:
1. **A constante de tempo.** $\tau = RC = 10^5 \cdot 10 \times 10^{-6} = 1,0$ s.
2. **A corrente inicial.** O capacitor vazio é um fio: $i = 12/10^5 = 1,2 \times 10^{-4}$ A.
3. **A tensão no tempo.** Divida a carga por $C$: $v = 12\,(1 - e^{-t/\tau})$.
4. **Iguale a 9,0 e isole a exponencial.** $1 - e^{-t/\tau} = 0,75$, então $e^{-t/\tau} = 0,25$.
5. **Logaritmo.** $t = -\tau \ln 0,25 = \tau \ln 4 = 1,4$ s.

Confira pela tabela: 75% fica entre $1\tau$, com 63%, e $2\tau$, com 86%. Faz sentido.
:::

::: exemplo Metade da energia
Um capacitor carregado descarrega em um resistor. Depois de quantas constantes de tempo resta metade da **energia**?
resolucao:
1. **A energia depende do quadrado da carga.** $U = \frac{q^2}{2C}$. Com $q = Q_0 e^{-t/\tau}$, $U = U_0\,e^{-2t/\tau}$.
2. **Metade.** $e^{-2t/\tau} = \frac{1}{2}$, então $\frac{2t}{\tau} = \ln 2$.
3. **O tempo.** $t = \frac{\ln 2}{2}\,\tau = 0,35\,\tau$.

A metade da **carga** leva o dobro, $0,69\,\tau$. Leia com atenção de qual das duas a questão fala.
:::

::: exemplo Uma bobina ligada à bateria
Uma bobina de 0,30 H e um resistor de 6,0 Ω são ligados em série a 12 V. Ache a taxa inicial da corrente, a corrente depois de $2\tau$, o tempo até 90% do valor final e a energia final.
resolucao:
1. **A constante de tempo.** $\tau = L/R = 0,30/6,0 = 0,050$ s.
2. **A taxa inicial.** Sem corrente, o resistor não tem tensão. A bateria inteira está na bobina: $\frac{di}{dt} = \frac{V}{L} = \frac{12}{0,30} = 40$ A/s.
3. **Depois de $2\tau$.** A corrente final é $12/6,0 = 2,0$ A. Então $i = 2,0\,(1 - e^{-2}) = 2,0 \cdot 0,865 = 1,7$ A.
4. **Até 90%.** $e^{-t/\tau} = 0,10$, e $t = \tau \ln 10 = 0,050 \cdot 2,30 = 0,12$ s.
5. **A energia.** $U = \frac{1}{2} \cdot 0,30 \cdot 2,0^2 = 0,60$ J.
:::

::: exemplo Abrir a chave
No circuito, a bateria é de 12 V, $R_1 = 4,0$ Ω e $R_2 = 8,0$ Ω. Ache a corrente em cada peça logo depois de fechar a chave e muito tempo depois. Então a chave é aberta. Que tensão aparece em $R_2$?

![Bateria, chave e R1 em série. Depois deles, R2 e uma bobina em paralelo](rl-chave.svg "R₂ e a bobina estão em paralelo.")

resolucao:
1. **Logo depois de fechar.** A bobina é um corte. Sobram $R_1$ e $R_2$ em série: $i = \frac{12}{4,0 + 8,0} = 1,0$ A nos dois, e zero na bobina.
2. **Muito tempo depois.** A bobina é um fio. Ela deixa $R_2$ em curto, e a corrente dele é zero. Só $R_1$ limita: $i = 12/4,0 = 3,0$ A, toda pela bobina.
3. **Ao abrir a chave.** A corrente da bobina não dá saltos: continua 3,0 A. Sem a bateria, o único caminho é por $R_2$.
4. **A tensão.** $V = 8,0 \cdot 3,0 = 24$ V, o dobro da bateria.

É por isso que desligar um motor da tomada pode soltar uma faísca. A bobina cria a tensão que for preciso para manter a corrente, e com um corte no fio, o caminho é o ar.
:::

## Resumo {#resumo}

- RC: $\tau = RC$. RL: $\tau = L/R$. A mesma curva: enche com $1 - e^{-t/\tau}$ e esvazia com $e^{-t/\tau}$.
- Em $1\tau$, 63%. Em $5\tau$, praticamente tudo.
- A carga do capacitor e a corrente do indutor não dão saltos.
- No começo, capacitor vazio é fio, e indutor é corte. No fim, é o contrário.
- Taxa inicial no RL: $V/L$.
- Energia: $q^2/2C$ no capacitor, $\frac{1}{2}Li^2$ no indutor. Ela cai duas vezes mais rápido na exponencial.
- Para achar o tempo: isole a exponencial, depois use o logaritmo.

## Fontes {#fontes}

- Halliday, Resnick e Walker, *Fundamentos de física*, v. 3, 9. ed., LTC, 2009, seção 27-9 (circuitos RC) e, no capítulo 30, 30-7 e 30-8 (indutores e autoindução), 30-9 (circuitos RL), 30-10 e 30-11 (energia no campo magnético). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/hrw9/details.html)
- Liao, Dourmashkin e Belcher, notas de aula do MIT 8.02, seção 7.6 (circuito RC, carga e descarga), no [capítulo 7](https://web.mit.edu/8.02t/www/802TEAL3D/visualizations/coursenotes/modules/guide07.pdf), e 11.2 a 11.4 (indutância, energia e circuitos RL), no [capítulo 11](https://web.mit.edu/8.02t/www/802TEAL3D/visualizations/coursenotes/modules/guide11.pdf).
- Ling, Moebs e Sanny, *University Physics*, v. 2, OpenStax, 2016, seções [10.5](https://openstax.org/books/university-physics-volume-2/pages/10-5-rc-circuits), [14.2](https://openstax.org/books/university-physics-volume-2/pages/14-2-self-inductance-and-inductors), [14.3](https://openstax.org/books/university-physics-volume-2/pages/14-3-energy-in-a-magnetic-field) e [14.4](https://openstax.org/books/university-physics-volume-2/pages/14-4-rl-circuits). Para ler outra explicação.
- PhET, Universidade do Colorado, simulação de circuitos com capacitores e indutores, em português: monte um RC com uma chave e veja o gráfico. [Abrir](https://phet.colorado.edu/pt_BR/simulations/circuit-construction-kit-ac)
