---
de: Algoritmos
assunto: Componentes
resumo: Como contar os pedaços separados de um grafo, saber quem está em qual e quantas ligações faltam para unir tudo.
conferida: 2026-12-26
---

## Quantas ilhas há no mapa? {#problema}

Um arquipélago tem oito vilas, e algumas delas são ligadas por pontes. Saindo a pé de uma vila, você alcança algumas, mas nem todas. As que dá para alcançar umas das outras formam uma ilha. Quantas ilhas existem?

Em um [grafo](algoritmos/representar), cada ilha dessas se chama **componente**: um grupo de vértices em que há caminho entre quaisquer dois, e do qual não sai nenhuma ligação para fora.

![Oito pontos em três grupos separados: 1, 2 e 3 em linha, 4, 5, 6 e 7 em quadrado, e o 8 sozinho.](pedacos.svg "Três componentes. Um vértice sem nenhuma ligação também conta como um.")

## Uma busca descobre uma ilha inteira {#ideia}

Uma [DFS](algoritmos/dfs) ou [BFS](algoritmos/bfs) saindo de uma vila visita **exatamente** a ilha dela: todas as que dá para alcançar, e nenhuma outra. Daí sai o método:

1. Olhe os vértices em ordem.
2. Se um deles ainda não foi visitado, ele pertence a uma ilha **nova**. Conte mais uma.
3. Faça uma busca a partir dele. Ela marca a ilha inteira.
4. Siga para o próximo. Os que já estão marcados são pulados, porque a ilha deles já foi contada.

Cada ilha é contada uma vez, por causa do primeiro vértice dela que aparece na ordem.

## Dar um número a cada grupo {#numerar}

Em vez de só contar, vale a pena anotar **em que grupo** cada vértice está. O custo é o mesmo, e a anotação responde a outras perguntas depois:

