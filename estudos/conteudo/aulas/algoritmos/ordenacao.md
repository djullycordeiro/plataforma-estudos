---
de: Algoritmos
assunto: Ordenação
resumo: Como pôr dados em ordem pelo critério que você quiser, e quando ordenar já é metade da solução.
conferida: 2026-12-26
---

## Por que tanta questão começa ordenando {#problema}

Procure dois números iguais nesta lista: 48, 7, 31, 90, 12, 31, 66, 5. Você precisa ir e voltar com os olhos. Agora na mesma lista, em ordem: 5, 7, 12, 31, 31, 48, 66, 90. Os iguais ficaram **vizinhos**, e basta uma passada.

Ordenar organiza a informação. Depois disso, o menor está no começo, o maior no fim, os iguais juntos e os valores próximos lado a lado. Muitos problemas que pediam para comparar todos com todos viram uma passada só.

## sorted e sort {#sorted}

```python
notas = [7, 9, 4]
em_ordem = sorted(notas)
print(em_ordem, notas)
notas.sort()
print(notas)
```

```saida
[4, 7, 9] [7, 9, 4]
[4, 7, 9]
```

- `sorted(lista)` devolve uma lista **nova**. A original não muda. Aceita também texto, tupla e dicionário.
- `lista.sort()` ordena a **própria** lista e não devolve nada.

::: cuidado Guardar o resultado do sort
`notas = notas.sort()` apaga a sua lista. O `sort` devolve `None`, e é isso que fica guardado. Se você quer o resultado em uma variável, use `sorted`.
:::

