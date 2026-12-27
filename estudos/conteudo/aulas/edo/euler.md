---
de: EDO
assunto: Aproximação numérica
resumo: O método de Euler, que resolve uma equação em passos pequenos, quanto ele erra e como errar menos.
conferida: 2026-12-26
---

## O GPS dentro do túnel {#problema}

Dentro de um túnel, o celular perde o sinal do GPS. Mesmo assim, a bolinha no mapa continua andando. Como?

Ele sabe onde você estava e com que velocidade ia. Então calcula: posição nova é a posição antiga mais a velocidade vezes o tempo que passou. Um instante depois, atualiza a velocidade e repete.

Esse é o **método de Euler**. Uma equação diferencial $y' = f(x, y)$ é justamente isso: ela diz a velocidade em cada ponto. Sabendo o ponto de partida, dá para andar em passos curtos.

Por que usar isso, se existem métodos exatos? Porque muitas equações de problemas reais não têm solução com fórmula. $y' = x^2 + y^2$ parece simples, e não há como escrever a resposta com as funções que você conhece. Previsão do tempo, circuitos e jogos são todos calculados em passos.

## A ideia: andar pela reta tangente {#ideia}

Perto de um ponto, uma curva se confunde com sua reta tangente. A equação dá a inclinação da tangente. Ande um pouco por ela, chegue a um ponto novo, pergunte a inclinação de novo e siga.

![Uma curva que sobe e, abaixo dela, quatro segmentos de reta que tentam acompanhá-la e ficam para trás](euler-passos.svg "A curva é a solução de verdade. Os quatro passos ficam abaixo, e cada um se afasta mais um pouco.")

