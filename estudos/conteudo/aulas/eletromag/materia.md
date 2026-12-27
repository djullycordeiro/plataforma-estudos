---
de: Eletromag
assunto: Magnetismo na matéria
resumo: O que cada material faz perto de um ímã, por que só alguns viram ímãs e como isso aparece nas contas.
conferida: 2026-12-26
---

## O prego e a lata {#problema}

Um ímã de geladeira segura um prego de aço e não segura uma lata de alumínio. Os dois são de metal, e os dois conduzem corrente. O que o ferro tem que o alumínio não tem?

A resposta curta: quase todo material tem ímãs minúsculos dentro dele. A diferença é se eles se **organizam** ou não.

## Um ímã em cada elétron {#atomos}

Um elétron em volta do núcleo é uma corrente minúscula, e toda corrente fechada tem [momento magnético](eletromag/forca-magnetica#momento). Além disso, cada elétron tem um momento próprio, chamado **spin**, como se fosse um ímã de nascença. A medida natural é o **magneton de Bohr**: $\mu_B = 9,27 \times 10^{-24}$ A·m².

Na maior parte dos átomos, os elétrons formam pares com momentos contrários, e o total é zero, ou quase. Em outros sobra um pouco, e o átomo inteiro vira um pequeno ímã.

Para saber o que um pedaço de material faz, some os momentos de todos os átomos:

::: formula Magnetização {#magnetizacao}
$$ M = \frac{\text{soma dos momentos}}{\text{volume}} $$
representa: O quanto os ímãs minúsculos estão organizados. A soma é de setas: se cada uma aponta para um lado, dá zero.
letras:
- $M$ | magnetização | A/m
- momento de cada átomo, $\mu$ | força do ímã de um átomo | A·m²
- volume | tamanho da amostra | m³
usar: Para o maior valor possível, suponha todos alinhados: $M = n\mu$, com $n$ átomos por metro cúbico.
condicoes: É uma média, em um pedaço com muitos átomos.
reconhecer: “Magnetização de saturação”, “momento de dipolo por unidade de volume”.
relacoes: O material magnetizado cria um campo próprio. Em uma barra comprida, o campo total dentro é $B = B_0 + \mu_0 M$, com $B_0$ o campo aplicado de fora.
:::

::: formula Suscetibilidade {#suscetibilidade}
$$ B = (1 + \chi)\,B_0 $$
representa: O quanto o material aumenta ou diminui o campo que você aplica.
letras:
- $B$ | campo total dentro do material | T
- $B_0$ | campo aplicado, o que haveria sem o material | T
- $\chi$ | suscetibilidade magnética | sem unidade
usar: Para classificar um material, ou para achar o campo dentro dele.
condicoes: Diamagnéticos e paramagnéticos. No ferro, $\chi$ não é um número fixo: depende do campo e do passado da peça.
reconhecer: “Suscetibilidade”, “permeabilidade relativa”, “núcleo de ferro”.
relacoes: O número $1 + \chi$ se chama **permeabilidade relativa**, $\kappa_m$. É a prima da [constante dielétrica](eletromag/capacitores#formula-do-dieletrico). Com o material enchendo a bobina, troque $\mu_0$ por $\kappa_m\,\mu_0$ nas fórmulas.
:::

## Os três tipos {#tipos}

| Tipo | Suscetibilidade | Perto de um ímã |
|---|---|---|
| diamagnético | **negativa** e minúscula, até uns $-10^{-5}$ | é repelido, quase nada |
| paramagnético | **positiva** e pequena, de $10^{-6}$ a $10^{-3}$ | é atraído, quase nada |
| ferromagnético | **enorme**, centenas ou milhares | é atraído com força, e pode virar ímã |

### Diamagnético: contra o campo {#dia}

São os materiais em que os átomos não têm momento próprio: água, cobre, chumbo, bismuto. Quando o campo é aplicado, o movimento dos elétrons muda um pouquinho, e, como na [lei de Lenz](eletromag/inducao#lenz), a mudança é **contra** o campo. O resultado é um campo total um pouco menor e uma repulsão fraca.

Esse efeito existe em toda a matéria. Nos outros dois tipos, ele só fica escondido por um efeito maior.

### Paramagnético: a favor, mas bagunçado {#para}

Aqui os átomos têm momento próprio: alumínio, tungstênio, oxigênio. O campo tenta alinhar todos. Mas os átomos se agitam por causa da temperatura e trombam o tempo todo. Só uma fração minúscula fica alinhada, e some assim que o campo é desligado.

::: formula Lei de Curie {#curie}
$$ M = C\,\frac{B_0}{T} $$
representa: Uma disputa. O campo organiza, e a temperatura bagunça.
letras:
- $M$ | magnetização | A/m
- $C$ | constante de Curie, de cada material | A·K/(m·T)
- $B_0$ | campo aplicado | T
- $T$ | temperatura | **kelvin**, K
usar: Para comparar a mesma amostra em duas situações.
condicoes: Paramagnéticos, com poucos átomos alinhados: campo não muito forte e temperatura não muito baixa.
reconhecer: “A temperatura é reduzida à metade”.
relacoes: O $C$ aqui não é capacitância, e o $T$ não é tesla. Celsius não serve: some 273.
:::

::: confira
Uma amostra paramagnética tem magnetização de 200 A/m em 300 K. A temperatura cai para 150 K, e o campo aplicado dobra. Quanto vale a nova magnetização?
resposta:
**800 A/m.** Metade da temperatura dobra $M$, e o dobro do campo dobra de novo: $200 \cdot 2 \cdot 2$.
:::

### Ferromagnético: os vizinhos combinam {#ferro}

No ferro, no níquel e no cobalto, átomos vizinhos exercem um efeito forte uns sobre os outros, que só a mecânica quântica explica. Eles preferem apontar **para o mesmo lado**, sem campo nenhum de fora. Formam-se regiões inteiras alinhadas, os **domínios**.

![À esquerda, quatro domínios com setas para lados diferentes. À direita, com um campo aplicado, o domínio a favor cresceu, e quase todas as setas apontam para o mesmo lado](dominios.svg "Sem campo, os domínios se cancelam. Com campo, os que estão a favor crescem.")

Um prego comum não é um ímã porque os domínios dele apontam para todos os lados e se cancelam. Quando o ímã chega perto, os domínios a favor crescem e os outros giram. O prego **vira um ímã** por um tempo, e é atraído com força. No alumínio não há domínios. Está respondida a pergunta do começo.

Esquentar demais desfaz a combinação. Acima da **temperatura de Curie**, 770 °C no ferro, a agitação ganha, e o material vira um paramagnético comum.

## A memória do ferro {#histerese}

Ponha um pedaço de ferro em uma bobina. Aumente a corrente, depois diminua até zero, inverta e repita. O campo no ferro não volta pelo mesmo caminho:

![Uma curva fechada em forma de folha: na ida e na volta, o campo no ferro é diferente para o mesmo campo aplicado](histerese.svg "Com o campo aplicado de volta a zero, ainda sobra campo no ferro.")

Leia a curva em quatro paradas:

1. **Saturação.** Quase todos os domínios estão alinhados. Mais corrente quase não ajuda.
2. **Campo que sobra.** Com a corrente em zero, os domínios não se bagunçam todos. O ferro ficou magnetizado: é assim que se faz um **ímã permanente**.
3. **Para apagar**, é preciso um campo no sentido contrário. Calor e pancadas também desorganizam.
4. **A área** dentro da curva é a energia que vira calor em cada volta.

Esse atraso se chama **histerese**. Para um ímã permanente, serve um material de curva larga, que não se apaga à toa. No núcleo de um [transformador](eletromag/alternada#transformador), que dá 60 voltas por segundo, a curva precisa ser estreita, para não esquentar.

::: cuidado Magnetizável não é o mesmo que ímã
Ferro é ferromagnético, e nem por isso todo pedaço de ferro é um ímã. O tipo diz o que o material **pode** fazer. Ser ímã depende do que já aconteceu com aquela peça.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que responder |
|---|---|
| suscetibilidade negativa, repelido | [diamagnético](#dia) |
| positiva e pequena, muda com a temperatura | [paramagnético](#para) |
| domínios, histerese, ímã permanente | [ferromagnético](#ferro) |
| duas temperaturas, dois campos | [lei de Curie](#curie), em kelvin |
| bobina com núcleo de ferro | campo sem o núcleo vezes $\kappa_m$ |
| todos os átomos alinhados | $M = n\mu$, e o campo é $\mu_0 M$ |
| acima da temperatura de Curie | o ferro vira paramagnético |

## Exemplos resolvidos {#exemplos}

::: exemplo Três amostras
Três barras são postas, uma de cada vez, em um campo aplicado de 0,50000 T. O campo medido dentro delas é 0,50001 T na barra A, 0,499995 T na barra B e 1,4 T na barra C. De que tipo é cada uma?
resolucao:
1. **Isole a suscetibilidade.** De $B = (1 + \chi)B_0$, sai $\chi = \frac{B - B_0}{B_0}$.
2. **Barra A.** $\chi = \frac{0,00001}{0,5} = +2 \times 10^{-5}$: positiva e pequena, **paramagnética**. É parecida com o alumínio, que tem $2,2 \times 10^{-5}$.
3. **Barra B.** $\chi = \frac{-0,000005}{0,5} = -1 \times 10^{-5}$: negativa, **diamagnética**. É parecida com o cobre e com a água.
4. **Barra C.** O campo quase triplicou. Só pode ser **ferromagnética**. Neste caso, $\chi = 1,8$ só vale para esta situação, com o ferro quase saturado.
:::

::: exemplo Um eletroímã
Um solenoide comprido tem 1000 voltas por metro e corrente de 2,0 A. Ache o campo com ar dentro e com um núcleo de ferro de $\kappa_m = 500$.
resolucao:
1. **Com ar.** $B_0 = \mu_0 n I = 4\pi \times 10^{-7} \cdot 1000 \cdot 2,0 = 2,5 \times 10^{-3}$ T.
2. **Com ferro.** $B = \kappa_m B_0 = 500 \cdot 2,51 \times 10^{-3} = 1,3$ T.

O fio, sozinho, faz quase nada. Quem levanta o carro no ferro-velho é o ferro: a corrente só organiza os domínios. Desligue a corrente, e o carro cai.
:::

::: exemplo O máximo do ferro
Cada átomo de ferro tem momento de $2,1 \times 10^{-23}$ A·m², e há $8,5 \times 10^{28}$ átomos por metro cúbico. Qual é o maior campo que o ferro acrescenta?
resolucao:
1. **Todos alinhados.** $M = n\mu = 8,5 \times 10^{28} \cdot 2,1 \times 10^{-23} = 1,8 \times 10^6$ A/m.
2. **O campo.** $\mu_0 M = 4\pi \times 10^{-7} \cdot 1,8 \times 10^6 = 2,2$ T.

É o teto do ferro. Depois disso, aumentar a corrente só acrescenta o campo da própria bobina. Por isso os campos de 10 T são feitos com fios supercondutores, sem contar com o ferro.
:::

::: exemplo Por que o paramagnetismo é tão fraco
Compare a energia que alinha um momento de $9,3 \times 10^{-24}$ A·m² em um campo de 1,0 T com a energia de agitação, $k_B T$, a 300 K. A constante de Boltzmann é $k_B = 1,38 \times 10^{-23}$ J/K.
resolucao:
1. **A energia de alinhamento.** $\mu B = 9,3 \times 10^{-24} \cdot 1,0 = 9,3 \times 10^{-24}$ J.
2. **A energia de agitação.** $k_B T = 1,38 \times 10^{-23} \cdot 300 = 4,1 \times 10^{-21}$ J.
3. **A razão.** $\frac{4,1 \times 10^{-21}}{9,3 \times 10^{-24}} \approx 450$.

Mesmo em um campo forte, a bagunça ganha por 450 a 1. Só esfriando muito, ou com vizinhos que se ajudam, como no ferro, a organização vence.
:::

## Resumo {#resumo}

- Elétrons são ímãs minúsculos. Magnetização é a soma dos momentos por volume.
- $B = (1 + \chi)B_0$. O sinal e o tamanho de $\chi$ dizem o tipo.
- Diamagnético: contra o campo, fraco. Paramagnético: a favor, fraco, piora com o calor.
- Ferromagnético: domínios alinhados, efeito enorme, guarda memória.
- Lei de Curie: $M = C B_0/T$, em kelvin.
- Histerese: o campo não volta pelo mesmo caminho. A área é energia perdida.
- Acima da temperatura de Curie, o ferro deixa de ser ferromagnético.

## Fontes {#fontes}

- Halliday, Resnick e Walker, *Fundamentos de física*, v. 3, 9. ed., LTC, 2009, capítulo 32: seções 32-6 (ímãs), 32-7 (magnetismo e elétrons), 32-8 (materiais magnéticos) e 32-9 a 32-11 (os três tipos). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/hrw9/details.html)
- Liao, Dourmashkin e Belcher, notas de aula do MIT 8.02, capítulo 9, seção 9.6: magnetização, paramagnetismo e lei de Curie, diamagnetismo e ferromagnetismo, com as faixas de suscetibilidade. [PDF](https://web.mit.edu/8.02t/www/802TEAL3D/visualizations/coursenotes/modules/guide09.pdf)
- Ling, Moebs e Sanny, *University Physics*, v. 2, OpenStax, 2016, [seção 12.7](https://openstax.org/books/university-physics-volume-2/pages/12-7-magnetism-in-matter), com uma tabela de suscetibilidades e a curva de histerese. Para ler outra explicação.
- Nave, *HyperPhysics*, Universidade do Estado da Geórgia, página “Magnetic Curie Temperatures”, com 1043 K para o ferro.
