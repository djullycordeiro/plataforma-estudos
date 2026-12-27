---
de: Eletromag
assunto: Indução de Faraday
resumo: Como um campo magnético que muda cria tensão em uma espira, de que tamanho ela é e para que lado vai a corrente.
conferida: 2026-12-26
---

## O carregador sem fio {#problema}

O celular carrega em cima de uma base, sem fio nenhum entre os dois. Na base há uma bobina. No celular, outra. A corrente da primeira cria um campo magnético que atravessa a segunda, e aparece corrente nela também.

Mas um ímã parado ao lado de um fio não acende lâmpada nenhuma. O segredo está em uma palavra: a corrente da base **muda** o tempo todo, e o campo muda junto. Só o que muda cria corrente.

## Fluxo magnético {#fluxo}

Primeiro, é preciso medir quanto campo atravessa a espira. É a mesma ideia do [fluxo elétrico](eletromag/gauss#fluxo).

::: formula Fluxo magnético {#formula-do-fluxo}
$$ \Phi = \int \vec{B} \cdot d\vec{A} = B\,A \cos\theta $$
representa: Quanto campo atravessa a espira. Pense em chuva passando por um aro: depende da força da chuva, do tamanho do aro e da inclinação dele.
letras:
- $\Phi$ | fluxo | weber, Wb, igual a T·m²
- $B$ | campo magnético | T
- $A$ | área da espira | m²
- $\theta$ | ângulo entre o campo e a **perpendicular** à espira | graus
usar: Com campo uniforme e espira plana, use $BA\cos\theta$.
condicoes: Se o campo muda de um ponto para outro, corte a área em faixas onde ele é igual, e integre $B\,dA$.
reconhecer: “Fluxo através da espira”, “espira ao lado de um fio longo”.
relacoes: É o primeiro passo de toda questão de indução. O fluxo muda de três jeitos: muda o campo, muda a área ou muda o ângulo.
:::

## A lei de Faraday {#faraday}

Ligue uma bobina a um medidor e aproxime um ímã. Com o ímã parado, o medidor marca zero, mesmo que o ímã seja forte. Entrando, há corrente. Saindo, há corrente no sentido contrário. Mais depressa, mais corrente. O que importa não é o fluxo, e sim a **rapidez com que ele muda**.

::: formula Lei de Faraday {#lei-de-faraday}
$$ \varepsilon = -N\,\frac{d\Phi}{dt} $$
representa: A fem que aparece na bobina, como se houvesse uma bateria dentro do fio.
letras:
- $\varepsilon$ | fem induzida | V
- $N$ | número de voltas | sem unidade
- $\Phi$ | fluxo em **uma** volta | Wb
- $t$ | tempo | s
usar: Escreva o fluxo como função do tempo e derive. Se só há valores do começo e do fim, use $N\,\Delta\Phi/\Delta t$, que dá a fem média.
condicoes: Qualquer motivo para a mudança. O sinal de menos fala do sentido, que se acha com a [lei de Lenz](#lenz).
reconhecer: “Campo que varia com o tempo”, “corrente induzida”, “fem na bobina”.
relacoes: Com a fem, o resto é [circuito](eletromag/circuitos#ohm): $I = \varepsilon/R$, $P = \varepsilon^2/R$.
:::

::: confira
Uma espira de 50 cm² tem resistência de 0,20 Ω. Com que rapidez o campo perpendicular a ela precisa mudar para criar 0,10 A?
resposta:
**4,0 T/s.** A fem necessária é $0,20 \cdot 0,10 = 0,020$ V. A área não muda, então $\varepsilon = A\,\frac{dB}{dt}$, e $\frac{dB}{dt} = \frac{0,020}{50 \times 10^{-4}} = 4,0$ T/s.
:::

## Para que lado: a lei de Lenz {#lenz}

A corrente induzida também cria um campo. Esse campo sempre tenta **impedir a mudança** do fluxo. Não é teimosia, é conservação da energia: se a corrente ajudasse a mudança, o fluxo cresceria sozinho, a corrente também, e a energia sairia do nada.

![À esquerda, um ímã se aproxima da espira, e o campo induzido aponta contra ele. À direita, o ímã se afasta, e o campo induzido aponta para o ímã](lenz.svg "Chegando, a espira empurra o ímã. Indo embora, ela puxa.")

Siga quatro passos:

1. Para onde aponta o campo que atravessa a espira?
2. O fluxo está crescendo ou diminuindo?
3. **Crescendo**, o campo induzido é contrário ao campo. **Diminuindo**, é no mesmo sentido.
4. Mão direita: o polegar no campo **induzido**, e os dedos mostram a corrente.

::: cuidado Contra a mudança, e não contra o campo
O erro mais comum é sempre pôr o campo induzido ao contrário do campo de fora. Se o fluxo diminui, a corrente **ajuda** o campo, para segurar o que está sumindo.
:::

::: confira
Um campo entra na página e está ficando mais fraco. Em que sentido vai a corrente em uma espira deitada na página?
resposta:
**Horário.** O fluxo que entra está diminuindo, então o campo induzido também entra, para compensar. Polegar para dentro da página, dedos no sentido do relógio.
:::

## A barra que desliza {#barra}

![Uma barra desliza para a direita sobre dois trilhos ligados por um resistor, em um campo que entra na página](trilhos.svg "A área do circuito cresce, e o fluxo que entra cresce junto.")

Uma barra de comprimento $L$ anda com velocidade $v$ sobre dois trilhos, em um campo $B$ perpendicular a tudo. Há dois jeitos de achar a fem, e eles concordam.

**Pelo fluxo.** Com a barra a uma distância $x$ do resistor, $\Phi = B L x$. Só o $x$ muda, e a derivada dele é a velocidade: $\varepsilon = B L v$.

**Pela força.** As cargas dentro da barra andam com ela, então sentem a [força magnética](eletromag/forca-magnetica#forca-na-carga) $qvB$, ao longo da barra. O trabalho em cada coulomb, de uma ponta à outra, é $vB \cdot L$. É a mesma fem.

::: formula Barra em movimento {#fem-de-movimento}
$$ \varepsilon = B\,L\,v $$
representa: A tensão entre as pontas de um condutor que corta um campo magnético.
letras:
- $\varepsilon$ | fem | V
- $B$ | campo magnético | T
- $L$ | comprimento da barra que está dentro do circuito | m
- $v$ | velocidade da barra | m/s
usar: Em barras que deslizam ou caem, e em espiras que entram em um campo ou saem dele.
condicoes: Barra, velocidade e campo perpendiculares entre si.
reconhecer: “Barra sobre trilhos condutores”, “velocidade constante”, “força externa”.
relacoes: Se os trilhos se abrem em V, $L$ cresce com o tempo: use o comprimento daquele instante. Com a corrente, a barra sente uma força $ILB$ **contra** o movimento. Para manter a velocidade, alguém puxa com a mesma força, e a potência $Fv$ vira calor no resistor.
:::

## O campo elétrico induzido {#campo-induzido}

Na barra, quem empurra as cargas é a força magnética. Mas e na espira **parada**, com o campo mudando? Carga parada não sente força magnética. Só pode ser um campo **elétrico**. Esta é a descoberta mais funda de Faraday: um campo magnético que muda cria um campo elétrico em volta dele, com ou sem fio.

::: formula Campo elétrico induzido {#formula-do-campo-induzido}
$$ \oint \vec{E} \cdot d\vec{l} = -\frac{d\Phi}{dt} $$
representa: O campo elétrico, somado ao longo de uma volta fechada, é a fem dessa volta.
letras:
- $E$ | campo elétrico induzido | V/m
- $d\vec{l}$ | pedacinho do caminho | m
- $\Phi$ | fluxo magnético que atravessa a volta | Wb
usar: Quando a questão pede o campo elétrico, e não a corrente. Com um campo magnético uniforme em uma região redonda, siga um círculo: $E \cdot 2\pi r$ é igual à taxa do fluxo.
condicoes: Vale sempre. Só resolve a conta com simetria.
reconhecer: “Campo elétrico induzido a uma distância r do eixo do solenoide”.
relacoes: As linhas deste campo são **fechadas**, não começam nem terminam em cargas. Por isso não existe [potencial](eletromag/potencial) para ele. É uma das [equações de Maxwell](eletromag/maxwell).
:::

Dentro da região redonda, à distância $r$ do centro, o fluxo usa a área $\pi r^2$, e o campo é $E = \frac{r}{2}\,\frac{dB}{dt}$. Fora dela, o fluxo para de crescer com $r$, e $E$ cai com $1/r$.

## O gerador {#gerador}

Falta o terceiro jeito de mudar o fluxo: o ângulo. Gire uma espira com velocidade angular $\omega$ em um campo uniforme. O ângulo é $\theta = \omega t$, e o fluxo, $BA\cos\omega t$. Derive:

$$ \varepsilon = N B A\,\omega\,\sen(\omega t) $$

A fem vai e volta, trocando de sinal a cada meia volta. É a [corrente alternada](eletromag/alternada) da tomada. Em uma usina, a água ou o vapor fazem a espira girar.

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que usar |
|---|---|
| $B(t)$ com a espira parada | $NA\,\frac{dB}{dt}$ |
| campo invertido em um tempo $\Delta t$ | $\Delta\Phi = 2BA$, e a [fem média](#lei-de-faraday) |
| espira ao lado de um fio | integre o [campo do fio](eletromag/campo-de-fios#formula-do-fio) em faixas |
| campo que depende de $x$ e de $t$ | integre em $x$, depois derive em $t$ |
| barra em trilhos | [$BLv$](#fem-de-movimento) |
| espira que gira | [$NBA\omega\,\sen\omega t$](#gerador) |
| “qual o sentido da corrente” | os [quatro passos](#lenz) |
| “campo elétrico a uma distância $r$” | [o campo induzido](#formula-do-campo-induzido) |

## Exemplos resolvidos {#exemplos}

::: exemplo O campo que se inverte
Uma bobina de 250 voltas e 12 cm² tem resistência de 6,0 Ω. Um campo de 0,40 T, perpendicular a ela, se inverte em 0,20 s. Ache a fem média, a corrente e a carga que circula.
resolucao:
1. **A mudança do fluxo em uma volta.** Vai de $+BA$ a $-BA$. O tamanho da mudança é o **dobro**: $2BA = 2 \cdot 0,40 \cdot 12 \times 10^{-4} = 9,6 \times 10^{-4}$ Wb.
2. **A fem média.** $\varepsilon = \frac{250 \cdot 9,6 \times 10^{-4}}{0,20} = 1,2$ V.
3. **A corrente.** $I = 1,2/6,0 = 0,20$ A.
4. **A carga.** $q = I\,\Delta t = 0,20 \cdot 0,20 = 0,040$ C.

Faça a conta da carga com letras: $q = N\Delta\Phi/R$. O tempo sumiu. Se a inversão for mais rápida, a corrente é maior, mas dura menos, e a carga é a mesma.
:::

::: exemplo A espira ao lado do fio
Uma espira retangular está no mesmo plano de um fio longo. Os lados paralelos ao fio medem 20 cm e estão a 5,0 cm e a 15 cm dele. A corrente do fio cresce $2,0 \times 10^3$ A a cada segundo. Qual é a fem na espira?

![Um fio em pé à esquerda e, ao lado, uma espira retangular com uma faixa fina de largura dr à distância r do fio](espira-e-fio.svg "Na faixa toda, a distância ao fio é a mesma, e o campo também.")

resolucao:
1. **O campo não é uniforme.** Ele cai com a distância, $B = \frac{\mu_0 I}{2\pi r}$. Precisa integrar.
2. **Uma faixa** paralela ao fio, de altura $a = 20$ cm e largura $dr$, tem fluxo $B\,a\,dr$.
3. **O fluxo todo:**

   $$
   \begin{aligned}
   \Phi &= \int_{r_1}^{r_2} \frac{\mu_0 I}{2\pi r}\,a\,dr \\
     &= \frac{\mu_0 a}{2\pi}\,\ln\left( \frac{r_2}{r_1} \right) I
   \end{aligned}
   $$

4. **Derive no tempo.** Só a corrente muda:

   $$
   \begin{aligned}
   \varepsilon &= \frac{\mu_0 a}{2\pi}\,\ln\left( \frac{r_2}{r_1} \right) \frac{dI}{dt} \\
     &= 8,0 \times 10^{-5} \cdot \ln 3 \\
     &= 8,8 \times 10^{-5}\un{V}
   \end{aligned}
   $$

5. **O sentido.** Com a corrente do fio para cima, o campo na espira entra na página e está crescendo. O campo induzido **sai**, e a corrente na espira é anti-horária.
:::

::: exemplo Quem paga a conta de luz
Uma barra de 25 cm desliza a 4,0 m/s sobre trilhos ligados por um resistor de 0,50 Ω, em um campo de 0,80 T. Ache a corrente, a força para manter a velocidade e as potências.
resolucao:
1. **A fem.** $\varepsilon = BLv = 0,80 \cdot 0,25 \cdot 4,0 = 0,80$ V.
2. **A corrente.** $I = 0,80/0,50 = 1,6$ A.
3. **A força.** O campo freia a barra com $ILB = 1,6 \cdot 0,25 \cdot 0,80 = 0,32$ N. Para a velocidade não cair, puxe com 0,32 N.
4. **As potências.** Quem puxa gasta $Fv = 0,32 \cdot 4,0 = 1,3$ W. O resistor esquenta com $RI^2 = 0,50 \cdot 1,6^2 = 1,3$ W.

As duas são iguais: toda a energia do resistor veio de quem puxou a barra. É assim em qualquer gerador.
:::

::: exemplo Um campo que muda no espaço e no tempo
Uma espira quadrada de lado 20 cm tem um canto na origem e dois lados nos eixos $x$ e $y$. O campo, perpendicular a ela, é $B = 4,0\,x\,t^2$, em T, com $x$ em metros e $t$ em segundos. Qual é a fem em $t = 2,5$ s?
resolucao:
1. **Fixe o tempo e integre no espaço.** O campo só depende de $x$, então use faixas em pé, de altura $a$ e largura $dx$:

   $$
   \begin{aligned}
   \Phi &= \int_0^a 4,0\,x\,t^2\,a\,dx \\
     &= 4,0\,t^2\,a \cdot \frac{a^2}{2} = 2,0\,a^3 t^2
   \end{aligned}
   $$

2. **Troque o lado.** $a^3 = 0,20^3 = 0,0080$, e $\Phi = 0,016\,t^2$.
3. **Derive no tempo.** $\varepsilon = 0,032\,t$, em volts.
4. **O instante.** $\varepsilon = 0,032 \cdot 2,5 = 0,080$ V.

A ordem importa: primeiro o espaço, depois o tempo. E troque $t$ pelo número só **depois** de derivar. Se trocar antes, o fluxo vira uma constante, e a derivada dá zero.
:::

## Resumo {#resumo}

- Fluxo: $BA\cos\theta$, com o ângulo a partir da perpendicular. Campo desigual pede integral.
- Faraday: a fem é a rapidez com que o fluxo muda, vezes o número de voltas.
- Lenz: a corrente induzida se opõe à **mudança**. Fluxo crescendo, campo contrário. Diminuindo, campo igual.
- Barra em movimento: $BLv$. A força no fio freia a barra, e quem puxa paga a energia.
- Campo invertido: a mudança é o dobro, $2BA$.
- Um campo magnético que muda cria um campo elétrico de linhas fechadas, mesmo sem fio.

## Fontes {#fontes}

- Halliday, Resnick e Walker, *Fundamentos de física*, v. 3, 9. ed., LTC, 2009, capítulo 30: seções 30-2 e 30-3 (experimentos e lei de Faraday), 30-4 (lei de Lenz), 30-5 (indução e energia) e 30-6 (campos elétricos induzidos). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/hrw9/details.html)
- Liao, Dourmashkin e Belcher, notas de aula do MIT 8.02, capítulo 10, Faraday's Law of Induction: 10.1 (fluxo e Lenz), 10.2 (fem de movimento), 10.3 (campo elétrico induzido), 10.4 (geradores) e os exercícios resolvidos 10.9.1 (espira ao lado de um fio) e 10.9.3 (barra). [PDF](https://web.mit.edu/8.02t/www/802TEAL3D/visualizations/coursenotes/modules/guide10.pdf)
- Ling, Moebs e Sanny, *University Physics*, v. 2, OpenStax, 2016, seções [13.1](https://openstax.org/books/university-physics-volume-2/pages/13-1-faradays-law), [13.2](https://openstax.org/books/university-physics-volume-2/pages/13-2-lenzs-law), [13.3](https://openstax.org/books/university-physics-volume-2/pages/13-3-motional-emf) e [13.4](https://openstax.org/books/university-physics-volume-2/pages/13-4-induced-electric-fields). Para ler outra explicação.
- PhET, Universidade do Colorado, simulação da lei de Faraday, em português: passe o ímã pela bobina, devagar e depressa. [Abrir](https://phet.colorado.edu/pt_BR/simulations/faradays-law)
