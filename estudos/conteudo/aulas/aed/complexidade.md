---
de: AED
assunto: Complexidade
resumo: Como contar os passos de um código, montar a expressão e chegar no O dela, com laços e com recursão.
conferida: 2026-12-26
---

## Quantos apertos de mão? {#problema}

Em uma reunião, todo mundo aperta a mão de todo mundo, uma vez. Com 10 pessoas, são 45 apertos. E com 100? Não são 450. São **4.950**.

As pessoas aumentaram 10 vezes, e os apertos, 110. Um programa que compara cada item com todos os outros sofre do mesmo jeito: é rápido no teste com 10 linhas e lento demais com os dados de verdade.

A **complexidade** responde a uma pergunta: se a entrada crescer, quanto cresce o trabalho? A aula de [complexidade](algoritmos/complexidade) da trilha de Algoritmos ensina a estimar de cabeça. Aqui você aprende a **montar a conta e justificar**, como uma prova pede.

## Contar os passos {#conta}

Medir com relógio não serve, porque muda de um computador para outro. O que não muda é a **quantidade de passos** em função do tamanho $n$ da entrada. Ela se chama $T(n)$.

```python
def soma_tudo(v):
    soma = 0         # 1 vez
    for x in v:      # n voltas
        soma += x    # n vezes
    return soma      # 1 vez
```

Contando cada linha como um passo, $T(n) = 1 + n + n + 1 = 2n + 2$.

Outra pessoa pode contar diferente, porque o `for` também testa se a lista acabou. Não faz mal: essas diferenças somem no próximo passo.

Quando a questão pede “o número de comparações”, conte só a linha que compara. Quando pede a complexidade, olhe para a linha que **mais se repete**, a do laço mais de dentro.

## Da conta ao O {#o-grande}

Para $n$ grande, quase toda a conta é um termo só. Em $T(n) = 3n^2 + 5n + 2$, com $n = 1000$, o $3n^2$ vale 3.000.000, e o resto todo, 5.002. Então faça duas coisas:

1. guarde só o termo que **cresce mais**;
2. jogue fora o **número que multiplica** esse termo.

Fica $O(n^2)$. O número sai porque depende do que você chamou de passo. O jeito de crescer, não.

