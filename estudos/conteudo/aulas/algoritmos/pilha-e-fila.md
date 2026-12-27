---
de: Algoritmos
assunto: Pilha e fila
resumo: Duas listas com regra de saída, e os problemas que ficam simples quando se escolhe a certa.
conferida: 2026-12-26
---

## Quem sai primeiro? {#problema}

Em uma **pilha** de pratos, o último que você pôs é o primeiro que você tira. Em uma **fila** de banco, quem chegou primeiro é atendido primeiro. As duas guardam coisas em ordem de chegada. A única diferença é **quem sai**.

Parece pouco para dar nome a uma estrutura. Mas repare no que se ganha: com uma lista comum, você precisa decidir a cada momento de onde tirar. Com a regra fixa, essa decisão some, e o código passa a dizer sozinho em que ordem as coisas acontecem.

![À esquerda, uma pilha com A, B e C: o C, último a entrar, sai por cima. À direita, uma fila com A, B e C: o A, primeiro a entrar, sai pela frente.](pilha-fila.svg "Os mesmos três itens, chegando na mesma ordem. Só muda quem sai.")

## Pilha: uma lista comum {#pilha}

No Python, a lista já faz tudo o que uma pilha precisa, desde que você mexa só **no fim** dela:

::: comando Pilha com lista {#lista-pilha}
```python
pilha = []
pilha.append("A")   # põe
pilha.append("B")
topo = pilha[-1]    # só olha
saiu = pilha.pop()  # tira
```
representa: Guarda itens e devolve sempre o que entrou por último.
letras:
- `append(x)` | Põe x em cima.
- `pilha[-1]` | Olha o de cima sem tirar.
- `pop()` | Tira o de cima e devolve.
- `if pilha` | Verdadeiro quando há pelo menos um item.
usar: Quando o que começou por último precisa terminar primeiro: desfazer, voltar, fechar o que foi aberto.
condicoes: `pop()` e `pilha[-1]` em uma pilha vazia dão `IndexError`. Pergunte `if pilha` antes.
reconhecer: Você precisa voltar ao item **mais recente** que ainda não foi resolvido.
relacoes: As funções que chamam outras funções usam uma pilha por dentro. É por isso que [recursão](algoritmos/recursao) e pilha resolvem os mesmos problemas.
:::

Um exemplo do dia a dia é o botão de desfazer. Cada ação vai para a pilha, e desfazer tira a última. Aqui, o sinal `<` apaga a letra anterior:

```python
def digitar(teclas):
    texto = []
    for t in teclas:
        if t != "<":
            texto.append(t)
        elif texto:
            texto.pop()
    return "".join(texto)

print(digitar("cassa<<a"))
print(digitar("<<oi"))
```

```saida
casa
oi
```

O `elif texto` cuida de quem aperta apagar sem nada escrito.

## Fila: use deque {#fila}

Na fila, os itens entram em uma ponta e saem na outra. Uma lista até faz isso com `pop(0)`, mas é lento. Ao tirar o primeiro, o Python empurra **todos os outros** uma posição para trás. Com 200.000 pessoas na fila, atender todas custa bilhões de movimentos.

O `deque` (lê-se “déque”) foi feito para mexer nas duas pontas com a mesma facilidade:

::: comando Fila com deque {#deque}
```python
from collections import deque

fila = deque()
fila.append("A")       # chega
fila.append("B")
primeiro = fila[0]     # só olha
saiu = fila.popleft()  # atende
```
representa: Guarda itens e devolve sempre o que está esperando há mais tempo.
letras:
- `deque()` | Cria a fila vazia. `deque(lista)` já começa com os itens da lista.
- `append(x)` | Põe x no fim da fila.
- `popleft()` | Tira o primeiro e devolve.
- `fila[0]` | Olha o primeiro sem tirar.
usar: Quando a ordem de chegada precisa ser respeitada, ou quando os itens velhos vão perdendo a validade.
condicoes: Olhar o meio, como `fila[5000]`, é lento. Para isso, use lista. `popleft()` em uma fila vazia dá `IndexError`.
reconhecer: “Por ordem de chegada”, “um de cada vez”, “os mais antigos saem”.
relacoes: É a peça central da [BFS](algoritmos/bfs), que visita primeiro quem foi descoberto primeiro.
:::

| Operação | Lista | deque |
| pôr no fim | $O(1)$ | $O(1)$ |
| tirar do fim | $O(1)$ | $O(1)$ |
| tirar do começo | $O(n)$ | $O(1)$ |
| olhar uma posição do meio | $O(1)$ | $O(n)$ |

## Uma pilha de candidatos {#candidatos}

Este é o uso menos óbvio e o que mais ajuda em prova. Pergunta: **para cada dia, qual foi a última temperatura mais baixa que a dele, antes dele?**

O jeito direto olha para trás a partir de cada dia: $O(n^2)$. Mas nem todo dia do passado ainda importa. Se hoje fez 5 graus, os dias anteriores com 7 e com 9 **nunca mais serão resposta**: o 5 é mais baixo e está mais perto de quem vier depois. Eles podem ser esquecidos.

Então guarde em uma pilha só os candidatos que ainda podem ser resposta:

```python
def ultima_menor(temps):
    pilha, respostas = [], []
    for t in temps:
        while pilha and pilha[-1] >= t:
            pilha.pop()
        if pilha:
            respostas.append(pilha[-1])
        else:
            respostas.append(None)
        pilha.append(t)
    return respostas

print(ultima_menor([4, 7, 9, 5, 6, 3]))
```

```saida
[None, 4, 7, 4, 5, None]
```

| Dia | Saem da pilha | Resposta | Pilha depois |
| 4 | ninguém | nenhuma | 4 |
| 7 | ninguém | 4 | 4, 7 |
| 9 | ninguém | 7 | 4, 7, 9 |
| 5 | 9 e 7 | 4 | 4, 5 |
| 6 | ninguém | 5 | 4, 5, 6 |
| 3 | 6, 5 e 4 | nenhuma | 3 |

A pilha está sempre em ordem crescente, do fundo para o topo. Quem quebraria essa ordem é justamente quem expulsa os outros. E o custo é $O(n)$, mesmo com um `while` dentro do `for`: cada item entra uma vez e sai no máximo uma vez.

::: cuidado Guardar o valor ou a posição?
Se a pergunta é “há quantos dias?” ou “em que posição?”, o valor não basta. Guarde a **posição** na pilha e compare com `lista[pilha[-1]]`. Da posição se chega ao valor. Do valor não se volta à posição.
:::

::: confira
Os itens 1, 2 e 3 entram nesta ordem, e é permitido tirar a qualquer momento, até no meio das entradas. Com uma pilha, dá para eles saírem na ordem 3, 1, 2?
resposta:
Não. Para o 3 sair primeiro, os três já precisam ter entrado, e a pilha é 1, 2, 3, com o 3 em cima. Tirando o 3, o topo é o 2. O 1 só sai depois dele. Com uma fila, a única ordem possível é 1, 2, 3.
:::

## Como reconhecer na questão {#reconhecer}

- **Coisas que abrem e fecham,** uma dentro da outra: pilha. A última que abriu é a primeira que tem de fechar.
- **“Desfazer”, “voltar”, “o mais recente”:** pilha.
- **“O próximo maior”, “o anterior menor”, “até quando ninguém passa”:** pilha de candidatos.
- **“Por ordem de chegada”, “rodada”, “cada um volta para o fim”:** fila.
- **“Nos últimos 60 segundos”, “os 10 mais recentes”:** fila em que os velhos saem.
- **“O mais urgente primeiro”** não é nenhuma das duas: é um [heap](algoritmos/heap).

## Exemplos resolvidos {#exemplos}

::: exemplo A calculadora sem parênteses
Algumas calculadoras recebem a conta com o sinal **depois** dos números. `3 4 +` é 3 + 4, e `3 4 + 2 *` é (3 + 4) × 2. Calcule uma conta escrita assim, com números inteiros e os sinais `+`, `-` e `*`.

resolucao:
1. **O que cada sinal usa:** os **dois números mais recentes** que ainda não foram usados. “Mais recente” é pilha.
2. **Número:** vai para a pilha.
3. **Sinal:** tira dois, calcula e põe o resultado de volta, porque ele pode ser usado pelo próximo sinal.
4. **A ordem importa na subtração:** o primeiro que sai é o da **direita**. Em `9 5 -`, sai o 5 e depois o 9, e a conta é 9 − 5.

```python
def calcular(conta):
    pilha = []
    for parte in conta.split():
        if parte not in "+-*":
            pilha.append(int(parte))
            continue
        b = pilha.pop()
        a = pilha.pop()
        if parte == "+":
            pilha.append(a + b)
        elif parte == "-":
            pilha.append(a - b)
        else:
            pilha.append(a * b)
    return pilha[0]

print(calcular("3 4 + 2 *"))
print(calcular("9 5 - 2 6 * +"))
```

```saida
14
16
```

Na segunda conta: 9 − 5 = 4, depois 2 × 6 = 12, depois 4 + 12 = 16. O 4 ficou esperando na pilha até ser preciso.
:::

::: exemplo Acessos nos últimos 60 segundos
Um site recebe acessos, cada um com o instante em segundos, em ordem. A cada acesso, diga quantos aconteceram nos últimos 60 segundos, contando o atual.

resolucao:
1. **Quem perde a validade:** sempre os mais **antigos**. Entra no fim, sai do começo: fila.
2. **A cada acesso:** entra o novo. Depois saem todos os que ficaram 60 segundos ou mais para trás.
3. **A resposta** é o tamanho da fila.
4. **O custo:** cada acesso entra uma vez e sai uma vez. O total é $O(n)$.

```python
from collections import deque

def recentes(instantes):
    fila = deque()
    saida = []
    for agora in instantes:
        fila.append(agora)
        while fila[0] <= agora - 60:
            fila.popleft()
        saida.append(len(fila))
    return saida

acessos = [10, 20, 65, 70, 81, 200]
print(recentes(acessos))
```

```saida
[1, 2, 3, 3, 3, 1]
```

Aos 70 segundos, o acesso do instante 10 sai, porque 70 − 60 = 10. O `while` nunca esvazia a fila: o acesso que acabou de entrar está sempre dentro do prazo.
:::

## Resumo {#resumo}

- **Pilha:** sai o último que entrou. No Python, lista com `append` e `pop`.
- **Fila:** sai o primeiro que entrou. No Python, `deque` com `append` e `popleft`.
- `lista.pop(0)` custa $O(n)$. Não faça fila com lista.
- Pilha de candidatos: jogue fora quem nunca mais será resposta. Cada item entra e sai uma vez, então é $O(n)$.
- Antes de olhar ou tirar, confira se não está vazia.

## Fontes {#fontes}

- Antti Laaksonen, *Competitive Programmer's Handbook*, seção 4.5, Other structures, páginas 42 e 43, e 8.2, Nearest smaller elements, páginas 79 e 80. [Livro](https://cses.fi/book/book.pdf)
- Documentação do Python em português, tutorial, seção 5.1.1, listas como pilhas, e 5.1.2, listas como filas. [Ler](https://docs.python.org/pt-br/3/tutorial/datastructures.html#using-lists-as-stacks)
- Documentação do Python em português, `collections.deque`. [Ler](https://docs.python.org/pt-br/3/library/collections.html#deque-objects)
- MIT 6.006, primavera de 2020, aula 2, Data Structures. [Notas de aula](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)
