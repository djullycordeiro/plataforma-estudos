---
de: Algoritmos
assunto: Laços
resumo: Como percorrer os dados uma vez só, guardando no caminho apenas o que a resposta precisa.
conferida: 2026-12-26
---

## Repetir com um objetivo {#problema}

Imagine que alguém lê para você, em voz alta, uma lista de mil preços. No fim, vai perguntar qual foi o maior. Você não precisa decorar os mil. Basta guardar **um** número, o maior que ouviu até agora, e trocar quando aparecer outro maior.

Quase todo laço útil funciona assim. Há três partes:

1. **Antes:** com que valor a memória começa.
2. **Durante:** o que muda a cada item.
3. **Depois:** como a memória vira a resposta.

Escrever um laço é decidir essas três coisas. Esta aula mostra as formas que mais se repetem.

## Percorrer: por valor ou por posição {#percorrer}

```python
precos = [30, 12, 45]

for preco in precos:            # só o valor
    print(preco)

for i in range(len(precos)):    # só a posição
    print(i, precos[i])

for i, preco in enumerate(precos):  # os dois
    print(i, preco)
```

Use o primeiro sempre que a posição não importar. É o mais curto, e não há como errar o índice.

`range(a, b)` começa em `a` e para **antes** de `b`. Por isso `range(5)` dá 0, 1, 2, 3 e 4: cinco números, que são justamente as posições de uma lista de tamanho 5.

```python
print(list(range(5)))
print(list(range(1, 6)))
print(list(range(10, 0, -3)))
```

```saida
[0, 1, 2, 3, 4]
[1, 2, 3, 4, 5]
[10, 7, 4, 1]
```

## Acumular {#acumular}

Para somar uma lista, a memória é a soma até agora. Ela começa em 0, porque somar 0 não muda nada.

```python
valores = [4, 7, 1]
soma = 0
for valor in valores:
    soma += valor
print(soma)
```

```saida
12
```

Acompanhe com um lápis. Esta tabela, chamada **teste de mesa**, é a melhor ferramenta para achar erro em laço:

| Volta | valor | soma antes | soma depois |
| 1 | 4 | 0 | 4 |
| 2 | 7 | 4 | 11 |
| 3 | 1 | 11 | 12 |

