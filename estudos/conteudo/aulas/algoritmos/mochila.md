---
de: Algoritmos
assunto: Mochila
resumo: Como escolher itens inteiros que cabem em um limite, e por que a tabela tem itens vezes capacidade.
conferida: 2026-12-26
---

## Levar ou deixar {#problema}

Uma mochila aguenta 4 kg. Há três itens, um de cada:

| Item | Peso | Valor |
| A | 3 kg | 5 |
| B | 2 kg | 3 |
| C | 2 kg | 3 |

O A é o que mais vale por quilo. Quem começa por ele leva 5 e não encaixa mais nada. Levar B e C dá 6. Os [gulosos](algoritmos/gulosos#falha) falham aqui porque **o espaço que sobra também faz parte da conta**.

Com 3 itens dá para testar os 8 grupos possíveis. Com 100 itens são $2^{100}$, um número de 31 algarismos. É preciso outra ideia.

## Dois números descrevem um caso {#estado}

Percorra os itens em ordem, decidindo cada um: levar ou deixar. Para decidir o próximo, o que você precisa saber do passado? Não precisa saber **quais** itens levou. Só **quanto espaço ainda tem**.

Dois grupos diferentes que deixam o mesmo espaço são equivalentes daqui para a frente, então só o mais valioso interessa. É isso que derruba a conta: os grupos são $2^{100}$, mas os espaços possíveis são poucos.

::: formula Mochila {#mochila}
$$ m(i, c) = \max(D, L) $$
representa: O maior valor usando só os primeiros i itens, em uma mochila de capacidade c. É a melhor de duas opções: deixar o item i ou levar.
letras:
- $D$ | **Deixar** o item i: $m(i - 1, c)$. É o melhor com os itens anteriores e a mesma capacidade.
- $L$ | **Levar** o item i: $v_i + m(i - 1, c - p_i)$. É o valor dele mais o melhor dos anteriores no espaço que sobra.
- $v_i$ | O valor do item i.
- $p_i$ | O peso do item i.
usar: Para escolher itens inteiros, um de cada, sem passar de um limite.
condicoes: Se $p_i > c$, o item não cabe, e só resta deixar. Os pesos precisam ser números inteiros.
reconhecer: “Cada item vai inteiro ou não vai”, com um orçamento, um peso ou um tempo máximo.
relacoes: Se os itens podem ser repetidos à vontade, o problema é o das [moedas](algoritmos/moedas).
:::

## A tabela {#tabela}

Uma linha por item, uma coluna por capacidade:

| Até o item | 0 | 1 | 2 | 3 | 4 kg |
| nenhum | 0 | 0 | 0 | 0 | 0 |
| A (3 kg, 5) | 0 | 0 | 0 | 5 | 5 |
| B (2 kg, 3) | 0 | 0 | 3 | 5 | 5 |
| C (2 kg, 3) | 0 | 0 | 3 | 5 | 6 |

Leia a última casa. **Deixar** o C dá 5, o número logo acima. **Levar** o C dá 3, mais o melhor com os 2 kg que sobram, na linha de cima, que também é 3. Ganha levar: 6.

Por que olhar a linha **de cima**, e não a mesma? Porque a linha de cima ainda não conhece o C. Assim ele não pode ser usado duas vezes.

```python
itens = [("A", 3, 5), ("B", 2, 3),
         ("C", 2, 3)]
limite = 4
m = [[0] * (limite + 1)]
for nome, peso, valor in itens:
    cima = m[-1]
    linha = cima[:]
    for c in range(peso, limite + 1):
        levar = cima[c - peso] + valor
        linha[c] = max(cima[c], levar)
    m.append(linha)
print(m[-1])
```

```saida
[0, 0, 3, 5, 6]
```

A linha começa como uma cópia da de cima, que é a opção deixar. O laço começa em `peso`, porque antes disso o item não cabe.

## Por que a tabela tem esse tamanho {#tamanho}

São n linhas e W + 1 colunas, com uma conta em cada casa: $O(n \cdot W)$, em que W é a capacidade. Repare que ela depende do **valor** do limite. Trocar quilos por gramas multiplica a tabela por 1.000 sem mudar o problema.

| Itens | Limite | O que usar |
| 100 | 10.000 | a tabela: 1 milhão de casas |
| 15 | 1.000.000.000 | os $2^{15}$ grupos, com [força bruta](algoritmos/forca-bruta#grupos) |
| 100 | 1.000.000.000 | nenhum dos dois: procure algo especial nos números |

## Uma linha só, de trás para a frente {#uma-linha}

Como cada linha usa apenas a anterior, uma lista basta, como na aula de [Grade](algoritmos/grade#uma-linha). Mas aqui a direção do laço muda a resposta. Veja o que acontece com **um** item de 2 kg e valor 3, em uma mochila de 6 kg:

```python
limite, peso, valor = 6, 2, 3
indo = range(peso, limite + 1)
for ordem in [indo, reversed(indo)]:
    m = [0] * (limite + 1)
    for c in ordem:
        m[c] = max(m[c],
                   m[c - peso] + valor)
    print(m)
```

```saida
[0, 0, 3, 3, 6, 6, 9]
[0, 0, 3, 3, 3, 3, 3]
```

Na ida, quando a conta chega ao 4, o `m[2]` já foi atualizado e **já contém o item**. Ele entra de novo, e no 6 entra pela terceira vez. De trás para a frente, `m[c - peso]` ainda é o valor antigo, da linha de cima.

::: cuidado A direção decide se o item se repete
**Do maior para o menor:** cada item entra no máximo uma vez. É a mochila. **Do menor para o maior:** cada item pode se repetir. É o problema das moedas. Nenhuma das duas dá erro ao rodar, então só um teste pequeno mostra a troca.
:::

## Quais somas são possíveis {#somas}

Quando os itens só têm peso, a pergunta vira “que totais dá para formar?”. Um [conjunto](algoritmos/conjunto) resolve:

```python
somas = {0}
for peso in [3, 5, 8]:
    somas |= {s + peso for s in somas}
print(sorted(somas))
```

```saida
[0, 3, 5, 8, 11, 13, 16]
```

A cada item, toda soma antiga continua valendo, que é deixar, e ganha uma versão com o item, que é levar. O 8 aparece por dois caminhos, o próprio 8 e o 3 + 5, e é guardado **uma vez só**. É por isso que a quantidade não dobra para sempre: ela nunca passa do total dos pesos mais 1.

::: confira
São 12 itens, e o limite é 2.000.000.000. Tabela ou força bruta?
resposta:
Força bruta. São $2^{12} = 4.096$ grupos, e a tabela teria 2 bilhões de colunas. Olhe sempre os dois números do enunciado antes de escolher.
:::

## Como reconhecer na questão {#reconhecer}

- **“Escolha alguns itens sem passar de W, com o maior valor”:** a mochila, com `max`.
- **“Dá para atingir exatamente este total?”:** o conjunto de somas.
- **“Separe em dois grupos”:** escolher um grupo já define o outro. Pense em que soma o primeiro precisa ter.
- **“De quantos jeitos”:** a mesma tabela, somando as duas opções.
- **O limite é pequeno, até uns 10.000, e os itens são muitos para testar todos os grupos.** Esse par de limites é a assinatura da mochila.

## Exemplos resolvidos {#exemplos}

::: exemplo O que vai na mala de mão
A mala aguenta 10 kg. Os itens são livro (4 kg, utilidade 5), casaco (5 kg, 8), tênis (6 kg, 9), câmera (3 kg, 6) e toalha (3 kg, 2). Diga a maior utilidade **e quais itens** levar.

resolucao:
1. **O valor:** a tabela, com 5 linhas e capacidades de 0 a 10.
2. **Quais itens:** volte da última linha para a primeira, começando com 10 kg de espaço.
3. **Em cada linha, compare com a de cima.** Se o número é igual, o item não fez falta: foi deixado. Se é diferente, ele foi levado, e o espaço diminui o peso dele.

```python
itens = [("livro", 4, 5),
         ("casaco", 5, 8),
         ("tênis", 6, 9),
         ("câmera", 3, 6),
         ("toalha", 3, 2)]
limite = 10
m = [[0] * (limite + 1)]
for nome, p, v in itens:
    cima = m[-1]
    linha = cima[:]
    for c in range(p, limite + 1):
        linha[c] = max(cima[c],
                       cima[c - p] + v)
    m.append(linha)

c = limite
levados = []
for i in range(len(itens), 0, -1):
    if m[i][c] != m[i - 1][c]:
        nome, p, v = itens[i - 1]
        levados.append(nome)
        c -= p
print(m[-1][limite], levados)
```

```saida
15 ['câmera', 'tênis']
```

Sobrou 1 kg vazio, e mesmo assim é o melhor. Pelo valor por quilo, o guloso levaria câmera e casaco, com 14. Para poder voltar é preciso guardar a tabela inteira. A versão de uma linha só dá o valor, e não os itens.
:::

::: exemplo Tarefas que enchem uma hora
Há tarefas de 10, 20, 20, 30 e 40 minutos. De quantos jeitos dá para escolher tarefas que somam **exatamente** 60 minutos?

resolucao:
1. **O caso:** j(c) é a quantidade de jeitos de somar c com as tarefas vistas até agora.
2. **Levar ou deixar:** os dois grupos de jeitos são diferentes, então some. É a mochila com soma no lugar de `max`.
3. **O começo:** j(0) = 1, o jeito de não escolher nada.
4. **A direção:** cada tarefa é feita uma vez só, então o laço vai do maior para o menor.

```python
def exatos(tempos, alvo):
    j = [1] + [0] * alvo
    for t in tempos:
        for c in range(alvo, t - 1, -1):
            j[c] += j[c - t]
    return j[alvo]

print(exatos([10, 20, 20, 30, 40], 60))
```

```saida
4
```

São 20 + 40 e 10 + 20 + 30, cada um duas vezes, porque há duas tarefas diferentes de 20 minutos.
:::

## Resumo {#resumo}

- Para cada item: deixar, e fica o valor de cima, ou levar, e soma-se o valor dele ao que cabe no espaço restante.
- O caso tem duas partes: quantos itens já foram vistos e quanto espaço há.
- A tabela tem itens vezes capacidade. Por isso o limite precisa ser pequeno.
- Com uma lista só, ande **do maior para o menor**, para não repetir o item.
- Só pesos, sem valores: conjunto das somas possíveis.
- Para saber quais itens, guarde a tabela inteira e volte comparando linhas.

## Fontes {#fontes}

- Antti Laaksonen, *Competitive Programmer's Handbook*, seção 7.4, Knapsack problems, página 72. [Livro](https://cses.fi/book/book.pdf)
- cp-algorithms, *Knapsack Problem*, partes 0-1 Knapsack e Complete Knapsack. [Ler](https://cp-algorithms.com/dynamic_programming/knapsack.html)
- MIT 6.006, primavera de 2020, aula 18, Dynamic Programming, Part 4, com as somas de subconjuntos e o custo que depende do valor. [Notas de aula](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)
