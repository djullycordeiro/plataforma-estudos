---
de: Algoritmos
assunto: Matemática
resumo: Como trocar um laço longo por uma conta direta, e como saber que a conta está certa.
conferida: 2026-12-26
---

## Quando o laço não termina a tempo {#problema}

Somar de 1 até 1.000.000.000.000 parece trabalho para um laço:

```python
soma = 0
for i in range(1, n + 1):
    soma += i
```

O programa está certo. O problema é o tamanho. Em Python, um laço simples dá algumas dezenas de milhões de voltas por segundo. Um trilhão de voltas levaria muitas horas.

Quando o número do enunciado é gigante, a questão está dizendo: **não percorra, calcule**. Esta aula mostra as três contas que mais aparecem no lugar de um laço.

## Quociente e resto {#resto}

Divida 17 balas entre 5 pessoas. Cada uma recebe 3, e sobram 2. Em Python, `17 // 5` é 3 e `17 % 5` é 2.

::: formula Divisão com resto {#divisao}
$$ a = q \cdot d + r, \quad 0 \le r < d $$
representa: Todo inteiro $a$ é uma quantidade de grupos cheios de tamanho $d$, mais uma sobra menor que um grupo.
letras:
- $a$ | o número que será dividido | número inteiro
- $d$ | o tamanho de cada grupo, maior que zero | número inteiro
- $q$ | quantos grupos cheios cabem, `a // d` | número inteiro
- $r$ | o que sobra, `a % d` | de 0 até $d - 1$
usar: Para contar grupos, achar sobras, testar se um número divide outro e fazer coisas que dão a volta.
condicoes: $d$ não pode ser zero. Com $a$ negativo, o Python arredonda o quociente para baixo: `-7 // 2` é $-4$ e `-7 % 2` é $1$. Em C e Java o resultado é outro.
reconhecer: “Quantos cabem”, “quanto sobra”, “a cada N”, “é divisível por”, “volta para o começo”.
relacoes: O resto dá sempre um valor de 0 a $d - 1$, então ele serve de posição em um círculo com $d$ casas.
:::

Quatro usos que valem decorar:

```python
n = 2026
# é par?
print(n % 2 == 0)
# o último algarismo, e o número sem ele
print(n % 10, n // 10)
# dez dias depois do dia 5, em uma
# semana que vai de 0 a 6
print((5 + 10) % 7)
# quantas caixas de 5 para 17 coisas
print((17 + 5 - 1) // 5)
```

```saida
True
6 202
1
4
```

O último é a divisão **arredondada para cima**. Com 17 coisas, 3 caixas cheias não bastam, e é preciso uma quarta. Somar $d - 1$ antes de dividir empurra para a próxima caixa só quando há sobra. Com 15 coisas, (15 + 4) // 5 continua dando 3.

## A soma de 1 até n {#soma}

![À esquerda, quadradinhos em forma de escada, com 1, 2, 3, 4 e 5 por linha. À direita, duas escadas iguais encaixadas formam um retângulo de 5 linhas com 6 quadradinhos.](escadas.svg "Duas escadas iguais, uma delas virada, formam um retângulo.")

Desenhe a soma 1 + 2 + 3 + 4 + 5 como uma escada de quadradinhos. Contar um por um é o laço. Mas pegue outra escada igual, vire e encaixe: as duas formam um retângulo de 5 linhas com 6 quadradinhos. São 5 × 6 = 30. Cada escada é metade: 15.

Nada nesse argumento depende do 5. Com n linhas, o retângulo tem n linhas de n + 1, e a escada é a metade:

::: formula Soma de 1 até n {#soma-n}
$$ 1 + 2 + \cdots + n = \frac{n(n + 1)}{2} $$
representa: O total de uma soma em que cada parcela é uma unidade maior que a anterior, começando em 1.
letras:
- $n$ | o último número somado, e também quantos números há | número inteiro, 0 ou mais
- $n + 1$ | o tamanho de cada linha do retângulo | número inteiro
usar: Quando um laço soma números seguidos, ou quando você quer saber quantas voltas dois laços dão juntos.
condicoes: Os números são seguidos e começam em 1. Para ir de $a$ até $b$, faça a soma até $b$ e tire a soma até $a - 1$.
reconhecer: “1 + 2 + … + n”. Ou algo que cresce de um em um: a primeira linha com 1, a segunda com 2.
relacoes: É ela que mostra por que dois laços que comparam todos os pares fazem cerca de $n^2 / 2$ contas. Veja [Complexidade](algoritmos/complexidade).
:::

A divisão nunca deixa sobra. Entre $n$ e $n + 1$, um dos dois é par, então o produto é par.

::: cuidado Use // e não /
`/` devolve um número quebrado, que guarda só uns 16 algarismos. Em número grande, o final se perde:

```python
n = 10**12
print(n * (n + 1) // 2)
print(int(n * (n + 1) / 2))
```

```saida
500000000000500000000000
500000000000500019757056
```

A segunda resposta está errada a partir do décimo sétimo algarismo. Os inteiros do Python não têm esse limite.
:::

## Contar múltiplos sem percorrer {#multiplos}

Quantos múltiplos de 3 há de 1 até 20? São 3, 6, 9, 12, 15 e 18. A cada 3 números, um é múltiplo. Então a pergunta é “quantos grupos cheios de 3 cabem em 20?”, e a resposta é `20 // 3`, que dá 6.

E quantos são múltiplos de 2 **ou** de 3, até 12? Somar parece resolver: 12 // 2 = 6 e 12 // 3 = 4, total 10. Mas confira na figura:

![Dois círculos que se cruzam. No de múltiplos de 2 estão 2, 4, 8 e 10. No de múltiplos de 3 estão 3 e 9. No meio, 6 e 12.](multiplos.svg "O 6 e o 12 estão nos dois círculos.")

São 8 números, e não 10. O 6 e o 12 foram contados duas vezes, uma em cada círculo. É preciso tirar uma das contagens: 6 + 4 − 2 = 8. Os que estão no meio são os múltiplos de 2 **e** de 3 ao mesmo tempo, ou seja, de 6.

::: formula Contar um ou outro {#inclusao}
$$ |A \cup B| = |A| + |B| - |A \cap B| $$
representa: A quantidade de coisas que estão em pelo menos um de dois grupos. O nome dela é princípio da inclusão e exclusão.
letras:
- $|A|$ | quantos elementos tem o grupo $A$ | contagem
- $A \cup B$ | os que estão em $A$ ou em $B$, contando os dois casos | conjunto
- $A \cap B$ | os que estão nos dois ao mesmo tempo | conjunto
usar: Quando a pergunta tem “ou”, e a mesma coisa pode cair nos dois lados.
condicoes: Vale sempre. Se nada está nos dois grupos, o último termo é zero.
reconhecer: “Múltiplos de 4 ou de 6”, “alunos que fazem inglês ou música”.
relacoes: Para múltiplos, o meio são os múltiplos do **mínimo múltiplo comum**, e não do produto.
:::

::: cuidado Mínimo múltiplo comum, e não produto
Para 2 e 3, os dois dão 6. Mas para 4 e 6, o primeiro múltiplo dos dois é 12, e não 24. Em Python, `math.lcm(4, 6)` dá 12. Quem usa o produto erra a conta sem perceber.
:::

::: confira
Quantos números de 1 até 100 são múltiplos de 10 ou de 15?
resposta:
De 10 há 100 // 10 = 10. De 15 há 100 // 15 = 6. O mínimo múltiplo comum é 30, e há 100 // 30 = 3 deles: 30, 60 e 90. A resposta é 10 + 6 − 3 = 13.
:::

## Descobrir a fórmula quando você não a conhece {#descobrir}

Em teste, a conta quase nunca vem pronta. Um caminho que funciona:

1. **Faça à mão os casos pequenos:** n = 1, 2, 3, 4, 5. Anote em uma tabela.
2. **Olhe as diferenças.** Se elas são sempre iguais, a resposta cresce em linha reta. Se crescem de um em um, há uma soma de 1 até n por trás.
3. **Escreva a conta** e teste com os casos anotados.
4. **Procure o porquê.** Bater em cinco casos não prova que vale para todos. Um desenho, como o da escada, costuma explicar.
5. **Escreva o laço lento também.** Compare os dois para n de 1 até 100. Se algum for diferente, a conta está errada.

O passo 5 é o que mais salva pontos, e leva um minuto.

## Como reconhecer na questão {#reconhecer}

- **O limite é enorme**, como 1.000.000.000.000: não há tempo para percorrer. Existe uma conta.
- **“Quantos cabem” ou “quanto sobra”:** `//` e `%`.
- **“Quantos ônibus são necessários”:** divisão para cima, `(a + d - 1) // d`.
- **“Daqui a n dias”, “em círculo”:** resto da divisão.
- **“Todos os pares”, “cada um com cada um”:** parente da soma de 1 até n.
- **“Múltiplos de um ou de outro”:** inclusão e exclusão.

## Exemplos resolvidos {#exemplos}

::: exemplo Apertos de mão
Em uma reunião com n pessoas, cada uma aperta a mão de todas as outras, uma vez só. Quantos apertos há? n pode chegar a um bilhão.

resolucao:
1. **Casos pequenos:** com 2 pessoas, 1 aperto. Com 3, são 3. Com 4, são 6. Com 5, são 10.
2. **As diferenças** são 2, 3, 4: crescem de um em um. Há uma soma por trás.
3. **Por quê?** Imagine as pessoas chegando uma de cada vez. A segunda cumprimenta 1. A terceira cumprimenta 2. A última cumprimenta n − 1. O total é $1 + 2 + \cdots + (n - 1)$.
4. **A conta:** é a soma até $n - 1$. No lugar de $n$ na fórmula, ponha $n - 1$:

   $$ \frac{(n - 1) \cdot n}{2} $$

5. **Conferir:** com 5 pessoas, 4 × 5 / 2 = 10.

```python
n = 5
direto = (n - 1) * n // 2
contando = 0
for a in range(n):
    for b in range(a + 1, n):
        contando += 1
print(direto, contando)
```

```saida
10 10
```

Outro jeito de ver: cada pessoa aperta n − 1 mãos, então n × (n − 1) conta cada aperto duas vezes, uma por pessoa. Dividindo por 2, dá o mesmo.
:::

::: exemplo Que dia da semana será
Hoje é sexta-feira. Que dia da semana será daqui a 1.000 dias?

resolucao:
1. **O que se repete:** a semana dá a volta a cada 7 dias. 700 dias depois ainda é sexta. O que importa é só o que sobra das semanas inteiras.
2. **O resto:** 1000 % 7 = 6, porque 7 × 142 = 994.
3. **Andar o que sobrou:** 6 dias depois de sexta é quinta.

No programa, dê um número a cada dia, de 0 a 6. Some e tire o resto, e a volta acontece sozinha:

```python
dias = ["domingo", "segunda", "terça", "quarta", "quinta", "sexta", "sábado"]
hoje = 5
print(dias[(hoje + 1000) % 7])
```

```saida
quinta
```
:::

## Resumo {#resumo}

- Limite gigante no enunciado quer dizer conta direta, e não laço.
- `//` conta grupos cheios, `%` dá a sobra. Para arredondar para cima, `(a + d - 1) // d`.
- 1 + 2 + … + n = n(n + 1) / 2: metade de um retângulo.
- De 1 até n há `n // k` múltiplos de k.
- “Um ou outro”: some os dois e tire os que contou duas vezes.
- Confira a fórmula contra o laço lento, em casos pequenos.

## Fontes {#fontes}

- Antti Laaksonen, *Competitive Programmer's Handbook*, seções 1.3, Working with numbers, e 1.5, Mathematics. [Livro](https://cses.fi/book/book.pdf)
- Documentação do Python em português, tipos numéricos, com a nota sobre o arredondamento do `//`. [Ler](https://docs.python.org/pt-br/3/builtins/stdtypes.html#numeric-types-int-float-complex)
- Documentação do Python em português, `math.lcm`. [Ler](https://docs.python.org/pt-br/3/library/math.html#math.lcm)
- Lehman, Leighton e Meyer, *Mathematics for Computer Science*, MIT, curso 6.042J, sobre somas e sobre contagem. [Curso](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-fall-2010/)
