---
de: Eletromag
assunto: Circuitos e Kirchhoff
resumo: Como achar as correntes e os potenciais de qualquer circuito com baterias e resistores, das ligações simples até as de várias malhas.
conferida: 2026-12-26
---

## Duas baterias, uma lâmpada {#problema}

Uma bateria boa e uma gasta estão ligadas juntas à mesma lâmpada. A gasta ajuda a boa ou atrapalha? Quanta corrente sai de cada uma?

Esse circuito não se resolve com $V = RI$ direto, porque há duas baterias empurrando em ramos diferentes. Ele pede duas ideias simples, as **leis de Kirchhoff**. Primeiro, as peças. No fim da aula, esta pergunta tem resposta, e ela surpreende.

Uma comparação ajuda o tempo todo. Um circuito é como um encanamento fechado:

- a **bateria** é a bomba, que leva a água para o alto;
- o **potencial** é a altura da água em cada ponto;
- o **resistor** é um cano estreito, por onde a água desce com dificuldade;
- a **corrente** é a água passando.

A bomba não cria água, e a bateria não cria carga. Ela só dá energia para a carga que já está nos fios.

## Corrente, tensão e resistência {#pecas}

**Corrente** é a quantidade de carga que passa por um ponto do fio a cada segundo. Um **ampère** (A) é um coulomb por segundo.

O sentido combinado é o das cargas positivas: a corrente sai do polo positivo da bateria, percorre o circuito e volta pelo negativo. Nos fios de metal, quem anda são os elétrons, para o outro lado. A conta dá o mesmo resultado, então todo mundo usa o sentido combinado.

**Tensão** é outro nome para diferença de potencial. A corrente atravessa um resistor do potencial maior para o menor, como água descendo. O quanto o potencial cai depende da corrente e da **resistência**:

