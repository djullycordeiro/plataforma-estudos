---
de: AED
assunto: Grafos
resumo: Como guardar quem está ligado a quem, percorrer tudo sem se perder e descobrir partes separadas e ciclos.
conferida: 2026-12-26
---

## Quem tem o contato de quem? {#problema}

Uma turma nova quer passar um recado, mas ainda não existe um grupo com todos. Ana tem o contato do Beto e da Cris. O Beto tem o da Duda. O recado chega em todo mundo? Por quantas mãos ele passa?

Para responder, não importa onde cada pessoa mora nem o que ela faz. Só importa **quem está ligado a quem**. Um **grafo** é isso: um conjunto de coisas e um conjunto de ligações.

Listas têm um próximo, e árvores, um pai. No grafo, qualquer coisa pode se ligar a qualquer outra, inclusive em roda. É o que traz a dificuldade nova desta aula: não andar em círculos para sempre.

## As palavras {#palavras}

![Um grafo com sete pontos. A liga em B e C, B e C ligam em D, D liga em E. Separados, F e G se ligam](grafo.svg "O grafo desta aula. A posição dos pontos no papel não quer dizer nada.")

| Palavra | O que é | No desenho |
|---|---|---|
| **vértice** | cada coisa | 7: de A até G |
| **aresta** | uma ligação entre dois | 6 |
| **vizinhos** | quem está ligado direto | os de D são B, C e E |
| **grau** | quantas arestas saem do vértice | o de D é 3 |
| **caminho** | uma sequência de arestas | A, B, D, E |
| **ciclo** | um caminho que volta ao começo sem repetir aresta | A, B, D, C, A |
| **conexo** | há caminho entre quaisquer dois | este não é: de A não se chega em F |

O grafo é **dirigido** quando a ligação tem sentido: eu sigo você, mas você não me segue. Ele tem **pesos** quando cada aresta traz um número, como a distância.

