---
de: Algoritmos
assunto: Recursão
resumo: Como resolver um problema grande pedindo ajuda para uma versão menor dele mesmo, em Python.
conferida: 2026-12-26
---

## Uma caixa dentro da outra {#problema}

Você tem uma lista com números e outras listas dentro dela, que por sua vez podem ter listas dentro: `[3, [5, 2], [1, [4, 6]]]`. Quanto dá a soma de tudo?

Com laços, seria preciso um `for` para cada nível, e você não sabe quantos níveis há. Mas veja como é fácil explicar para uma pessoa: “some os números. Se achar uma lista, **faça a mesma coisa com ela** e some o resultado”.

```python
def somar(caixa):
    total = 0
    for item in caixa:
        if isinstance(item, list):
            total += somar(item)
        else:
            total += item
    return total

print(somar([3, [5, 2], [1, [4, 6]]]))
```

```saida
21
```

A função `somar` chama a si mesma. Isso é **recursão**: resolver um problema usando a solução de um problema igual, só que menor. `isinstance(item, list)` pergunta se o item é uma lista.

## As duas partes {#partes}

::: conceito Função recursiva {#forma}
```python
def fatorial(n):
    if n == 0:
        return 1
    return n * fatorial(n - 1)
```
representa: Uma função que se chama com um pedido menor, até chegar a um tão pequeno que a resposta é imediata.
letras:
- `if n == 0: return 1` | O **caso base**: responde na hora, sem chamar ninguém.
- `fatorial(n - 1)` | O **caso que chama de novo**, sempre com algo menor.
- `n * …` | O que esta chamada acrescenta à resposta que recebeu.
usar: Quando o problema contém cópias menores dele mesmo: pastas dentro de pastas, escolhas depois de escolhas.
condicoes: Toda chamada precisa chegar mais perto do caso base. Se isso falha uma vez, a função não termina.
reconhecer: Você consegue dizer “se eu já soubesse a resposta para um menor, a deste seria…”.
relacoes: A aula de Estrutura de Dados mostra [a pilha de chamadas](aed/recursao#ideia) desenhada, passo a passo.
:::

`fatorial(4)` é 4 × 3 × 2 × 1 = 24. O fatorial de 0 vale 1 por definição, e é ele que faz a conta fechar: `fatorial(1)` é 1 × 1.

## Confie na chamada menor {#confiar}

O erro de quem começa é tentar acompanhar todas as chamadas na cabeça. Não faça isso. Escreva a função **como se a chamada menor já funcionasse**. São três perguntas:

1. **Qual é o menor caso**, em que a resposta é óbvia?
2. **Se alguém me der a resposta** de um caso um pouco menor, o que falta para a do meu?
3. **Cada chamada chega mais perto** do menor caso?

Exemplo: inverter um texto. O menor caso é o texto vazio, que invertido é ele mesmo. Se alguém me der o resto invertido, falta pôr a primeira letra **no fim**. E o resto é sempre uma letra mais curto.

```python
def inverter(texto):
    if texto == "":
        return ""
    resto = inverter(texto[1:])
    return resto + texto[0]

print(inverter("amor"))
```

```saida
roma
```

Se a resposta às três perguntas está certa, a função está certa. O menor caso funciona. O de 1 letra usa o de 0, então funciona. O de 2 usa o de 1, e assim por diante.

## Ida e volta {#por-dentro}

Quando `fatorial(3)` chama `fatorial(2)`, ela **para no meio** e fica esperando a resposta para multiplicar. As chamadas em espera se empilham, e a última que começou é a primeira que termina, como em uma [pilha](algoritmos/pilha-e-fila#pilha).

| Na ida | Na volta |
| `fatorial(3)` espera `fatorial(2)` | recebe 2 e devolve 3 × 2 = 6 |
| `fatorial(2)` espera `fatorial(1)` | recebe 1 e devolve 2 × 1 = 2 |
| `fatorial(1)` espera `fatorial(0)` | recebe 1 e devolve 1 × 1 = 1 |
| `fatorial(0)` não espera ninguém | devolve 1 |

Leia a primeira coluna de cima para baixo e a segunda de baixo para cima. O que se escreve **antes** da chamada acontece na ida. O que se escreve **depois** dela acontece na volta, em ordem contrária.

::: cuidado O Python para perto de 1.000 chamadas
Cada chamada em espera ocupa memória. Para proteger o computador, o Python interrompe com `RecursionError` quando há umas 1.000 chamadas, uma dentro da outra. `fatorial(5000)` não funciona. Dá para aumentar o limite com `sys.setrecursionlimit`, mas um valor alto demais pode derrubar o programa. Se a profundidade pode ser grande, troque a recursão por um laço, com uma pilha sua se for preciso.
:::

## Recursão que experimenta opções {#opcoes}

Aqui a recursão mostra para que serve. Pense em um problema em que cada passo tem **várias escolhas**, e cada escolha abre outras. Um laço para cada passo não funciona, porque o número de passos varia. Com recursão, cada chamada cuida de **um passo** e passa o resto adiante.

Exemplo: escreva todas as sequências de n lançamentos de moeda, cara (C) ou coroa (K), em que não há duas caras seguidas.

```python
def lances(n, feito):
    if len(feito) == n:
        print(feito)
        return
    if not feito.endswith("C"):
        lances(n, feito + "C")
    lances(n, feito + "K")

lances(3, "")
```

```saida
CKC
CKK
KCK
KKC
KKK
```

![Uma árvore de escolhas. Do começo saem C e K. De C sai só CK. De K saem KC e KK. No último nível há cinco sequências.](escolhas.svg "Cada nível é um passo. O ramo CC nunca é aberto, então tudo o que estaria abaixo dele é evitado.")

Cada chamada recebe o que já foi decidido, em `feito`, e tenta as opções do próximo passo. O caso base é “já decidi tudo”. Uma opção proibida simplesmente não é chamada, e com isso some um pedaço inteiro da árvore. O nome dessa técnica é **backtracking**: ir até o fim por um caminho, voltar um passo e tentar o outro.

::: cuidado Lista guardada não é cópia
Se você monta a resposta em uma **lista**, com `append` antes da chamada e `pop` depois, só existe uma lista, e ela continua mudando. Ao guardar um resultado, guarde uma cópia: `saida.append(lista[:])`. Sem isso, no fim todas as respostas aparecem iguais e vazias. Com texto o problema não existe, porque `feito + "C"` cria um texto novo.
:::

## Quanto custa {#custo}

Conte **quantas chamadas** acontecem e quanto cada uma trabalha.

- Uma chamada por vez, de n até 0: são n + 1 chamadas. O `fatorial` é $O(n)$.
- Duas chamadas por vez, cada uma com n − 1: o número dobra a cada nível, e chega a $2^n$.
- Duas chamadas, cada uma com **metade**: são cerca de $\log n$ níveis, na base 2. Se cada nível trabalha n ao todo, o custo é $O(n \log n)$. É o primeiro exemplo.

Quando chamadas diferentes recalculam **a mesma coisa**, dá para guardar as respostas. É o tema de [Primeira DP](algoritmos/primeira-dp).

::: confira
O que esta função imprime com `f(3)`?

```python
def f(n):
    if n == 0:
        return
    f(n - 1)
    print(n)
```
resposta:
1, 2, 3, nesta ordem. O `print` vem **depois** da chamada, então só roda na volta. O primeiro a voltar é o mais fundo, `f(1)`. Se o `print` viesse antes, sairia 3, 2, 1.
:::

## Como reconhecer na questão {#reconhecer}

- **Coisas dentro de coisas do mesmo tipo:** pastas, listas aninhadas, árvores, parênteses.
- **“Mostre todas as formas de…”:** uma escolha por chamada.
- **A definição já é recursiva:** “cada termo é a soma dos dois anteriores”.
- **Dividir ao meio resolve:** resolva cada metade e junte.
- **Uma chamada só, no fim da função:** um laço faz o mesmo, sem o limite de 1.000.

## Exemplos resolvidos {#exemplos}

::: exemplo Ordenar dividindo ao meio
Ordene uma lista usando a seguinte ideia: ordenar duas metades e juntá-las.

resolucao:
1. **O menor caso:** uma lista com 0 ou 1 item já está em ordem.
2. **Se alguém me der as duas metades em ordem,** falta juntá-las. A aula de [dois ponteiros](algoritmos/dois-ponteiros#juntar) mostrou como fazer isso em uma passada.
3. **Cada chamada fica com metade** dos itens, então chega ao menor caso.

```python
def ordenar(lista):
    if len(lista) <= 1:
        return lista
    meio = len(lista) // 2
    a = ordenar(lista[:meio])
    b = ordenar(lista[meio:])
    i = j = 0
    saida = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            saida.append(a[i])
            i += 1
        else:
            saida.append(b[j])
            j += 1
    return saida + a[i:] + b[j:]

print(ordenar([5, 2, 9, 1, 7, 3]))
```

```saida
[1, 2, 3, 5, 7, 9]
```

Este é o **merge sort**. Com 200.000 itens são 18 níveis de divisão, e cada nível junta 200.000 itens ao todo: $O(n \log n)$. A profundidade é só 18, longe do limite do Python.
:::

::: exemplo Todos os grupos que somam o alvo
Mostre todos os grupos de números de `[2, 3, 5, 6]` cuja soma é 8. Cada número pode ser usado uma vez, e todos são positivos.

resolucao:
1. **Um passo por número:** para cada um, há duas opções, **levar** ou **deixar**.
2. **O que passar adiante:** quanto falta somar, a posição do próximo número e o grupo montado até aqui.
3. **Os casos que param:** falta 0, e o grupo serve. Falta menos que 0, e passou do alvo. Acabaram os números, e não deu.
4. **A ordem das conferências importa:** olhe primeiro se falta 0, porque isso pode acontecer junto com o fim da lista.

```python
def grupos(itens, falta, i, feito):
    if falta == 0:
        print(feito)
        return
    if falta < 0 or i == len(itens):
        return
    x = itens[i]
    grupos(itens, falta - x,
           i + 1, feito + [x])
    grupos(itens, falta, i + 1, feito)

grupos([2, 3, 5, 6], 8, 0, [])
```

```saida
[2, 6]
[3, 5]
```

`feito + [x]` cria uma lista nova, então não há o problema da cópia. Sem cortar nada, seriam $2^4 = 16$ grupos. O corte em `falta < 0` evita continuar por caminhos que já passaram do alvo.
:::

## Resumo {#resumo}

- Recursão tem um caso base, que responde na hora, e um caso que chama a função com algo **menor**.
- Escreva confiando na chamada menor. Não siga todas na cabeça.
- Antes da chamada acontece na ida. Depois dela, na volta.
- Para experimentar opções: uma escolha por chamada, passando adiante o que já foi decidido.
- O Python para perto de 1.000 chamadas em espera. Para mais fundo, use laço ou pilha.
- O custo é o número de chamadas vezes o trabalho de cada uma.

## Fontes {#fontes}

- Allen B. Downey, *Pense em Python*, 2. ed., seções 5.8 a 5.10, sobre recursividade, tradução aberta. [Ler](https://penseallen.github.io/PensePython2e/05-cond-recur.html)
- Allen B. Downey, *Pense em Python*, 2. ed., seções 6.5, Mais recursividade, e 6.6, Salto de fé. [Ler](https://penseallen.github.io/PensePython2e/06-funcoes-result.html)
- Antti Laaksonen, *Competitive Programmer's Handbook*, seções 5.1 a 5.3, páginas 47 a 51, com a geração recursiva e o backtracking. [Livro](https://cses.fi/book/book.pdf)
- Documentação do Python em português, `sys.setrecursionlimit`. [Ler](https://docs.python.org/pt-br/3/library/sys.html#sys.setrecursionlimit)
