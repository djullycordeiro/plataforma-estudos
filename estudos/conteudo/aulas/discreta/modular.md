---
de: Discreta
assunto: Aritmética modular
resumo: As contas do relógio, em que só o resto importa. Com elas você acha o último algarismo de uma potência enorme e resolve congruências.
conferida: 2026-12-26
---

## Que dia da semana vai ser? {#problema}

Hoje é quinta-feira. Que dia da semana será daqui a 100 dias?

Você não precisa contar os 100. A cada 7 dias a semana recomeça, então os grupos de 7 não mudam nada: $100 = 7 \cdot 14 + 2$. É o mesmo que andar 2 dias. **Sábado.**

A aritmética modular é fazer contas assim, jogando fora as voltas completas. Ela resolve perguntas que parecem impossíveis, como o último algarismo de $7^{2026}$, e está por trás das [tabelas hash](aed/hash#funcao), dos dígitos verificadores, da criptografia e dos números “aleatórios” do computador.

## Congruência {#congruencia}

::: formula Congruência módulo n {#def-congruencia}
$$ a \equiv b \; (\text{mod } n) \iff n \mid (a - b) $$
representa: $a$ e $b$ deixam o **mesmo resto** na divisão por $n$. Para o relógio de $n$ horas, são o mesmo ponto.
letras:
- $a$, $b$ | dois inteiros quaisquer
- $n$ | o módulo: o tamanho da volta
- $\equiv$ | lê-se “é congruente a”
usar: Quando só o resto interessa: paridade, dia da semana, último algarismo, ciclos.
condicoes: $n$ é um inteiro maior que 1, e é o mesmo dos dois lados.
reconhecer: “(mod $n$)”, “deixa resto”, “é da forma $4k + 1$”.
relacoes: É uma [relação de equivalência](discreta/equivalencia), e as classes são os restos de 0 a $n - 1$. Usa a [divisibilidade](discreta/divisibilidade#divide).
:::

Exemplos: $17 \equiv 2 \; (\text{mod } 5)$. $100 \equiv 2 \; (\text{mod } 7)$. Com negativos também: $-1 \equiv 6 \; (\text{mod } 7)$, porque $-1 - 6 = -7$.

::: cuidado Dois usos da palavra mod
$17 \bmod 5$ é um **número**: o resto, 2. Já $17 \equiv 2 \; (\text{mod } 5)$ é uma **frase**, que pode ser verdadeira ou falsa. $17 \equiv 12 \; (\text{mod } 5)$ também é verdadeira, embora nenhum dos dois seja o resto.
:::

## O que pode e o que não pode {#regras}

::: formula Contas com congruência {#contas}
$$
\begin{aligned}
a + c &\equiv b + d \\
a \cdot c &\equiv b \cdot d \\
a^k &\equiv b^k
\end{aligned}
$$
representa: No meio de uma conta, qualquer número pode ser trocado por outro congruente. O resultado final não muda.
letras:
- $a \equiv b$ | dois números congruentes
- $c \equiv d$ | outros dois, no mesmo módulo
- $k$ | um expoente natural
usar: Reduza sempre que um número passar de $n$. As contas ficam pequenas do começo ao fim.
condicoes: Vale para soma, subtração, produto e potência. **Não** vale para dividir, nem para trocar o expoente.
reconhecer: Um produto ou uma potência grande, e a pergunta é só sobre o resto.
relacoes: É por isso que um programa pode [reduzir a cada passo](algoritmos/modulo#regras) sem estourar.
:::

**Por que o produto funciona?** $ac - bd = c(a - b) + b(c - d)$. O $n$ divide os dois parênteses, então divide a [combinação](discreta/divisibilidade#combinacao).

**Use negativos a seu favor.** $13 \equiv -1 \; (\text{mod } 7)$. Então $13^{50} \equiv (-1)^{50} = 1$, sem conta nenhuma.

::: cuidado Cortar dos dois lados é perigoso
$6 \cdot 4 \equiv 6 \cdot 9 \; (\text{mod } 10)$, porque 24 e 54 terminam em 4. Mas $4$ e $9$ **não** são congruentes. Só se pode cortar um número que seja primo com o módulo. E o expoente não se reduz por $n$: $2^5 \equiv 2 \; (\text{mod } 5)$, enquanto $2^0 = 1$.
:::

## Provar com poucos casos {#casos}

Módulo $n$ só existem $n$ casos. Uma frase sobre **todos** os inteiros vira uma tabela pequena.

**Módulo 2 é a paridade:** par é 0, ímpar é 1. “Ímpar mais ímpar é par” é $1 + 1 \equiv 0$.

**Quadrados módulo 4:** os restos possíveis de $n$ são 0, 1, 2 e 3. Os quadrados são 0, 1, 4 e 9, ou seja, **0, 1, 0, 1**. Nenhum quadrado deixa resto 2 ou 3. Então $4\,000\,003$, que deixa resto 3, não é quadrado perfeito, e você soube disso sem tirar a raiz.

## Potências enormes {#potencias}

**Primeiro jeito: ache o ciclo.** O último algarismo é o resto por 10. Multiplique por 7 várias vezes, guardando só o fim:

| $k$ | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| $7^k \bmod 10$ | 7 | 9 | 3 | 1 | 7 |

O ciclo tem tamanho 4. Como $2026 = 4 \cdot 506 + 2$, o $7^{2026}$ está na posição 2: termina em **9**. Sempre que aparecer um 1, o ciclo fechou.

**Segundo jeito: use um teorema** que já diz um tamanho que funciona.

::: formula Teorema de Fermat {#fermat}
$$ a^{p - 1} \equiv 1 \; (\text{mod } p) $$
representa: Módulo um primo, a potência $p - 1$ sempre volta ao 1.
letras:
- $p$ | um número **primo**
- $a$ | um inteiro que $p$ não divide
usar: Para reduzir um expoente enorme: tire os grupos de $p - 1$.
condicoes: $p$ primo, e $a$ não pode ser múltiplo de $p$.
reconhecer: Uma potência grande e um módulo primo.
relacoes: É o caso particular do teorema de Euler. O ciclo pode ser menor que $p - 1$, mas o tamanho dele sempre divide $p - 1$.
:::

Em $2^{100} \; (\text{mod } 13)$: $2^{12} \equiv 1$, e $100 = 12 \cdot 8 + 4$. Então $2^{100} \equiv 2^4 = 16 \equiv 3$.

::: formula Teorema de Euler {#euler}
$$ a^{\varphi(n)} \equiv 1 \; (\text{mod } n) $$
representa: O mesmo que o de Fermat, para um módulo que não é primo.
letras:
- $n$ | o módulo
- $\varphi(n)$ | quantos números de 1 a $n$ são primos com $n$
- $a$ | um inteiro com $\mdc(a, n) = 1$
usar: Quando o módulo é composto e o expoente é grande.
condicoes: $a$ e $n$ têm que ser primos entre si.
reconhecer: Potência grande, módulo composto.
relacoes: Se $n = p$ é primo, $\varphi(p) = p - 1$. Se $n = pq$, com primos diferentes, $\varphi(n) = (p - 1)(q - 1)$. É a base da criptografia RSA.
:::

Quando nenhum atalho serve, a [exponenciação rápida](algoritmos/modulo#rapida) sempre serve: eleve ao quadrado e reduza, várias vezes.

## Congruência com incógnita {#linear}

::: formula Congruência linear {#formula-linear}
$$ a x \equiv b \; (\text{mod } n) $$
representa: Que números, multiplicados por $a$, deixam o resto de $b$?
letras:
- $x$ | a incógnita
- $a$, $b$ | números dados
- $n$ | o módulo
usar: Quando a incógnita está dentro de uma conta com resto.
condicoes: Só há solução se $d = \mdc(a, n)$ divide $b$. Nesse caso são exatamente $d$ respostas entre 0 e $n - 1$.
reconhecer: “Resolva a congruência”, “qual o menor $x$ tal que…”.
relacoes: É a mesma pergunta de uma [equação diofantina](discreta/diofantinas#congruencia): $ax$ e $b$ diferem de um múltiplo de $n$.
:::

O roteiro:

1. **Ache** $d = \mdc(a, n)$. Se $d$ não divide $b$, acabou: não há solução.
2. **Divida tudo por $d$**, também o módulo.
3. **Multiplique pelo inverso** de $a$: o número que, vezes $a$, dá 1.

**O inverso** faz o papel de “dividir por $a$”. Módulo 15, o inverso de 7 é 13, porque $7 \cdot 13 = 91 = 15 \cdot 6 + 1$. Ele só existe quando $\mdc(a, n) = 1$. Em módulos pequenos, ache por tentativa. Nos grandes, use [Euclides ao contrário](discreta/diofantinas#bezout).

## Números “aleatórios” {#lcg}

::: formula Gerador congruencial linear {#gerador}
$$ x_{k + 1} = (a \cdot x_k + c) \bmod m $$
representa: Uma regra que, de um número, tira o próximo. A lista **parece** sorteada, mas é toda determinada pelo primeiro.
letras:
- $x_0$ | a semente, o número inicial
- $a$ | o multiplicador
- $c$ | o incremento
- $m$ | o módulo: os valores vão de 0 a $m - 1$
usar: Em jogos e simulações, em que basta parecer sorteio.
condicoes: Com $c \ne 0$, a lista passa por todos os $m$ valores quando: $\mdc(c, m) = 1$; $a - 1$ é múltiplo de cada primo que divide $m$; e $a - 1$ é múltiplo de 4, se $m$ for.
reconhecer: “Gere os próximos números”, “qual é o período”.
relacoes: A `Random` do Java usa esta fórmula, com $m = 2^{48}$.
:::

Com $x_0 = 7$, $a = 5$, $c = 3$ e $m = 16$:

```python
x, a, c, m = 7, 5, 3, 16
lista = [x]
for _ in range(16):
    x = (a * x + c) % m
    lista.append(x)
print(*lista[:9])
print(*lista[9:])
```

```saida
7 6 1 8 11 10 5 12 15
14 9 0 3 2 13 4 7
```

Depois de 16 números, voltou ao 7. O **período** é 16, o maior possível. As três condições valem: $\mdc(3, 16) = 1$, e $a - 1 = 4$ é múltiplo de 2 e de 4.

::: cuidado Nunca para senhas
Quem vê alguns números da lista consegue calcular os próximos. A documentação do Java avisa que `Random` não serve para segurança, e indica `SecureRandom`. Em Python, use o módulo `secrets`.
:::

::: confira
Por que um número e a soma dos algarismos dele deixam o mesmo resto na divisão por 9? Use em $73\,458$.
resposta:
Porque $10 \equiv 1 \; (\text{mod } 9)$, e então $10^k \equiv 1$. Cada algarismo, que vale ele vezes uma potência de 10, vale só ele. Em $73\,458$ a soma é $7 + 3 + 4 + 5 + 8 = 27$, múltiplo de 9. O número também é.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “prove que é sempre par”, “sempre ímpar” | módulo 2, [dois casos](#casos) |
| “deixa resto $r$ na divisão por $n$” | troque por $\equiv r \; (\text{mod } n)$ |
| “último algarismo” | módulo 10. Os dois últimos: módulo 100 |
| “resto de uma potência enorme” | [ciclo](#potencias), [Fermat](#fermat) ou [Euler](#euler) |
| “resolva $ax \equiv b$” | [mdc, dividir, inverso](#formula-linear) |
| uma sequência com “mod $m$” na regra | [calcule termo a termo](#gerador), até repetir |
| “não existe inteiro tal que” | teste todos os restos em um módulo pequeno, como 3, 4 ou 8 |

## Exemplos resolvidos {#exemplos}

::: exemplo Sempre ímpar
Prove que $5n^2 + 3n + 7$ é ímpar para todo inteiro $n$.
resolucao:
Trabalhe módulo 2. Os coeficientes também se reduzem: $5 \equiv 1$, $3 \equiv 1$ e $7 \equiv 1$. A expressão vira $n^2 + n + 1$.

- **$n$ par,** $n \equiv 0$: $0 + 0 + 1 = 1$.
- **$n$ ímpar,** $n \equiv 1$: $1 + 1 + 1 = 3 \equiv 1$.

Nos dois casos o resto é 1. A expressão é sempre ímpar.

**Confira** com $n = 2$: $20 + 6 + 7 = 33$, ímpar.
:::

::: exemplo Uma soma impossível
Prove que nenhum número da forma $4k + 3$ é a soma de dois quadrados.
resolucao:
1. **Módulo 4,** um quadrado só deixa resto 0 ou 1, como na tabela da aula.
2. **A soma de dois quadrados** pode ser $0 + 0$, $0 + 1$ ou $1 + 1$: restos 0, 1 ou 2.
3. **Nunca dá 3.** E $4k + 3 \equiv 3$. Não existe tal soma.

**Exemplos:** 7, 11, 15 e $2\,027$ não são soma de dois quadrados. Quatro casos provaram uma frase sobre infinitos números.
:::

::: exemplo Duas congruências parecidas
Resolva: (a) $7x \equiv 4 \; (\text{mod } 15)$; (b) $6x \equiv 4 \; (\text{mod } 10)$; (c) $6x \equiv 3 \; (\text{mod } 10)$.
resolucao:
**(a)** $\mdc(7, 15) = 1$, então há uma resposta. O inverso de 7 é 13. Multiplique os dois lados: $x \equiv 4 \cdot 13 = 52 \equiv 7$. **Confira:** $7 \cdot 7 = 49 = 45 + 4$.

**(b)** $\mdc(6, 10) = 2$, e 2 divide 4. Divida tudo por 2: $3x \equiv 2 \; (\text{mod } 5)$. O inverso de 3 é 2, porque $3 \cdot 2 = 6 \equiv 1$. Então $x \equiv 4 \; (\text{mod } 5)$. Entre 0 e 9 são duas respostas: **4 e 9**. **Confira:** $6 \cdot 4 = 24$ e $6 \cdot 9 = 54$.

**(c)** $\mdc(6, 10) = 2$, e 2 **não** divide 3. Não há solução. Faz sentido: $6x$ é sempre par, e um número que termina em 3 é ímpar.
:::

::: exemplo Um módulo composto
Ache o resto de $7^{222}$ na divisão por 20.
resolucao:
1. **Primos entre si?** $\mdc(7, 20) = 1$. Dá para usar Euler.
2. **Conte $\varphi(20)$:** os números de 1 a 20 sem fator 2 nem 5 são 1, 3, 7, 9, 11, 13, 17 e 19. São 8.
3. **Reduza o expoente:** $222 = 8 \cdot 27 + 6$. Então $7^{222} \equiv 7^6$.
4. **Calcule reduzindo:** $7^2 = 49 \equiv 9$. $7^4 \equiv 9^2 = 81 \equiv 1$. $7^6 = 7^4 \cdot 7^2 \equiv 9$.

O resto é **9**.

**Repare:** o 1 apareceu já em $7^4$. O ciclo é 4, menor que 8, e 4 divide 8. O teorema dá um tamanho que funciona, e não o menor.
:::

::: exemplo Um gerador ruim
Em $x_{k + 1} = (2x_k + 3) \bmod 10$, comece de $x_0 = 1$. Qual é o período? Que condição falhou?
resolucao:
1. **Calcule:** $2 \cdot 1 + 3 = 5$. $2 \cdot 5 + 3 = 13 \to 3$. $2 \cdot 3 + 3 = 9$. $2 \cdot 9 + 3 = 21 \to 1$.
2. **A lista:** 1, 5, 3, 9, 1, 5, 3, 9, …. O período é **4**, e há 10 valores possíveis.
3. **As condições:** $\mdc(3, 10) = 1$, certo. Os primos que dividem 10 são 2 e 5, e $a - 1 = 1$ não é múltiplo deles. Falhou aqui.

Os números pares nunca saem: $2x + 3$ é sempre ímpar. Um “sorteio” assim seria bem injusto.
:::

## Resumo {#resumo}

- $a \equiv b \; (\text{mod } n)$: mesmo resto, ou $n$ divide a diferença.
- Pode somar, multiplicar e elevar. Não pode cortar, a não ser um número primo com $n$.
- Frase sobre todos os inteiros: escolha um módulo e teste os restos.
- Potência: ciclo, Fermat com módulo primo, Euler com módulo composto.
- $ax \equiv b$: há solução se $\mdc(a, n)$ divide $b$. Divida, e use o inverso.
- Gerador linear: calcule até repetir. O tamanho da volta é o período.

## Fontes {#fontes}

- Rosen, *Matemática discreta e suas aplicações*, 6. ed., McGraw-Hill, 2009, seções 3.4 (congruência e geradores) e 3.7 (congruências lineares e Fermat). [Sumário da edição em inglês](https://highered.mheducation.com/sites/0072880082/information_center_view0/table_of_contents.html)
- Oscar Levin, *Discrete Mathematics: An Open Introduction*, 4. ed., seção [6.2](https://discrete.openmathbooks.org/dmoi4/sec_addtops-numbth.html) (classes de resto, congruências).
- Lehman, Leighton e Meyer, *Mathematics for Computer Science*, MIT 6.042J, 2015, seções 8.6 a 8.10 (congruência, inverso e teorema de Euler). [Leituras do curso](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/pages/readings/)
- Java, documentação da classe [`Random`](https://docs.oracle.com/javase/8/docs/api/java/util/Random.html), e Wikipedia, [Linear congruential generator](https://en.wikipedia.org/wiki/Linear_congruential_generator), para as condições do período completo.
