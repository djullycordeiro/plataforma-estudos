---
de: AED
assunto: Ordenação
resumo: Como cada método de ordenar funciona no papel, quanto custa, quem preserva os empates e qual escolher.
conferida: 2026-12-26
---

## Arrumar as cartas na mão {#problema}

Você recebe cinco cartas fora de ordem. Há mais de um jeito de arrumar:

- procurar a menor, pôr na frente, e repetir com o resto;
- pegar uma carta de cada vez e **encaixar** no lugar certo entre as que já estão na mão;
- dividir o monte em dois, arrumar cada metade e **juntar**.

Com cinco cartas, tanto faz. Com um milhão, um jeito leva segundos e o outro, horas. Cada um desses jeitos tem um nome, um custo e um comportamento nos empates. É isso que as provas perguntam.

## Três palavras {#palavras}

| Palavra | O que quer dizer |
|---|---|
| **comparação** | perguntar se um item é menor que outro. É o que se conta |
| **estável** | quem empata continua na ordem em que estava |
| **no lugar** | ordena usando só um pouquinho de memória a mais |

**Por que a estabilidade importa?** Uma lista de alunos está em ordem alfabética, e você ordena por turma. Com um método estável, dentro de cada turma os nomes **continuam** em ordem alfabética. Com um que não é, eles se embaralham.

## Seleção {#selecao}

Ache o menor de todos e troque com o primeiro. Ache o menor dos que sobraram e troque com o segundo. E assim por diante.

```python
def selecao(v):
    n = len(v)
    for i in range(n - 1):
        menor = i
        for j in range(i + 1, n):
            if v[j] < v[menor]:
                menor = j
        v[i], v[menor] = v[menor], v[i]
        print(v)

selecao([5, 2, 4, 1, 3])
```
```saida
[1, 2, 4, 5, 3]
[1, 2, 4, 5, 3]
[1, 2, 3, 5, 4]
[1, 2, 3, 4, 5]
```

**Custo.** Para achar o menor, olha todos os que faltam: $n - 1$, depois $n - 2$… São sempre $\frac{n(n - 1)}{2}$ comparações, até com a lista já em ordem. É $O(n^2)$ no melhor e no pior caso. A vantagem é trocar pouco: no máximo $n - 1$ trocas.

**Não é estável.** Em `[2a, 2b, 1]`, a primeira troca leva o 2a para o fim, e ele passa para trás do 2b.

## Bolha {#bolha}

Passe pela lista comparando **vizinhos** e troque os que estão fora de ordem. No fim da primeira passada, o maior já chegou ao final. Repita até uma passada não trocar nada.

```python
def bolha(v):
    for fim in range(len(v) - 1, 0, -1):
        trocou = False
        for j in range(fim):
            if v[j] > v[j + 1]:
                v[j], v[j + 1] = v[j + 1], v[j]
                trocou = True
        print(v)
        if not trocou:
            break

bolha([5, 2, 4, 1, 3])
```
```saida
[2, 4, 1, 3, 5]
[2, 1, 3, 4, 5]
[1, 2, 3, 4, 5]
[1, 2, 3, 4, 5]
```

**Custo.** No pior caso, $O(n^2)$. No melhor, com a lista já em ordem, uma passada basta: $O(n)$. Isso só vale **com** a variável `trocou`. Sem ela, o melhor caso também é $O(n^2)$.

**É estável**, porque só troca quando um é **maior** que o outro. Iguais não se cruzam.

## Inserção {#insercao}

A parte da esquerda está sempre em ordem. Pegue o próximo item e empurre para a direita os que são maiores, até abrir o lugar dele.

```python
def insercao(v):
    comparou = 0
    for i in range(1, len(v)):
        x, j = v[i], i - 1
        while j >= 0:
            comparou += 1
            if v[j] <= x:
                break
            v[j + 1] = v[j]
            j -= 1
        v[j + 1] = x
        print(v)
    return comparou

print(insercao([5, 2, 4, 1, 3]))
```
```saida
[2, 5, 4, 1, 3]
[2, 4, 5, 1, 3]
[1, 2, 4, 5, 3]
[1, 2, 3, 4, 5]
9
```