::: comando O acumulador {#acumulador}
```python
total = inicio
for valor in lista:
    if condicao:
        total = novo_total
```
representa: Percorre a lista uma vez e mantém em uma variável o resultado de tudo o que já passou.
letras:
- `total = inicio` | O valor que não altera a conta: 0 para soma e contagem, 1 para produto, lista vazia para juntar itens.
- `if condicao` | Opcional. Escolhe quais itens contam.
- `total = novo_total` | O novo resultado, feito com o anterior e o item de agora.
usar: Para somar, contar, multiplicar, juntar. Tudo em que o resultado de hoje se faz com o de ontem mais um item.
condicoes: O início fica **fora** do laço. Dentro, ele zeraria a cada volta.
reconhecer: “Quantos”, “a soma de”, “o total de”, “todos os que”.
relacoes: `sum(lista)` e `len(lista)` já fazem os casos mais simples. O laço serve quando há uma condição ou mais de uma conta ao mesmo tempo.
:::

## Guardar o melhor até agora {#melhor}

Para achar o maior, a memória é o maior já visto. Com que valor começar? Zero parece natural, e está errado:

```python
temperaturas = [-5, -2, -9]
maior = 0
for t in temperaturas:
    if t > maior:
        maior = t
print(maior)
```

```saida
0
```

Zero nem está na lista. O começo certo é o **primeiro item**, que com certeza está lá:

```python
temperaturas = [-5, -2, -9]
maior = temperaturas[0]
for t in temperaturas:
    if t > maior:
        maior = t
print(maior)
```

```saida
-2
```

Se a pergunta for “onde está o maior?”, guarde a **posição** em vez do valor. Com a posição você chega ao valor, mas com o valor não chega à posição:

```python
temperaturas = [-5, -2, -9]
onde = 0
for i in range(1, len(temperaturas)):
    if temperaturas[i] > temperaturas[onde]:
        onde = i
print(onde, temperaturas[onde])
```

```saida
1 -2
```

::: cuidado Maior, ou maior ou igual?
Em caso de empate, `>` mantém o primeiro que apareceu, e `>=` troca pelo último. O enunciado quase sempre diz qual ele quer.
:::

## Comparar com o anterior {#anterior}

Algumas perguntas são sobre **vizinhos**: subiu ou desceu? Mudou? A memória, então, é o item anterior. O jeito mais simples é percorrer as posições a partir da segunda:

```python
vendas = [10, 14, 13, 20, 26]
subidas = 0
for i in range(1, len(vendas)):
    if vendas[i] > vendas[i - 1]:
        subidas += 1
print(subidas)
```

```saida
3
```

Começar em 1 é essencial. Em Python, `vendas[-1]` é o **último** item, então com `i = 0` não haveria erro: haveria uma comparação sem sentido, e a resposta sairia errada em silêncio.

Uma lista de n itens tem n − 1 pares de vizinhos. Se o seu laço dá n voltas, desconfie.

## Quando não se sabe quantas voltas: while {#while}

`for` serve quando dá para dizer o que será percorrido. `while` serve quando só se sabe a condição de parar:

```python
n = 2026
algarismos = 0
while n > 0:
    n //= 10
    algarismos += 1
print(algarismos)
```

```saida
4
```

Cada volta apaga o último algarismo: 2026, 202, 20, 2, 0. Quando chega a 0, para.

Todo `while` precisa de algo que **caminhe para o fim** a cada volta. Aqui, `n` sempre diminui. Se você esquecer essa linha, o programa não termina, e o corretor responde “tempo esgotado”.

## Como saber se o laço está certo {#invariante}

Existe uma forma de se convencer sem rodar. Ache uma frase que seja verdadeira **ao fim de cada volta**. Para o maior: “`maior` é o maior dos itens que já passaram”. Depois confira três momentos:

1. **No começo:** é verdade antes da primeira volta? Com o primeiro item, sim.
2. **Em cada volta:** se era verdade antes, continua sendo depois? Sim, porque a troca só acontece quando aparece um maior.
3. **No fim:** todos os itens já passaram. A frase agora diz “`maior` é o maior de todos”, que é a resposta.

Essa frase se chama **invariante**. Ela aparece em provas de algoritmos, e no dia a dia ajuda a achar a volta em que tudo desanda.

::: confira
Este código deveria contar quantos valores são maiores que a média. Por que ele demora com uma lista grande, e como consertar?

```python
conta = 0
for v in lista:
    if v > sum(lista) / len(lista):
        conta += 1
```
resposta:
`sum(lista)` percorre a lista inteira, e está **dentro** do laço. São n voltas, cada uma com n somas. A média não muda, então calcule antes: `media = sum(lista) / len(lista)`. A aula de [Complexidade](algoritmos/complexidade) explica como enxergar isso.
:::

## Como reconhecer na questão {#reconhecer}

Pergunte: “se alguém lesse os dados em voz alta, o que eu precisaria lembrar?”.

| A pergunta | A memória | Começa com |
| quantos passam no teste | um contador | 0 |
| a soma dos que passam | uma soma | 0 |
| o maior ou o menor | o melhor até agora | o primeiro item |
| onde está o maior | a posição do melhor | 0 |
| quantas vezes mudou | o item anterior e um contador | o segundo item, comparando com o primeiro |
| a maior sequência | a sequência atual **e** a melhor | 0 e 0 |

## Exemplos resolvidos {#exemplos}

::: exemplo O maior salto entre dois dias
Dada uma lista de temperaturas, uma por dia, mostre a maior subida de um dia para o seguinte. Se nunca subiu, mostre 0.

resolucao:
1. **A memória:** a maior subida até agora. O enunciado diz que, sem subida, a resposta é 0. Então aqui começar em 0 está certo.
2. **Cada volta:** compara com o dia anterior. A subida é `hoje - ontem`.
3. **Os limites:** os pares de vizinhos começam na posição 1.

```python
dias = [18, 21, 19, 26, 25]
maior = 0
for i in range(1, len(dias)):
    subida = dias[i] - dias[i - 1]
    if subida > maior:
        maior = subida
print(maior)
```

```saida
7
```

Teste de mesa: as diferenças são 3, −2, 7 e −1. A maior é 7, de 19 para 26. Com uma lista que só desce, nenhuma diferença passa de 0, e a resposta é 0.
:::

::: exemplo Em quantos anos o dinheiro dobra
Uma quantia rende 10% ao ano. Em quantos anos completos ela passa a ser pelo menos o dobro?

resolucao:
1. **for ou while?** Não se sabe quantos anos são. É isso que se quer descobrir. `while`.
2. **A condição de continuar:** enquanto ainda não dobrou.
3. **O que caminha para o fim:** a quantia aumenta a cada volta, então um dia chega lá.
4. O valor inicial não importa, porque a pergunta é sobre dobrar. Comece com 1 e pare em 2.

```python
quantia, anos = 1, 0
while quantia < 2:
    quantia *= 1.10
    anos += 1
print(anos)
```

```saida
8
```

Confira os últimos passos: depois de 7 anos, a quantia é cerca de 1,95, e ainda não dobrou. Depois de 8, é cerca de 2,14.
:::

## Resumo {#resumo}

- Todo laço tem um antes, um durante e um depois. Decida os três.
- Soma e contagem começam em 0. O maior e o menor começam no primeiro item.
- Para saber onde, guarde a posição.
- Para comparar vizinhos, comece na posição 1.
- `while` precisa de algo que caminhe para o fim.
- Conta que não muda fica fora do laço.
- Na dúvida, faça o teste de mesa com 3 ou 4 itens.

## Fontes {#fontes}

- Documentação do Python em português, tutorial, seção 4.2, sobre o `for`, e 4.3, sobre o `range`. [Ler](https://docs.python.org/pt-br/3/tutorial/controlflow.html#for-statements)
- Allen Downey, *Pense em Python*, 2. ed., tradução de Sheila Gomes, capítulo 7, Iteração. [Ler](https://penseallen.github.io/PensePython2e/07-iteracao.html)
- Cormen, Leiserson, Rivest e Stein, *Algoritmos: teoria e prática*, 3. ed., Campus, 2012, seção 2.1, onde aparecem os invariantes de laço.
- Antti Laaksonen, *Competitive Programmer's Handbook*, seção 2.4, Maximum subarray sum, com um laço que guarda a sequência atual e a melhor. [Livro](https://cses.fi/book/book.pdf)
