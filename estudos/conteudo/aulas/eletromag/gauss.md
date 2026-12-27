---
de: Eletromag
assunto: Lei de Gauss
resumo: Como achar o campo de esferas, fios e planos em poucas linhas, usando a simetria no lugar da integral.
conferida: 2026-12-26
---

## Uma integral que dá para evitar {#problema}

Uma esfera maciça tem carga espalhada por todo o volume. Qual é o campo a 3 cm do centro? Pelo caminho da aula de [campo elétrico](eletromag/campo-eletrico#espalhada), seria preciso cortar a esfera em pedacinhos, somar vetores e resolver uma integral em três dimensões. Dá para fazer, e é um sofrimento.

A lei de Gauss resolve isso em cinco linhas. Ela troca a pergunta “quanto cada pedacinho contribui?” por outra: **quanto campo atravessa uma superfície fechada em volta da carga?**

Uma imagem ajuda. Acenda uma lâmpada e cubra com um abajur de papel. Toda a luz que sai da lâmpada atravessa o papel, seja o abajur redondo, quadrado ou torto, perto ou longe. A quantidade de luz que passa depende só da lâmpada. Com o campo elétrico acontece o mesmo.

## Fluxo: quanto campo atravessa {#fluxo}

Pense em uma janela e no vento. Se o vento bate de frente, passa muito ar. Se a janela está inclinada, passa menos. Se o vento corre paralelo ao vidro, não passa nada. O **fluxo elétrico** mede isso para o campo.

O ângulo é medido a partir da **normal**, a reta perpendicular à superfície:

![Três placas em um campo horizontal. De frente, inclinada e deitada na direção do campo](fluxo.svg "O fluxo é máximo de frente, cai com a inclinação e some quando o campo só passa ao lado.")

::: formula Fluxo elétrico {#formula-do-fluxo}
$$ \Phi = E A \cos\theta $$
representa: Quanto campo atravessa uma superfície plana. É a parte do campo perpendicular a ela, vezes a área.
letras:
- $\Phi$ | fluxo elétrico | N·m²/C
- $E$ | módulo do campo | N/C
- $A$ | área da superfície | m²
- $\theta$ | ângulo entre o campo e a **normal** à superfície | graus
usar: Quando a superfície é plana e o campo é o mesmo em toda ela.
condicoes: Se o campo muda de ponto para ponto, ou a superfície é curva, some os pedacinhos: $\Phi = \int \vec{E} \cdot d\vec{A}$.
reconhecer: “Fluxo através de”, “superfície inclinada em um campo uniforme”.
relacoes: Em uma superfície **fechada**, a normal aponta para fora. Campo que sai conta positivo, campo que entra conta negativo.
:::

::: cuidado O ângulo é com a normal, e não com a placa
Se o enunciado diz que o campo faz 30° com a **superfície**, o ângulo da fórmula é $90° - 30° = 60°$.
:::

::: confira
Uma caixa fechada e vazia está em um campo uniforme. Qual é o fluxo total através dela?
resposta:
Zero. Todo campo que entra por um lado sai pelo outro. As duas partes têm sinais contrários e se cancelam.
:::

## A lei {#lei}

Ponha uma carga $q$ no centro de uma esfera imaginária de raio $r$. O campo na superfície tem o mesmo tamanho em todos os pontos, $\frac{kq}{r^2}$, e bate de frente. A área da esfera é $4\pi r^2$. Então:

$$ \Phi = \frac{kq}{r^2} \cdot 4\pi r^2 = 4\pi k q = \frac{q}{\varepsilon_0} $$

O raio sumiu da conta. Se a esfera dobra de raio, o campo cai para um quarto, e a área cresce quatro vezes. Uma coisa compensa a outra. Por isso o tamanho e até a forma da superfície não importam, como no abajur.

E se a carga estiver **fora** da superfície? Tudo o que entra sai, e a contribuição é zero. Só conta a carga de dentro.

::: formula Lei de Gauss {#lei-de-gauss}
$$ \oint \vec{E} \cdot d\vec{A} = \frac{q_{\text{dentro}}}{\varepsilon_0} $$
representa: O fluxo total que sai de uma superfície fechada depende só da carga que está dentro dela.
letras:
- $\oint$ | soma sobre toda a superfície fechada, a **gaussiana** | sem unidade
- $\vec{E}$ | campo em cada ponto da superfície | N/C
- $d\vec{A}$ | pedacinho de área, apontando para fora | m²
- $q_{\text{dentro}}$ | a carga total dentro da superfície, com sinal | C
- $\varepsilon_0$ | permissividade do vácuo, $8,85 \times 10^{-12}$ | C²/(N·m²)
usar: Para achar o campo quando há simetria de esfera, de cilindro ou de plano. E para achar a carga, quando o campo na superfície é conhecido.
condicoes: Ela **vale sempre**, para qualquer superfície fechada. Só é **útil** para calcular o campo quando a simetria deixa tirar $E$ da integral.
reconhecer: “Esfera não condutora”, “fio muito longo”, “cilindro infinito”, “plano grande”, “densidade de carga”.
relacoes: Para uma carga pontual, ela devolve a lei de Coulomb. As duas dizem a mesma coisa.
:::

A superfície gaussiana é imaginária. Ela não precisa coincidir com nada do problema: você escolhe onde e como fica melhor.

::: cuidado O campo não vem só da carga de dentro
O $\vec{E}$ da fórmula é o campo de **todas** as cargas, de dentro e de fora. O que as de fora não mudam é o fluxo **total**. Por isso, fluxo zero não quer dizer campo zero: na caixa vazia de há pouco, o campo está lá.
:::

## Quando ela entrega o campo {#simetria}

Para isolar $E$, a superfície precisa ter duas qualidades em cada pedaço:

- o campo tem **o mesmo tamanho** em todo o pedaço, e bate **de frente**: aí o fluxo é $E \cdot A$;
- ou o campo corre **paralelo** ao pedaço: aí o fluxo é zero.

Só três formatos de carga permitem isso:

![Três superfícies tracejadas: esfera em volta de uma esfera, cilindro em volta de um fio e caixinha que atravessa um plano](superficies.svg "Em tracejado, a gaussiana de cada caso.")

| Carga | Gaussiana | Área que o campo atravessa |
|---|---|---|
| esfera, casca, ponto | esfera de raio $r$ | $4\pi r^2$ |
| fio, cilindro, tubo longos | cilindro de raio $r$ e altura $h$ | $2\pi r h$, só a lateral |
| plano, placa grande | cilindro que fura o plano | $2A$, as duas tampas |

O roteiro serve para os três:

1. **Simetria.** Que formato é? Para onde o campo aponta?
2. **Gaussiana.** Desenhe a superfície passando pelo ponto em que você quer o campo.
3. **Fluxo.** Escreva $E$ vezes a área da tabela.
4. **Carga de dentro.** Some só o que está dentro da gaussiana. É aqui que está o trabalho.
5. **Resolva.** $E \cdot A = q_{\text{dentro}}/\varepsilon_0$.

## Esfera {#esfera}

Uma esfera isolante de raio $R$ tem densidade $\rho$ igual em todo o volume. A carga total é $Q$.

**Fora**, com $r > R$: a gaussiana envolve a esfera toda, e a carga de dentro é $Q$.

$$ E \cdot 4\pi r^2 = \frac{Q}{\varepsilon_0} \quad\Rightarrow\quad E = \frac{kQ}{r^2} $$

É o campo de uma carga pontual no centro. Quem está de fora não consegue saber se a carga está espalhada ou concentrada.

**Dentro**, com $r < R$: a gaussiana só envolve uma parte. A carga dela é a densidade vezes o volume **de raio $r$**, e não o da esfera toda:

$$ E \cdot 4\pi r^2 = \frac{\rho}{\varepsilon_0} \cdot \frac{4}{3}\pi r^3 $$

::: formula Campo dentro de uma esfera uniforme {#esfera-dentro}
$$ E = \frac{\rho\, r}{3\varepsilon_0} = \frac{kQr}{R^3} $$
representa: O campo dentro de uma esfera isolante carregada por igual. É zero no centro e cresce em linha reta até a superfície.
letras:
- $\rho$ | carga por volume | C/m³
- $r$ | distância do centro até o ponto | m
- $R$ | raio da esfera | m
- $Q$ | carga total, $\rho \cdot \frac{4}{3}\pi R^3$ | C
- $\varepsilon_0$ | permissividade do vácuo, $8,85 \times 10^{-12}$ | C²/(N·m²)
usar: Para pontos dentro da esfera. Fora dela, use $kQ/r^2$.
condicoes: Esfera isolante, com $\rho$ igual em todo lugar. Se $\rho$ muda com $r$, refaça a carga de dentro com uma integral.
reconhecer: “Esfera não condutora”, “carga uniformemente distribuída no volume”.
relacoes: Na superfície, com $r = R$, as duas fórmulas dão o mesmo valor. É um bom teste.
:::

![Gráfico do campo pela distância: sobe em linha reta até a superfície da esfera e depois cai](esfera-grafico.svg "O campo é mais forte na superfície.")

Por que cresce dentro e cai fora? Dentro, ao se afastar do centro, você envolve cada vez mais carga: ela cresce com $r^3$, mais depressa que a área, que cresce com $r^2$. Fora, a carga envolvida já é toda, e só a área continua crescendo.

Em uma **casca** oca, a gaussiana de dentro não envolve carga nenhuma. O campo lá dentro é zero.

### Se a densidade muda com o raio {#densidade-variavel}

É o que as provas gostam de pedir. O roteiro não muda. Só a carga de dentro precisa de uma integral. O pedacinho certo é uma casca fina de raio $s$ e espessura $ds$, porque nela a densidade é uma só. O volume dela é a área vezes a espessura:

$$ q_{\text{dentro}} = \int_0^r \rho(s)\, 4\pi s^2\, ds $$

O limite de cima é $r$ para um ponto dentro da esfera, e $R$ para um ponto fora, porque depois de $R$ não há mais carga. Usa-se $s$ na integral para não confundir com $r$, que é o lugar do ponto.

## Fio e cilindro {#cilindro}

Um fio muito longo tem carga $\lambda$ por metro. O campo aponta para fora do fio, em todas as direções. A gaussiana é um cilindro de raio $r$ e altura $h$, com o fio no eixo.

- Nas **tampas**, o campo corre paralelo à superfície: fluxo zero.
- Na **lateral**, ele bate de frente e tem o mesmo tamanho: fluxo $E \cdot 2\pi r h$.
- Dentro há um pedaço de fio de altura $h$: carga $\lambda h$.

$$ E \cdot 2\pi r h = \frac{\lambda h}{\varepsilon_0} $$

O $h$ aparece dos dois lados e some. Tinha que sumir: foi você quem o inventou.

::: formula Campo de um fio longo {#fio}
$$ E = \frac{\lambda}{2\pi\varepsilon_0\, r} = \frac{2k\lambda}{r} $$
representa: O campo em volta de um fio reto e muito longo, ou fora de um cilindro longo.
letras:
- $\lambda$ | carga por comprimento | C/m
- $r$ | distância até o **eixo** do fio | m
- $\varepsilon_0$ | permissividade do vácuo, $8,85 \times 10^{-12}$ | C²/(N·m²)
usar: Fio, barra, tubo ou cilindro muito longos, para um ponto do lado de fora.
condicoes: Comprimento muito maior que a distância $r$, e ponto longe das pontas.
reconhecer: “Fio infinito”, “muito longo”, “cabo coaxial”, “por unidade de comprimento”.
relacoes: Cai com $1/r$, mais devagar que o de uma carga pontual. Dentro de um cilindro maciço uniforme, a mesma conta dá $E = \frac{\rho r}{2\varepsilon_0}$.
:::

Se a densidade do cilindro muda com o raio, o pedacinho é um tubo fino de raio $s$, espessura $ds$ e altura $h$. Aberto e esticado, ele vira uma folha de lados $2\pi s$ e $h$:

$$ q_{\text{dentro}} = \int_0^r \rho(s)\, 2\pi s\, h\, ds $$

Em um **cabo coaxial**, um fio dentro de um tubo, vale a mesma ideia. Entre o fio e o tubo, só o fio está dentro da gaussiana. Fora do tubo, os dois estão: some $\lambda_{\text{fio}} + \lambda_{\text{tubo}}$, com os sinais.

## Plano {#plano}

Uma placa enorme tem carga $\sigma$ por metro quadrado. O campo sai dos dois lados, perpendicular à placa. A gaussiana é um cilindro que fura o plano, com tampas de área $A$.

Agora é a lateral que não conta, porque o campo corre paralelo a ela. O fluxo passa pelas **duas** tampas, e a carga de dentro é a do pedaço de plano recortado:

$$ E \cdot 2A = \frac{\sigma A}{\varepsilon_0} $$

::: formula Campo de um plano {#formula-do-plano}
$$ E = \frac{\sigma}{2\varepsilon_0} $$
representa: O campo de um plano muito grande, carregado por igual.
letras:
- $\sigma$ | carga por área | C/m²
- $\varepsilon_0$ | permissividade do vácuo, $8,85 \times 10^{-12}$ | C²/(N·m²)
usar: Placas grandes, para um ponto perto delas e longe das bordas.
condicoes: O plano tem que ser muito maior que a distância até o ponto.
reconhecer: “Plano infinito”, “placa muito grande”, “duas placas paralelas”.
relacoes: **Não depende da distância.** Com dois planos de cargas opostas, os campos se somam entre eles, $\sigma/\varepsilon_0$, e se cancelam fora. É o que acontece em um capacitor.
:::

## Condutores {#condutor}

Em um metal, os elétrons andam à vontade. Quando tudo para de se mexer, o **equilíbrio eletrostático**, quatro coisas são verdade:

1. **O campo dentro do metal é zero.** Se houvesse campo, ele empurraria os elétrons, e nada estaria parado.
2. **A carga em excesso fica na superfície.** Qualquer gaussiana dentro do metal tem $E = 0$, então o fluxo é zero e a carga de dentro também.
3. **Logo do lado de fora, o campo é perpendicular à superfície.** Uma parte paralela faria os elétrons andarem por ela.
4. **O tamanho dele, bem rente, é $\sigma/\varepsilon_0$.** É o dobro do plano, porque aqui o campo só sai para um lado: dentro do metal ele é zero.

::: formula Campo rente a um condutor {#rente-ao-condutor}
$$ E = \frac{\sigma}{\varepsilon_0} $$
representa: O campo logo acima da superfície de um condutor em equilíbrio.
letras:
- $\sigma$ | carga por área **naquele ponto** da superfície | C/m²
- $\varepsilon_0$ | permissividade do vácuo, $8,85 \times 10^{-12}$ | C²/(N·m²)
usar: Para ir do campo na superfície até a densidade de carga, e o contrário.
condicoes: Condutor em equilíbrio e ponto encostado na superfície.
reconhecer: “Esfera condutora”, “metálica”, “densidade superficial de carga”.
relacoes: Em uma esfera condutora, $\sigma = \frac{Q}{4\pi R^2}$. Fora dela vale $kQ/r^2$, como em qualquer esfera.
:::

### Uma carga dentro de uma casca de metal {#casca}

Uma carga $+q$ está no centro de uma casca metálica neutra. Trace uma gaussiana **dentro do metal**. O campo ali é zero, então a carga total de dentro tem que ser zero. Logo, a parede interna ganhou $-q$.

A casca era neutra, então sobra $+q$ na parede de fora. Se ela já tivesse uma carga $Q$, a parede de fora ficaria com $Q + q$.

![Casca metálica com uma carga positiva no centro. A parede de dentro fica negativa, e a de fora, positiva](casca.svg "O metal separa as cargas até o campo dentro dele ser zero.")

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| esfera isolante, ponto dentro | carga só até $r$, e $4\pi r^2$ |
| esfera isolante, ponto fora | carga toda, e $kQ/r^2$ |
| $\rho$ depende de $r$ | [integral com casca ou tubo fino](#densidade-variavel) |
| esfera condutora ou metálica | campo zero dentro, carga na [superfície](#condutor) |
| muito longo, infinito, coaxial | [cilindro](#cilindro), e $h$ some |
| plano ou placas grandes | [plano](#plano), e some os campos de cada um |
| dá o campo e pede a carga | a mesma lei, de trás para a frente |
| anel, disco, barra curta | não há simetria: [integre](eletromag/campo-eletrico#espalhada) |

O sinal da carga sai do sentido do campo. “Aponta para o centro” quer dizer carga negativa.

## Exemplos resolvidos {#exemplos}

::: exemplo Esfera com densidade que cresce com o raio
Uma esfera isolante de raio $R = 10$ cm tem densidade $\rho(r) = b\,r$, com $b = 4,0 \times 10^{-5}$ C/m⁴. Ache o campo em $r = 5,0$ cm e em $r = 15$ cm. Use $\varepsilon_0 = 8,85 \times 10^{-12}$.
resolucao:
1. **Simetria e gaussiana.** A densidade só depende de $r$, então o campo aponta para fora e é igual em toda a esfera de raio $r$. Fluxo: $E \cdot 4\pi r^2$.
2. **Carga de dentro, com $r < R$.** Some cascas finas de raio $s$:

   $$
   \begin{aligned}
   q &= \int_0^r b\,s \cdot 4\pi s^2\,ds \\
     &= 4\pi b \cdot \frac{r^4}{4} = \pi b\, r^4
   \end{aligned}
   $$

3. **Campo dentro.** $E \cdot 4\pi r^2 = \frac{\pi b r^4}{\varepsilon_0}$, então $E = \frac{b\,r^2}{4\varepsilon_0}$.
4. **O número em 5,0 cm.** $E = \frac{4,0 \times 10^{-5} \cdot 0,050^2}{4 \cdot 8,85 \times 10^{-12}} \approx 2,8 \times 10^3$ N/C.
5. **Fora, em 15 cm.** Agora a carga toda está dentro: $Q = \pi b R^4 = 1,26 \times 10^{-8}$ C. O campo é $E = \frac{kQ}{r^2} = \frac{9,0 \times 10^9 \cdot 1,26 \times 10^{-8}}{0,15^2} \approx 5,0 \times 10^3$ N/C.

O teste: em $r = 10$ cm, na superfície, as duas fórmulas têm que dar o mesmo valor, e dão $1,1 \times 10^4$ N/C. O erro mais comum aqui é usar $\rho \cdot \frac{4}{3}\pi r^3$, que só vale com densidade constante.
:::

::: exemplo Cabo coaxial
Um fio longo tem +3,0 nC/m. Em volta dele, no mesmo eixo, há um tubo fino de raio 4,0 cm com −5,0 nC/m. Qual é o campo a 2,0 cm e a 6,0 cm do eixo?
resolucao:
1. **Gaussiana.** Cilindro de raio $r$ no mesmo eixo. O fluxo é $E \cdot 2\pi r h$.
2. **A 2,0 cm.** Só o fio está dentro. $E = \frac{2k\lambda}{r} = \frac{2 \cdot 9,0 \times 10^9 \cdot 3,0 \times 10^{-9}}{0,020} = 2,7 \times 10^3$ N/C, para fora.
3. **A 6,0 cm.** Os dois estão dentro: $\lambda = +3,0 - 5,0 = -2,0$ nC/m.
4. **O tamanho.** $E = \frac{2 \cdot 9,0 \times 10^9 \cdot 2,0 \times 10^{-9}}{0,060} = 6,0 \times 10^2$ N/C.
5. **O sentido.** A carga de dentro é negativa, então o campo aponta **para o eixo**.

O tubo não muda nada no campo a 2,0 cm. Ele está fora da gaussiana, e, pela simetria, o que ele faz ali se cancela.
:::

::: exemplo Do campo para a densidade de uma esfera de metal
O campo a 15 cm do centro de uma esfera condutora vale $2,0 \times 10^3$ N/C e aponta para a esfera. O raio dela é 5,0 cm. Qual é a densidade superficial de carga?
resolucao:
1. **O sinal.** O campo aponta para a esfera, então a carga é negativa.
2. **A carga.** Fora da esfera, $E = k|Q|/r^2$. Logo $|Q| = \frac{E r^2}{k} = \frac{2,0 \times 10^3 \cdot 0,15^2}{9,0 \times 10^9} = 5,0 \times 10^{-9}$ C.
3. **Onde ela está.** Em um condutor, toda na superfície, de área $4\pi R^2 = 4\pi \cdot 0,050^2 = 3,14 \times 10^{-2}$ m².
4. **A densidade.** $\sigma = \frac{-5,0 \times 10^{-9}}{3,14 \times 10^{-2}} \approx -1,6 \times 10^{-7}$ C/m².

Dois raios diferentes entraram na conta: 15 cm é onde o campo foi medido, 5,0 cm é onde a carga está. Trocar um pelo outro é o erro típico desta questão.
:::

## Resumo {#resumo}

- Fluxo é $EA\cos\theta$, com o ângulo medido a partir da normal.
- O fluxo que sai de uma superfície fechada é a carga de dentro dividida por $\varepsilon_0$.
- A lei vale sempre. Ela só entrega o campo com simetria de esfera, cilindro ou plano.
- A gaussiana passa pelo ponto. A carga que conta é só a de dentro dela.
- Densidade constante: multiplique pelo volume. Densidade que varia: integre com casca ou tubo fino.
- Condutor em equilíbrio: campo zero dentro, carga na superfície.

## Fontes {#fontes}

- Halliday, Resnick e Walker, *Fundamentos de física*, v. 3, 9. ed., LTC, 2009, capítulo 23: seções 23-2 e 23-3 (fluxo), 23-4 e 23-5 (a lei), 23-6 (condutores), 23-7 a 23-9 (cilindro, plano e esfera). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/hrw9/details.html)
- Liao, Dourmashkin e Belcher, notas de aula do MIT 8.02, capítulo 4, Gauss’s Law: 4.1, 4.2 e 4.3, com os exemplos 4.1 (barra), 4.2 (plano), 4.4 (esfera) e 4.5 (cavidade). [PDF](https://web.mit.edu/8.02t/www/802TEAL3D/visualizations/coursenotes/modules/guide04.pdf)
- Ling, Moebs e Sanny, *University Physics*, v. 2, OpenStax, 2016, seções [6.1](https://openstax.org/books/university-physics-volume-2/pages/6-1-electric-flux), [6.2](https://openstax.org/books/university-physics-volume-2/pages/6-2-explaining-gausss-law), [6.3](https://openstax.org/books/university-physics-volume-2/pages/6-3-applying-gausss-law) e [6.4](https://openstax.org/books/university-physics-volume-2/pages/6-4-conductors-in-electrostatic-equilibrium). Para ler outra explicação.
