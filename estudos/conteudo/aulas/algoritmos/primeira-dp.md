---
de: Algoritmos
assunto: Primeira DP
resumo: Como escrever a resposta de um caso a partir dos casos menores e não repetir conta nenhuma.
conferida: 2026-12-26
---

## A mesma conta, milhões de vezes {#problema}

Um farol manda mensagens com dois sinais: o curto dura 1 segundo, e o longo dura 3. Quantas mensagens diferentes duram exatamente 4 segundos? Dá para listar: quatro curtos, um curto e um longo, um longo e um curto. São 3.

E com 40 segundos? São 2.670.964, e listar não é mais um caminho. A **programação dinâmica**, que todo mundo chama de DP, chega a esse número com umas 40 somas. O nome assusta mais que a ideia: **resolver primeiro os casos pequenos, guardar as respostas e usá-las nos maiores**.

## Olhe a última escolha {#relacao}

Não tente imaginar a mensagem inteira. Pergunte só: **qual foi o último sinal?**

- Se foi o curto, antes dele havia uma mensagem de n − 1 segundos. Qualquer uma.
- Se foi o longo, antes dele havia uma mensagem de n − 3 segundos. Qualquer uma.

Não existe outro caso, e nenhuma mensagem está nos dois ao mesmo tempo. Então basta somar:

