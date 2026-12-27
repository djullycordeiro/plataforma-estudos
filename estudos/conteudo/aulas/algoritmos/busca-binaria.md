---
de: Algoritmos
assunto: Busca binária
resumo: Como achar um valor em uma lista ordenada jogando metade dela fora a cada passo.
conferida: 2026-12-26
---

## Adivinhar um número {#problema}

Pensei em um número de 1 a 1.000. Você chuta, e eu só respondo “é maior” ou “é menor”. Qual é o melhor primeiro chute?

Chutar 1 é ruim: se eu disser “é maior”, ainda sobram 999 números. Chutar 500 é ótimo: seja qual for a resposta, **metade some de uma vez**. Depois vem 250 ou 750, e metade some de novo. Em no máximo 10 chutes você acerta.

Procurar em uma lista **ordenada** é o mesmo jogo. Olhe o item do meio. Se ele é menor que o procurado, tudo o que está antes dele também é menor, e pode ser descartado sem olhar. É isso que a ordem dá: um item responde por todos os que estão de um lado dele.

Em uma lista fora de ordem, nada disso vale. O item do meio não diz nada sobre os outros, e o jeito é olhar um por um.

## A ideia, passo a passo {#ideia}

Guarde duas posições: `a`, o começo do trecho em que o valor ainda pode estar, e `b`, o fim dele. No início, o trecho é a lista inteira. A cada passo:

1. Olhe o item do meio do trecho.
2. Se é o procurado, acabou.
3. Se é menor que o procurado, o valor só pode estar **depois** do meio. O novo começo é `meio + 1`.
4. Se é maior, o valor só pode estar **antes**. O novo fim é `meio - 1`.

Se o trecho ficar vazio, o valor não está na lista.

![Quatro passos da busca pelo 41 em uma lista de 11 números. O meio passa por 29, 52 e 35 até chegar em 41.](metade.svg "Procurando o 41. O que está apagado já foi descartado. O item contornado é o meio de cada passo.")

Foram 4 olhadas em uma lista de 11 itens. Os outros 7 foram descartados sem nenhuma leitura.

## O código {#codigo}

