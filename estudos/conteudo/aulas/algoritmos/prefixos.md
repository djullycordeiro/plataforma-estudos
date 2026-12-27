---
de: Algoritmos
assunto: Soma de prefixos
resumo: Como preparar uma lista uma vez e depois responder a soma de qualquer trecho com uma subtração.
conferida: 2026-12-26
---

## Cem mil perguntas sobre a mesma lista {#problema}

Uma lista tem as vendas de cada dia. Alguém pergunta: “quanto vendemos do 3º ao 50º dia?”. Você soma os 48 valores e responde. Sem problema.

Agora são **100.000 perguntas**, cada uma com um trecho diferente, em uma lista de 200.000 dias. Somar de novo a cada pergunta pode custar 200.000 passos por vez, e o total chega a 20 bilhões. O desperdício é claro: os mesmos dias são somados milhares de vezes.

Quem dirige em estrada já conhece a solução. As placas de quilômetro não dizem a distância entre duas cidades. Elas dizem a distância **desde o começo da estrada**. Para saber quanto há entre o km 120 e o km 185, basta subtrair: 65. Ninguém mede o trecho de novo.

## As placas da lista {#construir}

A soma de prefixos é isso: uma segunda lista em que cada posição guarda quanto se somou **do começo até ali**. “Prefixo” é um pedaço que começa no início.

```python
vendas = [3, 5, 2, 6, 4]
ate = [0]
for v in vendas:
    ate.append(ate[-1] + v)
print(ate)
```

```saida
[0, 3, 8, 10, 16, 20]
```

`ate[i]` é a soma dos **i primeiros** itens. Então `ate[0]` é 0, porque ainda não se somou nada, e `ate[5]` é o total. A lista nova tem um item a mais que a original.

![A lista 3, 5, 2, 6, 4 em caixas, com as somas acumuladas 0, 3, 8, 10, 16 e 20 marcadas nas divisas entre elas.](postes.svg "As somas ficam nas divisas, como placas de estrada. O trecho 5, 2, 6 vai da placa 3 até a placa 16.")

Pense nas somas como marcas **entre** os itens, e não em cima deles. Isso evita quase todo erro de contagem.

## A conta de qualquer trecho {#trecho}

