---
de: Algoritmos
assunto: Heap
resumo: Como tirar sempre o menor de um grupo que não para de mudar, sem ordenar tudo de novo.
conferida: 2026-12-26
---

## O mais urgente primeiro {#problema}

Em um pronto-socorro, o próximo a ser atendido é o caso mais urgente, e não quem chegou antes. Enquanto isso, gente nova continua chegando. Você precisa de duas operações, misturadas o dia inteiro: **pôr alguém** e **tirar o mais urgente**.

| Como guardar | Pôr um | Tirar o menor |
| Lista fora de ordem | $O(1)$ | $O(n)$: procurar em todos |
| Lista em ordem | $O(n)$: abrir espaço no lugar certo | $O(1)$, se o menor fica no fim |
| Heap | $O(\log n)$ | $O(\log n)$ |

As duas listas são ótimas em uma coisa e ruins na outra. Com 200.000 chegadas e 200.000 saídas, qualquer uma delas faz bilhões de passos. O **heap** é bom nas duas porque faz um acordo: não mantém tudo em ordem, só o suficiente para saber **quem é o primeiro**.

## Uma árvore com uma regra só {#arvore}

Imagine os números em uma árvore de cabeça para baixo, em que cada um tem até dois abaixo dele. A regra é: **ninguém é maior que os que estão abaixo dele**.

![Uma árvore com o 2 no topo, 5 e 3 abaixo, e 9, 6, 8 e 4 na última linha. Embaixo, os mesmos números em uma lista, da posição 0 à 6.](arvore-heap.svg "O mesmo heap visto como árvore e como lista. A lista é a árvore lida linha por linha.")

O que a regra garante: o **menor de todos está no topo**, porque ninguém pode estar acima de alguém menor.

O que ela não garante: a ordem do resto. O 5 vem antes do 3, e o 4 está na última linha. Heap **não é** lista ordenada.

No computador, a árvore é só uma lista, lida linha por linha. Quem está na posição $i$ tem abaixo dele as posições $2i + 1$ e $2i + 2$. Quem está acima fica em $(i - 1)$ dividido por 2, sem a parte quebrada. Confira na figura: o 5 está na posição 1, e abaixo dele estão as posições 3 e 4, com 9 e 6.

## Como um número entra e sai {#mexer}

**Entrar.** O número vai para o fim da lista, que é o próximo lugar vago da árvore. Aí ele pode estar abaixo de alguém maior, o que quebra a regra. Enquanto isso acontecer, ele troca de lugar com quem está acima. Veja o 1 entrando:

| Passo | A lista |
| Entra no fim, abaixo do 9 | 2, 5, 3, 9, 6, 8, 4, **1** |
| Troca com o 9 | 2, 5, 3, **1**, 6, 8, 4, 9 |
| Troca com o 5 | 2, **1**, 3, 5, 6, 8, 4, 9 |
| Troca com o 2 e chega ao topo | **1**, 2, 3, 5, 6, 8, 4, 9 |

**Sair.** Quem sai é o topo. Para tapar o buraco, o **último** da lista vai para o topo. Provavelmente ele é grande demais para ficar ali. Então desce, trocando sempre com o **menor** dos dois que estão abaixo, até a regra valer de novo.

**O custo.** Cada troca sobe ou desce uma linha. Cada linha da árvore tem o dobro da anterior: 1, 2, 4, 8. Com 200.000 números, são só 18 linhas. Então entrar e sair custam $O(\log n)$.

## heapq, o heap do Python {#heapq}

O Python não tem um tipo heap. Ele tem o módulo `heapq`, que mexe em uma **lista comum** respeitando a regra:

