---
de: Eletromag
assunto: Campo elétrico
resumo: De onde vem o campo, como somar o de várias cargas e o que ele faz com uma carga colocada nele.
conferida: 2026-12-26
---

## Uma força que não encosta {#problema}

Passe um pente no cabelo seco e aproxime de pedacinhos de papel. Eles pulam para o pente antes de encostar. Uma gota de óleo carregada pode até ficar parada no ar, sem nada segurando.

Ninguém tocou no papel nem na gota. Então de onde vem a força? Esta aula responde em quatro passos:

1. O que é **carga**, e quanto uma carga empurra outra.
2. O que é **campo**, e por que vale a pena inventar essa ideia.
3. Como achar o campo de **várias cargas**, ou de uma carga espalhada em um corpo.
4. O que o campo **faz** com uma carga colocada nele.

## Carga elétrica {#carga}

A matéria é feita de átomos, e os átomos têm prótons e elétrons. Os dois carregam uma propriedade chamada **carga elétrica**. As cargas têm o mesmo tamanho e sinais opostos: a do próton é positiva, a do elétron é negativa.

- Cargas de mesmo sinal se **repelem**. Cargas de sinais opostos se **atraem**.
- Um corpo com a mesma quantidade de prótons e elétrons é **neutro**. Quem ganha elétrons fica negativo, e quem perde fica positivo.
- Carga não se cria nem se destrói, só muda de lugar. É a **conservação da carga**.

A unidade é o coulomb (C). Um coulomb é muita coisa, então as questões usam pedaços dele:

| Nome | Símbolo | Vale |
|---|---|---|
| microcoulomb | µC | $10^{-6}$ C |
| nanocoulomb | nC | $10^{-9}$ C |
| picocoulomb | pC | $10^{-12}$ C |

