---
de: Algoritmos
assunto: Representar
resumo: Como transformar cidades, pessoas ou tarefas ligadas entre si em algo que um programa consegue percorrer.
conferida: 2026-12-26
---

## Um mapa sem desenho {#problema}

Um enunciado diz que há 5 cidades, e estas estradas de mão dupla: 1 com 2, 1 com 3, 2 com 3, 3 com 4 e 4 com 5. Dá para ir da cidade 1 até a 5?

Você provavelmente desenhou as cidades como pontos e as estradas como linhas, na cabeça ou no papel, e viu a resposta. O programa não tem papel. Ele recebe só os pares de números, soltos. Antes de qualquer algoritmo, é preciso guardar esses pares de um jeito que responda rápido à pergunta mais feita de todas: **de onde estou, para onde posso ir?**

![Cinco pontos numerados. O 1, o 2 e o 3 formam um triângulo. Do 3 sai uma linha para o 4, e do 4 para o 5.](mapa.svg "O mesmo mapa, desenhado. A posição dos pontos no papel não importa. Só importa quem se liga a quem.")

## As palavras {#palavras}

Um conjunto de pontos com ligações entre eles se chama **grafo**. O nome assusta mais que a ideia:

- **Vértice** é um ponto: uma cidade, uma pessoa, uma tarefa. O número deles costuma ser $n$.
- **Aresta** é uma ligação entre dois vértices. O número delas costuma ser $m$.
- **Vizinhos** de um vértice são os que estão ligados a ele direto. Os da cidade 3 são 1, 2 e 4.
- **Grau** é a quantidade de vizinhos. O da cidade 3 é 3.
- **Caminho** é uma sequência de vértices em que cada um é vizinho do seguinte: 1, 3, 4, 5.

## Onde há um grafo escondido {#onde}

Muitos enunciados não falam em grafo. A pista é haver **coisas** e **uma relação entre pares delas**:

| Situação | Vértices | Arestas |
| Mapa de estradas | cidades | estradas |
| Rede social | pessoas | amizades |
| Grade curricular | matérias | “é pré-requisito de” |
| Labirinto | casas livres | passos entre casas lado a lado |
| Páginas da internet | páginas | links de uma para outra |

Nas duas primeiras linhas, a ligação vale nos dois sentidos. Na terceira e na última, tem **direção**: se Cálculo 1 é pré-requisito de Cálculo 2, o contrário não vale.

## A lista de vizinhos {#lista}

A forma mais usada é guardar, para cada vértice, **a lista de quem é vizinho dele**:

