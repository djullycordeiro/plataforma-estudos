---
de: Algoritmos
assunto: Módulo
resumo: Como fazer contas com números que dão a volta, e elevar a expoentes enormes com poucas multiplicações.
conferida: 2026-12-26
---

## Contas em um círculo {#problema}

Um carrossel tem 5 cavalos, numerados de 0 a 4. Você está no 3 e troca de cavalo andando 4 para a frente: 4, 0, 1, 2. Parou no 2. Em conta: (3 + 4) % 5 = 2.

Sempre que algo dá a volta, o que importa não é o número. É o **resto** da divisão pelo tamanho do círculo. A aula de [matemática](algoritmos/matematica#resto) mostrou o resto sozinho. Esta trata de contas longas dentro do círculo: somar, multiplicar e elevar, sempre ficando só com o resto.

“Fazer a conta **módulo m**” quer dizer exatamente isso: no fim, interessa o resto da divisão por m.

## O resto pode sair no meio do caminho {#regras}

Qual é o último algarismo de 387 × 246? Você não precisa da conta inteira. Basta 7 × 6 = 42, que termina em 2. E de fato 387 × 246 = 95.202.

Por que funciona? Escreva 387 = 380 + 7 e 246 = 240 + 6. Tudo o que envolve o 380 ou o 240 é múltiplo de 10 e não mexe no último algarismo. Só sobra 7 × 6. O último algarismo é o resto por 10, e o mesmo argumento serve para qualquer m: **as partes que são múltiplas de m somem**.

::: formula Restos em somas e produtos {#restos}
$$ a + b \equiv r_a + r_b, \quad a \cdot b \equiv r_a \cdot r_b $$
representa: Trocar cada número pelo seu resto não muda o resto do resultado.
letras:
- $a$, $b$ | os números da conta, de qualquer tamanho | inteiros
- $r_a$, $r_b$ | os restos de a e de b por m | de 0 até m − 1
- $\equiv$ | “tem o mesmo resto por m que” | comparação
usar: Para manter os números pequenos em uma conta longa. Tire o resto depois de cada passo.
condicoes: Vale para soma, subtração e multiplicação. **Não vale para divisão.**
reconhecer: “Devolva o resto da divisão por…”, “o último algarismo”.
relacoes: Para dividir em módulo existe outro caminho, o [inverso](algoritmos/combinatoria#modulo).
:::

## Por que 1.000.000.007? {#por-que}

Contagens crescem muito rápido. O número de ordens de 200.000 pessoas tem quase um milhão de algarismos. Por isso muitas questões pedem só o resto por 1.000.000.007. Esse número é cômodo por três motivos:

- É grande, então duas respostas diferentes raramente dão o mesmo resto.
- O produto de dois restos ainda cabe em um inteiro de 64 bits, o `long` do Java e do C#.
- É **primo**, e isso permite desfazer multiplicações, como mostra a aula de [Combinatória](algoritmos/combinatoria#modulo).

::: cuidado Tire o resto a cada passo, e não só no fim
No Python, deixar para o fim não erra, mas os números passam a ter milhares de algarismos, e cada conta fica lenta. Em Java, C e C#, o número passa do limite do tipo, e a resposta sai errada sem nenhum aviso.
:::

## Andar para trás {#negativos}

No carrossel, você está no 1 e anda 3 para trás: 0, 4, 3. A conta (1 − 3) % 5 no Python dá 3, como se quer. O resultado fica sempre de 0 a m − 1.

Em Java, C e C#, `-2 % 5` dá **−2**, porque essas linguagens arredondam a divisão na direção do zero. Lá, some um círculo inteiro antes de tirar o resto de novo: `((x % m) + m) % m`.

## Potência com poucas contas {#potencia}

Quanto é $3^{13}$? Multiplicar treze vezes resolve. Mas e se o expoente for 1.000.000.000.000.000.000? Nenhum laço termina.

O truque é que **elevar ao quadrado dobra o expoente**. De 3 se vai para $3^2$, depois $3^4$, depois $3^8$, com uma conta por passo. E 13 = 8 + 4 + 1:

| Expoente | 1 | 2 | 4 | 8 |
| Potência de 3 | 3 | 9 | 81 | 6.561 |
| Está em 13? | sim | não | sim | sim |

Então $3^{13}$ = 3 × 81 × 6.561 = 1.594.323. Todo expoente é uma soma dessas, porque é assim que ele se escreve em binário. O 13 é 1101.

A mesma ideia, lida de cima para baixo, é uma [recursão](algoritmos/recursao):

::: formula Potência rápida {#rapida}
$$ x^n = \begin{cases} (x^h)^2 & n \text{ par} \\ x \cdot (x^h)^2 & n \text{ ímpar} \end{cases} $$
representa: Uma potência calculada a partir de outra com metade do expoente.
letras:
- $x$ | a base, o número que se multiplica | número inteiro
- $n$ | o expoente, quantas vezes ele aparece no produto | inteiro, 0 ou mais
- $h$ | metade do expoente, arredondada para baixo, `n // 2` | inteiro
usar: Quando o expoente é grande demais para um laço.
condicoes: Para em $x^0 = 1$. Com módulo, tire o resto depois de **cada** multiplicação.
reconhecer: “a elevado a b, com b de até 18 algarismos”.
relacoes: O Python já tem isso em `pow(x, n, m)`, com três argumentos.
:::

```python
def potencia(x, n, m):
    if n == 0:
        return 1 % m
    metade = potencia(x, n // 2, m)
    r = metade * metade % m
    if n % 2 == 1:
        r = r * x % m
    return r

print(potencia(3, 13, 1000))
M = 1000000007
print(potencia(3, 10 ** 18, M))
print(pow(3, 10 ** 18, M))
```

```saida
323
246336683
246336683
```

O expoente cai pela metade a cada chamada. De um expoente de 18 algarismos até o zero são só 60 chamadas: $O(\log n)$.

O `1 % m` é 1, a não ser no módulo 1, em que todo resto é 0. E o detalhe que faz tudo funcionar é guardar `metade`. Se você escrever `potencia(...) * potencia(...)`, cada nível chama dois, o ganho desaparece, e a conta volta a ter n passos.

::: confira
Qual é o último algarismo de 7 elevado a 2026?
resposta:
Os últimos algarismos das potências de 7 são 7, 9, 3, 1, e depois se repetem: 7, 9, 3, 1… O ciclo tem 4 passos. O resto de 2026 por 4 é 2, então a resposta é o segundo da lista: 9. O expoente também dá a volta, mas em um círculo com outro tamanho.
:::

## Como reconhecer na questão {#reconhecer}

- **Fila, rodízio, calendário, relógio:** some, subtraia e tire o resto pelo tamanho do ciclo.
- **“Devolva o resto por 1.000.000.007”:** tire o resto a cada soma e a cada produto.
- **“O último algarismo”, “os dois últimos”:** módulo 10, módulo 100.
- **Expoente com muitos algarismos:** potência rápida.
- **A conta tem divisão e módulo juntos:** pare. É preciso o [inverso](algoritmos/combinatoria#modulo).

## Exemplos resolvidos {#exemplos}

::: exemplo Rodar a fila
Cinco pessoas estão em um círculo. Todas andam k lugares para a frente. Quem fica em cada lugar? O k pode ser enorme, ou negativo.

resolucao:
1. **Para onde vai cada pessoa:** quem está no lugar i vai para i + k.
2. **Dá a volta:** o lugar é (i + k) % n, e isso vale também para k negativo no Python.
3. **k enorme:** uma volta completa não muda nada, então só o resto de k importa. A conta já cuida disso, sem repetir k vezes.

```python
def rodar(fila, k):
    n = len(fila)
    nova = [None] * n
    for i, pessoa in enumerate(fila):
        nova[(i + k) % n] = pessoa
    return nova

fila = ["ana", "bia", "caio",
        "davi", "edu"]
print(rodar(fila, 3))
print(rodar(fila, -1))
print(rodar(fila, 10 ** 9 + 3))
```

```saida
['caio', 'davi', 'edu', 'ana', 'bia']
['bia', 'caio', 'davi', 'edu', 'ana']
['caio', 'davi', 'edu', 'ana', 'bia']
```

Um bilhão é múltiplo de 5, então andar 1.000.000.003 lugares é o mesmo que andar 3.
:::

::: exemplo Em qual gaveta fica a palavra
Um [dicionário](algoritmos/dicionario) guarda cada palavra em uma gaveta numerada, e precisa calcular o número da gaveta só olhando a palavra. Uma receita comum: comece com 0 e, a cada letra, multiplique por 31 e some o código da letra. A gaveta é o resto pelo total de gavetas.

resolucao:
1. **O número da palavra inteira cresce muito:** o de “banana” já é 2.898.612.069. Com um texto longo, teria milhares de algarismos.
2. **A regra dos restos** diz que tirar o resto a cada letra dá a mesma gaveta que tirar só no fim.
3. **Assim os números nunca passam** de 31 vezes o total de gavetas, mais o código de uma letra.

```python
def gaveta(palavra, total):
    h = 0
    for letra in palavra:
        h = (h * 31 + ord(letra)) % total
    return h

def inteiro(palavra):
    h = 0
    for letra in palavra:
        h = h * 31 + ord(letra)
    return h

for p in ["ana", "bia", "banana"]:
    print(p, gaveta(p, 100), inteiro(p))
```

```saida
ana 24 96724
bia 30 97530
banana 69 2898612069
```

Nos três casos, a gaveta é igual aos dois últimos algarismos do número inteiro. Transformar um dado em um número pequeno desse jeito se chama fazer um *hash*.
:::

## Resumo {#resumo}

- Módulo m é ficar com o resto por m, como em um círculo de m casas.
- Em somas, subtrações e produtos, o resto pode ser tirado a cada passo.
- Em divisões, não pode.
- No Python, o resto de um número negativo já sai de 0 a m − 1. Em Java, C e C#, é preciso corrigir.
- Potência rápida: metade do expoente a cada passo, uma conta a mais se ele é ímpar. Expoente de 18 algarismos, 60 passos.

## Fontes {#fontes}

- Antti Laaksonen, *Competitive Programmer's Handbook*, seção 21.2, Modular arithmetic, página 201. [Livro](https://cses.fi/book/book.pdf)
- cp-algorithms, *Binary Exponentiation*. [Ler](https://cp-algorithms.com/algebra/binary-exp.html)
- Documentação do Python em português, `pow` com três argumentos. [Ler](https://docs.python.org/pt-br/3/library/functions.html#pow)
- Documentação do Java, operador de resto, na especificação da linguagem, seção 15.17.3. [Ler](https://docs.oracle.com/javase/specs/jls/se21/html/jls-15.html#jls-15.17.3)
