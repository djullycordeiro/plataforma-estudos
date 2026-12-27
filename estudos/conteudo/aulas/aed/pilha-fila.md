---
de: AED
assunto: Pilha, fila e deque
resumo: Três jeitos de decidir quem sai primeiro, como escrever cada um por dentro e como justificar a escolha.
conferida: 2026-12-26
---

## Quem sai primeiro? {#problema}

Em um restaurante há duas esperas. Os **pratos** limpos ficam um em cima do outro: quem pega um prato leva o último que foi posto. As **pessoas** no caixa esperam em fila: é atendido quem chegou antes.

As duas guardam coisas e entregam uma de cada vez. A única diferença é **quem sai primeiro**. Em um programa, essa escolha muda tudo: ninguém aceitaria uma fila de banco que atende quem acabou de chegar.

## Três regras {#regras}

São três [tipos abstratos](aed/tad#tad), e cada um proíbe alguma coisa. A proibição é a graça: com menos liberdade, há menos o que errar, e as operações ficam rápidas.

| Estrutura | Regra | Exemplo |
|---|---|---|
| **pilha** | entra e sai pela mesma ponta: sai o **mais novo** | o Ctrl+Z |
| **fila** | entra por uma ponta e sai pela outra: sai o **mais antigo** | a impressora |
| **deque** | entra e sai pelas duas pontas | os últimos 10 acessos |

Os livros usam duas siglas em inglês: a pilha é **LIFO**, o último a entrar é o primeiro a sair, e a fila é **FIFO**, o primeiro a entrar é o primeiro a sair.

## Pilha {#pilha}

::: conceito Pilha {#tad-pilha}
```python
empilhar(x)     # põe no topo
desempilhar()   # tira do topo e devolve
topo()          # olha sem tirar
vazia()         # diz se não há nada
```
representa: Uma coleção em que só se mexe no topo.
letras:
- `empilhar` | em inglês, push
- `desempilhar` | em inglês, pop. Em pilha vazia, é erro: teste antes
- `topo` | em inglês, peek ou top
usar: Quando o mais recente precisa ser resolvido antes dos outros: desfazer, voltar, abrir e fechar parênteses.
condicoes: Se alguma vez você precisa do que está embaixo, não é uma pilha.
reconhecer: “O último adicionado”, “desfazer”, “na ordem inversa”.
relacoes: As chamadas de uma função recursiva ficam em uma [pilha](aed/recursao#pilha). Trocar a recursão por um laço é criar essa pilha à mão.
:::

**Por dentro**, há dois motores bons. Com uma lista do Python, o topo é o **fim** da lista: `append` e `pop` são $O(1)$. Com uma [lista encadeada](aed/listas), o topo é o **início**, onde inserir e tirar não exige andar:

```python
class No:
    def __init__(self, valor, abaixo):
        self.valor = valor
        self.abaixo = abaixo

class Pilha:
    def __init__(self):
        self._topo = None

    def vazia(self):
        return self._topo is None

    def empilhar(self, valor):
        self._topo = No(valor, self._topo)

    def desempilhar(self):
        if self.vazia():
            raise IndexError("pilha vazia")
        valor = self._topo.valor
        self._topo = self._topo.abaixo
        return valor

p = Pilha()
for prato in ["azul", "verde", "branco"]:
    p.empilhar(prato)
print(p.desempilhar(), p.desempilhar())
```
```saida
branco verde
```

## Fila {#fila}

::: conceito Fila {#tad-fila}
```python
enfileirar(x)   # entra no fim
desenfileirar() # sai da frente e devolve
frente()        # olha sem tirar
vazia()         # diz se não há nada
```
representa: Uma coleção que devolve as coisas na ordem em que elas chegaram.
letras:
- `enfileirar` | em inglês, enqueue
- `desenfileirar` | em inglês, dequeue. Em fila vazia, é erro
- `frente` | quem está esperando há mais tempo
usar: Quando a ordem de chegada importa, ou quando alguém produz e outro consome em ritmos diferentes.
condicoes: Ninguém passa na frente. Se há prioridade, a estrutura é outra, o [heap](algoritmos/heap).
reconhecer: “Na ordem em que chegam”, “o primeiro pedido”, “aguardando”.
relacoes: É o motor da [busca em largura](aed/grafos#bfs).
:::

Uma lista do Python é um motor **ruim** para a fila. `pop(0)` tira o primeiro, e todos os outros andam uma casa: $O(n)$ em cada saída. Há três saídas melhores.

**Lista encadeada com duas setas.** Guarde o início e o fim. Tire do início e ponha no fim, sem andar: as duas em $O(1)$. Só não se esqueça de que, quando sai o último, o fim também vira `None`.

**Vetor circular.** Use um vetor de tamanho fixo e faça a fila **dar a volta**. Ninguém anda: quem anda é a marca da frente.

![Um vetor de seis posições. A frente está na posição 4. A fila ocupa as posições 4, 5, 0 e 1, dando a volta](circular-vetor.svg "Depois da posição 5 vem a 0. O próximo entra na posição 2.")

::: formula Posição no vetor circular {#posicao}
$$ \text{posição} = (f + i) \bmod c $$
representa: Onde está, no vetor, o item que é o $i$-ésimo da fila.
letras:
- $f$ | a posição da frente
- $i$ | a ordem na fila, a partir de 0. Para o lugar de quem vai **entrar**, use o tamanho da fila
- $c$ | a capacidade, o tamanho do vetor
usar: Para enfileirar, escreva na posição de $i$ igual ao tamanho e some 1 ao tamanho. Para desenfileirar, leia a frente, faça $f = (f + 1) \bmod c$ e tire 1 do tamanho.
condicoes: Se o tamanho já é igual a $c$, a fila está cheia: é erro, ou é hora de copiar tudo para um vetor maior.
reconhecer: “Fila circular”, “vetor de tamanho fixo”.
relacoes: O resto da divisão faz a volta, como no relógio. É a [aritmética modular](algoritmos/modulo).
:::

**O deque do Python**, que já vem pronto. É a escolha para um programa de verdade.

::: confira
Uma fila circular tem capacidade 6, frente na posição 4 e tamanho 4. Em que posição entra o próximo? E quem é a frente depois de duas saídas?
resposta:
O próximo entra em $(4 + 4) \bmod 6 = 2$. Depois de duas saídas, a frente é $(4 + 2) \bmod 6 = 0$.
:::

## Deque {#deque}

**Deque** é a abreviação, em inglês, de “fila de duas pontas”, e se lê “deck”. Ele aceita entrar e sair pelos dois lados, tudo em $O(1)$. Por dentro, é uma lista [duplamente encadeada](aed/listas#dupla) ou um vetor circular.

```python
from collections import deque

d = deque([10, 20, 30])
d.append(40)        # entra no fim
d.appendleft(5)     # entra no início
print(d.pop(), d.popleft())
print(list(d))
```
```saida
40 5
[10, 20, 30]
```

O deque faz o papel da pilha e o da fila. Então por que não usar sempre ele? Porque dizer “é uma fila” avisa a quem lê o código o que **nunca** vai acontecer ali. Use a estrutura mais restrita que resolve.

::: cuidado Pegar do meio de um deque é lento
`d[0]` e `d[-1]` são $O(1)$. No meio, o deque precisa andar, e `d[i]` custa até $O(n)$. Se você precisa de muitos acessos por posição, volte para a lista.
:::

## Como escolher e justificar {#escolher}

Uma questão de escolha quase sempre pede a **justificativa**. Responda em três frases:

1. **A regra.** Quem precisa sair primeiro? O mais novo, o mais antigo, ou depende da ponta?
2. **As operações.** Quais o enunciado usa? Elas mexem só nas pontas?
3. **O custo.** Diga quanto cada uma custa na estrutura escolhida, e por que a alternativa seria pior.

A mesma situação muda de estrutura quando muda **uma palavra**: “mostrar a mensagem mais recente” pede uma pilha, e “responder às mensagens na ordem” pede uma fila.

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | A estrutura |
|---|---|
| desfazer, voltar, o mais recente | pilha |
| abrir e fechar, um dentro do outro | pilha |
| por ordem de chegada, atender, imprimir | fila |
| inserir ou tirar “no início **ou** no fim” | deque |
| guardar só os últimos $k$ | deque, tirando do outro lado |
| ir e voltar | duas pilhas |
| o mais urgente | nenhuma das três: [heap](algoritmos/heap) |

A aula de [pilha e fila](algoritmos/pilha-e-fila) da trilha de Algoritmos mostra problemas de prova técnica que usam as duas.

## Exemplos resolvidos {#exemplos}

::: exemplo Fechar o que se abriu
Escreva uma função que diz se os sinais `( )`, `[ ]` e `{ }` de um texto estão bem fechados.
resolucao:
1. **A regra.** O sinal que fecha tem que combinar com o **último** que abriu e ainda não fechou. O mais recente primeiro: pilha.
2. **O laço.** Se abre, empilhe. Se fecha, desempilhe e compare.
3. **Dois erros escondidos.** Fechar com a pilha vazia, e terminar com alguma coisa ainda na pilha.

```python
def bem_fechado(texto):
    par = {")": "(", "]": "[", "}": "{"}
    pilha = []
    for letra in texto:
        if letra in "([{":
            pilha.append(letra)
        elif letra in par:
            if not pilha:
                return False
            if pilha.pop() != par[letra]:
                return False
    return not pilha

for t in ["f(a[i])", "(]", "(()", "())"]:
    print(t, bem_fechado(t))
```
```saida
f(a[i]) True
(] False
(() False
()) False
```

Cada letra entra e sai no máximo uma vez: $O(n)$. Contar quantos abrem e quantos fecham não basta: `(]` e `)(` passariam.
:::

::: exemplo Voltar e avançar
Um navegador tem os botões de voltar e avançar. Que estruturas guardam o histórico? O que acontece quando você volta duas páginas e abre um endereço novo?
resolucao:
1. **Voltar** leva à página mais recente: pilha.
2. **Avançar** leva à última de que você voltou: outra pilha.
3. **Cada botão** passa a página atual de uma para a outra.
4. **Endereço novo.** A página atual vai para a pilha de voltar, e a de avançar é **esvaziada**: aquele futuro não existe mais.

```python
class Navegador:
    def __init__(self, pagina):
        self.atual = pagina
        self._antes = []
        self._depois = []

    def abrir(self, pagina):
        self._antes.append(self.atual)
        self._depois.clear()
        self.atual = pagina

    def voltar(self):
        if self._antes:
            self._depois.append(self.atual)
            self.atual = self._antes.pop()

    def avancar(self):
        if self._depois:
            self._antes.append(self.atual)
            self.atual = self._depois.pop()

n = Navegador("início")
for p in ["notícias", "mapa"]:
    n.abrir(p)
n.voltar(); n.voltar(); n.avancar()
print(n.atual)
n.abrir("clima"); n.avancar()
print(n.atual)
```
```saida
notícias
clima
```

Voltar e avançar são $O(1)$. O último `avancar` não fez nada, como deveria.
:::

::: exemplo A fila que dá a volta
Uma fila circular de capacidade 4 começa vazia, com a frente em 0. Mostre o vetor depois de: entra A, entra B, entra C, sai, sai, entra D, entra E.
resolucao:
1. **Entram A, B e C** nas posições 0, 1 e 2. Frente 0, tamanho 3.
2. **Saem A e B.** Nada é apagado: a frente anda para 2, e o tamanho cai para 1.
3. **Entra D** em $(2 + 1) \bmod 4 = 3$. Tamanho 2.
4. **Entra E** em $(2 + 2) \bmod 4 = 0$. Tamanho 3. Ele foi escrito em cima do A, que já não valia.

O vetor é `[E, B, C, D]`, com frente 2 e tamanho 3. A fila de verdade é C, D, E. O B que aparece é lixo: só vale o que está entre a frente e o tamanho.
:::

::: exemplo Três situações, três respostas
Escolha a estrutura e justifique: (a) uma central de atendimento; (b) um editor que precisa conferir se toda tag de uma página foi fechada; (c) um site que mostra os 5 produtos vistos por último.
resolucao:
**(a) Fila.** Quem espera há mais tempo sai primeiro. Entrar no fim e sair da frente custam $O(1)$ com deque. Com uma lista comum, cada saída seria $O(n)$.

**(b) Pilha.** A tag que fecha combina com a última que abriu. Empilhar e desempilhar custam $O(1)$, e a página toda, $O(n)$.

**(c) Deque.** Cada produto visto entra em uma ponta. Se passar de 5, o mais antigo sai pela **outra**. Uma pilha não alcança o mais antigo, e uma fila mostraria na ordem contrária. Em Python, `deque(maxlen=5)` já joga fora o que sobra.
:::

## Resumo {#resumo}

- Pilha: sai o mais novo. Fila: sai o mais antigo. Deque: as duas pontas.
- Pilha com lista: `append` e `pop`, tudo $O(1)$. Com lista encadeada: o topo é o início.
- Fila com `pop(0)` é $O(n)$. Use deque, duas setas ou vetor circular.
- Vetor circular: $(f + i) \bmod c$. Quem anda é a frente, e não os dados.
- Ir e voltar: duas pilhas, e uma ação nova esvazia a segunda.
- Justifique com a regra, as operações e o custo.

## Fontes {#fontes}

- Morin, *Open Data Structures*, edição em Python: [1.2](https://opendatastructures.org/ods-python/1_2_Interfaces.html) (as interfaces de fila, pilha e deque) e [3.1](https://opendatastructures.org/ods-python/3_1_SLList_Singly_Linked_Li.html) (as duas com lista encadeada).
- Sedgewick e Wayne, *Algorithms*, 4. ed., Addison-Wesley, 2011, [seção 1.3](https://algs4.cs.princeton.edu/13stacks/): pilhas e filas com vetor e com lista encadeada.
- Documentação do Python, [collections.deque](https://docs.python.org/pt-br/3/library/collections.html#deque-objects), que avisa do custo no meio, e o [uso de listas como pilhas](https://docs.python.org/pt-br/3/tutorial/datastructures.html#using-lists-as-stacks).
- Cormen, Leiserson, Rivest e Stein, *Algoritmos: teoria e prática*, 3. ed., Campus, 2012, seção 10.1 (pilhas e filas, com a fila circular).