::: comando Lista de vizinhos {#vizinhos}
```python
vizinhos = [[] for _ in range(n + 1)]
for a, b in estradas:
    vizinhos[a].append(b)
    vizinhos[b].append(a)
```
representa: Guarda um grafo de modo que `vizinhos[v]` seja a lista de todos os que estão ligados a v.
letras:
- `range(n + 1)` | Uma posição a mais, porque os vértices vão de 1 a n. A posição 0 fica vazia, sem uso.
- `[[] for _ in …]` | Uma lista **nova** para cada vértice.
- as duas linhas do laço | Mão dupla: a é vizinho de b, e b é vizinho de a. Se há direção, escreva só a primeira.
usar: Quase sempre. É a forma que a [BFS](algoritmos/bfs) e a [DFS](algoritmos/dfs) esperam.
condicoes: Se os vértices têm nomes no lugar de números, use um dicionário de listas.
reconhecer: O enunciado dá n, m e depois m pares.
relacoes: É [agrupar com dicionário](algoritmos/dicionario#agrupar): cada par entra no grupo dos seus dois participantes.
:::

Para o mapa do começo, o resultado é este:

| Vértice | Vizinhos |
| 1 | 2, 3 |
| 2 | 1, 3 |
| 3 | 1, 2, 4 |
| 4 | 3, 5 |
| 5 | 4 |

Cada estrada aparece **duas vezes**, uma em cada ponta. Então a soma de todos os graus é sempre o dobro do número de estradas: 2 + 2 + 3 + 2 + 1 = 10, para 5 estradas. É uma boa conferência.

::: cuidado A mesma lista repetida
`[[]] * 3` parece criar três listas vazias, mas cria **uma só**, com três nomes. O que entra em uma aparece em todas:

```python
errado = [[]] * 3
errado[0].append("x")
print(errado)

certo = [[] for _ in range(3)]
certo[0].append("x")
print(certo)
```

```saida
[['x'], ['x'], ['x']]
[['x'], [], []]
```
:::

## Nomes, direção e peso {#variacoes}

**Nomes.** Com pessoas no lugar de números, um dicionário de listas funciona igual:

```python
amizades = [("ana", "bia"),
            ("bia", "caio")]
vizinhos = {}
for a, b in amizades:
    vizinhos.setdefault(a, []).append(b)
    vizinhos.setdefault(b, []).append(a)
print(vizinhos["bia"])
```

```saida
['ana', 'caio']
```

Atenção: quem não tem nenhuma amizade não aparece no dicionário. Se essas pessoas importam, crie a entrada delas antes.

**Peso.** Se cada estrada tem um comprimento, guarde o par `(vizinho, comprimento)`. Depois, o laço fica `for w, km in vizinhos[v]`.

**Direção.** Escreva só `vizinhos[a].append(b)`. Aí é preciso separar duas contagens: quantas setas **saem** de um vértice e quantas **chegam** nele.

## A tabela inteira {#matriz}

Há outra forma: uma tabela com n linhas e n colunas, em que `liga[a][b]` é 1 se existe a ligação. É a **matriz de adjacência**.

| Pergunta | Lista de vizinhos | Matriz |
| Memória | n + 2m | n × n |
| Percorrer os vizinhos de v | só os vizinhos | n passos, sempre |
| a é vizinho de b? | percorre a lista de a | um passo |

Com 200.000 cidades, a matriz teria 40 bilhões de posições. Não cabe. Ela serve quando n é pequeno, até uns 1.000, e a pergunta mais feita é a última. Se você quer as duas coisas, guarde os vizinhos em [conjuntos](algoritmos/conjunto) no lugar de listas.

## O grafo que ninguém escreveu {#implicito}

Em um tabuleiro ou labirinto, ninguém lista as ligações. Elas são **calculadas**: os vizinhos de uma casa são as quatro ao lado. Nem precisa guardar nada:

```python
def ao_lado(i, j, altura, largura):
    passos = [(1, 0), (-1, 0),
              (0, 1), (0, -1)]
    saida = []
    for di, dj in passos:
        x, y = i + di, j + dj
        if (0 <= x < altura
                and 0 <= y < largura):
            saida.append((x, y))
    return saida

print(ao_lado(0, 0, 3, 4))
print(ao_lado(1, 1, 3, 4))
```

```saida
[(1, 0), (0, 1)]
[(2, 1), (0, 1), (1, 2), (1, 0)]
```

A conferência dos limites vem **antes** de olhar o mapa. No Python, `mapa[-1]` não dá erro: devolve a última linha, e o programa passaria a andar de uma borda para a outra.

::: confira
Um grafo tem 6 vértices, e os graus são 1, 2, 2, 3, 3 e 4. Isso é possível?
resposta:
Não. A soma dos graus é 15, e ela precisa ser o dobro do número de arestas, ou seja, um número par. Alguma ligação foi anotada em uma ponta só.
:::

## Como reconhecer na questão {#reconhecer}

- **“n cidades e m estradas”, “pares de amigos”:** leia os pares e monte a lista de vizinhos.
- **“Depende de”, “vem antes de”, “segue”:** há direção. Escreva só um sentido.
- **Mapa de letras, com paredes:** grafo que não precisa ser montado.
- **“Existe caminho?”, “quantos passos?”, “quantos grupos?”:** depois de montar, a pergunta decide o algoritmo.
- **“Quem tem mais ligações”:** basta contar graus. Nem precisa percorrer o grafo.

## Exemplos resolvidos {#exemplos}

::: exemplo Amigos em comum
Dada uma lista de amizades, diga quantos amigos duas pessoas têm em comum. Haverá muitas perguntas desse tipo.

resolucao:
1. **Vértices e arestas:** pessoas e amizades, nos dois sentidos.
2. **O que a pergunta pede:** quem é vizinho das duas ao mesmo tempo. É a parte comum de dois grupos.
3. **A escolha:** guardar os vizinhos em **conjuntos**, para usar `&`.

```python
def montar(amizades):
    amigos = {}
    for a, b in amizades:
        amigos.setdefault(a, set()).add(b)
        amigos.setdefault(b, set()).add(a)
    return amigos

pares = [("ana", "bia"),
         ("ana", "caio"),
         ("davi", "bia"),
         ("davi", "caio"),
         ("ana", "davi")]
amigos = montar(pares)
comuns = amigos["ana"] & amigos["davi"]
print(sorted(comuns))
```

```saida
['bia', 'caio']
```

A forma de guardar saiu da pergunta. Se a pergunta fosse “visite todos”, lista serviria.
:::

::: exemplo O que já dá para cursar
Cada par `(a, b)` diz que a matéria `a` é pré-requisito de `b`. Quais matérias podem ser cursadas logo no começo?

resolucao:
1. **Há direção:** a seta sai do pré-requisito e chega na matéria que depende dele.
2. **O que procurar:** matérias em que **nenhuma seta chega**. Não é preciso percorrer nada: basta contar.
3. **O cuidado:** toda matéria precisa entrar na contagem, até a que nunca aparece como segundo item do par. Por isso as duas começam com zero.

```python
def primeiras(requisitos):
    chegam = {}
    for a, b in requisitos:
        chegam.setdefault(a, 0)
        chegam.setdefault(b, 0)
        chegam[b] += 1
    return [m for m in chegam
            if chegam[m] == 0]

requisitos = [
    ("cálculo 1", "cálculo 2"),
    ("cálculo 1", "física 1"),
    ("algoritmos", "estruturas"),
    ("cálculo 2", "física 2"),
    ("física 1", "física 2")]
print(primeiras(requisitos))
```

```saida
['cálculo 1', 'algoritmos']
```

Repetir a ideia, tirando do grafo as matérias já cursadas, dá uma ordem para o curso inteiro. O nome disso é **ordenação topológica**.
:::

## Resumo {#resumo}

- Grafo é um conjunto de vértices com arestas entre pares deles.
- **Lista de vizinhos:** `vizinhos[v]` tem todos os que se ligam a v. É a forma padrão, com memória n + 2m.
- Mão dupla: anote nos dois lados. Com direção: anote em um só.
- Use `[[] for _ in range(n + 1)]`, e nunca `[[]] * n`.
- Matriz só para n pequeno. Em tabuleiros, calcule os vizinhos.
- Soma dos graus = 2 × número de arestas.

## Fontes {#fontes}

- Antti Laaksonen, *Competitive Programmer's Handbook*, seções 11.1, Graph terminology, página 109, e 11.2, Graph representation, página 113. [Livro](https://cses.fi/book/book.pdf)
- Pat Morin, *Open Data Structures*, seção 12.1, sobre a matriz de adjacência. [Ler](https://opendatastructures.org/ods-python/12_1_AdjacencyMatrix_Repres.html)
- Pat Morin, *Open Data Structures*, seção 12.2, sobre as listas de adjacência. [Ler](https://opendatastructures.org/ods-python/12_2_AdjacencyLists_Graph_a.html)
- Cormen, Leiserson, Rivest e Stein, *Algoritmos: teoria e prática*, 3. ed., Campus, 2012, capítulo 22, que começa pela representação de grafos.