::: formula A definição do O grande {#definicao}
$$ T(n) \le c \cdot g(n) \quad \text{para } n \ge n_0 $$
representa: $T(n)$ é $O(g(n))$ quando, a partir de algum tamanho, ela nunca passa de um múltiplo fixo de $g(n)$. É um **teto**.
letras:
- $T(n)$ | os passos para uma entrada de tamanho $n$
- $g(n)$ | a função simples da comparação, como $n$ ou $n^2$
- $c$ | um número positivo que você escolhe
- $n_0$ | o tamanho a partir do qual a frase vale
usar: Quando a questão pede para **provar** que algo é $O(\dots)$. Basta achar um par de $c$ e $n_0$ que funcione.
condicoes: O $c$ não pode depender de $n$.
reconhecer: “Mostre, pela definição, que…”.
relacoes: $\Omega$ é o contrário, um **piso**: $T(n) \ge c \cdot g(n)$. E $\Theta$ é quando o teto e o piso têm a mesma forma.
:::

**Uma prova pela definição.** Por que $3n^2 + 5n + 2$ é $O(n^2)$? Para $n \ge 1$, vale $5n \le 5n^2$ e $2 \le 2n^2$. Somando:

$$ T(n) \le 3n^2 + 5n^2 + 2n^2 = 10n^2 $$

Pronto: $c = 10$ e $n_0 = 1$. O truque serve sempre: troque cada termo menor pela potência maior.

## Quantas voltas dá cada laço {#lacos}

| O laço | Voltas |
|---|---|
| `for i in range(n)` | $n$ |
| `for i in range(0, n, 3)` | $n/3$, que é $O(n)$ |
| `for j in range(5)` | 5, que é $O(1)$ |
| `while k < n: k *= 2` | $\log_2 n$ |
| `while k > 1: k //= 2` | $\log_2 n$ |
| `for i in range(1 << n)` | $2^n$ |

**Por que dobrar dá logaritmo?** Começando de 1, depois de $j$ voltas $k$ vale $2^j$. O laço para quando $2^j$ alcança $n$, ou seja, quando $j$ chega a $\log_2 n$. É a definição do logaritmo: quantas vezes se dobra o 1 até chegar em $n$.

Na última linha, `1 << n` empurra o 1 em $n$ casas, no sistema binário. Cada casa dobra o valor, e por isso ele vale $2^n$.

### Um laço dentro do outro {#dentro}

Se o de dentro dá sempre o mesmo número de voltas, **multiplique**. Se ele depende do de fora, **some volta a volta**. É o caso dos apertos de mão:

```python
for i in range(n):
    for j in range(i + 1, n):
        comparar(v[i], v[j])
```

A primeira pessoa aperta $n - 1$ mãos. A segunda aperta $n - 2$, porque a primeira já passou por ela. A última não aperta nenhuma.

![Um quadrado de seis linhas por seis colunas. Os pontos acima da diagonal estão cheios e formam um triângulo](triangulo.svg "Com 6 pessoas: 5 + 4 + 3 + 2 + 1 = 15 apertos, menos da metade do quadrado de 36.")

::: formula Soma de 1 até m {#soma}
$$ 1 + 2 + \dots + m = \frac{m(m + 1)}{2} $$
representa: Quantas voltas dá, ao todo, um laço de dentro que cresce ou encolhe de um em um.
letras:
- $m$ | a maior quantidade de voltas do laço de dentro
usar: Quando o laço de dentro começa em `i` ou vai até `i`.
condicoes: Cada parcela tem que ter exatamente um a mais que a anterior.
reconhecer: `range(i)`, `range(i, n)`, `range(i + 1, n)`.
relacoes: Escreva a soma de novo, ao contrário, embaixo da primeira. Cada par dá $m + 1$, e são $m$ pares. Como isso conta tudo em dobro, divida por 2. Outra prova, por [indução](discreta/inducao).
:::

Nos apertos, a maior parcela é $n - 1$. A soma dá $\frac{(n - 1)n}{2} = \frac{n^2}{2} - \frac{n}{2}$, que é $O(n^2)$. Metade do quadrado ainda cresce como o quadrado.

## Juntar as partes {#juntar}

- Um trecho **depois** do outro: some, e no fim fica só o maior.
- Um laço **dentro** do outro: multiplique, ou some volta a volta.
- Um `if`: conte o lado mais caro.
- Uma chamada de função: conte o que ela custa por dentro. `x in lista`, `min(lista)` e `lista[1:]` [escondem um laço](algoritmos/complexidade#ler-codigo).

Quando o enunciado diz “desenvolva a expressão antes de simplificar”, ele quer ver a soma inteira, com os números. O corte é o último passo.

## Melhor caso e pior caso {#casos}

Procure um nome em uma lista, do começo ao fim. Ele pode estar na primeira posição ou não estar em lugar nenhum. O tamanho é o mesmo, e o trabalho, não.

| Caso | O que é | Na busca |
|---|---|---|
| melhor | a entrada mais sortuda de tamanho $n$ | $O(1)$ |
| pior | a mais azarada | $O(n)$ |
| médio | a média de todas as entradas | $O(n)$, metade da lista |

Se a questão não disser qual, ela quer o **pior caso**. E diga sempre **qual entrada** o causa: “o pior caso é quando o nome não está na lista”.

::: cuidado Melhor caso não é lista pequena
“O melhor caso é a lista vazia” está errado. Os casos comparam entradas do **mesmo tamanho** $n$. E o O não quer dizer pior caso: ele é um teto, e dá para escrever um para cada caso.
:::

## Quando a função chama a si mesma {#recursao}

Na [recursão](aed/recursao), $T(n)$ aparece dos dois lados da conta. O mergesort corta a lista em duas metades, ordena cada uma e gasta $n$ passos para juntar: $T(n) = 2\,T(n/2) + n$.

Desenhe a **árvore das chamadas** e some um andar de cada vez:

![Uma árvore: no alto n, embaixo duas metades n sobre 2, embaixo quatro partes n sobre 4. Cada andar soma n](arvore-chamadas.svg "O tamanho cai pela metade a cada andar, mas a quantidade de partes dobra. Todo andar soma n.")

O tamanho cai pela metade até chegar em 1, e por isso são $\log_2 n + 1$ andares. Cada um soma $n$. O total é $n \log_2 n + n$, que é $O(n \log n)$.

As contas que mais aparecem, todas com um trabalho fixo no caso base:

| $T(n) =$ | O que acontece | Total |
|---|---|---|
| $T(n - 1) + 1$ | desce de um em um | $O(n)$ |
| $T(n - 1) + n$ | desce de um em um e percorre tudo | $O(n^2)$ |
| $T(n/2) + 1$ | corta ao meio e segue **um** lado | $O(\log n)$ |
| $2\,T(n/2) + 1$ | segue os **dois** lados | $O(n)$ |
| $2\,T(n/2) + n$ | os dois lados e percorre tudo | $O(n \log n)$ |
| $2\,T(n - 1) + 1$ | duas chamadas quase do mesmo tamanho | $O(2^n)$ |

Os livros têm uma receita pronta para os casos que dividem $n$, o **teorema mestre**. A árvore chega no mesmo lugar e ainda mostra o porquê. As contas que tiram 1 ou 2 de $n$ têm um [método próprio](discreta/recorrencia), na Matemática Discreta.

::: confira
Uma função faz um laço de $n$ voltas e depois chama a si mesma **uma** vez, com $n/2$. É $O(n \log n)$?
resposta:
**Não, é $O(n)$.** Há um ramo só. Os andares custam $n$, $n/2$, $n/4$…, e essa soma nunca passa de $2n$. Para dar $n \log n$, cada andar teria que custar $n$.
:::

## E a memória? {#memoria}

A mesma conta serve para o **espaço extra**, fora a entrada. Uma variável é $O(1)$. Uma lista nova com $n$ itens é $O(n)$.

Na recursão, cada chamada parada ocupa um lugar na [pilha](aed/recursao#pilha). O que conta é a **altura** da árvore, e não o total de chamadas: só fica parado o caminho que vai da primeira até a atual.

## O tamanho da diferença {#tabela}

| Crescimento | $n = 10$ | $n = 1000$ |
|---|---|---|
| $\log_2 n$ | 3,3 | 10 |
| $n$ | 10 | 1.000 |
| $n \log_2 n$ | 33 | 9.966 |
| $n^2$ | 100 | 1.000.000 |
| $2^n$ | 1.024 | um número com 302 algarismos |

## Como reconhecer na questão {#reconhecer}

| O código tem | O que fazer |
|---|---|
| laços um depois do outro | some, e fique com o maior |
| um laço dentro do outro, independentes | multiplique |
| `range(i, n)` dentro de um laço | [soma de 1 até m](#soma): $O(n^2)$ |
| variável que dobra ou cai pela metade | $O(\log n)$ |
| `1 << n` ou `2 ** n` voltas | $O(2^n)$ |
| a função chamando a si mesma | escreva $T(n)$ e desenhe [a árvore](#recursao) |
| “no melhor e no pior caso” | diga que entrada causa [cada um](#casos) |
| “prove que é O de…” | [a definição](#definicao), com $c$ e $n_0$ |

## Exemplos resolvidos {#exemplos}

::: exemplo Três partes, uma expressão
Monte $T(n)$, contando a linha mais de dentro de cada parte, e só depois simplifique.

```python
def medir(v):
    n, total = len(v), 0
    for i in range(n):          # parte A
        for j in range(i + 1, n):
            total += abs(v[i] - v[j])
    i = n
    while i > 1:                # parte B
        i //= 2
        total += 1
    for i in range(0, n, 2):    # parte C
        for j in range(4):
            total += v[i]
    return total
```
resolucao:
1. **Parte A.** O laço de dentro dá $n - 1$, $n - 2$, …, 0 voltas. A soma é $\frac{n(n - 1)}{2}$.
2. **Parte B.** O `i` cai pela metade: $\log_2 n$ voltas.
3. **Parte C.** São $n/2$ voltas de fora, com 4 de dentro em cada: $2n$. O 4 é fixo, então isto **não** é $n^2$.
4. **A expressão inteira:**

$$
\begin{aligned}
T(n) &= \frac{n^2}{2} - \frac{n}{2} + \log_2 n + 2n \\
&= \frac{n^2}{2} + \frac{3n}{2} + \log_2 n
\end{aligned}
$$

**Simplificando:** o termo que cresce mais é $n^2/2$. Sem o $\frac{1}{2}$, fica $O(n^2)$.

**Confira** com $n = 8$: A dá 28, B dá 3 e C dá 16, no total 47. A fórmula dá $32 + 12 + 3 = 47$.
:::

::: exemplo O laço que engana
Qual é a complexidade?

```python
k = 1
while k <= n:
    for i in range(k):
        usar(i)
    k *= 2
```
resolucao:
1. **A resposta apressada.** O laço de fora dá $\log_2 n$ voltas, e o de dentro, até $n$. Multiplicando, $O(n \log n)$. É um teto verdadeiro, mas folgado demais.
2. **O laço de dentro depende do de fora**, então some volta a volta: $1 + 2 + 4 + 8 + \dots$, até o maior $k$ que cabe em $n$.
3. **Essa soma tem um padrão.** $1 + 2 + 4 = 7$, um a menos que 8. Cada parcela é maior que todas as anteriores juntas. Então o total é menor que duas vezes a última, que é no máximo $n$.
4. **O total** fica abaixo de $2n$: é $O(n)$.

**Confira** com $n = 100$: $1 + 2 + 4 + \dots + 64 = 127$, menor que 200.
:::

::: exemplo Dividir ao meio não basta
Esta função acha o maior valor. Ela corta o problema ao meio, então é $O(\log n)$?

```python
def maior(v, a, b):
    if a == b:
        return v[a]
    m = (a + b) // 2
    return max(maior(v, a, m),
               maior(v, m + 1, b))
```
resolucao:
1. **A conta.** São **duas** chamadas com metade do tamanho, mais um trabalho fixo: $T(n) = 2\,T(n/2) + 1$.
2. **A árvore.** Os andares têm 1, 2, 4, …, $n$ chamadas, cada uma com trabalho fixo. A soma é $2n - 1$.
3. **O tempo** é $O(n)$, igual ao de um laço comum. Faz sentido: para achar o maior, é preciso olhar todos.
4. **A memória** é $O(\log n)$, a altura da árvore.

O logaritmo só aparece quando se **joga fora** uma das metades, como na [busca binária](algoritmos/busca-binaria).
:::

::: exemplo Quem foi convidado duas vezes?
Uma lista tem $n$ nomes, e outra, $m$. Compare duas formas de contar os nomes que estão nas duas: (1) para cada nome da primeira, percorrer a segunda; (2) pôr a segunda em um conjunto e perguntar por cada nome da primeira. Quando a forma 1 é aceitável?
resolucao:
1. **Forma 1.** São $n$ voltas de até $m$ comparações: $O(n \cdot m)$. A memória extra é $O(1)$.
2. **Forma 2.** Montar o conjunto custa $m$ passos. Cada pergunta custa $O(1)$ em média, e são $n$: $O(n + m)$. A memória extra é $O(m)$.
3. **Com 10.000 nomes em cada**, são até 100 milhões de passos contra 20 mil.
4. **Quando a 1 serve.** Se uma das listas tem um tamanho pequeno e fixo, como 5 nomes, $n \cdot 5$ é $O(n)$, e dispensa a memória extra.

A resposta completa compara tempo **e** memória, e diz em que situação cada uma vence. Por que a pergunta ao conjunto é tão rápida está em [Dicionário e busca](aed/hash).
:::

::: exemplo Todos os grupos possíveis
Este código soma cada grupo que dá para formar com os números de `v`. Monte $T(n)$.

```python
n = len(v)
for i in range(1 << n):
    soma = 0
    for j in range(n):
        if i >> j & 1:
            soma += v[j]
```
resolucao:
1. **O laço de fora** dá $2^n$ voltas. É a quantidade de grupos, porque cada número pode estar dentro ou fora.
2. **Em cada volta**, há 1 passo para zerar a soma e $n$ voltas do laço de dentro.
3. **A expressão** é $T(n) = 2^n(1 + n) = 2^n + n\,2^n$.
4. **O termo que cresce mais** é $n\,2^n$. O $n$ não é um número fixo, então não pode sair: $O(n\,2^n)$.

Com 20 números, já são mais de 20 milhões de passos. Com 21, mais que o dobro.
:::

## Resumo {#resumo}

- Conte passos, e não segundos. $T(n)$ é a conta inteira, e o O guarda só o termo que cresce mais.
- Em sequência, some. Um dentro do outro, multiplique. Se o de dentro depende do de fora, some volta a volta.
- $1 + 2 + \dots + m = m(m + 1)/2$. Já $1 + 2 + 4 + \dots$ é menos que o dobro da última parcela.
- Dobrar ou cortar pela metade dá $\log_2 n$.
- Melhor e pior caso comparam entradas do mesmo tamanho. Diga qual entrada causa cada um.
- Na recursão, desenhe a árvore e some por andar. A memória é a altura.
- Provar um O é achar $c$ e $n_0$.

## Fontes {#fontes}

- Cormen, Leiserson, Rivest e Stein, *Algoritmos: teoria e prática*, 3. ed., Campus, 2012, seções 2.2 (contar os passos), 3.1 (as definições de O, Ω e Θ), 4.4 (árvore de recursão) e 4.5 (teorema mestre).
- Sedgewick e Wayne, *Algorithms*, 4. ed., Addison-Wesley, 2011, [seção 1.4](https://algs4.cs.princeton.edu/14analysis/), que mede programas de verdade e compara com a conta.
- Morin, *Open Data Structures*, edição em Python, seções [1.3](https://opendatastructures.org/ods-python/1_3_Mathematical_Background.html) (notação assintótica) e [1.5](https://opendatastructures.org/ods-python/1_5_Correctness_Time_Comple.html) (tempo e memória).
- Documentação do Python, [complexidade das operações](https://docs.python.org/pt-br/3/builtins/time-complexity.html) de listas, conjuntos e dicionários.
