---
de: Algoritmos
assunto: Primos
resumo: Como saber se um número é primo, marcar todos até n e contar divisores sem testar um por um.
conferida: 2026-12-26
---

## Números que não se repartem {#problema}

Com 12 cadeiras dá para formar fileiras iguais de vários jeitos: 2 de 6, 3 de 4, 4 de 3. Com 13, só uma fila única, ou 13 filas de uma cadeira. O 13 é **primo**: só é dividido por 1 e por ele mesmo.

Dois casos merecem atenção. O **1 não é primo**, porque tem um divisor só. E o **2 é o único primo par**, porque todo outro par é dividido por 2.

O jeito direto de testar n é procurar um divisor entre 2 e n − 1. Para um número perto de 1.000.000.000.000, seria um trilhão de divisões. Dá para fazer com um milhão.

## Divisores andam em pares {#pares}

Escreva os divisores de 36 junto com o parceiro de cada um, aquele que completa 36 na multiplicação:

| Menor do par | 1 | 2 | 3 | 4 | 6 |
| Maior do par | 36 | 18 | 12 | 9 | 6 |

Enquanto um lado cresce, o outro diminui, e os dois se encontram em 6, que é a raiz de 36. Em todo par, **o menor nunca passa da raiz**. Se os dois passassem, o produto seria maior que n.

Então, se n tem algum divisor além de 1 e dele mesmo, um desses divisores está até a raiz. Não achou até lá, não existe.