::: formula Relação entre um caso e os menores {#recorrencia}
$$ f(n) = f(n - 1) + f(n - 3) $$
representa: A quantidade de mensagens de n segundos, escrita com as quantidades de durações menores. O nome técnico é relação de recorrência.
letras:
- $f(n)$ | quantas mensagens duram exatamente n segundos | contagem
- $f(n - 1)$ | as que terminam com o sinal curto | contagem
- $f(n - 3)$ | as que terminam com o sinal longo | contagem
usar: Esta é a relação **deste** problema. O que se leva para os outros é o jeito de achá-la: separar pela última escolha.
condicoes: Precisa do caso em que a conta para. Aqui, $f(0) = 1$, e durações negativas valem 0.
reconhecer: As opções da última escolha cobrem todos os casos, e nenhum caso é contado duas vezes.
relacoes: É uma função [recursiva](algoritmos/recursao). Para **contar**, some as opções. Para achar o **melhor**, use o máximo ou o mínimo no lugar da soma.
:::

Por que $f(0)$ é 1, e não 0? Porque existe uma mensagem de zero segundos: a vazia. Confira com $f(3) = f(2) + f(0)$. Com 3 segundos, há “três curtos” ou “um longo sozinho”. O longo sozinho é um longo depois da mensagem vazia.

## O desperdício {#desperdicio}

Escrita direto como função recursiva, a relação acerta, mas repete trabalho. Estas são as chamadas de f(6), parando em 0, 1 e 2, em que a resposta é 1:

![Árvore de chamadas. O 6 chama 5 e 3. O 5 chama 4 e 2. O 4 chama 3 e 1. Cada 3 chama 2 e 0.](repetidas.svg "Cada número é uma chamada. As destacadas já tinham sido calculadas em outro galho.")

Com 6 o desperdício é pequeno. Com 40, são mais de 11 milhões de chamadas para calcular 41 respostas diferentes. O problema não é a recursão. É **esquecer** o que já foi calculado.

## Duas formas de não repetir {#formas}

**A primeira é anotar.** A função continua igual, mas antes de calcular ela olha se já tem a resposta. O Python faz isso com uma linha:

::: comando @cache {#cache}
```python
from functools import cache

@cache
def f(n):
    if n < 0:
        return 0
    if n == 0:
        return 1
    return f(n - 1) + f(n - 3)
```
representa: Guarda o resultado de cada chamada. Na segunda vez com o mesmo argumento, devolve na hora.
letras:
- `@cache` | Escrito em cima da função, faz a anotação sozinho.
- `f(n - 1) + f(n - 3)` | A relação, sem mudar nada.
usar: Quando a função recursiva está certa e é lenta porque recebe os mesmos argumentos muitas vezes.
condicoes: Os argumentos precisam servir de chave de dicionário: número, texto e tupla servem, lista não.
reconhecer: Imprima os argumentos em um caso pequeno. Se eles se repetem, anotar ajuda.
relacoes: Por dentro é um [dicionário](algoritmos/dicionario), de argumento para resposta. Essa técnica se chama memoização.
:::

**A segunda é preencher uma tabela**, do menor caso para o maior:

```python
def mensagens(n):
    f = [1] + [0] * n
    for i in range(1, n + 1):
        f[i] = f[i - 1]
        if i >= 3:
            f[i] += f[i - 3]
    return f

print(mensagens(10))
print(mensagens(40)[-1])
```

```saida
[1, 1, 1, 2, 3, 4, 6, 9, 13, 19, 28]
2670964
```

Quando o laço chega em i, as posições i − 1 e i − 3 já estão prontas. Por exemplo, f(6) = f(5) + f(3) = 4 + 2 = 6.

| Comparação | Anotar | Tabela |
| Começa | no caso grande | no caso pequeno |
| Você escreve | só a relação | a relação e a ordem |
| Calcula | só o que precisa | todos até n |
| Vai até | umas 1.000 chamadas | onde couber na memória |

::: cuidado Anotar ainda é recursão
Com `@cache`, `f(5000)` para com `RecursionError`. A primeira descida continua indo de 5000 até 0, uma chamada dentro da outra, e o Python [para perto de 1.000](algoritmos/recursao#por-dentro). Com n grande, preencha a tabela.
:::

## A receita {#receita}

1. **O que é um caso?** Diga em uma frase o que $f(i)$ significa, como “o maior total usando só os primeiros i dias”. Se a frase sai confusa, o resto também sai.
2. **Qual foi a última escolha?** Liste as opções. Cada uma aponta para um caso menor. Isso é a relação.
3. **Qual é o menor caso?** O que não tem última escolha.
4. **Em que ordem preencher?** Cada caso vem depois dos que ele usa.
5. **Onde está a resposta?** Quase sempre no último caso.

O custo é **a quantidade de casos vezes o trabalho em cada um**. No farol são n casos com uma soma cada: $O(n)$.

::: confira
O farol ganhou um terceiro sinal, de 5 segundos. O que muda na relação? Quanto passa a valer f(5)?
resposta:
Entra mais uma opção de último sinal: f(n) = f(n − 1) + f(n − 3) + f(n − 5). O f(5) valia 4 e ganha f(0) = 1, que é a mensagem com o sinal novo sozinho. Passa a valer 5.
:::

## Como reconhecer na questão {#reconhecer}

- **“De quantas maneiras”,** com n grande demais para listar: some as opções da última escolha.
- **“O maior” ou “o menor total”,** quando uma escolha limita a próxima: fique com a melhor opção. Aqui os [gulosos](algoritmos/gulosos#falha) costumam falhar.
- **“Devolva o resto da divisão por 1.000.000.007”:** a contagem é gigante. Costuma ser DP ou [combinatória](algoritmos/combinatoria).
- **Uma recursão certa e lenta:** veja se os argumentos se repetem.

## Exemplos resolvidos {#exemplos}

::: exemplo Plantões sem dias seguidos
Seis dias de plantão pagam 6, 2, 1, 7, 9 e 7. Não é permitido trabalhar em dois dias seguidos. Qual é o maior total, e em quais dias?

resolucao:
1. **As ideias rápidas falham.** Pegar sempre o maior que ainda pode dá 9 + 6 + 1 = 16. Dias alternados dão 6 + 1 + 9 = 16, ou 2 + 7 + 7 = 16.
2. **O caso:** m(i) é o maior total usando só os primeiros i dias.
3. **A última escolha:** trabalhar ou não no dia i. Se **não**, o total é m(i − 1). Se **sim**, o dia anterior foi de folga, e o total é m(i − 2) mais o valor do dia i.
4. **A relação:** m(i) é o maior dos dois.
5. **Quais dias:** ande do fim para o começo. Se m(i) é diferente de m(i − 1), o dia i foi trabalhado, e a volta continua em i − 2.

```python
def plantoes(valores):
    m = [0, valores[0]]
    for v in valores[1:]:
        m.append(max(m[-1], m[-2] + v))
    dias = []
    i = len(valores)
    while i > 0:
        if m[i] != m[i - 1]:
            dias.append(i)
            i -= 2
        else:
            i -= 1
    return m, dias[::-1]

m, dias = plantoes([6, 2, 1, 7, 9, 7])
print(m)
print(dias)
```

```saida
[0, 6, 6, 7, 13, 16, 20]
[1, 4, 6]
```

O melhor é 6 + 7 + 7 = 20. Até o dia 5, o melhor era 16 e usava o dia do 9. No dia 6, a conta voltou ao melhor de quatro dias, 13, e somou 7. Ela pôde voltar porque **todos** os melhores estavam guardados, e não só o último.
:::

::: exemplo O passe mais barato
Você vai andar de metrô por n dias seguidos. O passe de 1 dia custa 4, o de 3 dias custa 10 e o de 7 dias custa 20. Qual é o menor gasto, para cada n de 1 a 9?

resolucao:
1. **O caso:** c(d) é o menor gasto para cobrir os primeiros d dias.
2. **A última escolha:** qual passe cobre o dia d? Se for o de 3 dias, ele cobre também os dois anteriores, e falta pagar d − 3 dias.
3. **Passe pode sobrar.** Com 2 dias, o passe de 3 também serve, e faltam 0 dias, e não −1. Por isso o `max(0, …)`.
4. **A relação:** o menor entre c(d − 1) + 4, c(d − 3) + 10 e c(d − 7) + 20.
5. **O menor caso:** c(0) = 0.

```python
passes = [(1, 4), (3, 10), (7, 20)]
c = [0]
for d in range(1, 10):
    opcoes = []
    for dias, preco in passes:
        falta = max(0, d - dias)
        opcoes.append(c[falta] + preco)
    c.append(min(opcoes))
print(c[1:])
```

```saida
[4, 8, 10, 14, 18, 20, 20, 24, 28]
```

Em 7 dias, o passe de 7 custa 20 e ganha de 10 + 10 + 4 = 24. Com 6 dias o preço é o mesmo: dois passes de 3 dias custam 20, e um passe de 7 com um dia jogado fora também.
:::

## Resumo {#resumo}

- DP resolve os casos pequenos primeiro e guarda as respostas.
- A relação sai da pergunta “qual foi a última escolha?”.
- Contar: some as opções. Achar o melhor: `max` ou `min` das opções.
- `@cache` anota a recursão. A tabela vai do menor para o maior e não esbarra no limite de chamadas.
- Custo: número de casos vezes o trabalho em cada um.
- Para saber **quais** escolhas foram feitas, ande do fim para o começo.

## Fontes {#fontes}

- Antti Laaksonen, *Competitive Programmer's Handbook*, capítulo 7, Dynamic programming, a partir da página 65. [Livro](https://cses.fi/book/book.pdf)
- cp-algorithms, *Introduction to Dynamic Programming*, com a memoização e a tabela de baixo para cima. [Ler](https://cp-algorithms.com/dynamic_programming/intro-to-dp.html)
- MIT 6.006, primavera de 2020, aula 15, Dynamic Programming, Part 1. [Notas de aula](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)
- Documentação do Python em português, `functools.cache`. [Ler](https://docs.python.org/pt-br/3/library/functools.html#functools.cache)
