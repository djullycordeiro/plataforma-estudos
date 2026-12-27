---
de: Algoritmos
assunto: Grade
resumo: Como contar ou comparar caminhos em um tabuleiro olhando só de onde se chega a cada casa.
conferida: 2026-12-26
---

## Quantos caminhos até o outro canto? {#problema}

Um robô está no canto de cima, à esquerda, de um tabuleiro de 3 linhas e 4 colunas. Ele só anda para a direita ou para baixo. De quantos jeitos chega ao canto oposto?

Dá para desenhar todos: são 10. Em um tabuleiro de 20 por 20, são 35.345.263.800. Ninguém percorre isso, mas dá para **contar** com menos de 400 somas. É uma [programação dinâmica](algoritmos/primeira-dp) em que cada caso é uma casa do tabuleiro.

## De onde se chega a uma casa {#relacao}

Fique em uma casa e olhe para trás. O último passo veio **de cima** ou **da esquerda**. Não há outra entrada. Cada caminho que chegava à casa de cima vira um caminho até aqui, e o mesmo vale para a da esquerda. Então a quantidade daqui é a soma das duas.

![Tabuleiro de 3 linhas e 4 colunas com as quantidades 1, 1, 1, 1; 1, 2, 3, 4; 1, 3, 6, 10. Duas setas chegam ao 6, uma do 3 de cima e outra do 3 da esquerda.](chegar.svg "O 6 é 3 + 3: os caminhos que chegam por cima e os que chegam pela esquerda.")

