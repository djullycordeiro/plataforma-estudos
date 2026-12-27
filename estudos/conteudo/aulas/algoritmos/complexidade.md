---
de: Algoritmos
assunto: Complexidade
resumo: Como prever, antes de rodar, se um programa termina a tempo com uma entrada grande.
conferida: 2026-12-26
---

## Dois programas certos, e só um termina {#problema}

A tarefa: descobrir a maior diferença entre dois números de uma lista. Um jeito é comparar todos com todos:

```python
def por_pares(lista):
    maior = 0
    for a in lista:
        for b in lista:
            if a - b > maior:
                maior = a - b
    return maior
```

Outro é perceber que a maior diferença é sempre entre o maior e o menor:

```python
def direto(lista):
    return max(lista) - min(lista)
```

Os dois dão a resposta certa. Com 10 números, os dois são instantâneos. Com 200.000 números, o segundo ainda é instantâneo, e o primeiro leva quase meia hora. Nenhum dos dois tem erro. O que muda é **quanto trabalho cresce quando a entrada cresce**. É isso que a complexidade mede.

## Contar passos, e não segundos {#passos}

Segundos dependem do computador, da linguagem e até do que mais está aberto. Então a gente conta outra coisa: quantas operações simples o programa faz, em função do tamanho da entrada, que chamamos de **n**.

- `direto` olha a lista duas vezes: uma para o maior e outra para o menor. São cerca de 2n passos.
- `por_pares` tem um laço dentro do outro. Para cada um dos n valores de `a`, dá n voltas. São n × n = n² passos.

Agora veja o que cada um faz quando n cresce:

| n | 2n | n² |
| 10 | 20 | 100 |
| 1.000 | 2.000 | 1.000.000 |
| 200.000 | 400.000 | 40.000.000.000 |

Quando n fica 10 vezes maior, o primeiro trabalha 10 vezes mais, e o segundo, **100 vezes** mais. Essa é a diferença que importa.

## A notação O {#notacao-o}

Suponha que você contou com muito cuidado e achou $n^2 + 3n + 50$ passos. Com n = 10.000:

- n² vale 100.000.000;
- 3n vale 30.000;
- 50 é 50.

O primeiro termo é quase tudo. Para prever o comportamento com n grande, dá para ficar só com o termo que cresce mais rápido, e jogar fora o número que o multiplica. Escreve-se $O(n^2)$ e lê-se “ó de n ao quadrado”.

