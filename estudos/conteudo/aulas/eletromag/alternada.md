---
de: Eletromag
assunto: Corrente alternada e ressonância
resumo: O que capacitores e indutores fazem quando a tensão vai e volta, e por que um circuito prefere uma frequência.
conferida: 2026-12-26
---

## Uma estação entre muitas {#problema}

Na antena de um rádio chegam, juntos, os sinais de todas as estações da cidade. Você gira o botão, e só uma toca. Nos rádios antigos, o botão muda um capacitor. Como um capacitor, uma bobina e um pouco de resistência conseguem **escolher** um sinal?

A chave é a frequência. Cada estação faz a tensão ir e voltar em um ritmo próprio, e o circuito responde muito mais a um ritmo do que aos outros. Primeiro, veja o que cada peça faz sozinha.

## A tensão que vai e volta {#tensao}

A tensão de uma tomada é produzida por um [gerador que gira](eletromag/inducao#gerador). Ela segue um seno:

$$ v = V\,\sen(\omega t) $$

$V$ é o **pico**, o maior valor. O ritmo pode ser dito de três formas: a frequência $f$, em ciclos por segundo, ou hertz; o período $T = 1/f$, em segundos; e a frequência angular $\omega = 2\pi f$, em rad/s. As fórmulas desta aula usam $\omega$. A tomada brasileira tem 60 Hz, ou 377 rad/s.

::: formula Valor eficaz {#eficaz}
$$ V_{\text{ef}} = \frac{V}{\sqrt{2}} \qquad I_{\text{ef}} = \frac{I}{\sqrt{2}} $$
representa: A tensão constante que esquentaria um resistor tanto quanto esta tensão que vai e volta.
letras:
- $V_{\text{ef}}$, $I_{\text{ef}}$ | valores eficazes | V, A
- $V$, $I$ | valores de pico | V, A
usar: Para trocar entre os dois. Medidores e etiquetas mostram o eficaz.
condicoes: Tensão em forma de seno.
reconhecer: “Tensão eficaz”, “rms”, “amplitude da tensão”.
relacoes: Vem da média de $\sen^2$, que é $\frac{1}{2}$. Uma tomada de 127 V eficazes tem pico de 180 V.
:::

## Cada peça sozinha {#pecas}

Ligue cada peça, uma de cada vez, à fonte $v = V\,\sen(\omega t)$.

**Resistor.** $i = v/R$. Corrente e tensão sobem e descem juntas.

**Capacitor.** A carga acompanha a tensão, $q = Cv$, e a corrente é a derivada da carga:

$$ i = C\,\frac{dv}{dt} = \omega C V \cos(\omega t) $$

A corrente é máxima quando a tensão passa por zero, porque é ali que ela muda mais depressa. A corrente vem **antes** da tensão, um quarto de volta, ou 90°. Faz sentido: a carga precisa chegar para que haja tensão.

**Indutor.** É o contrário: $v = L\,\frac{di}{dt}$. Primeiro vem a tensão, depois a corrente cresce. A corrente fica 90° **atrasada**.

![Dois gráficos no tempo. No capacitor, o pico da corrente vem antes do pico da tensão. No indutor, vem depois](fases.svg "Rosa: corrente. Lilás: tensão. A distância entre os picos é um quarto do período.")

Nos dois, a corrente é proporcional à tensão. A divisão das duas faz o papel de uma resistência, mas depende da frequência:

::: formula Reatâncias {#reatancias}
$$ X_C = \frac{1}{\omega C} \qquad X_L = \omega L $$
representa: O quanto o capacitor e o indutor dificultam a corrente alternada.
letras:
- $X_C$ | reatância do capacitor | Ω
- $X_L$ | reatância do indutor | Ω
- $\omega$ | frequência angular da fonte, $2\pi f$ | rad/s
- $C$ | capacitância | F
- $L$ | indutância | H
usar: É o primeiro passo de toda questão de corrente alternada com $L$ ou $C$.
condicoes: Se o enunciado dá a frequência em hertz, multiplique por $2\pi$ antes.
reconhecer: “Reatância capacitiva”, “60 Hz”.
relacoes: O capacitor barra as frequências baixas e deixa passar as altas. O indutor faz o contrário. Com frequência zero, a da bateria, $X_C$ é infinita e $X_L$ é zero: é o [corte e o fio](eletromag/rc-rl#comeco-e-fim) da aula passada.
:::

## Os três em série {#rlc}

![Uma fonte alternada, um resistor, um indutor e um capacitor, em um só caminho](rlc.svg "A corrente é a mesma nas três peças.")

A corrente é uma só. As tensões não chegam ao pico juntas: a do indutor vem 90° adiantada em relação à corrente, e a do capacitor, 90° atrasada. Uma está em cima quando a outra está embaixo. Por isso os picos **não se somam** como números. Eles se somam como setas, chamadas **fasores**:

![O fasor do resistor aponta para a direita, o do indutor, para cima, e o do capacitor, para baixo. A soma é a diagonal, com ângulo fi](fasores.svg "O do indutor e o do capacitor se descontam. O resultado forma um triângulo retângulo com o do resistor.")

Pelo teorema de Pitágoras, $V^2 = (RI)^2 + (X_L I - X_C I)^2$. Ponha $I$ em evidência:

::: formula Impedância {#impedancia}
$$ Z = \sqrt{R^2 + (X_L - X_C)^2} \qquad I = \frac{V}{Z} $$
representa: A dificuldade total que o circuito oferece, e a corrente que resulta.
letras:
- $Z$ | impedância | Ω
- $R$ | resistência | Ω
- $X_L$, $X_C$ | reatâncias | Ω
- $V$, $I$ | tensão da fonte e corrente, as duas de pico ou as duas eficazes | V, A
usar: Para achar a corrente. Com ela, a tensão em cada peça é $RI$, $X_L I$ e $X_C I$.
condicoes: Peças em série. Se falta uma delas, tire o termo dela: em um circuito RC, $X_L = 0$, e em um RL, $X_C = 0$.
reconhecer: “RLC em série ligado a uma fonte alternada”.
relacoes: É a lei de Ohm da corrente alternada.
:::

::: formula Fase {#fase}
$$
\begin{aligned}
\tan\phi &= \frac{X_L - X_C}{R} \\
i &= I\,\sen(\omega t - \phi)
\end{aligned}
$$
representa: O quanto a tensão da fonte está adiantada em relação à corrente.
letras:
- $\phi$ | ângulo de fase | rad ou graus
- $X_L$, $X_C$ | reatâncias | Ω
- $R$ | resistência | Ω
- $\omega$ | frequência angular | rad/s
usar: Quando pedem a fase, a corrente no tempo, ou se o circuito é indutivo ou capacitivo.
condicoes: Fonte $v = V\,\sen(\omega t)$. Dentro do seno, $\phi$ precisa estar em radianos.
reconhecer: “Diferença de fase”, “escreva i(t)”, “a corrente está adiantada?”.
relacoes: $\phi$ positivo: ganha o indutor, circuito **indutivo**, corrente atrasada. $\phi$ negativo: ganha o capacitor, circuito **capacitivo**, corrente adiantada.
:::

::: cuidado A soma dos picos pode passar da fonte
Com uma fonte de 100 V, o indutor sozinho pode ter 160 V. Não há erro: enquanto ele está em +160 V, o capacitor está no lado negativo. A lei das malhas vale em cada **instante**, e não para os picos.
:::

## Ressonância {#ressonancia}

Aumente a frequência aos poucos. $X_L$ sobe e $X_C$ desce. Em algum ponto as duas ficam **iguais** e se cancelam. Sobra só o resistor: $Z = R$, a menor impedância possível, e a corrente chega ao máximo, $V/R$. Iguale as duas para achar o ponto:

$$ \omega L = \frac{1}{\omega C} \quad \Rightarrow \quad \omega^2 = \frac{1}{LC} $$

::: formula Frequência de ressonância {#formula-da-ressonancia}
$$ \omega_0 = \frac{1}{\sqrt{L C}} $$
representa: O ritmo em que o circuito responde mais.
letras:
- $\omega_0$ | frequência angular de ressonância | rad/s
- $L$ | indutância | H
- $C$ | capacitância | F
usar: Quando pedem a corrente máxima, ou o valor de $C$ ou de $L$ para “sintonizar”.
condicoes: Circuito em série. Em hertz, divida por $2\pi$.
reconhecer: “Corrente máxima”, “tensão e corrente em fase”, o pico de um gráfico.
relacoes: A resistência não aparece. Ela muda a **altura** e a **largura** do pico, e não o lugar. É a mesma frequência em que um [circuito LC](eletromag/lc#frequencia) oscila sozinho.
:::

![Gráfico da corrente pela frequência, com o pico no mesmo lugar para duas resistências. Com pouca resistência, o pico é alto e estreito](ressonancia.svg "À esquerda do pico, o circuito é capacitivo. À direita, indutivo.")

Agora dá para responder à pergunta do rádio. Girar o botão muda $C$, e com ele o lugar do pico. O sinal que está no pico cria uma corrente grande, e os outros, quase nenhuma. Com pouca resistência, o pico é estreito, e as estações vizinhas ficam de fora.

::: confira
Um circuito em série tem $X_L = 40$ Ω e $X_C = 90$ Ω. Para chegar à ressonância, a frequência precisa subir ou descer?
resposta:
**Subir.** O capacitor está ganhando. Com mais frequência, $X_C$ diminui e $X_L$ aumenta, até se igualarem.
:::

## Potência {#potencia}

O capacitor e o indutor guardam energia em uma parte do ciclo e devolvem na outra. Na média, não gastam nada. Só o **resistor** gasta.

::: formula Potência média {#potencia-media}
$$ P = V_{\text{ef}}\,I_{\text{ef}} \cos\phi = R\,I_{\text{ef}}^2 $$
representa: A energia por segundo que vira calor, na média de um ciclo.
letras:
- $P$ | potência média | W
- $V_{\text{ef}}$, $I_{\text{ef}}$ | valores eficazes | V, A
- $\cos\phi$ | fator de potência, igual a $R/Z$ | sem unidade
- $R$ | resistência | Ω
usar: Com valores de pico, ponha $\frac{1}{2}$ na frente: $P = \frac{1}{2} V I \cos\phi$.
condicoes: Média de um número inteiro de ciclos.
reconhecer: “Potência média”, “fator de potência”.
relacoes: Na ressonância, $\cos\phi = 1$ e a potência é máxima. Só com $L$ e $C$, $\cos\phi = 0$ e a potência é zero, mesmo com corrente.
:::

## Peças em paralelo {#paralelo}

Em paralelo, a **tensão** é a mesma, e quem está fora de fase são as **correntes**. Ache a corrente de cada ramo, $V/R$, $V/X_L$ e $V/X_C$, e some como setas:

$$ I = \sqrt{I_R^2 + (I_L - I_C)^2} $$

Com 120 V, um resistor de 60 Ω, um indutor de 40 Ω e um capacitor de 120 Ω em paralelo levam 2,0 A, 3,0 A e 1,0 A. A fonte fornece $\sqrt{2,0^2 + 2,0^2} = 2,8$ A, e não 6,0 A.

## Por que a tomada é alternada {#transformador}

Duas bobinas no mesmo núcleo de ferro formam um **transformador**. A primeira cria um fluxo que muda, e ele [induz](eletromag/inducao#lei-de-faraday) uma tensão na segunda. Como o fluxo por volta é o mesmo, a tensão é proporcional ao número de voltas: $\frac{V_2}{V_1} = \frac{N_2}{N_1}$. Com uma bateria isso não funciona, porque o fluxo não muda.

A energia viaja com tensão muito alta e corrente baixa, porque o fio esquenta com $RI^2$. Perto das casas, transformadores baixam a tensão.

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que usar |
|---|---|
| frequência em Hz | $\omega = 2\pi f$, sempre primeiro |
| R, L e C em série | [reatâncias](#reatancias), depois [Z](#impedancia), depois $I$ |
| só R e C, ou só R e L | as mesmas, sem o termo que falta |
| “adiantada”, “atrasada”, “escreva i(t)” | [a fase](#fase) |
| corrente máxima, em fase, sintonizar | [$\omega_0 = 1/\sqrt{LC}$](#formula-da-ressonancia) |
| um gráfico com pico | o lugar dá $LC$, e a altura dá $V/R$ |
| potência | [só o resistor](#potencia-media) |
| peças em paralelo | [some as correntes](#paralelo) como setas |

## Exemplos resolvidos {#exemplos}

::: exemplo As três peças em série
Uma fonte com pico de 100 V e $\omega = 500$ rad/s alimenta, em série, $R = 30$ Ω, $L = 0,16$ H e $C = 50$ µF. Ache a corrente, a fase, $i(t)$ e a potência média.
resolucao:
1. **As reatâncias.** $X_L = 500 \cdot 0,16 = 80$ Ω e $X_C = \frac{1}{500 \cdot 50 \times 10^{-6}} = 40$ Ω.
2. **A impedância.** $Z = \sqrt{30^2 + (80 - 40)^2} = 50$ Ω.
3. **A corrente de pico.** $I = 100/50 = 2,0$ A.
4. **A fase.** $\tan\phi = 40/30$, então $\phi = 53°$, ou 0,93 rad. É positivo: circuito indutivo, corrente atrasada.
5. **No tempo.** $i = 2,0\,\sen(500\,t - 0,93)$, em ampères.
6. **A potência.** $P = \frac{1}{2} \cdot 100 \cdot 2,0 \cdot \frac{30}{50} = 60$ W.

Confira as tensões: 60 V no resistor, 160 V no indutor e 80 V no capacitor. A soma simples dá 300 V. A soma de setas dá $\sqrt{60^2 + 80^2} = 100$ V, a fonte.
:::

::: exemplo Levar à ressonância
No circuito do exemplo anterior, em que frequência a corrente é máxima, e quanto ela vale? Sem mudar a fonte, que capacitor poria o circuito em ressonância?
resolucao:
1. **A ressonância.** $\omega_0 = \frac{1}{\sqrt{0,16 \cdot 50 \times 10^{-6}}} = 354$ rad/s, ou 56 Hz.
2. **A corrente.** $Z = R$, então $I = 100/30 = 3,3$ A.
3. **Mudando o capacitor.** Em 500 rad/s, $X_L = 80$ Ω. É preciso $X_C = 80$ Ω:

   $$ C = \frac{1}{\omega X_C} = \frac{1}{500 \cdot 80} = 25\un{µF} $$

A metade da capacitância, com o dobro da reatância. Faz sentido.
:::

::: exemplo Um RC na tomada
Um resistor de 100 Ω e um capacitor de 20 µF estão em série em uma tomada de 127 V eficazes e 60 Hz. Ache a corrente eficaz, a potência média e diga quem está adiantada, a corrente ou a tensão.
resolucao:
1. **A frequência angular.** $\omega = 2\pi \cdot 60 = 377$ rad/s.
2. **A reatância.** $X_C = \frac{1}{377 \cdot 20 \times 10^{-6}} = 133$ Ω. Não há indutor: $X_L = 0$.
3. **A impedância.** $Z = \sqrt{100^2 + 133^2} = 166$ Ω.
4. **A corrente eficaz.** $127/166 = 0,76$ A.
5. **A potência.** $P = 100 \cdot 0,765^2 = 58$ W.
6. **A fase.** $\tan\phi = -133/100$, e $\phi = -53°$. É negativo: a **corrente** está adiantada.

Quem não multiplica 60 por $2\pi$ acha $X_C = 833$ Ω, seis vezes maior.
:::

::: exemplo Ler o gráfico
O gráfico da corrente de um circuito RLC em série tem o pico de 4,0 A em $\omega = 2,0 \times 10^3$ rad/s. A fonte tem pico de 20 V, e o indutor, 10 mH. Ache $R$ e $C$.
resolucao:
1. **A altura do pico** dá a resistência. Na ressonância, $Z = R$, então $R = 20/4,0 = 5,0$ Ω.
2. **O lugar do pico** dá o produto $LC$. Isole $C$ em $\omega_0^2 = \frac{1}{LC}$:

   $$
   \begin{aligned}
   C &= \frac{1}{\omega_0^2 L} \\
     &= \frac{1}{4,0 \times 10^6 \cdot 0,010} = 25\un{µF}
   \end{aligned}
   $$

São duas informações do gráfico e duas incógnitas. Se a questão mostra duas curvas com o pico no mesmo lugar e alturas diferentes, só a resistência mudou.
:::

## Resumo {#resumo}

- Eficaz é o pico dividido por $\sqrt{2}$. Frequência em hertz vira $\omega = 2\pi f$.
- $X_L = \omega L$ e $X_C = 1/\omega C$. O capacitor adianta a corrente, e o indutor atrasa.
- Em série: $Z = \sqrt{R^2 + (X_L - X_C)^2}$, e $I = V/Z$. Os picos somam como setas.
- $\tan\phi = (X_L - X_C)/R$. Positivo é indutivo, negativo é capacitivo.
- Ressonância: $\omega_0 = 1/\sqrt{LC}$, com $Z = R$ e a corrente máxima.
- Só o resistor gasta: $P = V_{\text{ef}} I_{\text{ef}} \cos\phi$.
- Em paralelo, somam-se as correntes, também como setas.

## Fontes {#fontes}

- Halliday, Resnick e Walker, *Fundamentos de física*, v. 3, 9. ed., LTC, 2009, capítulo 31: seções 31-6 a 31-8 (corrente alternada e os três circuitos simples), 31-9 (RLC em série), 31-10 (potência) e 31-11 (transformadores). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/hrw9/details.html)
- Liao, Dourmashkin e Belcher, notas de aula do MIT 8.02, capítulo 12, Alternating-Current Circuits: 12.2 (circuitos simples), 12.3 (RLC em série, impedância e ressonância), 12.4 (potência e largura do pico), 12.5 (transformador) e os exercícios resolvidos 12.9.1 a 12.9.6. [PDF](https://web.mit.edu/8.02t/www/802TEAL3D/visualizations/coursenotes/modules/guide12.pdf)
- Ling, Moebs e Sanny, *University Physics*, v. 2, OpenStax, 2016, seções [15.1](https://openstax.org/books/university-physics-volume-2/pages/15-1-ac-sources), [15.2](https://openstax.org/books/university-physics-volume-2/pages/15-2-simple-ac-circuits), [15.3](https://openstax.org/books/university-physics-volume-2/pages/15-3-rlc-series-circuits-with-ac), [15.4](https://openstax.org/books/university-physics-volume-2/pages/15-4-power-in-an-ac-circuit) e [15.5](https://openstax.org/books/university-physics-volume-2/pages/15-5-resonance-in-an-ac-circuit). Para ler outra explicação.
- PhET, Universidade do Colorado, simulação de circuitos de corrente alternada, em português: monte um RLC e mude a frequência da fonte. [Abrir](https://phet.colorado.edu/pt_BR/simulations/circuit-construction-kit-ac)
