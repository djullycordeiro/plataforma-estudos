---
de: Algoritmos
assunto: Força bruta
resumo: Como gerar todas as possibilidades sem esquecer nenhuma e como saber, antes de escrever, se dá tempo.
conferida: 2026-12-26
---

## Testar tudo também é uma solução {#problema}

Um cadeado tem três algarismos, e você esqueceu a senha. São 1.000 possibilidades, de 000 a 999. À mão, seria uma tarde perdida. Para um computador, 1.000 testes levam menos que um piscar de olhos.

**Força bruta** é isso: gerar todas as respostas candidatas, conferir uma por uma e ficar com a certa. Não é um método inferior. Ele tem uma qualidade que os espertos nem sempre têm: **se nenhuma candidata ficou de fora, a resposta está certa**. Não há nada a demonstrar.

O único defeito é o tempo. Por isso a pergunta vem antes do código: **quantas candidatas existem?**

## Conte antes de escrever {#contar}

O número de candidatas depende do que você está escolhendo:

| O que se escolhe | Quantas candidatas | Costuma caber até |
| Um par de itens | n(n − 1)/2 | n = 3.000 |
| Um trio de itens | n(n − 1)(n − 2)/6 | n = 300 |
| Um grupo de qualquer tamanho | $2^n$ | n = 20 |
| Uma ordem para todos os itens | $n!$ | n = 9 |