::: formula O grande {#o-grande}
$$
\begin{aligned}
f(n) &= O(g(n)) \\
\iff f(n) &\le c \cdot g(n) \text{ para } n \ge n_0
\end{aligned}
$$
representa: A partir de certo tamanho, o trabalho $f(n)$ nunca passa de um múltiplo fixo de $g(n)$. É um **teto** para o crescimento.
letras:
- $n$ | o tamanho da entrada: quantos números, quantas letras | número inteiro
- $f(n)$ | quantos passos o programa faz | passos
- $g(n)$ | a função simples que serve de teto, como $n$ ou $n^2$ | passos
- $c$ | uma constante qualquer, maior que zero, que não depende de $n$ | número
- $n_0$ | o tamanho a partir do qual a comparação vale | número inteiro
usar: Para comparar dois programas sem rodar, e para saber se um deles cabe no tempo.
condicoes: Vale para $n$ grande. Com $n$ pequeno, um $O(n^2)$ simples pode ser mais rápido que um $O(n)$ complicado.
reconhecer: “Qual é a complexidade deste trecho?”, “há uma solução mais eficiente?”, ou um limite grande no enunciado.
relacoes: O teto é para o **pior caso**, a menos que se diga outra coisa. Em provas aparecem também $\Omega$, que é um piso, e $\Theta$, quando teto e piso têm a mesma forma.
:::

Por que $n^2 + 3n + 50$ é $O(n^2)$, pela definição? Para $n \ge 1$, vale $3n \le 3n^2$ e $50 \le 50n^2$. Somando, $n^2 + 3n + 50 \le 54n^2$. Então $c = 54$ e $n_0 = 1$ servem. Não precisa achar a menor constante: basta existir uma.

## Como ler a complexidade no código {#ler-codigo}

### Trechos em sequência somam

Um laço de n voltas seguido de outro de n voltas faz 2n passos. É $O(n)$. Se um é $O(n)$ e o outro $O(n^2)$, o maior manda: $O(n^2)$.

### Laços um dentro do outro multiplicam

```python
for i in range(n):
    for j in range(m):
        conta()       # n × m vezes
```

E quando o laço de dentro começa em `i + 1`? A primeira volta faz n − 1, a segunda n − 2, até 0. É a [soma de 1 até n − 1](algoritmos/matematica#soma), que dá n(n − 1)/2. Metade de n², mas a metade é uma constante. Continua $O(n^2)$.

### Cortar pela metade dá logaritmo

```python
passos = 0
n = 1_000_000
while n > 1:
    n //= 2
    passos += 1
print(passos)
```

```saida
19
```

Um milhão virou 1 em 19 passos. A quantidade de vezes que dá para dividir n por 2 é o **logaritmo** de n na base 2. Ele cresce muito devagar: para um bilhão, são 29. Algoritmos $O(\log n)$ são os que jogam fora metade do problema a cada passo, como a busca binária.

### O custo escondido

Nem todo laço está escrito com `for`. Várias operações do Python percorrem a lista por dentro:

| Operação | Custo | Por quê |
| `lista[i]`, `len(lista)`, `append` | $O(1)$ | vai direto ao lugar |
| `x in lista` | $O(n)$ | olha um por um até achar |
| `sum`, `max`, `min`, `lista[a:b]` | $O(n)$ | passa por todos os itens envolvidos |
| `lista.insert(0, x)`, `lista.pop(0)` | $O(n)$ | empurra todos os outros |
| `sorted(lista)` | $O(n \log n)$ | veja [Ordenação](algoritmos/ordenacao) |
| `x in conjunto`, `d[chave]` | $O(1)$ em média | veja [Dicionário](algoritmos/dicionario) |

::: cuidado Um in dentro de um laço
```python
for x in a:
    if x in b:        # b é uma lista
        conta += 1
```

Parece um laço só, mas o `in` percorre `b` inteira a cada volta: é $O(n^2)$. Trocar por `b = set(b)`, antes do laço, faz cada pergunta custar $O(1)$, e o total cai para $O(n)$. Com 200.000 itens, é a diferença entre minutos e um piscar de olhos.
:::

## O tamanho da entrada diz qual solução procurar {#limites}

Todo enunciado de competição informa o maior n. Isso é uma pista. Um computador faz centenas de milhões de operações simples por segundo. O livro do Laaksonen resume assim, para um limite de 1 segundo:

| n até | Complexidade que costuma caber |
| 10 | $O(n!)$ |
| 20 | $O(2^n)$ |
| 500 | $O(n^3)$ |
| 5.000 | $O(n^2)$ |
| 1.000.000 | $O(n \log n)$ ou $O(n)$ |
| muito maior | $O(\log n)$ ou $O(1)$ |

Essa tabela é para C++. O Python é bem mais lento em laços: conte com umas 20 a 30 milhões de voltas simples por segundo. Para ter folga, com $O(n^2)$ em Python fique perto de n = 3.000. Já `sorted`, `sum` e `set` rodam por dentro em C e aguentam um milhão de itens sem sofrer.

::: confira
Qual é a complexidade de cada trecho?

1. `for i in range(n): print(i)` e depois `for i in range(n): print(-i)`
2. `for i in range(n): lista.insert(0, i)`
3. `for i in range(100): total += sum(lista)`, com uma lista de n itens
resposta:
1. $O(n)$. Dois laços em sequência somam, e 2n é $O(n)$.
2. $O(n^2)$. Cada `insert(0, …)` empurra todos os que já estão lá, então o custo de cada volta cresce.
3. $O(n)$. São sempre 100 voltas, e 100 é constante. Cada uma custa n.
:::

## Tempo não é tudo: memória {#memoria}

A mesma notação mede o espaço. Guardar uma lista de n itens usa $O(n)$ de memória. Guardar só o maior visto até agora usa $O(1)$. Muitas soluções rápidas trocam memória por tempo: o conjunto do exemplo acima gasta $O(n)$ de memória para poupar um laço inteiro. Em geral, vale a pena.

## Como reconhecer na questão {#reconhecer}

1. **Ache o maior n no enunciado** e veja na tabela qual complexidade cabe.
2. **Pense na solução mais óbvia** e conte: quantos laços, um dentro do outro? Há `in`, `sum` ou fatia dentro deles?
3. **Se não cabe, procure o trabalho repetido.** O que o laço de dentro recalcula ou procura de novo? Guarde em uma variável, em um conjunto, em um dicionário ou em uma lista ordenada.
4. **Em prova escrita,** diga o que é n, conte as voltas de cada laço, some ou multiplique, e só no fim simplifique.

## Exemplos resolvidos {#exemplos}

::: exemplo Achar a complexidade
Qual é a complexidade deste trecho, em função de n?

```python
total = 0
for i in range(n):
    j = n
    while j > 1:
        total += 1
        j //= 2
```

resolucao:
1. **O laço de fora** dá n voltas.
2. **O laço de dentro** começa com `j = n` e corta pela metade até chegar a 1. São cerca de $\log_2 n$ voltas.
3. **Ele depende do `i`?** Não: `j` sempre recomeça em n. Então cada volta de fora custa o mesmo.
4. **Um dentro do outro multiplica:** $n \cdot \log_2 n$. É $O(n \log n)$. A base do logaritmo não aparece, porque trocar de base só multiplica por uma constante.

Conferindo com n = 1.024, que é 2 multiplicado por si mesmo 10 vezes, o total deve ser 1.024 × 10:

```python
n, total = 1024, 0
for i in range(n):
    j = n
    while j > 1:
        total += 1
        j //= 2
print(total)
```

```saida
10240
```
:::

::: exemplo Tirar um laço
Dadas duas listas, `a` e `b`, com até 200.000 números cada, conte quantos números de `a` são maiores que **todos** os números de `b`. Este código está certo e não termina a tempo:

```python
conta = 0
for x in a:
    if all(x > y for y in b):
        conta += 1
```

resolucao:
1. **Contar:** para cada `x`, o `all` pode percorrer `b` inteira. São n × m passos, até 40 bilhões. Não cabe.
2. **O trabalho repetido:** a cada volta, o código compara `x` com os mesmos números de `b`.
3. **O que realmente importa de `b`?** Se `x` é maior que o maior de `b`, é maior que todos. Um número só resume a lista inteira.
4. **Calcular fora do laço:** `maior_b = max(b)`, uma vez, custa m. Depois, um laço de n.

```python
a = [5, 9, 12, 3, 20]
b = [7, 9, 1]
maior_b = max(b)
conta = 0
for x in a:
    if x > maior_b:
        conta += 1
print(conta)
```

```saida
2
```

O total caiu de $O(n \cdot m)$ para $O(n + m)$: de 40 bilhões para 400 mil passos.
:::

## Resumo {#resumo}

- Complexidade diz como o trabalho cresce quando a entrada cresce.
- Fique com o termo que cresce mais rápido, e jogue fora as constantes.
- Em sequência soma. Um dentro do outro multiplica. Cortar pela metade é $\log n$.
- `in` em lista, `sum` e fatias também são laços.
- O maior n do enunciado diz qual complexidade cabe.
- Para acelerar, ache o que está sendo refeito e guarde.

## Fontes {#fontes}

- Antti Laaksonen, *Competitive Programmer's Handbook*, capítulo 2, Time complexity: 2.1, 2.2 e 2.3. A tabela de tamanhos é da seção 2.3. [Livro](https://cses.fi/book/book.pdf)
- Cormen, Leiserson, Rivest e Stein, *Algoritmos: teoria e prática*, 3. ed., Campus, 2012, seção 2.2, sobre análise de algoritmos, e capítulo 3, sobre o crescimento de funções.
- Documentação do Python em português, complexidade de tempo das operações. [Ler](https://docs.python.org/pt-br/3/builtins/time-complexity.html)
- Allen Downey, *Pense em Python*, 2. ed., tradução de Sheila Gomes, apêndice B, Análise de algoritmos. [Ler](https://penseallen.github.io/PensePython2e/B-analise-algorit.html)
- MIT, 6.006 Introduction to Algorithms, 2020, aulas em vídeo e notas. [Curso](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/)
