---
de: Algoritmos
assunto: MDC
resumo: Como achar o maior divisor comum de números enormes em poucas divisões, e usá-lo no mínimo múltiplo comum.
conferida: 2026-12-26
---

## O maior azulejo que serve {#problema}

Um piso mede 48 por 18 palmos. Você quer cobri-lo com azulejos **quadrados e iguais**, sem cortar nenhum, e com o maior tamanho possível. Qual é o lado do azulejo?

O lado precisa caber um número exato de vezes em 48 e em 18. Ou seja, precisa **dividir** os dois. Os divisores de 48 são 1, 2, 3, 4, 6, 8, 12, 16, 24 e 48. Os de 18 são 1, 2, 3, 6, 9 e 18. Aparecem nas duas listas o 1, o 2, o 3 e o 6. O maior deles é 6, o **máximo divisor comum**, ou MDC.

Com números pequenos, fazer as listas basta. Com 18 algarismos, não. Testar um candidato por vez, a 10 milhões por segundo, levaria mais de 3.000 anos. O algoritmo de Euclides chega à resposta com menos de 90 divisões.

## A ideia: recortar quadrados {#ideia}

Pegue o piso e recorte os maiores quadrados possíveis, de 18 por 18. Cabem dois, e sobra um pedaço de 12 por 18.

O azulejo que procuramos divide 18, então ele cobre esses quadrados com certeza. Só falta ele cobrir também **a sobra**. O problema diminuiu: qual é o maior azulejo para 18 por 12?

Repita. De 18 por 12 sai um quadrado de 12, e sobra 12 por 6. De 12 por 6 saem dois quadrados de 6, e não sobra nada. Quando não sobra nada, o último quadrado é a resposta.

![Retângulo de 48 por 18 dividido em dois quadrados de lado 18, um de lado 12 e dois de lado 6.](azulejos.svg "Dois quadrados de 18, um de 12 e dois de 6. O azulejo de 6 cobre todos eles.")