::: comando Heap com heapq {#card-heapq}
```python
import heapq

heap = [9, 4, 7]
heapq.heapify(heap)
heapq.heappush(heap, 2)
menor = heap[0]
saiu = heapq.heappop(heap)
```
representa: Mantém o menor item na posição 0 enquanto itens entram e saem.
letras:
- `heapify(lista)` | Arruma uma lista que já existe para virar um heap, em $O(n)$.
- `heappush(heap, x)` | Põe x, em $O(\log n)$.
- `heap[0]` | Olha o menor sem tirar, em $O(1)$.
- `heappop(heap)` | Tira o menor e devolve, em $O(\log n)$.
usar: Quando você precisa do menor várias vezes, e o grupo muda entre uma vez e outra.
condicoes: Mexa na lista só pelo `heapq`. Um `append` ou uma troca à mão quebra a regra, e o topo deixa de ser o menor.
reconhecer: “A cada passo, pegue o menor”, com itens novos chegando no meio do caminho.
relacoes: Se o grupo **não muda**, [ordene](algoritmos/ordenacao) uma vez e percorra. Se o menor é pedido uma vez só, `min(lista)` basta.
:::

```python
from heapq import heappush, heappop

heap = []
for x in [9, 4, 7, 1, 8]:
    heappush(heap, x)
print(heap)
while heap:
    print(heappop(heap))
```

```saida
[1, 4, 7, 9, 8]
1
4
7
8
9
```

A primeira linha mostra a lista por dentro: o 9 está antes do 8. As saídas, porém, vêm em ordem. Tirar todos, um por um, é uma forma de ordenar, chamada *heapsort*.

## Quando você quer o maior {#maior}

O `heapq` põe o **menor** no topo. Para ter o maior, guarde os números com o **sinal trocado**: o maior vira o menor. Troque de volta ao tirar.

```python
from heapq import heappush, heappop

heap = []
for x in [9, 4, 7]:
    heappush(heap, -x)
print(-heappop(heap))
```

```saida
9
```

O Python 3.14 ganhou funções próprias para isso, como `heappush_max` e `heappop_max`. Um site de prova pode usar uma versão mais antiga. O sinal trocado funciona em todas.

## Guardar mais que um número {#tuplas}

Quase sempre o que entra no heap é uma coisa com prioridade: uma tarefa com prazo, uma pessoa com urgência. Guarde uma **tupla**, com a prioridade na frente. O Python compara tuplas da esquerda para a direita: só olha o segundo valor se o primeiro empatar.

Isso cria uma armadilha. No empate, ele compara o segundo valor, seja ele qual for. Se for um texto, sai em ordem alfabética, que talvez não seja o que você quer. Se for um dicionário, dá `TypeError`. A saída é pôr no meio um **número de ordem**, que nunca se repete:

```python
from heapq import heappush, heappop

chegam = [(5, "relatório"),
          (2, "backup"),
          (5, "e-mail")]
fila = []
ordem = 0
for prazo, nome in chegam:
    item = (prazo, ordem, nome)
    heappush(fila, item)
    ordem += 1
while fila:
    prazo, _, nome = heappop(fila)
    print(prazo, nome)
```

```saida
2 backup
5 relatório
5 e-mail
```

O relatório e o e-mail têm o mesmo prazo. O relatório sai antes porque chegou antes.

::: confira
Um heap tem 1.000 números. Onde pode estar o **maior** deles?
resposta:
Em qualquer posição que não tenha ninguém abaixo, ou seja, da 500 à 999. Se houvesse alguém abaixo do maior, esse alguém seria menor que ele, e a regra estaria quebrada. Então, para achar o maior, seria preciso olhar 500 números. O heap só sabe dizer quem é o menor.
:::

## Como reconhecer na questão {#reconhecer}

- **“O mais urgente”, “o menor prazo”, “o mais barato até agora”,** com itens chegando: heap.
- **“A cada passo, tire os menores e devolva algo ao grupo”:** heap. Uma ordenação feita no começo ficaria velha.
- **“Os k maiores” de uma lista enorme,** ou que chega aos poucos: heap de tamanho k.
- **“Qual fica livre primeiro?”:** heap com o horário de término de cada um.
- **O grupo está pronto desde o começo e nada entra:** não precisa de heap. Ordene.

## Exemplos resolvidos {#exemplos}

::: exemplo As três maiores notas
As notas chegam uma por vez, e podem ser milhões. No fim, mostre as três maiores, sem guardar todas.

resolucao:
1. **Guarde só três:** as melhores até agora.
2. **O que acontece quando chega uma nova?** Ela disputa lugar com a **pior** das três. Então quem precisa estar à mão é a menor do grupo.
3. **Por isso o heap é de mínimo,** mesmo procurando as maiores. O topo é o próximo a ser eliminado.
4. **O passo:** entra a nova. Se ficaram quatro, sai a menor.

```python
from heapq import heappush, heappop

def maiores(notas, k):
    heap = []
    for nota in notas:
        heappush(heap, nota)
        if len(heap) > k:
            heappop(heap)
    return sorted(heap, reverse=True)

notas = [70, 95, 60, 88, 91, 72]
print(maiores(notas, 3))
```

```saida
[95, 91, 88]
```

O custo é $O(n \log k)$: com k = 3, quase o mesmo que percorrer. E a memória é de 3 notas, e não de milhões.
:::

::: exemplo Quantas salas reservar
Cada reunião tem hora de início e hora de fim. Duas reuniões ao mesmo tempo precisam de salas diferentes, e uma sala que fica livre às 11 pode ser usada às 11. Quantas salas são necessárias?

resolucao:
1. **A ordem natural:** olhar as reuniões pela hora de início.
2. **A pergunta em cada uma:** alguma sala já ficou livre? Basta olhar a que fica livre **primeiro**. Se nem ela está livre, nenhuma está.
3. **O heap** guarda a hora em que cada sala fica livre. O topo é a primeira.
4. **Se está livre,** ela é reaproveitada: sai a hora velha e entra a nova. Se não está, entra uma sala a mais.

```python
from heapq import heappush, heappop

def salas(reunioes):
    livres = []
    for inicio, fim in sorted(reunioes):
        if livres and livres[0] <= inicio:
            heappop(livres)
        heappush(livres, fim)
    return len(livres)

dia = [(9, 12), (10, 11), (11, 13),
       (11, 12), (14, 15)]
print(salas(dia))
```

```saida
3
```

| Reunião | 1ª livre | Sala | No heap |
| 9 às 12 | nenhuma | nova | 12 |
| 10 às 11 | às 12 | nova | 11, 12 |
| 11 às 12 | às 11 | a mesma | 12, 12 |
| 11 às 13 | às 12 | nova | 12, 12, 13 |
| 14 às 15 | às 12 | a mesma | 12, 13, 15 |

O heap nunca diminui, porque cada reunião tira no máximo uma hora e sempre põe outra. Por isso o tamanho no fim é a resposta.
:::

## Resumo {#resumo}

- Heap dá o menor de um grupo que muda: entrar e sair custam $O(\log n)$, e olhar custa $O(1)$.
- A regra: ninguém é maior que os que estão abaixo. Só o topo tem lugar garantido.
- No Python: `heappush`, `heappop`, `heapify` e `heap[0]`, em uma lista comum.
- Para o maior, guarde com o sinal trocado.
- Com prioridade: `(prioridade, ordem, coisa)`. A ordem resolve os empates.
- Se nada entra depois, ordenar é mais simples.

## Fontes {#fontes}

- Documentação do Python em português, módulo `heapq`, com as notas sobre fila de prioridade. [Ler](https://docs.python.org/pt-br/3/library/heapq.html)
- Antti Laaksonen, *Competitive Programmer's Handbook*, seção 4.5, Other structures, parte Priority queue, página 43. [Livro](https://cses.fi/book/book.pdf)
- Pat Morin, *Open Data Structures*, seção 10.1, BinaryHeap: An Implicit Binary Tree. [Ler](https://opendatastructures.org/ods-python/10_1_BinaryHeap_Implicit_Bi.html)
- MIT 6.006, primavera de 2020, aula 8, Binary Heaps. [Notas de aula](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)