::: formula Carga de um corpo {#quantizacao}
$$ q = \pm n e $$
representa: A carga vem em pacotinhos iguais. Toda carga é um número inteiro de vezes a carga de um próton ou de um elétron.
letras:
- $q$ | a carga do corpo | coulomb, C
- $n$ | quantos elétrons sobram ou faltam | número inteiro
- $e$ | a carga de um próton, $1,6 \times 10^{-19}$ | C
usar: Para trocar “quantos elétrons” por coulombs, e o contrário.
condicoes: Vale para qualquer corpo. Elétrons sobrando dão carga negativa. Elétrons faltando dão carga positiva.
reconhecer: “Número de elétrons em excesso”, “quantos elétrons foram retirados”.
relacoes: Costuma ser a última conta da questão. Você acha $q$ por outro caminho, como o [equilíbrio de uma gota](#exemplos), e termina com $n = |q|/e$.
:::

Mais uma diferença que vai importar. Em um **condutor**, como um metal, parte dos elétrons anda à vontade. Em um **isolante**, como vidro ou plástico, a carga fica onde foi colocada.

::: confira
Um pente ficou com −3,2 nC. Quantos elétrons ele ganhou?
resposta:
$n = \frac{3,2 \times 10^{-9}}{1,6 \times 10^{-19}} = 2,0 \times 10^{10}$. São vinte bilhões de elétrons, para uma carga pequena.
:::

## Quanto uma carga empurra outra {#coulomb}

No século 18, Charles de Coulomb mediu essa força com uma balança muito sensível e achou três regras:

- dobrar uma das cargas dobra a força;
- dobrar a distância divide a força por **quatro**;
- a força fica na reta que liga as duas cargas.

::: formula Lei de Coulomb {#lei-de-coulomb}
$$ F = \frac{k\,|q_1|\,|q_2|}{r^2} $$
representa: O tamanho da força entre duas cargas paradas. Cada uma sente a mesma força, em sentidos opostos.
letras:
- $F$ | o módulo da força | newton, N
- $q_1$ e $q_2$ | as duas cargas | C
- $r$ | a distância entre elas | metro, m
- $k$ | a constante elétrica, $9,0 \times 10^9$. Algumas provas escrevem $K$ | N·m²/C²
usar: Quando há poucas cargas pequenas e a pergunta é a força entre elas.
condicoes: Cargas paradas e pequenas perto da distância entre elas, chamadas de **pontuais**. Vale também para esferas com carga espalhada por igual, com $r$ medido de centro a centro.
reconhecer: “Partículas carregadas separadas por…”, “força eletrostática entre…”.
relacoes: Tem a mesma forma da gravitação de Newton, com carga no lugar de massa. A constante também aparece como $k = \frac{1}{4\pi\varepsilon_0}$, com $\varepsilon_0 = 8,85 \times 10^{-12}$ C²/(N·m²).
:::

As barras querem dizer que a fórmula dá só o **tamanho**. O sentido você decide no desenho: as cargas se atraem ou se repelem? Pôr o sinal da carga nesta conta costuma dar sentido errado depois.

::: confira
Duas cargas de 1,0 µC estão a 30 cm uma da outra. Qual é a força? E a 60 cm?
resposta:
$F = \frac{9,0 \times 10^9 \cdot (1,0 \times 10^{-6})^2}{0,30^2} = 0,10$ N. A 60 cm, a distância dobrou, então a força cai para um quarto: 0,025 N.
:::

## Campo: a força pronta para qualquer carga {#campo}

Imagine dez cargas presas em volta de um ponto P. Você quer saber a força sobre uma carga $q$ colocada em P. São dez contas de Coulomb. Se trocarem $q$ por outra carga, são mais dez.

Mas veja a lei de Coulomb: a força é sempre **proporcional a $q$**. Dá para separar a conta em duas partes. Uma depende só das dez cargas e do lugar. A outra é só $q$. A primeira parte é o **campo elétrico** em P. Você calcula uma vez, e ele serve para qualquer carga que alguém puser ali.

::: formula Força de um campo sobre uma carga {#forca}
$$ \vec{F} = q\,\vec{E} $$
representa: O campo $\vec{E}$ é a força que cada coulomb sentiria naquele ponto. Multiplicado pela carga, dá a força.
letras:
- $\vec{F}$ | a força sobre a carga colocada no ponto | N
- $q$ | essa carga, com o sinal | C
- $\vec{E}$ | o campo criado pelas **outras** cargas | N/C
usar: Quando o campo já é conhecido e a pergunta é sobre força, aceleração ou equilíbrio.
condicoes: $\vec{E}$ é o campo no ponto em que a carga está, sem contar o dela mesma.
reconhecer: “Uma carga é colocada em um campo de…”, “fica suspensa”, “é acelerada pelo campo”.
relacoes: Junto com $\vec{F} = m\vec{a}$, dá a aceleração $a = |q|E/m$. A unidade N/C é igual a volt por metro, V/m.
:::

O campo é um vetor. O sentido dele é o da força sobre uma carga **positiva**. Uma carga negativa é empurrada para o lado contrário ao campo.

::: formula Campo de uma carga pontual {#pontual}
$$ E = \frac{k\,|q|}{r^2} $$
representa: O tamanho do campo que a carga $q$ cria a uma distância $r$ dela.
letras:
- $E$ | o módulo do campo no ponto | N/C
- $q$ | a carga que **cria** o campo | C
- $r$ | a distância da carga até o ponto | m
- $k$ | constante elétrica, $9,0 \times 10^9$ | N·m²/C²
usar: Para cada partícula carregada de um desenho, uma de cada vez.
condicoes: Carga pontual e parada. Também vale fora de uma esfera com carga uniforme, com $r$ medido do centro.
reconhecer: “Determine o campo no ponto P” em um desenho com partículas.
relacoes: É a lei de Coulomb dividida pela carga colocada no ponto, que aqui nem precisa existir.
:::

![Duas cargas. Da positiva saem oito setas para fora. Na negativa entram oito setas](campo-carga.svg "O campo sai da carga positiva e entra na negativa.")

O sentido vem da pergunta “para onde iria uma carga positiva colocada aqui?”. Ela é empurrada para longe de uma carga positiva e puxada para uma negativa.

### Linhas de campo

Desenhar uma seta em cada ponto polui a figura. No lugar, desenham-se **linhas de campo**:

- elas saem das cargas positivas e entram nas negativas;
- em cada ponto, o campo segue a direção da linha;
- onde as linhas estão mais juntas, o campo é mais forte;
- duas linhas nunca se cruzam. No cruzamento, o campo teria duas direções, e a força sobre uma carga não pode apontar para dois lados.

## Várias cargas: some os vetores {#superposicao}

O campo de várias cargas é a soma dos campos de cada uma, como se as outras não estivessem lá. É o **princípio da superposição**. A soma é de vetores: só dá para somar os tamanhos direto quando todos apontam para o mesmo lado.

O caminho é sempre o mesmo:

1. **Desenhe** em P uma seta para cada carga: para longe das positivas, na direção das negativas.
2. **Calcule** o tamanho de cada seta, com $E = k|q|/r^2$.
3. **Procure simetria.** Setas iguais em lados opostos se cancelam, e você economiza conta.
4. **Decomponha** as que sobraram em $x$ e $y$.
5. **Some** as partes de $x$ entre si, e as de $y$ entre si.
6. **Junte**: $E = \sqrt{E_x^2 + E_y^2}$.

### Duas cargas iguais {#duas-iguais}

Duas cargas $q$ positivas estão no eixo $y$, uma em $a$ e outra em $-a$. O ponto P está no eixo $x$.

![Duas cargas iguais no eixo vertical e o ponto P à direita. Em P, uma seta desce para a direita, outra sobe para a direita, e a soma aponta para a direita](duas-cargas.svg "As partes verticais se cancelam. Sobra a soma das horizontais.")

As duas setas têm o mesmo tamanho, porque as distâncias são iguais. A parte vertical de uma cancela a da outra. As partes horizontais se somam. Cada uma é o tamanho da seta vezes o cosseno do ângulo com o eixo $x$, e esse cosseno é $x/r$:

$$ E = 2 \cdot \frac{kq}{r^2} \cdot \frac{x}{r} = \frac{2kqx}{(x^2 + a^2)^{3/2}} $$

O expoente $3/2$ vem de $r^3$, com $r = \sqrt{x^2 + a^2}$. Agora teste a fórmula em casos que você já conhece:

- No meio das duas cargas, $x = 0$ e o campo é zero. Faz sentido: as duas empurram com a mesma força, uma contra a outra.
- Muito longe, $a$ quase não conta, e sobra $\frac{2kq}{x^2}$. É o campo de uma carga só, de valor $2q$.

Testar casos fáceis acha a maioria dos erros de conta. Leva dez segundos.

::: cuidado Com sinais opostos, muda quem se cancela
Se uma das cargas fosse negativa, a seta dela apontaria **para** ela. Aí se cancelariam as partes horizontais, e as verticais se somariam. Não decore “o vertical some”: desenhe as setas.
:::

### Quando não há simetria

::: formula Campo de várias cargas, por eixo {#componentes}
$$ E_x = \sum_i \frac{k q_i\,(x_P - x_i)}{r_i^3} $$
representa: A parte $x$ do campo em P, somando todas as cargas. A parte $y$ é igual, com $y$ no lugar de $x$.
letras:
- $q_i$ | cada carga, agora **com o sinal** | C
- $x_P$ | a posição $x$ do ponto P | m
- $x_i$ | a posição $x$ da carga | m
- $r_i$ | a distância da carga até P | m
usar: Quando as cargas e o ponto têm coordenadas. O sinal de cada parcela já sai certo.
condicoes: Cargas pontuais e paradas. As posições são medidas a partir da mesma origem.
reconhecer: “Cargas dispostas sobre os eixos”, “determine o vetor campo no ponto (x, y)”.
relacoes: É $\frac{kq}{r^2}$ vezes $\frac{x_P - x_i}{r}$, que é o cosseno do ângulo com o eixo. Por isso aparece $r^3$, e não $r^2$.
:::

## Carga espalhada: some os pedacinhos {#espalhada}

Em uma barra ou em um disco, a carga não está em um ponto só. A saída é cortar o corpo em pedacinhos tão pequenos que cada um vira uma carga pontual $dq$. Depois é somar todos. Somar infinitos pedacinhos é **integrar**.

Primeiro, quanta carga há em cada pedacinho? Depende de como ela se espalha:

| Onde | Densidade | Pedacinho |
|---|---|---|
| em um fio | $\lambda$, em C/m | $dq = \lambda\,dx$ |
| em uma superfície | $\sigma$, em C/m² | $dq = \sigma\,dA$ |
| em um volume | $\rho$, em C/m³ | $dq = \rho\,dV$ |

### A carga total de um corpo {#carga-total}

Se a densidade é igual em todo lugar, basta multiplicar: $Q = \lambda L$, $Q = \sigma A$ ou $Q = \rho V$. Se ela muda de um ponto para outro, essa conta não vale, porque não há um valor só para usar. É preciso somar pedacinho por pedacinho:

$$ Q = \int dq $$

O truque é escolher um pedacinho em que a densidade seja a mesma do começo ao fim. Em uma barra em que $\rho$ depende de $x$, ele é uma fatia fina: área $A$, espessura $dx$, volume $dV = A\,dx$.

### O campo de um anel {#anel}

Um anel de raio $R$ tem carga $Q$ espalhada por igual. Qual é o campo em um ponto do eixo, a uma distância $z$ do centro?

![Um anel visto de lado e o ponto P no eixo. O pedacinho dq está a uma distância r de P, e o campo dele é uma seta inclinada](anel.svg "Todo pedacinho do anel está à mesma distância r de P.")

1. Cada pedacinho $dq$ faz em P um campo inclinado, de tamanho $\frac{k\,dq}{r^2}$.
2. Para cada pedacinho existe outro, do lado oposto do anel, que cancela a parte de lado. Sobra só a parte ao longo do eixo, que é o tamanho vezes $\cos\theta = z/r$.
3. Falta somar. Todos os pedacinhos têm o mesmo $r$ e o mesmo $z$, então esses dois saem da integral:

$$ E = \int \frac{k\,dq}{r^2} \cdot \frac{z}{r} = \frac{kz}{r^3} \int dq $$

E $\int dq$ é a carga toda, $Q$. Com $r = \sqrt{z^2 + R^2}$:

$$ E = \frac{kQz}{(z^2 + R^2)^{3/2}} $$

Teste: no centro, $z = 0$ e o campo é zero, por simetria. De muito longe, $R$ não conta e sobra $kQ/z^2$, o campo de uma carga pontual.

### Do anel ao disco {#do-anel-ao-disco}

Um disco é uma porção de anéis, um dentro do outro. Um anel de raio $s$ e largura $ds$ tem comprimento $2\pi s$, área $2\pi s\,ds$ e carga $dq = \sigma\,2\pi s\,ds$. Ponha essa carga na fórmula do anel e some do centro até a borda:

$$ E = \int_0^R \frac{k z\,\sigma\,2\pi s\,ds}{(z^2 + s^2)^{3/2}} $$

Troque $u = z^2 + s^2$, com $du = 2s\,ds$. A integral vira a de $u^{-3/2}$, que é $-2u^{-1/2}$. O resultado, já com $2\pi k = \frac{1}{2\varepsilon_0}$, é este:

::: formula Campo no eixo de um disco {#disco}
$$ E = \frac{\sigma}{2\varepsilon_0} \left( 1 - \frac{z}{\sqrt{z^2 + R^2}} \right) $$
representa: O campo de um disco carregado por igual, em um ponto do eixo que passa pelo centro.
letras:
- $\sigma$ | carga por área do disco | C/m²
- $\varepsilon_0$ | permissividade do vácuo, $8,85 \times 10^{-12}$ | C²/(N·m²)
- $z$ | distância do centro do disco até o ponto | m
- $R$ | raio do disco | m
usar: Em discos e placas circulares. Um disco com furo é o disco inteiro menos o disco que falta.
condicoes: Só no eixo, e com $\sigma$ igual em todo o disco.
reconhecer: “Disco”, “placa circular”, “ponto no eixo a uma distância…”.
relacoes: Bem perto, ou com $R$ enorme, a fração some e sobra $\sigma/2\varepsilon_0$, o campo do [plano infinito](eletromag/gauss#plano). Bem longe, vira o de uma carga pontual.
:::

## Dipolo: duas cargas opostas {#dipolo}

Duas cargas de mesmo tamanho e sinais opostos, presas a uma distância pequena, formam um **dipolo elétrico**. A molécula de água é um: um lado dela é um pouco negativo, e o outro, um pouco positivo.

O dipolo é descrito por um vetor só, o **momento de dipolo** $\vec{p}$. O tamanho é $p = qd$, a carga vezes a distância entre elas. Ele aponta **da carga negativa para a positiva**.

Em um campo uniforme, a carga positiva é empurrada a favor do campo, e a negativa, contra. As forças são iguais e opostas, então a soma é zero e o dipolo não sai do lugar. Mas elas não estão na mesma linha. O resultado é que ele **gira** até se alinhar com o campo.

![Dipolo inclinado em um campo horizontal. A carga positiva é puxada para a direita, e a negativa, para a esquerda](dipolo.svg "Força total zero, mas o dipolo gira.")

::: formula Dipolo em um campo uniforme {#torque}
$$ \tau = pE\sen\theta \qquad U = -pE\cos\theta $$
representa: O torque que faz o dipolo girar, e a energia que ele guarda em cada posição.
letras:
- $\tau$ | torque | N·m
- $U$ | energia potencial, que vale zero quando $\theta$ é 90° | joule, J
- $p$ | momento de dipolo, $qd$ | C·m
- $E$ | o campo onde o dipolo está | N/C
- $\theta$ | ângulo entre $\vec{p}$ e $\vec{E}$ | graus
usar: Para o giro de um dipolo, ou para o trabalho de mudar a posição dele.
condicoes: Campo igual nas duas cargas. Se o campo varia, sobra também uma força.
reconhecer: “Dipolo”, “molécula em um campo”, “trabalho para girar de… até…”.
relacoes: Em vetores, $\vec{\tau} = \vec{p} \times \vec{E}$ e $U = -\vec{p} \cdot \vec{E}$. O trabalho para girar devagar é a diferença de energia, $W = U_f - U_i$.
:::

A energia é menor com o dipolo alinhado, em $\theta = 0$. É como uma bola no fundo de um vale: se você tira dali, ela tende a voltar.

### O campo que o dipolo cria {#campo-do-dipolo}

No eixo do dipolo, a uma distância $z$ do centro, uma carga está um pouco mais perto que a outra:

$$ E = \frac{kq}{(z - d/2)^2} - \frac{kq}{(z + d/2)^2} $$

Pondo no mesmo denominador, em cima sobra $kq \cdot 2zd$ e embaixo fica $(z^2 - d^2/4)^2$. Esse é o valor exato, para usar **perto**. De **longe**, $d$ é muito menor que $z$, e o denominador vira $z^4$:

::: formula Campo de um dipolo, de longe {#dipolo-longe}
$$ E = \frac{2kp}{z^3} $$
representa: O campo no eixo do dipolo, longe dele. Tem o sentido de $\vec{p}$.
letras:
- $p$ | momento de dipolo, $qd$ | C·m
- $z$ | distância até o centro do dipolo | m
- $k$ | constante elétrica, $9,0 \times 10^9$ | N·m²/C²
usar: Para pontos no eixo com $z$ muito maior que $d$.
condicoes: Só de longe. Perto, use o valor exato, com as duas parcelas. No plano do meio, entre as cargas, o campo é $kp/r^3$ e aponta ao contrário de $\vec{p}$.
reconhecer: “Muito distante do dipolo”, “$z \gg d$”.
relacoes: Cai com o **cubo** da distância, mais depressa que o de uma carga. De longe, as duas cargas quase se cancelam.
:::

## O que o campo faz com uma carga {#carga-no-campo}

Conhecido o campo, a força é $\vec{F} = q\vec{E}$. O resto é a mecânica que você já estudou:

- **Equilíbrio.** A carga está parada, então as forças se cancelam. Se só há peso e força elétrica, $|q|E = mg$.
- **Movimento.** A aceleração é $a = |q|E/m$. Em um campo uniforme ela é constante, e valem as fórmulas da queda livre com $a$ no lugar de $g$.

O sinal da carga sai do sentido. O peso aponta para baixo, então a força elétrica aponta para cima. Se o campo também aponta para cima, a carga é positiva. Se ele aponta para baixo, ela é negativa.

::: confira
Um elétron entra em um campo uniforme que aponta para a direita. Para que lado ele acelera?
resposta:
Para a esquerda. A carga do elétron é negativa, então a força é contrária ao campo.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que usar |
|---|---|
| partículas fixas, campo no ponto P | setas em P, [componentes](#componentes) e soma |
| suspensa, em equilíbrio, flutua | $|q|E = mg$ e depois $n = |q|/e$ |
| densidade que varia, carga total | $Q = \int dq$, com uma [fatia fina](#carga-total) |
| anel, disco, barra com começo e fim | [integral do campo](#espalhada) |
| fio muito longo, esfera, plano infinito | [lei de Gauss](eletromag/gauss), bem mais rápida |
| dipolo que gira, molécula | [torque e energia](#torque) |
| onde o campo é zero | procure onde as setas são opostas e iguale os tamanhos |

## Exemplos resolvidos {#exemplos}

::: exemplo Uma gota parada no ar
Uma gota de óleo de raio 1,0 µm está parada em um campo vertical de $4,7 \times 10^4$ N/C, que aponta para baixo. O óleo tem 900 kg/m³. Use $g = 10$ m/s². Qual é o sinal da carga, e quantos elétrons ela tem a mais ou a menos?
resolucao:
1. **O desenho.** O peso aponta para baixo. A gota está parada, então a força elétrica aponta para cima.
2. **O sinal.** O campo aponta para baixo e a força para cima. São contrários, então a carga é **negativa**: há elétrons a mais.
3. **A massa.** É densidade vezes volume: $m = 900 \cdot \frac{4}{3}\pi (1,0 \times 10^{-6})^3 = 3,77 \times 10^{-15}$ kg.
4. **O equilíbrio.** De $|q|E = mg$ sai $|q| = \frac{3,77 \times 10^{-14}}{4,7 \times 10^4} = 8,0 \times 10^{-19}$ C.
5. **Os elétrons.** $n = \frac{8,0 \times 10^{-19}}{1,6 \times 10^{-19}} = 5$.

A gota tem **5 elétrons a mais**. O número deu inteiro, como tem que ser. Se desse 5,4, haveria erro na conta. Repare também se o enunciado dá raio ou diâmetro: trocar um pelo outro muda a massa por um fator 8.
:::

::: exemplo Duas cargas e um ponto fora da reta
Uma carga de +5,0 nC está em (0; 3,0 cm). Outra, de −1,6 nC, está na origem. Qual é o campo no ponto P, em (4,0 cm; 0)?
resolucao:
1. **As distâncias.** Da primeira carga até P: $\sqrt{3^2 + 4^2} = 5,0$ cm. Da segunda: 4,0 cm.
2. **Os tamanhos.** $E_1 = \frac{9,0 \times 10^9 \cdot 5,0 \times 10^{-9}}{0,050^2} = 18.000$ N/C. $E_2 = \frac{9,0 \times 10^9 \cdot 1,6 \times 10^{-9}}{0,040^2} = 9.000$ N/C.
3. **Os sentidos.** $E_1$ foge da carga positiva: para a direita e para baixo. $E_2$ aponta para a carga negativa: para a esquerda.
4. **Decompor $E_1$.** Os lados do triângulo dão o cosseno e o seno, sem precisar do ângulo. Em $x$: $18.000 \cdot \frac{4}{5} = 14.400$. Em $y$: $-18.000 \cdot \frac{3}{5} = -10.800$.
5. **Somar.** $E_x = 14.400 - 9.000 = 5.400$ N/C. $E_y = -10.800$ N/C.
6. **Juntar.** $E = \sqrt{5.400^2 + 10.800^2} \approx 1,2 \times 10^4$ N/C, apontando para a direita e para baixo. O ângulo com o eixo $x$ tem tangente $10.800/5.400 = 2$, que dá uns 63°.

Os centímetros viraram metros antes da conta. Esquecer isso deixa o campo 10.000 vezes menor do que é.
:::

::: exemplo Campo na ponta de uma barra
Uma barra fina de 20 cm tem 6,0 nC espalhados por igual. Qual é o campo em um ponto P, na mesma reta da barra, a 10 cm da ponta mais próxima?
resolucao:
1. **O pedacinho.** Meça $x$ a partir de P. A barra vai de $x = d$ até $x = d + L$. O pedacinho em $x$ tem carga $dq = \lambda\,dx$, com $\lambda = Q/L$.
2. **O campo dele.** $dE = \frac{k\lambda\,dx}{x^2}$. Todos apontam para o mesmo lado, ao longo da reta, então dá para somar os tamanhos direto.
3. **A soma.** Aqui a distância muda de pedacinho para pedacinho, e o $x$ fica dentro da integral:

   $$
   \begin{aligned}
   E &= k\lambda \int_d^{d+L} \frac{dx}{x^2} \\
     &= k\lambda \left( \frac{1}{d} - \frac{1}{d+L} \right)
   \end{aligned}
   $$

4. **Arrumar.** Pondo no mesmo denominador, com $\lambda L = Q$, fica $E = \frac{kQ}{d(d+L)}$.
5. **Os números.** $E = \frac{9,0 \times 10^9 \cdot 6,0 \times 10^{-9}}{0,10 \cdot 0,30} = 1,8 \times 10^3$ N/C, para longe da barra.

O teste: se P está muito longe, $d + L$ é quase $d$, e sobra $kQ/d^2$. É o campo de uma carga pontual, como devia ser.
:::

::: exemplo Carga total com densidade variável
Uma barra de 50 cm tem seção de 4,0 cm² e densidade $\rho(x) = \rho_0\,x/L$, com $\rho_0 = -3,0$ µC/m³ e $x$ medido a partir de uma ponta. Quantos elétrons em excesso ela tem?
resolucao:
1. **O pedacinho.** A densidade só muda com $x$. Uma fatia de espessura $dx$ tem volume $A\,dx$ e carga $dq = \rho_0 \frac{x}{L} A\,dx$.
2. **A soma.**

   $$
   \begin{aligned}
   Q &= \frac{\rho_0 A}{L} \int_0^L x\,dx \\
     &= \frac{\rho_0 A}{L} \cdot \frac{L^2}{2} = \frac{\rho_0 A L}{2}
   \end{aligned}
   $$

3. **As unidades.** $A = 4,0$ cm² $= 4,0 \times 10^{-4}$ m², porque 1 cm² é $10^{-4}$ m².
4. **Os números.** $Q = \frac{-3,0 \times 10^{-6} \cdot 4,0 \times 10^{-4} \cdot 0,50}{2} = -3,0 \times 10^{-10}$ C.
5. **Os elétrons.** $n = \frac{3,0 \times 10^{-10}}{1,6 \times 10^{-19}} \approx 1,9 \times 10^9$.

Confira pelo bom senso: a densidade cresce em linha reta de 0 até $\rho_0$, então a média é $\rho_0/2$. A carga é a média vezes o volume, o mesmo resultado.
:::

## Resumo {#resumo}

- Carga vem em múltiplos de $e$. Mesmo sinal repele, sinais opostos atraem.
- O campo é a força por coulomb. Sai da carga positiva e entra na negativa.
- $\vec{F} = q\vec{E}$: carga negativa é empurrada contra o campo.
- Várias cargas: some vetores, eixo por eixo. Antes, procure o que se cancela.
- Carga espalhada: ache $dq$, use a simetria e integre.
- Dipolo em campo uniforme gira, mas não sai do lugar.
- Teste o resultado em um caso fácil: bem perto, bem longe ou no meio.

## Fontes {#fontes}

- Halliday, Resnick e Walker, *Fundamentos de física*, v. 3, 9. ed., LTC, 2009. Capítulo 21, seções 21-3 a 21-6 (carga e lei de Coulomb), e capítulo 22, seções 22-2 a 22-9 (campo de cargas, dipolo, linhas e discos). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/hrw9/details.html)
- Liao, Dourmashkin e Belcher, notas de aula do MIT 8.02, capítulo 2, Coulomb’s Law: 2.2 a 2.8, e exemplos 2.2 a 2.5 para barra, anel e disco. [PDF](https://web.mit.edu/8.02t/www/802TEAL3D/visualizations/coursenotes/modules/guide02.pdf)
- Ling, Moebs e Sanny, *University Physics*, v. 2, OpenStax, 2016, seções [5.4](https://openstax.org/books/university-physics-volume-2/pages/5-4-electric-field), [5.5](https://openstax.org/books/university-physics-volume-2/pages/5-5-calculating-electric-fields-of-charge-distributions) e [5.7](https://openstax.org/books/university-physics-volume-2/pages/5-7-electric-dipoles). Para ler outra explicação.
- PhET, Universidade do Colorado, simulação *Cargas e Campos*: arraste cargas e veja as setas. [Abrir](https://phet.colorado.edu/pt_BR/simulations/charges-and-fields)
- NIST, valores das constantes [e](https://physics.nist.gov/cgi-bin/cuu/Value?e) e [ε₀](https://physics.nist.gov/cgi-bin/cuu/Value?ep0).
