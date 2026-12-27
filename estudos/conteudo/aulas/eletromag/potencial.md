---
de: Eletromag
assunto: Potencial e trabalho
resumo: Como trocar a soma de vetores por uma soma de números, e quanto trabalho custa mover ou juntar cargas.
conferida: 2026-12-26
---

## Trocar vetores por números {#problema}

Quanto trabalho custa levar uma carga de um ponto A até um ponto B? Pela força, seria preciso acompanhar o caminho todo, somando um vetor que muda a cada passo.

Pense em subir uma montanha. O esforço contra a gravidade não depende da trilha, só da diferença de altura entre o começo e o fim. Se alguém já marcou a altura de cada ponto do mapa, a conta é uma subtração.

O **potencial elétrico** é essa marcação de altura para as cargas. É um número em cada ponto, sem direção. Com ele, trabalho vira subtração, e o campo de várias cargas vira uma soma simples.

## Trabalho e energia potencial {#trabalho}

Trabalho é energia que passa de um lugar para outro por meio de uma força. Se a força ajuda o movimento, o trabalho é positivo. Se atrapalha, é negativo.

A força elétrica é **conservativa**: o trabalho dela entre dois pontos não depende do caminho. Por isso dá para definir uma **energia potencial** $U$, guardada na posição das cargas, como na bola no alto da montanha. Quando a força elétrica faz trabalho positivo, ela gasta essa energia:

$$ W_{\text{campo}} = -\Delta U = -(U_B - U_A) $$

Agora imagine que **você** leva a carga devagar, sem acelerar. A sua força equilibra a elétrica o tempo todo. O seu trabalho é o contrário do trabalho do campo:

$$ W_{\text{agente}} = +\Delta U $$

::: cuidado De quem é o trabalho?
As duas contas diferem só no sinal, e é aí que mais se perde ponto. “Agente externo”, “quanto trabalho é preciso para”, “montar o arranjo”: é $+\Delta U$. “Trabalho realizado pelo campo” ou “pela força elétrica”: é $-\Delta U$.
:::

## Potencial: energia por coulomb {#potencial}

A energia depende da carga que você move. Separe a carga da conta, como na passagem de força para campo: a energia **por coulomb** só depende do lugar. Esse é o potencial, $V = U/q$. A unidade é o **volt**: 1 V é 1 J por coulomb.