::: formula Caminhos até uma casa {#caminhos}
$$ c(i, j) = c(i - 1, j) + c(i, j - 1) $$
representa: A quantidade de caminhos do início até a casa da linha i e coluna j.
letras:
- $c(i, j)$ | caminhos que terminam nesta casa | contagem
- $c(i - 1, j)$ | os que chegam pela casa de cima | contagem
- $c(i, j - 1)$ | os que chegam pela casa da esquerda | contagem
usar: Para contar caminhos quando só se anda para a direita e para baixo.
condicoes: O movimento não pode voltar. Se pode, a pergunta costuma ser outra, o [menor número de passos](algoritmos/bfs).
reconhecer: “Só para a direita ou para baixo”.
relacoes: Se mais um movimento é permitido, como a diagonal, entra mais uma parcela na soma.
:::

Na borda falta uma das entradas: na primeira linha só se chega pela esquerda, e na primeira coluna só por cima. O que está fora do tabuleiro vale 0. No início há 1 caminho, o de não andar.

## A ordem de preencher {#ordem}

Vá linha por linha, da esquerda para a direita. Quando a conta chega a uma casa, a de cima e a da esquerda já estão prontas:

```python
def caminhos(linhas, colunas):
    c = [[1] * colunas
         for _ in range(linhas)]
    for i in range(1, linhas):
        for j in range(1, colunas):
            cima = c[i - 1][j]
            esquerda = c[i][j - 1]
            c[i][j] = cima + esquerda
    return c

for linha in caminhos(3, 4):
    print(linha)
print(caminhos(20, 20)[-1][-1])
```

```saida
[1, 1, 1, 1]
[1, 2, 3, 4]
[1, 3, 6, 10]
35345263800
```

O custo é o número de casas. Um tabuleiro de 1.000 por 1.000 são um milhão de somas.

Sem obstáculos, existe até uma conta direta: são 2 passos para baixo e 3 para a direita, em qualquer ordem, e contar ordens é assunto de [Combinatória](algoritmos/combinatoria). Com obstáculos, ela deixa de servir. A tabela continua servindo.

## Com obstáculos {#obstaculos}

Em uma casa bloqueada, a quantidade é **0**: nenhum caminho passa por ela. As outras casas continuam somando as duas entradas, e o zero faz o resto sozinho. Com um obstáculo na linha 2, coluna 2:

| Linha | Col. 1 | Col. 2 | Col. 3 | Col. 4 |
| 1 | 1 | 1 | 1 | 1 |
| 2 | 1 | 0 | 1 | 2 |
| 3 | 1 | 1 | 2 | 4 |

Sobraram 4 dos 10 caminhos.

::: cuidado Obstáculo na borda
Preencher a primeira linha inteira com 1 só está certo quando ela está livre. Se a terceira casa dessa linha está bloqueada, a quarta também fica com 0, porque só se chegava a ela pela terceira. O jeito seguro é não tratar a borda à parte: use a mesma soma em todas as casas, contando 0 para o que está fora.
:::

## O melhor caminho {#melhor}

Se cada casa tem um valor, a mesma tabela responde outra pergunta: qual caminho soma mais, ou menos? As duas entradas são as mesmas. O que muda é que, em vez de somar as duas, você **escolhe a melhor** e acrescenta o valor da casa.

Por que não ir sempre para o vizinho mais barato? Veja estes custos:

| Linha | Col. 1 | Col. 2 | Col. 3 |
| 1 | 1 | 2 | 9 |
| 2 | 4 | 9 | 1 |
| 3 | 1 | 1 | 1 |

Do começo, o vizinho mais barato é o 2. Só que depois dele há um 9 dos dois lados, e o total é 14. Pelo 4, o total é 1 + 4 + 1 + 1 + 1 = 8. A tabela não cai nisso, porque guarda o melhor até **cada** casa e só escolhe quando conhece as duas entradas.

## Uma linha basta {#uma-linha}

Cada linha usa só a de cima. Então é possível guardar uma lista só e atualizá-la no lugar:

```python
def caminhos(linhas, colunas):
    c = [1] * colunas
    for _ in range(linhas - 1):
        for j in range(1, colunas):
            c[j] += c[j - 1]
    return c[-1]

print(caminhos(3, 4))
```

```saida
10
```

No momento da soma, `c[j]` ainda tem o valor da linha **de cima**, e `c[j - 1]` já tem o da linha atual, **à esquerda**. São exatamente as duas entradas. Esse truque volta na aula de [Mochila](algoritmos/mochila#uma-linha).

::: confira
Em um tabuleiro de 3 por 3 com a casa do meio bloqueada, quantos caminhos existem?
resposta:
São 2: um contorna por cima e pela direita, o outro pela esquerda e por baixo. Pela tabela, as linhas são 1, 1, 1, depois 1, 0, 1 e por fim 1, 1, 2.
:::

## Como reconhecer na questão {#reconhecer}

- **“Só para a direita ou para baixo”, “quantos caminhos”:** soma das duas entradas.
- **“Menor custo” ou “maior total”, com o mesmo movimento:** melhor das duas entradas mais o valor da casa.
- **Pode andar para os quatro lados:** não é esta tabela, porque não há ordem para preencher. Com passos iguais, use [BFS](algoritmos/bfs).
- **Comparar dois textos ou duas listas:** a grade está escondida. Uma palavra nas linhas, a outra nas colunas. Veja o segundo exemplo.

## Exemplos resolvidos {#exemplos}

::: exemplo A pirâmide de pontos
Em uma pirâmide de números, você começa no topo. A cada passo, desce para o número logo abaixo ou para o vizinho à direita dele. Qual é o maior total?

resolucao:
1. **O guloso falha.** Com as linhas 5, depois 9 6, depois 1 2 8, depois 4 3 7 1, ir para o maior dá 5 + 9 + 2 + 7 = 23.
2. **O caso:** o melhor total **daquela casa até a base**.
3. **A escolha:** descer reto ou para a direita. Fique com a melhor das duas e some o valor da casa.
4. **A ordem:** de baixo para cima. Assim as duas saídas já estão prontas, nenhuma casa fica sem vizinho, e a resposta aparece no topo.

```python
piramide = [[5],
            [9, 6],
            [1, 2, 8],
            [4, 3, 7, 1]]
melhor = piramide[-1]
for linha in piramide[-2::-1]:
    nova = []
    for j, v in enumerate(linha):
        m = max(melhor[j], melhor[j + 1])
        nova.append(v + m)
    melhor = nova
    print(melhor)
```

```saida
[5, 9, 15]
[18, 21]
[26]
```

O melhor é 5 + 6 + 8 + 7 = 26. `piramide[-2::-1]` percorre as linhas da penúltima até a primeira.
:::

::: exemplo Quantas letras em comum, na ordem
Quantas letras dá para manter de CASA e de CAIXA, sem trocar a ordem, de modo que o que sobra seja igual nas duas?

resolucao:
1. **O caso:** t(i, j) é a resposta usando só as i primeiras letras de uma palavra e as j primeiras da outra. É uma grade.
2. **As últimas letras são iguais?** Fique com ela: 1 mais a resposta sem as duas, que está na **diagonal**.
3. **São diferentes?** Pelo menos uma das duas sobra. Descarte uma ou a outra, e fique com o melhor entre **cima** e **esquerda**.
4. **A borda:** com uma palavra vazia, a resposta é 0.

```python
def em_comum(a, b):
    t = [[0] * (len(b) + 1)
         for _ in range(len(a) + 1)]
    for i, x in enumerate(a, 1):
        for j, y in enumerate(b, 1):
            if x == y:
                t[i][j] = t[i-1][j-1] + 1
            else:
                t[i][j] = max(t[i-1][j],
                              t[i][j-1])
    return t

t = em_comum("CASA", "CAIXA")
for letra, linha in zip("CASA", t[1:]):
    print(letra, linha[1:])
t = em_comum("PRATO", "PATROA")
print(t[-1][-1])
```

```saida
C [1, 1, 1, 1, 1]
A [1, 2, 2, 2, 2]
S [1, 2, 2, 2, 2]
A [1, 2, 2, 2, 3]
4
```

As colunas são C, A, I, X e A. A última casa vale 3: as letras C, A, A. Comparar duas versões de um texto é este mesmo problema, com linhas no lugar de letras.
:::

## Resumo {#resumo}

- Cada casa só pode ser alcançada por cima ou pela esquerda. Some as duas para contar caminhos.
- Obstáculo vale 0, e o que está fora do tabuleiro também.
- Para o melhor caminho, escolha a melhor entrada e acrescente o valor da casa.
- Preencha em uma ordem em que as entradas já estejam prontas.
- Uma lista só basta, porque cada linha usa apenas a anterior.
- Duas palavras também formam uma grade.

## Fontes {#fontes}

- Antti Laaksonen, *Competitive Programmer's Handbook*, seções 7.3, Paths in a grid, página 71, e 7.5, Edit distance, página 74. [Livro](https://cses.fi/book/book.pdf)
- MIT 6.006, primavera de 2020, aula 16, Dynamic Programming, Part 2, com a maior subsequência em comum. [Notas de aula](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)
- cp-algorithms, *Introduction to Dynamic Programming*. [Ler](https://cp-algorithms.com/dynamic_programming/intro-to-dp.html)
