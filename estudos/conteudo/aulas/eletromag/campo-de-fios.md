---
de: Eletromag
assunto: Campo de fios e espiras
resumo: Como achar o campo que uma corrente cria, somando pedacinhos com Biot-Savart ou usando a simetria com Ampère.
conferida: 2026-12-26
---

## A agulha que se mexeu {#problema}

Em 1820, Hans Christian Oersted descobriu que uma corrente em um fio mexe a agulha de uma bússola. Então não são só os ímãs: **corrente também cria campo magnético**.

Na aula de [força magnética](eletromag/forca-magnetica), o campo vinha pronto no enunciado. Agora você vai calcular o campo. Há dois caminhos:

- **Biot-Savart** soma o campo de cada pedacinho de fio. Funciona com qualquer formato, mas dá trabalho. É a lei de Coulomb do magnetismo.
- **Ampère** usa a simetria e resolve em uma linha, mas só em poucos formatos. É a lei de Gauss do magnetismo.

## Para que lado {#direcao}

O campo de um fio não aponta para o fio nem para longe dele. Ele **dá voltas** em torno do fio.

![À esquerda, um fio visto de ponta, com a corrente saindo da página e o campo em círculos. À direita, um fio em pé, com a corrente para cima e um círculo de campo em volta](circulos.svg "Polegar no sentido da corrente. Os dedos se fecham no sentido do campo.")

Aponte o **polegar** da mão direita no sentido da corrente. Os dedos, ao se fecharem, mostram para onde o campo gira. Em cada ponto, o campo é perpendicular à reta que vai do fio até o ponto.

Em uma espira, a mesma mão funciona ao contrário: os dedos acompanham a corrente, e o polegar mostra o campo no centro.

::: confira
Um fio deitado leva corrente para a direita. Para onde aponta o campo logo acima dele? E logo abaixo?
resposta:
Acima, o campo **sai** da página. Abaixo, ele **entra**. Com o polegar para a direita, os dedos vêm na sua direção por cima do fio e voltam para dentro da página por baixo.
:::

## Somar pedacinhos: Biot-Savart {#biot-savart}

