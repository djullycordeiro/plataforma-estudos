---
de: AED
assunto: Listas encadeadas
resumo: Como guardar uma sequência em pedaços soltos ligados por setas, e como mexer nela sem perder nenhum.
conferida: 2026-12-26
---

## A caça ao tesouro {#problema}

Em uma caça ao tesouro, cada pista diz onde está a próxima. Você só precisa decorar a primeira. Quer pôr uma pista nova no meio? Mude o que está escrito em uma só: a anterior passa a apontar para a nova, e a nova, para a seguinte.

Compare com uma prateleira de caixas numeradas, uma ao lado da outra. Ir direto à caixa 7 é fácil. Mas, para pôr uma caixa no começo, todas as outras têm que andar uma posição.

A lista do Python é a prateleira. A **lista encadeada** é a caça ao tesouro.

## O nó {#no}

Cada pista é um **nó**. Ele guarda duas coisas: um valor e o lugar do próximo nó. O último não tem próximo, e isso se marca com `None`.

![Três nós em fila. O nome início aponta para o primeiro, cada um aponta para o seguinte, e o último aponta para None](nos.svg "Quem segura a lista inteira é só o nome início.")

```python
class No:
    def __init__(self, valor):
        self.valor = valor
        self.proximo = None

inicio = No("café")
inicio.proximo = No("pão")
inicio.proximo.proximo = No("leite")

print(inicio.valor)
print(inicio.proximo.valor)
```
```saida
café
pão
```

Uma variável em Python não guarda o nó, e sim o **endereço** dele. É por isso que `proximo` funciona como uma seta: ele guarda o endereço de outro nó.

