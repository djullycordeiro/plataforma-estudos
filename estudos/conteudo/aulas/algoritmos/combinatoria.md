---
de: Algoritmos
assunto: Combinatória
resumo: Como contar escolhas com ordem, sem ordem e com repetição, e fazer essa conta em módulo.
conferida: 2026-12-26
---

## Pódio ou equipe? {#problema}

Oito pessoas correm. De quantos jeitos pode sair o **pódio**, com ouro, prata e bronze? E de quantos jeitos dá para formar uma **equipe** de três?

No pódio, a ordem conta: Ana em primeiro e Bia em segundo não é o mesmo que o contrário. Na equipe, a ordem não existe. São perguntas parecidas com respostas bem diferentes: 336 e 56.

A [força bruta](algoritmos/forca-bruta#itertools) lista todas e conta. Com 8 pessoas, funciona. Com 60, uma equipe de dez já tem 75 bilhões de possibilidades. Esta aula mostra como **contar sem listar**.

## Multiplicar, somar ou subtrair {#regras}

- **Escolhas em sequência multiplicam.** Com 5 camisas, 3 calças e 2 tênis, há 5 × 3 × 2 = 30 conjuntos. Para cada camisa há 3 calças, e para cada par desses há 2 tênis.
- **Casos separados somam.** Com 5 camisas ou 4 vestidos, há 9 escolhas de uma peça. Isso vale quando nada está nos dois casos. Se está, [corrija](algoritmos/matematica#inclusao).
- **Às vezes é mais fácil contar o contrário.** Senhas de 4 algarismos com **pelo menos um** 9: do total de 10.000, tire as que não têm nenhum, que são 9 × 9 × 9 × 9 = 6.561. Sobram 3.439.

## Quando a ordem conta {#ordem}

Monte o pódio. Para o ouro há 8 pessoas. Escolhido o ouro, restam 7 para a prata, e depois 6 para o bronze: 8 × 7 × 6 = 336.

Se todas as posições importam, até a última, a conta vai até 1: 8 × 7 × 6 × 5 × 4 × 3 × 2 × 1. Esse produto se chama **fatorial** de 8 e se escreve 8!. É a quantidade de ordens de 8 coisas. Por definição, 0! = 1: há um jeito de ordenar nada.

O pódio é um fatorial que para no meio, e por isso também se escreve 8! / 5!. Dividir por 5! cancela as posições que não interessam.

## Quando a ordem não conta {#grupos}

Volte à equipe. Ana, Bia e Caio aparecem em **seis** pódios: 3 × 2 × 1, um para cada ordem dos três. Mas formam uma equipe só. Então cada equipe foi contada 6 vezes, e a quantidade certa é 336 / 6 = 56.

::: formula Combinações {#combinacoes}
$$ C(n, k) = \frac{n!}{k! \, (n - k)!} $$
representa: De quantos jeitos dá para escolher k coisas entre n, sem repetir e sem ligar para a ordem.
letras:
- $n$ | quantas coisas há para escolher | contagem
- $k$ | quantas serão escolhidas, de 0 a n | contagem
- $k!$ | as ordens das escolhidas, que aqui são a mesma escolha | contagem
- $(n - k)!$ | as ordens das que ficaram de fora, que também não importam | contagem
usar: Para contar grupos: equipes, duplas, comissões, cartas na mão.
condicoes: Ninguém é escolhido duas vezes. Se k é maior que n, a resposta é 0.
reconhecer: Troque dois escolhidos de lugar. Se a escolha continua a mesma, é combinação.
relacoes: $C(n, k) = C(n, n - k)$, porque escolher quem vai é o mesmo que escolher quem fica.
:::

```python
from math import comb, perm

print(perm(8, 3), comb(8, 3))
print(comb(8, 3), comb(8, 5))
print(comb(60, 10))
```

```saida
336 56
56 56
75394027566
```

`perm` conta com ordem, e `comb` conta sem ordem.

## Coisas repetidas {#repetidas}

Quantos códigos diferentes têm três zeros e dois uns, como 00101? Se fossem cinco símbolos distintos, seriam 5! = 120. Mas trocar dois zeros de lugar não muda o código. Cada um foi contado uma vez para cada ordem dos zeros e para cada ordem dos uns: 3! × 2! = 12 vezes. São 120 / 12 = 10.

O raciocínio é sempre o mesmo: **conte tudo como se fosse diferente e divida pelas trocas que não mudam nada**.

Esse 10 é também a quantidade de caminhos no [tabuleiro de 3 por 4](algoritmos/grade#ordem). Um caminho é uma sequência de 3 passos para a direita e 2 para baixo, em qualquer ordem.

## O triângulo {#triangulo}

Há outro modo de chegar a C(n, k), sem fatorial. Olhe para uma pessoa qualquer, a última da lista. Ou ela **entra** no grupo, e faltam k − 1 entre as outras n − 1, ou ela **fica de fora**, e faltam k entre as outras n − 1:

$$ C(n, k) = C(n{-}1, k{-}1) + C(n{-}1, k) $$

É uma [relação de programação dinâmica](algoritmos/primeira-dp#relacao). Preenchida linha por linha, ela forma o triângulo de Pascal:

```python
linha = [1]
for n in range(6):
    print(linha)
    meio = []
    for a, b in zip(linha, linha[1:]):
        meio.append(a + b)
    linha = [1] + meio + [1]
```

```saida
[1]
[1, 1]
[1, 2, 1]
[1, 3, 3, 1]
[1, 4, 6, 4, 1]
[1, 5, 10, 10, 5, 1]
```

A última linha tem C(5, k) para k de 0 a 5, e o 10 está lá. A vantagem do triângulo é que ele **só soma**. Então funciona com módulo sem nenhum cuidado a mais. O preço é o tamanho: até n perto de 2.000, cabe.

## Em módulo, não se divide {#modulo}

O fatorial de 200.000 tem 973.351 algarismos. Por isso as questões pedem o [resto](algoritmos/modulo) por 1.000.000.007. Nas multiplicações, basta tirar o resto a cada passo. Mas a fórmula tem uma **divisão**, e para ela a regra dos restos não vale.

Veja em um círculo pequeno, módulo 7. Sabemos que 12 / 3 = 4. Pelos restos, 12 vira 5, e 5 / 3 nem é inteiro.

A saída é trocar “dividir por 3” por “multiplicar por um número que **desfaz** o 3”. Módulo 7, esse número é o 5, porque 3 × 5 = 15, que tem resto 1. Confira: 5 × 5 = 25, que tem resto 4. É a resposta certa.

::: formula Inverso em módulo {#inverso}
$$ a \cdot a^{m - 2} \equiv 1 $$
representa: Quando m é primo, $a^{m-2}$ desfaz a multiplicação por a. Multiplicar por ele equivale a dividir por a.
letras:
- $a$ | o número que estava no denominador | inteiro que não é múltiplo de m
- $m$ | o módulo, um número primo, como 1.000.000.007 | primo
- $\equiv$ | “tem o mesmo resto por m que” | comparação
usar: Para calcular uma divisão exata quando só se guardam os restos.
condicoes: m precisa ser **primo**, e a não pode ser múltiplo de m. O resultado vem do pequeno teorema de Fermat.
reconhecer: Uma fórmula com fração e a frase “devolva o resto por 1.000.000.007”.
relacoes: O expoente é enorme, então use a [potência rápida](algoritmos/modulo#potencia): `pow(a, m - 2, m)`. O Python também aceita `pow(a, -1, m)`.
:::

Se há muitas perguntas, não recalcule os fatoriais. Eles são uma [soma de prefixos](algoritmos/prefixos) com produto no lugar da soma: cada um é o anterior vezes o próximo número. Monte a lista uma vez, com o resto a cada passo, e cada pergunta vira três consultas e um inverso.

::: cuidado Escolher em etapas conta grupos repetidos
Entre 6 programadores e 5 designers, quantas equipes de 4 têm **pelo menos um** designer? Parece natural escolher um designer, de 5 jeitos, e completar com 3 das outras 10 pessoas, de 120 jeitos: 600. Mas só existem C(11, 4) = 330 equipes no total! Uma equipe com duas designers, Lia e Bel, foi contada duas vezes: uma com a Lia escolhida primeiro e outra com a Bel. Conte pelo contrário: 330 menos as C(6, 4) = 15 sem nenhum designer. São 315.
:::

::: confira
De quantos jeitos dá para escolher 48 pessoas entre 50?
resposta:
Escolher as 48 que vão é escolher as 2 que ficam: 50 × 49 / 2 = 1.225. Sempre que k passa da metade de n, troque k por n − k. A conta fica muito menor.
:::

## Como reconhecer na questão {#reconhecer}

- **Cargos, posições, senhas, filas:** a ordem conta. Multiplique as opções de cada lugar.
- **Grupos, equipes, duplas, apertos de mão:** a ordem não conta. Combinação.
- **Símbolos iguais, como letras de uma palavra:** conte tudo e divida pelas trocas que não mudam nada.
- **“Pelo menos um”:** conte o total e tire os que não têm nenhum.
- **“Resto por 1.000.000.007” com muitas perguntas:** fatoriais prontos e inverso.
- **Dúvida na conta?** Liste com `itertools` em um caso pequeno e compare.

## Exemplos resolvidos {#exemplos}

::: exemplo Uma equipe com regra
Há 6 programadores e 5 designers. Quantas equipes de 4 pessoas têm **exatamente** 2 designers? Confira listando todas.

resolucao:
1. **Duas escolhas em sequência:** os 2 designers e os 2 programadores. Uma não interfere na outra, então multiplique.
2. **Designers:** C(5, 2) = 10. **Programadores:** C(6, 2) = 15.
3. **O total:** 10 × 15 = 150.
4. **Por que aqui não há repetição?** Porque as duas etapas escolhem de grupos separados. Uma equipe só pode ser montada de um jeito.

```python
from itertools import combinations
from math import comb

pessoas = ["prog"] * 6 + ["des"] * 5
certas = 0
for equipe in combinations(pessoas, 4):
    if equipe.count("des") == 2:
        certas += 1
print(certas)
print(comb(5, 2) * comb(6, 2))
```

```saida
150
150
```

`combinations` escolhe por posição, então trata as seis pessoas de mesmo texto como diferentes, que é o que queremos.
:::

::: exemplo Os caminhos do tabuleiro, em módulo
Em um tabuleiro com L linhas e C colunas, sem obstáculos, andando só para a direita ou para baixo, quantos caminhos há até o canto oposto? Devolva o resto por 1.000.000.007.

resolucao:
1. **Um caminho é uma ordem** de L − 1 passos para baixo e C − 1 para a direita.
2. **São coisas repetidas:** o fatorial do total, dividido pelos fatoriais de cada tipo.
3. **A divisão em módulo** vira multiplicação pelo inverso.
4. **A conferência:** os tabuleiros de 3 por 4 e de 20 por 20 têm de dar o mesmo que a tabela da aula de [Grade](algoritmos/grade#ordem).

```python
M = 1000000007

def fatorial(n):
    r = 1
    for i in range(2, n + 1):
        r = r * i % M
    return r

def caminhos(linhas, colunas):
    a, b = linhas - 1, colunas - 1
    cima = fatorial(a + b)
    baixo = fatorial(a) * fatorial(b)
    return cima * pow(baixo, -1, M) % M

print(caminhos(3, 4))
print(caminhos(20, 20))
print(35345263800 % M)
print(caminhos(1000, 1000))
```

```saida
10
345263555
345263555
965601742
```

A tabela faria um milhão de somas no último caso. A fórmula faz umas 4 mil multiplicações. Com obstáculos, porém, só a tabela serve.
:::

## Resumo {#resumo}

- Em sequência, multiplique. Casos separados, some. “Pelo menos um”, conte o contrário.
- Com ordem: n × (n − 1) × …, uma opção a menos em cada lugar.
- Sem ordem: divida pelas ordens dos escolhidos. Isso é C(n, k).
- Com repetidos: divida pelas trocas que não mudam nada.
- Em módulo primo, dividir por a é multiplicar por $a^{m-2}$.
- O triângulo de Pascal só usa somas, e serve para n pequeno.

## Fontes {#fontes}

- Antti Laaksonen, *Competitive Programmer's Handbook*, capítulo 22, Combinatorics, página 207, e seção 21.2, Modular arithmetic, página 201, com o teorema de Fermat. [Livro](https://cses.fi/book/book.pdf)
- cp-algorithms, *Binomial Coefficients*, com o triângulo e a conta em módulo. [Ler](https://cp-algorithms.com/combinatorics/binomial-coefficients.html)
- cp-algorithms, *Modular Inverse*. [Ler](https://cp-algorithms.com/algebra/module-inverse.html)
- Documentação do Python em português, `math.comb` e `math.perm`. [Ler](https://docs.python.org/pt-br/3/library/math.html#math.comb)
