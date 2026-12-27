---
de: Discreta
assunto: Equações diofantinas
resumo: Quando ax + by = c tem solução só com números inteiros, como achar uma e como chegar em todas.
conferida: 2026-12-26
---

## Canecas e adesivos {#problema}

Um bazar vendeu canecas a R\$ 14 e adesivos a R\$ 9. No fim do dia, há R\$ 200 no caixa. Quantos de cada foram vendidos?

A equação é $14x + 9y = 200$. É uma equação só, com duas incógnitas. Nos números reais, ela tem infinitas soluções: escolha um $x$ qualquer e calcule o $y$. Mas ninguém vende meia caneca. Exigir números **inteiros** muda tudo: aqui sobram só duas respostas.

![Uma reta que desce, com muitos pontos de uma grade em volta. Só dois pontos da grade estão em cima da reta: 4 e 16, e 13 e 2](dio-reta.svg "A reta é a equação. Os pontos da grade são os pares de números inteiros. Só dois caem em cima dela.")

Equações assim se chamam **diofantinas**, por causa do matemático grego Diofanto. São três perguntas: **tem** solução? Como achar **uma**? Como achar **todas**?

## Quando tem solução {#existe}

Olhe para $12x + 21y = 80$. O 12 e o 21 são múltiplos de 3. Então $12x + 21y$ é sempre múltiplo de 3, seja qual for o par de inteiros. E 80 não é. Não adianta procurar: não há solução.