::: comando Menor divisor {#menor-divisor}
```python
def menor_divisor(n):
    d = 2
    while d * d <= n:
        if n % d == 0:
            return d
        d += 1
    return n
```
representa: Devolve o menor divisor de n que é maior que 1.
letras:
- `d * d <= n` | O mesmo que “d até a raiz de n”, sem calcular raiz nenhuma.
- `return d` | O primeiro que divide é o menor, porque os testes vão em ordem.
- `return n` | Ninguém até a raiz divide n. O menor divisor é o próprio n, e ele é primo.
usar: Para examinar **um** número, ou poucos.
condicoes: n precisa ser pelo menos 2. O 0 e o 1 são casos à parte.
reconhecer: “n pode chegar a 1.000.000.000.000”: a raiz é 1.000.000, e isso cabe no tempo.
relacoes: Para **todos** os números até n, use o [crivo](#crivo).
:::

O menor divisor é sempre primo. Se ele tivesse um divisor menor, esse também dividiria n, e o menor seria outro.

## Quebrar em fatores {#fatores}

Daí sai um método: divida n pelo menor divisor e repita com o que sobrou. Com 360: 180, 90, 45 (três divisões por 2), 15, 5 (duas por 3), 1 (uma por 5). Então $360 = 2^3 \cdot 3^2 \cdot 5$.

```python
def fatores(n):
    achados = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            achados.append(d)
            n //= d
        d += 1
    if n > 1:
        achados.append(n)
    return achados

print(fatores(360))
print(fatores(2026))
```

```saida
[2, 2, 2, 3, 3, 5]
[2, 1013]
```

O `if` do fim cuida do que sobrou. Se ficou um número maior que 1 sem divisor até a raiz, ele é primo, e é o último fator.

**E quantos divisores tem 360?** Cada divisor é uma escolha de quantos fatores usar: de 0 a 3 vezes o 2, de 0 a 2 vezes o 3, e o 5 entra ou não. São 4 × 3 × 2 = 24.

::: formula Quantidade de divisores {#divisores}
$$ D = (e_1 + 1)(e_2 + 1) \cdots (e_k + 1) $$
representa: Quantos números dividem n, a partir da fatoração.
letras:
- $D$ | quantos divisores n tem, contando 1 e n | contagem
- $e_1$, $e_2$, … | quantas vezes cada primo diferente aparece em n | contagem
- $k$ | quantos primos diferentes há em n | contagem
usar: Quando a fatoração já está feita.
condicoes: Cada primo entra uma vez só na conta, com o seu expoente.
reconhecer: “Quantos divisores”, “de quantos jeitos dá para formar fileiras iguais”.
relacoes: Sem fatorar, dá para contar os [pares](#pares) até a raiz. Cuidado com o par repetido, como 6 e 6 em 36: ele vale um divisor só.
:::

## O crivo {#crivo}

Para achar **todos** os primos até n, testar um por um repete trabalho. O crivo de Eratóstenes inverte a pergunta. Em vez de procurar quem divide cada número, ele **risca os múltiplos** de cada primo:

1. Escreva os números de 2 até n.
2. O primeiro que não está riscado é primo. Risque os múltiplos dele.
3. Repita com o próximo que não está riscado.

![Os números de 1 a 30 em três linhas de dez. Estão destacados 2, 3, 5, 7, 11, 13, 17, 19, 23 e 29.](crivo.svg "Depois de riscar os múltiplos de 2, de 3 e de 5, só sobram os primos.")

```python
def crivo(n):
    primo = [True] * (n + 1)
    primo[0] = primo[1] = False
    p = 2
    while p * p <= n:
        if primo[p]:
            for m in range(p*p, n+1, p):
                primo[m] = False
        p += 1
    return primo

marcas = crivo(30)
print([i for i in range(31)
       if marcas[i]])
```

```saida
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```

Dois detalhes o deixam rápido:

- **Riscar a partir de p × p.** Os múltiplos menores do 5, que são 10, 15 e 20, já foram riscados pelo 2 e pelo 3. O primeiro que falta é 25.
- **Parar na raiz.** Todo número até n que não é primo tem um divisor até a raiz de n, então já foi riscado.

Até 1.000.000, são uns 2 milhões de riscos, só o dobro de n. O teste um por um faria umas 30 vezes mais contas.

::: cuidado A raiz calculada com vírgula pode errar
`int(n ** 0.5)` passa por um número com vírgula, que arredonda. Para n = 9.999.999.999.999.999, ele dá 100.000.000, mas esse número ao quadrado já passa de n. Compare com `d * d <= n`, ou use `math.isqrt(n)`, que dá a raiz inteira exata.
:::

::: confira
O 91 é primo? Até que número é preciso testar?
resposta:
A raiz de 91 fica entre 9 e 10, então basta testar até 9. O 2, o 3 e o 5 não dividem, mas 91 = 7 × 13. Não é primo, embora pareça.
:::

## Como reconhecer na questão {#reconhecer}

- **Um número só, até 1.000.000.000.000:** teste os divisores até a raiz.
- **Todos os primos até n, ou muitas perguntas sobre números pequenos:** faça o crivo uma vez e consulte.
- **“Quantos divisores”:** pares até a raiz, ou a fatoração.
- **“Quadrado perfeito”:** é o único tipo de número com quantidade **ímpar** de divisores, por causa do par repetido.
- **“Para cada número até n, faça algo com os divisores”:** troque a ordem, e deixe cada divisor visitar os seus múltiplos. Veja o segundo exemplo.

## Exemplos resolvidos {#exemplos}

::: exemplo Quantos primos em cada trecho
Chegam muitas perguntas do tipo “quantos primos existem de a até b?”, com b até 1.000.000. Responda cada uma na hora.

resolucao:
1. **Muitas perguntas sobre os mesmos números:** prepare uma vez, consulte depois.
2. **Quem é primo:** o crivo.
3. **Quantos em um trecho:** [soma de prefixos](algoritmos/prefixos). Guarde quantos primos há de 1 até cada i.
4. **A resposta** é a contagem até b menos a contagem até a − 1.

```python
def crivo(n):
    primo = [True] * (n + 1)
    primo[0] = primo[1] = False
    p = 2
    while p * p <= n:
        if primo[p]:
            for m in range(p*p, n+1, p):
                primo[m] = False
        p += 1
    return primo

ate = [0]
for marca in crivo(1000)[1:]:
    ate.append(ate[-1] + marca)

for a, b in [(10, 50), (100, 200)]:
    print(a, b, ate[b] - ate[a - 1])
```

```saida
10 50 11
100 200 21
```

`True` vale 1 na soma, então `ate[i]` conta os primos até i. Depois do preparo, cada pergunta custa uma subtração.
:::

::: exemplo O número que mais se reparte
Entre os números de 1 a 100, quais têm mais divisores?

resolucao:
1. **O jeito direto:** contar os divisores de cada número. Funciona, mas refaz muita conta.
2. **A inversão do crivo:** o 7 divide 7, 14, 21… Em vez de cada número procurar os seus divisores, **cada divisor avisa os seus múltiplos**.
3. **O custo:** o 1 avisa n números, o 2 avisa n/2, o 3 avisa n/3. Essa soma cresce como $n \log n$, e não como $n^2$.

```python
n = 100
divisores = [0] * (n + 1)
for d in range(1, n + 1):
    for m in range(d, n + 1, d):
        divisores[m] += 1

maior = max(divisores)
print(maior)
print([i for i in range(n + 1)
       if divisores[i] == maior])
```

```saida
12
[60, 72, 84, 90, 96]
```

O 60 tem 12 divisores: $60 = 2^2 \cdot 3 \cdot 5$, e 3 × 2 × 2 = 12. É por isso que ele é tão cômodo para dividir horas e minutos.
:::

## Resumo {#resumo}

- Primo tem exatamente dois divisores. O 1 não é primo.
- Os divisores vêm em pares, e o menor de cada par não passa da raiz.
- Um número: teste até a raiz. Todos até n: crivo.
- No crivo, risque a partir de p × p e pare na raiz de n.
- Fatorar é dividir pelo menor divisor até acabar. Os expoentes mais 1, multiplicados, dão a quantidade de divisores.
- Compare com `d * d <= n`, sem raiz com vírgula.

## Fontes {#fontes}

- Antti Laaksonen, *Competitive Programmer's Handbook*, seção 21.1, Primes and factors, página 197. [Livro](https://cses.fi/book/book.pdf)
- cp-algorithms, *Sieve of Eratosthenes*. [Ler](https://cp-algorithms.com/algebra/sieve-of-eratosthenes.html)
- cp-algorithms, *Primality tests*, parte Trial division. [Ler](https://cp-algorithms.com/algebra/primality_tests.html)
- cp-algorithms, *Number of divisors / sum of divisors*. [Ler](https://cp-algorithms.com/algebra/divisors.html)
- Documentação do Python em português, `math.isqrt`. [Ler](https://docs.python.org/pt-br/3/library/math.html#math.isqrt)