::: comando Numerar os componentes {#rotulos}
```python
def numerar(vizinhos, n):
    grupo = [0] * (n + 1)
    total = 0
    for v in range(1, n + 1):
        if grupo[v] == 0:
            total += 1
            grupo[v] = total
            pilha = [v]
            while pilha:
                a = pilha.pop()
                for b in vizinhos[a]:
                    if grupo[b] == 0:
                        grupo[b] = total
                        pilha.append(b)
    return grupo
```
representa: Devolve uma lista em que cada vértice tem o número do seu grupo. Vértices ligados, direta ou indiretamente, recebem o mesmo número.
letras:
- `grupo[v] == 0` | Ainda não visitado. A lista de grupos também serve de marca.
- `total` | Quantos grupos já foram encontrados.
- o `for` de fora | Garante que nenhum vértice fique de fora, nem os isolados.
- o `while` | Uma DFS com pilha, que marca o grupo inteiro.
usar: Para contar grupos, saber o tamanho de cada um ou responder se dois vértices estão ligados.
condicoes: O grafo não pode ter direção, e as ligações não podem mudar depois. Se elas vão chegando aos poucos, veja [abaixo](#uniao).
reconhecer: “Quantos grupos”, “amigos de amigos contam”, “dá para ir de qualquer um a qualquer outro?”.
relacoes: É a [DFS](algoritmos/dfs#pilha) repetida. O custo total continua $O(n + m)$, porque cada vértice é visitado uma vez só.
:::

Para as oito vilas da figura, a lista fica assim:

| Vila | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| Grupo | 1 | 1 | 1 | 2 | 2 | 2 | 2 | 3 |

Agora “dá para ir do 4 ao 7?” é só a comparação `grupo[4] == grupo[7]`: 2 e 2, dá. E “do 3 ao 8?”: 1 e 3, não dá. Nenhuma busca nova. Com 100.000 perguntas, isso faz toda a diferença.

## Quantas ligações faltam {#ligar}

Se há **k** grupos, quantas pontes é preciso construir para unir tudo? A resposta é **k − 1**, e vale a pena entender os dois lados:

- **Com menos não dá.** Uma ponte nova une no máximo **dois** grupos, então o número de grupos cai no máximo 1 por ponte. Para ir de k até 1, são necessárias pelo menos k − 1.
- **Com k − 1 dá.** Escolha uma vila de cada ilha e ligue todas a uma mesma vila central. Cada ponte junta uma ilha nova.

Não importa **qual** vila de cada ilha você escolhe, porque dentro da ilha já se anda livremente. Por isso, o que se guarda de cada grupo é só um representante.

O mesmo raciocínio dá uma conferência útil. Com n vértices e nenhuma aresta, há n grupos. Cada aresta tira no máximo um. Então um grafo com n vértices e m arestas tem **pelo menos** n − m componentes.

## Quando as ligações vão chegando {#uniao}

E se as pontes são construídas uma por dia, e a pergunta é feita todo dia? Refazer a busca a cada ponte é caro. Existe uma estrutura feita para isso, chamada **union-find**, ou união de conjuntos disjuntos.

A ideia: cada grupo tem um **chefe**. Dois vértices estão no mesmo grupo quando têm o mesmo chefe. Unir dois grupos é fazer um chefe obedecer ao outro.

::: comando União de grupos {#union-find}
```python
chefe = list(range(n + 1))

def achar(x):
    while chefe[x] != x:
        chefe[x] = chefe[chefe[x]]
        x = chefe[x]
    return x

def unir(a, b):
    chefe[achar(b)] = achar(a)
```
representa: Mantém grupos que só vão se juntando, e diz a qual deles cada um pertence.
letras:
- `chefe[x] == x` | x é o chefe do seu grupo. No começo, cada um é chefe de si mesmo.
- `achar(x)` | Sobe de chefe em chefe até o último.
- `chefe[x] = chefe[chefe[x]]` | Um atalho: aproxima x do topo, para a próxima subida ser mais curta.
- `unir(a, b)` | O chefe do grupo de b passa a obedecer ao chefe do grupo de a.
usar: Quando as ligações chegam uma a uma e é preciso saber, no caminho, quem já está junto.
condicoes: Só une. Não serve se ligações podem ser **removidas**.
reconhecer: “Depois de cada nova conexão, diga quantos grupos há”.
relacoes: Com todas as ligações conhecidas de uma vez, a busca comum é mais simples.
:::

Sem o atalho, os chefes poderiam formar uma corrente comprida, e cada `achar` custaria n passos. Com ele, o custo médio de cada operação fica em torno de $\log n$.

::: cuidado Os vértices sozinhos
Se você percorre só os vértices que aparecem na lista de ligações, os isolados somem da contagem. Quem não conhece ninguém também é um grupo. Por isso o laço de fora vai de 1 a n, e não pela lista de pontes.
:::

::: confira
Um grafo tem 10 vértices e 6 arestas. Quantos componentes ele tem, no mínimo? E no máximo?
resposta:
**No mínimo 4:** começa com 10 grupos, e cada aresta tira no máximo um. **No máximo 7:** é o caso em que as arestas se desperdiçam dentro de um grupo só. Com 4 vértices cabem exatamente 6 arestas, uma para cada par. Esse grupo de 4 e os outros 6 vértices sozinhos somam 7.
:::

## Como reconhecer na questão {#reconhecer}

- **“Quantos grupos, ilhas, regiões, famílias”:** contar componentes.
- **“A é amigo de B, B é amigo de C, então os três estão juntos”:** a relação passa adiante. É componente.
- **“Quantas ligações novas, no mínimo, para unir tudo”:** número de componentes menos 1.
- **Mapa com água e terra:** cada mancha é um componente do tabuleiro.
- **“Depois de cada nova ligação…”:** union-find.

## Exemplos resolvidos {#exemplos}

::: exemplo Os lagos do mapa
Em um mapa, `~` é água e `.` é terra. Casas de água que se encostam pelos lados formam um lago. Diga o tamanho de cada lago, do menor para o maior.

resolucao:
1. **Vértices:** as casas de água. **Arestas:** entre casas vizinhas. Um lago é um componente.
2. **Um jeito econômico de marcar:** guarde todas as casas de água em um conjunto. Ao visitar uma, **tire do conjunto**. O que sobra é o que falta visitar.
3. **As bordas** se resolvem sozinhas: uma posição fora do mapa não está no conjunto.
4. **Cada lago:** pegue qualquer casa que sobrou, faça a busca e conte.

```python
def perto(i, j):
    return [(i + 1, j), (i - 1, j),
            (i, j + 1), (i, j - 1)]

def lagos(mapa):
    agua = set()
    for i, linha in enumerate(mapa):
        for j, casa in enumerate(linha):
            if casa == "~":
                agua.add((i, j))
    tamanhos = []
    while agua:
        pilha = [agua.pop()]
        tamanho = 0
        while pilha:
            i, j = pilha.pop()
            tamanho += 1
            for w in perto(i, j):
                if w in agua:
                    agua.remove(w)
                    pilha.append(w)
        tamanhos.append(tamanho)
    return sorted(tamanhos)

mapa = ["~~..~",
        "~...~",
        "..~..",
        "~.~~."]
print(lagos(mapa))
```

```saida
[1, 2, 3, 3]
```

A quantidade de lagos é `len(tamanhos)`: quatro. A casa sai do conjunto quando **entra** na pilha, pelo mesmo motivo da DFS: para não entrar duas vezes.
:::

::: exemplo O cabo que completou a rede
Uma empresa liga 5 computadores, um cabo por vez. Depois de qual cabo todos os computadores passam a se comunicar, mesmo que por meio de outros?

resolucao:
1. **As ligações chegam em ordem,** e a resposta depende do momento: union-find.
2. **Comece com 5 grupos.** Cada cabo que liga grupos diferentes tira 1 da conta.
3. **Cabo entre dois que já estão juntos** não muda nada. É por isso que não basta contar cabos.
4. **Quando sobrar 1 grupo,** é a resposta.

```python
def cabo_decisivo(n, cabos):
    chefe = list(range(n + 1))

    def achar(x):
        while chefe[x] != x:
            chefe[x] = chefe[chefe[x]]
            x = chefe[x]
        return x

    grupos = n
    ordem = 0
    for a, b in cabos:
        ordem += 1
        a, b = achar(a), achar(b)
        if a != b:
            chefe[b] = a
            grupos -= 1
        if grupos == 1:
            return ordem
    return -1

cabos = [(1, 2), (3, 4), (2, 1),
         (4, 5), (2, 5), (1, 3)]
print(cabo_decisivo(5, cabos))
```

```saida
5
```

| Cabo | Une grupos diferentes? | Grupos |
| 1–2 | sim | 4 |
| 3–4 | sim | 3 |
| 2–1 | não | 3 |
| 4–5 | sim | 2 |
| 2–5 | sim | 1 |

O sexto cabo nem chega a ser olhado. Com 5 computadores, foram precisos exatamente 4 cabos úteis, o n − 1 de sempre.
:::

## Resumo {#resumo}

- Componente é um grupo em que todos se alcançam, sem ligação para fora.
- Para cada vértice não visitado: grupo novo, e uma busca marca o grupo inteiro. Total: $O(n + m)$.
- Anotar o número do grupo responde “estão ligados?” com uma comparação.
- Para unir k grupos, bastam e são necessárias k − 1 ligações.
- Ligações que chegam aos poucos: union-find.
- Vértice sozinho também é um componente.

## Fontes {#fontes}

- Antti Laaksonen, *Competitive Programmer's Handbook*, seções 12.3, Applications, página 121, e 15.2, Union-find structure, página 145. [Livro](https://cses.fi/book/book.pdf)
- cp-algorithms, *Search for connected components in a graph*. [Ler](https://cp-algorithms.com/graph/search-for-connected-components.html)
- cp-algorithms, *Disjoint Set Union*. [Ler](https://cp-algorithms.com/data_structures/disjoint_set_union.html)