::: formula Método de Euler {#metodo}
$$
\begin{aligned}
y_{n+1} &= y_n + h \cdot f(x_n, y_n) \\
x_{n+1} &= x_n + h
\end{aligned}
$$
representa: O valor novo é o antigo, mais a inclinação vezes o tamanho do passo.
letras:
- $h$ | o tamanho do passo
- $f(x_n, y_n)$ | a inclinação no ponto em que você **está**
- $n$ | o número do passo, começando em 0
usar: Quando a equação não tem solução com fórmula, ou quando basta um valor aproximado.
condicoes: Uma condição inicial. E um $h$ pequeno o bastante para a inclinação não mudar muito dentro de um passo.
reconhecer: “Use o método de Euler com passo $h$”, “aproxime $y(1)$”.
relacoes: É a [série de Taylor](edo/series#taylor) cortada no segundo termo. O que foi jogado fora é o erro.
:::

## Passo a passo {#passos}

Aproxime $y(1)$ em $y' = x + y$, com $y(0) = 1$ e $h = 0{,}25$.

1. **Conte os passos.** De 0 a 1, com 0,25, são 4.
2. **Em cada linha,** calcule a inclinação $x + y$.
3. **Ande:** some $0{,}25$ vezes a inclinação ao $y$, e $0{,}25$ ao $x$.

| $x$ | $y$ | $x + y$ |
|---|---|---|
| 0 | 1 | 1 |
| 0,25 | 1,25 | 1,5 |
| 0,5 | 1,625 | 2,125 |
| 0,75 | 2,156 | 2,906 |
| 1 | 2,883 | fim |

A segunda linha, por exemplo: $1 + 0{,}25 \cdot 1 = 1{,}25$. A terceira: $1{,}25 + 0{,}25 \cdot 1{,}5 = 1{,}625$.

Resposta: $y(1) \approx 2{,}883$.

Esta equação tem fórmula, então dá para medir o erro. Ela é [linear](edo/linear#passos), e a solução é $y = 2e^x - x - 1$. O valor certo é $y(1) = 3{,}437$. O erro foi de $0{,}554$, o que é bastante.

## Quanto ele erra {#erro}

Com passos menores, a reta tem menos tempo para se afastar da curva. Veja o mesmo $y(1)$:

| $h$ | Euler | Erro |
|---|---|---|
| 0,5 | 2,500 | 0,937 |
| 0,25 | 2,883 | 0,554 |
| 0,125 | 3,132 | 0,305 |
| 0,01 | 3,410 | 0,027 |
| 0,001 | 3,434 | 0,003 |

Olhe as duas últimas linhas: dividir o passo por 10 dividiu o erro por 10. Quando $h$ já é pequeno, **metade do passo dá metade do erro**. É pouco: para ganhar uma casa decimal, é preciso dez vezes mais contas.

**Por que o erro se acumula?** Cada passo erra um pouquinho e entrega o ponto errado para o passo seguinte, que pergunta a inclinação no lugar errado.

**Para que lado ele erra?** Se a curva se abre para cima, a tangente fica abaixo dela, e o resultado sai menor que o certo. Foi o caso aqui. Se a curva se abre para baixo, sai maior.

::: cuidado Passo grande não erra só um pouco
Em $y' = -5y$ com $y(0) = 1$, a solução cai suavemente para zero. Com $h = 0{,}5$, cada passo multiplica $y$ por $1 - 2{,}5 = -1{,}5$. A conta dá $1$, $-1{,}5$, $2{,}25$, $-3{,}375$…, e explode, trocando de sinal. Se o resultado pula de um lado para o outro, diminua o passo.
:::

## Em Python {#codigo}

O método é uma repetição de duas linhas:

```python
def euler(f, x, y, h, passos):
    for _ in range(passos):
        y = y + h * f(x, y)
        x = x + h
    return y

def f(x, y):
    return x + y

for n in (4, 100, 1000):
    y = euler(f, 0, 1, 1/n, n)
    print(n, round(y, 4))
```

```saida
4 2.8828
100 3.4096
1000 3.4338
```

A ordem das duas linhas importa. O $y$ novo usa o $x$ **antigo**. Trocar as linhas é um erro que não dá mensagem nenhuma: só dá outro número.

A função recebe `f` como argumento. Assim, a mesma `euler` serve para qualquer equação.

## Errar menos com a mesma ideia {#melhorado}

Euler usa a inclinação do **começo** do passo para o passo inteiro. Melhor seria a média entre a do começo e a do fim. O problema é que o fim ainda não é conhecido. A saída é chutar o fim com Euler e corrigir:

::: formula Euler melhorado {#heun}
$$
\begin{aligned}
k_1 &= f(x_n, y_n) \\
k_2 &= f(x_n + h, \; y_n + h\,k_1) \\
y_{n+1} &= y_n + h \cdot \frac{k_1 + k_2}{2}
\end{aligned}
$$
representa: Um passo de Euler com a média de duas inclinações.
letras:
- $k_1$ | a inclinação no começo do passo
- $k_2$ | a inclinação no fim, no ponto que Euler chutaria
- $h$ | o tamanho do passo
usar: Quando Euler pediria passos demais.
condicoes: As mesmas de Euler. Cada passo custa duas contas de $f$, em vez de uma.
reconhecer: “Euler melhorado”, “método de Heun”.
relacoes: Metade do passo dá **um quarto** do erro. Os métodos de Runge-Kutta levam a ideia adiante, com mais inclinações por passo.
:::

| $h$ | Melhorado | Erro |
|---|---|---|
| 0,5 | 3,281 | 0,155 |
| 0,25 | 3,390 | 0,047 |
| 0,125 | 3,424 | 0,013 |

Com 8 passos, e 16 contas de $f$, ele já erra menos que Euler com 100.

::: confira
Em $y' = 2y$ com $y(0) = 1$, quanto Euler dá para $y(1)$ com $h = 0{,}5$? E o valor certo?
resposta:
Cada passo multiplica $y$ por $1 + 0{,}5 \cdot 2 = 2$. Em dois passos: $1$, $2$, $4$. O valor certo é $e^2 = 7{,}39$. O passo é grande demais para uma curva que sobe tão depressa.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “com passo $h$”, “em $n$ passos” | [monte a tabela](#passos). $h$ é a distância dividida por $n$ |
| “aproxime $y(1)$” | siga até $x = 1$, e pare no $y$ |
| “estime o erro” | compare com a solução exata, ou com metade do passo |
| “acima ou abaixo do valor real?” | [veja para onde a curva se abre](#erro) |
| “por que oscila?” | [passo grande demais](#erro) |

## Exemplos resolvidos {#exemplos}

::: exemplo Três passos à mão
Use Euler com $h = 0{,}2$ para aproximar $y(0{,}6)$ em $y' = 2x - y$, com $y(0) = 3$.
resolucao:
São três passos. Em cada um, $y$ novo é $y + 0{,}2 \cdot (2x - y)$.

1. Em $x = 0$: inclinação $0 - 3 = -3$. $y = 3 - 0{,}6 = 2{,}4$.
2. Em $x = 0{,}2$: inclinação $0{,}4 - 2{,}4 = -2$. $y = 2{,}4 - 0{,}4 = 2$.
3. Em $x = 0{,}4$: inclinação $0{,}8 - 2 = -1{,}2$. $y = 2 - 0{,}24 = 1{,}76$.

Resposta: $y(0{,}6) \approx 1{,}76$.

A solução exata é $y = 2x - 2 + 5e^{-x}$, e $y(0{,}6) = 1{,}944$. O resultado saiu abaixo, porque a curva se abre para cima.
:::

::: exemplo O mesmo problema, com a média
Use Euler melhorado com $h = 0{,}5$ para aproximar $y(1)$ em $y' = x + y$, com $y(0) = 1$.
resolucao:
**Primeiro passo**, em $(0; \; 1)$:
- $k_1 = 0 + 1 = 1$
- chute: $1 + 0{,}5 \cdot 1 = 1{,}5$, então $k_2 = 0{,}5 + 1{,}5 = 2$
- média $1{,}5$: $y = 1 + 0{,}75 = 1{,}75$

**Segundo passo**, em $(0{,}5; \; 1{,}75)$:
- $k_1 = 0{,}5 + 1{,}75 = 2{,}25$
- chute: $1{,}75 + 1{,}125 = 2{,}875$, então $k_2 = 1 + 2{,}875 = 3{,}875$
- média $3{,}0625$: $y = 1{,}75 + 1{,}53 = 3{,}28$

Resposta: $y(1) \approx 3{,}28$. Com o mesmo passo, Euler dá $2{,}5$. O certo é $3{,}44$.
:::

::: exemplo Uma equação sem fórmula
Estime $y(1)$ em $y' = x^2 + y^2$, com $y(0) = 0$, sem conhecer a resposta certa.
resolucao:
Sem solução exata, o jeito é diminuir o passo e ver que casas param de mudar.

```python
def euler(f, x, y, h, passos):
    for _ in range(passos):
        y = y + h * f(x, y)
        x = x + h
    return y

def f(x, y):
    return x ** 2 + y ** 2

for n in (10, 100, 1000, 10000):
    y = euler(f, 0, 0, 1/n, n)
    print(n, round(y, 5))
```

```saida
10 0.29254
100 0.34402
1000 0.34961
10000 0.35017
```

As mudanças vão ficando dez vezes menores: $0{,}051$, depois $0{,}006$, depois $0{,}0006$. A próxima mudaria a quarta ou a quinta casa.

Resposta: $y(1) \approx 0{,}350$, com três casas confiáveis.
:::

::: exemplo Que passo não explode?
Em $y' = -5y$ com $y(0) = 1$, para quais $h$ o método de Euler também tende a zero?
resolucao:
1. **Um passo.** $y + h \cdot (-5y) = (1 - 5h)\,y$. É sempre a mesma multiplicação.
2. **Depois de $n$ passos,** $y_n = (1 - 5h)^n$, uma progressão geométrica.
3. **Ela tende a zero** se a razão está entre $-1$ e 1: $1 - 5h > -1$ dá $h < 0{,}4$.

Resposta: $h$ menor que $0{,}4$. E abaixo de $0{,}2$ a razão é positiva, e o resultado nem troca de sinal, como na solução de verdade.
:::

## Resumo {#resumo}

- $y_{n+1} = y_n + h \cdot f(x_n, y_n)$: valor antigo, mais inclinação vezes passo.
- A inclinação é sempre a do ponto em que se **está**.
- Euler: metade do passo, metade do erro. Melhorado: metade do passo, um quarto do erro.
- Passo grande pode explodir. Se os valores pulam de sinal, diminua.
- Sem solução exata, refaça com um passo menor e veja que casas ficaram iguais.

## Fontes {#fontes}

- Boyce e DiPrima, *Equações diferenciais elementares e problemas de valores de contorno*, 10. ed., LTC, 2015, seções 2.7 (método de Euler) e 8.1 a 8.3 (erros, Euler aprimorado e Runge-Kutta). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/boycediffeqbr10/details.html)
- Jiří Lebl, *Notes on Diffy Qs*, [seção 1.7](https://www.jirka.org/diffyqs/html/numer_section.html). Livro aberto. Mostra o erro caindo com o passo e casos em que o método engana.
- William Trench, *Elementary Differential Equations with Boundary Value Problems*, seções [3.1](https://math.libretexts.org/Bookshelves/Differential_Equations/Elementary_Differential_Equations_with_Boundary_Value_Problems_(Trench)/03%3A_Numerical_Methods/3.01%3A_Euler's_Method) e [3.2](https://math.libretexts.org/Bookshelves/Differential_Equations/Elementary_Differential_Equations_with_Boundary_Value_Problems_(Trench)/03%3A_Numerical_Methods/3.02%3A_The_Improved_Euler_Method_and_Related_Methods). Livro aberto.
- Paul Dawkins, *Paul’s Online Math Notes*, Universidade Lamar: [Euler’s Method](https://tutorial.math.lamar.edu/Classes/DE/EulersMethod.aspx).
- SciPy, [solve_ivp](https://docs.scipy.org/doc/scipy/reference/generated/scipy.integrate.solve_ivp.html): a função pronta de Python para isso, que escolhe o tamanho do passo sozinha.