Corte o fio em pedacinhos de comprimento $dl$. Cada um cria um campo pequeno, que enfraquece com o quadrado da distância, como na [lei de Coulomb](eletromag/campo-eletrico#lei-de-coulomb).

::: formula Lei de Biot-Savart {#lei-de-biot-savart}
$$
\begin{aligned}
d\vec{B} &= \frac{\mu_0}{4\pi}\,\frac{I\,d\vec{l} \times \hat{r}}{r^2} \\
dB &= \frac{\mu_0}{4\pi}\,\frac{I\,dl\,\sen\theta}{r^2}
\end{aligned}
$$
representa: O campo que um pedacinho do fio cria em um ponto. A segunda linha dá só o tamanho.
letras:
- $dB$ | campo do pedacinho | T
- $\mu_0$ | constante magnética, $4\pi \times 10^{-7}$ | T·m/A
- $I$ | corrente | A
- $d\vec{l}$ | o pedacinho, no sentido da corrente | m
- $r$ | distância do pedacinho ao ponto | m
- $\hat{r}$ | seta de tamanho 1, do pedacinho para o ponto | sem unidade
- $\theta$ | ângulo entre $d\vec{l}$ e $\hat{r}$ | graus
usar: Em fios finos de forma conhecida: retas, arcos, espiras.
condicoes: Corrente constante no tempo. A soma é de setas: antes de integrar, veja o que se cancela.
reconhecer: “O campo no ponto P”, com um desenho de retas e curvas.
relacoes: Um trecho **apontado para o ponto** tem $\theta$ igual a 0° ou 180°, e não cria campo ali. Isso apaga trechos inteiros em muitas questões.
:::

### Fio reto {#fio-reto}

![Um fio deitado e um ponto P abaixo dele. De P saem a perpendicular ao fio e as retas até as duas pontas, com os ângulos fi 1 e fi 2](fio-reto.svg "Os ângulos são medidos em P, a partir da perpendicular.")

No ponto P, a uma distância $d$ do fio, todos os pedacinhos criam campo na mesma direção. Basta somar os tamanhos. Em vez da posição $x$ no fio, use o ângulo $\phi$ que se vê de P:

- a posição é $x = d \tan\phi$, e o pedacinho, $dx = \frac{d}{\cos^2\phi}\,d\phi$;
- a distância é $r = \frac{d}{\cos\phi}$;
- o seno do ângulo com o fio é $\sen\theta = \cos\phi$.

Quase tudo se simplifica, e sobra uma integral fácil:

$$ B = \frac{\mu_0 I}{4\pi d} \int_{-\phi_1}^{\phi_2} \cos\phi\,d\phi $$

::: formula Campo de um fio reto {#formula-do-fio}
$$
\begin{aligned}
B &= \frac{\mu_0 I}{4\pi d}\,(\sen\phi_1 + \sen\phi_2) \\
B &= \frac{\mu_0 I}{2\pi d} \quad \text{(fio longo)}
\end{aligned}
$$
representa: O campo de um pedaço de fio reto e o de um fio muito comprido.
letras:
- $B$ | campo no ponto | T
- $I$ | corrente | A
- $d$ | distância do ponto à reta do fio, na perpendicular | m
- $\phi_1$, $\phi_2$ | ângulos da perpendicular até cada ponta | graus
usar: A de baixo, quando o fio é “longo” ou “infinito”. Os dois ângulos chegam a 90°, e a soma dos senos vira 2.
condicoes: Se a perpendicular cai fora do fio, o ângulo da ponta mais próxima entra com sinal negativo.
reconhecer: “Fio longo”, “espira quadrada”, “segmento de comprimento L”.
relacoes: Um fio que começa em frente ao ponto e segue até o infinito cria a metade do campo do fio longo.
:::

Veja a espira **quadrada**, de lado $a$. No centro, cada lado está a $d = a/2$ e tem os dois ângulos de 45°. Os quatro lados somam no mesmo sentido:

$$
\begin{aligned}
B &= 4 \cdot \frac{\mu_0 I}{4\pi\,(a/2)} \cdot \left( \frac{\sqrt{2}}{2} + \frac{\sqrt{2}}{2} \right) \\
  &= \frac{2\sqrt{2}\,\mu_0 I}{\pi a}
\end{aligned}
$$

### Arcos e espiras {#espiras}

No centro de um arco de raio $R$, todos os pedacinhos estão à mesma distância e perpendiculares a ela. Tudo sai da integral, menos o $dl$. A soma dos $dl$ é o comprimento do arco, $R\phi$.

No eixo de uma espira, fora do centro, o campo de cada pedacinho fica inclinado:

![Uma espira vista de lado e um ponto P no eixo dela. O campo de um pedacinho é inclinado, e só a parte ao longo do eixo sobra](eixo.svg "O pedacinho do lado oposto cancela a parte vertical. Sobra a parte ao longo do eixo.")

As partes perpendiculares ao eixo se cancelam aos pares. Sobra a fração $R/r$ de cada um. Com a volta inteira, de comprimento $2\pi R$:

$$ B = \frac{\mu_0 I}{4\pi r^2} \cdot 2\pi R \cdot \frac{R}{r}, \quad r^2 = R^2 + z^2 $$

::: formula Campo de arcos e espiras {#formula-da-espira}
$$
\begin{aligned}
B_{\text{centro}} &= \frac{\mu_0 I\,\phi}{4\pi R} \\
B_{\text{eixo}} &= \frac{\mu_0 I R^2}{2\,(R^2 + z^2)^{3/2}}
\end{aligned}
$$
representa: O campo no centro de um arco e o campo no eixo de uma espira inteira.
letras:
- $\phi$ | ângulo do arco | **radianos**
- $R$ | raio | m
- $z$ | distância do centro ao ponto, no eixo | m
- $I$ | corrente | A
usar: Volta inteira: $\phi = 2\pi$, e o campo no centro é $\frac{\mu_0 I}{2R}$. Meia volta dá a metade disso. Com $N$ voltas juntas, multiplique por $N$.
condicoes: A primeira só vale no centro. A segunda, só no eixo.
reconhecer: “Arco de raio R e ângulo”, “espira circular”, “no eixo da bobina”.
relacoes: Longe da espira, o campo cai com $1/z^3$, como o de um [dipolo](eletromag/campo-eletrico#dipolo-longe).
:::

Uma bobina de 20 voltas, raio de 6,0 cm e 3,0 A tem 0,63 mT no centro. No eixo, a 8,0 cm do centro, só 0,14 mT.

## A força entre dois fios {#entre-fios}

O primeiro fio cria um campo. O segundo está dentro dele e tem corrente, então sente [força](eletromag/forca-magnetica#forca-no-fio). Junte as duas fórmulas: $F = I_2 L B_1$, com $B_1 = \frac{\mu_0 I_1}{2\pi d}$.

::: formula Força entre fios paralelos {#forca-entre-fios}
$$ \frac{F}{L} = \frac{\mu_0\,I_1 I_2}{2\pi d} $$
representa: A força em cada metro de um dos fios. No outro, ela é igual e contrária.
letras:
- $F/L$ | força por comprimento | N/m
- $I_1$, $I_2$ | as duas correntes | A
- $d$ | distância entre os fios | m
usar: Em fios longos e paralelos. Com três ou mais, ache a força de cada um e some as setas.
condicoes: Fios muito mais compridos que a distância entre eles.
reconhecer: “Força por unidade de comprimento”, “fios nos vértices de um triângulo”.
relacoes: Correntes no **mesmo** sentido se **atraem**. Em sentidos contrários, se repelem. É o contrário do que acontece com cargas.
:::

## Usar a simetria: Ampère {#ampere}

Dê uma volta em torno de um fio longo, sempre à distância $r$. O campo tem o mesmo tamanho no caminho todo e aponta para onde você anda. Multiplique o campo pelo caminho:

$$ B \cdot 2\pi r = \frac{\mu_0 I}{2\pi r} \cdot 2\pi r = \mu_0 I $$

O raio sumiu. Não é coincidência: o resultado é o mesmo para **qualquer volta fechada**, de qualquer formato.

::: formula Lei de Ampère {#lei-de-ampere}
$$ \oint \vec{B} \cdot d\vec{l} = \mu_0\,I_{\text{dentro}} $$
representa: Some o campo ao longo de uma volta fechada. O resultado só depende da corrente que atravessa essa volta.
letras:
- $\oint$ | soma em um caminho fechado, que você escolhe | sem unidade
- $B$ | campo ao longo do caminho | T
- $I_{\text{dentro}}$ | corrente que atravessa a área do caminho | A
usar: Quando a simetria garante um campo do mesmo tamanho no caminho todo. A integral vira $B$ vezes o comprimento.
condicoes: Corrente constante. A lei vale sempre, mas só **resolve** a conta em fio longo, fino ou grosso, cabo coaxial, solenoide e toroide.
reconhecer: “Fio longo de raio R”, “dentro do condutor”, “casca cilíndrica”, “toroide”.
relacoes: Na [lei de Gauss](eletromag/gauss#lei-de-gauss), você escolhe uma superfície e conta a carga de dentro. Aqui, escolhe uma volta e conta a corrente. Correntes contrárias se descontam. Com campo elétrico variável, falta [um termo](eletromag/maxwell#deslocamento).
:::

### Fio grosso {#fio-grosso}

O roteiro é sempre o mesmo:

1. Trace um círculo de raio $r$ que passe pelo ponto.
2. Ache a corrente que passa **dentro** do círculo.
3. Use $B = \frac{\mu_0 I_{\text{dentro}}}{2\pi r}$.

**Fora** do fio, a corrente inteira está dentro do círculo, e o fio grosso se comporta como um fino. **Dentro** dele, conta só uma parte. Se a corrente é igual no corte todo, essa parte é a razão das áreas, $r^2/R^2$:

$$ B = \frac{\mu_0}{2\pi r} \cdot I\,\frac{r^2}{R^2} = \frac{\mu_0 I\,r}{2\pi R^2} $$

![Gráfico do campo pela distância ao centro do fio: uma reta que sobe até o raio R e depois uma curva que desce](fio-grosso.svg "Dentro, o campo cresce em linha reta. Fora, cai com 1/r. O maior campo está na superfície.")

Se a densidade de corrente depende de $r$, a razão das áreas não serve. Some [anéis](eletromag/corrente#da-densidade) de 0 até $r$ para achar a corrente de dentro.

::: confira
Em um fio com corrente igual no corte todo, o campo a 2,0 mm do centro, dentro dele, é 0,20 mT. A 10 mm do centro, fora dele, é 0,16 mT. Qual é o raio do fio?
resposta:
**4,0 mm.** Fora, $I = \frac{2\pi r B}{\mu_0} = 8,0$ A. Dentro, isole $R^2 = \frac{\mu_0 I r}{2\pi B}$, que dá $1,6 \times 10^{-5}$ m². A raiz é $4,0 \times 10^{-3}$ m, entre as duas distâncias, como tinha que ser.
:::

### Cabo coaxial {#coaxial}

É um fio no centro com uma casca em volta. As duas correntes são iguais e em sentidos contrários. Entre o fio e a casca, o círculo só abraça o fio: $B = \frac{\mu_0 I}{2\pi r}$. **Fora** do cabo, as duas se descontam, a corrente de dentro é zero, e o campo também. É por isso que esse cabo não incomoda os aparelhos vizinhos.

Dentro da casca, a corrente do fio entra inteira, e a da casca, só a parte entre o raio de dentro e $r$.

### Solenoide e toroide {#solenoide}

![Um solenoide cortado ao meio. Em cima, a corrente sai da página, embaixo, entra. O campo dentro aponta para a direita](solenoide.svg "Só o lado de dentro do retângulo contribui: fora, o campo é quase zero.")

Enrole um fio em muitas voltas juntas. Dentro desse **solenoide**, os campos das voltas se somam, e o resultado é quase uniforme. Fora, quase nada. No retângulo do desenho, de lado $\ell$, passam $n\ell$ voltas: $B\ell = \mu_0\,(n\ell)\,I$. O $\ell$ some.

::: formula Solenoide e toroide {#formula-do-solenoide}
$$ B = \mu_0\,n\,I \qquad B = \frac{\mu_0 N I}{2\pi r} $$
representa: À esquerda, o campo dentro de um solenoide longo. À direita, dentro de um **toroide**, que é um solenoide dobrado como uma rosquinha.
letras:
- $n$ | voltas por metro, $N/L$ | 1/m
- $N$ | número total de voltas | sem unidade
- $I$ | corrente | A
- $r$ | distância ao centro da rosquinha | m
usar: Em bobinas compridas ou fechadas em anel.
condicoes: Solenoide comprido comparado com a largura, e ponto longe das pontas.
reconhecer: “Voltas por centímetro”, “solenoide ideal”, “toroide de raio interno e externo”.
relacoes: No solenoide, o campo não depende do lugar. No toroide, é mais forte na parte de dentro do anel. É a forma usual de criar um campo conhecido, e a base dos [indutores](eletromag/rc-rl#indutor).
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que usar |
|---|---|
| retas e arcos, campo em um ponto | [um trecho de cada vez](#lei-de-biot-savart), depois some |
| trecho apontado para o ponto | não cria campo ali |
| fio “longo” | [$\mu_0 I / 2\pi d$](#formula-do-fio) |
| dois ou mais fios | o campo de cada um, somado como [seta](eletromag/campo-eletrico#componentes) |
| centro ou eixo de espira | [a fórmula do arco ou a do eixo](#formula-da-espira) |
| fio grosso, $J(r)$, casca, cabo coaxial | [Ampère](#fio-grosso), com a corrente de dentro |
| solenoide, toroide | [voltas](#formula-do-solenoide) |
| força entre fios | [mesmo sentido atrai](#forca-entre-fios) |

## Exemplos resolvidos {#exemplos}

::: exemplo Dois arcos e duas retas
A espira do desenho tem dois semicírculos, de raios 4,0 cm e 8,0 cm, e leva 5,0 A. Ache o campo no centro P.

![Dois semicírculos com o mesmo centro P, ligados por dois trechos retos na linha de P. No arco de fora a corrente vai para a direita, no de dentro, para a esquerda](arcos.svg "Os trechos retos apontam para P.")

resolucao:
1. **As retas.** As duas estão na linha de P. Não contribuem.
2. **O arco de dentro.** $\phi = \pi$, então $B = \frac{\mu_0 I}{4a}$. Os dedos acompanham a corrente para a esquerda, por cima: o campo **sai** da página.
3. **O arco de fora.** $B = \frac{\mu_0 I}{4b}$. A corrente vai para a direita, por cima: o campo **entra**.
4. **Some com sinal.** Os sentidos são contrários:

   $$
   \begin{aligned}
   B &= \frac{\mu_0 I}{4} \left( \frac{1}{a} - \frac{1}{b} \right) \\
     &= 1,57 \times 10^{-6} \cdot (25 - 12,5) \\
     &= 2,0 \times 10^{-5}\un{T}
   \end{aligned}
   $$

O campo sai da página: o arco de dentro está mais perto e ganha. Se um dos arcos estivesse abaixo de P, os dois girariam no mesmo sentido, e os campos se somariam.
:::

::: exemplo Dois fios e um ponto
Dois fios longos, perpendiculares à página, estão a 8,0 cm um do outro. Os dois levam 10 A. No fio 1 a corrente sai, e no fio 2, entra. Ache o campo em P, 6,0 cm acima do fio 1.

![Fio 1 embaixo de P e fio 2 à direita. Em P, B1 aponta para a esquerda, B2, para cima e para a direita, e a soma, para cima e para a esquerda](dois-fios.svg "Cada campo é perpendicular à reta que liga o fio a P.")

resolucao:
1. **As distâncias.** P está a 6,0 cm do fio 1. Do fio 2, a $\sqrt{6,0^2 + 8,0^2} = 10$ cm.
2. **Os tamanhos.** $B_1 = \frac{2 \times 10^{-7} \cdot 10}{0,060} = 33$ µT, e $B_2 = \frac{2 \times 10^{-7} \cdot 10}{0,10} = 20$ µT.
3. **As direções.** $\vec{B}_1$ é perpendicular à vertical: aponta para a esquerda. $\vec{B}_2$ é perpendicular à reta do fio 2 até P: aponta para cima e para a direita, com componentes $0,60$ e $0,80$.
4. **Some por componentes**, em µT: $B_x = -33 + 0,60 \cdot 20 = -21$ e $B_y = 0,80 \cdot 20 = 16$.
5. **O resultado.** $B = \sqrt{21^2 + 16^2} = 27$ µT, para a esquerda e 37° para cima.

O erro mais comum é somar $33 + 20$. Os campos são setas, e aqui elas nem estão na mesma linha.
:::

::: exemplo Corrente que cresce com o raio
Um fio longo de raio $R = 3,0$ mm tem densidade de corrente $J(r) = b\,r$, com $b = 2,0 \times 10^8$ A/m³. Ache o campo a 2,0 mm e a 6,0 mm do centro.
resolucao:
1. **A corrente até o raio $r$.** Some anéis:

   $$
   \begin{aligned}
   I_{\text{dentro}} &= \int_0^r (b\,r') \cdot 2\pi r'\,dr' \\
     &= \frac{2\pi b\,r^3}{3}
   \end{aligned}
   $$

2. **Dentro do fio**, com Ampère, $B = \frac{\mu_0}{2\pi r} \cdot \frac{2\pi b\,r^3}{3} = \frac{\mu_0 b\,r^2}{3}$. Aqui, $\mu_0 b = 251$. Em 2,0 mm:

   $$
   \begin{aligned}
   B &= \frac{251 \cdot (2,0 \times 10^{-3})^2}{3} \\
     &= 3,4 \times 10^{-4}\un{T}
   \end{aligned}
   $$

3. **Fora do fio**, conte a corrente toda, com $r = R$: $I = \frac{2\pi b R^3}{3} = 11,3$ A.
4. **Em 6,0 mm**, $B = \frac{2 \times 10^{-7} \cdot 11,3}{6,0 \times 10^{-3}} = 3,8 \times 10^{-4}$ T.

Dentro, este campo cresce com $r^2$, e não em linha reta: a corrente se concentra perto da beirada. Na superfície, as duas contas dão o mesmo valor, $7,5 \times 10^{-4}$ T. É um bom teste.
:::

::: exemplo O fio do meio
Três fios longos e paralelos estão no mesmo plano, a 10 cm um do outro. Da esquerda para a direita, levam 20 A para cima, 5,0 A para cima e 10 A para baixo. Que força age em cada metro do fio do meio?
resolucao:
1. **O da esquerda** tem corrente no mesmo sentido: atrai. Puxa para a **esquerda**, com

   $$
   \begin{aligned}
   \frac{F}{L} &= \frac{2 \times 10^{-7} \cdot 20 \cdot 5,0}{0,10} \\
     &= 2,0 \times 10^{-4}\un{N/m}
   \end{aligned}
   $$

2. **O da direita** tem corrente contrária: repele. Empurra também para a **esquerda**, com $\frac{2 \times 10^{-7} \cdot 10 \cdot 5,0}{0,10} = 1,0 \times 10^{-4}$ N/m.
3. **Some:** $3,0 \times 10^{-4}$ N/m, para a esquerda.

Com os fios em triângulo, os passos 1 e 2 são os mesmos. Só o 3 muda: as forças têm direções diferentes, e a soma é por componentes.
:::

## Resumo {#resumo}

- Polegar na corrente, dedos no campo. O campo dá voltas em torno do fio.
- Biot-Savart: some trechos. O que aponta para o ponto não conta.
- Fio longo: $\mu_0 I/2\pi d$. Centro da espira: $\mu_0 I/2R$. Arco: a fração da volta.
- Fios paralelos no mesmo sentido se atraem.
- Ampère: $\oint \vec{B} \cdot d\vec{l} = \mu_0 I_{\text{dentro}}$. Com simetria, $B$ sai da integral.
- Dentro do fio grosso, conta só a corrente até o raio $r$. Fora, a corrente toda.
- Solenoide: $\mu_0 n I$. Toroide: $\mu_0 N I/2\pi r$. Fora do cabo coaxial, zero.

## Fontes {#fontes}

- Halliday, Resnick e Walker, *Fundamentos de física*, v. 3, 9. ed., LTC, 2009, capítulo 29: seções 29-2 (campo de uma corrente), 29-3 (dois fios paralelos), 29-4 (lei de Ampère), 29-5 (solenoides e toroides) e 29-6 (bobina como dipolo). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/hrw9/details.html)
- Liao, Dourmashkin e Belcher, notas de aula do MIT 8.02, capítulo 9, Sources of Magnetic Fields: 9.1 (Biot-Savart), 9.2 (força entre fios), 9.3 (Ampère), 9.4 (solenoide), 9.10 (estratégias) e os exercícios resolvidos 9.11.1 a 9.11.6, com fio reto, arco, espira retangular e corrente que não é uniforme. [PDF](https://web.mit.edu/8.02t/www/802TEAL3D/visualizations/coursenotes/modules/guide09.pdf)
- Ling, Moebs e Sanny, *University Physics*, v. 2, OpenStax, 2016, seções [12.1](https://openstax.org/books/university-physics-volume-2/pages/12-1-the-biot-savart-law), [12.2](https://openstax.org/books/university-physics-volume-2/pages/12-2-magnetic-field-due-to-a-thin-straight-wire), com a descoberta de Oersted, [12.4](https://openstax.org/books/university-physics-volume-2/pages/12-4-magnetic-field-of-a-current-loop), [12.5](https://openstax.org/books/university-physics-volume-2/pages/12-5-amperes-law) e [12.6](https://openstax.org/books/university-physics-volume-2/pages/12-6-solenoids-and-toroids). Para ler outra explicação.
- PhET, Universidade do Colorado, simulação de ímãs e eletroímãs, em português: mude a corrente e as voltas da bobina e veja o campo. [Abrir](https://phet.colorado.edu/pt_BR/simulations/magnets-and-electromagnets)