::: comando sorted(itens, key=…, reverse=…) {#sorted-key}
```python
sorted(itens, key=funcao, reverse=True)
```
representa: Devolve uma lista nova com os itens em ordem, comparando o que a função `key` calcula para cada um.
letras:
- `itens` | O que será ordenado.
- `key=funcao` | Uma função que recebe um item e devolve o valor usado na comparação. Sem ela, compara os próprios itens.
- `reverse=True` | Do maior para o menor.
usar: Sempre que a ordem não é a natural: por tamanho, por nota, por data, pelo segundo valor.
condicoes: Os valores comparados precisam ser do mesmo tipo. Misturar número e texto dá `TypeError`.
reconhecer: “Ordene por”, “do mais… para o menos…”, “em caso de empate”.
relacoes: Custa $O(n \log n)$. Se você só quer o maior, `max(itens, key=funcao)` custa $O(n)$.
:::

## Ordenar pelo critério que você quiser {#chave}

Temos pares de nome e idade, e queremos ordenar pela idade. A `key` diz **o que olhar** em cada item:

```python
pessoas = [("Bia", 31), ("Caio", 19), ("Duda", 25)]
por_idade = sorted(pessoas, key=lambda p: p[1])
print(por_idade)
```

```saida
[('Caio', 19), ('Duda', 25), ('Bia', 31)]
```

`lambda p: p[1]` é uma função curta, sem nome. Ela recebe `p` e devolve `p[1]`. É o mesmo que escrever:

```python
def idade(p):
    return p[1]
```

e usar `key=idade`. A função é chamada uma vez para cada item. O Python ordena pelos resultados e devolve os itens originais.

## Empates: a chave com mais de um valor {#desempate}

Quando a `key` devolve uma tupla, o Python compara o primeiro valor. Só se ele empatar, olha o segundo, e assim por diante. É como ordenar por sobrenome e depois por nome.

E se um critério for decrescente e o outro crescente? Para números, inverta o sinal: o maior vira o menor.

```python
produtos = [("lápis", 3), ("borracha", 5), ("caneta", 3), ("régua", 5)]
em_ordem = sorted(produtos, key=lambda p: (-p[1], p[0]))
for nome, vendas in em_ordem:
    print(nome, vendas)
```

```saida
borracha 5
régua 5
caneta 3
lápis 3
```

Mais vendas primeiro. No empate, ordem alfabética.

O truque do sinal não serve para textos. Aí entra outra propriedade: a ordenação do Python é **estável**, ou seja, itens empatados ficam na ordem em que estavam. Então dá para ordenar em duas etapas, **do critério menos importante para o mais importante**. Primeiro pelo desempate, depois pelo principal.

## Como um computador ordena {#por-dentro}

Você vai usar `sorted`, mas provas pedem que você saiba como funciona. O método mais fácil de fazer à mão é o da **inserção**. É o que a gente faz com cartas de baralho: pega uma de cada vez e encaixa no lugar certo entre as que já estão na mão.

```python
def insercao(lista):
    for i in range(1, len(lista)):
        carta = lista[i]
        j = i - 1
        while j >= 0 and lista[j] > carta:
            lista[j + 1] = lista[j]
            j -= 1
        lista[j + 1] = carta
        print(lista)

insercao([5, 2, 4, 1])
```

```saida
[2, 5, 4, 1]
[2, 4, 5, 1]
[1, 2, 4, 5]
```

A cada volta, a parte da esquerda está em ordem e ganha mais uma carta. O `while` empurra para a direita as que são maiores, até abrir o espaço.

**Quanto custa?** No pior caso, com a lista ao contrário, cada carta passa por todas as anteriores: 1 + 2 + … + (n − 1), que é a [soma conhecida](algoritmos/matematica#soma). Dá $O(n^2)$. No melhor, com a lista já em ordem, cada carta faz uma comparação só: $O(n)$.

Os métodos rápidos usam outra ideia: **dividir**. O *merge sort* corta a lista ao meio, ordena cada metade e junta as duas. Juntar duas filas já ordenadas é fácil: compara as duas primeiras e pega a menor, uma vez para cada item. Cada nível de cortes custa n no total, e uma lista de n itens só pode ser cortada ao meio $\log_2 n$ vezes. Por isso o custo é $O(n \log n)$.

Para um milhão de itens, isso é a diferença entre 20 milhões de passos e 1 trilhão. O método do Python se chama *Timsort*. Ele combina as duas ideias e aproveita trechos que já estão em ordem.

::: confira
Você quer os 3 maiores valores de uma lista de um milhão, e a lista já vai ser ordenada de qualquer jeito. O que está errado em `sorted(lista)[:3]`?
resposta:
A ordem é crescente, então os 3 primeiros são os **menores**. O certo é `sorted(lista, reverse=True)[:3]` ou `sorted(lista)[-3:]`, que traz os três maiores em ordem crescente.
:::

## Quando ordenar resolve {#quando}

Depois de ordenar, estas perguntas ficam fáceis:

- **Há repetidos? Quantos valores diferentes?** Os iguais são vizinhos. Uma passada comparando com o [anterior](algoritmos/lacos#anterior).
- **Quais são os dois mais próximos?** São vizinhos também.
- **Qual é o valor do meio?** Está na posição do meio.
- **Quais são os k maiores?** Estão no fim.
- **Como formar pares ou grupos com o menor gasto?** Quase sempre com quem está ao lado.

Ordenar antes tem um preço, $O(n \log n)$. Ele quase sempre cabe, e troca um laço duplo por uma passada.

## Como reconhecer na questão {#reconhecer}

- **“Em ordem”, “ranking”, “classificação”, “desempate”:** `sorted` com `key`.
- **“Mais próximos”, “menor diferença”, “consecutivos”:** ordene e olhe vizinhos.
- **“Mediana”, “k-ésimo maior”:** ordene e vá direto à posição.
- **A ordem original não importa para a resposta:** você tem licença para ordenar. Se importa, guarde a posição de cada item junto com ele.
- **Prova escrita:** “mostre a lista depois de cada passo”. Refaça o quadro da inserção, uma linha por volta.

## Exemplos resolvidos {#exemplos}

::: exemplo A mediana
A mediana é o valor do meio quando os dados estão em ordem. Se a quantidade é par, é a média dos dois do meio. Calcule a mediana de uma lista.

resolucao:
1. **Ordenar**, porque o “meio” só existe em ordem.
2. **Quantidade ímpar:** com 5 itens, as posições são 0 a 4 e o meio é 2, que é `5 // 2`.
3. **Quantidade par:** com 4 itens, os do meio são 1 e 2, ou seja, `n // 2 - 1` e `n // 2`.

```python
def mediana(lista):
    s = sorted(lista)
    n = len(s)
    meio = n // 2
    if n % 2 == 1:
        return s[meio]
    return (s[meio - 1] + s[meio]) / 2

print(mediana([9, 1, 5]))
print(mediana([10, 2, 8, 4]))
```

```saida
5
6.0
```

Na segunda, a lista em ordem é 2, 4, 8, 10. Os do meio são 4 e 8, e a média é 6.
:::

::: exemplo Palavras por tamanho
Ordene as palavras da mais longa para a mais curta. As de mesmo tamanho ficam em ordem alfabética, sem diferenciar maiúsculas.

resolucao:
1. **Dois critérios:** tamanho, decrescente, e texto, crescente. A chave é uma tupla.
2. **O decrescente** é um número, então basta o sinal: `-len(p)`.
3. **O alfabético sem diferenciar maiúsculas:** `p.lower()`. Só na comparação: a palavra devolvida continua como era.

```python
palavras = ["uva", "Kiwi", "banana", "figo", "Amora"]
print(sorted(palavras, key=lambda p: (-len(p), p.lower())))
```

```saida
['banana', 'Amora', 'figo', 'Kiwi', 'uva']
```

Sem o `lower()`, “Kiwi” viria antes de “figo”: no código dos caracteres, todas as maiúsculas vêm antes das minúsculas.
:::

## Resumo {#resumo}

- `sorted` devolve uma lista nova. `sort` muda a própria e devolve `None`.
- `key` diz o que comparar. Tupla na `key` faz o desempate.
- Número negativo inverte um critério só.
- A ordenação do Python é estável e custa $O(n \log n)$.
- Inserção: encaixar uma carta por vez. Pior caso $O(n^2)$.
- Em ordem, iguais e próximos viram vizinhos.

## Fontes {#fontes}

- Documentação do Python em português, Técnicas de ordenação. [Ler](https://docs.python.org/pt-br/3/howto/sorting.html)
- Documentação do Python em português, função `sorted`. [Ler](https://docs.python.org/pt-br/3/builtins/functions.html#sorted)
- Cormen, Leiserson, Rivest e Stein, *Algoritmos: teoria e prática*, 3. ed., Campus, 2012, seções 2.1, com a ordenação por inserção, e 2.3, com o merge sort.
- Antti Laaksonen, *Competitive Programmer's Handbook*, capítulo 3, seção 3.1, Sorting theory. [Livro](https://cses.fi/book/book.pdf)
