---
de: AED
assunto: Árvores
resumo: Como guardar dados em galhos, achar qualquer um com poucas perguntas e não deixar a árvore entortar.
conferida: 2026-12-26
---

## Adivinhe o número {#problema}

Alguém pensou em um número de 1 a 100. Você chuta, e a pessoa responde “é maior” ou “é menor”. Um bom primeiro chute é 50: qualquer resposta elimina metade.

Agora desenhe todos os chutes possíveis. No alto, o 50. Se for menor, o próximo é 25. Se for maior, 75. De cada um saem mais dois. O desenho abre em galhos, de cima para baixo. É uma **árvore**, e ela guarda a estratégia inteira.

Uma **árvore de busca** faz isso com dados: cada item guardado é um chute, e a comparação diz para que lado ir.

## As palavras {#palavras}

![Uma árvore com o 40 no alto. À esquerda, o 20, com filhos 10 e 30, e o 25 embaixo do 30. À direita, o 60, com filhos 50 e 70](arvore.svg "A árvore desta aula. O 40 é a raiz, e a altura é 3.")

| Palavra | O que é | No desenho |
|---|---|---|
| **raiz** | o nó do alto, sem pai | 40 |
| **filho** | um nó logo abaixo de outro | 10 e 30 são filhos de 20 |
| **folha** | um nó sem filhos | 10, 25, 50, 70 |
| **ramo** | um nó e tudo o que está abaixo | o ramo do 20 tem 10, 20, 25 e 30 |
| **altura** | quantas ligações tem o caminho mais longo até uma folha | 3: 40, 20, 30, 25 |

Na árvore **binária**, cada nó tem no máximo dois filhos, e importa qual é o da esquerda e qual é o da direita.

Aqui, uma árvore com um nó só tem altura 0. Alguns livros contam nós em vez de ligações, e o resultado dá 1 a mais. Na prova, escreva qual você está usando.

Repare que cada ramo também é uma árvore. Por isso quase tudo aqui se resolve com [recursão](aed/recursao): faça no ramo da esquerda, faça no da direita e junte.

## Árvore binária de busca {#busca}

