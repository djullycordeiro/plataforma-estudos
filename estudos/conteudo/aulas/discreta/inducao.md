---
de: Discreta
assunto: Indução
resumo: Como provar que uma frase vale para todos os números naturais com só duas verificações, e como escrever essa prova.
conferida: 2026-12-26
---

## A fila de dominós {#problema}

Há uma fila de dominós que não acaba nunca. Você quer ter certeza de que **todos** vão cair. Conferir um por um é impossível. Mas bastam duas garantias:

1. o **primeiro** cai;
2. **sempre que um cai, ele derruba o próximo**.

![Uma fila de dominós em pé, com os primeiros já inclinados, cada um encostando no seguinte](dominos.svg "A segunda garantia não diz que algum caiu. Diz só que, se um cair, o próximo cai.")

A **indução** é isso com números. Some os primeiros números pares: $2 = 2$, $2 + 4 = 6$, $2 + 4 + 6 = 12$. Parece que a soma de $n$ deles é sempre $n(n + 1)$. Testar até um milhão não prova nada sobre o seguinte. A indução prova para todos, em poucas linhas.

## O princípio {#principio}

::: formula Princípio da indução {#inducao}
$$
\begin{aligned}
& P(1) \\
& P(k) \to P(k + 1), \;\; \forall k \ge 1 \\
& \therefore\; P(n), \;\; \forall n \ge 1
\end{aligned}
$$
representa: Se vale no começo, e se valer em um número obriga a valer no seguinte, então vale em todos.
letras:
- $P(n)$ | a **frase** sobre o número $n$. É uma afirmação, e não uma conta
- $k$ | um número qualquer, em que se supõe que a frase vale
- $\forall$ | “para todo”
- $\therefore$ | “portanto”
usar: Para provar uma frase sobre **todos** os naturais, a partir de algum.
condicoes: As duas partes são obrigatórias. A base pode ser em outro número, e aí a frase vale dali para a frente.
reconhecer: “Prove por indução”, “para todo $n \ge 1$”, somas com reticências.
relacoes: É a [recursão](aed/recursao) das provas: a base é o caso de parada, e o passo usa a resposta do tamanho anterior.
:::

**Por que funciona?** $P(1)$ vale. O passo, com $k = 1$, dá $P(2)$. Com $k = 2$, dá $P(3)$. E assim se chega a qualquer número, sem pular nenhum.

## O roteiro {#roteiro}

Uma prova por indução tem cinco partes. Escreva todas, com o nome:

1. **A frase.** “Seja $P(n)$: …”.
2. **A base.** Confira $P(1)$, calculando os dois lados.
3. **A hipótese.** “Suponha que $P(k)$ vale para **um** $k \ge 1$.” Escreva a frase com $k$ no lugar de $n$.
4. **O passo.** Escreva o que falta provar, que é a frase com $k + 1$. Chegue nela **usando a hipótese**.
5. **A conclusão.** “Pelo princípio da indução, $P(n)$ vale para todo $n \ge 1$.”

Com os pares:

**A frase.** $P(n)$: $2 + 4 + \ldots + 2n = n(n + 1)$.

**A base.** Com $n = 1$, a soma é 2, e $1 \cdot 2 = 2$. Vale.

**A hipótese.** $2 + 4 + \ldots + 2k = k(k + 1)$.

**O passo.** Quero mostrar que $2 + 4 + \ldots + 2(k + 1) = (k + 1)(k + 2)$. A soma nova é a antiga **mais um termo**, e a antiga eu conheço:

$$
\begin{aligned}
& \underbrace{2 + 4 + \ldots + 2k}_{k(k + 1)} + 2(k + 1) \\
&= k(k + 1) + 2(k + 1) \\
&= (k + 1)(k + 2)
\end{aligned}
$$

**A conclusão.** Por indução, vale para todo $n \ge 1$.

::: cuidado Não comece pelo que você quer provar
Escrever $P(k + 1)$ e mexer nos dois lados até dar $0 = 0$ não é prova: de uma frase falsa também se chega em algo verdadeiro. Comece por **um lado**, use a hipótese e transforme até chegar no outro. E a hipótese é sobre **um** $k$, não sobre todos: supor para todos seria supor o que se quer.
:::

## O passo, em cada tipo de questão {#tipos}

| Tipo | O que fazer no passo |
|---|---|
| soma | separe o último termo, troque o resto pela hipótese e ponha em evidência |
| desigualdade | troque pela hipótese e mostre que o que sobrou também é maior |
| divisibilidade | some e subtraia até a frase da hipótese aparecer inteira |
| recorrência | use a regra que liga um termo ao anterior |

**Desigualdade.** Para $2^n > n$: a base é $2 > 1$. No passo, $2^{k + 1} = 2 \cdot 2^k > 2k$, pela hipótese. E $2k = k + k \ge k + 1$, porque $k \ge 1$. Juntando, $2^{k + 1} > k + 1$. Repare que uma desigualdade é uma **corrente**: cada elo aponta para o mesmo lado.

**Divisibilidade.** Para “$4^n - 1$ é múltiplo de 3”: a base é $4 - 1 = 3$. No passo, faça aparecer $4^k - 1$:

$$ 4^{k + 1} - 1 = 4(4^k - 1) + 3 $$

O primeiro pedaço é múltiplo de 3 pela hipótese, e o segundo também. A soma é múltiplo de 3.

## Quando o anterior não basta {#forte}

Às vezes $P(k + 1)$ depende de um caso mais antigo. Na **indução forte**, você supõe a frase para **todos** os números da base até $k$:

::: conceito Indução forte {#inducao-forte}
```texto
base:     P(1), e outras se precisar
hipótese: P(1), P(2), ..., P(k) valem
passo:    chegar em P(k + 1)
```
representa: O mesmo princípio, com uma hipótese mais rica: em vez de um dominó atrás, todos os de trás.
letras:
- `base` | tantos casos quantos o passo olhar para trás
- `hipótese` | todos os anteriores, e não só o último
usar: Quando o passo corta o número em pedaços menores, ou volta dois ou mais.
condicoes: Se o passo volta 3 casas, confira 3 bases.
reconhecer: Fatores primos, sequências com dois termos para trás, somas de selos e moedas.
relacoes: Um laço que só olha o último resultado é a indução comum. Uma [recursão](aed/recursao#escrever) que chama tamanhos variados pede a forte.
:::

**Um exemplo clássico:** todo inteiro $n \ge 2$ é primo ou produto de primos. Suponha para todos de 2 até $k$. Se $k + 1$ é primo, acabou. Se não é, $k + 1 = a \cdot b$, com os dois menores que ele. Pela hipótese, $a$ e $b$ são produtos de primos, e então $k + 1$ também é. Saber só sobre o $k$ não ajudaria: o $k$ não é um fator de $k + 1$.

## Os naturais desde o zero {#naturais}

Algumas questões pedem para usar **apenas as definições**. Nelas, nem $1 + 1 = 2$ é de graça. Os naturais são construídos com o 0 e o **sucessor** $S$, “o próximo”: $1 = S(0)$, $2 = S(1)$, $3 = S(2)$.

A soma e o produto são definidos por recursão no número da **direita**:

| Definição | Em português |
|---|---|
| $a + 0 = a$ | somar zero não muda |
| $a + S(b) = S(a + b)$ | somar o próximo é o próximo da soma |
| $a \cdot 0 = 0$ | nenhuma parcela |
| $a \cdot S(b) = a \cdot b + a$ | uma parcela a mais |

**Por que 2 + 2 = 4?** Use a segunda linha até chegar na primeira:

$$
\begin{aligned}
2 + 2 &= 2 + S(1) = S(2 + 1) \\
&= S(2 + S(0)) = S(S(2 + 0)) \\
&= S(S(2)) = S(3) = 4
\end{aligned}
$$

**Provar uma propriedade** é fazer indução, com 0 na base e $S(c)$ no passo. A soma é associativa, $(a + b) + c = a + (b + c)$, por indução em $c$:

- **Base,** $c = 0$: $(a + b) + 0 = a + b$, e $a + (b + 0) = a + b$. Iguais.
- **Passo:** suponha para $c$. Então

$$
\begin{aligned}
(a + b) + S(c) &= S((a + b) + c) \\
&= S(a + (b + c)) \\
&= a + S(b + c) \\
&= a + (b + S(c))
\end{aligned}
$$

A segunda linha usou a hipótese. As outras usaram só a definição da soma.

**A dica que resolve essas questões:** faça a indução na variável da **direita**, porque é nela que as definições agem. E use uma coisa por linha, com o motivo ao lado.

::: confira
Uma “prova” diz que todos os cavalos têm a mesma cor. Base: um cavalo sozinho tem a cor dele mesmo. Passo: em um grupo de $k + 1$, tire o primeiro, e os $k$ que sobram têm a mesma cor. Tire o último, e os outros $k$ também. Como os dois grupos têm cavalos em comum, é tudo uma cor só. Onde está o erro?
resposta:
**No passo de 1 para 2.** Com dois cavalos, tirar o primeiro deixa um, e tirar o último deixa o outro. Os dois grupos **não têm ninguém em comum**. O passo funciona de 2 em diante, mas o primeiro dominó não derruba o segundo.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “para todo $n \ge 1$”, com uma soma | [o roteiro](#roteiro), separando o último termo |
| “para todo $n \ge 5$” | a base é 5, e não 1 |
| uma desigualdade | monte a [corrente](#tipos), e use $k \ge$ a base |
| “é divisível por”, “é múltiplo de” | faça a hipótese [aparecer inteira](#tipos) |
| “usando apenas as definições” | [soma e produto com o sucessor](#naturais) |
| $a_n$ depende de $a_{n - 1}$ e $a_{n - 2}$ | [indução forte](#inducao-forte), com duas bases |

## Exemplos resolvidos {#exemplos}

::: exemplo A soma das potências de 2
Prove que $1 + 2 + 4 + \ldots + 2^n = 2^{n + 1} - 1$, para todo $n \ge 0$.
resolucao:
1. **Base,** $n = 0$: a soma é só o 1, e $2^1 - 1 = 1$. Vale.
2. **Hipótese:** $1 + 2 + \ldots + 2^k = 2^{k + 1} - 1$.
3. **Passo.** Quero chegar em $2^{k + 2} - 1$. Separe o último termo:

$$
\begin{aligned}
& (1 + 2 + \ldots + 2^k) + 2^{k + 1} \\
&= (2^{k + 1} - 1) + 2^{k + 1} \\
&= 2 \cdot 2^{k + 1} - 1 = 2^{k + 2} - 1
\end{aligned}
$$

**Conclusão.** Por indução, vale para todo $n \ge 0$.

A base aqui é 0, porque o enunciado diz $n \ge 0$. É esta soma que conta os nós de uma [árvore cheia](aed/arvores#cheia).
:::

::: exemplo A soma dos quadrados
Prove que $1^2 + 2^2 + \ldots + n^2 = \frac{n(n + 1)(2n + 1)}{6}$, para todo $n \ge 1$.
resolucao:
1. **Base:** $1 = \frac{1 \cdot 2 \cdot 3}{6}$. Vale.
2. **Hipótese:** $1^2 + \ldots + k^2 = \frac{k(k + 1)(2k + 1)}{6}$.
3. **O alvo:** $\frac{(k + 1)(k + 2)(2k + 3)}{6}$. Tenha ele à vista, para saber aonde ir.
4. **Passo.** Some $(k + 1)^2$ e, **antes de abrir as contas**, ponha $(k + 1)$ em evidência:

$$
\begin{aligned}
& \frac{k(k + 1)(2k + 1)}{6} + (k + 1)^2 \\
&= \frac{k + 1}{6}\left(k(2k + 1) + 6(k + 1)\right) \\
&= \frac{k + 1}{6}\left(2k^2 + 7k + 6\right) \\
&= \frac{(k + 1)(k + 2)(2k + 3)}{6}
\end{aligned}
$$

A última linha vem de $(k + 2)(2k + 3) = 2k^2 + 7k + 6$. Se não enxergar a fatoração, abra o alvo e compare: vale igual.
:::

::: exemplo Fatorial contra potência
Prove que $n! > 2^n$, para todo $n \ge 4$.
resolucao:
1. **Base,** $n = 4$: $24 > 16$. Vale. Com $n = 3$ não valeria, porque $6 < 8$. Por isso o enunciado começa no 4.
2. **Hipótese:** $k! > 2^k$, com $k \ge 4$.
3. **Passo.** Comece pelo lado esquerdo do alvo:

$$
\begin{aligned}
(k + 1)! &= (k + 1) \cdot k! \\
&> (k + 1) \cdot 2^k \\
&> 2 \cdot 2^k = 2^{k + 1}
\end{aligned}
$$

A segunda linha é a hipótese. A terceira usa $k + 1 > 2$, que é verdade porque $k \ge 4$.

**Conclusão.** Vale para todo $n \ge 4$. O “$k \ge$ base” quase sempre é usado em alguma linha: se sobrou, confira se não faltou justificar um passo.
:::

::: exemplo Sempre múltiplo de 3
Prove que $n^3 - n$ é múltiplo de 3, para todo $n \ge 1$.
resolucao:
1. **Base:** $1 - 1 = 0$, e 0 é múltiplo de 3.
2. **Hipótese:** $k^3 - k$ é múltiplo de 3.
3. **Passo.** Abra e procure a hipótese lá dentro:

$$
\begin{aligned}
& (k + 1)^3 - (k + 1) \\
&= k^3 + 3k^2 + 3k + 1 - k - 1 \\
&= (k^3 - k) + 3(k^2 + k)
\end{aligned}
$$

O primeiro parêntese é múltiplo de 3 pela hipótese. O segundo pedaço tem o 3 na frente. A soma de dois múltiplos de 3 é múltiplo de 3.
:::

::: exemplo Selos de 3 e de 5
Prove que qualquer valor inteiro a partir de 8 pode ser formado só com selos de 3 e de 5.
resolucao:
1. **O passo olha 3 casas para trás:** se sei formar $n - 3$, junto um selo de 3 e tenho $n$. Então preciso de **três** bases seguidas.
2. **Bases:** $8 = 3 + 5$, $9 = 3 + 3 + 3$, $10 = 5 + 5$.
3. **Hipótese forte:** todos os valores de 8 até $k$ podem ser formados, com $k \ge 10$.
4. **Passo.** Para $k + 1$: o valor $k + 1 - 3 = k - 2$ é pelo menos 8, então está coberto pela hipótese. Junte um selo de 3.

**Conclusão.** Todo valor a partir de 8 funciona. Com só uma base, a prova teria um furo: o 11 vem do 8, mas o 9 não vem de ninguém.
:::

::: exemplo A distributiva, só com as definições
Usando as definições de soma e produto e a associativa da soma, prove que $a \cdot (b + c) = a \cdot b + a \cdot c$.
resolucao:
Indução em $c$, a variável da direita.

**Base,** $c = 0$: $a \cdot (b + 0) = a \cdot b$. Do outro lado, $a \cdot b + a \cdot 0 = a \cdot b + 0 = a \cdot b$. Iguais.

**Passo:** suponha para $c$ e prove para $S(c)$.

| Conta | Motivo |
|---|---|
| $a \cdot (b + S(c))$ | o ponto de partida |
| $a \cdot S(b + c)$ | definição da soma |
| $a \cdot (b + c) + a$ | definição do produto |
| $(a \cdot b + a \cdot c) + a$ | hipótese |
| $a \cdot b + (a \cdot c + a)$ | associativa da soma |
| $a \cdot b + a \cdot S(c)$ | definição do produto, ao contrário |

**O que esta prova ensina:** propriedades se provam em ordem. A do produto precisou da associativa da soma, já provada. A associativa do produto, por sua vez, precisa desta.
:::

## Resumo {#resumo}

- Base: o primeiro caso. Passo: de $k$ para $k + 1$. As duas partes são obrigatórias.
- Escreva a frase, a base, a hipótese, o passo e a conclusão, com esses nomes.
- Comece por um lado e chegue no outro, usando a hipótese no caminho.
- Soma: separe o último termo. Desigualdade: corrente. Divisível: faça a hipótese aparecer.
- Se o passo volta mais de uma casa, use a indução forte e confira mais bases.
- Só com definições: indução na variável da direita, uma regra por linha.

## Fontes {#fontes}

- Rosen, *Matemática discreta e suas aplicações*, 6. ed., McGraw-Hill, 2009, seções 4.1 (indução) e 4.2 (indução forte). [Sumário da edição em inglês](https://highered.mheducation.com/sites/0072880082/information_center_view0/table_of_contents.html)
- Oscar Levin, *Discrete Mathematics: An Open Introduction*, 4. ed., seções [4.5](https://discrete.openmathbooks.org/dmoi4/sec_seq-induction.html) (indução) e [4.6](https://discrete.openmathbooks.org/dmoi4/sec_seq-strong-induction.html) (indução forte).
- Lehman, Leighton e Meyer, *Mathematics for Computer Science*, MIT 6.042J, 2015, seções 5.1 a 5.3, que também discute a prova errada dos cavalos. [Leituras do curso](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/pages/readings/)
- Os naturais com 0 e sucessor: o [Natural Number Game](https://adam.math.hhu.de/), um jogo em que você prova essas propriedades no computador, uma regra por vez.
