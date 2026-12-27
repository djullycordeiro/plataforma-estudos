---
de: EDO
assunto: Linear de 1ª ordem
resumo: Como resolver as equações que não separam, multiplicando tudo por uma função escolhida a dedo, o fator integrante.
conferida: 2026-12-26
---

## Um tanque com sal {#problema}

Um tanque tem 100 litros de água pura. Entram 3 litros por minuto de água salgada, com 2 gramas de sal por litro. A mistura, sempre bem mexida, sai a 2 litros por minuto. Quanto sal há no tanque depois de um tempo?

![Tanque com um cano de entrada no alto e outro de saída embaixo](tanque.svg "O volume cresce 1 litro por minuto.")

Escreva a regra: a quantidade de sal $S$ muda conforme o que **entra** menos o que **sai**.

- Entra: 3 L/min vezes 2 g/L, que dá 6 g/min.
- Sai: 2 L/min vezes a concentração do tanque. O volume no minuto $t$ é $100 + t$, então a concentração é $\frac{S}{100 + t}$.

$$ S' = 6 - \frac{2}{100 + t}\,S $$

Tente [separar](edo/separaveis#separar): não dá, porque o 6 está somando. Esta aula é sobre o que fazer agora.

## Reconhecer uma equação linear {#forma}

Uma equação é **linear de primeira ordem** quando dá para escrevê-la assim, a **forma padrão**:

$$ y' + P(x)\,y = Q(x) $$

Em palavras: $y$ e $y'$ aparecem sozinhos, sem potência, sem multiplicar um pelo outro e sem estar dentro de outra função. O que vem na frente deles pode ser qualquer coisa que só tenha $x$.

| Equação | Linear? | Por quê |
|---|---|---|
| $x y' + 2y = x^3$ | sim | divida por $x$ |
| $y' = x + y$ | sim | é $y' - y = x$ |
| $y' + \text{sen}(x)\,y = e^x$ | sim | o seno é de $x$ |
| $y' + y^2 = x$ | não | $y$ ao quadrado |
| $y\,y' = x$ | não | $y$ multiplica $y'$ |
| $y' + \text{sen}(y) = 0$ | não | $y$ dentro do seno |

## A ideia: um produto escondido {#ideia}

Olhe para esta equação:

$$ x^2 y' + 2xy = 5x^4 $$

O lado esquerdo é a derivada de um produto. Pela regra do produto, $(x^2 y)' = x^2 y' + 2xy$. Então a equação é só $(x^2 y)' = 5x^4$. Integre dos dois lados: $x^2 y = x^5 + C$. Resolvido.

Nem toda equação já vem assim. Mas dá para **fazer** com que ela fique assim, multiplicando tudo por uma função $\mu(x)$ bem escolhida. Qual? Multiplique a forma padrão por $\mu$:

$$ \mu y' + \mu P y = \mu Q $$

Para o lado esquerdo ser $(\mu y)' = \mu y' + \mu' y$, é preciso que $\mu' = \mu P$. Essa equação é separável, e a solução é uma exponencial:

::: formula Fator integrante {#fator}
$$
\begin{aligned}
\mu(x) &= e^{\int P(x)\,dx} \\
(\mu\, y)' &= \mu\, Q \\
y &= \frac{1}{\mu} \left( \int \mu\, Q\,dx + C \right)
\end{aligned}
$$
representa: A função que, multiplicada pela equação, transforma o lado esquerdo na derivada de um produto. Aí é só integrar.
letras:
- $\mu(x)$ | o fator integrante (a letra grega “mi”)
- $P(x)$ | o que multiplica $y$ na forma padrão, **com o sinal**
- $Q(x)$ | o que sobra do outro lado, sem $y$
- $C$ | a constante da integração
usar: Em toda equação linear de primeira ordem. Se ela também separa, separar costuma ser mais rápido.
condicoes: A equação precisa estar na **forma padrão**, com $y'$ sozinho. $P$ e $Q$ têm que ser contínuas no intervalo em que você quer a solução.
reconhecer: $y'$ e $y$ na primeira potência, com funções de $x$ na frente.
relacoes: O $\mu$ sai de uma equação [separável](edo/separaveis). A terceira linha é só a segunda, integrada e dividida por $\mu$: guarde o processo, e não ela.
:::

Na integral do expoente não precisa de $C$. Ele multiplicaria a equação inteira por um número, e o número se cancelaria.

### O expoente quase sempre simplifica {#simplificar}

Quando a integral de $P$ dá um logaritmo, a exponencial o desfaz: $e^{n \ln x} = x^n$. Não deixe $\mu$ na forma $e^{2 \ln x}$, porque a conta seguinte fica impossível.

| $P(x)$ | $\int P\,dx$ | $\mu$ |
|---|---|---|
| $3$ | $3x$ | $e^{3x}$ |
| $\frac{2}{x}$ | $2 \ln x$ | $x^2$ |
| $-\frac{1}{x}$ | $-\ln x$ | $\frac{1}{x}$ |
| $2x$ | $x^2$ | $e^{x^2}$ |
| $\frac{2}{100 + t}$ | $2 \ln(100 + t)$ | $(100 + t)^2$ |
| $\text{tg}\,x$ | $-\ln(\cos x)$ | $\frac{1}{\cos x}$ |

## Passo a passo {#passos}

Resolva $x y' + 2y = x^3$, para $x > 0$.

1. **Forma padrão.** Divida por $x$: $y' + \frac{2}{x} y = x^2$. Então $P = \frac{2}{x}$ e $Q = x^2$.
2. **Fator integrante.** $\mu = e^{2 \ln x} = x^2$.
3. **Multiplique tudo**, os dois lados: $x^2 y' + 2xy = x^4$.
4. **Junte o lado esquerdo.** $(x^2 y)' = x^4$. Confira derivando o produto: tem que voltar ao passo 3.
5. **Integre.** $x^2 y = \frac{x^5}{5} + C$.
6. **Isole.** Divida **tudo** por $x^2$: $y = \frac{x^3}{5} + \frac{C}{x^2}$.
7. **Confira.** $y' = \frac{3x^2}{5} - \frac{2C}{x^3}$. Então $xy' + 2y = \frac{3x^3}{5} - \frac{2C}{x^2} + \frac{2x^3}{5} + \frac{2C}{x^2} = x^3$. Certo.

::: cuidado Os três erros que mais custam ponto
- Pegar o $P$ **antes** da forma padrão. Em $xy' + 2y = x^3$, o $P$ é $\frac{2}{x}$, e não 2.
- Perder o sinal. Em $y' - y = x$, o $P$ é $-1$.
- Esquecer de dividir o $C$. A resposta é $\frac{x^3}{5} + \frac{C}{x^2}$, e não $\frac{x^3}{5} + C$.
:::

::: confira
Qual é o fator integrante de $y' = 3y + e^x$?
resposta:
$e^{-3x}$. Na forma padrão, a equação é $y' - 3y = e^x$, então $P = -3$. Quem lê o 3 sem passar $y$ para a esquerda acha $e^{3x}$, que não funciona.
:::

## Quando só aparecem y′ e y″ {#sem-y}

Uma equação de segunda ordem **sem o $y$** é uma linear de primeira ordem disfarçada. Chame $v = y'$. Então $y'' = v'$, e a equação fica só com $v$. Resolva para $v$, e integre mais uma vez para achar $y$. Cada integração traz uma constante, então a resposta tem **duas**.

## Entra menos sai {#tanque}

Todo problema de tanque segue a mesma montagem:

::: formula Balanço do tanque {#balanco}
$$
\begin{aligned}
S' &= v_e\, c_e - v_s\, \frac{S}{V(t)} \\
V(t) &= V_0 + (v_e - v_s)\,t
\end{aligned}
$$
representa: O sal que muda por minuto é o que entra menos o que sai.
letras:
- $S$ | quantidade de sal no tanque | g ou kg
- $v_e$ e $v_s$ | vazão de entrada e de saída | L/min
- $c_e$ | concentração do que entra | g/L
- $V(t)$ | volume no instante $t$ | L
- $V_0$ | volume no começo | L
usar: Tanques, lagos poluídos, salas com fumaça: qualquer mistura com entrada e saída.
condicoes: Mistura bem mexida, para a saída ter a concentração do tanque.
reconhecer: “Entra uma solução”, “bem misturada”, “sai na mesma vazão”.
relacoes: Se $v_e = v_s$, o volume não muda e a equação também [separa](edo/separaveis#separar).
:::

A unidade ensina a montar: L/min vezes g/L dá g/min, que é a unidade de $S'$. Se as unidades não fecham, falta alguma coisa.

## Como reconhecer na questão {#reconhecer}

| A equação | O que fazer |
|---|---|
| fatora em $g(x) \cdot h(y)$ | [separe](edo/separaveis#passos), é mais rápido |
| $y$ e $y'$ sem potência, com uma soma | [fator integrante](#passos) |
| tem algo na frente de $y'$ | divida tudo por ele primeiro |
| tem $y^2$, $\sqrt{y}$ ou $yy'$ | não é linear: procure outro método |
| tem $y'$ e $y''$, mas não $y$ | [troque $v = y'$](#sem-y) |
| tanque, mistura, entra e sai | [monte o balanço](#tanque) |

## Exemplos resolvidos {#exemplos}

::: exemplo Uma condição em x = 1
Resolva $x y' - y = x^2 e^x$, com $y(1) = 0$.
resolucao:
1. **Forma padrão.** $y' - \frac{1}{x} y = x e^x$. O $P$ é $-\frac{1}{x}$.
2. **Fator integrante.** $\mu = e^{-\ln x} = \frac{1}{x}$.
3. **Multiplique.** $\frac{1}{x} y' - \frac{1}{x^2} y = e^x$, que é $\left( \frac{y}{x} \right)' = e^x$.
4. **Integre.** $\frac{y}{x} = e^x + C$, então $y = x e^x + Cx$.
5. **A condição.** $0 = e + C$, então $C = -e$.

Resposta: $y = x e^x - e x$. Vale para $x > 0$: em $x = 0$, a forma padrão divide por zero.
:::

::: exemplo Uma integral por partes no caminho
Resolva $y' = x + y$, com $y(0) = 1$.
resolucao:
1. **Forma padrão.** $y' - y = x$, com $P = -1$ e $\mu = e^{-x}$.
2. **Multiplique e junte.** $(e^{-x} y)' = x e^{-x}$.
3. **Integre por partes.** Com $u = x$ e $dv = e^{-x} dx$, sai $\int x e^{-x} dx = -x e^{-x} - e^{-x} + C$.
4. **Isole.** Dividir por $e^{-x}$ é multiplicar por $e^x$: $y = -x - 1 + C e^x$.
5. **A condição.** $1 = -1 + C$, então $C = 2$.

Resposta: $y = 2e^x - x - 1$. Confira: $y' = 2e^x - 1$, e $x + y = 2e^x - 1$. Iguais.
:::

::: exemplo O tanque com sal
No tanque do começo da aula, quanto sal há no instante em que ele chega a 200 litros?
resolucao:
1. **Forma padrão.** $S' + \frac{2}{100 + t} S = 6$.
2. **Fator integrante.** $\mu = (100 + t)^2$.
3. **Junte e integre.** $\left( (100 + t)^2 S \right)' = 6(100 + t)^2$. Logo $(100 + t)^2 S = 2(100 + t)^3 + C$.
4. **A condição.** A água era pura: $S(0) = 0$. Sai $C = -2 \cdot 100^3$.
5. **A função.**

   $$ S = 2(100 + t) - \frac{2 \cdot 100^3}{(100 + t)^2} $$

6. **Com 200 litros**, $t = 100$ min: $S = 400 - \frac{2.000.000}{40.000} = 350$ g.

Bom senso: se o tanque todo tivesse a concentração da entrada, 2 g/L, haveria 400 g. Ele ainda carrega um resto da água pura, então 350 g faz sentido.
:::

::: exemplo Segunda ordem sem o y
Resolva $x y'' + y' = 4x$, para $x > 0$.
resolucao:
1. **Troque.** Com $v = y'$, fica $x v' + v = 4x$.
2. **Forma padrão.** $v' + \frac{1}{x} v = 4$, e $\mu = x$.
3. **Junte e integre.** $(xv)' = 4x$, então $xv = 2x^2 + C_1$, e $v = 2x + \frac{C_1}{x}$.
4. **Volte para $y$.** Integre $v$: $y = x^2 + C_1 \ln x + C_2$.

Repare no passo 3: $xv' + v$ já era a derivada de $xv$. Quem percebe isso no começo pula o fator integrante.
:::

## Resumo {#resumo}

- Forma padrão primeiro: $y' + P(x) y = Q(x)$, com $y'$ sozinho.
- $\mu = e^{\int P\,dx}$, já simplificado. O sinal de $P$ importa.
- Multiplique os dois lados. O esquerdo vira $(\mu y)'$.
- Integre, ponha o $C$ e divida **tudo** por $\mu$.
- Sem $y$ na equação, troque $v = y'$.
- Tanque: o que entra menos o que sai, com o volume que muda.

## Fontes {#fontes}

- Boyce e DiPrima, *Equações diferenciais elementares e problemas de valores de contorno*, 10. ed., LTC, 2015, seções 2.1 (equações lineares e fator integrante) e 2.3 (modelagem). [Sumário da edição em inglês](https://www.webassign.net/features/textbooks/boycediffeqbr10/details.html)
- Paul Dawkins, *Paul’s Online Math Notes*, Universidade Lamar: [Linear Equations](https://tutorial.math.lamar.edu/Classes/DE/Linear.aspx) e [Modeling](https://tutorial.math.lamar.edu/Classes/DE/Modeling.aspx), com vários tanques resolvidos.
- Jiří Lebl, *Notes on Diffy Qs*, [seção 1.4](https://www.jirka.org/diffyqs/html/intfactor_section.html). Livro aberto. Também aconselha guardar o processo, e não a fórmula pronta.
- MIT OpenCourseWare 18.03SC, *Differential Equations*, [unidade I](https://ocw.mit.edu/courses/18-03sc-differential-equations-fall-2011/). Aulas em vídeo e listas com gabarito.