::: formula Comparações da inserção {#comparacoes}
$$ n - 1 \;\le\; C(n) \;\le\; \frac{n(n - 1)}{2} $$
representa: Quantas vezes o insertion sort pergunta “é maior?” para ordenar $n$ itens, do melhor ao pior caso.
letras:
- $n$ | quantos itens há
- $C(n)$ | o número de comparações entre dois itens
usar: Para dizer o custo em cada caso. O melhor é $O(n)$, e o pior, $O(n^2)$.
condicoes: Só comparações entre itens. O teste `j >= 0` não entra.
reconhecer: “Quantas comparações o Insertion Sort faz?”, “melhor e pior caso”.
relacoes: **Melhor caso:** lista já em ordem. Cada item olha só o vizinho e para. **Pior caso:** ordem contrária. O segundo item faz 1 comparação, o terceiro, 2, e o último, $n - 1$: é a [soma de 1 até n − 1](aed/complexidade#soma).
:::

**É estável**, porque para quando encontra um igual. E é ótimo para uma lista **quase** em ordem: cada item anda pouco. Por isso ele serve para pôr um item novo em uma lista que já está ordenada, o que custa $O(n)$.

## Mergesort {#merge}

Os três anteriores mexem um item de cada vez. Este divide. Corte a lista ao meio, ordene cada metade com a mesma função e **junte** as duas.

Juntar é a parte fácil: as duas metades estão em ordem, então o menor de todos é o primeiro de uma delas. Pegue, ande nela e repita.

![A lista 5 2 8 4 7 1 6 3 é cortada até sobrar um item em cada parte, e depois juntada em pares, em quartetos e no total](merge.svg "Na descida só se corta. O trabalho está na subida, ao juntar.")

```python
def juntar(a, b):
    saida, i, j = [], 0, 0
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            saida.append(a[i])
            i += 1
        else:
            saida.append(b[j])
            j += 1
    return saida + a[i:] + b[j:]

def mergesort(v):
    if len(v) <= 1:
        return v
    meio = len(v) // 2
    return juntar(mergesort(v[:meio]),
                  mergesort(v[meio:]))

print(mergesort([5, 2, 8, 4, 7, 1, 6, 3]))
```
```saida
[1, 2, 3, 4, 5, 6, 7, 8]
```

**Custo.** $T(n) = 2\,T(n/2) + n$. Pela [árvore das chamadas](aed/complexidade#recursao), $O(n \log n)$ em **todos** os casos. O preço é a memória: a lista de saída ocupa $O(n)$.

**É estável** por causa do `<=`: no empate, ganha a metade da esquerda. Com `<`, deixaria de ser.

## Quicksort {#quick}

Escolha um item, o **pivô**. Ponha os menores que ele à esquerda e os maiores à direita. Agora o pivô está no **lugar definitivo**, e basta repetir em cada lado. O trabalho está na ida, e não na volta.

```python
def dividir(v, ini, fim):
    pivo = v[fim]
    i = ini
    for j in range(ini, fim):
        if v[j] < pivo:
            v[i], v[j] = v[j], v[i]
            i += 1
    v[i], v[fim] = v[fim], v[i]
    return i

def quicksort(v, ini, fim):
    if ini < fim:
        p = dividir(v, ini, fim)
        quicksort(v, ini, p - 1)
        quicksort(v, p + 1, fim)

v = [5, 2, 4, 1, 3]
print(dividir(v, 0, 4), v)
quicksort(v, 0, 4)
print(v)
```
```saida
2 [2, 1, 3, 5, 4]
[1, 2, 3, 4, 5]
```

![Durante a divisão, o vetor tem quatro partes: menores que o pivô, maiores ou iguais, ainda não vistos e o pivô no fim](divisao.svg "O i marca onde termina a parte dos menores. O j anda.")

**Custo.** Dividir custa $n$. O resto depende de onde o pivô cai:

- **Melhor caso:** no meio. São duas metades, $2\,T(n/2) + n$: $O(n \log n)$. Em média também é assim.
- **Pior caso:** ele é sempre o menor ou o maior. Um lado fica vazio e o outro, com $n - 1$: $T(n - 1) + n$, que é $O(n^2)$.

Com o pivô no fim, o pior caso é uma lista **já em ordem**, que é comum. A defesa é sortear o pivô. **Não é estável**, porque troca itens distantes.

::: cuidado Onde fica quem é igual ao pivô
Há uma versão curta, que monta listas novas com os menores e os maiores. O pivô tem que ficar **fora das duas**. Se um grupo aceitar os iguais, o próprio pivô entra nele. Quando o pivô é o menor de todos, esse grupo é a lista inteira de novo, e a recursão nunca termina. Use três grupos: menores, **iguais** e maiores.
:::

## Heapsort {#heap}

Um **heap de máximo** é um vetor lido como árvore, em que todo pai é maior ou igual aos filhos. Então o maior de todos está sempre na posição 0.

![O vetor 9 7 2 4 5 e a mesma lista como árvore: o 9 no alto, com filhos 7 e 2, e o 7 com filhos 4 e 5](heap.svg "O vetor é a árvore lida linha por linha. Não há setas guardadas em lugar nenhum.")

::: formula Filhos no heap {#filhos}
$$
\begin{aligned}
\text{esquerdo} &= 2i + 1 \\
\text{direito} &= 2i + 2
\end{aligned}
$$
representa: Em que posições do vetor estão os filhos do item da posição $i$.
letras:
- $i$ | a posição do pai, começando de 0
usar: Para descer um item: compare com os dois filhos, troque com o **maior** e continue de lá.
condicoes: Se a conta der $n$ ou mais, o filho não existe. Os itens de $n // 2$ em diante são folhas.
reconhecer: Um código com `2 * i + 1` e `2 * i + 2`, mesmo que a função tenha outro nome.
relacoes: O pai de $i$ está em $(i - 1) // 2$. A mesma árvore, com o menor no alto, é a [fila de prioridade](algoritmos/heap).
:::

O método tem duas fases:

1. **Montar o heap.** Do último pai até a raiz, desça cada item até ele ficar maior que os filhos.
2. **Tirar o maior.** Troque o da posição 0 com o último, diminua o heap em 1 e desça o que subiu. Repita.

```python
def descer(v, i, n):
    maior = i
    for filho in (2 * i + 1, 2 * i + 2):
        if filho < n and v[filho] > v[maior]:
            maior = filho
    if maior != i:
        v[i], v[maior] = v[maior], v[i]
        descer(v, maior, n)

def heapsort(v):
    n = len(v)
    for i in range(n // 2 - 1, -1, -1):
        descer(v, i, n)
    print("heap:", v)
    for fim in range(n - 1, 0, -1):
        v[0], v[fim] = v[fim], v[0]
        descer(v, 0, fim)
        print(v[:fim], v[fim:])

heapsort([4, 9, 2, 7, 5])
```
```saida
heap: [9, 7, 2, 4, 5]
[7, 5, 2, 4] [9]
[5, 4, 2] [7, 9]
[4, 2] [5, 7, 9]
[2] [4, 5, 7, 9]
```

**Custo.** Descer um item passa, no máximo, pela altura da árvore: $O(\log n)$. A fase 2 faz isso $n - 1$ vezes, e dá $O(n \log n)$. A fase 1 custa só $O(n)$, porque metade dos itens é folha e não desce nada, um quarto desce no máximo um andar, e assim por diante.

O total é $O(n \log n)$ em todos os casos, e sem memória extra além da pilha da recursão. **Não é estável.**

## Dá para ser mais rápido? {#limite}

Só **comparando**, não. Três itens podem estar em 6 ordens diferentes, e $n$ itens, em $n!$. Cada comparação responde sim ou não, e no melhor dos casos corta as possibilidades pela metade. Então são precisas pelo menos $\log_2 n!$ comparações no pior caso, e isso cresce como $n \log n$.

Sem comparar, dá. O **counting sort** serve para números inteiros pequenos: conte quantas vezes cada valor aparece e escreva a resposta a partir das contagens. Com valores de 0 a $k$, custa $O(n + k)$.

## Todos lado a lado {#comparar}

| Método | Melhor caso | Pior caso |
|---|---|---|
| seleção | $O(n^2)$ | $O(n^2)$ |
| bolha, com parada | $O(n)$ | $O(n^2)$ |
| inserção | $O(n)$ | $O(n^2)$ |
| mergesort | $O(n \log n)$ | $O(n \log n)$ |
| quicksort | $O(n \log n)$ | $O(n^2)$ |
| heapsort | $O(n \log n)$ | $O(n \log n)$ |
| counting sort | $O(n + k)$ | $O(n + k)$ |

| Método | Estável? | Memória extra |
|---|---|---|
| seleção | não | $O(1)$ |
| bolha | sim | $O(1)$ |
| inserção | sim | $O(1)$ |
| mergesort | sim | $O(n)$ |
| quicksort | não | pilha: $O(\log n)$ em média |
| heapsort | não | $O(1)$, se descer com laço |
| counting sort | sim | $O(n + k)$ |

::: confira
Com itens todos diferentes, o heapsort tem um melhor caso $O(n)$, quando a lista já está em ordem?
resposta:
**Não.** Montar o heap desfaz a ordem, e na fase 2 cada item que sobe para o alto veio do fundo e precisa descer quase tudo de novo. É $O(n \log n)$ do mesmo jeito. Quem aproveita a lista pronta é a inserção, e a bolha com parada.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz ou mostra | Pense em |
|---|---|
| procura o menor e troca uma vez por volta | seleção |
| compara `v[j]` com `v[j + 1]` | bolha |
| empurra os maiores e encaixa | inserção |
| corta ao meio e junta | mergesort |
| `pivo`, menores e maiores | quicksort |
| `2 * i + 1` e `2 * i + 2` | heapsort |
| “quase em ordem”, “um item novo por vez” | inserção |
| “preserve a ordem dos empates” | inserção ou mergesort |
| “garanta $O(n \log n)$ sem memória extra” | heapsort |
| “inteiros de 0 a 100” | counting sort |

Quando pedirem para **analisar um código de ordenação**, siga esta ordem: diga qual método é, explique o que cada função faz, dê o custo de cada parte, junte, e feche com melhor caso, pior caso e estabilidade.

## Exemplos resolvidos {#exemplos}

::: exemplo Inserção no papel
Ordene `[7, 3, 5, 3, 9]` por inserção. Mostre cada volta e conte as comparações.
resolucao:
A barra separa a parte que já está em ordem:

| Entra | Fica assim | Comparou |
|---|---|---|
| 3 | 3 7 / 5 3 9 | 1: com 7 |
| 5 | 3 5 7 / 3 9 | 2: com 7 e 3 |
| 3 | 3 3 5 7 / 9 | 3: com 7, 5 e 3 |
| 9 | 3 3 5 7 9 | 1: com 7 |

**Total:** 7 comparações. **Confira** com os limites: para $n = 5$, tem que ficar entre 4 e 10.

O segundo 3 parou quando encontrou o primeiro, sem passar na frente. É a estabilidade aparecendo no papel.
:::

::: exemplo Qual método você usaria?
Escolha e justifique: (a) um ranking que recebe um resultado novo por vez; (b) um milhão de idades, de 0 a 120; (c) notas já em ordem alfabética, que devem sair por nota e, no empate, por nome; (d) um aparelho com pouca memória, que não pode travar nunca.
resolucao:
**(a) Inserção.** A lista já está em ordem, e o novo só precisa achar o lugar: $O(n)$ por resultado. Ordenar tudo de novo seria $O(n \log n)$.

**(b) Counting sort.** São só 121 valores possíveis: $O(n + 121)$. Qualquer método por comparação gastaria perto de 20 comparações por idade.

**(c) Mergesort**, por ser estável: quem empata na nota continua na ordem alfabética. O quicksort e o heapsort podem embaralhar.

**(d) Heapsort.** $O(n \log n)$ garantido, sem lista extra. O mergesort precisa de $O(n)$ de memória, e o quicksort pode cair no $O(n^2)$.
:::

::: exemplo O que não está certo aqui?
Este código deveria ordenar por inserção. O que ele devolve para `[5, 2, 4]`? Corrija.

```python
def ordenar(v):
    for i in range(1, len(v)):
        x = v[i]
        j = i - 1
        while j > 0 and v[j] > x:
            v[j + 1] = v[j]
            j -= 1
        v[j + 1] = x
```
resolucao:
1. **Rode no papel.** Com $i = 1$: `x` é 2 e `j` é 0. O `while` exige `j > 0`, então nem começa. A lista fica `[5, 2, 4]`.
2. **Com $i = 2$:** `x` é 4 e `j` é 1. Como 2 não é maior que 4, para. A lista continua `[5, 2, 4]`.
3. **O defeito.** A posição 0 nunca é comparada, e o primeiro item nunca sai do lugar.
4. **O conserto** é `j >= 0`. O custo não muda: $O(n)$ no melhor caso e $O(n^2)$ no pior.

Para achar erros assim, teste a menor lista que mexe em cada ponta: aqui, duas posições trocadas já mostravam o problema.
:::

::: exemplo Quicksort em uma lista pronta
Quantas comparações o quicksort desta aula faz com `[1, 2, 3, 4, 5]`? E o que acontece com $n$ itens já em ordem?
resolucao:
1. **O pivô é o último**, o 5, que é o maior. A divisão compara os outros quatro: 4 comparações.
2. **Os lados.** À esquerda ficam os 4 menores. À direita, nada.
3. **Repete** com `[1, 2, 3, 4]`: 3 comparações. Depois 2, depois 1.
4. **Total:** $4 + 3 + 2 + 1 = 10$. Com $n$ itens, $\frac{n(n - 1)}{2}$: $O(n^2)$, tão lento quanto a seleção.

Há mais um problema: a recursão desce $n$ andares, e com uma lista grande a pilha estoura. **A correção** é trocar um item sorteado com o último antes de dividir. O pior caso continua existindo, mas deixa de ser uma lista comum e passa a depender de um azar enorme.
:::

## Resumo {#resumo}

- Seleção, bolha e inserção são $O(n^2)$. Inserção e bolha caem para $O(n)$ quando a lista já está em ordem.
- Mergesort: corta ao meio e junta. Sempre $O(n \log n)$, estável, com $O(n)$ de memória.
- Quicksort: divide pelo pivô. Rápido em média, $O(n^2)$ quando o pivô é sempre um extremo.
- Heapsort: monta a árvore em $O(n)$ e tira o maior $n$ vezes. Sempre $O(n \log n)$.
- Estáveis: bolha, inserção, mergesort e counting sort.
- Comparando, ninguém passa de $n \log n$. Contando, dá $O(n + k)$.

## Fontes {#fontes}

- Cormen, Leiserson, Rivest e Stein, *Algoritmos: teoria e prática*, 3. ed., Campus, 2012, seções 2.1 (inserção), 2.3 (mergesort), 6.1 a 6.4 (heapsort), 7.1 a 7.3 (quicksort), 8.1 e 8.2 (o limite e o counting sort).
- Sedgewick e Wayne, *Algorithms*, 4. ed., Addison-Wesley, 2011: [2.1](https://algs4.cs.princeton.edu/21elementary/) (seleção e inserção, com a contagem das comparações), [2.2](https://algs4.cs.princeton.edu/22mergesort/) (mergesort), [2.3](https://algs4.cs.princeton.edu/23quicksort/) (quicksort) e [2.4](https://algs4.cs.princeton.edu/24pq/) (heap).
- Morin, *Open Data Structures*, edição em Python, seções [11.1](https://opendatastructures.org/ods-python/11_1_Comparison_Based_Sorti.html) (mergesort, quicksort, heapsort e o limite das comparações) e [11.2](https://opendatastructures.org/ods-python/11_2_Counting_Sort_Radix_So.html) (counting sort).
- MIT 6.006, primavera de 2020, aulas 3 (Sorting) e 5 (Linear Sorting). [Notas de aula](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)