A última coluna já desconta a [lentidão do Python](algoritmos/complexidade#limites) e supõe pouco trabalho para conferir cada candidata.

De onde vêm as duas últimas? Em um **grupo**, cada item tem duas opções, entrar ou ficar de fora. São 2 × 2 × 2…, uma vez para cada item: $2^n$. Em uma **ordem**, há n opções para o primeiro lugar, n − 1 para o segundo, e assim até 1. O produto se escreve $n!$, lido “n fatorial”. O 10! já passa de 3 milhões, e cada item a mais multiplica tudo de novo.

Por isso um limite pequeno no enunciado é uma confissão. Se ele diz “no máximo 15 itens”, o autor está avisando que testar os $2^{15} = 32.768$ grupos é o caminho esperado.

## Um laço para cada escolha {#lacos}

Quando o número de escolhas é fixo e pequeno, basta um laço dentro do outro. Voltando ao cadeado, agora com pistas: os três algarismos estão em ordem crescente, sem repetir, a soma é 15 e o produto é 80.

```python
for a in range(10):
    for b in range(a + 1, 10):
        for c in range(b + 1, 10):
            s = a + b + c
            p = a * b * c
            if s == 15 and p == 80:
                print(a, b, c)
```

```saida
2 5 8
```

Repare onde cada laço **começa**. O `b` começa em `a + 1`, e o `c`, em `b + 1`. Isso garante a ordem crescente e impede que a mesma combinação apareça duas vezes. Em vez de 1.000 candidatas, são 120.

Começar cada laço uma posição depois do anterior serve para escolher **posições de uma lista** sem repetir. Com `range(n)` nos três, o trio (2, 5, 8) apareceria seis vezes, uma para cada ordem.

## itertools: as escolhas prontas {#itertools}

O módulo `itertools` gera as candidatas mais comuns. O que muda de um para outro é se a ordem conta e se pode repetir:

::: comando combinations, permutations e product {#geradores}
```python
from itertools import *

combinations("ABC", 2)
permutations("ABC")
product("AB", repeat=3)
```
representa: Geram todas as escolhas possíveis, uma por vez, para usar em um `for`. Cada uma vem como tupla.
letras:
- `combinations` | Grupos de k itens. A ordem não conta: AB, AC, BC.
- `permutations` | Todas as ordens: ABC, ACB, BAC, BCA, CAB, CBA.
- `product` | k escolhas independentes, podendo repetir: AAA, AAB, ABA…
usar: Quando a força bruta cabe no tempo e o que falta é gerar as candidatas sem erro.
condicoes: Se a questão pede que você **escreva** a geração, use laços ou [recursão](algoritmos/recursao#opcoes). Os módulos não mudam a complexidade.
reconhecer: “Escolha k entre n”, “em que ordem”, “todas as senhas de k letras”.
relacoes: As quantidades de cada um são calculadas em [Combinatória](algoritmos/combinatoria).
:::

```python
from itertools import combinations
from itertools import permutations

for par in combinations("ABC", 2):
    print("".join(par), end=" ")
print()
for ordem in permutations("ABC"):
    print("".join(ordem), end=" ")
print()
```

```saida
AB AC BC 
ABC ACB BAC BCA CAB CBA 
```

## Todos os grupos, com chaves de liga e desliga {#grupos}

Falta o caso “um grupo de qualquer tamanho”. Pense em uma fileira de interruptores, um para cada item: ligado entra, desligado fica de fora. Cada posição dos interruptores é um grupo.

Um número escrito em **binário** é exatamente uma fileira dessas. Com 3 itens, os números de 0 a 7 passam por todas as posições possíveis:

```python
itens = ["A", "B", "C"]
n = len(itens)
for codigo in range(2 ** n):
    grupo = []
    for i in range(n):
        if codigo >> i & 1:
            grupo.append(itens[i])
    print(codigo, grupo)
```

```saida
0 []
1 ['A']
2 ['B']
3 ['A', 'B']
4 ['C']
5 ['A', 'C']
6 ['B', 'C']
7 ['A', 'B', 'C']
```

A linha estranha é `codigo >> i & 1`. `codigo >> i` empurra os algarismos binários `i` casas para a direita, jogando fora os que caem. `& 1` fica só com o último. Juntos, respondem: **o interruptor i está ligado?** Para o 5, que é 101 em binário, os interruptores 0 e 2 estão ligados: A e C.

## Desistir cedo {#podar}

Às vezes dá para descartar milhares de candidatas de uma vez. Dois jeitos simples:

- **Pare quando já deu errado.** No cadeado, se `a + b` já passa de 15, nenhum `c` conserta. Um `break` ali corta o laço de dentro inteiro.
- **Calcule em vez de procurar.** Se `a` e `b` estão escolhidos e a soma é 15, o `c` só pode ser `15 - a - b`. Um laço inteiro vira uma conta e uma conferência.

O segundo é o mais forte: tira um $n$ da complexidade.

::: cuidado O erro da força bruta é esquecer alguém
Como a garantia vem de testar **todas**, o perigo está nas bordas: um `range` que para um antes, um grupo vazio que valia, o caso de levar todos os itens. Antes de confiar, conte quantas candidatas o seu código gerou e compare com a fórmula da tabela.
:::

::: confira
Um enunciado diz: “há no máximo 18 tarefas”. Em outra questão, quase igual, são “até 200 tarefas”. O que muda?
resposta:
Com 18, há $2^{18} = 262.144$ grupos, e testar todos cabe no tempo. Com 200, seriam $2^{200}$, um número de 61 algarismos: nenhum computador termina. A segunda questão pede outra ideia, como um [guloso](algoritmos/gulosos) ou [programação dinâmica](algoritmos/mochila). O tamanho da entrada é a dica.
:::

## Como reconhecer na questão {#reconhecer}

- **Limite pequeno:** n até 10 sugere todas as ordens. Até 20, todos os grupos. Até uns 300, trios.
- **“Qual é o melhor jeito de dividir, escolher ou ordenar”,** com poucos itens: gere todos.
- **Não achou a ideia esperta?** Escreva a força bruta mesmo assim. Ela resolve os testes pequenos, e muita prova dá pontos por eles.
- **Achou a ideia esperta?** Use a força bruta para conferir: rode as duas com entradas pequenas e compare as respostas.

## Exemplos resolvidos {#exemplos}

::: exemplo A melhor ordem de entrega
Você sai do depósito, faz três entregas, nos lugares 1, 2 e 3, e volta. A tabela `d` diz a distância entre cada par de lugares, e o depósito é o 0. Em que ordem a viagem fica mais curta?

resolucao:
1. **O que se escolhe:** uma **ordem** para as entregas. Com três, são 3! = 6. Cabe.
2. **Como gerar:** `permutations([1, 2, 3])`.
3. **Como conferir cada uma:** ponha o depósito no começo e no fim e some as distâncias entre vizinhos.
4. **Guarde a melhor.** Comparar tuplas `(total, ordem)` compara primeiro o total.

```python
from itertools import permutations

d = [[0, 7, 3, 12],
     [7, 0, 6, 4],
     [3, 6, 0, 8],
     [12, 4, 8, 0]]

def total(ordem):
    rota = [0, *ordem, 0]
    soma = 0
    for i in range(len(rota) - 1):
        soma += d[rota[i]][rota[i + 1]]
    return soma

ordens = permutations([1, 2, 3])
print(min((total(o), o) for o in ordens))
```

```saida
(22, (1, 3, 2))
```

A viagem é 7 + 4 + 8 + 3 = 22. Com 9 entregas seriam 362.880 ordens, ainda possível. Com 15, mais de um trilhão. Este problema tem nome, **caixeiro-viajante**, e ninguém conhece um método rápido que sempre acerte.
:::

::: exemplo O que cabe na noite
Você tem 90 minutos e cinco tarefas, de 25, 40, 18, 35 e 52 minutos. Cada uma é feita inteira ou não é feita. Que grupo de tarefas aproveita melhor o tempo?

resolucao:
1. **O que se escolhe:** um **grupo** de qualquer tamanho. São $2^5 = 32$.
2. **Como gerar:** os números de 0 a 31, cada um com cinco interruptores.
3. **Como conferir:** a soma não pode passar de 90 e precisa ser maior que a melhor até agora.

```python
tempos = [25, 40, 18, 35, 52]
limite = 90
n = len(tempos)
melhor, escolha = 0, []
for codigo in range(2 ** n):
    grupo = []
    for i in range(n):
        if codigo >> i & 1:
            grupo.append(tempos[i])
    if melhor < sum(grupo) <= limite:
        melhor = sum(grupo)
        escolha = grupo
print(melhor, escolha)
```

```saida
87 [35, 52]
```

Pegar sempre a maior que cabe daria 52 + 35 = 87 também, mas por sorte. A força bruta não depende de sorte: olhou os 32 grupos.
:::

## Resumo {#resumo}

- Gere todas as candidatas, confira cada uma e guarde a certa. Se nenhuma ficou de fora, está certo.
- Antes de escrever, conte: pares e trios crescem como $n^2$ e $n^3$, grupos como $2^n$, ordens como $n!$.
- Laços que começam em `i + 1` evitam repetir a mesma escolha.
- `combinations`, `permutations` e `product` geram as escolhas prontas.
- Grupos de qualquer tamanho: números de 0 a $2^n - 1$, lidos como interruptores.
- Corte cedo e calcule o que já está determinado.

## Fontes {#fontes}

- Antti Laaksonen, *Competitive Programmer's Handbook*, capítulo 5, Complete search: 5.1, Generating subsets, página 47, 5.2, Generating permutations, página 49, e 5.4, Pruning the search, página 51. [Livro](https://cses.fi/book/book.pdf)
- Documentação do Python em português, módulo `itertools`. [Ler](https://docs.python.org/pt-br/3/library/itertools.html)
- Documentação do Python em português, operações com os algarismos binários de um inteiro. [Ler](https://docs.python.org/pt-br/3/library/stdtypes.html#bitwise-operations-on-integer-types)
- USACO Guide, *Basic Complete Search*. [Ler](https://usaco.guide/bronze/intro-complete)
