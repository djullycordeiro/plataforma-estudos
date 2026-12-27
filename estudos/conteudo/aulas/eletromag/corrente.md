---
de: Eletromag
assunto: Corrente e resistência
resumo: O que anda dentro de um fio, por que uns fios esquentam mais que outros e quanto cada resistor aguenta.
conferida: 2026-12-26
---

## Fio grosso, fio fino {#problema}

O fio do chuveiro é grosso. O do carregador do celular é fino. Os dois estão ligados à mesma tomada de 220 V. O que decide a grossura?

A resposta passa por três perguntas: quanta carga anda no fio, o quanto o material atrapalha e quanto calor isso solta. Esta aula responde uma de cada vez. A aula de [circuitos](eletromag/circuitos) usa os resultados para ligar várias peças.

## Corrente {#corrente}

Dentro de um metal, uma parte dos elétrons não está presa a nenhum átomo. Sem bateria, eles andam depressa para todos os lados, sem ir a lugar nenhum. Com uma bateria, aparece um campo elétrico dentro do fio, e todos ganham um pequeno arrasto na mesma direção. Esse arrasto é a **corrente**.

::: formula Corrente {#definicao}
$$ I = \frac{dq}{dt} $$
representa: Quanta carga atravessa um corte do fio a cada segundo.
letras:
- $I$ | corrente | ampère, A, igual a C/s
- $q$ | carga que passou pelo corte | coulomb, C
- $t$ | tempo | s
usar: Quando o enunciado dá carga e tempo, ou a carga como função do tempo. Com corrente constante, $q = I\,t$.
condicoes: O corte pode ser em qualquer lugar. Em um fio sem ramos, a corrente é a mesma em todos.
reconhecer: “Quantos elétrons passam”, “a carga varia como $q(t) = …$”.
relacoes: O sentido da corrente é o das cargas positivas, contrário ao dos elétrons. O mAh das baterias é carga: 1 mAh são 3,6 C.
:::

Para achar a carga a partir de uma corrente que muda, integre: $q = \int I\,dt$.

## Densidade de corrente {#densidade}

Os mesmos 10 A podem passar folgados por um cabo ou apertados por um fio de cabelo. O que o material sente é a corrente **por área**, a densidade de corrente $J$. Ela aponta na direção do campo elétrico.

![O corte circular de um fio, com um anel fino de raio r e largura dr](aneis.svg "Um anel fino. Nele todo, r é o mesmo, e J também.")

::: formula Corrente a partir da densidade {#da-densidade}
$$ I = \int J\,dA $$
representa: A corrente total, somando a de cada pedacinho do corte.
letras:
- $J$ | densidade de corrente | A/m²
- $dA$ | área de um pedacinho do corte | m²
usar: Se $J$ é igual no corte todo, vira $I = J A$. Se $J$ depende de $r$, corte em anéis, com $dA = 2\pi r\,dr$, e integre de 0 até o raio do fio.
condicoes: Corte perpendicular à corrente.
reconhecer: “A densidade de corrente é $J(r) = …$”, com o raio do fio.
relacoes: É a mesma ideia de somar a [carga espalhada](eletromag/campo-eletrico#carga-total) em um disco: cada anel tem comprimento $2\pi r$ e largura $dr$.
:::

::: cuidado J vezes a área, só se J for constante
Se $J$ muda com $r$, multiplicar $J(R)$ pela área do fio usa o valor da beirada para o fio inteiro. O anel de fora tem muito mais área que o do centro, então cada um pesa diferente. Só a integral faz essa conta.
:::

### A que velocidade eles andam {#deriva}

Um elétron que avança com velocidade $v$ percorre $v\,\Delta t$ no tempo $\Delta t$. Então, nesse tempo, atravessam o corte todos os elétrons que estavam em um cilindro de comprimento $v\,\Delta t$ atrás dele:

![Um pedaço de fio com elétrons. Os que estão a menos de v vezes delta t do corte vão atravessar](deriva.svg "Os elétrons do trecho marcado passam pelo corte no tempo Δt.")

O volume do trecho é $A\,v\,\Delta t$. Com $n$ elétrons por metro cúbico, a carga é $n\,e\,A\,v\,\Delta t$. Divida pelo tempo e pela área:

::: formula Velocidade de deriva {#formula-da-deriva}
$$ J = n\,e\,v $$
representa: A corrente por área é a quantidade de portadores vezes a carga de cada um vezes a velocidade do arrasto.
letras:
- $n$ | elétrons livres por volume | 1/m³
- $e$ | carga do elétron, $1,6 \times 10^{-19}$ | C
- $v$ | velocidade média do arrasto, a de deriva | m/s
usar: Para achar a velocidade dos elétrons, ou quantos deles há no material.
condicoes: Um tipo só de carga em movimento, como nos metais.
reconhecer: “Velocidade de deriva”, “elétrons de condução por volume”.
relacoes: A mesma fórmula aparece no [efeito Hall](eletromag/forca-magnetica#hall), que mede $n$.
:::

Em um fio de cobre de 2,5 mm² com 10 A, $J = 4,0 \times 10^6$ A/m². O cobre tem $8,5 \times 10^{28}$ elétrons livres por m³. A velocidade dá 0,29 **milímetro** por segundo: quase uma hora para andar um metro.

Então por que a lâmpada acende na hora? Porque ninguém espera o elétron da tomada chegar. O campo se espalha pelo fio quase na velocidade da luz, e os elétrons começam a andar todos juntos. É como uma mangueira já cheia: você abre a torneira, e a água sai logo na outra ponta.

## Resistência de um fio {#resistencia}

No caminho, os elétrons batem nos átomos e perdem energia. Alguns materiais atrapalham mais que outros. A **resistividade** mede isso: é o campo necessário para cada unidade de densidade de corrente, $\rho = E/J$.

Em um fio de comprimento $L$ e área $A$, a tensão é $V = E L$, e a corrente é $I = J A$. Dividindo uma pela outra:

::: formula Resistência de um fio {#fio}
$$ R = \frac{\rho\,L}{A} $$
representa: O quanto um pedaço de material dificulta a passagem. Um corredor comprido atrapalha, e um corredor largo ajuda.
letras:
- $R$ | resistência | ohm, Ω
- $\rho$ | resistividade do material | Ω·m
- $L$ | comprimento, na direção da corrente | m
- $A$ | área do corte que a corrente atravessa | m²
usar: Quando a questão fala do fio em si: material, comprimento, diâmetro.
condicoes: A grossura é a mesma do começo ao fim. Se ela muda, some fatias finas em série: $R = \int \frac{\rho\,dx}{A(x)}$.
reconhecer: “Fio de cobre de comprimento… e diâmetro…”, “o fio é esticado”.
relacoes: Dobrar o comprimento dobra $R$. Dobrar o **diâmetro** divide $R$ por 4, porque a área cresce com o quadrado. Alguns livros usam a condutividade, $\sigma = 1/\rho$.
:::

| Material, a 20 °C | Resistividade, em Ω·m |
|---|---|
| prata | $1,59 \times 10^{-8}$ |
| cobre | $1,72 \times 10^{-8}$ |
| alumínio | $2,82 \times 10^{-8}$ |
| tungstênio, dos filamentos | $5,6 \times 10^{-8}$ |
| nicromo, dos aquecedores | $1,0 \times 10^{-6}$ |
| silício puro | 640 |
| vidro | de $10^{10}$ a $10^{14}$ |

::: confira
Um fio é esticado até ficar com o dobro do comprimento. O volume não muda. Quanto vale a nova resistência?
resposta:
**Quatro vezes** a antiga. O comprimento dobrou. Como o volume é o mesmo, a área caiu pela metade. Em $\rho L/A$, as duas mudanças aumentam $R$: $2 \times 2 = 4$.
:::

### Com a temperatura {#temperatura}

Em um metal quente, os átomos vibram mais, e os elétrons batem mais vezes. A resistência sobe quase em linha reta:

::: formula Resistência e temperatura {#formula-da-temperatura}
$$ R = R_0\,\left[ 1 + \alpha\,(T - T_0) \right] $$
representa: A resistência de um metal em outra temperatura.
letras:
- $R$ | resistência na temperatura $T$ | Ω
- $R_0$ | resistência na temperatura $T_0$ | Ω
- $\alpha$ | coeficiente de temperatura do material | 1/°C
- $T$, $T_0$ | as duas temperaturas | °C
usar: Quando a questão dá duas temperaturas, ou pede a temperatura de um filamento.
condicoes: Metais. A linha reta é uma aproximação, pior quanto maior a diferença.
reconhecer: “Coeficiente de temperatura”, “filamento aceso”.
relacoes: No cobre, $\alpha = 0,0039$. No tungstênio, 0,0045. No silício é o contrário: esquentar solta mais elétrons, e a resistência **cai**.
:::

## A lei de Ohm {#ohm}

Sempre dá para dividir a tensão pela corrente e chamar o resultado de $R$. A **lei de Ohm** diz mais: em muitos materiais, esse resultado é o **mesmo para qualquer tensão**. O gráfico da corrente contra a tensão é uma reta.

![Dois gráficos de corrente por tensão. O do resistor é uma reta. O do filamento começa inclinado e vai se deitando](ohmico.svg "Um resistor comum obedece à lei. O filamento esquenta com a corrente, e a resistência dele sobe.")

Quem obedece se chama **ôhmico**. Um filamento e um diodo não são. Neles, $V = RI$ ainda serve para um ponto do gráfico de cada vez, mas não dá para usar em 220 V o valor de $R$ medido em 1,5 V.

## Potência e calor {#potencia}

A energia que os elétrons perdem nas batidas vira calor. A [potência](eletromag/circuitos#potencia) é $P = VI$, que em um resistor também se escreve $RI^2$ ou $V^2/R$. Escolha a forma pelo que é **igual** nas peças que você compara:

- **em série**, a corrente é a mesma: use $RI^2$, e a **maior** resistência esquenta mais;
- **em paralelo**, a tensão é a mesma: use $V^2/R$, e a **menor** resistência esquenta mais.

Energia é potência vezes tempo. A conta de luz usa o quilowatt-hora: 1 kWh é 1.000 W durante 3.600 s, ou $3,6 \times 10^6$ J.

### Quanto cada peça aguenta {#limite}

Todo resistor tem uma potência máxima. Acima dela, ele queima. Ela vira um limite de corrente ou de tensão:

::: formula Limites de um resistor {#formula-do-limite}
$$
\begin{aligned}
I_{\text{max}} &= \sqrt{\frac{P_{\text{max}}}{R}} \\
V_{\text{max}} &= \sqrt{P_{\text{max}}\,R}
\end{aligned}
$$
representa: A maior corrente e a maior tensão que o resistor suporta sem passar da potência máxima.
letras:
- $P_{\text{max}}$ | potência máxima do resistor | W
- $R$ | resistência dele | Ω
- $I_{\text{max}}$ | corrente máxima | A
- $V_{\text{max}}$ | tensão máxima | V
usar: Calcule o limite de **cada um**. Em série, todos têm a mesma corrente: vale o menor $I_{\text{max}}$. Em paralelo, todos têm a mesma tensão: vale o menor $V_{\text{max}}$.
condicoes: Resistores ôhmicos.
reconhecer: “Potência máxima que cada resistor pode dissipar” e “maior tensão que pode ser aplicada”.
relacoes: As duas saem de $P = RI^2$ e $P = V^2/R$, isolando $I$ e $V$.
:::

::: cuidado Não some as tensões máximas
Em série, chegar à tensão máxima de cada um exigiria correntes diferentes no mesmo fio. É impossível. Quem chega primeiro ao limite trava a corrente de todos.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que usar |
|---|---|
| carga e tempo, número de elétrons | [$I = dq/dt$](#definicao) |
| $J(r)$ e o raio do fio | [anéis](#da-densidade): $\int J\,2\pi r\,dr$ |
| velocidade dos elétrons | [$J = nev$](#formula-da-deriva) |
| material, comprimento e diâmetro | [$\rho L/A$](#fio), com a área em m² |
| fio esticado ou cortado | o volume não muda |
| duas temperaturas | [$1 + \alpha\,\Delta T$](#formula-da-temperatura) |
| potência máxima de cada resistor | [o menor limite](#formula-do-limite) manda |
| consumo, kWh | potência vezes tempo |

## Exemplos resolvidos {#exemplos}

::: exemplo A corrente se concentra no meio
Em um fio de raio $R = 1,0$ mm, a densidade de corrente é $J(r) = J_0\left(1 - \frac{r}{R}\right)$, com $J_0 = 6,0 \times 10^6$ A/m². Qual é a corrente?
resolucao:
1. **$J$ muda com $r$.** É máxima no centro e zero na beirada. Precisa de anéis.
2. **A corrente de um anel.** $dI = J(r) \cdot 2\pi r\,dr$.
3. **Some de 0 até $R$:**

   $$
   \begin{aligned}
   I &= 2\pi J_0 \int_0^R \left( r - \frac{r^2}{R} \right) dr \\
     &= 2\pi J_0 \left( \frac{R^2}{2} - \frac{R^2}{3} \right) \\
     &= \frac{\pi R^2 J_0}{3}
   \end{aligned}
   $$

4. **O número.** $I = \frac{\pi \cdot (1,0 \times 10^{-3})^2 \cdot 6,0 \times 10^6}{3} = 6,3$ A.

O resultado faz sentido: é um terço de $J_0 A$, que seria a corrente se o fio inteiro tivesse a densidade do centro.
:::

::: exemplo O fio do chuveiro
Um chuveiro de 5.500 W em 220 V fica a 15 m do quadro de luz. Compare o calor solto em um fio de cobre de 4,0 mm² e em um de 1,5 mm².
resolucao:
1. **A corrente.** $I = P/V = 5500/220 = 25$ A.
2. **O comprimento.** A corrente vai e volta: são 30 m de fio.
3. **As resistências.** Com 4,0 mm²:

   $$
   \begin{aligned}
   R &= \frac{1,72 \times 10^{-8} \cdot 30}{4,0 \times 10^{-6}} \\
     &= 0,13\un{Ω}
   \end{aligned}
   $$

   Com 1,5 mm², a mesma conta dá 0,34 Ω.
4. **O calor.** A corrente é praticamente a mesma nos dois casos, então use $RI^2$. Com 4,0 mm², $0,129 \cdot 25^2 = 81$ W. Com 1,5 mm², $0,344 \cdot 25^2 = 215$ W.
5. **Por metro.** São 2,7 W contra 7,2 W, dentro da parede e em menos metal.

É por isso que o fio do chuveiro é grosso. O carregador puxa menos de 1 A, e o calor depende do **quadrado** da corrente: para ele, o fio fino sobra. A escolha do fio de uma casa segue a norma, e não só esta conta.
:::

::: exemplo Quem queima primeiro
Três resistores, de 20 Ω, 50 Ω e 100 Ω, aguentam no máximo 5,0 W, 8,0 W e 25 W. Qual é a maior tensão que o conjunto suporta em série? E em paralelo?
resolucao:
1. **Em série, compare as correntes.** $\sqrt{5,0/20} = 0,50$ A, $\sqrt{8,0/50} = 0,40$ A e $\sqrt{25/100} = 0,50$ A.
2. **O menor manda:** 0,40 A, por causa do resistor de 50 Ω.
3. **A tensão.** $V = (20 + 50 + 100) \cdot 0,40 = 68$ V.
4. **Em paralelo, compare as tensões.** $\sqrt{5,0 \cdot 20} = 10$ V, $\sqrt{8,0 \cdot 50} = 20$ V e $\sqrt{25 \cdot 100} = 50$ V.
5. **O menor manda:** 10 V, por causa do resistor de 20 Ω.

Repare que quem limita a série não é o de menor potência. Confira com 0,40 A: as potências são 3,2 W, 8,0 W e 16 W, e só o de 50 Ω está no limite.
:::

::: exemplo A temperatura de um filamento
Uma lâmpada antiga, de 100 W em 220 V, tem filamento de tungstênio. Desligada, a 20 °C, a resistência dela é 40 Ω. Qual é a temperatura do filamento aceso? E a potência no instante em que se liga?
resolucao:
1. **A resistência acesa.** $R = V^2/P = 220^2/100 = 484$ Ω.
2. **A razão.** $R/R_0 = 484/40 = 12,1$.
3. **Isole a temperatura** em $R/R_0 = 1 + \alpha(T - T_0)$:

   $$
   \begin{aligned}
   T &= 20 + \frac{12,1 - 1}{0,0045} \\
     &\approx 2,5 \times 10^3\un{°C}
   \end{aligned}
   $$

4. **No instante de ligar**, o filamento ainda está frio: $P = 220^2/40 = 1,2 \times 10^3$ W.

Durante um instante, a lâmpada puxa doze vezes a potência normal. Por isso ela quase sempre queima na hora de acender.
:::

## Resumo {#resumo}

- $I = dq/dt$. No sentido das cargas positivas.
- $J$ é corrente por área. Se depende de $r$, some anéis de área $2\pi r\,dr$.
- Os elétrons andam devagar. O campo é que chega depressa.
- $R = \rho L/A$. Dobrar o diâmetro divide por 4. Esticar ao dobro multiplica por 4.
- Metal quente resiste mais. Lei de Ohm: $R$ igual para qualquer tensão.
- Calor: $RI^2$ em série, $V^2/R$ em paralelo.
- Com potências máximas, ache o limite de cada um. O menor manda.

## Fontes {#fontes}

- Halliday, Resnick e Walker, *Fundamentos de física*, v. 3, 9. ed., LTC, 2009, capítulo 26: seções 26-2 (corrente), 26-3 (densidade e velocidade de deriva), 26-4 (resistividade e temperatura), 26-5 e 26-6 (lei de Ohm) e 26-7 (potência). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/hrw9/details.html)
- Liao, Dourmashkin e Belcher, notas de aula do MIT 8.02, capítulo 6, Current and Resistance: 6.1 (corrente, densidade e deriva), 6.2 (lei de Ohm, com a tabela de resistividades), 6.3 (potência) e os exercícios resolvidos 6.5.1 a 6.5.5. [PDF](https://web.mit.edu/8.02t/www/802TEAL3D/visualizations/coursenotes/modules/guide06.pdf)
- Ling, Moebs e Sanny, *University Physics*, v. 2, OpenStax, 2016, seções [9.1](https://openstax.org/books/university-physics-volume-2/pages/9-1-electrical-current), [9.2](https://openstax.org/books/university-physics-volume-2/pages/9-2-model-of-conduction-in-metals), [9.3](https://openstax.org/books/university-physics-volume-2/pages/9-3-resistivity-and-resistance), [9.4](https://openstax.org/books/university-physics-volume-2/pages/9-4-ohms-law) e [9.5](https://openstax.org/books/university-physics-volume-2/pages/9-5-electrical-energy-and-power). Para ler outra explicação.
- PhET, Universidade do Colorado, simulação da resistência em um fio: mude o comprimento, a área e o material. [Abrir](https://phet.colorado.edu/pt_BR/simulations/resistance-in-a-wire)
