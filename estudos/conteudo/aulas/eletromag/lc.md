---
de: Eletromag
assunto: Oscilações em circuito LC
resumo: Como a energia passa do capacitor para o indutor e volta, em que ritmo, e o que a resistência faz com isso.
conferida: 2026-12-26
---

## Um balanço feito de fios {#problema}

Puxe um balanço para trás e solte. Ele desce, passa pelo ponto mais baixo com toda a velocidade, sobe do outro lado e volta. A altura vira velocidade, e a velocidade vira altura.

Agora carregue um capacitor, desligue a bateria e ligue as pontas dele a uma bobina, sem resistor. O que acontece? O capacitor se esvazia, mas **não para no zero**. Ele se carrega ao contrário, esvazia de novo, e isso se repete. É um balanço elétrico.

## A troca de energia {#troca}

Acompanhe uma volta completa, de duração $T$:

![Quatro quadros do circuito: capacitor cheio sem corrente, capacitor vazio com corrente máxima, capacitor cheio ao contrário, e corrente máxima no outro sentido](lc.svg "A energia passa do capacitor para o indutor e volta, duas vezes em cada período.")

| Instante | No capacitor | No indutor |
|---|---|---|
| 0 | carga máxima, toda a energia | corrente zero |
| $T/4$ | vazio | corrente máxima, toda a energia |
| $T/2$ | carga máxima, **ao contrário** | corrente zero |
| $3T/4$ | vazio | corrente máxima, no outro sentido |

