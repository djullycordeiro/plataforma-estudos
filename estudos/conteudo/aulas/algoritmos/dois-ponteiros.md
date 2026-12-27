---
de: Algoritmos
assunto: Dois ponteiros
resumo: Como percorrer uma lista com duas posições ao mesmo tempo e trocar dois laços por uma passada só.
conferida: 2026-12-26
---

## Pares que cabem no orçamento {#problema}

Uma loja tem produtos de 4, 7, 9, 12, 15 e 21 reais. Quantos **pares** de produtos custam, juntos, no máximo 20?

O jeito direto é testar cada produto com todos os outros, com um laço dentro do outro. Para 6 produtos, são 15 pares. Para 200.000, são 20 bilhões, e [não cabe no tempo](algoritmos/complexidade#limites).

A lista, porém, está **em ordem**, e o jeito direto não usa isso. “Ponteiro”, aqui, é só uma variável que guarda uma posição. A técnica é andar com duas delas, e deixar a ordem dizer qual das duas se mexe.

## Uma posição em cada ponta {#pontas}

Ponha `i` no primeiro item, o mais barato, e `j` no último, o mais caro. Some os dois e pergunte se cabe:

- **Não cabe** (4 + 21 = 25). O 21 estourou até com o mais barato de todos. Com qualquer outro seria pior. Então o 21 **não forma par com ninguém**, e pode sair: `j` anda para trás.
- **Cabe** (4 + 15 = 19). O 4 coube com o mais caro que restou. Então ele cabe com **todos os que estão no meio**: 7, 9, 12 e 15. São 4 pares de uma vez. O 4 já foi resolvido, e `i` anda para a frente.

![Três momentos da lista 4, 7, 9, 12, 15, 21. Primeiro i no 4 e j no 21. Depois j vai para o 15. Depois i vai para o 7.](pontas.svg "Os três primeiros momentos. O que está apagado já foi resolvido e não volta.")

Continuando: 7 + 15 = 22 não cabe, e o 15 sai. 7 + 12 = 19 cabe, e dá mais 2 pares, com 9 e com 12. 9 + 12 = 21 não cabe. As posições se encontraram: acabou. O total é 4 + 2 = 6.

```python
def pares(precos, limite):
    i, j = 0, len(precos) - 1
    total = 0
    while i < j:
        soma = precos[i] + precos[j]
        if soma <= limite:
            total += j - i
            i += 1
        else:
            j -= 1
    return total

print(pares([4, 7, 9, 12, 15, 21], 20))
```

```saida
6
```

Quando cabe, `j - i` é a quantidade de itens depois de `i` até `j`: todos os parceiros de `precos[i]`.

## Por que nada fica de fora {#por-que}

O medo natural é: “ao descartar o 21, não perdi algum par bom?”. Em toda questão deste tipo, você precisa ter uma frase que justifique **cada** movimento. Aqui são duas:

- Só descarto o da direita quando ele não serve nem com **o melhor parceiro que ainda existe**.
- Só descarto o da esquerda depois de **contar todos** os parceiros dele.

Se você não consegue escrever essas frases para o seu problema, a técnica não serve para ele. E sem a lista ordenada elas são falsas: o item da esquerda não seria o mais barato.

::: comando Duas pontas {#duas-pontas}
```python
i, j = 0, len(lista) - 1
while i < j:
    if serve(lista[i], lista[j]):
        # resolve o da esquerda
        i += 1
    else:
        # descarta o da direita
        j -= 1
```
representa: Fecha o cerco pelas duas pontas de uma lista ordenada. Cada volta resolve um item e nunca mais olha para ele.
letras:
- `i` | A posição da esquerda, no menor item que ainda não foi resolvido.
- `j` | A posição da direita, no maior item que ainda não foi resolvido.
- `i < j` | Os dois itens do par são diferentes. Com `<=`, um item faria par com ele mesmo.
- `serve` | A condição da questão, como a soma caber no limite.
usar: Para procurar ou contar pares em uma lista ordenada, por soma ou por diferença do limite.
condicoes: A lista precisa estar em ordem. Se não estiver, [ordene antes](algoritmos/ordenacao#quando), por $O(n \log n)$.
reconhecer: “Pares cuja soma…”, com n grande demais para testar todos.
relacoes: Para achar **um** par com soma exata sem ordenar, [lembrar com um dicionário](algoritmos/dicionario#lembrar) também resolve.
:::

## Por que é O(n) {#custo}

A cada volta, ou `i` avança uma posição, ou `j` recua uma. Eles começam a n − 1 de distância e param quando se encontram. Então são no máximo n − 1 voltas. Se for preciso ordenar antes, a ordenação passa a ser a parte mais cara.

## Uma posição em cada lista {#juntar}

A mesma ideia serve para **juntar duas listas ordenadas** em uma só. Compare o primeiro de cada uma, leve o menor e avance só naquela lista:

```python
def juntar(a, b):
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

print(juntar([2, 6, 9], [1, 6, 7, 12]))
```

```saida
[1, 2, 6, 6, 7, 9, 12]
```

O menor de todos está sempre em uma das duas frentes, porque cada lista está em ordem. Quando uma acaba, o resto da outra já está pronto, e entra inteiro no fim. É a peça principal do [merge sort](algoritmos/ordenacao#por-dentro).

## Uma janela que desliza {#janela}

Na terceira forma, as duas posições andam **para o mesmo lado** e marcam o começo e o fim de um trecho, a janela. Pergunta: qual é o maior número de vídeos **seguidos** que cabe em 60 minutos?

```python
def mais_seguidos(tempos, limite):
    inicio = soma = melhor = 0
    for fim in range(len(tempos)):
        soma += tempos[fim]
        while soma > limite:
            soma -= tempos[inicio]
            inicio += 1
        tamanho = fim - inicio + 1
        melhor = max(melhor, tamanho)
    return melhor

videos = [25, 20, 30, 5, 15, 10, 40]
print(mais_seguidos(videos, 60))
```

```saida
4
```

Leia assim: a cada volta, **um vídeo entra** pela direita. Se estourou o limite, **saem vídeos** pela esquerda até caber de novo.

| Entra | Janela depois de ajustar | Soma | Tamanho |
| 25 | 25 | 25 | 1 |
| 20 | 25, 20 | 45 | 2 |
| 30 | 20, 30 | 50 | 2 |
| 5 | 20, 30, 5 | 55 | 3 |
| 15 | 30, 5, 15 | 50 | 3 |
| 10 | 30, 5, 15, 10 | 60 | 4 |
| 40 | 10, 40 | 50 | 2 |

Há um `while` dentro de um `for`, e mesmo assim é $O(n)$. Conte pelo vídeo, e não pela volta: cada um entra uma vez e sai no máximo uma vez. São no máximo 2n movimentos na execução inteira.

::: cuidado A janela precisa de números que não sejam negativos
O raciocínio é: “se estourou, só tirando itens volta a caber”. Com um número negativo mais à frente, incluir mais um item poderia fazer a soma cair, e tirar da esquerda seria um erro. Com negativos, procure uma saída pela [soma de prefixos](algoritmos/prefixos).
:::

::: confira
Na contagem de pares, o que mudaria se a pergunta fosse “quantos pares custam **mais** que 20”?
resposta:
Inverta o lado que conta. Quando `precos[i] + precos[j]` passa de 20, o item `j` também passa com todos os que estão entre `i` e `j`, porque são mais caros que o da posição `i`. Conte `j - i` pares e recue o `j`. Quando não passa, o item `i` não passa com ninguém, e avança. Outro caminho é contar os que cabem e subtrair do total de pares, n(n − 1)/2.
:::

## Como reconhecer na questão {#reconhecer}

- **“Pares”, “duplas”, “dois a dois”, com soma ou limite:** ordene e use as duas pontas.
- **“O maior trecho seguido que…”, “a menor sequência de dias seguidos que…”:** janela.
- **Duas listas em ordem para comparar ou juntar:** uma posição em cada.
- **Teste antes:** quando um item entra na janela, o problema só pode piorar? Quando sai, só pode melhorar? Se sim, a janela serve.
- **A palavra “seguidos” ou “consecutivos” proíbe ordenar.** Ordenar destruiria a sequência.

## Exemplos resolvidos {#exemplos}

::: exemplo Dois números que quase se anulam
Dada uma lista com positivos e negativos, ache os dois números cuja soma fica mais perto de zero.

resolucao:
1. **A ordem não importa para o par**, então pode ordenar: `[8, -3, 5, -9, 1]` vira `[-9, -3, 1, 5, 8]`.
2. **Duas pontas:** −9 + 8 = −1.
3. **Quem se mexe?** A soma deu negativa. Trocar o 8 por um menor só afastaria mais do zero. Então o −9 já teve o melhor parceiro possível, e `i` avança.
4. **Se a soma dá positiva,** vale o espelho: o da direita já teve o melhor parceiro, e `j` recua.
5. **Guarde a melhor** soma vista, comparando pelo valor sem sinal.

```python
def perto_de_zero(lista):
    v = sorted(lista)
    i, j = 0, len(v) - 1
    melhor = (v[i], v[j])
    while i < j:
        soma = v[i] + v[j]
        if abs(soma) < abs(sum(melhor)):
            melhor = (v[i], v[j])
        if soma < 0:
            i += 1
        else:
            j -= 1
    return melhor

print(perto_de_zero([8, -3, 5, -9, 1]))
print(perto_de_zero([40, -7, 9, 30]))
```

```saida
(-9, 8)
(-7, 9)
```
:::

::: exemplo A maior sequência, perdoando faltas
Uma lista tem 1 nos dias em que você estudou e 0 nos dias em que faltou. Qual é a maior sequência de dias seguidos com **no máximo duas** faltas?

resolucao:
1. **São dias seguidos:** é uma janela.
2. **O que a janela guarda:** quantas faltas há dentro dela.
3. **O teste:** quando um dia entra, o número de faltas nunca diminui. Quando sai, nunca aumenta. A janela serve.
4. **O ajuste:** enquanto houver 3 faltas, tire dias do começo.

```python
def maior_sequencia(dias, perdao):
    inicio = faltas = melhor = 0
    for fim in range(len(dias)):
        faltas += dias[fim] == 0
        while faltas > perdao:
            faltas -= dias[inicio] == 0
            inicio += 1
        tamanho = fim - inicio + 1
        melhor = max(melhor, tamanho)
    return melhor

dias = [1, 1, 0, 1, 0, 1, 1, 1, 0, 1]
print(maior_sequencia(dias, 2))
```

```saida
8
```

`dias[fim] == 0` vale `True` ou `False`, e em uma soma o Python conta como 1 ou 0. Os 8 dias são os 8 primeiros. Compare com o código dos vídeos: a estrutura é a mesma, e só muda **o que a janela guarda**.
:::

## Resumo {#resumo}

- Duas posições, e cada uma anda em um sentido só. Por isso o custo é $O(n)$.
- **Duas pontas:** pares em uma lista ordenada. Cada movimento descarta um item com certeza.
- **Uma em cada lista:** juntar ou comparar duas listas em ordem.
- **Janela:** trechos seguidos. Entra um pela direita e saem os que forem preciso pela esquerda.
- Antes de escrever, justifique por que cada descarte não perde nada.

## Fontes {#fontes}

- Antti Laaksonen, *Competitive Programmer's Handbook*, seção 8.1, Two pointers method, páginas 77 a 79. [Livro](https://cses.fi/book/book.pdf)
- USACO Guide, *Two Pointers*, com a parte Sliding Window. [Ler](https://usaco.guide/silver/two-pointers)
- Cormen, Leiserson, Rivest e Stein, *Algoritmos: teoria e prática*, 3. ed., Campus, 2012, seção 2.3, em que o procedimento de juntar duas listas ordenadas aparece dentro do merge sort.
- Documentação do Python em português, valores booleanos em contas. [Ler](https://docs.python.org/pt-br/3/library/stdtypes.html#boolean-type-bool)
