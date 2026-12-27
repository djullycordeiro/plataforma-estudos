---
de: Algoritmos
assunto: Moedas
resumo: Por que pegar sempre a maior moeda pode falhar, e como a tabela dos valores menores acerta.
conferida: 2026-12-26
---

## O troco que o guloso erra {#problema}

A máquina da aula de [gulosos](algoritmos/gulosos#falha) tem moedas de 1, 7 e 10 e precisa dar 14. Pegando sempre a maior que cabe, saem 10 + 1 + 1 + 1 + 1: cinco moedas. Duas de 7 resolveriam.

Com as moedas brasileiras, pegar a maior funciona. Um programa que compara os dois métodos não acha diferença em nenhum valor de 1 centavo a 10 reais. Mas isso é uma sorte **desses valores**, e não uma garantia do método. Com moedas de 1, 10 e 25, que parecem bem normais, ele já erra no 30: 25 + 1 + 1 + 1 + 1 + 1 são seis, e 10 + 10 + 10 são três.

Quando o enunciado inventa as moedas, desconfie do guloso.

## Pergunte pela última moeda {#relacao}

Para juntar 14, alguma moeda foi a última. Só há três opções, e cada uma deixa um valor menor para trás:

| Última moeda | Valor antes dela | Moedas até ali | Total |
| 1 | 13 | 4 | 5 |
| 7 | 7 | 1 | 2 |
| 10 | 4 | 4 | 5 |

O guloso olhou só a última linha. A [programação dinâmica](algoritmos/primeira-dp) compara as três e fica com a menor.

::: formula Menor número de moedas {#menor}
$$ f(v) = 1 + \min_{m \le v} f(v - m) $$
representa: Para pagar v, gaste uma moeda m e pague o resto do melhor jeito possível. Teste todas as moedas e fique com a menor resposta.
letras:
- $f(v)$ | o menor número de moedas que somam exatamente v | contagem
- $m$ | cada moeda que cabe em v | valor
- $f(v - m)$ | o melhor para o que falta | contagem
- $1$ | a moeda m que acabou de ser usada | contagem
usar: Para o menor número de peças que somam um valor exato, quando as peças podem se repetir.
condicoes: $f(0) = 0$. Se nenhuma moeda cabe ou nenhum resto é possível, o valor v é impossível.
reconhecer: “Menor número de…”, “exatamente”, “pode repetir à vontade”.
relacoes: Se cada peça só pode ser usada uma vez, o problema é o da [mochila](algoritmos/mochila).
:::

Por que o resto também precisa ser pago do melhor jeito? Porque, se houvesse um modo de pagar v − m com menos moedas, bastaria trocar essa parte, e o total melhoraria junto.

## Preencha todos os valores {#tabela}

O 14 depende do 13, do 7 e do 4, e cada um depende de outros. Em vez de descobrir quais são necessários, calcule **todos**, de 0 em diante. Guardando também qual foi a última moeda de cada valor, dá para refazer o pagamento:

```python
moedas = [1, 7, 10]
menos = [0]
ultima = [0]
for v in range(1, 15):
    total, m = min((menos[v - m] + 1, m)
                   for m in moedas
                   if m <= v)
    menos.append(total)
    ultima.append(m)
print(menos[:8])
print(menos[8:])

v = 14
while v > 0:
    print("usa", ultima[v])
    v -= ultima[v]
```

```saida
[0, 1, 2, 3, 4, 5, 6, 1]
[2, 3, 1, 2, 3, 4, 2]
usa 7
usa 7
```

O `min` compara pares `(total, moeda)`: primeiro o total e, no empate, a moeda menor. A volta, de 14 para 7 e para 0, é a mesma ideia de andar [de trás para a frente](algoritmos/bfs#caminho) na BFS.

## Quando não dá {#impossivel}

O programa acima só funciona porque existe a moeda de 1. Com moedas de 5 e 10, ninguém paga 8. Que número colocar na tabela para dizer “impossível”? O infinito:

```python
infinito = float("inf")
print(infinito + 1)
print(min(infinito, 3))
```

```saida
inf
3
```

Ele se comporta como precisamos. Uma moeda a mais em cima do impossível continua impossível, e qualquer pagamento de verdade ganha dele no `min`. Se no fim a casa ainda tem infinito, não há como pagar.

::: cuidado Não ponha −1 dentro da tabela
Muitas questões pedem −1 quando é impossível, e é tentador guardar −1 na tabela. Mas −1 é menor que qualquer contagem. O `min` escolhe justamente ele, e −1 + 1 vira 0 moedas. Use infinito durante a conta e troque por −1 só na hora de devolver.
:::

## De quantos jeitos? {#contar}

A outra pergunta clássica é **de quantos jeitos** dá para formar o valor. Leia com cuidado, porque há duas contagens. Com peças de 1 e 2 e total 3:

- **A ordem conta:** 1 + 1 + 1, 1 + 2 e 2 + 1. São 3. É a conta da aula de [primeira DP](algoritmos/primeira-dp#relacao): some as opções da última peça.
- **A ordem não conta:** 1 + 1 + 1 e 1 + 2. São 2.

No segundo caso, somar pela última peça não serve, porque conta 1 + 2 e 2 + 1 separados. A saída é **liberar uma peça de cada vez**. Conte os jeitos só com a de 1. Depois libere a de 2 e some os jeitos que usam pelo menos uma dela. Depois a de 3:

| Peças liberadas | 0 | 1 | 2 | 3 | 4 |
| nenhuma | 1 | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 1 | 1 | 1 |
| 1 e 2 | 1 | 1 | 2 | 2 | 3 |
| 1, 2 e 3 | 1 | 1 | 2 | 3 | 4 |

Cada número é **o de cima**, que são os jeitos sem a peça nova, mais **o da mesma linha, recuando o tamanho da peça**, que são os jeitos com ela. O 3 da terceira linha é 1, de cima, mais 2, que está duas casas antes. Como as peças entram sempre na mesma ordem, cada grupo aparece uma vez só.

No código, a diferença é qual laço fica do lado de fora. Com o laço das **peças** por fora, a ordem não conta. Com o dos **valores** por fora, a ordem conta.

## Quanto custa {#custo}

Cada valor testa todas as moedas: $O(\text{valor} \cdot \text{moedas})$. Valor 10.000 com 10 moedas são 100 mil contas. Valor 1.000.000.000 não cabe no tempo nem na memória, e aí a questão espera outra coisa: um guloso que se prove certo, ou uma fórmula.

::: confira
Com moedas de 2, 4 e 5, o guloso consegue pagar 8? E a tabela?
resposta:
O guloso pega 5, depois 2, e fica com 1 que nenhuma moeda paga. Ele não acha resposta nenhuma. A tabela acha 4 + 4, com duas moedas. Além de gastar demais, o guloso pode travar em um valor que era possível.
:::

## Como reconhecer na questão {#reconhecer}

- **“Menor número de moedas, selos, caixas” para um total exato:** esta tabela, com `min`.
- **“De quantos jeitos”:** a mesma tabela, com soma. Procure no enunciado se a ordem conta.
- **“Dá para formar exatamente?”:** a mesma tabela, com sim ou não.
- **“O máximo que se consegue”, cortando ou juntando pedaços:** a mesma tabela, com `max`.
- **O valor vai até uns 100.000:** a tabela cabe. Até um bilhão, procure outra ideia.

## Exemplos resolvidos {#exemplos}

::: exemplo Como cortar a tábua
Uma loja compra pedaços de madeira de 1, 2, 3 ou 4 metros por 1, 6, 10 e 11 reais. Como cortar uma tábua de 7 metros para receber o máximo?

resolucao:
1. **O guloso:** o pedaço de 3 metros paga mais por metro. São 3 + 3 + 1, que rendem 10 + 10 + 1 = 21.
2. **O caso:** r(n) é o máximo que se recebe por n metros.
3. **A última escolha:** o tamanho do último pedaço. Com t metros, ele rende o próprio preço mais r(n − t).
4. **É a relação das moedas com duas trocas:** `max` no lugar de `min`, e o preço no lugar do 1.

```python
precos = {1: 1, 2: 6, 3: 10, 4: 11}
r = [0]
pedaco = [0]
for n in range(1, 8):
    opcoes = [(p + r[n - t], t)
              for t, p in precos.items()
              if t <= n]
    valor, t = max(opcoes)
    r.append(valor)
    pedaco.append(t)
print(r)

n = 7
cortes = []
while n > 0:
    cortes.append(pedaco[n])
    n -= pedaco[n]
print(cortes)
```

```saida
[0, 1, 6, 10, 12, 16, 20, 22]
[3, 2, 2]
```

São 10 + 6 + 6 = 22. O guloso perdeu porque deixou, no fim, um metro que quase não vale nada.
:::

::: exemplo O pedido que não fecha
Uma doceria só vende bombons em caixas de 6, 10 e 15. Ninguém consegue comprar exatamente 7. Qual é a **maior** quantidade que não dá para comprar?

resolucao:
1. **O caso:** pode(n) diz se n bombons formam um pedido exato. A resposta é sim ou não.
2. **A última caixa:** dá para formar n se der para formar n − 6, **ou** n − 10, **ou** n − 15.
3. **Até onde procurar?** Se seis números seguidos são possíveis, todos os próximos também são: basta somar caixas de 6 a um deles.

```python
caixas = [6, 10, 15]
pode = [True]
for n in range(1, 101):
    pode.append(any(pode[n - c]
                    for c in caixas
                    if c <= n))
nao = [n for n in range(101)
       if not pode[n]]
print(nao[-5:])
```

```saida
[14, 17, 19, 23, 29]
```

A maior é 29. De 30 a 35 todos são possíveis, seis seguidos. Então, pelo passo 3, nenhum número maior falha, e não era preciso olhar além de 35.
:::

## Resumo {#resumo}

- Pegar a maior moeda só é seguro quando se prova que funciona para aquelas moedas.
- A resposta de v é 1 mais a menor resposta de v − m, testando toda moeda que cabe. A de 0 é 0.
- Impossível é infinito durante a conta. O −1 aparece só no fim.
- Guarde a última moeda de cada valor para refazer o pagamento.
- Contar sem ordem: laço das peças por fora. Com ordem: laço dos valores por fora.
- Custa valor vezes quantidade de moedas.

## Fontes {#fontes}

- Antti Laaksonen, *Competitive Programmer's Handbook*, seção 7.1, Coin problem, página 65. [Livro](https://cses.fi/book/book.pdf)
- cp-algorithms, *Knapsack Problem*, parte Complete Knapsack, em que cada peça pode se repetir. [Ler](https://cp-algorithms.com/dynamic_programming/knapsack.html)
- MIT 6.006, primavera de 2020, aula 18, Dynamic Programming, Part 4, com o corte de barras. [Notas de aula](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)