::: formula Lei de Ohm {#ohm}
$$ V = R\,I $$
representa: A queda de potencial entre as pontas de um resistor quando passa por ele uma corrente $I$.
letras:
- $V$ | tensão entre as pontas do resistor | volt, V
- $R$ | resistência, o quanto ele dificulta a passagem | ohm, Ω
- $I$ | corrente que passa por ele | ampère, A
usar: Em um resistor de cada vez. A tensão é a **daquele** resistor, e não a da bateria.
condicoes: Materiais em que $R$ é a mesma para qualquer corrente, com temperatura constante. É o que as questões supõem quando não dizem nada.
reconhecer: Aparece em toda questão de circuito, como um passo do caminho.
relacoes: Nos fios do desenho, a resistência é zero. Então dois pontos ligados só por fio têm **o mesmo potencial**.
:::

Cada coulomb que atravessa uma diferença de $V$ volts troca $V$ joules. Se passam $I$ coulombs por segundo, a energia por segundo é $V \cdot I$:

::: formula Potência {#potencia}
$$ P = V I = R I^2 = \frac{V^2}{R} $$
representa: A energia que um pedaço do circuito recebe ou entrega a cada segundo.
letras:
- $P$ | potência | watt, W, igual a J/s
- $V$ | tensão entre as pontas | V
- $I$ | corrente que passa | A
- $R$ | resistência | Ω
usar: $P = VI$ vale para qualquer peça. As outras duas são só para resistores.
condicoes: Tensão e corrente da **mesma** peça.
reconhecer: “Potência dissipada”, “energia por segundo”, “qual lâmpada brilha mais”.
relacoes: As duas formas de resistor vêm de trocar $V$ por $RI$, ou $I$ por $V/R$. Em uma bateria, $P = \varepsilon I$.
:::

::: confira
Duas lâmpadas de resistências diferentes estão em sequência no mesmo fio. Qual brilha mais?
resposta:
A de **maior** resistência. A corrente é a mesma nas duas, e $P = RI^2$. Se estivessem cada uma ligada direto na bateria, a tensão é que seria a mesma, e $P = V^2/R$ daria o contrário.
:::

## Uma bateria de verdade {#bateria}

Uma bateria dá a cada coulomb uma quantia fixa de energia, a **força eletromotriz**, ou **fem**. Apesar do nome, não é uma força: é energia por carga, medida em volts.

Só que a corrente também passa por dentro da bateria, e o material de dentro resiste. É como se houvesse um pequeno resistor escondido nela, a **resistência interna**:

![Dentro de um retângulo tracejado há uma fonte e um resistor em sequência. Fora dele, outro resistor fecha o circuito](bateria.svg "O tracejado é a bateria. Você só alcança os terminais a e b.")

::: formula Tensão nos terminais {#terminais}
$$ V_{ab} = \varepsilon - r\,I $$
representa: A tensão que sobra para o resto do circuito, depois do que a bateria gasta com ela mesma.
letras:
- $V_{ab}$ | tensão entre os terminais | V
- $\varepsilon$ | a fem, a energia dada a cada coulomb | V
- $r$ | resistência interna | Ω
- $I$ | corrente que **sai** pelo polo positivo | A
usar: Quando o enunciado dá a resistência interna, ou fala em fonte real.
condicoes: Corrente saindo pelo positivo. Se ela **entra** pelo positivo, a bateria está sendo carregada, e a tensão é $\varepsilon + rI$.
reconhecer: “Resistência interna”, “fonte real”, “tensão nos terminais”.
relacoes: Sem corrente, a tensão é a própria fem. A letra é a mesma de $\varepsilon_0$, mas as duas não têm nada a ver.
:::

Com um resistor $R$ ligado, a corrente passa por $R$ e por $r$, então $I = \frac{\varepsilon}{R + r}$.

### Quando a potência é máxima {#potencia-maxima}

Que $R$ recebe mais potência dessa bateria? Com $R$ muito pequeno, a corrente é grande, mas quase não há tensão nele. Com $R$ muito grande, há tensão, mas quase não há corrente. O melhor está no meio. Escreva a potência e derive:

$$
\begin{aligned}
P &= R I^2 = \frac{\varepsilon^2 R}{(R + r)^2} \\
\frac{dP}{dR} &= \varepsilon^2\,\frac{r - R}{(R + r)^3} = 0
\end{aligned}
$$

A derivada zera em $R = r$: **a potência é máxima quando a resistência de fora é igual à de dentro**.

::: confira
Três pilhas iguais, cada uma com 0,40 Ω por dentro, são ligadas em sequência. Que resistor recebe delas a potência máxima?
resposta:
1,2 Ω. As três resistências internas ficam no mesmo caminho e se somam. A resistência “de dentro” do conjunto é 1,2 Ω.
:::

## Série e paralelo {#associacao}

Vários resistores podem ser trocados por um só, o **equivalente**, que puxa a mesma corrente da bateria.

![Em cima, dois resistores no mesmo caminho entre A e B. Embaixo, dois resistores em caminhos separados entre A e B](associacao.svg "Em série, a corrente é a mesma. Em paralelo, a tensão é a mesma.")

**Em série** há um caminho só. A mesma corrente passa pelos dois, e as quedas se somam: $V = R_1 I + R_2 I = (R_1 + R_2) I$. Logo, as resistências se somam.

**Em paralelo**, as duas pontas de um estão ligadas às duas pontas do outro. A tensão é a mesma, e as correntes se somam: $I = \frac{V}{R_1} + \frac{V}{R_2}$. Dividindo por $V$, somam-se os inversos.

::: formula Resistência equivalente {#equivalente}
$$
\begin{aligned}
\text{série:} \quad R &= R_1 + R_2 + \ldots \\
\text{paralelo:} \quad \frac{1}{R} &= \frac{1}{R_1} + \frac{1}{R_2} + \ldots
\end{aligned}
$$
representa: O resistor único que faz o papel de todos os outros.
letras:
- $R$ | resistência equivalente | Ω
- $R_1$, $R_2$ | cada resistor do grupo | Ω
usar: Para encolher o circuito até sobrar uma bateria e um resistor.
condicoes: Só entre resistores. Se houver uma bateria no meio de um dos caminhos, eles não estão nem em série nem em paralelo.
reconhecer: Só uma bateria no circuito, e resistores que dá para juntar aos pares.
relacoes: Com dois em paralelo, $R = \frac{R_1 R_2}{R_1 + R_2}$. O paralelo é sempre **menor** que o menor deles: mais um caminho facilita a passagem.
:::

::: cuidado O desenho engana
Dois resistores desenhados lado a lado podem não estar em paralelo. Olhe as ligações. **Série:** entre um e outro não sai nenhum fio. **Paralelo:** as pontas estão nos mesmos dois pontos.
:::

### Uma rede grande {#rede}

Comece pelo lado mais longe da bateria e vá juntando, até sobrar um resistor. Ache a corrente total. Depois volte abrindo: em cada passo de série a corrente é a mesma, e em cada passo de paralelo a tensão é a mesma.

## As leis de Kirchhoff {#kirchhoff}

Com baterias em ramos diferentes, não dá para juntar tudo. Entram duas leis, e as duas dizem que algo não se perde. Três palavras antes:

- **nó** é um ponto onde três ou mais fios se encontram;
- **ramo** é o caminho entre dois nós, e nele a corrente é uma só;
- **malha** é qualquer volta fechada.

::: formula Lei dos nós {#nos}
$$ \sum I_{\text{entram}} = \sum I_{\text{saem}} $$
representa: Toda a carga que chega a um nó sai dele. A carga não se perde nem se acumula.
letras:
- $I_{\text{entram}}$ | cada corrente que chega ao nó | A
- $I_{\text{saem}}$ | cada corrente que sai do nó | A
usar: Em todos os nós, menos um. A equação do último repete as outras.
condicoes: Correntes que já se estabilizaram.
reconhecer: O circuito se divide em ramos.
relacoes: É a mesma ideia de um cano que se divide em dois.
:::

::: formula Lei das malhas {#malhas}
$$ \sum_{\text{volta}} \Delta V = 0 $$
representa: Dando uma volta completa, tudo o que o potencial sobe ele desce. Você voltou ao mesmo ponto, e ele tem um potencial só.
letras:
- $\Delta V$ | quanto o potencial muda em cada peça da volta | V
usar: Em tantas malhas quantas faltarem para igualar o número de correntes.
condicoes: Vale para qualquer volta fechada, em qualquer sentido.
reconhecer: Mais de uma bateria, em ramos diferentes.
relacoes: É como sair de casa, subir e descer ladeiras e voltar: a soma das subidas é igual à das descidas.
:::

### O sinal de cada peça {#sinais}

Quase todo erro mora aqui. Ande pela malha e anote o que o potencial faz:

![Quatro casos: resistor atravessado a favor e contra a corrente, e bateria atravessada nos dois sentidos](passeio.svg "Seta rosa: a corrente. Seta clara: o sentido em que você anda.")

| Você atravessa | O potencial |
|---|---|
| um resistor, **a favor** da corrente | cai: $-RI$ |
| um resistor, **contra** a corrente | sobe: $+RI$ |
| uma bateria, do − para o + | sobe: $+\varepsilon$ |
| uma bateria, do + para o − | cai: $-\varepsilon$ |

A corrente “desce a ladeira” no resistor. Quem anda com ela desce, e quem anda contra ela sobe. Na bateria, a corrente não importa: só importa de que polo para que polo você foi.

### O método {#metodo}

1. **Encolha** o que for série ou paralelo.
2. **Dê um nome e um sentido a cada corrente**, uma por ramo. Pode ser um chute.
3. **Lei dos nós** em todos os nós, menos um.
4. **Lei das malhas**, até ter tantas equações quantas correntes. Cada malha nova precisa passar por um ramo que ainda não entrou.
5. **Resolva o sistema.**
6. **Leia os sinais.** Corrente negativa quer dizer que ela anda ao contrário do que você desenhou. O tamanho está certo.

::: cuidado Não conserte o sinal no meio da conta
Se uma corrente deu negativa, continue usando o valor negativo até o fim. Trocar o sinal dela, ou refazer o desenho, sem trocar as equações estraga o resto.
:::

## Potencial em um ponto, terra e chaves {#terra}

**Terra** é o ponto que você combina que vale 0 V. Ele só marca o nível zero: não muda nenhuma corrente. Para achar o potencial de um ponto, saia da terra e ande até ele, somando as subidas e descidas da tabela. Qualquer caminho serve, e o resultado pode ser negativo.

Uma **chave aberta** é um fio cortado. Por aquele ramo não passa corrente, então os resistores dele não têm queda nenhuma, e as duas pontas de cada um ficam no mesmo potencial. Uma **chave fechada** é só um fio.

## Quem fornece e quem recebe {#balanco}

Em uma bateria, olhe por onde a corrente passa:

- Sai pelo **positivo**: a bateria **fornece** $\varepsilon I$ ao circuito.
- Entra pelo **positivo**: ela **recebe** $\varepsilon I$. Está sendo carregada.

Um resistor sempre recebe, $RI^2$, e solta como calor. A soma do que é fornecido tem que ser igual à soma do que é recebido. Esse balanço confere a questão inteira de uma vez.

## Como reconhecer na questão {#reconhecer}

| O enunciado mostra | O que fazer |
|---|---|
| uma bateria só | [série e paralelo](#associacao), depois $V = RI$ |
| baterias em ramos diferentes | [Kirchhoff](#metodo) |
| a corrente ou a tensão de um resistor da rede | comece por ele e ande até a bateria |
| resistência interna | desenhe $r$ em série com a fem |
| “potência máxima” | [derive](#potencia-maxima), ou use $R = r$ |
| símbolo de terra, “potencial em A” | [ande](#terra) a partir da terra |
| chave aberta | apague aquele ramo e resolva o que sobrou |
| “a fonte fornece ou recebe?” | veja se a corrente [sai pelo positivo](#balanco) |

## Exemplos resolvidos {#exemplos}

::: exemplo A bateria boa e a gasta
Uma bateria de 12 V, com 1,0 Ω por dentro, e outra de 6,0 V, com 2,0 Ω por dentro, estão ligadas à mesma lâmpada, de 6,0 Ω. Ache a corrente em cada ramo. A segunda bateria fornece ou recebe energia?

![Três ramos entre dois nós: a bateria de 12 V, a de 6 V e a lâmpada](duas-baterias.svg "As setas são os sentidos escolhidos. Um deles está errado, e a conta avisa.")

resolucao:
1. **Nomes.** $I_1$ e $I_2$ sobem pelas baterias, e $I_3$ desce pela lâmpada.
2. **Nó de cima.** $I_1 + I_2 = I_3$.
3. **Malha da esquerda**, subindo pela primeira bateria e descendo pela segunda. Na segunda, você anda contra $I_2$ e atravessa do + para o −:

   $$ 12 - 1,0\,I_1 + 2,0\,I_2 - 6,0 = 0 $$

4. **Malha da direita**, subindo pela segunda bateria e descendo pela lâmpada:

   $$ 6,0 - 2,0\,I_2 - 6,0\,I_3 = 0 $$

5. **O sistema.** Da direita, $I_2 = 3,0 - 3,0\,I_3$. Do nó, $I_1 = I_3 - I_2 = 4,0\,I_3 - 3,0$. Na esquerda, tudo vira $15 - 10\,I_3 = 0$.
6. **As correntes.** $I_3 = 1,5$ A, $I_2 = -1,5$ A e $I_1 = 3,0$ A.
7. **O sinal.** $I_2$ deu negativa: a corrente **desce** pela segunda bateria e entra pelo positivo dela. Ela recebe $6,0 \cdot 1,5 = 9,0$ W.

A bateria gasta atrapalha: a boa alimenta a lâmpada e ainda carrega a outra. Confira o balanço. A boa fornece $12 \cdot 3,0 = 36$ W. A gasta recebe 9,0 W, e os três resistores gastam $9,0 + 4,5 + 13,5 = 27$ W. A soma é 36 W.
:::

::: exemplo A fem, a partir de uma corrente da rede
Na rede do desenho, a corrente no resistor de 4,0 Ω é 1,5 A. Qual é a fem da bateria, que tem 1,0 Ω por dentro?

![Uma bateria com resistência interna de 1 ohm, um resistor de 2 ohms em série e dois em paralelo, de 12 e 4 ohms](rede.svg "Comece pelo que você sabe: o resistor de 4 Ω.")

resolucao:
1. **O resistor conhecido.** A tensão nele é $V = 4,0 \cdot 1,5 = 6,0$ V.
2. **O vizinho em paralelo** tem a mesma tensão: $I = 6,0 / 12 = 0,50$ A.
3. **O nó.** A corrente total é $1,5 + 0,50 = 2,0$ A. Ela passa pelo resistor de 2,0 Ω e por dentro da bateria.
4. **A volta completa.** A fem paga todas as quedas: $\varepsilon = 6,0 + 2,0 \cdot 2,0 + 1,0 \cdot 2,0 = 12$ V.

Confira de trás para a frente: 12 Ω e 4,0 Ω em paralelo dão 3,0 Ω, e o total é $3,0 + 2,0 + 1,0 = 6,0$ Ω. Com 12 V, passam 2,0 A.
:::

::: exemplo Terra no meio e uma chave
No circuito do desenho, a bateria de 12 V não tem resistência interna, e o ponto B está ligado à terra. Ache os potenciais de A e de C com a chave S aberta, e depois fechada.

![Bateria de 12 V, resistor de 2 ohms entre A e B, resistor de 4 ohms entre B e C, e outro de 4 ohms com uma chave, também entre B e C](terra.svg "O ponto B vale 0 V. Os outros são medidos a partir dele.")

resolucao:
1. **Aberta: apague o ramo da chave.** Sobram 2,0 Ω e 4,0 Ω em série, e $I = 12 / 6,0 = 2,0$ A.
2. **De B até A**, contra a corrente, o potencial sobe: $V_A = 0 + 2,0 \cdot 2,0 = +4,0$ V.
3. **De B até C**, a favor da corrente, ele cai: $V_C = 0 - 4,0 \cdot 2,0 = -8,0$ V.
4. **Fechada.** Os dois de 4,0 Ω ficam em paralelo e valem 2,0 Ω. O total é 4,0 Ω, e $I = 3,0$ A.
5. **Os potenciais.** $V_A = 2,0 \cdot 3,0 = +6,0$ V e $V_C = -2,0 \cdot 3,0 = -6,0$ V.

Nos dois casos, $V_A - V_C = 12$ V, que é a bateria. Fechar a chave mudou a corrente. Mudar a terra de lugar mudaria só os números de $V_A$ e $V_C$, e a diferença continuaria 12 V.
:::

::: exemplo Duas pilhas: em série ou em paralelo?
Duas pilhas iguais, de 1,5 V e 0,50 Ω por dentro, podem ser ligadas em série ou em paralelo a um resistor $R$. Qual ligação dá mais corrente em $R = 2,0$ Ω? E em $R = 0,10$ Ω?
resolucao:
1. **Em série**, as fem se somam, e as resistências internas também:

   $$ I = \frac{2\varepsilon}{R + 2r} $$

2. **Em paralelo**, as pilhas são iguais, então cada uma dá metade da corrente. Na malha de uma pilha com $R$, vale $\varepsilon - r\frac{I}{2} - RI = 0$, e daí:

   $$ I = \frac{\varepsilon}{R + r/2} $$

3. **Com 2,0 Ω.** Série: $\frac{3,0}{3,0} = 1,0$ A. Paralelo: $\frac{1,5}{2,25} = 0,67$ A. A série ganha.
4. **Com 0,10 Ω.** Série: $\frac{3,0}{1,1} = 2,7$ A. Paralelo: $\frac{1,5}{0,35} = 4,3$ A. O paralelo ganha.

Se $R$ é maior que $r$, vale a pena somar as fem. Se $R$ é menor, o que segura a corrente é a resistência interna, e o paralelo a diminui. Com $R = r$, as duas ligações empatam.
:::

## Resumo {#resumo}

- $V = RI$ vale em um resistor de cada vez. $P = VI$ vale em qualquer peça.
- Bateria real: $V_{ab} = \varepsilon - rI$, com a corrente saindo pelo positivo.
- Série: mesma corrente, somam-se as resistências. Paralelo: mesma tensão, somam-se os inversos.
- Nó: o que entra é igual ao que sai. Malha: a volta completa soma zero.
- No resistor, a favor da corrente o potencial cai. Na bateria, do − para o + ele sobe.
- Corrente negativa: o sentido é o contrário do desenhado.
- Terra marca o zero. Chave aberta, ramo sem corrente.
- Confira com as potências: fornecido igual a recebido.

## Fontes {#fontes}

- Halliday, Resnick e Walker, *Fundamentos de física*, v. 3, 9. ed., LTC, 2009, capítulo 26: seções 26-2 (corrente), 26-4 e 26-5 (resistência e lei de Ohm) e 26-7 (potência). Capítulo 27: 27-2 e 27-3 (fem), 27-4 e 27-5 (uma malha, resistência interna e série), 27-6 (potencial entre dois pontos) e 27-7 (várias malhas). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/hrw9/details.html)
- Liao, Dourmashkin e Belcher, notas de aula do MIT 8.02, capítulo 7, Direct-Current Circuits: 7.2 (fem), 7.3 (série e paralelo), 7.4 (leis de Kirchhoff e os sinais) e 7.8 (estratégia). [PDF](https://web.mit.edu/8.02t/www/802TEAL3D/visualizations/coursenotes/modules/guide07.pdf)
- Ling, Moebs e Sanny, *University Physics*, v. 2, OpenStax, 2016, seções [9.4](https://openstax.org/books/university-physics-volume-2/pages/9-4-ohms-law), [9.5](https://openstax.org/books/university-physics-volume-2/pages/9-5-electrical-energy-and-power), [10.1](https://openstax.org/books/university-physics-volume-2/pages/10-1-electromotive-force), [10.2](https://openstax.org/books/university-physics-volume-2/pages/10-2-resistors-in-series-and-parallel) e [10.3](https://openstax.org/books/university-physics-volume-2/pages/10-3-kirchhoffs-rules). Para ler outra explicação.
- PhET, Universidade do Colorado, simulação *Kit para Montar um Circuito DC*: monte os circuitos desta aula e meça. [Abrir](https://phet.colorado.edu/pt_BR/simulations/circuit-construction-kit-dc)
