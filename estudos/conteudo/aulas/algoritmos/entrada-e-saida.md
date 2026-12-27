---
de: Algoritmos
assunto: Entrada e saída
resumo: Como ler os dados de um problema e responder exatamente no formato que o corretor espera.
conferida: 2026-12-26
---

## Quem lê a sua resposta é um programa {#problema}

Em um teste técnico ou em uma maratona, ninguém olha a tela do seu programa. O corretor faz três coisas:

1. Manda um texto para o seu programa, como se alguém tivesse digitado. É a **entrada padrão**.
2. Recolhe tudo o que o seu programa escreveu. É a **saída padrão**.
3. Compara com a resposta certa, letra por letra.

Isso muda dois hábitos. Primeiro: nada de `input("Digite um número: ")`. Essa frase vai para a saída, junto com a resposta, e a comparação falha. Segundo: o formato pedido vale tanto quanto a conta. `3.5` e `3.50` são textos diferentes.

## input() devolve texto {#input}

`input()` lê **uma linha** e devolve essa linha como texto. Mesmo que a linha seja `7`, o que chega é o texto `"7"`, e não o número 7. A diferença aparece na soma:

```python
a = input()
b = input()
print(a + b)
print(int(a) + int(b))
```

```entrada
7
5
```

```saida
75
12
```

Entre textos, `+` cola. Entre números, `+` soma. `int()` transforma o texto em número inteiro. Para número com casas decimais, use `float()`.

