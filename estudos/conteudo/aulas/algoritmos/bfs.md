---
de: Algoritmos
assunto: BFS
resumo: Como achar o menor número de passos entre dois pontos espalhando a busca em ondas.
conferida: 2026-12-26
---

## Como um boato se espalha {#problema}

Você conta uma novidade. Na primeira hora, ela chega aos seus amigos. Na segunda, aos amigos deles. Na terceira, aos amigos dos amigos dos amigos. Quem soube na hora 3 está a **exatamente 3 passos** de você: se estivesse mais perto, teria sabido antes.

A **BFS** faz isso em um [grafo](algoritmos/representar). A sigla vem de *breadth-first search*, busca em largura. Ela sai de um ponto e se espalha em ondas: primeiro todos os que estão a 1 passo, depois todos os que estão a 2, e assim por diante. No fim, você sabe a menor distância do começo até cada ponto.

![Um grafo de sete pontos em quatro colunas. O 1 está na onda 0, o 2 e o 3 na onda 1, o 4 e o 5 na onda 2, o 6 e o 7 na onda 3.](ondas.svg "Saindo do 1. Cada coluna é uma onda, e o número embaixo é a quantidade de passos.")

## A fila faz as ondas sozinha {#fila}

Como garantir que ninguém da onda 2 seja visitado antes de alguém da onda 1? Não é preciso controlar as ondas. Basta uma regra: **quem foi descoberto primeiro é atendido primeiro**. É uma [fila](algoritmos/pilha-e-fila#fila).

Acompanhe no grafo da figura. As ligações são 1–2, 1–3, 2–4, 3–4, 3–5, 4–6, 5–6 e 5–7.

| Sai da fila | Descobre | Distância | Fila depois |
| 1 | 2 e 3 | 1 | 2, 3 |
| 2 | 4 | 2 | 3, 4 |
| 3 | 5 | 2 | 4, 5 |
| 4 | 6 | 3 | 5, 6 |
| 5 | 7 | 3 | 6, 7 |
| 6 | ninguém | – | 7 |
| 7 | ninguém | – | vazia |

O 3 também é vizinho do 4, mas o 4 já tinha sido descoberto pelo 2, e não entra de novo. Quem é descoberto recebe a distância de quem o descobriu, mais 1.

## O código {#codigo}

::: comando BFS {#busca}
```python
from collections import deque

def distancias(vizinhos, inicio):
    dist = {inicio: 0}
    fila = deque([inicio])
    while fila:
        v = fila.popleft()
        for w in vizinhos[v]:
            if w not in dist:
                dist[w] = dist[v] + 1
                fila.append(w)
    return dist
```
representa: Devolve, para cada vértice que dá para alcançar, o menor número de arestas desde o início.
letras:
- `dist` | A distância de cada vértice já descoberto. Serve também para saber quem já foi visto.
- `fila` | Os descobertos que ainda não mostraram os seus vizinhos.
- `popleft()` | Atende quem está esperando há mais tempo. É o que mantém as ondas em ordem.
- `if w not in dist` | Só conta a **primeira** vez. Ela já é pelo caminho mais curto.
usar: Para o menor número de passos, trocas, ligações ou movimentos entre dois pontos.
condicoes: Cada passo precisa ter o **mesmo custo**. Se as estradas têm comprimentos diferentes, a resposta sai errada.
reconhecer: “Menor número de…”, em um mapa, um labirinto ou uma sequência de transformações.
relacoes: Se a pergunta é só “dá para chegar?”, a [DFS](algoritmos/dfs) também resolve.
:::

Quem não aparece em `dist` no fim não pode ser alcançado. `dist.get(b, -1)` devolve −1 nesse caso.

## Por que a primeira chegada é a mais curta {#por-que}

A fila está sempre em ordem de distância: primeiro os de distância d, depois os de d + 1, e nada além disso. Quando um vértice de distância d é atendido, ele põe no fim vizinhos de distância d + 1. Quem tem distância d + 2 só entra quando os de d + 1 começam a sair, e aí todos os de d já saíram.

Então, quando um vértice é descoberto, todos os caminhos mais curtos que aquele já foram explorados. Se houvesse um atalho, ele teria sido descoberto antes.

**O custo.** Cada vértice entra na fila uma vez, e cada aresta é olhada uma vez em cada ponta. O total é $O(n + m)$: vértices mais arestas.

::: cuidado Marque quando entra, e não quando sai
A distância é anotada no momento em que o vértice **entra** na fila. Se você marcar só quando ele sai, o mesmo vértice pode entrar várias vezes, uma para cada vizinho que o encontra antes. A resposta até sai certa, mas a fila pode ficar enorme e o tempo estoura.
:::

## Por onde passou {#caminho}

A distância diz quantos passos, mas não diz **quais**. Para saber, anote também **quem descobriu** cada vértice. No exemplo:

| Vértice | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| Veio de | – | 1 | 1 | 2 | 3 | 4 | 5 |

Agora ande de trás para a frente. Para chegar ao 7: ele veio do 5, que veio do 3, que veio do 1. O caminho é 7, 5, 3, 1, ao contrário. Invertendo, 1, 3, 5, 7.

Por que de trás para a frente? Porque, saindo do 1, você não sabe qual vizinho leva ao 7. Mas cada vértice tem **um só** descobridor, então a volta não tem dúvida nenhuma.

## Nem todo grafo é um mapa {#estados}

O vértice pode ser qualquer **situação**, e a aresta, qualquer **movimento** que leva de uma situação a outra: a posição das peças em um quebra-cabeça, quanta água há em cada jarra, um número em uma calculadora. A pergunta “qual é o menor número de movimentos?” é uma BFS nas situações.

Nesses casos, ninguém dá a lista de vizinhos. Você escreve uma função que, a partir de uma situação, calcula as próximas. O primeiro exemplo faz isso.

::: confira
O que acontece se você trocar `popleft()` por `pop()` na BFS?
resposta:
A fila vira uma pilha: quem foi descoberto por último é atendido primeiro. A busca ainda visita todos os que dá para alcançar, mas mergulha por um caminho antes de olhar os vizinhos próximos. As distâncias anotadas podem sair maiores que as verdadeiras. Você teria escrito uma DFS.
:::

## Como reconhecer na questão {#reconhecer}

- **“O menor número de passos, trocas, conexões”:** BFS.
- **Labirinto ou tabuleiro,** andando de casa em casa: BFS com posições `(linha, coluna)`.
- **“Transforme A em B com o menor número de operações”:** BFS nas situações.
- **“O mais próximo de qualquer um destes”:** BFS que começa em vários pontos ao mesmo tempo.
- **As estradas têm quilômetros:** não é BFS. O algoritmo de Dijkstra troca a fila por um [heap](algoritmos/heap), que atende sempre o mais perto.

## Exemplos resolvidos {#exemplos}

::: exemplo A calculadora de dois botões
Uma calculadora mostra 2 e só tem dois botões: **dobrar** e **somar 3**. Qual é o menor número de toques para chegar a 19? E de 3 para 7?

resolucao:
1. **Vértices:** os números que podem aparecer. **Arestas:** os toques.
2. **Cada toque custa 1.** Então o menor número de toques é uma BFS.
3. **Os vizinhos são calculados:** de n se vai para 2n e para n + 3.
4. **Um limite:** os dois botões só aumentam o número. Passou do alvo, não volta mais, então pode ser descartado. Sem isso, a busca nunca terminaria.

```python
from collections import deque

def botoes(n, alvo):
    return [x for x in (n * 2, n + 3)
            if x <= alvo]

def toques(inicio, alvo):
    dist = {inicio: 0}
    fila = deque([inicio])
    while fila:
        n = fila.popleft()
        for novo in botoes(n, alvo):
            if novo not in dist:
                dist[novo] = dist[n] + 1
                fila.append(novo)
    return dist.get(alvo, -1)

print(toques(2, 19), toques(3, 7))
```

```saida
4 -1
```

Um caminho possível: 2, 5, 8, 16, 19. Do 3, os dois botões dão 6, e do 6 só se vai para 9 e 12. O 7 é impossível.
:::

::: exemplo A que distância fica o hospital mais próximo
Há sete cidades, estradas entre elas e hospitais nas cidades 1 e 6. Diga, para **cada** cidade, a quantas estradas ela está do hospital mais próximo.

resolucao:
1. **O jeito caro:** uma BFS para cada hospital e, em cada cidade, ficar com a menor. Com 1.000 hospitais, são 1.000 buscas.
2. **A ideia:** começar a onda em **todos os hospitais ao mesmo tempo**. Todos entram na fila com distância 0.
3. **Por que funciona:** as ondas crescem juntas. A primeira que chega a uma cidade vem do hospital mais próximo dela.

```python
from collections import deque

def ate_hospital(vizinhos, hospitais):
    dist = {h: 0 for h in hospitais}
    fila = deque(hospitais)
    while fila:
        v = fila.popleft()
        for w in vizinhos[v]:
            if w not in dist:
                dist[w] = dist[v] + 1
                fila.append(w)
    return dist

estradas = [(1, 2), (2, 3), (3, 4),
            (4, 5), (5, 6), (2, 7)]
vizinhos = [[] for _ in range(8)]
for a, b in estradas:
    vizinhos[a].append(b)
    vizinhos[b].append(a)

dist = ate_hospital(vizinhos, [1, 6])
for cidade in range(1, 8):
    print(cidade, dist[cidade])
```

```saida
1 0
2 1
3 2
4 2
5 1
6 0
7 2
```

A única mudança em relação à BFS comum são as duas primeiras linhas da função. O custo continua $O(n + m)$, seja qual for a quantidade de hospitais.
:::

## Resumo {#resumo}

- BFS visita em ondas e dá o **menor número de passos** a partir do início.
- A fila mantém a ordem: quem foi descoberto antes é atendido antes.
- Marque o vértice quando ele **entra** na fila.
- Para o caminho, guarde quem descobriu cada um, volte do fim ao começo e inverta.
- Vértices podem ser situações, e os vizinhos podem ser calculados.
- Custa $O(n + m)$, e só vale quando todos os passos custam o mesmo.

## Fontes {#fontes}

- Antti Laaksonen, *Competitive Programmer's Handbook*, seção 12.2, Breadth-first search, página 119. [Livro](https://cses.fi/book/book.pdf)
- cp-algorithms, *Breadth-first search*, com as aplicações. [Ler](https://cp-algorithms.com/graph/breadth-first-search.html)
- MIT 6.006, primavera de 2020, aula 9, Breadth-First Search. [Notas de aula](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)