O que barra é o **mdc** dos coeficientes, pela regra da [combinação](discreta/divisibilidade#combinacao). A parte surpreendente é que ele é o **único** obstáculo:

::: formula Quando há solução {#condicao}
$$
\begin{aligned}
& ax + by = c \text{ tem solução inteira} \\
& \iff \mdc(a, b) \mid c
\end{aligned}
$$
representa: As somas $ax + by$ alcançam todos os múltiplos do mdc, e só eles.
letras:
- $a$, $b$ | os coeficientes, inteiros diferentes de zero
- $x$, $y$ | as incógnitas, que têm que ser inteiras
- $c$ | o total que se quer formar
usar: Sempre como primeiro passo. Se falhar, a questão acabou.
condicoes: Garante solução nos **inteiros**, que podem ser negativos. Exigir $x \ge 0$ e $y \ge 0$ é outra conta, feita no fim.
reconhecer: “Só com notas de…”, “quantos de cada”, “soluções inteiras”.
relacoes: Se $\mdc(a, b) = 1$, todo $c$ serve. O mdc sai pelo [algoritmo de Euclides](discreta/divisibilidade#euclides).
:::

## Achar uma: a identidade de Bézout {#bezout}

::: formula Identidade de Bézout {#identidade}
$$ a \cdot x + b \cdot y = \mdc(a, b) $$
representa: O mdc de dois números sempre pode ser escrito como uma combinação deles.
letras:
- $a$, $b$ | os dois números
- $x$, $y$ | os inteiros que se procuram. Um deles costuma ser negativo
usar: Para achar a primeira solução de uma equação diofantina, ou o [inverso](discreta/modular#linear) módulo $n$.
condicoes: Vale para quaisquer inteiros que não sejam os dois zero.
reconhecer: “Escreva o mdc como combinação linear”, “algoritmo de Euclides estendido”.
relacoes: É o que prova a condição de cima: se dá para formar o mdc, dá para formar qualquer múltiplo dele.
:::

**Como achar $x$ e $y$.** Faça o algoritmo de Euclides, e em cada linha anote **quantos $a$ e quantos $b$** formam aquele resto. Com 14 e 9:

| Resto | Quantos 14 | Quantos 9 | Como saiu |
|---|---|---|---|
| 14 | 1 | 0 | começo |
| 9 | 0 | 1 | começo |
| 5 | 1 | −1 | $14 - 1 \cdot 9$ |
| 4 | −1 | 2 | $9 - 1 \cdot 5$ |
| 1 | 2 | −3 | $5 - 1 \cdot 4$ |

A regra é uma só: **linha nova = a de duas acima, menos $q$ vezes a de uma acima**. O $q$ é o quociente da divisão, e a conta vale para as três colunas de números. Na linha do 4: $-1 = 0 - 1 \cdot 1$ e $2 = 1 - 1 \cdot (-1)$.

A última linha diz: $14 \cdot 2 + 9 \cdot (-3) = 1$. **Confira:** $28 - 27 = 1$. E você pode conferir qualquer linha do mesmo jeito, o que ajuda a achar erros.

**Para chegar no total,** multiplique tudo: queremos 200, então $x_0 = 2 \cdot 200 = 400$ e $y_0 = -3 \cdot 200 = -600$. De fato, $5\,600 - 5\,400 = 200$. Não parece uma resposta, mas é o ponto de partida.

## Achar todas {#todas}

Se você tira 9 canecas e põe 14 adesivos, o dinheiro não muda: $14 \cdot 9 = 9 \cdot 14$. Essa **troca** leva de uma solução a outra.

::: formula Solução geral {#geral}
$$
\begin{aligned}
x &= x_0 + \frac{b}{d} \cdot t \\
y &= y_0 - \frac{a}{d} \cdot t
\end{aligned}
$$
representa: Todas as soluções inteiras, uma para cada inteiro $t$. Enquanto o $x$ sobe, o $y$ desce.
letras:
- $x_0$, $y_0$ | uma solução qualquer
- $d$ | $\mdc(a, b)$
- $t$ | um inteiro qualquer: …, −1, 0, 1, 2, …
usar: Depois de achar a primeira.
condicoes: Divida por $d$. Sem isso, você pula soluções. E os coeficientes **trocam** de lugar: o $b$ vai no $x$.
reconhecer: “Todas as soluções inteiras”, “a solução geral”.
relacoes: Na figura, é andar em cima da reta de um ponto da grade até o próximo.
:::

**Por que são todas?** Se dois pares dão o mesmo $c$, a diferença entre eles cumpre $a \cdot \Delta x = -b \cdot \Delta y$. Divida por $d$: o $\frac{b}{d}$ divide $\frac{a}{d} \cdot \Delta x$, e não tem fator em comum com $\frac{a}{d}$. Então ele divide $\Delta x$. O passo do $x$ é sempre um múltiplo de $\frac{b}{d}$.

**Agora as canecas.** $x = 400 + 9t$ e $y = -600 - 14t$. Nenhum pode ser negativo:

- $400 + 9t \ge 0$ dá $t \ge -44{,}4$.
- $-600 - 14t \ge 0$ dá $t \le -42{,}9$.

Só servem $t = -44$ e $t = -43$. As respostas: **4 canecas e 16 adesivos**, ou **13 canecas e 2 adesivos**. **Confira:** $56 + 144 = 200$ e $182 + 18 = 200$.

## É a mesma coisa que uma congruência {#congruencia}

$ax + by = c$ quer dizer que $ax$ e $c$ diferem de um múltiplo de $b$. Ou seja, $ax \equiv c \; (\text{mod } b)$.

- Para resolver uma [congruência](discreta/modular#linear), resolva a equação e fique com o $x$.
- O **inverso** de $a$ módulo $b$ é o $x$ de Bézout, quando o mdc é 1. Da tabela de cima, $14 \cdot 2 - 9 \cdot 3 = 1$. Então o inverso de 14 módulo 9 é 2.

Em código, a tabela vira uma [função recursiva](aed/recursao). Ela devolve $d$, $x$ e $y$, com $ax + by = d$, e volta das divisões trocando os coeficientes de lugar:

```python
def bezout(a, b):
    if b == 0:
        return a, 1, 0
    d, x, y = bezout(b, a % b)
    return d, y, x - (a // b) * y

print(bezout(14, 9))
print(bezout(56, 15))
```

```saida
(1, 2, -3)
(1, -4, 15)
```

::: confira
Com um balde de 5 litros e um de 3, dá para medir 4 litros? E com um de 6 e um de 9?
resposta:
Com 5 e 3, **sim**: o mdc é 1, então qualquer total serve. Por exemplo, $5 \cdot 2 - 3 \cdot 2 = 4$: encha o de 5 duas vezes e tire 3 duas vezes. Com 6 e 9, **não**: o mdc é 3, e 3 não divide 4.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “tem solução inteira?” | [mdc divide o total?](#condicao) |
| “escreva o mdc como combinação” | a [tabela](#bezout), com as duas colunas a mais |
| “ache todas as soluções” | uma solução, e depois a [fórmula com $t$](#geral) |
| “quantos de cada”, preços, notas, lugares | a mesma coisa, e no fim $x \ge 0$ e $y \ge 0$ |
| “ache o inverso de $a$ módulo $n$” | Bézout com $a$ e $n$ |
| números grandes com mdc maior que 1 | divida a equação inteira pelo mdc **antes** de começar |

## Exemplos resolvidos {#exemplos}

::: exemplo Tem solução?
Diga quais têm solução inteira: (a) $12x + 21y = 81$; (b) $20x + 28y = 10$; (c) $17x + 31y = 1$.
resolucao:
**(a)** $\mdc(12, 21) = 3$, e 3 divide 81. **Tem.** Por exemplo, $x = 5$ e $y = 1$: $60 + 21 = 81$.

**(b)** $\mdc(20, 28) = 4$, e 4 não divide 10. **Não tem.**

**(c)** 17 e 31 são primos diferentes, então o mdc é 1. **Tem**, e teria com qualquer número do lado direito.
:::

::: exemplo A tabela inteira
Ache todos os inteiros com $56x + 15y = 1$.
resolucao:
As divisões: $56 = 15 \cdot 3 + 11$, $15 = 11 \cdot 1 + 4$, $11 = 4 \cdot 2 + 3$, $4 = 3 \cdot 1 + 1$.

| Resto | 56 | 15 | $q$ usado |
|---|---|---|---|
| 56 | 1 | 0 | — |
| 15 | 0 | 1 | — |
| 11 | 1 | −3 | 3 |
| 4 | −1 | 4 | 1 |
| 3 | 3 | −11 | 2 |
| 1 | −4 | 15 | 1 |

**Uma solução:** $x_0 = -4$ e $y_0 = 15$. **Confira:** $-224 + 225 = 1$.

**Todas:** como $d = 1$, $x = -4 + 15t$ e $y = 15 - 56t$. Com $t = 1$, por exemplo, $x = 11$ e $y = -41$: $616 - 615 = 1$.
:::

::: exemplo Quando o mdc não é 1
Resolva $20x + 28y = 36$ nos inteiros.
resolucao:
1. **mdc:** 4, e 4 divide 36. Tem solução.
2. **Divida tudo por 4:** $5x + 7y = 9$. É a mesma equação, com números menores.
3. **Bézout com 5 e 7:** $5 \cdot 3 + 7 \cdot (-2) = 1$. Em números pequenos, dá para ver de cabeça.
4. **Multiplique por 9:** $x_0 = 27$ e $y_0 = -18$.
5. **Todas:** $x = 27 + 7t$ e $y = -18 - 5t$.

**Uma mais simpática:** com $t = -3$, $x = 6$ e $y = -3$. **Confira:** $120 - 84 = 36$.

Quem esquece de dividir escreve $x = 27 + 28t$, e perde três de cada quatro soluções.
:::

::: exemplo Ônibus cheios
São 600 pessoas. Há micro-ônibus de 30 lugares e ônibus de 45, e todos têm que ir cheios. De quantos jeitos dá para fazer? Qual usa menos veículos?
resolucao:
1. **A equação:** $30x + 45y = 600$, com $x$ micro-ônibus e $y$ ônibus. O mdc é 15: $2x + 3y = 40$.
2. **Uma solução:** $x = 20$ e $y = 0$ se vê logo.
3. **Todas:** $x = 20 + 3t$ e $y = -2t$.
4. **Sem negativos:** $y \ge 0$ pede $t \le 0$. $x \ge 0$ pede $t \ge -6{,}7$. Então $t$ vai de −6 a 0: são **7 jeitos**.

| $t$ | −6 | −5 | −4 | −3 | −2 | −1 | 0 |
|---|---|---|---|---|---|---|---|
| $x$ | 2 | 5 | 8 | 11 | 14 | 17 | 20 |
| $y$ | 12 | 10 | 8 | 6 | 4 | 2 | 0 |

**Menos veículos:** 2 micro-ônibus e 12 ônibus, 14 ao todo. **Confira:** $60 + 540 = 600$.
:::

::: exemplo Um inverso que não se acha de cabeça
Ache o inverso de 22 módulo 35 e resolva $22x \equiv 3 \; (\text{mod } 35)$.
resolucao:
Faça a tabela com 35 e 22, mas anote só a coluna do 22, que é a que interessa:

| Resto | Quantos 22 | $q$ usado |
|---|---|---|
| 35 | 0 | — |
| 22 | 1 | — |
| 13 | −1 | 1 |
| 9 | 2 | 1 |
| 4 | −3 | 1 |
| 1 | 8 | 2 |

**O inverso é 8. Confira:** $22 \cdot 8 = 176 = 35 \cdot 5 + 1$.

**A congruência:** multiplique os dois lados por 8. $x \equiv 3 \cdot 8 = 24$. **Confira:** $22 \cdot 24 = 528 = 35 \cdot 15 + 3$.
:::

## Resumo {#resumo}

- $ax + by = c$ tem solução inteira só quando $\mdc(a, b)$ divide $c$.
- Se o mdc não é 1, divida a equação por ele antes.
- Tabela: cada resto com quantos $a$ e quantos $b$ o formam.
- Todas: $x_0 + \frac{b}{d}t$ e $y_0 - \frac{a}{d}t$. O $b$ vai com o $x$.
- Quantidades não são negativas: isso limita o $t$.
- O $x$ de Bézout é o inverso de $a$ módulo $b$.

## Fontes {#fontes}

- Oscar Levin, *Discrete Mathematics: An Open Introduction*, 4. ed., seção [6.2](https://discrete.openmathbooks.org/dmoi4/sec_addtops-numbth.html), parte “Solving Linear Diophantine Equations”.
- Lehman, Leighton e Meyer, *Mathematics for Computer Science*, MIT 6.042J, 2015, seções 8.1 e 8.2 (divisibilidade, mdc e a tabela com os coeficientes). [Leituras do curso](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/pages/readings/)
- CP-Algorithms, [Linear Diophantine Equation](https://cp-algorithms.com/algebra/linear-diophantine-equation.html): a mesma solução, com código.
- Rosen, *Matemática discreta e suas aplicações*, 6. ed., McGraw-Hill, 2009, seção 3.7 (combinação linear e congruências). [Sumário da edição em inglês](https://highered.mheducation.com/sites/0072880082/information_center_view0/table_of_contents.html)
