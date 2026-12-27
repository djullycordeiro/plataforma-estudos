---
de: Discreta
assunto: Divisibilidade e MDC
resumo: O que quer dizer “divide”, como provar ou derrubar uma frase sobre divisores, e como achar o MDC e o MMC no papel.
conferida: 2026-12-26
---

## Postes em volta do terreno {#problema}

Um terreno tem 84 m por 60 m. Você quer pôr postes em toda a volta, com um em cada canto e sempre a mesma distância entre eles. Para gastar pouco, use o menor número de postes. Qual é a distância?

Ela precisa caber um número inteiro de vezes em 84 **e** em 60. Serve 1 m, 2 m, 3 m, 4 m, 6 m e 12 m. Quanto maior, menos postes: 12 m.

Você acabou de achar um **máximo divisor comum**. Nesta aula ele sai em três linhas, mesmo com números grandes. Antes, é preciso saber com precisão o que é dividir, porque metade das questões não pede conta: pede **prova**.

## O que quer dizer “divide” {#divide}

::: formula Divide {#def-divide}
$$ a \mid b \iff b = a \cdot k $$
representa: $b$ é um múltiplo de $a$: cabe um número **inteiro** de cópias de $a$ dentro de $b$, sem sobra.
letras:
- $a$ | o divisor, um inteiro diferente de zero
- $b$ | o múltiplo, um inteiro
- $k$ | um inteiro qualquer, que pode ser negativo ou zero
usar: Troque o sinal $\mid$ por esta igualdade logo na primeira linha de qualquer prova.
condicoes: O $k$ tem que ser inteiro. É isso que se confere no fim.
reconhecer: “$a$ divide $b$”, “$b$ é divisível por $a$”, “$b$ é múltiplo de $a$”.
relacoes: É o mesmo que a divisão ter [resto 0](#resto). “Não divide” se escreve com ∤.
:::

Exemplos: $3 \mid 12$, porque $12 = 3 \cdot 4$. $5 \mid -20$, porque $-20 = 5 \cdot (-4)$. E qualquer número divide 0, porque $0 = a \cdot 0$.

::: cuidado Não é uma fração
$3 \mid 12$ é uma **frase**, verdadeira. $\frac{12}{3}$ é um **número**, o 4. E a ordem engana: em $3 \mid 12$ o menor vem primeiro. A frase $12 \mid 3$ é falsa.
:::

## O que sempre vale, e o que parece valer {#propriedades}

As três primeiras provas são iguais: troque o $\mid$ pela definição, faça a conta e junte o que multiplica $a$.

| Se | Então | Por quê |
|---|---|---|
| $a \mid b$ e $a \mid c$ | $a \mid b + c$ | $ak + am = a(k + m)$ |
| $a \mid b$ | $a \mid bc$ | $(ak)c = a(kc)$ |
| $a \mid b$ e $b \mid c$ | $a \mid c$ | $(ak)m = a(km)$ |

As duas primeiras, juntas, dão a frase mais útil da aula. Se $a$ divide $b$ e $c$, então divide **qualquer combinação** deles, como $5b - 3c$:

::: formula Combinação {#combinacao}
$$ a \mid b \;\text{ e }\; a \mid c \;\to\; a \mid (bx + cy) $$
representa: Quem divide dois números divide tudo o que se monta somando e subtraindo múltiplos deles.
letras:
- $a$ | o divisor comum
- $b$, $c$ | os dois números que ele divide
- $x$, $y$ | inteiros quaisquer
usar: Para provar divisibilidade sem abrir as contas, e para entender por que Euclides funciona.
condicoes: Vale da esquerda para a direita. Dividir a soma não garante dividir as partes.
reconhecer: “Prove que, se $a$ divide $b$ e $c$, então divide…”.
relacoes: É ela que decide quando uma [equação diofantina](discreta/diofantinas#existe) tem solução.
:::

E três frases que parecem certas:

| A frase | Um contraexemplo | Quando vale |
|---|---|---|
| se $a \mid b + c$, então $a \mid b$ | $5 \mid 2 + 3$ | se também $a \mid c$ |
| se $a \mid bc$, então $a \mid b$ ou $a \mid c$ | $6 \mid 4 \cdot 9$ | se $a$ é primo |
| se $a \mid b$ e $b \mid a$, então $a = b$ | 3 e −3 | nos positivos |

A segunda é a que mais cai. O 6 divide 36, mas não divide 4 nem 9: o 2 dele vem de um, e o 3 vem do outro. Com um primo isso não acontece, porque ele não se parte.

## Divisão com resto {#resto}

::: formula Divisão com resto {#algoritmo-divisao}
$$ a = b \cdot q + r, \quad 0 \le r < b $$
representa: Todo inteiro $a$ é um tanto de grupos de $b$, mais uma sobra menor que um grupo.
letras:
- $a$ | o número que se divide
- $b$ | o tamanho do grupo, positivo
- $q$ | o quociente, quantos grupos
- $r$ | o resto, a sobra
usar: Para separar os inteiros em casos: na divisão por 3, todo número é $3k$, $3k + 1$ ou $3k + 2$.
condicoes: O resto **nunca** é negativo nem igual a $b$. Com isso, $q$ e $r$ são únicos.
reconhecer: “Deixa resto”, “quociente”, “todo inteiro é da forma”.
relacoes: $a \bmod b$ é o $r$. Dois números com o mesmo resto são [congruentes](discreta/modular).
:::

**Com negativos,** desça até o múltiplo de baixo. Em −17 por 5, o múltiplo logo abaixo é −20: $-17 = 5 \cdot (-4) + 3$. O resto é 3, e não −2.

## Primos {#primos}

Um **primo** é um inteiro maior que 1 que só é dividido por 1 e por ele mesmo. Para testar, basta tentar os primos até a [raiz quadrada](algoritmos/primos#pares). Em 211, a raiz fica entre 14 e 15. Nem 2, nem 3, 5, 7, 11 ou 13 dividem 211, então ele é primo.

**Todo inteiro maior que 1 é um produto de primos, de um jeito só**, fora a ordem. É o **teorema fundamental da aritmética**. A primeira parte foi provada na aula de [indução](discreta/inducao#forte).

**Os primos não acabam.** Suponha que acabassem. Multiplique todos e some 1. Esse número deixa resto 1 na divisão por cada primo da lista, então nenhum deles o divide. Mas ele tem que ter algum fator primo. Contradição.

## MDC e MMC {#mdc}

O **mdc** é o maior número que divide os dois. O **mmc** é o menor positivo que os dois dividem.

**Pela fatoração.** Com $360 = 2^3 \cdot 3^2 \cdot 5$ e $756 = 2^2 \cdot 3^3 \cdot 7$:

- **mdc:** os primos em comum, com o **menor** expoente. $2^2 \cdot 3^2 = 36$.
- **mmc:** todos os primos, com o **maior** expoente. $2^3 \cdot 3^3 \cdot 5 \cdot 7 = 7\,560$.

**Por Euclides,** sem fatorar nada:

::: formula Algoritmo de Euclides {#euclides}
$$ \mdc(a, b) = \mdc(b, \; a \bmod b) $$
representa: Trocar o par pelo menor deles e pelo resto não muda o mdc. Repita até o resto dar 0. O mdc é o último resto que não é zero.
letras:
- $a$, $b$ | os dois números, positivos
- $a \bmod b$ | o resto de $a$ dividido por $b$
usar: Sempre que a fatoração não for imediata.
condicoes: Se $b = 0$, pare: o mdc é $a$.
reconhecer: “Pelo algoritmo de Euclides”, “mdc”, “são primos entre si?”.
relacoes: Dois números são **primos entre si** quando o mdc é 1. Veja também a versão em [código](algoritmos/mdc#euclides).
:::

**Por que não muda?** O resto é $r = a - bq$, uma combinação de $a$ e $b$. Então quem divide $a$ e $b$ também divide $r$. Na outra direção, $a = bq + r$, e quem divide $b$ e $r$ divide $a$. Os dois pares têm **os mesmos divisores comuns**, logo o mesmo maior.

Para 84 e 60: $84 = 60 \cdot 1 + 24$, $60 = 24 \cdot 2 + 12$, $24 = 12 \cdot 2 + 0$. O mdc é 12.

::: formula MMC a partir do MDC {#mmc}
$$ \text{mmc}(a, b) = \frac{a \cdot b}{\mdc(a, b)} $$
representa: O produto conta duas vezes a parte comum. Divida por ela uma vez.
letras:
- $\text{mmc}(a, b)$ | o menor múltiplo comum positivo
- $\mdc(a, b)$ | a parte comum aos dois
usar: Depois de achar o mdc por Euclides.
condicoes: Só para **dois** números. Com três, faça $\text{mmc}(\text{mmc}(a, b),\, c)$.
reconhecer: Ciclos que coincidem, denominador comum.
relacoes: Em cada primo, o menor expoente mais o maior dá a soma dos dois.
:::

**Qual dos dois usar?**

| A situação | Use |
|---|---|
| cortar ou repartir em partes iguais, as maiores possíveis | mdc |
| coisas que se repetem, e quando coincidem de novo | mmc |
| contando de vários jeitos, sobra sempre o mesmo | mmc, mais a sobra |

::: confira
Dois números têm produto $1\,200$ e mdc 20. Qual é o mmc?
resposta:
$1\,200 / 20 = 60$. Por exemplo, 20 e 60, em que o maior já é múltiplo do menor.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “prove que $a \mid \ldots$” | escreva $b = ak$ e ponha o $a$ em [evidência](#propriedades) |
| “verdadeiro ou falso?” | teste com números pequenos antes de provar |
| “para todo inteiro $n$, … é divisível por” | separe em [casos pelo resto](#resto), fatore, ou use [indução](discreta/inducao) |
| “calcule o mdc” | [Euclides](#euclides), em uma tabela |
| “maior tamanho”, “menor número de pedaços” | mdc |
| “voltam a coincidir”, “de 8 em 8 e de 10 em 10” | mmc |
| “são primos entre si” | mdc igual a 1 |

## Exemplos resolvidos {#exemplos}

::: exemplo Provar ou derrubar
Decida e justifique, com inteiros quaisquer: (a) se $a \mid b$ e $a \mid c$, então $a \mid 3b - 2c$; (b) se $a \mid b$, então $a^2 \mid b^2$; (c) se $a \mid c$ e $b \mid c$, então $ab \mid c$.
resolucao:
**(a) Verdade.** Escreva $b = ak$ e $c = am$. Então $3b - 2c = 3ak - 2am = a(3k - 2m)$. O parêntese é inteiro.

**(b) Verdade.** Se $b = ak$, então $b^2 = a^2 k^2$, e $k^2$ é inteiro.

**(c) Falso.** O 4 e o 6 dividem 12, mas $4 \cdot 6 = 24$ não divide 12. O fator 2 é comum aos dois, e foi contado duas vezes. Se $a$ e $b$ forem primos entre si, a frase passa a valer.

**A letra (c) na prática:** para ser divisível por 6, basta ser por 2 e por 3. Para ser por 24, **não** basta ser por 4 e por 6.
:::

::: exemplo Euclides com números grandes
Ache o mdc e o mmc de 986 e 629.
resolucao:
Cada linha usa o divisor e o resto da anterior:

| $a$ | $b$ | $q$ | resto |
|---|---|---|---|
| 986 | 629 | 1 | 357 |
| 629 | 357 | 1 | 272 |
| 357 | 272 | 1 | 85 |
| 272 | 85 | 3 | 17 |
| 85 | 17 | 5 | 0 |

**mdc = 17**, o último resto diferente de zero.

**mmc:** divida antes de multiplicar, para a conta ficar menor. $986 / 17 = 58$, e $58 \cdot 629 = 36\,482$.

**Confira:** $986 = 17 \cdot 58$ e $629 = 17 \cdot 37$. O 58 e o 37 não têm fator em comum, então não sobrou nada para tirar.
:::

::: exemplo Quantos postes?
No terreno de 84 m por 60 m do começo da aula, quantos postes são, com a maior distância possível?
resolucao:
1. **Distância:** o mdc de 84 e 60, que é 12 m.
2. **A volta toda** tem $2 \cdot (84 + 60) = 288$ m.
3. **Postes:** $288 / 12 = 24$.

**Por que não 25?** Em uma linha reta, seria um a mais, porque há um poste no começo e outro no fim. Em uma volta fechada, o fim **é** o começo.

**Confira pelos lados:** 84 m tem 7 vãos e 60 m tem 5. A volta tem $7 + 5 + 7 + 5 = 24$ vãos, e um poste para cada.
:::

::: exemplo Sobram sempre três
Uma caixa tem entre 100 e 200 parafusos. Contando de 8 em 8, de 10 em 10 ou de 12 em 12, sobram sempre 3. Quantos são?
resolucao:
1. **Tire os 3 que sobram.** O que fica é múltiplo de 8, de 10 e de 12.
2. **mmc:** $8 = 2^3$, $10 = 2 \cdot 5$ e $12 = 2^2 \cdot 3$. Com os maiores expoentes: $2^3 \cdot 3 \cdot 5 = 120$.
3. **Os múltiplos de 120:** 0, 120, 240, …. Somando 3: 3, 123, 243, ….
4. **Entre 100 e 200** só há o **123**.

**Confira:** $123 = 8 \cdot 15 + 3 = 10 \cdot 12 + 3 = 12 \cdot 10 + 3$.
:::

::: exemplo Um produto escondido
Prove que $n^3 - n$ é múltiplo de 6, para todo inteiro $n$.
resolucao:
1. **Fatore:** $n^3 - n = n(n^2 - 1) = (n - 1) \cdot n \cdot (n + 1)$. São três inteiros **seguidos**.
2. **Entre dois inteiros seguidos,** um é par. O produto é múltiplo de 2.
3. **Entre três seguidos,** um é múltiplo de 3, porque os restos por 3 são 0, 1 e 2, em alguma ordem. O produto é múltiplo de 3.
4. **Junte:** 2 e 3 são primos entre si, então o produto é múltiplo de $2 \cdot 3 = 6$.

Na aula de [indução](discreta/inducao#exemplos), parte disso saiu de outro jeito. Aqui a fatoração mostra **por que** é verdade, e a prova vale também para os negativos.
:::

## Resumo {#resumo}

- $a \mid b$ quer dizer $b = ak$, com $k$ inteiro. Comece toda prova por aí.
- Quem divide dois números divide qualquer combinação deles.
- $a \mid bc$ só obriga $a \mid b$ ou $a \mid c$ quando $a$ é primo.
- O resto fica entre 0 e $b - 1$, mesmo com negativos.
- Euclides: troque $(a, b)$ por $(b,\; a \bmod b)$ até o resto dar 0.
- $\text{mmc} = ab / \text{mdc}$. Repartir é mdc, coincidir é mmc.

## Fontes {#fontes}

- Rosen, *Matemática discreta e suas aplicações*, 6. ed., McGraw-Hill, 2009, seções 3.4 (divisão), 3.5 (primos e mdc) e 3.6 (algoritmo de Euclides). [Sumário da edição em inglês](https://highered.mheducation.com/sites/0072880082/information_center_view0/table_of_contents.html)
- Oscar Levin, *Discrete Mathematics: An Open Introduction*, 4. ed., seção [6.2](https://discrete.openmathbooks.org/dmoi4/sec_addtops-numbth.html) (introdução à teoria dos números).
- Lehman, Leighton e Meyer, *Mathematics for Computer Science*, MIT 6.042J, 2015, seções 8.1 a 8.5. [Leituras do curso](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/pages/readings/)
- Doerr e Levasseur, *Applied Discrete Structures*, seção [11.4](https://discretemath.org/ads/s-gcds-and-zsubn.html) (mdc e inteiros módulo $n$).