::: conceito Lista encadeada {#lista}
```python
atual = inicio
while atual is not None:
    usar(atual.valor)
    atual = atual.proximo
```
representa: Uma sequência de nós em que cada um sabe onde está o próximo. O laço acima passa por todos.
letras:
- `inicio` | a seta para o primeiro nó. Se ela se perde, a lista toda se perde
- `atual` | uma seta que anda. Mexer nela não muda a lista
- `atual.proximo` | a seta que sai de um nó. Mexer nela **muda** a lista
- `None` | o fim
usar: Quando se insere e se tira muito, em lugares que você já tem na mão, e quase nunca se pede “o sétimo”.
condicoes: Só se anda para a frente, um nó de cada vez.
reconhecer: “Lista encadeada”, “ligada”, “cada nó aponta para o próximo”, uma classe com `next`.
relacoes: É um dos motores possíveis de um [TAD](aed/tad#dois-motores). Com ela se fazem [pilhas e filas](aed/pilha-fila), e as [tabelas hash](aed/hash#encadeamento) têm várias dentro.
:::

## Inserir {#inserir}

**No início** é o caso mais fácil. O novo aponta para o antigo primeiro, e só depois vira o início:

```python
novo = No("suco")
novo.proximo = inicio
inicio = novo
```

**No meio**, depois de um nó que você já tem, são duas setas:

![Antes, o nó A aponta para B. Depois, o novo aponta para B, marcado com 1, e A aponta para o novo, marcado com 2](inserir.svg "Primeiro a seta 1, depois a 2.")

```python
novo.proximo = atual.proximo   # 1
atual.proximo = novo           # 2
```

::: cuidado A ordem das duas setas
Se você fizer a 2 antes da 1, `atual.proximo` já é o próprio `novo`. A linha seguinte faz o novo apontar **para si mesmo**. O resto da lista se perde, e o laço que percorre nunca termina. A regra: ligue o novo primeiro, e só depois solte o antigo.
:::

**No fim**, é preciso andar até o último nó, aquele em que `proximo` é `None`. E há um caso especial: se a lista está **vazia**, não há último, e o novo vira o início.

## Remover {#remover}

Para tirar um nó, faça o **anterior** pular por cima dele: `anterior.proximo = atual.proximo`. Então o laço de busca precisa lembrar de dois nós, o atual e o de trás:

```python
class No:
    def __init__(self, valor, proximo=None):
        self.valor = valor
        self.proximo = proximo

def remover(inicio, valor):
    anterior, atual = None, inicio
    while atual is not None:
        if atual.valor == valor:
            break
        anterior, atual = atual, atual.proximo
    if atual is None:          # não achou
        return inicio
    if anterior is None:       # é o primeiro
        return atual.proximo
    anterior.proximo = atual.proximo
    return inicio

def mostrar(inicio):
    valores = []
    while inicio is not None:
        valores.append(inicio.valor)
        inicio = inicio.proximo
    print(valores)

lista = No("a", No("b", No("c")))
lista = remover(lista, "b")
mostrar(lista)
lista = remover(lista, "a")
mostrar(lista)
```
```saida
['a', 'c']
['c']
```

A função devolve o início porque ele pode mudar. Em toda função de lista encadeada, teste estes quatro casos antes de entregar:

1. a lista está **vazia**;
2. a lista tem **um nó só**;
3. o alvo é o **primeiro**;
4. o alvo é o **último**, ou não existe.

É neles que mora quase todo erro.

## Quanto custa {#custo}

| Operação | Lista do Python | Encadeada |
|---|---|---|
| pegar o item de número $i$ | $O(1)$ | $O(n)$, tem que andar |
| inserir no início | $O(n)$, todos andam | $O(1)$ |
| inserir depois de um nó que você já tem | $O(n)$ | $O(1)$ |
| procurar um valor | $O(n)$ | $O(n)$ |

Na prática, a lista do Python ganha na maioria das vezes: ocupa menos memória e lê mais rápido. A encadeada vale quando o trabalho é inserir e tirar nas pontas, ou perto de um nó já conhecido.

::: confira
Alguém diz: “inserir no meio de uma lista encadeada é $O(1)$”. Está certo?
resposta:
**Só pela metade.** Mudar as duas setas é $O(1)$. Mas, se você só sabe a posição ou o valor, precisa **chegar** até lá, e isso é $O(n)$. O $O(1)$ vale quando o nó já está na mão.
:::

## Duas setas em cada nó {#dupla}

Na lista **duplamente encadeada**, cada nó também sabe quem vem antes. Dá para andar nos dois sentidos, e dá para tirar um nó sem procurar o anterior, porque ele mesmo diz quem é:

```python
no.anterior.proximo = no.proximo
no.proximo.anterior = no.anterior
```

O preço é uma seta a mais por nó, e o dobro de setas para acertar. Inserir um nó entre dois vizinhos passa a ter **quatro**: duas do novo e uma de cada vizinho.

## Sem fim: a lista circular {#circular}

Na lista **circular**, o último nó aponta para o primeiro, em vez de `None`. Serve para tudo que dá voltas: as músicas no modo repetir, a vez de cada pessoa em um jogo.

![Três nós em roda, cada um com uma seta para o próximo e uma para o anterior](circular.svg "Circular e duplamente encadeada: não existe None em lugar nenhum.")

Sem `None`, a condição de parada muda. Pare quando **voltar ao começo**, e teste isso só depois de andar, ou o laço termina antes de começar:

```python
atual = inicio
while True:
    usar(atual.valor)
    atual = atual.proximo
    if atual is inicio:
        break
```

::: conceito Conferir uma lista circular dupla {#conferir}
```python
def certa(inicio):
    no = inicio
    while True:
        if no.proximo.anterior is not no:
            return False
        no = no.proximo
        if no is inicio:
            return True
```
representa: A regra que não pode ser quebrada: o vizinho da frente tem você como vizinho de trás.
letras:
- `no.proximo.anterior` | vá para a frente e olhe para trás: tem que dar em você
- `is not` | compara se é o **mesmo nó**, e não se o valor é igual
usar: Para achar o erro em um código pronto. Desenhe a lista depois de cada linha e teste a regra.
condicoes: A lista não pode estar vazia.
reconhecer: “O código está correto? Caso não, corrija.”
relacoes: Com **um nó só**, a regra obriga: ele aponta para si mesmo nos dois sentidos. É o caso que mais se esquece.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “insira no início” | o novo aponta para o início, depois vira o início |
| “insira no fim” | caso vazio à parte, e ande até o último |
| “remova o valor x” | duas setas que andam, a atual e a anterior |
| “duplamente encadeada” | conte as setas: quatro para inserir, duas para tirar |
| “circular” | pare ao voltar ao começo, e cuide do nó sozinho |
| “corrija o código” | desenhe os [quatro casos](#remover) e a [regra dos vizinhos](#conferir) |
| “lista ou lista encadeada?” | [a tabela de custos](#custo) |

## Exemplos resolvidos {#exemplos}

::: exemplo Virar a lista ao contrário
Escreva uma função que inverte uma lista encadeada, sem criar nós novos.
resolucao:
1. **A ideia.** Passe por cada nó e vire a seta dele para trás.
2. **O perigo.** Ao virar a seta, o caminho para a frente se perde. Guarde o seguinte **antes**.
3. **O código** usa três nomes:

```python
class No:
    def __init__(self, valor, proximo=None):
        self.valor = valor
        self.proximo = proximo

def inverter(inicio):
    anterior = None
    atual = inicio
    while atual is not None:
        seguinte = atual.proximo
        atual.proximo = anterior
        anterior = atual
        atual = seguinte
    return anterior

no = inverter(No(1, No(2, No(3))))
while no is not None:
    print(no.valor, end=" ")
    no = no.proximo
```
```saida
3 2 1 
```

No fim, `atual` é `None`, e quem ficou no último nó é `anterior`: é ele o novo início. A função passa uma vez por nó, $O(n)$, e com lista vazia devolve `None`, como deve.
:::

::: exemplo Uma playlist que repete
Guarde músicas em uma lista circular dupla, com duas operações: pôr no fim e tirar pelo nome.
resolucao:
1. **O nó nasce apontando para si mesmo.** Assim o caso do nó sozinho já começa certo.
2. **Pôr no fim.** O último é o anterior do primeiro, então não precisa andar. São quatro setas.
3. **Tirar.** Ande até achar, ou até voltar ao começo. Se era o único, a lista fica vazia. Se era o primeiro, o início passa para o próximo.

```python
class No:
    def __init__(self, valor):
        self.valor = valor
        self.anterior = self
        self.proximo = self

class Playlist:
    def __init__(self):
        self.inicio = None

    def por(self, valor):
        novo = No(valor)
        if self.inicio is None:
            self.inicio = novo
            return
        ultimo = self.inicio.anterior
        novo.anterior = ultimo
        novo.proximo = self.inicio
        ultimo.proximo = novo
        self.inicio.anterior = novo

    def tirar(self, valor):
        no = self.inicio
        if no is None:
            return False
        while no.valor != valor:
            no = no.proximo
            if no is self.inicio:
                return False
        if no.proximo is no:
            self.inicio = None
            return True
        no.anterior.proximo = no.proximo
        no.proximo.anterior = no.anterior
        if no is self.inicio:
            self.inicio = no.proximo
        return True

    def tocar(self, vezes):
        no, ordem = self.inicio, []
        for _ in range(vezes):
            ordem.append(no.valor)
            no = no.proximo
        return ordem

p = Playlist()
for musica in "ABC":
    p.por(musica)
print(p.tocar(5))
print(p.tirar("A"), p.tocar(4))
print(p.tirar("X"))
```
```saida
['A', 'B', 'C', 'A', 'B']
True ['B', 'C', 'B', 'C']
False
```

Pôr no fim é $O(1)$, sem andar. É a vantagem de ser circular e dupla ao mesmo tempo.
:::

::: exemplo Tirar todas as cópias
Este código deveria tirar todos os valores iguais a `x`. Com `[7, 7, 3]` e `x = 7`, ele erra. Onde?

```python
anterior, atual = None, inicio
while atual is not None:
    if atual.valor == x:
        if anterior is None:
            inicio = atual.proximo
        else:
            anterior.proximo = atual.proximo
    anterior = atual
    atual = atual.proximo
```
resolucao:
1. **Primeira volta.** `atual` é o primeiro 7. Não há anterior, então o início passa para o segundo 7. Certo.
2. **A linha seguinte** faz `anterior = atual`: o anterior vira o nó que **acabou de ser tirado**.
3. **Segunda volta.** O segundo 7 também sai, e o código muda `anterior.proximo`. Mas esse anterior já está fora da lista. O início continua no segundo 7, que não saiu.
4. **O conserto.** Só avance o anterior quando o nó **fica**: ponha `anterior = atual` dentro de um `else`.

A regra geral: `anterior` precisa ser sempre um nó que ainda está na lista.
:::

::: exemplo Manter em ordem
Uma lista encadeada está em ordem crescente. Como inserir um valor no lugar certo? Quanto custa?
resolucao:
1. **Onde ele entra.** Antes do primeiro nó que seja maior ou igual a ele.
2. **Os casos.** Lista vazia, ou valor menor que o primeiro: o novo vira o início. Senão, ande enquanto o **próximo** existir e for menor.
3. **O código:**

```python
class No:
    def __init__(self, valor, proximo=None):
        self.valor = valor
        self.proximo = proximo

def inserir_em_ordem(inicio, valor):
    if inicio is None or valor <= inicio.valor:
        return No(valor, inicio)
    atual = inicio
    while (atual.proximo is not None
           and atual.proximo.valor < valor):
        atual = atual.proximo
    atual.proximo = No(valor, atual.proximo)
    return inicio

lista = None
for v in [5, 2, 9, 7]:
    lista = inserir_em_ordem(lista, v)
while lista is not None:
    print(lista.valor, end=" ")
    lista = lista.proximo
```
```saida
2 5 7 9 
```

Cada inserção é $O(n)$, por causa da caminhada. Olhar para o **próximo**, e não para o atual, evita precisar de um segundo nome para o anterior.
:::

## Resumo {#resumo}

- Um nó guarda um valor e a seta para o próximo. Quem segura a lista é o `inicio`.
- Mexer em `atual` só anda. Mexer em `atual.proximo` muda a lista.
- Inserir: ligue o novo primeiro, depois solte o antigo.
- Remover: o anterior pula por cima. Se for o primeiro, muda o início.
- Dupla: cada nó conhece os dois vizinhos. Circular: não há `None`, e o nó sozinho aponta para si.
- Teste sempre: vazia, um nó só, primeiro, último.
- Mudar setas é $O(1)$. Chegar até o lugar é $O(n)$.

## Fontes {#fontes}

- Morin, *Open Data Structures*, edição em Python, seções [3.1](https://opendatastructures.org/ods-python/3_1_SLList_Singly_Linked_Li.html) (lista encadeada, com pilha e fila) e [3.2](https://opendatastructures.org/ods-python/3_2_DLList_Doubly_Linked_Li.html) (duplamente encadeada, que ali é circular, com um nó de apoio).
- Sedgewick e Wayne, *Algorithms*, 4. ed., Addison-Wesley, 2011, [seção 1.3](https://algs4.cs.princeton.edu/13stacks/), com as operações em desenhos e exercícios sobre listas.
- MIT 6.006, primavera de 2020, aula 2, Data Structures, que compara o vetor e a lista encadeada. [Notas de aula](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)
- Cormen, Leiserson, Rivest e Stein, *Algoritmos: teoria e prática*, 3. ed., Campus, 2012, seção 10.2 (listas ligadas).