::: comando Busca binária {#busca}
```python
def posicao(lista, alvo):
    a, b = 0, len(lista) - 1
    while a <= b:
        meio = (a + b) // 2
        if lista[meio] == alvo:
            return meio
        if lista[meio] < alvo:
            a = meio + 1
        else:
            b = meio - 1
    return -1
```
representa: Devolve a posição do alvo em uma lista ordenada, ou -1 se ele não está lá.
letras:
- `a` e `b` | Começo e fim do trecho em que o alvo ainda pode estar. As duas pontas fazem parte dele.
- `meio` | A posição do meio. O `//` corta a parte quebrada, porque posição é um número inteiro.
- `a <= b` | Enquanto houver pelo menos um item no trecho.
- `return -1` | O trecho ficou vazio: o alvo não está na lista.
usar: Para muitas buscas na mesma lista ordenada, e para perguntas sobre ordem, como “qual é o primeiro maior que este?”.
condicoes: A lista precisa estar **ordenada**. Fora de ordem, a resposta sai errada sem nenhum aviso.
reconhecer: A lista já vem em ordem e é enorme, ou o enunciado exige menos passos que o tamanho dela.
relacoes: Para saber só se um valor existe, um [dicionário](algoritmos/dicionario) ou um [conjunto](algoritmos/conjunto) basta. A busca binária ganha quando a ordem importa.
:::

## Três detalhes que quebram o código {#detalhes}

Quase todo mundo entende a ideia e erra na escrita. Os erros são quase sempre estes:

| Se você escrever | O que acontece |
| `while a < b` | Quando sobra um item só, o laço para sem olhar para ele. Procurar 5 em `[5]` dá -1. |
| `a = meio` | Com dois itens no trecho, o meio cai sempre no primeiro. O trecho não diminui, e o programa não termina. |
| `(a + b) / 2` | O `/` dá um número com vírgula, como 3.0, e o Python não aceita isso como posição. |

Depois de escrever de memória, teste cinco casos: lista vazia, lista de um item, alvo na primeira posição, alvo na última e alvo que não existe. Se os cinco passam, o código está certo.

## Por que é O(log n) {#custo}

A cada volta, o trecho cai para a metade ou menos. Começa com $n$ itens, depois no máximo $n/2$, $n/4$, $n/8$. Depois de $k$ voltas, sobram no máximo $n/2^k$. O laço acaba quando isso fica menor que 1, ou seja, quando $2^k$ passa de $n$. Essa quantidade de voltas é o [logaritmo](algoritmos/complexidade#ler-codigo) de $n$ na base 2.

| Itens na lista | Um por um | Busca binária |
| 1.000 | até 1.000 | até 10 |
| 200.000 | até 200.000 | até 18 |
| 1.000.000.000 | até 1.000.000.000 | até 30 |

Dobrar o tamanho da lista custa **uma** olhada a mais.

E se a lista não está em ordem? Ordenar custa $O(n \log n)$, mais do que olhar tudo uma vez. Para uma busca só, percorra a lista. Para 100.000 buscas, ordene uma vez e ganhe em todas.

## bisect: onde o valor entraria {#bisect}

O Python traz a busca binária pronta no módulo `bisect`, mas ela responde a uma pergunta um pouco diferente: **em que posição este valor entraria sem estragar a ordem?** Se ele já existe na lista, há duas respostas: antes dos iguais ou depois deles.

```python
from bisect import bisect_left
from bisect import bisect_right

notas = [2, 5, 5, 5, 9]
for x in [5, 6, 1, 10]:
    antes = bisect_left(notas, x)
    depois = bisect_right(notas, x)
    print(x, antes, depois)
```

```saida
5 1 4
6 4 4
1 0 0
10 5 5
```

O jeito mais útil de ler essa posição é como uma **contagem**:

- `bisect_left(lista, x)` é quantos itens são **menores** que x.
- `bisect_right(lista, x)` é quantos itens são **menores ou iguais** a x.
- A diferença entre os dois é quantas vezes x aparece. Para o 5, são 4 − 1 = 3.

::: cuidado O bisect não diz se achou
`bisect_left` devolve uma posição mesmo quando o valor não existe. Ela pode ser até `len(lista)`, uma depois da última, e aí `lista[i]` dá `IndexError`. Para saber se o valor está lá, pergunte: `i < len(lista) and lista[i] == x`.
:::

## Buscar na resposta, sem lista nenhuma {#resposta}

Este uso aparece muito em prova, e é o que menos parece uma busca binária. A pergunta é do tipo **“qual é o maior tamanho que ainda serve?”** ou **“qual é o menor valor que já basta?”**.

Não há lista. Há uma resposta desconhecida, entre um mínimo e um máximo, e um jeito de **testar um palpite**. Imagine que os testes dessem isto:

| Palpite | 1 | 2 | 3 | 4 | 5 | 6 |
| Serve? | sim | sim | sim | sim | não | não |

O que importa é que a resposta **muda uma vez só**. Se 4 serve, os menores também servem. Se 5 não serve, nenhum maior serve. Cada palpite responde por todos os que estão de um lado dele, igual à lista ordenada. Então dá para começar pelo meio.

A receita tem três partes:

1. **O que estou procurando**, e entre quais valores ele está.
2. **Uma função que testa um palpite** e devolve sim ou não.
3. **A busca pela fronteira** entre o sim e o não.

O segundo exemplo desta aula faz as três.

::: confira
Uma lista ordenada tem 1.000.000 de itens. Você precisa responder a 3 perguntas do tipo “x está na lista?”. Vale a pena trocar a lista por um conjunto antes?
resposta:
Não. Montar o conjunto custa passar por 1.000.000 de itens. As 3 buscas binárias custam umas 60 olhadas ao todo, porque a lista já está em ordem. O conjunto compensa quando são muitas perguntas e a lista não está ordenada.
:::

## Como reconhecer na questão {#reconhecer}

- **“A lista está em ordem crescente”:** o enunciado está dando uma vantagem. Pergunte como usar.
- **“Quantos são menores que…”, “o primeiro a partir de…”:** `bisect` em uma lista ordenada.
- **“O maior … que ainda …”, “o menor … tal que …”:** busca na resposta. Confira se os testes mudam de sim para não uma vez só.
- **Valores até 1 bilhão ou mais, e testar um palpite é fácil:** 30 palpites bastam.
- **Uma pergunta só, em uma lista fora de ordem:** não é busca binária. Percorra.

## Exemplos resolvidos {#exemplos}

::: exemplo O próximo ônibus
Os ônibus saem sempre nos mesmos horários, contados em minutos desde a meia-noite: 360, 385, 410, 440, 475 e 520. Para cada horário de chegada ao ponto, diga quanto tempo a pessoa espera. Quem chega na hora exata da saída ainda embarca.

resolucao:
1. **O que se procura:** o primeiro horário maior ou igual ao da chegada.
2. **Qual função:** `bisect_left` conta quantos horários são **menores** que a chegada. Esses já saíram. A posição seguinte é justamente o próximo ônibus.
3. **Por que não `bisect_right`:** ele contaria também o horário igual, e quem chega às 475 perderia o ônibus das 475.
4. **O caso da ponta:** se todos já saíram, a posição é igual ao tamanho da lista. Trate antes de usar.

```python
from bisect import bisect_left

saidas = [360, 385, 410, 440, 475, 520]

def espera(chegada):
    i = bisect_left(saidas, chegada)
    if i == len(saidas):
        return "não há mais ônibus"
    return saidas[i] - chegada

for chegada in [400, 475, 530]:
    print(espera(chegada))
```

```saida
10
0
não há mais ônibus
```
:::

::: exemplo Prateleiras do mesmo tamanho
Você tem três tábuas, de 430, 250 e 610 centímetros, e quer cortar 8 prateleiras do mesmo tamanho, com um número inteiro de centímetros. Emendar pedaços não vale. Qual é o maior tamanho possível?

resolucao:
1. **O que se procura:** o tamanho, entre 1 e 610.
2. **Testar um palpite:** com prateleiras de 100, a primeira tábua dá 430 // 100 = 4, a segunda dá 2 e a terceira dá 6. São 12, então 100 serve.
3. **Muda uma vez só?** Prateleira maior nunca rende mais pedaços. Se um tamanho não serve, nenhum maior serve. Pode buscar pelo meio.
4. **A fronteira:** quando o palpite serve, guarde e tente um maior. Quando não serve, tente um menor.

```python
tabuas = [430, 250, 610]

def pedacos(tamanho):
    return sum(t // tamanho
               for t in tabuas)

a, b = 1, max(tabuas)
melhor = 0
while a <= b:
    meio = (a + b) // 2
    if pedacos(meio) >= 8:
        melhor = meio
        a = meio + 1
    else:
        b = meio - 1
print(melhor, pedacos(melhor))
print(melhor + 1, pedacos(melhor + 1))
```

```saida
143 8
144 7
```

A segunda linha da saída é a conferência: com 1 centímetro a mais, já faltaria uma prateleira. Foram uns 10 testes no lugar de 610.
:::

## Resumo {#resumo}

- A cada passo, olhe o meio e descarte a metade que não pode ter a resposta.
- Só funciona com a lista **ordenada**. O custo é $O(\log n)$: 18 olhadas para 200.000 itens.
- `while a <= b`, `a = meio + 1`, `b = meio - 1`. Os três detalhes evitam pular o último item e ficar preso.
- `bisect_left` conta os menores. `bisect_right` conta os menores ou iguais.
- Para “o maior que ainda serve”, busque na resposta: uma função testa o palpite, e a busca acha a fronteira.

## Fontes {#fontes}

- Antti Laaksonen, *Competitive Programmer's Handbook*, seção 3.3, Binary search, páginas 31 a 34. [Livro](https://cses.fi/book/book.pdf)
- Documentação do Python em português, módulo `bisect`: funções e observações sobre desempenho. [Ler](https://docs.python.org/pt-br/3/library/bisect.html)
- cp-algorithms, *Binary search*, com a parte Binary search on the answer. [Ler](https://cp-algorithms.com/num_methods/binary_search.html)
- USACO Guide, *Binary Search*, com os erros comuns. [Ler](https://usaco.guide/silver/binary-search)