::: formula Soma de um trecho {#soma-trecho}
$$
\text{soma}(a, b) = A_b - A_a
$$
representa: A soma dos itens da posição $a$ até a posição $b - 1$, o mesmo trecho que a fatia `lista[a:b]` pega.
letras:
- $A_b$ | soma dos $b$ primeiros itens | a mesma dos itens
- $A_a$ | soma dos $a$ primeiros itens, os que vêm antes do trecho | a mesma dos itens
- $a, b$ | começo do trecho, e fim, que fica de fora, contando de 0 | posição
usar: Quando há muitas perguntas sobre trechos da mesma lista.
condicoes: A lista não pode mudar entre as perguntas. Se um item muda, todas as somas depois dele ficam erradas.
reconhecer: “Some do dia $a$ ao dia $b$”, com muitas perguntas e uma lista grande.
relacoes: É a ideia de [trocar um laço por uma conta](algoritmos/matematica). Funciona porque a subtração desfaz a soma: o começo, que os dois prefixos têm em comum, se cancela.
:::

Por que funciona? $A_b$ tem tudo o que vem antes de $b$. Dentro dele está $A_a$, tudo o que vem antes de $a$. Tirando um do outro, sobra só o que está entre os dois.

Com a lista do exemplo, `vendas[1:4]` é 5, 2, 6. A conta é `ate[4] - ate[1]`, ou seja, 16 − 3 = 13.

Montar a lista `ate` custa $O(n)$, uma vez. Cada pergunta custa **uma subtração**. Para 200.000 dias e 100.000 perguntas, são umas 300.000 operações no lugar de 20 bilhões.

::: cuidado Conte com que número o enunciado começa
A fórmula usa a convenção do Python: a primeira posição é a 0, e o fim fica de fora. Enunciados costumam dizer “do dia 2 ao dia 4”, contando de 1 e incluindo os dois. Nesse caso, o primeiro dia do trecho tem posição 1, e o fim da fatia é 4. Não decore a versão adaptada. Faça um exemplo de três itens à mão e ajuste.
:::

## Contar, em vez de somar {#contar}

O item somado não precisa ser o valor original. Para responder “quantos dias de chuva houve entre $a$ e $b$?”, some **1 para dia de chuva e 0 para os outros**. A soma do trecho vira uma contagem:

```python
from itertools import accumulate

chuva = [0, 12, 0, 3, 8, 0, 1]
marca = [1 if mm > 0 else 0
         for mm in chuva]
ate = list(accumulate(marca, initial=0))
print(ate)
print(ate[5] - ate[1])
```

```saida
[0, 0, 1, 1, 2, 3, 3, 4]
3
```

`accumulate` faz o laço de acumular por você, e `initial=0` põe o zero do começo. A última linha conta os dias de chuva nas posições 1 a 4: são 3.

## Quando a pergunta é “existe um trecho que…” {#dicionario}

Às vezes não há perguntas prontas. É preciso **achar** um trecho com certa soma. Testar todos os pares de começo e fim custa $O(n^2)$, mesmo com a subtração rápida.

O truque é olhar para as somas acumuladas e pensar de trás para a frente. Se um trecho soma 0, o acumulado no começo dele é **igual** ao acumulado no fim. Então procurar um trecho que soma 0 é procurar **duas somas acumuladas iguais**. E achar valores repetidos é o que o [dicionário](algoritmos/dicionario#lembrar) faz de melhor.

| Depois de | nada | 2 | −3 | 1 | 4 | −4 |
| Acumulado | 0 | 2 | −1 | 0 | 4 | 0 |

O 0 aparece no começo, depois de três itens e no fim. Então os três primeiros itens somam 0, e a lista inteira também. O segundo exemplo desta aula usa isso.

## O caminho contrário {#diferencas}

Há um problema espelhado: **muitas mudanças em trechos** e uma pergunta só, no fim. Por exemplo, “some 5 pessoas da hora 2 até a hora 6”, repetido 100.000 vezes.

Em vez de mexer em cada hora, anote só as **bordas**: +5 onde começa e −5 onde deixa de valer. No fim, uma única soma acumulada espalha tudo:

```python
horas = 8
muda = [0] * (horas + 1)
for inicio, fim, quantos in [
        (2, 6, 5), (0, 3, 2)]:
    muda[inicio] += quantos
    muda[fim] -= quantos

agora, pessoas = 0, []
for m in muda[:horas]:
    agora += m
    pessoas.append(agora)
print(pessoas)
```

```saida
[2, 2, 7, 5, 5, 5, 0, 0]
```

O nome disso é **lista de diferenças**. Cada mudança custa duas anotações, seja o trecho curto ou longo.

::: confira
Por que `ate` começa com 0, e não com o primeiro item?
resposta:
Para que os trechos que começam na primeira posição usem a mesma conta. Sem o 0, a soma dos 3 primeiros precisaria de um caso à parte, porque não haveria nada para subtrair. Com ele, é `ate[3] - ate[0]`, igual a todos os outros.
:::

## Como reconhecer na questão {#reconhecer}

- **“Responda a q perguntas do tipo [a, b]”,** sem mudanças no meio: soma de prefixos.
- **“Quantos … entre a posição a e a posição b”:** troque cada item por 1 ou 0 e some.
- **“Trecho seguido com soma igual a…”,** com números negativos: acumulado e dicionário. Só com positivos, uma [janela](algoritmos/dois-ponteiros#janela) também serve.
- **“Tantos quanto”, “a mesma quantidade de A e de B”:** troque A por +1 e B por −1. Empate vira soma 0.
- **“Some x em todos de a até b”, muitas vezes:** lista de diferenças.

## Exemplos resolvidos {#exemplos}

::: exemplo O ponto de equilíbrio
Ache uma posição da lista em que a soma de tudo o que está à esquerda é igual à soma de tudo o que está à direita. O item da própria posição não conta.

resolucao:
1. **O óbvio:** para cada posição, somar os dois lados. São n somas de n itens, $O(n^2)$.
2. **O lado esquerdo** da posição i é a soma dos i primeiros: um prefixo.
3. **O lado direito** não precisa ser somado: é o total, menos o lado esquerdo, menos o próprio item.
4. **Nem precisa da lista inteira de prefixos.** Como as posições são visitadas em ordem, basta um [acumulador](algoritmos/lacos#acumular) que cresce no caminho.

```python
def equilibrio(lista):
    total = sum(lista)
    esquerda = 0
    for i, x in enumerate(lista):
        direita = total - esquerda - x
        if esquerda == direita:
            return i
        esquerda += x
    return -1

print(equilibrio([4, 1, 7, 2, 3]))
print(equilibrio([1, 2, 3]))
```

```saida
2
-1
```

Na primeira lista, 4 + 1 = 5 de um lado do 7, e 2 + 3 = 5 do outro. A ordem das linhas importa: compare **antes** de somar x, porque o item da posição não entra em nenhum dos lados.
:::

::: exemplo O maior empate
Uma sequência de jogos tem V para vitória e D para derrota. Qual é o maior trecho de jogos seguidos com a mesma quantidade de vitórias e derrotas?

resolucao:
1. **Virar soma:** V vale +1 e D vale −1. Um trecho empatado soma 0.
2. **Virar repetição:** soma 0 quer dizer acumulado igual no começo e no fim do trecho.
3. **Qual repetição guardar?** Quero o trecho **maior**. Então, para cada acumulado, guardo só a **primeira** posição em que ele apareceu.
4. **O começo:** antes de qualquer jogo, o acumulado é 0, na posição 0. Por isso o dicionário já nasce com esse par.

```python
def maior_empate(jogos):
    primeira = {0: 0}
    soma = melhor = 0
    for i, jogo in enumerate(jogos, 1):
        soma += 1 if jogo == "V" else -1
        if soma in primeira:
            tamanho = i - primeira[soma]
            melhor = max(melhor, tamanho)
        else:
            primeira[soma] = i
    return melhor

print(maior_empate("VVDVDDVVV"))
print(maior_empate("VVV"))
```

```saida
6
0
```

Acompanhe os acumulados de `VVDVDDVVV`: 1, 2, 1, 2, 1, **0**, 1, 2, 3. No sexto jogo volta a 0, que é o valor do começo: um trecho de 6. Foi uma passada só, $O(n)$.
:::

## Resumo {#resumo}

- Prepare uma vez, em $O(n)$: `ate[i]` é a soma dos i primeiros, e `ate[0]` é 0.
- Soma de `lista[a:b]`: `ate[b] - ate[a]`. Cada resposta custa $O(1)$.
- Para contar, troque cada item por 1 ou 0 antes de acumular.
- Trecho que soma 0 é o mesmo que dois acumulados iguais. Um dicionário acha isso em uma passada.
- Muitas mudanças em trechos: anote só as bordas e acumule no fim.
- A lista não pode mudar entre as perguntas.

## Fontes {#fontes}

- Antti Laaksonen, *Competitive Programmer's Handbook*, seção 9.1, Static array queries, a partir da página 84, e 9.4, Additional techniques, com a lista de diferenças. [Livro](https://cses.fi/book/book.pdf)
- USACO Guide, *Introduction to Prefix Sums*. [Ler](https://usaco.guide/silver/prefix-sums)
- Documentação do Python em português, `itertools.accumulate`. [Ler](https://docs.python.org/pt-br/3/library/itertools.html#itertools.accumulate)
