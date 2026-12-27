---
de: Eletromag
assunto: Força magnética e torque
resumo: Como um campo magnético empurra cargas e fios, para que lado, e por que uma espira com corrente gira.
conferida: 2026-12-26
---

## O motor do carrinho {#problema}

Dentro do motor de um carrinho de brinquedo há dois ímãs e uma bobina de fio. Os ímãs não encostam na bobina. Mesmo assim, ela gira quando passa corrente. Quem empurra?

Esta aula vai do menor para o maior. Primeiro, a força em **uma carga** que anda perto de um ímã. Depois, em **um fio**, que é uma fila de cargas andando. Por fim, em **uma espira**, que é um fio dobrado em volta. É ela que gira.

## Campo magnético {#campo}

Um ímã muda o espaço em volta dele: uma bússola colocada ali vira para uma certa direção. Esse é o **campo magnético**, $\vec{B}$. Como o [campo elétrico](eletromag/campo-eletrico#campo), ele é uma seta em cada ponto. A unidade é o tesla, T.

| Onde | Campo, em T |
|---|---|
| na superfície da Terra | $5 \times 10^{-5}$ |
| junto dos ímãs mais fortes | perto de 2 |
| eletroímãs supercondutores | 10 ou mais |

Muitas questões põem o campo apontando para você ou para longe de você. Pense em uma flecha. O símbolo ⊙ é a ponta dela, **saindo** da página. O ⊗ são as penas, **entrando** na página.

## A força em uma carga {#carga}

As experiências mostram quatro fatos:

- parada, a carga não sente o campo magnético;
- andando **na direção** do campo, também não;
- andando **atravessada**, sente a maior força, que cresce com a carga, a velocidade e o campo;
- a força é sempre **perpendicular** às duas setas, a da velocidade e a do campo.

Existe uma conta que cumpre os quatro de uma vez: o **produto vetorial**. Ele recebe duas setas e devolve uma terceira, perpendicular às duas. Se as duas são paralelas, o resultado é zero.

::: formula Força em uma carga {#forca-na-carga}
$$
\begin{aligned}
\vec{F} &= q\,\vec{v} \times \vec{B} \\
F &= |q|\,v\,B\,\sen\theta
\end{aligned}
$$
representa: O empurrão para o lado que o campo magnético dá em uma carga que se move. A primeira linha dá direção e tamanho. A segunda, só o tamanho.
letras:
- $F$ | força | N
- $q$ | carga, com o sinal dela | C
- $v$ | velocidade | m/s
- $B$ | campo magnético | T
- $\theta$ | ângulo entre $\vec{v}$ e $\vec{B}$ | graus
usar: Em uma carga sozinha: um elétron, um próton, um íon.
condicoes: Só há força se a carga anda, e se não anda na direção do campo.
reconhecer: “Um elétron entra em uma região com campo magnético”.
relacoes: A força elétrica, $q\vec{E}$, segue a linha do campo e age até em carga parada. A magnética faz o contrário nos dois pontos.
:::

### Para que lado {#mao-direita}

Use a **mão direita**:

1. Estique os dedos na direção de $\vec{v}$.
2. Feche os dedos para o lado de $\vec{B}$, pelo caminho mais curto.
3. O polegar mostra $\vec{v} \times \vec{B}$. Se a carga é **negativa**, a força é para o lado contrário.

![Três setas saindo do mesmo ponto: v para a direita, B para o fundo e F para cima, perpendicular às duas](mao-direita.svg "Os dedos vão de v até B. O polegar fica com a força em uma carga positiva.")

Quando as setas vêm em componentes, monte o determinante:

$$
\vec{v} \times \vec{B} =
\begin{vmatrix}
\hat{i} & \hat{j} & \hat{k} \\
v_x & v_y & v_z \\
B_x & B_y & B_z
\end{vmatrix}
$$

Ou multiplique termo a termo, com três resultados: $\hat{i} \times \hat{j} = \hat{k}$, $\hat{j} \times \hat{k} = \hat{i}$ e $\hat{k} \times \hat{i} = \hat{j}$. Trocar a ordem troca o sinal. Um vetor com ele mesmo dá zero.

::: confira
O campo entra na página. Um elétron anda para a direita. Para que lado ele é empurrado?
resposta:
Para **baixo**. Com $\vec{v}$ para a direita e $\vec{B}$ para dentro, o polegar aponta para cima. Essa seria a força em uma carga positiva. O elétron é negativo, então inverta.
:::

::: cuidado O campo magnético não acelera ninguém
A força é perpendicular ao movimento, então não faz trabalho. Ela desvia a carga, mas a rapidez e a energia cinética ficam iguais.
:::

## Carga dando voltas {#circulo}

Com $\vec{v}$ perpendicular a um campo uniforme, a força tem sempre o mesmo tamanho e aponta sempre para o lado do movimento. É a receita de um círculo. A força magnética faz o papel da centrípeta:

$$ q\,v\,B = \frac{m v^2}{r} $$

![Um campo que entra na página. A carga positiva gira em um sentido, e o elétron, em um círculo menor, no sentido contrário](orbita.svg "A força aponta sempre para o centro. Sinais contrários giram em sentidos contrários.")

::: formula Raio e período {#raio}
$$ r = \frac{m\,v}{q\,B} \qquad T = \frac{2\pi m}{q\,B} $$
representa: O tamanho do círculo e o tempo de uma volta.
letras:
- $r$ | raio do círculo | m
- $T$ | período, o tempo de uma volta | s
- $m$ | massa da partícula | kg
- $v$ | velocidade | m/s
- $q$ | carga, sem sinal | C
- $B$ | campo magnético | T
usar: Quando a carga entra atravessada em um campo uniforme.
condicoes: Se parte da velocidade está **ao longo** do campo, essa parte não muda, e o caminho vira uma hélice, como uma mola. No raio, use só a parte perpendicular.
reconhecer: “Descreve uma trajetória circular”, “raio da órbita”, “cíclotron”.
relacoes: O período não depende da velocidade. Quem anda mais depressa faz um círculo maior no mesmo tempo. O raio separa partículas pela massa, e é assim que funciona o espectrômetro de massa.
:::

### Com um campo elétrico junto {#seletor}

Se também há um campo elétrico, as duas forças se somam: $\vec{F} = q\,(\vec{E} + \vec{v} \times \vec{B})$. É a **força de Lorentz**.

Dá para montar os dois campos de forma que as forças puxem para lados contrários. Elas se anulam quando $qE = qvB$. Só passa reto quem tem $v = E/B$, qualquer que seja a carga ou a massa. É um **seletor de velocidades**.

### O efeito Hall {#hall}

Passe uma corrente por uma fita de metal, com um campo magnético perpendicular à fita. O campo empurra os elétrons para uma das beiradas. Eles se acumulam ali, e nasce um campo elétrico de uma beirada à outra. Ele cresce até equilibrar a força magnética: $E = vB$. Entre as beiradas aparece uma tensão $V = vBd$, em que $d$ é a largura da fita.

Essa tensão revela o que não se vê. O **sinal** dela mostra se quem anda são cargas positivas ou negativas. O **valor** dá a velocidade dos elétrons, e daí, com [$J = nev$](eletromag/corrente#formula-da-deriva), quantos elétrons livres existem no material.

## A força em um fio {#fio}

Em um pedaço de fio de comprimento $L$ e área $A$ há $nAL$ elétrons livres, todos com velocidade de deriva $v$. Some a força de todos, com o campo perpendicular ao fio:

$$ F = (nAL)\,e v B = \underbrace{(n e v A)}_{I}\,L B = I L B $$

::: formula Força em um fio {#forca-no-fio}
$$
\begin{aligned}
\vec{F} &= I\,\vec{L} \times \vec{B} \\
F &= I\,L\,B\,\sen\theta
\end{aligned}
$$
representa: A soma das forças em todas as cargas que andam dentro do fio.
letras:
- $F$ | força no fio | N
- $I$ | corrente | A
- $\vec{L}$ | seta do tamanho do fio, no sentido da corrente | m
- $B$ | campo magnético | T
- $\theta$ | ângulo entre o fio e o campo | graus
usar: Em um fio reto dentro de um campo uniforme.
condicoes: Se o campo muda ao longo do fio, some pedacinhos: $d\vec{F} = I\,d\vec{l} \times \vec{B}$.
reconhecer: “Que corrente faz o fio flutuar”, “barra apoiada em trilhos”.
relacoes: Os elétrons andam no sentido contrário e têm carga negativa. As duas trocas se cancelam, e a mão direita vale com o sentido da corrente. Depois disso, é um problema de forças como outro qualquer: some peso, normal e atrito.
:::

### Fio torto em campo uniforme {#fio-curvo}

Se o campo é uniforme, $I$ e $\vec{B}$ saem da integral. Sobra a soma dos pedacinhos $d\vec{l}$. Somar todos os passos de um caminho dá uma seta reta **do começo ao fim**. A forma do caminho não importa.

![Um fio em semicírculo, com corrente da esquerda para a direita, em um campo que entra na página. A força aponta para cima](semicirculo.svg "O semicírculo sente a mesma força que o fio reto tracejado, de comprimento 2R.")

Daí saem dois atalhos:

- um semicírculo de raio $R$, em um campo perpendicular ao plano dele, sente $F = I\,(2R)\,B$;
- uma espira **fechada** começa e termina no mesmo ponto, então a força total nela é **zero**.

## O torque em uma espira {#torque}

Se a força total é zero, por que a bobina gira? Porque as forças não estão na mesma linha. Olhe uma espira retangular de lado:

![Uma espira vista de lado, inclinada em um campo horizontal. Uma ponta é puxada para cima, e a outra, para baixo](espira-torque.svg "As duas forças são iguais e contrárias, mas agem em pontas diferentes. A espira gira até μ apontar para onde aponta B.")

Os dois lados de comprimento $a$ estão atravessados no campo. Cada um sente $F = IaB$, um para cima e outro para baixo. A distância entre as linhas das duas forças é $b\,\sen\theta$, em que $b$ é a largura da espira. O torque é a força vezes essa distância:

$$ \tau = IaB \cdot b\,\sen\theta = I\,(ab)\,B\,\sen\theta $$

O produto $ab$ é a **área**. O resultado vale para uma espira plana de qualquer formato, e cada volta de fio contribui com o mesmo tanto. Vale a pena juntar tudo o que é da espira em uma grandeza só:

::: formula Momento magnético {#momento}
$$ \mu = N\,I\,A $$
representa: O quanto a espira se comporta como um ímã. É uma seta perpendicular a ela.
letras:
- $\mu$ | momento magnético | A·m²
- $N$ | número de voltas | sem unidade
- $I$ | corrente | A
- $A$ | área de uma volta | m²
usar: É o primeiro passo de toda questão de torque ou de energia de espira.
condicoes: Espira plana.
reconhecer: “Momento de dipolo magnético”, “bobina de 50 voltas”.
relacoes: Para o sentido, feche os dedos da mão direita acompanhando a corrente. O polegar mostra $\vec{\mu}$.
:::

::: formula Torque e energia {#formula-do-torque}
$$
\begin{aligned}
\vec{\tau} &= \vec{\mu} \times \vec{B} \\
U &= -\vec{\mu} \cdot \vec{B}
\end{aligned}
$$
representa: O giro que o campo provoca e a energia da espira em cada posição. O campo tenta alinhar $\vec{\mu}$ com $\vec{B}$, como faz com a agulha de uma bússola.
letras:
- $\tau$ | torque, de tamanho $\mu B\,\sen\theta$ | N·m
- $U$ | energia, igual a $-\mu B \cos\theta$ | J
- $\mu$ | momento magnético | A·m²
- $B$ | campo magnético | T
usar: O torque, quando a questão fala em girar. A energia, quando ela pede o trabalho para virar a espira: $W = U_{\text{depois}} - U_{\text{antes}}$.
condicoes: Campo uniforme.
reconhecer: “Torque sobre a espira”, “trabalho necessário para girar a bobina”.
relacoes: São as fórmulas do [dipolo elétrico](eletromag/campo-eletrico#torque), com $\vec{\mu}$ no lugar de $\vec{p}$ e $\vec{B}$ no lugar de $\vec{E}$.
:::

::: cuidado O ângulo é com a seta, e não com o plano
$\theta$ fica entre o campo e $\vec{\mu}$, que é perpendicular à espira. Com o plano da espira **paralelo** ao campo, $\theta = 90°$ e o torque é máximo. Se o enunciado dá o ângulo entre o plano e o campo, use o que falta para 90°.
:::

Falta uma peça do motor. Quando $\vec{\mu}$ se alinha com o campo, o torque zera, e a bobina pararia ali. Então um contato giratório **inverte a corrente** nesse instante. $\vec{\mu}$ passa a apontar para o lado contrário, e a bobina dá mais meia volta. Isso se repete a cada meia volta.

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que usar |
|---|---|
| carga com velocidade em um campo | [$q\,\vec{v} \times \vec{B}$](#forca-na-carga) |
| círculo, raio, período | [$mv/qB$](#raio) |
| a carga passa sem desviar | [$v = E/B$](#seletor) |
| fio que flutua, barra em trilhos | [$ILB$](#forca-no-fio) no equilíbrio de forças |
| semicírculo ou fio torto, campo uniforme | o [fio reto](#fio-curvo) do começo ao fim |
| espira ou bobina, com número de voltas | [$NIA$](#momento), depois o [torque](#formula-do-torque) |
| trabalho para girar | a diferença de $-\vec{\mu} \cdot \vec{B}$ |
| o campo vem de outro fio | antes, o [campo dele](eletromag/campo-de-fios#fio-reto) |

## Exemplos resolvidos {#exemplos}

::: exemplo O fio que flutua
Um fio reto e horizontal tem 20 g em cada metro. Um campo de 0,50 T entra na página, perpendicular ao fio. Que corrente faz o fio flutuar, e para que lado?
resolucao:
1. **O sentido.** A força precisa apontar para cima. Teste a corrente para a direita: dedos para a direita, fechando para dentro da página, polegar para cima. Serve. A corrente vai para a **direita**.
2. **O equilíbrio.** A força magnética se iguala ao peso: $ILB = mg$.
3. **Isole a corrente.** Só importa a massa por comprimento:

   $$
   \begin{aligned}
   I &= \frac{m}{L} \cdot \frac{g}{B} \\
     &= \frac{0,020 \cdot 9,8}{0,50} = 0,39\un{A}
   \end{aligned}
   $$

O comprimento sumiu da conta: um pedaço maior pesa mais, mas também recebe mais força. Se o campo fosse o da Terra, $5 \times 10^{-5}$ T, a corrente seria dez mil vezes maior.
:::

::: exemplo Um próton com componentes
Um próton tem velocidade $\vec{v} = (2,0\,\hat{i} - 1,0\,\hat{j}) \times 10^6$ m/s em um campo $\vec{B} = 0,30\,\hat{j} + 0,20\,\hat{k}$, em T. Qual é a força?
resolucao:
1. **Multiplique termo a termo**, deixando o $10^6$ para o fim:

   - $2,0\,\hat{i} \times 0,30\,\hat{j} = 0,60\,\hat{k}$
   - $2,0\,\hat{i} \times 0,20\,\hat{k} = -0,40\,\hat{j}$, porque $\hat{i} \times \hat{k} = -\hat{j}$
   - $-1,0\,\hat{j} \times 0,30\,\hat{j} = 0$
   - $-1,0\,\hat{j} \times 0,20\,\hat{k} = -0,20\,\hat{i}$

2. **Junte.** O produto é $-0,20\,\hat{i} - 0,40\,\hat{j} + 0,60\,\hat{k}$, vezes $10^6$.
3. **Multiplique pela carga**, $1,6 \times 10^{-19}$ C. Em unidades de $10^{-14}$ N:

   $$ \vec{F} = -3,2\,\hat{i} - 6,4\,\hat{j} + 9,6\,\hat{k} $$

Confira pela perpendicularidade: $\vec{F} \cdot \vec{v}$ é proporcional a $(-3,2)(2,0) + (-6,4)(-1,0) = 0$. Se não desse zero, haveria um sinal trocado.
:::

::: exemplo A barra na rampa
Uma barra de 200 g está apoiada em dois trilhos lisos, inclinados de 30° e separados por 40 cm. O campo é vertical, de 0,50 T. Que corrente mantém a barra parada?

![Corte de uma rampa de 30 graus com a barra vista de ponta. O peso aponta para baixo, a normal é perpendicular à rampa, e a força magnética é horizontal](rampa.svg "A barra vista de ponta. O campo é vertical, então a força magnética é horizontal.")

resolucao:
1. **A direção da força.** Ela é perpendicular à barra e ao campo. A barra é horizontal, e o campo é vertical: a força é **horizontal**, e não ao longo da rampa.
2. **Projete ao longo da rampa**, onde a normal não aparece. O peso puxa para baixo com $mg\,\sen 30°$. A força magnética empurra para cima com $ILB \cos 30°$.
3. **Iguale e isole:**

   $$
   \begin{aligned}
   I &= \frac{mg \tan 30°}{B L} \\
     &= \frac{0,200 \cdot 9,8 \cdot 0,577}{0,50 \cdot 0,40} \\
     &= 5,7\un{A}
   \end{aligned}
   $$

Quem usa $ILB = mg\,\sen 30°$ supõe um campo perpendicular à rampa, e acha 4,9 A. Leia a direção do campo antes de projetar.
:::

::: exemplo Virar uma bobina
Uma bobina de 50 voltas e 20 cm² leva 2,0 A. A seta perpendicular a ela tem a direção $0,60\,\hat{i} + 0,80\,\hat{k}$, e o campo é $0,50\,\hat{k}$, em T. Ache o torque, a energia e o trabalho para deixar a bobina ao contrário do campo.
resolucao:
1. **O momento.** $\mu = NIA = 50 \cdot 2,0 \cdot 20 \times 10^{-4} = 0,20$ A·m². Com a direção, $\vec{\mu} = 0,12\,\hat{i} + 0,16\,\hat{k}$.
2. **O torque.** Só a parte em $\hat{i}$ sobrevive ao produto com $\hat{k}$:

   $$
   \begin{aligned}
   \vec{\tau} &= 0,12\,\hat{i} \times 0,50\,\hat{k} \\
     &= -0,060\,\hat{j}\un{N·m}
   \end{aligned}
   $$

3. **A energia.** O produto escalar usa só a parte em $\hat{k}$: $U = -0,16 \cdot 0,50 = -0,080$ J.
4. **O trabalho.** Ao contrário do campo, $U = +\mu B = +0,10$ J. Então $W = 0,10 - (-0,080) = 0,18$ J.

Faz sentido: a posição alinhada tem a menor energia, $-0,10$ J, e a contrária, a maior.
:::

## Resumo {#resumo}

- $\vec{F} = q\,\vec{v} \times \vec{B}$: perpendicular à velocidade e ao campo. Zero se a carga está parada.
- Mão direita: dedos de $\vec{v}$ para $\vec{B}$, polegar na força. Carga negativa inverte.
- A força magnética desvia, mas não muda a rapidez. Em campo uniforme, $r = mv/qB$.
- Fio: $\vec{F} = I\,\vec{L} \times \vec{B}$. Fio torto em campo uniforme vale o reto do começo ao fim.
- Espira fechada em campo uniforme: força total zero, torque $\vec{\mu} \times \vec{B}$, com $\mu = NIA$.
- Energia: $-\vec{\mu} \cdot \vec{B}$. O trabalho para girar é a diferença entre as duas posições.
- $\theta$ é medido a partir da seta perpendicular à espira.

## Fontes {#fontes}

- Halliday, Resnick e Walker, *Fundamentos de física*, v. 3, 9. ed., LTC, 2009, capítulo 28: seções 28-3 (definição de campo), 28-4 e 28-5 (campos cruzados e efeito Hall), 28-6 (carga em círculo), 28-8 (fio), 28-9 e 28-10 (torque e momento). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/hrw9/details.html)
- Liao, Dourmashkin e Belcher, notas de aula do MIT 8.02, capítulo 8, Introduction to Magnetic Fields: 8.2 (definição), 8.3 (fio, com o semicírculo), 8.4 (torque), 8.5 e 8.6 (cargas e aplicações) e os exercícios resolvidos 8.9.1 e 8.9.2, com barras. [PDF](https://web.mit.edu/8.02t/www/802TEAL3D/visualizations/coursenotes/modules/guide08.pdf)
- Ling, Moebs e Sanny, *University Physics*, v. 2, OpenStax, 2016, seções [11.2](https://openstax.org/books/university-physics-volume-2/pages/11-2-magnetic-fields-and-lines), [11.3](https://openstax.org/books/university-physics-volume-2/pages/11-3-motion-of-a-charged-particle-in-a-magnetic-field), [11.4](https://openstax.org/books/university-physics-volume-2/pages/11-4-magnetic-force-on-a-current-carrying-conductor) e [11.5](https://openstax.org/books/university-physics-volume-2/pages/11-5-force-and-torque-on-a-current-loop). Para ler outra explicação.
- PhET, Universidade do Colorado, simulação do ímã e da bússola, em português: ande com a bússola em volta do ímã e veja o campo. [Abrir](https://phet.colorado.edu/pt_BR/simulations/magnet-and-compass)
