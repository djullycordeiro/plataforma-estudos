---
de: Eletromag
assunto: Capacitores
resumo: Como duas placas guardam carga e energia, como juntar vários capacitores e o que muda com um isolante no meio.
conferida: 2026-12-26
---

## O flash da câmera {#problema}

A bateria de uma câmera não consegue soltar energia tão depressa quanto um flash precisa. A saída é carregar uma peça durante alguns segundos e descarregar tudo em um milésimo. Essa peça é o **capacitor**.

Ele tem dois condutores separados por um isolante. Os dois se chamam **placas**, mesmo quando não são planos. Ligada a eles, a bateria tira elétrons de uma placa e empurra para a outra, pelo fio de fora. Uma placa fica com $+Q$, e a outra, com $-Q$. Elas se atraem, mas o isolante não deixa a carga atravessar. O capacitor está **carregado**.

::: cuidado “Carga do capacitor” é a de uma placa só
Somando as duas placas, o total é zero. Quando a questão diz “carga de 5 µC”, uma placa tem +5 µC, e a outra, −5 µC.
:::

## Capacitância {#capacitancia}

Mais carga nas placas quer dizer mais campo entre elas, e mais campo quer dizer mais tensão. As três crescem juntas: dobrar a carga dobra a tensão. Então a divisão de uma pela outra dá sempre o mesmo número, que é uma marca de cada capacitor.