Por que não para em $T/4$, com o capacitor vazio? Porque ali a corrente é máxima, e o indutor é a [inércia](eletromag/rc-rl#indutor) do circuito: não deixa a corrente sumir de repente. Ela continua, e carrega o capacitor do outro lado. O balanço passa do ponto mais baixo pelo mesmo motivo.

## A equação {#equacao}

Sem bateria e sem resistor, a lei das malhas só tem dois termos, e eles somam zero. A corrente é $i = dq/dt$, então a taxa dela é a segunda derivada da carga:

$$ L\,\frac{d^2 q}{dt^2} + \frac{q}{C} = 0 \quad \Rightarrow \quad \frac{d^2 q}{dt^2} = -\frac{1}{LC}\,q $$

Leia a equação em palavras: procuro uma função cuja segunda derivada é ela mesma, com um número negativo na frente. Seno e cosseno fazem isso. Derive $\cos(\omega t)$ duas vezes, e sai $-\omega^2 \cos(\omega t)$. Comparando os dois lados, $\omega^2 = \frac{1}{LC}$.

::: formula Frequência do circuito LC {#frequencia}
$$ \omega = \frac{1}{\sqrt{L C}} \qquad T = 2\pi\sqrt{L C} $$
representa: O ritmo natural da troca de energia e o tempo de uma volta completa.
letras:
- $\omega$ | frequência angular | rad/s
- $T$ | período | s
- $L$ | indutância | H
- $C$ | capacitância | F
usar: Em qualquer questão de circuito LC. Quase sempre é o primeiro passo.
condicoes: Resistência zero, ou bem pequena.
reconhecer: “Oscila”, “frequência natural”, “um capacitor carregado é ligado a um indutor”.
relacoes: A frequência em hertz é $f = \omega/2\pi$. É a mesma da [ressonância](eletromag/alternada#formula-da-ressonancia): uma fonte nesse ritmo empurra o balanço na hora certa. A carga inicial não muda o ritmo.
:::

::: formula Carga e corrente no tempo {#solucao}
$$
\begin{aligned}
q &= Q \cos(\omega t + \phi) \\
i &= -\omega Q\,\sen(\omega t + \phi)
\end{aligned}
$$
representa: A carga do capacitor e a corrente em cada instante.
letras:
- $q$ | carga no instante $t$ | C
- $i$ | corrente no instante $t$ | A
- $Q$ | maior carga | C
- $\phi$ | fase, que ajusta o começo | rad
- $\omega$ | frequência angular | rad/s
usar: Quando a questão dá ou pede uma função do tempo. Se o capacitor começa cheio e sem corrente, $\phi = 0$.
condicoes: Sem resistência.
reconhecer: “$q(t) = \ldots \cos(\ldots)$”, “corrente máxima”.
relacoes: O maior valor da corrente é o que multiplica o seno: $I = \omega Q$. Carga e corrente nunca são máximas juntas: quando uma está no pico, a outra é zero.
:::

### É a mesma conta da mola {#mola}

Uma massa presa a uma mola obedece a $\frac{d^2 x}{dt^2} = -\frac{k}{m}\,x$. É a mesma equação, com outras letras. Tudo o que vale para uma vale para a outra:

| Mola | Circuito LC |
|---|---|
| posição $x$ | carga $q$ |
| velocidade $v$ | corrente $i$ |
| massa $m$, que resiste a mudar de velocidade | indutância $L$, que resiste a mudar a corrente |
| dureza $k$ | $1/C$ |
| $\frac{1}{2} k x^2$ | $\frac{q^2}{2C}$ |
| $\frac{1}{2} m v^2$ | $\frac{1}{2} L i^2$ |

::: formula Energia do circuito LC {#energia}
$$ \frac{q^2}{2C} + \frac{1}{2}\,L i^2 = \frac{Q^2}{2C} = \frac{1}{2}\,L I^2 $$
representa: A soma das duas energias é a mesma em todos os instantes. Ela pode ser calculada no momento em que uma das duas tem tudo.
letras:
- $q$, $i$ | carga e corrente em um instante qualquer | C, A
- $Q$, $I$ | os maiores valores de cada uma | C, A
- $C$ | capacitância | F
- $L$ | indutância | H
usar: Para ligar carga e corrente **sem** passar pelo tempo, ou achar a corrente máxima.
condicoes: Sem resistência. Com ela, a soma diminui.
reconhecer: “Qual é a corrente quando a carga é metade da máxima”.
relacoes: É a conservação da energia, como na mola.
:::

::: confira
Em um circuito LC, a carga caiu para metade do valor máximo. Que fração da energia já está no indutor?
resposta:
**Três quartos.** A energia do capacitor depende do quadrado da carga: com metade da carga, ele tem $\frac{1}{4}$ da energia. O resto, $\frac{3}{4}$, está no indutor.
:::

## Com resistência {#amortecido}

Todo fio real tem resistência. Cada vez que a corrente passa, um pouco da energia vira calor, e a oscilação vai morrendo. A lei das malhas ganha um termo:

$$ L\,\frac{d^2 q}{dt^2} + R\,\frac{dq}{dt} + \frac{q}{C} = 0 $$

::: formula Oscilação amortecida {#formula-do-amortecido}
$$
\begin{aligned}
q &= Q\,e^{-Rt/2L} \cos(\omega' t + \phi) \\
\omega' &= \sqrt{\omega^2 - \left( \frac{R}{2L} \right)^2}
\end{aligned}
$$
representa: Um cosseno cuja altura encolhe com o tempo.
letras:
- $Q\,e^{-Rt/2L}$ | amplitude no instante $t$ | C
- $\omega'$ | frequência com resistência, um pouco menor | rad/s
- $\omega$ | frequência sem resistência, $1/\sqrt{LC}$ | rad/s
- $R$ | resistência | Ω
- $L$ | indutância | H
usar: Quando há $R$, $L$ e $C$ sem fonte.
condicoes: Resistência pequena: a conta dentro da raiz precisa dar positivo, $R < 2\sqrt{L/C}$.
reconhecer: “Oscilação amortecida”, “tempo para a amplitude cair à metade”.
relacoes: A energia depende do quadrado da carga, então cai com $e^{-Rt/L}$, duas vezes mais rápido no expoente. É uma [equação de segunda ordem](edo/homogenea), a mesma do amortecedor de um carro.
:::

![A carga oscila entre duas curvas que se fecham aos poucos](amortecido.svg "As linhas tracejadas são a amplitude. O ritmo quase não muda.")

O que acontece depende de quanto $R$ freia:

- **pouca resistência**, $R < 2\sqrt{L/C}$: oscila e morre aos poucos;
- **no limite**, $R = 2\sqrt{L/C}$: volta ao zero o mais depressa possível, sem oscilar;
- **muita resistência**: volta ao zero devagar, como um [RC](eletromag/rc-rl#descarga).

::: cuidado O 2 embaixo do R
No circuito RL, a corrente cai com $e^{-Rt/L}$. Aqui, a **amplitude** cai com $e^{-Rt/2L}$. O 2 vem de a energia ficar metade do tempo no capacitor, onde não há corrente para gastar. Quem cai com $e^{-Rt/L}$ é a **energia**.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que usar |
|---|---|
| capacitor carregado ligado a uma bobina | [$\omega = 1/\sqrt{LC}$](#frequencia) |
| corrente máxima | [$I = \omega Q$](#solucao), ou a [energia](#energia) |
| carga e corrente no mesmo instante | [conservação da energia](#energia) |
| “quanto tempo até o capacitor esvaziar” | $T/4$ |
| $q(t)$ pronta | leia $Q$ e $\omega$ direto dela |
| há um resistor e não há fonte | [oscilação amortecida](#formula-do-amortecido) |
| há uma fonte alternada | é a aula de [ressonância](eletromag/alternada#ressonancia) |

## Exemplos resolvidos {#exemplos}

::: exemplo Um balanço de 50 volts
Um capacitor de 8,0 µF é carregado a 50 V e ligado a um indutor de 20 mH. Ache a frequência, o tempo até o capacitor esvaziar pela primeira vez, a corrente máxima e a energia.
resolucao:
1. **A frequência angular.** $\omega = \frac{1}{\sqrt{0,020 \cdot 8,0 \times 10^{-6}}} = 2,5 \times 10^3$ rad/s. Em hertz, 398.
2. **O período.** $T = 2\pi/\omega = 2,5$ ms.
3. **O primeiro zero.** Um quarto do período: 0,63 ms.
4. **A corrente máxima.** $Q = CV = 400$ µC, e $I = \omega Q = 2500 \cdot 4,0 \times 10^{-4} = 1,0$ A.
5. **A energia.** $U = \frac{1}{2} C V^2 = 0,5 \cdot 8,0 \times 10^{-6} \cdot 50^2 = 10$ mJ.

Confira no indutor: $\frac{1}{2} L I^2 = 0,5 \cdot 0,020 \cdot 1,0^2 = 10$ mJ.
:::

::: exemplo Meio a meio
No circuito do exemplo anterior, quanto vale a carga quando a energia está dividida igualmente entre as duas peças? Quando isso acontece pela primeira vez?
resolucao:
1. **A condição.** O capacitor tem metade da energia: $\frac{q^2}{2C} = \frac{1}{2} \cdot \frac{Q^2}{2C}$.
2. **A carga.** $q = \frac{Q}{\sqrt{2}} = 0,71 \cdot 400 = 283$ µC.
3. **O instante.** O capacitor começa cheio, então $q = Q\cos\omega t$. É preciso $\cos\omega t = \frac{1}{\sqrt{2}}$, e $\omega t = \pi/4$.
4. **O tempo.** $\pi/4$ é um oitavo da volta: $t = T/8 = 0,31$ ms.

Metade da energia não é metade da carga, porque a energia depende do quadrado.
:::

::: exemplo Uma bobina de verdade
A bobina do primeiro exemplo tem 2,0 Ω. Em quanto tempo a amplitude cai à metade? O ritmo muda?
resolucao:
1. **A amplitude.** $e^{-Rt/2L} = \frac{1}{2}$, então $t = \frac{2L}{R}\ln 2$.
2. **O número.** $t = \frac{2 \cdot 0,020}{2,0} \cdot 0,693 = 14$ ms, uns cinco balanços e meio.
3. **O ritmo.** $\frac{R}{2L} = 50$ rad/s. Então $\omega' = \sqrt{2500^2 - 50^2} = 2499,5$ rad/s.

O ritmo é praticamente o mesmo. Para acabar com a oscilação, a resistência teria que chegar a $2\sqrt{L/C} = 100$ Ω.
:::

::: exemplo A função pronta
Em um circuito LC com $L = 5,0$ mH, a carga é $q = 3,0 \cos(1,0 \times 10^4\,t)$, em µC. Ache a capacitância, a corrente máxima e a energia.
resolucao:
1. **Leia a função.** $Q = 3,0$ µC e $\omega = 1,0 \times 10^4$ rad/s.
2. **A capacitância.** $C = \frac{1}{\omega^2 L} = \frac{1}{10^8 \cdot 5,0 \times 10^{-3}} = 2,0$ µF.
3. **A corrente máxima.** $I = \omega Q = 10^4 \cdot 3,0 \times 10^{-6} = 30$ mA.
4. **A energia.** $U = \frac{Q^2}{2C} = \frac{(3,0 \times 10^{-6})^2}{2 \cdot 2,0 \times 10^{-6}} = 2,3 \times 10^{-6}$ J.
:::

## Resumo {#resumo}

- Capacitor carregado e bobina trocam energia sem parar: um balanço elétrico.
- $\omega = 1/\sqrt{LC}$ e $T = 2\pi\sqrt{LC}$. A carga inicial não muda o ritmo.
- $q = Q\cos(\omega t + \phi)$ e $I = \omega Q$. Quando uma é máxima, a outra é zero.
- A soma $\frac{q^2}{2C} + \frac{1}{2}Li^2$ é constante sem resistência.
- É a conta da mola: $L$ é a massa, e $1/C$ é a dureza.
- Com resistência, a amplitude cai com $e^{-Rt/2L}$, e a energia, com $e^{-Rt/L}$.

## Fontes {#fontes}

- Halliday, Resnick e Walker, *Fundamentos de física*, v. 3, 9. ed., LTC, 2009, capítulo 31: seções 31-2 (oscilações LC em palavras), 31-3 (a analogia com a mecânica), 31-4 (em números) e 31-5 (oscilações amortecidas). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/hrw9/details.html)
- Liao, Dourmashkin e Belcher, notas de aula do MIT 8.02, capítulo 11: 11.5 (oscilações LC) e 11.6 (circuito RLC em série, sem fonte). [PDF](https://web.mit.edu/8.02t/www/802TEAL3D/visualizations/coursenotes/modules/guide11.pdf)
- Ling, Moebs e Sanny, *University Physics*, v. 2, OpenStax, 2016, seções [14.5](https://openstax.org/books/university-physics-volume-2/pages/14-5-oscillations-in-an-lc-circuit) e [14.6](https://openstax.org/books/university-physics-volume-2/pages/14-6-rlc-series-circuits). Para ler outra explicação.
- PhET, Universidade do Colorado, simulação de circuitos com capacitores e indutores, em português: carregue um capacitor e ligue a uma bobina. [Abrir](https://phet.colorado.edu/pt_BR/simulations/circuit-construction-kit-ac)
