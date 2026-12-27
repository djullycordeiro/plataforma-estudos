---
de: Algoritmos
assunto: Conjunto
resumo: Como saber na hora se algo já apareceu e como comparar grupos inteiros em uma linha.
conferida: 2026-12-26
---

## A pergunta que se repete {#problema}

Um evento recebe inscrições por e-mail. A cada nova inscrição, o sistema precisa responder: **este e-mail já está na lista?**

Com uma lista, `email in lista` compara um por um, do começo ao fim. Com 10 inscritos, ninguém percebe. Com 200.000, cada pergunta pode custar 200.000 comparações, e são 200.000 perguntas: 20 bilhões de comparações, mesmo contando que a lista vai crescendo aos poucos.

O problema é que a lista só sabe **onde** cada item está, e a pergunta não é essa. Um **conjunto** (`set`) guarda coisas de um jeito feito para uma pergunta só: “está aí ou não está?”.

```python
chegam = ["ana", "bia", "ana", "caio"]
inscritos = set()
for email in chegam:
    if email in inscritos:
        print("repetido:", email)
    inscritos.add(email)
print(len(inscritos))
```

```saida
repetido: ana
3
```

## As três regras {#regras}

Por dentro, um conjunto é um [dicionário](algoritmos/dicionario#por-dentro) que só tem as chaves. Daí saem as três regras dele:

- **Não repete.** Acrescentar o que já está lá não muda nada, e não dá erro.
- **Não tem ordem.** Não existe `conjunto[0]`, e a ordem ao imprimir pode mudar. Se a ordem importa, peça `sorted(conjunto)`, que devolve uma lista.
- **Só aceita o que não muda.** Números, textos e tuplas entram. Uma lista dá `TypeError`: troque `[2, 5]` por `(2, 5)`.

::: comando Conjunto {#set}
```python
c = set()        # vazio
c = {3, 5, 8}    # já com itens
c = set(lista)   # sem repetidos
c.add(9)
c.discard(3)
tem = 5 in c
```
representa: Guarda itens sem repetição e responde na hora se um item está lá.
letras:
- `set(lista)` | Copia os itens de uma lista, um texto ou qualquer sequência, sem os repetidos.
- `add(x)` | Põe x. Se ele já está, nada muda.
- `discard(x)` | Tira x. Se ele não está, nada muda. Já o `remove(x)` dá `KeyError` nesse caso.
- `x in c` | Verdadeiro se x está no conjunto.
usar: Quando só importa se algo **está ou não está**, ou quantos itens diferentes há.
condicoes: Perde a ordem e a quantidade de repetições. Se precisa delas, guarde também uma lista ou um dicionário.
reconhecer: Há um `if x in lista` dentro de um laço, e a lista é grande.
relacoes: Quando além de saber se está você precisa de uma informação sobre o item, use um [dicionário](algoritmos/dicionario).
:::

::: cuidado Chaves vazias não são um conjunto
`{}` cria um **dicionário** vazio. O conjunto vazio se escreve `set()`. Com itens dentro, `{3, 5}` é conjunto, e `{3: "a"}` é dicionário.
:::

## Comparar dois grupos {#operacoes}

Quem veio de manhã e também à tarde? Quem só veio de manhã? Com listas, são laços dentro de laços. Com conjuntos, cada pergunta é um sinal:

![Dois círculos que se cruzam. No da manhã estão ana e bia, no da tarde está davi, e na parte comum está caio.](circulos.svg "Manhã e tarde. O caio está nos dois.")

- `manha & tarde` é a **interseção**: quem está nos dois.
- `manha | tarde` é a **união**: quem está em pelo menos um, sem repetir.
- `manha - tarde` é a **diferença**: quem está no primeiro e não está no segundo. A ordem importa.
- `manha ^ tarde` é a **diferença simétrica**: quem está em um só.
- `{"ana"} <= manha` pergunta se o primeiro **está contido** no segundo.

```python
manha = {"ana", "bia", "caio"}
tarde = {"caio", "davi"}
print(sorted(manha | tarde))
print(sorted(manha - tarde))
print(sorted(tarde - manha))
print(sorted(manha ^ tarde))
print({"ana", "bia"} <= manha)
```

```saida
['ana', 'bia', 'caio', 'davi']
['ana', 'bia']
['davi']
['ana', 'bia', 'davi']
True
```

São as mesmas ideias de [UNION, INTERSECT e EXCEPT](sql/union) no SQL.

## Lista, conjunto ou dicionário? {#qual}

| O que você precisa | Use |
| A ordem dos itens, ou itens repetidos | lista |
| Só saber se está ou não está | conjunto |
| Uma informação sobre cada item | dicionário |
| A ordem **e** a pergunta rápida | lista e conjunto lado a lado |

A última linha é comum. Tirar os repetidos **mantendo a ordem de chegada** é um bom exemplo: a lista guarda a ordem, e o conjunto responde se já apareceu.

```python
def sem_repetir(lista):
    vistos = set()
    saida = []
    for x in lista:
        if x not in vistos:
            vistos.add(x)
            saida.append(x)
    return saida

print(sem_repetir([7, 3, 7, 1, 3, 9]))
```

```saida
[7, 3, 1, 9]
```

## Quanto custa {#custo}

| Operação | Custo |
| `x in c`, `add`, `discard` | $O(1)$ em média |
| `set(lista)` | $O(n)$: passa por todos uma vez |
| `a & b` | em média, o tamanho do **menor** dos dois |
| união | a soma dos dois tamanhos |
| `sorted(c)` | $O(n \log n)$ |

Montar o conjunto custa uma passada. Por isso ele compensa quando há **várias** perguntas. E precisa ser montado **fora** do laço:

```python
a = [4, 8, 15]
b = [8, 15, 16, 23]
em_b = set(b)          # uma vez só
total = 0
for x in a:
    if x in em_b:
        total += 1
print(total)
```

```saida
2
```

Se você escrevesse `if x in set(b)` dentro do `for`, o conjunto seria refeito a cada volta, e o custo voltaria a ser $O(n^2)$, com o código parecendo certo.

## Já passei por aqui? {#visitados}

O uso mais importante em algoritmos é este: **anotar os lugares por onde já se passou**, para não andar em círculos. Um programa que explora caminhos, como em um labirinto, precisa saber se já esteve em uma casa. A pergunta é feita milhares de vezes, e a posição `(linha, coluna)` é uma tupla, que pode entrar no conjunto. Você vai rever isso na [BFS](algoritmos/bfs) e na [DFS](algoritmos/dfs).

::: confira
`len(set(lista)) == len(lista)` responde a que pergunta sobre a lista?
resposta:
Se todos os itens são **diferentes**. O conjunto joga fora os repetidos. Se os tamanhos são iguais, nada foi jogado fora. Se o do conjunto é menor, havia pelo menos um repetido.
:::

## Como reconhecer na questão {#reconhecer}

- **“Já apareceu?”, “há repetidos?”, “quantos diferentes?”:** conjunto.
- **“Em comum”, “só no primeiro”, “falta em”:** operações entre conjuntos.
- **“Até repetir”, “entra em ciclo”:** guarde o que já viu.
- **Um `in` em uma lista grande, dentro de um laço:** troque a lista por um conjunto, antes do laço.
- **“Quantas vezes cada um apareceu?”** não é conjunto, porque ele esquece as repetições. É [contar com dicionário](algoritmos/dicionario#contar).

## Exemplos resolvidos {#exemplos}

::: exemplo Vai chegar a 1 ou andar em círculos?
Pegue um número e troque-o pela soma dos quadrados dos algarismos dele. Repita. O 19 vira 1 + 81 = 82, depois 64 + 4 = 68, depois 36 + 64 = 100, depois 1. Outros números nunca chegam a 1. Diga se um número chega.

resolucao:
1. **O perigo:** se não chega a 1, o laço não termina nunca. É preciso saber a hora de desistir.
2. **A observação:** cada número tem sempre o **mesmo** sucessor. Se um número aparece pela segunda vez, tudo o que vem depois também vai se repetir. É um círculo.
3. **Então** guarde os que já apareceram e pare ao encontrar um deles.
4. **Sempre para?** Com até três algarismos, o próximo é no máximo 81 + 81 + 81 = 243. Os números ficam presos em uma faixa pequena, e em algum momento um se repete.

```python
def proximo(n):
    return sum(int(d) ** 2
               for d in str(n))

def chega_a_um(n):
    vistos = set()
    while n != 1 and n not in vistos:
        vistos.add(n)
        n = proximo(n)
    return n == 1

print(chega_a_um(19), chega_a_um(4))
```

```saida
True False
```
:::

::: exemplo A maior escada
Em uma lista fora de ordem, ache o tamanho da maior sequência de números que se seguem de 1 em 1. Em `[10, 4, 20, 1, 3, 2, 11]`, é 4: os números 1, 2, 3 e 4. Eles não precisam estar juntos na lista.

resolucao:
1. **Ordenando,** fica fácil, com custo $O(n \log n)$. Dá para fazer sem ordenar?
2. **Com um conjunto,** “existe o 5?” custa um passo. Então, a partir de um número, dá para subir a escada perguntando pelo próximo.
3. **O desperdício:** começar do 1 conta 1, 2, 3, 4. Começar do 2 conta 2, 3, 4 de novo. Só vale a pena começar do **primeiro degrau**.
4. **Como saber que x é o primeiro degrau?** Quando x − 1 não está no conjunto.

```python
def maior_escada(numeros):
    c = set(numeros)
    melhor = 0
    for x in c:
        if x - 1 in c:
            continue
        fim = x
        while fim + 1 in c:
            fim += 1
        melhor = max(melhor, fim - x + 1)
    return melhor

lista = [10, 4, 20, 1, 3, 2, 11]
print(maior_escada(lista))
```

```saida
4
```

Há um laço dentro do outro, e mesmo assim é $O(n)$ em média: cada número pertence a uma escada só, e cada escada é subida uma vez só.
:::

## Resumo {#resumo}

- Conjunto guarda itens sem repetir e responde `x in c` em $O(1)$, em média.
- Não tem ordem nem posição. Para mostrar em ordem, `sorted(c)`.
- Vazio é `set()`. `{}` é dicionário.
- `&` em comum, `|` todos, `-` só no primeiro, `^` em um só.
- Monte o conjunto uma vez, antes do laço.
- Para não andar em círculos, anote o que já viu.

## Fontes {#fontes}

- Documentação do Python em português, tutorial, seção 5.4, Conjuntos. [Ler](https://docs.python.org/pt-br/3/tutorial/datastructures.html#sets)
- Documentação do Python em português, tipos `set` e `frozenset`, com todas as operações. [Ler](https://docs.python.org/pt-br/3/library/stdtypes.html#set-types-set-frozenset)
- Documentação do Python em português, complexidade de tempo das operações, parte dos conjuntos. [Ler](https://docs.python.org/pt-br/3/builtins/time-complexity.html#set-frozenset)
- Antti Laaksonen, *Competitive Programmer's Handbook*, seções 4.2, Set structures, página 37, e 4.6, Comparison to sorting, página 44. [Livro](https://cses.fi/book/book.pdf)
- MIT 6.006, primavera de 2020, aula 4, Hashing. [Notas de aula](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)