::: formula Soma dos graus {#graus}
$$ \sum_{v} g(v) = 2E $$
representa: Somando o grau de todos os vértices, dá o dobro do número de arestas.
letras:
- $v$ | cada vértice do grafo
- $g(v)$ | o grau dele, isto é, quantos vizinhos tem
- $E$ | quantas arestas há
usar: Para conferir se você copiou o grafo direito, e para saber o tamanho das listas de vizinhos.
condicoes: Grafo sem direção. No dirigido, a soma das setas que saem é igual a $E$, e a das que chegam também.
reconhecer: “Quantas arestas tem um grafo em que todos têm grau 3?”.
relacoes: Cada aresta tem duas pontas, e conta 1 no grau de cada uma. Por isso a quantidade de vértices de grau ímpar é sempre par.
:::

No desenho: $2 + 2 + 2 + 3 + 1 + 1 + 1 = 12$, e são 6 arestas.

## Como guardar {#guardar}

**Lista de adjacência:** para cada vértice, a lista dos vizinhos. **Matriz de adjacência:** uma tabela com uma linha e uma coluna para cada vértice, com 1 onde há ligação.

```python
g = {"A": ["B", "C"], "B": ["A", "D"],
     "C": ["A", "D"], "D": ["B", "C", "E"],
     "E": ["D"], "F": ["G"], "G": ["F"]}

nomes = list(g)
print("  ", *nomes)
for u in nomes:
    linha = [int(v in g[u]) for v in nomes]
    print(u, "", *linha)
```
```saida
   A B C D E F G
A  0 1 1 0 0 0 0
B  1 0 0 1 0 0 0
C  1 0 0 1 0 0 0
D  0 1 1 0 1 0 0
E  0 0 0 1 0 0 0
F  0 0 0 0 0 0 1
G  0 0 0 0 0 1 0
```

Sem direção, a matriz é igual dos dois lados da diagonal: se A liga em B, B liga em A.

| Com $V$ vértices e $E$ arestas | Lista | Matriz |
|---|---|---|
| memória | $O(V + E)$ | $O(V^2)$ |
| “u e v são vizinhos?” | $O(\text{grau de } u)$ | $O(1)$ |
| passar por todos os vizinhos de u | $O(\text{grau de } u)$ | $O(V)$ |

**Qual usar?** Quase sempre, a lista. Com 10.000 pessoas e 10 contatos cada uma, são 100 mil anotações nas listas e 100 **milhões** de casas na matriz, quase todas com zero. A matriz vale quando o grafo é pequeno, ou quando quase todo mundo se liga com quase todo mundo.

## Busca em largura {#bfs}

A **busca em largura**, ou BFS, visita em ondas: primeiro os vizinhos, depois os vizinhos dos vizinhos. Quem organiza a ordem é uma [fila](aed/pilha-fila#fila).

::: conceito Busca em largura {#largura}
```python
from collections import deque

def largura(g, s):
    dist = {s: 0}
    fila = deque([s])
    while fila:
        u = fila.popleft()
        for v in g[u]:
            if v not in dist:
                dist[v] = dist[u] + 1
                fila.append(v)
    return dist
```
representa: A quantas arestas cada vértice está do início `s`, pelo caminho mais curto.
letras:
- `dist` | a distância de quem já foi visto. Serve também para não ver de novo
- `fila` | quem já foi visto, mas ainda não teve os vizinhos olhados
- `u`, `v` | o vértice da vez e cada vizinho dele
usar: “Menor número de passos”, com todas as arestas valendo o mesmo.
condicoes: Marque quando **entra** na fila, e não quando sai, ou o mesmo vértice entra várias vezes.
reconhecer: “Busca em largura”, “por níveis”, “quantas conexões separam”.
relacoes: Trocar a fila por uma pilha dá a busca em profundidade. Por que ela acha o caminho mais curto está na aula de [BFS](algoritmos/bfs#por-que).
:::

**No papel**, faça uma linha por vértice que sai da fila. No grafo da aula, a partir de A:

| Sai | Entram | Fila depois |
|---|---|---|
| A | B e C, com distância 1 | B, C |
| B | D, com distância 2 | C, D |
| C | ninguém: A e D já foram vistos | D |
| D | E, com distância 3 | E |
| E | ninguém | vazia |

A ordem de visita é A, B, C, D, E. F e G ficaram de fora, porque não há caminho até eles.

## Busca em profundidade {#dfs}

A **busca em profundidade**, ou DFS, segue um caminho até não ter mais para onde ir. Aí volta um passo e tenta outro. A [recursão](aed/recursao#pilha) guarda o caminho de volta sozinha.

```python
g = {"A": ["B", "C"], "B": ["A", "D"],
     "C": ["A", "D"], "D": ["B", "C", "E"],
     "E": ["D"], "F": ["G"], "G": ["F"]}

def profundidade(g, u, vistos):
    vistos.append(u)
    for v in g[u]:
        if v not in vistos:
            profundidade(g, v, vistos)
    return vistos

print(profundidade(g, "A", []))
```
```saida
['A', 'B', 'D', 'C', 'E']
```

De A foi para B, de B para D, de D para C. Os vizinhos de C já estavam vistos, então voltou para D e só aí foi para E.

::: cuidado A ordem dos vizinhos muda a resposta
Se a lista de A fosse `["C", "B"]`, a ordem seria A, C, D, B, E. As duas estão certas. Na prova, diga a regra que você usou, como “vizinhos em ordem alfabética”, e siga até o fim.
:::

Aqui `vistos` é uma lista, para mostrar a ordem. Em um grafo grande, use um [conjunto](aed/hash), porque `v not in vistos` em uma lista custa $O(n)$.

## Quanto custa percorrer {#custo}

As duas buscas custam o mesmo: $O(V + E)$ com listas de vizinhos.

- Cada vértice entra uma vez só, porque é marcado: $V$.
- Cada lista de vizinhos é lida uma vez, quando o dono dela é visitado. Juntas, elas têm [$2E$ itens](#graus).

Com matriz, achar os vizinhos de um vértice exige ler a linha inteira. São $V$ linhas de $V$ casas: $O(V^2)$.

## Partes separadas {#partes}

Uma busca só alcança a parte em que ela começou. Para achar todas as **componentes**, comece uma nova busca em cada vértice que ainda não foi visto. Quantas buscas começarem, tantas partes há. O grafo é conexo quando há **uma**. A aula de [componentes](algoritmos/componentes) mostra o código e problemas de prova técnica.

## Ciclos {#ciclos}

::: conceito Achar um ciclo sem direção {#ciclo}
```python
def tem_ciclo(g):
    vistos = set()

    def visitar(u, de_onde):
        vistos.add(u)
        for v in g[u]:
            if v == de_onde:
                continue
            if v in vistos or visitar(v, u):
                return True
        return False

    return any(visitar(u, None) for u in g
               if u not in vistos)
```
representa: Uma busca em profundidade que desconfia quando encontra alguém já visto.
letras:
- `de_onde` | o vértice por onde se chegou. Ele aparece na lista de vizinhos, mas é a mesma aresta de volta
- `v in vistos` | chegou por outro caminho a um vértice conhecido: há dois caminhos, e juntos eles fecham um ciclo
- `any(...)` | começa uma busca em cada parte do grafo, até achar um ciclo
usar: Em grafos **sem direção** e sem arestas repetidas.
condicoes: Olhe todas as partes. O ciclo pode estar em uma a que o primeiro vértice não chega.
reconhecer: “Existe algum ciclo?”, “dá para voltar ao começo sem repetir o caminho?”.
relacoes: Com direção, o teste muda: o que importa é encontrar alguém que está **no caminho atual**. Veja o [exemplo das tarefas](algoritmos/dfs#exemplos).
:::

**Um atalho para conferir.** Um grafo conexo e sem ciclos é uma árvore, e tem exatamente $E = V - 1$ arestas. Se uma parte com $V$ vértices tem $V$ arestas ou mais, há um ciclo nela. No desenho, a parte de A a E tem 5 vértices e 5 arestas: há ciclo.

::: confira
Um grafo tem 6 vértices e 5 arestas. Ele é uma árvore?
resposta:
**Não dá para saber só com isso.** A conta $E = V - 1$ fecha, mas falta ser conexo. Um triângulo com mais uma aresta pendurada, e outra aresta separada, também tem 6 vértices e 5 arestas: tem ciclo e duas partes.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | Pense em |
|---|---|
| “menor número de passos” | [BFS](#bfs) |
| “dá para chegar?”, “quantos grupos?” | qualquer uma das duas, uma vez por parte |
| “há ciclo?” sem direção | DFS que lembra [de onde veio](#ciclos) |
| “depende de”, “precisa vir antes” | grafo dirigido: ciclo é impasse |
| “separar em dois times” | BFS com duas cores |
| “lista ou matriz?” | conte $V$ e $E$ e use a [tabela](#guardar) |
| “o caminho mais curto”, com pesos diferentes | BFS não serve: é o algoritmo de Dijkstra |

## Exemplos resolvidos {#exemplos}

::: exemplo Das arestas para tudo
Um grafo sem direção tem os vértices de 1 a 6 e as arestas 1-2, 1-3, 2-4, 3-4, 3-5, 4-6 e 5-6. Escreva as listas de vizinhos, confira os graus e faça as duas buscas a partir de 1, com vizinhos em ordem crescente.
resolucao:
**Listas.** Cada aresta entra em duas:

| Vértice | Vizinhos | Grau |
|---|---|---|
| 1 | 2, 3 | 2 |
| 2 | 1, 4 | 2 |
| 3 | 1, 4, 5 | 3 |
| 4 | 2, 3, 6 | 3 |
| 5 | 3, 6 | 2 |
| 6 | 4, 5 | 2 |

A soma dos graus é 14, o dobro de 7. Certo.

**Em largura:** 1, 2, 3, 4, 5, 6. As distâncias são 0, 1, 1, 2, 2, 3.

**Em profundidade:** 1, 2, 4, 3, 5, 6. De 4 a busca foi para o 3, e não para o 6, porque o 3 vem antes. O 6 só apareceu pelo 5.

Repare que a profundidade chegou ao 6 por um caminho de cinco arestas, e o mais curto tem três. Ela não serve para distância.
:::

::: exemplo Dois times
Em um grupo, algumas pessoas não podem ficar no mesmo time. Dá para separar todo mundo em dois?
resolucao:
**A ideia.** Cada pessoa é um vértice, e cada “não pode” é uma aresta. Dê o time 0 a alguém, o time 1 aos vizinhos, o 0 aos vizinhos deles. Se dois vizinhos acabarem com o mesmo time, não dá.

```python
from collections import deque

def dois_times(g):
    time = {}
    for s in g:
        if s in time:
            continue
        time[s] = 0
        fila = deque([s])
        while fila:
            u = fila.popleft()
            for v in g[u]:
                if v not in time:
                    time[v] = 1 - time[u]
                    fila.append(v)
                elif time[v] == time[u]:
                    return None
    return time

quadrado = {1: [2, 4], 2: [1, 3],
            3: [2, 4], 4: [1, 3]}
triangulo = {1: [2, 3], 2: [1, 3],
             3: [1, 2]}
print(dois_times(quadrado))
print(dois_times(triangulo))
```
```saida
{1: 0, 2: 1, 4: 1, 3: 0}
None
```

O que impede é um ciclo com quantidade **ímpar** de vértices: ao dar a volta, as cores não batem. O laço `for s in g` cuida das partes separadas. O custo é o da BFS, $O(V + E)$.
:::

::: exemplo Em que ordem instalar?
Cada programa só pode ser instalado depois dos que ele exige. Dê uma ordem possível, ou diga que não existe.
resolucao:
1. **O grafo é dirigido:** a seta vai de quem é exigido para quem exige.
2. **Quem pode ser o primeiro?** Quem não exige nada: nenhuma seta chega nele.
3. **Instalou, apague as setas que saem dele.** Outros podem ficar livres. Repita.
4. **Se todos os que faltam ainda têm setas chegando**, há um ciclo, e não existe ordem.

```python
from collections import deque

def ordem(libera):
    chegam = {u: 0 for u in libera}
    for u in libera:
        for v in libera[u]:
            chegam[v] += 1
    livres = deque(u for u in libera
                   if chegam[u] == 0)
    saida = []
    while livres:
        u = livres.popleft()
        saida.append(u)
        for v in libera[u]:
            chegam[v] -= 1
            if chegam[v] == 0:
                livres.append(v)
    if len(saida) < len(libera):
        return None
    return saida

print(ordem({
    "driver": ["jogo"], "loja": ["jogo"],
    "jogo": ["mod"], "mod": []}))
print(ordem({"a": ["b"], "b": ["a"]}))
```
```saida
['driver', 'loja', 'jogo', 'mod']
None
```

Isso se chama **ordem topológica**. Cada vértice e cada seta são tratados uma vez: $O(V + E)$.
:::

::: exemplo Uma rede sem folga
Uma empresa tem 8 computadores, ligados por cabos, e todos conseguem conversar. São 7 cabos. O que acontece se um cabo qualquer se romper? Quantos cabos, no mínimo, evitam isso?
resolucao:
1. **O grafo é conexo**, com $V = 8$ e $E = 7 = V - 1$: é uma **árvore**, sem ciclos.
2. **Tirar uma aresta de uma árvore** sempre separa o grafo em dois. Se ainda houvesse caminho entre as pontas dela, esse caminho e a aresta formariam um ciclo, e não há nenhum.
3. **Para resistir** à falha de um cabo, cada um precisa fazer parte de um ciclo. E cada computador precisa de pelo menos 2 cabos.
4. **O mínimo.** Pela soma dos graus, $2E \ge 2 \cdot 8$, então $E \ge 8$. Com 8 cabos em **roda**, dá certo: rompendo um, todos ainda se alcançam pelo outro lado.

A resposta usou só a contagem de arestas e a definição de ciclo, sem rodar nenhuma busca.
:::

## Resumo {#resumo}

- Grafo: vértices e arestas. A soma dos graus é $2E$.
- Lista de adjacência: $O(V + E)$ de memória. Matriz: $O(V^2)$, com resposta imediata para “são vizinhos?”.
- BFS usa fila e acha o menor número de passos. DFS usa recursão ou pilha e vai fundo primeiro.
- As duas são $O(V + E)$ e precisam marcar quem já foi visto.
- Uma busca por parte: quantas começam, tantas componentes há.
- Ciclo sem direção: achou alguém já visto que não é de onde veio.
- Conexo e sem ciclo é árvore: $E = V - 1$.

## Fontes {#fontes}

- Cormen, Leiserson, Rivest e Stein, *Algoritmos: teoria e prática*, 3. ed., Campus, 2012, seções 22.1 (lista e matriz), 22.2 (largura), 22.3 (profundidade) e 22.4 (ordem topológica).
- Sedgewick e Wayne, *Algorithms*, 4. ed., Addison-Wesley, 2011, [seção 4.1](https://algs4.cs.princeton.edu/41graph/): grafos sem direção, as duas buscas, componentes, ciclos e dois times.
- Morin, *Open Data Structures*, edição em Python, seções [12.1](https://opendatastructures.org/ods-python/12_1_AdjacencyMatrix_Repres.html) (matriz), [12.2](https://opendatastructures.org/ods-python/12_2_AdjacencyLists_Graph_a.html) (listas) e [12.3](https://opendatastructures.org/ods-python/12_3_Graph_Traversal.html) (buscas).
- MIT 6.006, primavera de 2020, aulas 9 (Breadth-First Search) e 10 (Depth-First Search). [Notas de aula](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)