::: formula Trabalho para mover uma carga {#mover}
$$ W_{\text{agente}} = q\,(V_B - V_A) $$
representa: O trabalho de quem leva a carga $q$, sem acelerar, de A até B. É a carga vezes a diferença de altura elétrica.
letras:
- $W$ | trabalho do agente externo | joule, J
- $q$ | a carga movida, **com o sinal** | C
- $V_A$ | potencial no ponto de partida | volt, V
- $V_B$ | potencial no ponto de chegada | V
usar: Sempre que os potenciais nos dois pontos são conhecidos ou fáceis de achar.
condicoes: Carga levada devagar, do repouso ao repouso. O campo é o das outras cargas, que ficam presas.
reconhecer: “Trabalho para levar”, “transportar em equilíbrio”, “trazer do infinito”.
relacoes: O trabalho do campo é o mesmo com o sinal trocado. Se a carga for solta, a energia vira movimento: $q(V_A - V_B) = \frac{1}{2}mv^2$, partindo do repouso.
:::

Só a **diferença** de potencial tem efeito. O zero é escolhido, como a altura do nível do mar. Para cargas em um pedaço limitado do espaço, a escolha comum é $V = 0$ no infinito, bem longe de tudo.

::: confira
Uma carga de −2,0 µC vai de um ponto a 10 V até um ponto a 60 V. Qual é o trabalho do agente externo?
resposta:
$W = -2,0 \times 10^{-6} \cdot (60 - 10) = -1,0 \times 10^{-4}$ J. Deu negativo porque uma carga negativa é puxada para o potencial maior. O agente precisa segurar, e não empurrar.
:::

## Do campo para o potencial {#do-campo}

O campo empurra cargas positivas “morro abaixo”. Então ele aponta sempre para onde o potencial **diminui**. A diferença de potencial é a soma do campo ao longo do caminho, com sinal trocado:

::: formula Potencial a partir do campo {#integral}
$$ V_B - V_A = -\int_A^B \vec{E} \cdot d\vec{\ell} $$
representa: Quanto o potencial muda ao andar de A até B dentro do campo.
letras:
- $V_B - V_A$ | diferença de potencial | V
- $\vec{E}$ | campo em cada ponto do caminho | N/C, igual a V/m
- $d\vec{\ell}$ | um passo pequeno do caminho | m
usar: Quando o campo é conhecido, por exemplo pela [lei de Gauss](eletromag/gauss).
condicoes: Serve qualquer caminho entre A e B. Escolha o mais fácil: uma reta ao longo do campo, ou um trecho perpendicular a ele, que não conta.
reconhecer: “O campo na região é $E(x) = …$. Ache a diferença de potencial”.
relacoes: Com campo uniforme, a integral vira uma multiplicação: andando uma distância $d$ a favor do campo, o potencial cai $E d$.
:::

O sinal de menos diz só isto: andando **a favor** do campo, o potencial cai. Se a sua conta deu o contrário, há erro de sinal.

### Potencial de uma carga pontual {#deducao-pontual}

Aplique a fórmula ao campo $kq/r^2$, vindo do infinito, onde $V = 0$, até uma distância $r$:

$$ V = -\int_\infty^r \frac{kq}{x^2}\,dx = \left. \frac{kq}{x} \right|_\infty^r = \frac{kq}{r} $$

::: formula Potencial de cargas pontuais {#pontual}
$$ V = \sum_i \frac{k\,q_i}{r_i} $$
representa: O potencial em um ponto, somando o de cada carga. É uma soma de números, sem componentes.
letras:
- $q_i$ | cada carga, **com o sinal** | C
- $r_i$ | distância da carga até o ponto | m
- $k$ | constante elétrica, $9,0 \times 10^9$ | N·m²/C²
usar: Para o potencial de qualquer grupo de partículas.
condicoes: Cargas pontuais, com $V = 0$ no infinito. Também vale fora de uma esfera com carga uniforme.
reconhecer: “Potencial no centro do quadrado”, “potencial no ponto P”.
relacoes: O campo cai com $1/r^2$, e o potencial, com $1/r$. No campo o sinal vira sentido. Aqui ele entra na conta.
:::

Para uma carga espalhada, a ideia é a mesma da aula de campo: some os pedacinhos, $V = \int \frac{k\,dq}{r}$. E fica mais fácil, porque não há componente para cancelar. Em um anel de raio $R$, todos os pedacinhos estão à mesma distância de um ponto do eixo, então $V = \frac{kQ}{\sqrt{z^2 + R^2}}$.

::: cuidado Potencial zero não é campo zero
No meio de duas cargas opostas, $V = 0$, porque $+q$ e $-q$ se cancelam na soma. Mas o campo ali é forte, porque as duas setas apontam para o mesmo lado. O contrário também existe: no meio de duas cargas iguais, o campo é zero e o potencial não é.
:::

## Do potencial para o campo {#gradiente}

Em um mapa de altura, o lugar mais íngreme é onde a altura muda mais depressa. Com o potencial é igual: o campo é a **inclinação** dele, e aponta morro abaixo.

::: formula Campo a partir do potencial {#derivada}
$$
\begin{aligned}
E_x &= -\frac{\partial V}{\partial x} \\
E_y &= -\frac{\partial V}{\partial y} \\
E_z &= -\frac{\partial V}{\partial z}
\end{aligned}
$$
representa: Cada parte do campo é a derivada do potencial naquela direção, com sinal trocado.
letras:
- $E_x$ | a parte $x$ do campo | V/m, igual a N/C
- $V$ | o potencial, como função de $x$, $y$ e $z$ | V
- $\frac{\partial V}{\partial x}$ | derivada em $x$, com $y$ e $z$ parados | V/m
usar: Quando o enunciado dá uma fórmula para $V$ e pede o campo.
condicoes: É preciso conhecer $V$ **em volta** do ponto, e não só nele. Derive primeiro, substitua os números depois.
reconhecer: “O potencial é dado por $V(x, y, z) = …$”.
relacoes: É a fórmula da integral, ao contrário. Juntas, as três partes se escrevem $\vec{E} = -\nabla V$. Se só há a distância $r$, vale $E = -\frac{dV}{dr}$.
:::

**Derivada parcial** é a derivada comum, fingindo que as outras letras são números. Em $V = 3x^2y$, a derivada em $x$ é $6xy$, e a derivada em $y$ é $3x^2$.

### Superfícies equipotenciais

Uma **equipotencial** junta os pontos de mesmo potencial, como uma curva de nível no mapa. Andar sobre ela não custa trabalho, porque $V_B - V_A = 0$. Por isso o campo é sempre **perpendicular** a ela: se tivesse uma parte ao longo dela, essa parte faria trabalho.

![Círculos em volta de uma carga positiva, cortados por setas que apontam para fora](equipotenciais.svg "Tracejado: pontos de mesmo potencial. As setas do campo cruzam os círculos em ângulo reto.")

Um **condutor** em equilíbrio é uma equipotencial inteira, porque o campo dentro dele é zero. Uma esfera condutora de raio $R$ tem o mesmo potencial em todo o interior: $kQ/R$.

## A energia de um grupo de cargas {#energia}

Quanto trabalho custa montar um arranjo, trazendo as cargas de longe, uma por uma?

- A **primeira** não custa nada, porque não há campo ainda.
- A **segunda** chega ao potencial da primeira: custa $\frac{k q_1 q_2}{r_{12}}$.
- A **terceira** chega ao potencial das duas: custa $\frac{k q_1 q_3}{r_{13}} + \frac{k q_2 q_3}{r_{23}}$.

No fim, aparece uma parcela para cada **par**, uma vez só:

::: formula Energia de um grupo de cargas {#pares}
$$ U = \sum_{\text{pares}} \frac{k\,q_i q_j}{r_{ij}} $$
representa: A energia guardada no arranjo. É o trabalho do agente externo para montar tudo, trazendo as cargas do infinito.
letras:
- $U$ | energia potencial do arranjo | J
- $q_i$ e $q_j$ | as duas cargas do par, com o sinal | C
- $r_{ij}$ | a distância entre as duas | m
usar: Para o trabalho de montar, desmontar ou mudar um arranjo de partículas.
condicoes: Cargas pontuais, em repouso no começo e no fim. Cada par entra **uma vez**.
reconhecer: “Trabalho para reunir as cargas”, “energia do sistema”, “quatro cargas nos vértices”.
relacoes: Para trazer só **uma** carga a um arranjo pronto, use $W = qV$, com o $V$ criado pelas outras. Com $n$ cargas há $\frac{n(n-1)}{2}$ pares: 3 cargas dão 3, e 4 cargas dão 6.
:::

![Quadrado com uma carga em cada canto. Quatro lados e duas diagonais ligam os pares](quadrado.svg "Quatro cargas, seis pares: quatro lados e duas diagonais.")

$U$ negativo quer dizer que o arranjo se mantém junto: seria preciso gastar energia para separar as cargas. $U$ positivo quer dizer que elas voariam para longe se fossem soltas.

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que usar |
|---|---|
| potencial em P, várias cargas | [soma](#pontual) de $kq/r$, com sinal |
| dá $V(x, y, z)$ e pede o campo | [derive](#derivada) e troque o sinal |
| dá $E(x)$ e pede potencial ou trabalho | [integre](#integral) |
| trazer uma carga até o ponto | $W = qV$ |
| montar o arranjo todo | [soma dos pares](#pares) |
| onde o potencial é zero | iguale a soma a zero. Vale entre as cargas e fora delas |
| disco com furo, anel | $\int k\,dq/r$, só na parte que tem carga |
| esfera condutora | o mesmo $V$ em todo o interior |

## Exemplos resolvidos {#exemplos}

::: exemplo Quatro cargas em um quadrado
Um quadrado de lado 10 cm tem, em ordem, +2,0 nC, −2,0 nC, +2,0 nC e −2,0 nC nos vértices. Qual é o potencial no centro? E o trabalho de um agente externo para montar o arranjo?
resolucao:
1. **Potencial no centro.** As quatro distâncias são iguais e a soma das cargas é zero. Logo $V = 0$, sem conta nenhuma.
2. **Os pares.** São seis: quatro lados e duas diagonais. Seguindo a ordem, cargas vizinhas têm sinais opostos, e cargas na mesma diagonal têm sinais iguais.
3. **Um lado.** $\frac{k q_1 q_2}{a} = \frac{9,0 \times 10^9 \cdot (-4,0 \times 10^{-18})}{0,10} = -3,6 \times 10^{-7}$ J. São quatro: $-14,4 \times 10^{-7}$ J.
4. **Uma diagonal.** A distância é $a\sqrt{2} = 0,141$ m. Dá $+\frac{3,6 \times 10^{-8}}{0,141} = +2,55 \times 10^{-7}$ J. São duas: $+5,1 \times 10^{-7}$ J.
5. **A soma.** $U = -14,4 \times 10^{-7} + 5,1 \times 10^{-7} \approx -9,3 \times 10^{-7}$ J.

O trabalho do agente é igual a $U$: **−9,3 × 10⁻⁷ J**. É negativo porque as vizinhas se atraem: quem monta precisa segurar as cargas.
:::

::: exemplo Do potencial para o campo
O potencial em uma região é $V = 2x^2y - 3yz$, em volts, com as posições em metros. Qual é o módulo do campo no ponto (1; 2; −1)?
resolucao:
1. **Derive em $x$.** $y$ e $z$ ficam parados: $\frac{\partial V}{\partial x} = 4xy$, então $E_x = -4xy$.
2. **Derive em $y$.** $\frac{\partial V}{\partial y} = 2x^2 - 3z$, então $E_y = -2x^2 + 3z$.
3. **Derive em $z$.** $\frac{\partial V}{\partial z} = -3y$, então $E_z = 3y$.
4. **Só agora os números.** $E_x = -8$, $E_y = -2 - 3 = -5$ e $E_z = 6$, em V/m.
5. **O módulo.** $E = \sqrt{64 + 25 + 36} = \sqrt{125} \approx 11$ V/m.

Trocar $x$, $y$ e $z$ pelos números antes de derivar dá zero em tudo, porque a derivada de um número é zero.
:::

::: exemplo Trabalho em um campo que varia
Em uma região, o campo é $\vec{E} = c\,x$ na direção de $x$, com $c = 5,0$ N/(C·m). Um agente leva uma carga de +4,0 µC, sem acelerar, de $x = 1,0$ m até $x = 3,0$ m. Qual é o trabalho dele?
resolucao:
1. **A diferença de potencial.** O caminho segue o eixo $x$:

   $$
   \begin{aligned}
   V_B - V_A &= -\int_1^3 c\,x\,dx \\
             &= -\frac{c\,(3^2 - 1^2)}{2}
   \end{aligned}
   $$

2. **O número.** $V_B - V_A = -\frac{5,0 \cdot 8}{2} = -20$ V.
3. **O trabalho do agente.** $W = q(V_B - V_A) = 4,0 \times 10^{-6} \cdot (-20) = -8,0 \times 10^{-5}$ J.
4. **O sinal faz sentido?** O campo aponta para $+x$ e a carga é positiva: o campo empurra a favor do movimento. O agente segura, então o trabalho dele é negativo.

Multiplicar o campo pela distância, $E \cdot d$, estaria errado: o campo não é o mesmo no caminho todo.
:::

::: exemplo Onde o potencial é zero
Uma carga $+3q$ está em $x = 0$, e outra, $-q$, em $x = 8,0$ cm. Em que pontos do eixo $x$ o potencial é zero, fora o infinito?
resolucao:
1. **A condição.** $\frac{3kq}{r_1} - \frac{kq}{r_2} = 0$, então $r_1 = 3 r_2$: o ponto está três vezes mais longe da carga maior.
2. **Entre as cargas.** $r_1 = x$ e $r_2 = 8 - x$. De $x = 3(8 - x)$ sai $x = 6,0$ cm.
3. **Do lado da carga menor.** $r_1 = x$ e $r_2 = x - 8$. De $x = 3(x - 8)$ sai $x = 12$ cm.
4. **Do lado da carga maior.** Ali $r_1$ é sempre menor que $r_2$, então $r_1 = 3r_2$ não acontece.

São dois pontos: **6,0 cm e 12 cm**. Esquecer o segundo é o erro comum. Confira: em 12 cm, $\frac{3}{12} = \frac{1}{4}$.
:::

## Resumo {#resumo}

- Potencial é energia por coulomb. É um número, com sinal, e não um vetor.
- Agente externo: $W = q(V_B - V_A)$. Trabalho do campo: o mesmo, com sinal trocado.
- O campo aponta para onde o potencial cai.
- De $E$ para $V$, integre. De $V$ para $E$, derive. Os dois com sinal de menos.
- Cargas pontuais: some $kq/r$ com sinal.
- Montar um arranjo: um $kq_iq_j/r_{ij}$ para cada par, uma vez só.
- $V = 0$ não garante $E = 0$, e o contrário também não.

## Fontes {#fontes}

- Halliday, Resnick e Walker, *Fundamentos de física*, v. 3, 9. ed., LTC, 2009, capítulo 24: seções 24-2 e 24-3 (energia e potencial), 24-4 (equipotenciais), 24-5 a 24-7 (do campo, uma carga, várias cargas), 24-9 a 24-12 (contínua, campo a partir do potencial, sistema de cargas, condutor). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/hrw9/details.html)
- Liao, Dourmashkin e Belcher, notas de aula do MIT 8.02, capítulo 3, Electric Potential: 3.1 a 3.5, com o sinal do trabalho em 3.1 e a energia do sistema em 3.3.1. O exercício resolvido 3.8.3 é um disco com furo. [PDF](https://web.mit.edu/8.02t/www/802TEAL3D/visualizations/coursenotes/modules/guide03.pdf)
- Ling, Moebs e Sanny, *University Physics*, v. 2, OpenStax, 2016, seções [7.1](https://openstax.org/books/university-physics-volume-2/pages/7-1-electric-potential-energy), [7.2](https://openstax.org/books/university-physics-volume-2/pages/7-2-electric-potential-and-potential-difference), [7.3](https://openstax.org/books/university-physics-volume-2/pages/7-3-calculations-of-electric-potential) e [7.4](https://openstax.org/books/university-physics-volume-2/pages/7-4-determining-field-from-potential). Para ler outra explicação.
- PhET, Universidade do Colorado, simulação *Cargas e Campos*: ela mede o potencial e desenha as equipotenciais. [Abrir](https://phet.colorado.edu/pt_BR/simulations/charges-and-fields)