::: formula Capacitância {#definicao}
$$ Q = C\,V $$
representa: Quanta carga cabe em cada placa, para cada volt de tensão. Pense na largura de um balde: no mais largo, a mesma água sobe menos.
letras:
- $Q$ | carga de uma das placas, sem sinal | coulomb, C
- $C$ | capacitância | farad, F, igual a C/V
- $V$ | tensão entre as placas | volt, V
usar: Em um capacitor de cada vez, para passar de carga a tensão e de tensão a carga.
condicoes: $C$ depende só da forma, do tamanho e do material entre as placas. Mudar $Q$ ou $V$ não muda $C$.
reconhecer: “Carga armazenada”, “tensão no capacitor de 5 µF”.
relacoes: A tensão é a mesma da aula de [potencial](eletromag/potencial#potencial). Um farad é enorme. Os valores comuns vão de pF, $10^{-12}$ F, a mF, $10^{-3}$ F.
:::

## Calcular a capacitância {#calcular}

O caminho é o mesmo para qualquer forma:

1. **Suponha** uma carga $+Q$ em uma placa e $-Q$ na outra.
2. **Ache o campo** entre elas, com a [lei de Gauss](eletromag/gauss#lei).
3. **Integre o campo** de uma placa até a outra. Essa é a [tensão](eletromag/potencial#integral).
4. **Divida:** $C = Q/V$. A carga que você supôs some na divisão. Se ela não sumiu, há erro.

### Placas paralelas {#placas}

![Duas placas de frente uma para a outra, a da esquerda positiva, ligadas a uma bateria. Entre elas, setas paralelas da positiva para a negativa](placas.svg "Entre as placas, o campo é igual em todos os pontos. Fora delas, quase não há campo.")

Cada placa, sozinha, cria um campo $\frac{\sigma}{2\varepsilon_0}$, em que $\sigma = Q/A$ é a [carga por área](eletromag/gauss#plano). Entre as placas, os dois campos apontam para o mesmo lado e se somam: $E = \frac{\sigma}{\varepsilon_0}$. Fora, eles se cancelam.

Como o campo é uniforme, a tensão é $V = Ed$. Então:

$$ C = \frac{Q}{E\,d} = \frac{Q}{\frac{Q}{\varepsilon_0 A}\,d} = \frac{\varepsilon_0 A}{d} $$

::: formula Placas paralelas {#formula-das-placas}
$$ C = \frac{\varepsilon_0 A}{d} $$
representa: A capacitância de duas placas planas, uma de frente para a outra.
letras:
- $\varepsilon_0$ | constante do vácuo, $8,85 \times 10^{-12}$ | F/m
- $A$ | área de **uma** placa, só a parte que tem a outra na frente | m²
- $d$ | distância entre as placas | m
usar: Quando o enunciado dá área e distância.
condicoes: Placas próximas, comparadas com o tamanho delas, e ar ou vácuo no meio. Só assim o campo é uniforme e o efeito das bordas não conta.
reconhecer: “Placas paralelas”, “placas de área A separadas por d”.
relacoes: Placa maior tem mais lugar para a carga. Placas mais próximas chegam à mesma tensão só com mais carga. Entre elas, $E = V/d$.
:::

### Outras formas {#outras-formas}

Os quatro passos, com o campo do [cilindro](eletromag/gauss#cilindro) e o da [esfera](eletromag/gauss#esfera), dão:

| Forma | Capacitância |
|---|---|
| cilindros de raios $a$ e $b$, um dentro do outro, de comprimento $L$ | $\frac{2\pi\varepsilon_0 L}{\ln(b/a)}$ |
| esferas de raios $a$ e $b$, uma dentro da outra | $4\pi\varepsilon_0\,\frac{ab}{b - a}$ |
| uma esfera sozinha, de raio $R$ | $4\pi\varepsilon_0 R$ |

Não decore a tabela: refaça os passos. O logaritmo do cilindro, por exemplo, vem de integrar um campo que cai com $1/r$.

## Juntar capacitores {#associacao}

![Em cima, dois capacitores em caminhos separados entre A e B. Embaixo, dois capacitores no mesmo caminho entre A e B](capacitores.svg "Em paralelo, a tensão é a mesma. Em série, a carga é a mesma.")

**Em paralelo**, as pontas dos dois estão nos mesmos pontos. A tensão é uma só, e as cargas se somam: $Q = C_1 V + C_2 V$. Dividindo por $V$, as capacitâncias se somam. É como juntar dois baldes pelo fundo: a largura total é a soma.

**Em série**, repare no pedaço do meio, formado pela placa direita do primeiro, o fio e a placa esquerda do segundo. Ele não está ligado a mais nada. Começou neutro e continua neutro: se uma ponta fica com $-Q$, a outra fica com $+Q$. Por isso **a carga é a mesma nos dois**. As tensões se somam: $V = \frac{Q}{C_1} + \frac{Q}{C_2}$. Dividindo por $Q$, somam-se os inversos.

::: formula Capacitância equivalente {#equivalente}
$$
\begin{aligned}
\text{paralelo:} \quad C &= C_1 + C_2 + \ldots \\
\text{série:} \quad \frac{1}{C} &= \frac{1}{C_1} + \frac{1}{C_2} + \ldots
\end{aligned}
$$
representa: O capacitor único que guarda a mesma carga quando recebe a mesma tensão.
letras:
- $C$ | capacitância equivalente | F
- $C_1$, $C_2$ | cada capacitor do grupo | F
usar: Para encolher o circuito até sobrar um capacitor. Ache a carga dele. Depois volte abrindo: em cada passo de série a carga é a mesma, e em cada passo de paralelo a tensão é a mesma.
condicoes: Na série, os capacitores precisam estar descarregados antes de serem ligados.
reconhecer: Vários capacitores e uma bateria só.
relacoes: É o **contrário** dos [resistores](eletromag/circuitos#equivalente): aqui, quem soma direto é o paralelo. Com dois em série, $C = \frac{C_1 C_2}{C_1 + C_2}$, menor que o menor deles.
:::

::: confira
Dois capacitores em série, de 2,0 µF e 6,0 µF, estão ligados a 12 V. Em qual deles a tensão é maior?
resposta:
No de **2,0 µF**. A carga é a mesma nos dois, e $V = Q/C$: o menor fica com mais tensão. O equivalente é $\frac{2 \cdot 6}{8} = 1,5$ µF, a carga é 18 µC, e as tensões são 9,0 V e 3,0 V.
:::

### Quando não é série nem paralelo: simetria {#simetria}

![Uma ponte: dois capacitores iguais saindo de A, dois chegando em B, e um quinto ligando os dois pontos do meio, M e N](ponte.svg "M e N são imagens um do outro no espelho. O potencial dos dois é igual.")

Nenhum par desta rede está em série ou em paralelo. Mas, se os quatro de fora são iguais, o desenho não muda quando você troca M por N. Então os dois pontos têm o **mesmo potencial**. Daí saem duas simplificações:

- entre M e N não há tensão, então o capacitor do meio fica sem carga e **pode ser apagado**;
- pontos de mesmo potencial **podem ser juntados** em um só.

Use a que deixar o desenho mais fácil. A mesma ideia resolve redes grandes, até um cubo com um capacitor em cada aresta. Ligado por dois cantos opostos, ele vira três grupos em série: 3 em paralelo, depois 6, depois 3.

## A energia guardada {#energia}

Carregar dá trabalho. O primeiro elétron passa de graça, mas cada pedacinho seguinte de carga tem que vencer a tensão que já existe, $q/C$. Some o trabalho de todos, do vazio até a carga $Q$:

$$ U = \int_0^Q \frac{q}{C}\,dq = \frac{Q^2}{2C} $$

::: formula Energia de um capacitor {#formula-da-energia}
$$ U = \frac{Q^2}{2C} = \frac{1}{2}\,C V^2 = \frac{1}{2}\,Q V $$
representa: O trabalho gasto para carregar, que fica guardado no campo entre as placas.
letras:
- $U$ | energia | joule, J
- $Q$ | carga de uma placa | C
- $C$ | capacitância | F
- $V$ | tensão | V
usar: As três formas são iguais. Escolha a que tem o que **não muda**. Desligado de tudo, a carga não muda: use $Q^2/2C$. Ligado à bateria, a tensão não muda: use $CV^2/2$.
condicoes: Qualquer capacitor, com ou sem isolante no meio.
reconhecer: “Energia armazenada”, “trabalho para afastar as placas”.
relacoes: O $\frac{1}{2}$ existe porque a tensão sobe de 0 até $V$ enquanto a carga chega. A bateria entrega $QV$, o dobro. A outra metade vira calor nos fios.
:::

Divida a energia das placas paralelas pelo volume entre elas, $A \cdot d$. A área e a distância somem, e sobra só o campo:

::: formula Densidade de energia {#densidade}
$$ u = \frac{1}{2}\,\varepsilon_0 E^2 $$
representa: A energia guardada em cada metro cúbico de espaço onde existe um campo elétrico.
letras:
- $u$ | energia por volume | J/m³
- $\varepsilon_0$ | constante do vácuo | F/m
- $E$ | campo naquele ponto | V/m
usar: Quando a questão pede a energia em uma região, ou quando o campo muda de ponto a ponto. Nesse caso, integre $u$ no volume.
condicoes: Campo no vácuo ou no ar.
reconhecer: “Densidade de energia”, “energia no campo em volta da esfera”.
relacoes: Foi deduzida com placas, mas vale para qualquer campo. O campo magnético tem uma [fórmula irmã](eletromag/rc-rl#energia-do-indutor).
:::

### A força entre as placas {#forca}

As placas se atraem. Com que força? A tentação é usar $QE$, com o campo inteiro. Mas metade dele foi criada pela própria placa, e uma placa não empurra a si mesma. Só conta o campo da **outra**, $\frac{\sigma}{2\varepsilon_0}$:

::: formula Força entre as placas {#forca-das-placas}
$$ F = \frac{Q^2}{2\varepsilon_0 A} $$
representa: A atração que uma placa faz na outra.
letras:
- $F$ | força em cada placa | newton, N
- $Q$ | carga de uma placa | C
- $A$ | área de uma placa | m²
usar: Quando uma placa pode se mexer: presa a uma mola, pendurada ou puxada por alguém.
condicoes: Placas paralelas próximas, com ar ou vácuo no meio.
reconhecer: “A placa de baixo é fixa, e a de cima está presa a…”.
relacoes: A distância não aparece. Com a carga fixa, a força é a mesma de perto e de longe, e afastar as placas de $x$ custa $F x$ de trabalho.
:::

## Um isolante no meio {#dieletrico}

Quase todo capacitor tem um material isolante entre as placas, o **dielétrico**: plástico, papel, cerâmica. As cargas dele não andam, mas cada molécula se estica ou gira um pouco. O lado negativo dela se volta para a placa positiva.

![À esquerda, as placas com ar. À direita, com um isolante: suas moléculas viram, e aparecem cargas opostas junto das placas](dieletrico.svg "No meio do material, + e − vizinhos se cancelam. Sobra uma camada em cada face, contra o campo das placas.")

Nas faces do material aparecem cargas contrárias às das placas. Elas criam um campo no sentido oposto, e o campo total **diminui**. Com a mesma carga e menos campo, a tensão cai. Se $V$ cai e $Q$ fica igual, a capacitância $Q/V$ sobe.

::: formula Capacitor com dielétrico {#formula-do-dieletrico}
$$ C = \kappa\,C_0 $$
representa: O isolante multiplica a capacitância por $\kappa$.
letras:
- $\kappa$ | constante dielétrica do material, sempre maior que 1 | sem unidade
- $C_0$ | a capacitância do mesmo capacitor com ar | F
usar: Quando algum material enche o espaço entre as placas.
condicoes: O material enche **todo** o espaço. Se enche só uma parte, troque por dois capacitores: camadas uma sobre a outra ficam em série, e pedaços lado a lado ficam em paralelo.
reconhecer: “Constante dielétrica”, “uma placa de vidro é introduzida”.
relacoes: No ar, $\kappa$ é quase 1. No papel, perto de 3,7. No vidro, de 4 a 6. Na água, 80. Nas fórmulas com $\varepsilon_0$, troque por $\kappa\varepsilon_0$.
:::

O que muda ao pôr o isolante depende de a bateria ainda estar ligada:

| Grandeza | Bateria desligada antes | Bateria ligada o tempo todo |
|---|---|---|
| capacitância | × κ | × κ |
| carga | **não muda** | × κ |
| tensão | ÷ κ | **não muda** |
| campo | ÷ κ | não muda |
| energia | ÷ κ | × κ |

Desligado, a carga não tem para onde ir. Ligado, a bateria mantém a tensão e manda mais carga. Descubra qual das duas não muda, e o resto sai de $Q = CV$.

O isolante também permite uma tensão maior. Todo material tem um limite de campo, a **rigidez dielétrica**. Acima dele, salta uma faísca e o capacitor estraga. No ar, o limite é de uns $3 \times 10^6$ V/m.

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que usar |
|---|---|
| área e distância das placas | [$\varepsilon_0 A/d$](#formula-das-placas) |
| dois cilindros ou duas esferas | os [quatro passos](#calcular) |
| vários capacitores, uma bateria | [reduza](#equivalente), ache $Q$ e volte abrindo |
| uma rede que não se reduz | procure [simetria](#simetria) |
| “desligado da fonte” | $Q$ não muda |
| “mantido ligado à fonte” | $V$ não muda |
| um capacitor carregado ligado a outro | a carga total se conserva, e a tensão final é igual nos dois |
| placa presa a uma mola | [força entre as placas](#forca-das-placas) igual à da mola |

## Exemplos resolvidos {#exemplos}

::: exemplo Duas chapas e uma bateria de 12 V
Duas chapas de 200 cm², separadas por 1,0 mm de ar, são ligadas a 12 V. Ache a capacitância, a carga, o campo e a energia. Que tensão elas aguentam antes de saltar uma faísca?
resolucao:
1. **As unidades.** $A = 200 \times 10^{-4} = 2,0 \times 10^{-2}$ m² e $d = 1,0 \times 10^{-3}$ m.
2. **A capacitância.**

   $$
   \begin{aligned}
   C &= \frac{8,85 \times 10^{-12} \cdot 2,0 \times 10^{-2}}{1,0 \times 10^{-3}} \\
     &= 1,8 \times 10^{-10}\un{F}
   \end{aligned}
   $$

3. **A carga.** $Q = CV = 1,77 \times 10^{-10} \cdot 12 = 2,1 \times 10^{-9}$ C.
4. **O campo.** $E = V/d = 12 / 10^{-3} = 1,2 \times 10^4$ V/m.
5. **A energia.** $U = \frac{1}{2}CV^2 = 0,5 \cdot 1,77 \times 10^{-10} \cdot 144 = 1,3 \times 10^{-8}$ J.
6. **O limite.** $V = E_{\text{max}}\,d = 3 \times 10^6 \cdot 10^{-3} = 3$ kV.

O erro mais comum aqui é a área: 1 cm² vale $10^{-4}$ m², e não $10^{-2}$.
:::

::: exemplo Encolher e abrir de volta
Um capacitor de 4,0 µF está em série com dois em paralelo, de 3,0 µF e 9,0 µF. O conjunto recebe 12 V. Ache a carga e a tensão de cada um, e a energia total.

![Capacitor de 4 microfarads em série com um par em paralelo, de 3 e 9 microfarads, ligados a 12 volts](mista.svg "O par em paralelo vira um só, de 12 µF.")

resolucao:
1. **O paralelo.** $3,0 + 9,0 = 12$ µF.
2. **A série.** $C = \frac{4,0 \cdot 12}{4,0 + 12} = 3,0$ µF.
3. **A carga do equivalente.** $Q = 3,0 \cdot 12 = 36$ µC.
4. **Abrindo a série.** A carga é a mesma: 36 µC no de 4,0 µF e 36 µC no par. As tensões são $36/4,0 = 9,0$ V e $36/12 = 3,0$ V. Somam 12 V.
5. **Abrindo o paralelo.** A tensão é a mesma, 3,0 V. As cargas são $3,0 \cdot 3,0 = 9,0$ µC e $9,0 \cdot 3,0 = 27$ µC. Somam 36 µC.
6. **A energia.** $U = \frac{1}{2} \cdot 3,0 \cdot 12^2 = 216$ µJ.

Confira pela soma das três: $162 + 13,5 + 40,5 = 216$ µJ.
:::

::: exemplo Um cheio e um vazio
Um capacitor de 6,0 µF é carregado a 20 V e desligado da bateria. Depois é ligado a outro, de 4,0 µF, vazio. Qual é a tensão final? A energia se conserva?
resolucao:
1. **O que não muda.** A carga não tem para onde sair: $Q = 6,0 \cdot 20 = 120$ µC, agora dividida entre os dois.
2. **O que fica igual.** As pontas estão ligadas, então a tensão é a mesma: os dois estão em paralelo, com $6,0 + 4,0 = 10$ µF.
3. **A tensão final.** $V = 120 / 10 = 12$ V. As cargas são 72 µC e 48 µC.
4. **A energia.** Antes, $\frac{1}{2} \cdot 6,0 \cdot 20^2 = 1200$ µJ. Depois, $\frac{1}{2} \cdot 10 \cdot 12^2 = 720$ µJ.

A carga se conserva, e a energia do conjunto **não**: 480 µJ viraram calor nos fios enquanto a carga passava de um para o outro. Igualar as energias, como em uma colisão elástica, daria a resposta errada.
:::

::: exemplo A folha de plástico
Um capacitor de 100 pF está ligado a 50 V. Uma folha de plástico com $\kappa = 2,5$ vai encher o espaço entre as placas. O que acontece com a carga, a tensão e a energia se a bateria for desligada antes? E se continuar ligada?
resolucao:
1. **Antes da folha.** $Q = 100 \cdot 50 = 5,0$ nC, e $U = \frac{1}{2} \cdot 100 \times 10^{-12} \cdot 50^2 = 125$ nJ.
2. **Com a folha**, nos dois casos, $C = 2,5 \cdot 100 = 250$ pF.
3. **Bateria desligada.** $Q$ continua 5,0 nC. A tensão cai para $\frac{5,0 \times 10^{-9}}{250 \times 10^{-12}} = 20$ V, e a energia, para $\frac{1}{2} Q V = 50$ nJ.
4. **Bateria ligada.** $V$ continua 50 V. A carga sobe para $250 \cdot 50 = 12,5$ nC, e a energia, para 312,5 nJ.

Para onde foram os 75 nJ do primeiro caso? As placas **puxam** a folha para dentro, e essa força faz trabalho. No segundo caso, a bateria pagou a diferença.
:::

## Resumo {#resumo}

- $Q = CV$, com a carga de uma placa. $C$ só depende da forma e do material.
- Placas paralelas: $C = \varepsilon_0 A/d$ e $E = V/d$.
- Paralelo: mesma tensão, somam-se as capacitâncias. Série: mesma carga, somam-se os inversos.
- Pontos simétricos têm o mesmo potencial: dá para juntar, ou apagar o que está entre eles.
- Energia: $Q^2/2C$ com a carga fixa, $CV^2/2$ com a tensão fixa.
- Dielétrico: $C = \kappa C_0$. Pergunte sempre se a bateria continua ligada.
- Ligar um cheio a um vazio conserva a carga, e não a energia.

## Fontes {#fontes}

- Halliday, Resnick e Walker, *Fundamentos de física*, v. 3, 9. ed., LTC, 2009, capítulo 25: seções 25-2 e 25-3 (capacitância e como calcular), 25-4 (paralelo e série), 25-5 (energia no campo), 25-6 e 25-7 (dielétricos). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/hrw9/details.html)
- Liao, Dourmashkin e Belcher, notas de aula do MIT 8.02, capítulo 5, Capacitance and Dielectrics: 5.2 (cálculo, com cilindro e esfera), 5.3 (associações), 5.4 (energia), 5.5 (dielétricos, com a tabela de constantes) e 5.9 (estratégia). O exercício resolvido 5.10.4 prende uma placa a uma mola. [PDF](https://web.mit.edu/8.02t/www/802TEAL3D/visualizations/coursenotes/modules/guide05.pdf)
- Ling, Moebs e Sanny, *University Physics*, v. 2, OpenStax, 2016, seções [8.1](https://openstax.org/books/university-physics-volume-2/pages/8-1-capacitors-and-capacitance), [8.2](https://openstax.org/books/university-physics-volume-2/pages/8-2-capacitors-in-series-and-in-parallel), [8.3](https://openstax.org/books/university-physics-volume-2/pages/8-3-energy-stored-in-a-capacitor) e [8.4](https://openstax.org/books/university-physics-volume-2/pages/8-4-capacitor-with-a-dielectric). Para ler outra explicação.
- PhET, Universidade do Colorado, simulação *Capacitor Lab: Basics*, em português: mude a área e a distância e veja a carga e a energia. [Abrir](https://phet.colorado.edu/pt_BR/simulations/capacitor-lab-basics)