::: conceito Árvore binária de busca {#abb}
```python
class No:
    def __init__(self, chave):
        self.chave = chave
        self.esq = None
        self.dir = None

def buscar(no, x):
    if no is None or no.chave == x:
        return no
    if x < no.chave:
        return buscar(no.esq, x)
    return buscar(no.dir, x)
```
representa: Uma árvore em que cada nó separa os outros: menores à esquerda, maiores à direita. A sigla é ABB, ou BST em inglês.
letras:
- `chave` | o que se compara: número, texto, data
- `esq` | o ramo com **todas** as chaves menores
- `dir` | o ramo com **todas** as chaves maiores
usar: Para procurar, inserir e tirar rápido **e** manter tudo em ordem.
condicoes: A regra vale em todos os nós. Decida o que fazer com repetidos: aqui, eles não entram de novo.
reconhecer: “Árvore binária de busca”, “menor à esquerda, maior à direita”.
relacoes: É a [busca binária](algoritmos/busca-binaria) com setas em vez de posições. A diferença é que inserir não empurra ninguém.
:::

::: cuidado A regra vale para o ramo inteiro
Não basta olhar pai e filho. Imagine um 45 como filho direito do 30. Ele é maior que o 30 e que o 20, como deveria. Mas está no ramo esquerdo do 40, onde só cabem menores que 40. Quem procurasse o 45 desceria para a direita do 40 e não acharia.
:::

## Inserir {#inserir}

Faça de conta que está procurando a chave. Onde a busca cair no vazio é o lugar dela. O novo nó entra sempre como **folha**.

```python
class No:
    def __init__(self, chave):
        self.chave = chave
        self.esq = None
        self.dir = None

def inserir(no, x):
    if no is None:
        return No(x)
    if x < no.chave:
        no.esq = inserir(no.esq, x)
    elif x > no.chave:
        no.dir = inserir(no.dir, x)
    return no

raiz = None
for x in [40, 20, 60, 10, 30, 50, 70, 25]:
    raiz = inserir(raiz, x)
print(raiz.esq.dir.esq.chave)
```
```saida
25
```

Por que `no.esq = inserir(no.esq, x)`? Porque a função devolve a raiz do ramo. Se o ramo estava vazio, ela devolve o nó novo, e é essa linha que o **liga** ao pai. Nos outros casos, ela religa o que já estava ligado, e nada muda.

O 25 desceu assim: menor que 40, esquerda. Maior que 20, direita. Menor que 30, esquerda. Vazio: é ali.

## Percorrer {#percursos}

Percorrer é visitar todos os nós, uma vez cada. A diferença entre os percursos é **quando** se visita a raiz de cada ramo:

| Percurso | Ordem | Na árvore da aula |
|---|---|---|
| **pré-ordem** | raiz, esquerda, direita | 40 20 10 30 25 60 50 70 |
| **em ordem** | esquerda, raiz, direita | 10 20 25 30 40 50 60 70 |
| **pós-ordem** | esquerda, direita, raiz | 10 25 30 20 50 70 60 40 |
| **por nível** | andar por andar | 40 20 60 10 30 50 70 25 |

```python
def em_ordem(no):
    if no is None:
        return []
    return (em_ordem(no.esq)
            + [no.chave]
            + em_ordem(no.dir))
```

Para as outras duas, mude só o lugar de `[no.chave]`. Já o percurso por nível usa uma [fila](aed/pilha-fila#fila): tire um nó, visite e ponha os filhos no fim.

**Em uma árvore de busca, o percurso em ordem sai do menor para o maior.** É o teste mais rápido para conferir se você montou a árvore certa. A pré-ordem serve para copiar a árvore, e a pós-ordem, para somar ou apagar de baixo para cima.

## A altura é o custo {#altura}

Buscar e inserir descem um andar por comparação. O custo é $O(h)$, em que $h$ é a altura.

```python
def altura(no):
    if no is None:
        return -1
    return 1 + max(altura(no.esq),
                   altura(no.dir))
```

O $-1$ do vazio é o que faz uma folha ter altura 0. E quanto vale $h$ para $n$ nós?

::: formula Quantos nós cabem {#cheia}
$$ n_{\max} = 2^{h + 1} - 1 $$
representa: O número de nós de uma árvore binária cheia, com todos os andares completos.
letras:
- $n_{\max}$ | o máximo de nós
- $h$ | a altura, contada em ligações
usar: Para achar a **menor** altura possível: é o menor $h$ em que $n$ cabe, perto de $\log_2 n$.
condicoes: Árvore binária, com altura 0 para um nó só.
reconhecer: “Qual é a altura mínima de uma árvore com $n$ nós?”.
relacoes: Os andares têm 1, 2, 4, …, $2^h$ nós. Essa soma é um a menos que a próxima potência.
:::

Com altura 19 cabem 1.048.575 nós. Então um milhão de chaves pode ser vasculhado com no máximo 20 comparações.

O problema está no outro extremo. Insira 1, 2, 3, 4, 5, 6, 7, nesta ordem. Cada um é maior que todos, e vai sempre para a direita:

![À esquerda, uma fileira inclinada de 1 a 7, sempre para a direita. À direita, uma árvore equilibrada com o 4 no alto](torta.svg "As mesmas regras, em ordens de chegada diferentes.")

A árvore vira uma lista encadeada, com $h = n - 1$. Tudo passa a custar $O(n)$.

| Situação | Altura | Busca |
|---|---|---|
| equilibrada | perto de $\log_2 n$ | $O(\log n)$ |
| chaves em ordem sorteada | poucas vezes $\log_2 n$ | $O(\log n)$ em média |
| chaves já em ordem | $n - 1$ | $O(n)$ |

## Remover {#remover}

São três casos:

1. **Folha.** Tire. No lugar dela fica `None`.
2. **Um filho.** O filho sobe para o lugar do pai.
3. **Dois filhos.** Troque a chave pela **próxima em ordem**, que é a menor do ramo da direita. Depois tire essa menor de lá, o que cai em um dos casos 1 ou 2.

Por que a menor da direita? Ela é maior que todos os da esquerda, e menor que todos os outros da direita. Só ela, ou a maior da esquerda, pode ocupar aquele lugar sem quebrar a regra.

```python
def remover(no, x):
    if no is None:
        return None
    if x < no.chave:
        no.esq = remover(no.esq, x)
    elif x > no.chave:
        no.dir = remover(no.dir, x)
    elif no.esq is None:
        return no.dir
    elif no.dir is None:
        return no.esq
    else:
        menor = no.dir
        while menor.esq is not None:
            menor = menor.esq
        x = menor.chave
        no.chave = x
        no.dir = remover(no.dir, x)
    return no
```

Os dois `elif` do meio resolvem os casos 1 e 2 juntos: na folha, os dois lados são `None`, e a função devolve `None`.

## Não deixar entortar {#equilibrio}

A **árvore AVL** se conserta sozinha. Em cada nó, a altura do ramo esquerdo e a do direito podem diferir em **no máximo 1**. Se uma inserção quebra isso, uma **rotação** resolve:

![Antes, 30 no alto com 20 à esquerda e 10 embaixo do 20. Depois da rotação, 20 no alto com 10 e 30 como filhos](rotacao.svg "Rotação para a direita: o 20 sobe e o 30 desce. A ordem 10, 20, 30 não muda.")

| O nó torto tem o peso | O que fazer |
|---|---|
| à esquerda da esquerda | uma rotação para a direita |
| à direita da direita | uma rotação para a esquerda |
| à direita da esquerda | duas: primeiro o filho para a esquerda, depois o nó para a direita |
| à esquerda da direita | duas: primeiro o filho para a direita, depois o nó para a esquerda |

Uma rotação muda poucas setas, e custa $O(1)$. Com a altura controlada, buscar, inserir e remover são $O(\log n)$ **sempre**. A árvore **rubro-negra** faz o mesmo com outra regra, e está nas bibliotecas de várias linguagens.

## Árvore, hash ou lista em ordem? {#comparar}

| Operação | Árvore equilibrada | Tabela hash |
|---|---|---|
| buscar, inserir, tirar | $O(\log n)$ | $O(1)$ em média |
| o menor, o maior | $O(\log n)$ | $O(n)$ |
| todos entre $a$ e $b$, em ordem | rápido: desce e percorre | $O(n)$, e ainda ordena |

A lista em ordem busca em $O(\log n)$, mas insere em $O(n)$. A árvore ganha quando os dados **mudam** e a **ordem** importa. Se só importa achar, use a [tabela hash](aed/hash).

::: confira
O percurso em ordem de uma árvore deu `3 8 5 12`. Ela pode ser uma árvore de busca?
resposta:
**Não.** Em uma árvore de busca, esse percurso sai sempre em ordem crescente. Como o 5 veio depois do 8, há uma chave do lado errado.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “insira nesta ordem e mostre a árvore” | desça uma chave de cada vez, e confira com o percurso [em ordem](#percursos) |
| “pré, pós ou em ordem” | o nome diz quando a raiz é visitada |
| “altura” | diga se conta ligações ou nós |
| “remova o nó” | conte os filhos: são [três casos](#remover) |
| “melhor e pior caso da busca” | equilibrada, $\log n$. Em fila, $n$ |
| “AVL”, “fator de equilíbrio” | altura da esquerda menos a da direita: tem que ser −1, 0 ou 1 |
| “é uma árvore de busca?” | percurso em ordem tem que ser crescente |

## Exemplos resolvidos {#exemplos}

::: exemplo Uma árvore de palavras
Insira manga, figo, uva, caju, kiwi e pera, em ordem alfabética de comparação. Dê a altura, a pré-ordem e o percurso em ordem. O que acontece ao inserir abacate?
resolucao:
1. **manga** é a raiz. **figo** vem antes no alfabeto: esquerda. **uva** vem depois: direita.
2. **caju** vem antes de manga e antes de figo: esquerda do figo.
3. **kiwi** vem antes de manga e depois de figo: direita do figo.
4. **pera** vem depois de manga e antes de uva: esquerda da uva.

**Altura:** 2, no caminho manga, figo, caju. **Pré-ordem:** manga, figo, caju, kiwi, uva, pera. **Em ordem:** caju, figo, kiwi, manga, pera, uva. Saiu em ordem alfabética, então a árvore está certa.

**O abacate** vem antes de manga, de figo e de caju: vira filho esquerdo do caju, e a altura sobe para 3.
:::

::: exemplo Da pré-ordem para a árvore
A pré-ordem de uma árvore de busca é `7 3 1 5 4 9 8`. Desenhe a árvore e dê a pós-ordem.
resolucao:
1. **A primeira chave é a raiz:** 7.
2. **As seguintes menores que 7** formam o ramo esquerdo: `3 1 5 4`. As outras, o direito: `9 8`.
3. **Repita em cada ramo.** Em `3 1 5 4`, a raiz é 3, com 1 à esquerda e `5 4` à direita. Em `5 4`, a raiz é 5, com 4 à esquerda. Em `9 8`, a raiz é 9, com 8 à esquerda.
4. **Pós-ordem:** ramo esquerdo `1 4 5 3`, ramo direito `8 9`, raiz 7. Fica `1 4 5 3 8 9 7`.

**Confira:** em ordem, sai 1 3 4 5 7 8 9. Outro jeito de resolver é inserir as chaves na ordem da pré-ordem: a árvore é a mesma.
:::

::: exemplo Esta árvore é mesmo de busca?
Escreva uma função que confere a regra em todos os nós. Por que comparar só pai e filho não basta?
resolucao:
**A ideia.** Cada ramo tem um **intervalo** permitido. Na raiz, vale qualquer chave. Ao descer para a esquerda, o teto passa a ser a chave do pai. Ao descer para a direita, o piso passa a ser ela.

```python
class No:
    def __init__(self, chave, esq, dir):
        self.chave = chave
        self.esq = esq
        self.dir = dir

MENOS, MAIS = float("-inf"), float("inf")

def valida(no, piso=MENOS, teto=MAIS):
    if no is None:
        return True
    if not piso < no.chave < teto:
        return False
    c = no.chave
    return (valida(no.esq, piso, c)
            and valida(no.dir, c, teto))

def folha(chave):
    return No(chave, None, None)

for x in (30, 45):
    vinte = No(20, folha(10), folha(x))
    raiz = No(40, vinte, folha(60))
    print(x, valida(raiz))
```
```saida
30 True
45 False
```

O infinito quer dizer “sem limite deste lado”. Na segunda árvore, o 45 é maior que o pai, 20, e passaria no teste simples. Mas ele está à esquerda do 40, e o teto dali é 40. A função visita cada nó uma vez: $O(n)$.
:::

::: exemplo Uma AVL passo a passo
Insira 30, 20, 10, 25 e 27 em uma árvore AVL.
resolucao:
1. **30, 20, 10.** Ficam em fila para a esquerda. No 30, a esquerda tem altura 1 e a direita, −1: diferença 2. O peso está à esquerda da esquerda, então uma rotação para a direita: o 20 vira raiz, com 10 e 30.
2. **25.** Maior que 20, menor que 30: filho esquerdo do 30. Nenhum nó passa de 1.
3. **27.** Maior que 20, menor que 30, maior que 25: filho direito do 25. No 30, a esquerda tem altura 1 e a direita, −1: diferença 2.
4. **O peso** está à **direita** da esquerda, então são duas rotações. Primeiro o 25 gira para a esquerda, e o 27 sobe. Depois o 30 gira para a direita, e o 27 sobe de novo.
5. **Resultado:** raiz 20. À esquerda, 10. À direita, 27, com 25 e 30.

**Confira:** em ordem, 10 20 25 27 30. A altura é 2. Na árvore comum, com as mesmas chaves, seria 3.
:::

::: exemplo Três remoções
Da árvore da aula, tire o 10, depois o 30 e depois o 40.
resolucao:
1. **O 10 é folha.** Sai, e o lado esquerdo do 20 fica vazio.
2. **O 30 tem um filho**, o 25. O 25 sobe e vira filho direito do 20.
3. **O 40 tem dois filhos.** A menor chave do ramo direito é 50. Ela vai para a raiz, e o antigo 50, que era folha, é tirado.
4. **Resultado:** raiz 50. À esquerda, 20, com 25 à direita. À direita, 60, com 70 à direita.

**Confira:** em ordem, 20 25 50 60 70. São os oito de antes, menos os três que saíram.
:::

## Resumo {#resumo}

- Na árvore de busca, o ramo esquerdo inteiro é menor, e o direito inteiro, maior.
- Inserir é procurar até cair no vazio. Remover tem três casos: nenhum, um ou dois filhos.
- Em ordem: esquerda, raiz, direita. Em uma árvore de busca, sai crescente.
- O custo é a altura: perto de $\log_2 n$ se equilibrada, até $n - 1$ se as chaves chegam em ordem.
- A AVL mantém a diferença entre os lados em no máximo 1, com rotações.
- Só achar: hash. Achar e manter a ordem: árvore.

## Fontes {#fontes}

- Cormen, Leiserson, Rivest e Stein, *Algoritmos: teoria e prática*, 3. ed., Campus, 2012, seções 12.1 a 12.3 (árvores de busca, percursos, inserção e remoção) e 13.2 (rotações).
- Sedgewick e Wayne, *Algorithms*, 4. ed., Addison-Wesley, 2011, [seção 3.2](https://algs4.cs.princeton.edu/32bst/), com a remoção pelo menor da direita e o custo médio.
- Morin, *Open Data Structures*, edição em Python, seções [6.1](https://opendatastructures.org/ods-python/6_1_BinaryTree_Basic_Binary.html) (árvores e percursos) e [6.2](https://opendatastructures.org/ods-python/6_2_BinarySearchTree_Unbala.html) (árvore de busca).
- MIT 6.006, primavera de 2020, aulas 6 e 7, Binary Trees, com a AVL na segunda. [Notas de aula](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)