::: comando input() com int() {#ler-numero}
```python
n = int(input())
```
representa: Lê a próxima linha da entrada e transforma em número inteiro.
letras:
- `input()` | Pega uma linha inteira, sem o Enter do final. Cada chamada pega a linha seguinte.
- `int(…)` | Transforma o texto em inteiro. Aceita espaços nas pontas, mas não no meio.
- `n =` | Guarda o valor. Sem isso, a linha é lida e perdida.
usar: Quando a linha tem um valor só.
condicoes: A linha precisa existir e conter só um número. Se não houver mais linhas, aparece `EOFError`. Se houver dois números, aparece `ValueError`.
reconhecer: O enunciado diz “a primeira linha tem um número n”.
relacoes: Com vários valores na mesma linha, entra o [split](#split).
:::

## Vários valores na mesma linha {#split}

A linha `10 3` é um texto só. `split()` corta o texto nos espaços e devolve uma lista de pedaços:

```python
linha = input()
print(linha.split())
```

```entrada
10 3
```

```saida
['10', '3']
```

Os pedaços ainda são textos. `map(int, …)` aplica o `int` em cada um. Juntando tudo, há duas formas que você vai usar o tempo todo:

```python
a, b = map(int, input().split())
numeros = list(map(int, input().split()))
print(a - b, numeros)
```

```entrada
10 3
4 8 15 16
```

```saida
7 [4, 8, 15, 16]
```

- **Quando você sabe quantos são**, dê um nome a cada um: `a, b = …`. Se vier uma quantidade diferente, o Python avisa com um erro.
- **Quando são muitos**, guarde em uma lista. O `list(…)` é necessário porque o `map` sozinho só promete os valores, e se gasta na primeira leitura.

## Os três formatos mais comuns {#formatos}

### Primeiro a quantidade, depois os valores

```python
n = int(input())
notas = list(map(int, input().split()))
print(n, max(notas))
```

```entrada
4
6 9 7 8
```

```saida
4 9
```

Em Python você nem precisa do `n` para ler a lista. Mas leia mesmo assim: se pular a primeira linha, a próxima leitura pega a linha errada.

### Vários casos

A primeira linha diz quantos casos há, e cada um é resolvido separado:

```python
t = int(input())
for _ in range(t):
    lado = int(input())
    print(lado * lado)
```

```entrada
3
2
5
10
```

```saida
4
25
100
```

O `_` é só um nome para uma variável que não será usada.

### Até acabar

Às vezes ninguém diz quantas linhas há. `sys.stdin` é a entrada inteira, e dá para percorrê-la linha por linha:

```python
import sys

total = 0
for linha in sys.stdin:
    total += int(linha)
print(total)
```

```entrada
10
20
12
```

```saida
42
```

## Mostrar no formato pedido {#print}

`print` põe um **espaço** entre os valores e uma **linha nova** no fim. As duas coisas podem ser trocadas, com `sep` e `end`:

```python
print(3, 7)
print(3, 7, sep="-")
print("a", end="")
print("b")
```

```saida
3 7
3-7
ab
```

Para mostrar uma lista sem colchetes e vírgulas, ponha um asterisco. Ele entrega os itens um por um:

```python
lista = [4, 8, 15]
print(lista)
print(*lista)
print(*lista, sep="\n")
```

```saida
[4, 8, 15]
4 8 15
4
8
15
```

Para números com uma quantidade certa de casas, use uma *f-string*, que é um texto com `f` na frente e valores entre chaves:

```python
valor = 2 / 3
print(valor)
print(f"{valor:.2f}")
print(f"{5:.2f}")
print(f"{7:02d}")
```

```saida
0.6666666666666666
0.67
5.00
07
```

- `:.2f` mostra exatamente 2 casas, até quando são zeros.
- `:02d` completa um inteiro com zeros à esquerda até ter 2 algarismos.

::: cuidado round() não serve para isso
`round(5.0, 2)` devolve `5.0`, com uma casa só. O `round` muda o número, e não o jeito de mostrar. Para o formato, use sempre a f-string.
:::

## Quando a entrada é enorme {#rapido}

Chamar `input()` centenas de milhares de vezes demora. Se o enunciado fala em 200.000 linhas ou mais, leia tudo de uma vez:

```python
import sys

dados = sys.stdin.read().split()
n = int(dados[0])
numeros = list(map(int, dados[1:n + 1]))
print(sum(numeros))
```

```entrada
3
100
200
300
```

```saida
600
```

`read()` devolve a entrada inteira como um texto, e o `split()` corta tanto nos espaços quanto nas linhas novas. Lendo 500 mil números, um por linha, isso foi umas três vezes mais rápido que o `input()`.

::: confira
A entrada tem a linha `5 7`. O que acontece em cada caso?

1. `x = int(input())`
2. `x = input().split()`
3. `x, y = map(int, input().split())`
resposta:
1. Dá `ValueError`: “5 7” não é um número só.
2. `x` vira a lista `['5', '7']`, com dois textos.
3. `x` vira 5 e `y` vira 7, os dois números.
:::

## Como reconhecer na questão {#reconhecer}

Antes de pensar na solução, leia a parte “Entrada” do enunciado e traduza linha por linha:

| O enunciado diz | Você escreve |
| uma linha com um inteiro n | `n = int(input())` |
| uma linha com a e b, separados por espaço | `a, b = map(int, input().split())` |
| uma linha com n inteiros | `lista = list(map(int, input().split()))` |
| uma linha de texto | `texto = input()` |
| t casos | `for _ in range(int(input())):` |
| com 2 casas decimais | `print(f"{x:.2f}")` |
| em uma linha, separados por espaço | `print(*lista)` |

Se a resposta parece certa e é recusada, confira nesta ordem: texto a mais na saída, casas decimais, espaço no lugar de linha nova, maiúsculas em “Sim” e “Não”.

## Exemplos resolvidos {#exemplos}

::: exemplo De minutos para horas
A entrada tem um número inteiro de minutos. Mostre no formato `h:mm`, com os minutos sempre com 2 algarismos. Para 125, a resposta é `2:05`.

resolucao:
1. **Entrada:** uma linha com um inteiro. `minutos = int(input())`.
2. **A conta:** cada hora tem 60 minutos. A quantidade de horas inteiras é `minutos // 60`. O que sobra é `minutos % 60`.
3. **O formato:** as horas vão sem zero à frente, e os minutos com dois algarismos: `:02d`. Sem isso, 125 viraria `2:5`.

```python
minutos = int(input())
horas = minutos // 60
resto = minutos % 60
print(f"{horas}:{resto:02d}")
```

```entrada
125
```

```saida
2:05
```

Teste também os cantos: 60 deve dar `1:00`, e 7 deve dar `0:07`.
:::

::: exemplo Só os que passam do limite
A primeira linha tem dois inteiros, n e k. A segunda tem n inteiros. Mostre, em uma linha e separados por espaço, os valores maiores que k, na ordem em que apareceram.

resolucao:
1. **Primeira linha:** dois valores, então dois nomes.
2. **Segunda linha:** n valores, então uma lista.
3. **A escolha:** uma lista nova, só com os que passam no teste `valor > k`.
4. **O formato:** em uma linha, separados por espaço. É o `print(*lista)`.

```python
n, k = map(int, input().split())
valores = list(map(int, input().split()))
maiores = [v for v in valores if v > k]
print(*maiores)
```

```entrada
5 10
3 12 10 40 11
```

```saida
12 40 11
```

O 10 ficou de fora porque o enunciado diz “maiores que k”. Se nenhum passar, sai uma linha vazia.
:::

## Resumo {#resumo}

- O corretor compara a saída letra por letra. Não escreva nada além do pedido.
- `input()` lê uma linha e devolve texto. `int()` transforma em número.
- `split()` corta nos espaços. `map(int, …)` transforma cada pedaço.
- `print(*lista)` mostra sem colchetes. `sep` e `end` mudam os separadores.
- Casas decimais: `f"{x:.2f}"`, e não `round`.
- Entrada enorme: `sys.stdin.read().split()`.

## Fontes {#fontes}

- Documentação do Python em português, funções `input`, `int` e `print`. [Ler](https://docs.python.org/pt-br/3/builtins/functions.html#input)
- Documentação do Python em português, tutorial, seção 7.1.1, sobre as f-strings. [Ler](https://docs.python.org/pt-br/3/tutorial/inputoutput.html#formatted-string-literals)
- Documentação do Python em português, `str.split`. [Ler](https://docs.python.org/pt-br/3/builtins/stdtypes.html#str.split)
- Allen Downey, *Pense em Python*, 2. ed., tradução de Sheila Gomes, capítulo 5, parte sobre entrada pelo teclado. [Ler](https://penseallen.github.io/PensePython2e/05-cond-recur.html)
- Antti Laaksonen, *Competitive Programmer's Handbook*, seção 1.2, Input and output, com os exemplos em C++. [Livro](https://cses.fi/book/book.pdf)