Tirar quadrados até não caber mais é dividir e ficar com o [resto](algoritmos/matematica#resto): 48 = 2 × 18 + 12.

## Por que o resto serve no lugar do maior {#por-que}

O desenho convence, e a conta prova. Escreva a divisão: $a = q \cdot b + r$.

- Se um número divide b e r, ele divide $q \cdot b + r$, que é a.
- Se um número divide a e b, ele divide $a - q \cdot b$, que é r.

Então os divisores comuns de a e b são **exatamente os mesmos** que os de b e r. Se as duas listas são iguais, o maior de cada uma também é.

::: formula Algoritmo de Euclides {#euclides}
$$ \text{mdc}(a, b) = \text{mdc}(b, r) $$
representa: O maior divisor comum não muda quando o par (a, b) é trocado por (b, r), que tem números menores.
letras:
- $a$, $b$ | os dois números | inteiros positivos
- $r$ | o resto de a dividido por b, `a % b` | de 0 até b − 1
usar: Para dividir coisas em partes iguais do maior tamanho, simplificar frações e calcular o mínimo múltiplo comum.
condicoes: A troca para quando o resto chega a 0. Aí $\text{mdc}(a, 0) = a$, porque qualquer número divide o 0.
reconhecer: “O maior tamanho igual”, “sem sobrar nada”, “simplifique”.
relacoes: O Python já tem `math.gcd(a, b)`. O [mínimo múltiplo comum](#mmc) sai dele com uma conta.
:::

```python
def mdc(a, b):
    while b != 0:
        a, b = b, a % b
    return a

print(mdc(48, 18))
print(mdc(10 ** 17, 48))
```

```saida
6
16
```

| a | b | a % b |
| 48 | 18 | 12 |
| 18 | 12 | 6 |
| 12 | 6 | 0 |
| 6 | 0 | acabou: é 6 |

Não importa qual vem primeiro. Em `mdc(18, 48)`, o resto de 18 por 48 é o próprio 18, então a primeira volta só troca os dois de lugar.

::: cuidado As duas trocas são ao mesmo tempo
Em `a, b = b, a % b`, o Python calcula o lado direito inteiro antes de guardar. Se você escrever `a = b` em uma linha e `b = a % b` na outra, a segunda já usa o a novo, calcula b % b e dá 0. O laço para na primeira volta, com a resposta errada. Em Java ou C, guarde o resto em uma variável antes das trocas.
:::

## Por que ele para, e tão rápido {#custo}

**Ele para** porque o resto é sempre menor que o divisor. O b diminui a cada volta e nunca fica negativo, então em algum momento chega a 0.

**Ele é rápido** porque o resto é sempre menor que a metade de a, quando b não é maior que a:

- Se b é no máximo a metade de a, o resto é menor que b. Logo, é menor que a metade.
- Se b passa da metade de a, ele cabe uma vez só, e o resto é a − b. Também é menor que a metade.

Em duas voltas, esse resto ocupa o lugar de a. Ou seja: a cada duas voltas, o número cai para menos da metade. É o mesmo efeito da [busca binária](algoritmos/busca-binaria), e o custo é $O(\log n)$.

## Mínimo múltiplo comum {#mmc}

Duas engrenagens encaixadas têm 12 e 18 dentes. Você marca os dois dentes que estão se tocando. Depois de quantos dentes as marcas se encontram de novo?

A primeira volta à posição inicial a cada 12 dentes, e a segunda a cada 18. O encontro acontece no menor número que é múltiplo dos dois, o **mínimo múltiplo comum**, ou MMC. Os múltiplos de 12 são 12, 24, 36. Os de 18 são 18, 36. É 36: três voltas de uma e duas da outra.

::: formula Mínimo múltiplo comum {#formula-mmc}
$$ \text{mmc}(a, b) = \frac{a \cdot b}{\text{mdc}(a, b)} $$
representa: O menor número positivo que é múltiplo de a e de b ao mesmo tempo.
letras:
- $a$, $b$ | os dois números | inteiros positivos
- $\text{mdc}(a, b)$ | o maior divisor comum, que o produto conta duas vezes | inteiro positivo
usar: Quando coisas com ritmos diferentes precisam coincidir, e para somar frações.
condicoes: Vale para dois números. Com três, faça de dois em dois: o MMC dos dois primeiros, depois com o terceiro.
reconhecer: “Quando vão se encontrar de novo”, “a cada a… e a cada b…”.
relacoes: Serve para [contar múltiplos de um ou de outro](algoritmos/matematica#inclusao). O Python tem `math.lcm`.
:::

Por que dividir pelo MDC? Separe a parte comum: 12 = 6 × 2 e 18 = 6 × 3. O produto 12 × 18 tem o 6 duas vezes. Um múltiplo dos dois só precisa dele uma vez: 6 × 2 × 3 = 36.

::: cuidado Use // também aqui
A divisão é exata, então parece que tanto faz `/` ou `//`. Não faz. A barra simples passa por um número com vírgula, que só guarda uns 16 algarismos. Com números grandes, os últimos se perdem sem aviso. Em outras linguagens, divida **antes** de multiplicar, `a / mdc * b`, para o produto não passar do limite do tipo.
:::

```python
a = 10 ** 17 + 1
print(int(a * 6 / 6))
print(a * 6 // 6)
```

```saida
100000000000000000
100000000000000001
```

::: confira
Qual é o MDC de dois números seguidos, como 2026 e 2027?
resposta:
É 1, sempre. O resto de 2027 por 2026 é 1, e o resto de 2026 por 1 é 0. De outro jeito: um divisor comum dos dois também divide a diferença entre eles, que é 1.
:::

## Como reconhecer na questão {#reconhecer}

- **“O maior pedaço igual, sem sobra”:** MDC.
- **“Postes, árvores ou marcas à mesma distância”:** MDC das medidas.
- **“Quando vão coincidir de novo”:** MMC.
- **“A fração mais simples”:** divida os dois lados pelo MDC.
- **Vários números de uma vez:** vá acumulando, `m = mdc(m, x)`, começando com `m = 0`.
- **Números com 18 algarismos:** nenhum laço de 1 até n termina. É Euclides.

## Exemplos resolvidos {#exemplos}

::: exemplo A cerca com menos estacas
Um terreno triangular tem lados de 84, 60 e 96 metros. As estacas da cerca ficam todas à mesma distância, em metros inteiros, e há uma em cada canto. Qual é o menor número de estacas?

resolucao:
1. **Menos estacas** significa a maior distância possível entre elas.
2. **Uma em cada canto** significa que a distância cabe um número exato de vezes em cada lado. Ela divide 84, 60 e 96.
3. **A maior que divide os três** é o MDC. Acumule de dois em dois.
4. **Quantas são?** Em volta fechada, uma estaca para cada trecho: o perímetro dividido pela distância.

```python
def mdc(a, b):
    while b != 0:
        a, b = b, a % b
    return a

lados = [84, 60, 96]
distancia = 0
for lado in lados:
    distancia = mdc(distancia, lado)
print(distancia)
print(sum(lados) // distancia)
```

```saida
12
20
```

Começar com 0 funciona porque mdc(0, x) é x. São 7 + 5 + 8 = 20 trechos.
:::

::: exemplo Somar frações sem arredondar
Quanto é 5/12 + 7/18, na forma mais simples?

resolucao:
1. **O mesmo denominador:** um número que seja múltiplo de 12 e de 18. O menor é o MMC, 36.
2. **Ajuste os de cima:** 36 é 3 × 12, então 5/12 = 15/36. E 36 é 2 × 18, então 7/18 = 14/36.
3. **Some:** 15 + 14 = 29. São 29/36.
4. **Simplifique:** divida os dois lados pelo MDC deles. Aqui ele é 1, e a fração já está pronta.

```python
from math import gcd

def soma(a, b, c, d):
    baixo = b // gcd(b, d) * d
    cima = a * (baixo // b)
    cima += c * (baixo // d)
    corte = gcd(cima, baixo)
    return cima // corte, baixo // corte

print(soma(5, 12, 7, 18))
print(soma(1, 6, 1, 3))
```

```saida
(29, 36)
(1, 2)
```

No segundo teste, 1/6 + 2/6 = 3/6, e o MDC de 3 e 6 transforma isso em 1/2.
:::

## Resumo {#resumo}

- O MDC é o maior número que divide os dois. Serve para o maior pedaço igual sem sobra.
- Troque (a, b) por (b, a % b) até o b virar 0. O a é a resposta.
- Funciona porque os divisores comuns não mudam nessa troca.
- Para porque o resto sempre diminui. É rápido porque ele cai para menos da metade a cada duas voltas.
- MMC: a × b dividido pelo MDC, sempre com `//`.

## Fontes {#fontes}

- Antti Laaksonen, *Competitive Programmer's Handbook*, seção 21.1, Primes and factors, página 197, com a parte Euclid's algorithm. [Livro](https://cses.fi/book/book.pdf)
- cp-algorithms, *Euclidean algorithm for computing the greatest common divisor*, com a estimativa do tempo e o mínimo múltiplo comum. [Ler](https://cp-algorithms.com/algebra/euclid-algorithm.html)
- Documentação do Python em português, `math.gcd` e `math.lcm`. [Ler](https://docs.python.org/pt-br/3/library/math.html#math.gcd)
