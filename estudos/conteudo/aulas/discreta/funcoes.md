---
de: Discreta
assunto: Funções
resumo: O que faz de uma relação uma função, como provar que ela é injetora ou sobrejetora e como voltar com a inversa.
conferida: 2026-12-26
---

## Um armário para cada aluno {#problema}

Uma escola vai dar um armário a cada aluno. Antes de entregar as chaves, a direção faz três perguntas:

- **Todo aluno recebeu um**, e só um?
- Há **dois alunos no mesmo** armário?
- Sobrou **algum vazio**?

A primeira pergunta diz se a distribuição é uma **função**. A segunda, se ela é **injetora**. A terceira, se é **sobrejetora**. E se as três respostas forem boas, dá para fazer o caminho de volta: pelo armário, descobrir o dono. É a **inversa**.

Na escola você viu função como fórmula e gráfico. Aqui a ideia é mais ampla: vale para qualquer conjunto, e o que se pede é **provar** cada uma dessas respostas.

## O que é uma função {#funcao}

::: conceito Função de A em B {#def-funcao}
```texto
f: A → B
cada a tem exatamente um f(a)
```
representa: Uma [relação](discreta/relacoes) em que ninguém de $A$ fica sem par, e ninguém de $A$ tem dois.
letras:
- `A` | o **domínio**: de onde se sai
- `B` | o **contradomínio**: aonde se pode chegar
- `f(a)` | a **imagem** de $a$: aonde ele chegou
usar: Sempre que cada entrada determina uma saída.
condicoes: A exigência é só sobre $A$. Em $B$ pode haver quem receba dois e quem não receba nenhum.
reconhecer: “É função?”, “bem definida”.
relacoes: $f(a) = b$ é outro jeito de escrever que o par $(a, b)$ está na relação.
:::

O conjunto dos valores que são **atingidos** é a **imagem** da função. Ela está contida no contradomínio, mas pode ser menor. Em $f(x) = x^2$, dos reais nos reais, o contradomínio tem os negativos, e a imagem não.

::: cuidado O domínio faz parte da função
“$f(x) = 2x + 1$” não é uma função completa: falta dizer de onde para onde. Dos **reais** nos reais, ela atinge tudo. Dos **inteiros** nos inteiros, só atinge os ímpares. A fórmula é a mesma, e as respostas mudam. Leia sempre os conjuntos do enunciado antes de começar: ℤ são os inteiros, ℕ os naturais, ℚ as frações e ℝ os reais.
:::

## Injetora e sobrejetora {#tipos}

![Quatro desenhos com setas de um grupo para outro. Injetora: três setas para três de quatro pontos. Sobrejetora: quatro setas cobrindo três pontos, dois deles no mesmo. Bijetora: três setas para três pontos. Não é função: um ponto com duas setas e outro sem nenhuma](fun-tipos.svg "Olhe o lado direito: a injetora não repete ninguém, e a sobrejetora não esquece ninguém.")

::: formula Função injetora {#injetora}
$$ f(x_1) = f(x_2) \;\to\; x_1 = x_2 $$
representa: Entradas diferentes dão saídas diferentes. Ninguém divide armário.
letras:
- $x_1$, $x_2$ | dois elementos **quaisquer** do domínio
- $f(x_1)$ | aonde o primeiro chega
usar: Para saber se, olhando a saída, dá para descobrir a entrada sem dúvida.
condicoes: Vale para todo par do domínio. Um único caso de $x_1 \ne x_2$ com a mesma saída derruba.
reconhecer: “É injetora?”, “um para um”, “valores distintos têm imagens distintas”.
relacoes: É a [contrapositiva](discreta/demonstracao#leis) de “se $x_1 \ne x_2$, então $f(x_1) \ne f(x_2)$”. Diz o mesmo, e é mais fácil de usar, porque começa com uma igualdade.
:::

::: formula Função sobrejetora {#sobrejetora}
$$ \forall b \in B, \;\; \exists a \in A: \;\; f(a) = b $$
representa: Todo elemento do contradomínio é atingido. Nenhum armário sobra.
letras:
- $b$ | um alvo **qualquer** do contradomínio
- $a$ | uma entrada que acerta esse alvo
usar: Para saber se a função alcança tudo.
condicoes: O $a$ encontrado tem que estar **no domínio**. É aí que os inteiros costumam falhar.
reconhecer: “É sobrejetora?”, “a imagem é todo o contradomínio”.
relacoes: Injetora e sobrejetora ao mesmo tempo é **bijetora**, e só ela tem [inversa](#inversa).
:::

São quatro tarefas diferentes. Escolha a sua antes de escrever:

| Quero | O que escrever |
|---|---|
| provar que é injetora | “suponha $f(x_1) = f(x_2)$” e chegue em $x_1 = x_2$ |
| provar que não é | dois números diferentes com a mesma saída |
| provar que é sobrejetora | “seja $b$ qualquer”. Resolva $f(x) = b$ e mostre que o $x$ está no domínio |
| provar que não é | um $b$ que ninguém atinge, e o motivo |

**Na prática, resolva $f(x) = b$.** Se sempre há **no máximo** uma solução no domínio, é injetora. Se sempre há **pelo menos** uma, é sobrejetora. Se há exatamente uma, é bijetora.

**Em conjuntos finitos**, dá para contar. Se há mais alunos que armários, dois vão dividir: não existe função injetora de um conjunto maior para um menor. É o **princípio da casa dos pombos**, e é por isso que uma [tabela hash](aed/hash#colisao) sempre pode ter colisões. Se os dois conjuntos têm o mesmo tamanho, ser injetora e ser sobrejetora são a mesma coisa.

## Compor {#composta}

$(g \circ f)(x) = g(f(x))$: aplique $f$, e no resultado aplique $g$. Leia de dentro para fora. Com $f(x) = 2x + 1$ e $g(x) = x^2$:

- $g(f(3)) = g(7) = 49$
- $f(g(3)) = f(9) = 19$

A ordem muda o resultado. É a mesma [composição das relações](discreta/relacoes#composicao).

Duas frases que se usam prontas: a composta de duas injetoras é injetora, e a composta de duas sobrejetoras é sobrejetora. A primeira está provada nos exemplos.

## A inversa {#inversa}

::: formula Função inversa {#formula-inversa}
$$ f^{-1}(b) = a \iff f(a) = b $$
representa: O caminho de volta: dada a saída, devolve a entrada.
letras:
- $f^{-1}$ | a inversa, que vai de $B$ em $A$
- $b$ | uma saída de $f$
- $a$ | a única entrada que dá essa saída
usar: Para desfazer uma função: decifrar uma mensagem, converter de volta uma medida.
condicoes: $f$ tem que ser **bijetora**. Se não fosse injetora, a volta teria dois destinos. Se não fosse sobrejetora, alguns pontos de $B$ não teriam volta.
reconhecer: “Determine $f^{-1}$”, “tem inversa?”.
relacoes: O $-1$ não é expoente: $f^{-1}(x)$ não é $1/f(x)$. Vale $f^{-1}(f(x)) = x$, que serve para conferir.
:::

**Para achar a fórmula:** escreva $y = f(x)$, isole o $x$, e no fim troque os nomes. Se $y = 2x + 1$, então $x = \frac{y - 1}{2}$. Logo, $f^{-1}(x) = \frac{x - 1}{2}$, nos reais.

**A inversa da composta** troca a ordem: $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$. Você calça a meia e depois o sapato. Para desfazer, tira o sapato primeiro.

::: confira
De um conjunto com 3 elementos para um com 4, quantas funções existem? Quantas são injetoras?
resposta:
Cada um dos 3 elementos escolhe entre 4 destinos: $4 \cdot 4 \cdot 4 = 64$ funções. Nas injetoras ninguém repete: $4 \cdot 3 \cdot 2 = 24$. Sobrejetora, nenhuma: 3 setas não cobrem 4 pontos.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “esta relação é uma função?” | [cada um do domínio](#def-funcao) tem exatamente uma seta? |
| “prove que é injetora” | comece por $f(x_1) = f(x_2)$ |
| “nos inteiros”, “de ℤ em ℤ” | desconfie da sobrejetora: o $x$ isolado é inteiro? |
| “determine a imagem” | veja para quais $b$ a equação $f(x) = b$ tem solução |
| “tem inversa?” | é bijetora? Se for, isole o $x$ |
| a fórmula muda para par e ímpar | prove [por casos](discreta/demonstracao#casos) |

## Exemplos resolvidos {#exemplos}

::: exemplo Qual delas é função?
De $\{1, 2, 3\}$ em $\{a, b, c\}$. Classifique: (i) $\{(1, a),\, (2, b)\}$; (ii) $\{(1, a),\, (1, b),\, (2, c),\, (3, c)\}$; (iii) $\{(1, b),\, (2, b),\, (3, c)\}$.
resolucao:
**(i) Não é função.** O 3 ficou sem par.

**(ii) Não é função.** O 1 tem dois pares.

**(iii) É função.** Cada um de 1, 2 e 3 tem exatamente um. Não é injetora, porque $f(1) = f(2) = b$. Não é sobrejetora, porque ninguém chega em $a$. A imagem é $\{b, c\}$.

Note que na (iii) o $b$ recebe dois. Isso pode. O que não pode é alguém **sair** duas vezes.
:::

::: exemplo Uma reta nos inteiros
$f$ vai de ℤ em ℤ, com $f(x) = 3x - 2$. É injetora? É sobrejetora? Qual é a imagem?
resolucao:
**Injetora: sim.** Suponha $f(x_1) = f(x_2)$. Então $3x_1 - 2 = 3x_2 - 2$. Some 2 dos dois lados e divida por 3: $x_1 = x_2$.

**Sobrejetora: não.** Seja $b$ um alvo. De $3x - 2 = b$ sai $x = \frac{b + 2}{3}$, que nem sempre é inteiro. Com $b = 0$, daria $x = \frac{2}{3}$. Nenhum inteiro chega em 0.

**A imagem** são os $b$ em que $b + 2$ é múltiplo de 3: …, −5, −2, 1, 4, 7, … São os números que deixam resto 1 na divisão por 3.

**Confira:** $f(-1) = -5$, $f(0) = -2$, $f(1) = 1$, $f(2) = 4$. Se o domínio e o contradomínio fossem os reais, ela seria bijetora.
:::

::: exemplo Uma parábola nos inteiros
$f$ vai de ℤ em ℤ, com $f(x) = x^2 - 4x$. É injetora? É sobrejetora?
resolucao:
1. **Teste alguns valores:** $f(0) = 0$, $f(1) = -3$, $f(2) = -4$, $f(3) = -3$, $f(4) = 0$.
2. **Injetora: não.** $f(0) = f(4) = 0$, e $0 \ne 4$. Um exemplo basta.
3. **Sobrejetora: não.** Complete o quadrado: $x^2 - 4x = (x - 2)^2 - 4$. Como um quadrado nunca é negativo, $f(x) \ge -4$. O $-5$, por exemplo, não é atingido.

Se você só dissesse “testei vários e nenhum deu −5”, não seria prova. Faltaria a razão, que é o quadrado.
:::

::: exemplo Uma regra para pares e outra para ímpares
$f$ vai de ℤ em ℤ. Se $x$ é par, $f(x) = x + 1$. Se $x$ é ímpar, $f(x) = x - 1$. Prove que é bijetora e ache a inversa.
resolucao:
**Uma observação antes:** par mais 1 é ímpar, e ímpar menos 1 é par. A $f$ sempre troca par por ímpar.

**Injetora.** Suponha $f(x_1) = f(x_2)$. Se esse valor é ímpar, $x_1$ e $x_2$ eram pares, e $x_1 + 1 = x_2 + 1$. Se é par, os dois eram ímpares, e $x_1 - 1 = x_2 - 1$. Nos dois casos, $x_1 = x_2$.

**Sobrejetora.** Seja $b$ um inteiro qualquer. Se $b$ é ímpar, use $a = b - 1$, que é par: $f(a) = b - 1 + 1 = b$. Se $b$ é par, use $a = b + 1$, que é ímpar: $f(a) = b + 1 - 1 = b$.

**A inversa** sai da última conta: do ímpar, tire 1. Do par, some 1. É a própria $f$. Faz sentido, porque ela troca 0 com 1, 2 com 3, 4 com 5, e trocar duas vezes não muda nada.
:::

::: exemplo Achar a inversa de uma fração
$f(x) = \frac{3x + 1}{x - 2}$, para todo real $x \ne 2$. Ache $f^{-1}$ e diga que valor a $f$ nunca atinge.
resolucao:
1. **Escreva** $y = \frac{3x + 1}{x - 2}$ e tire o denominador: $y(x - 2) = 3x + 1$.
2. **Junte os $x$:** $yx - 3x = 2y + 1$, ou $x(y - 3) = 2y + 1$.
3. **Isole:** $x = \frac{2y + 1}{y - 3}$. Isso exige $y \ne 3$.
4. **Resposta:** $f^{-1}(x) = \frac{2x + 1}{x - 3}$. O valor nunca atingido é **3**.

**Confira** com um número: $f(5) = \frac{16}{3}$. E $f^{-1}\left(\frac{16}{3}\right) = \frac{35/3}{7/3} = 5$.

Para cada $y \ne 3$ saiu **um** $x$, e só um. Isso já prova que $f$ é bijetora dos reais sem o 2 nos reais sem o 3.
:::

::: exemplo Provar algo sobre qualquer função
(a) Prove que, se $f$ e $g$ são injetoras, $g \circ f$ também é. (b) Se $g \circ f$ é injetora, $g$ tem que ser?
resolucao:
**(a)** Suponha $g(f(x_1)) = g(f(x_2))$. Como $g$ é injetora, o que está dentro é igual: $f(x_1) = f(x_2)$. Como $f$ é injetora, $x_1 = x_2$. É o que a definição pede.

**(b) Não.** Contraexemplo: $f$ vai de $\{1\}$ em $\{a, b\}$, com $f(1) = a$. E $g$ manda $a$ e $b$ para o mesmo ponto. A $g$ não é injetora. Mas $g \circ f$ tem uma entrada só, e não há como repetir.

**Por quê:** a repetição da $g$ acontece em um ponto, o $b$, a que a $f$ nunca chega.
:::

## Resumo {#resumo}

- Função: cada elemento do domínio com exatamente uma saída.
- Injetora: suponha $f(x_1) = f(x_2)$ e chegue em $x_1 = x_2$.
- Sobrejetora: pegue $b$ qualquer, resolva $f(x) = b$ e confira se o $x$ está no domínio.
- Domínio e contradomínio mudam a resposta.
- Bijetora: tem inversa. Isole o $x$.
- $(g \circ f)^{-1} = f^{-1} \circ g^{-1}$: a última a entrar é a primeira a sair.

## Fontes {#fontes}

- Rosen, *Matemática discreta e suas aplicações*, 6. ed., McGraw-Hill, 2009, seção 2.3 (funções). [Sumário da edição em inglês](https://highered.mheducation.com/sites/0072880082/information_center_view0/table_of_contents.html)
- Oscar Levin, *Discrete Mathematics: An Open Introduction*, 4. ed., seções [5.2](https://discrete.openmathbooks.org/dmoi4/sec_structures-functions.html) (funções) e [1.5](https://discrete.openmathbooks.org/dmoi4/sec_logic-structures.html) (provas com funções).
- Doerr e Levasseur, *Applied Discrete Structures*, seções [7.1](https://discretemath.org/ads/s-function-def-notation.html) (definição), [7.2](https://discretemath.org/ads/s-properties-of-functions.html) (injetora e sobrejetora) e [7.3](https://discretemath.org/ads/s-function-composition.html) (composição e inversa).
- Lehman, Leighton e Meyer, *Mathematics for Computer Science*, MIT 6.042J, 2015, seções 4.3 a 4.5. [Leituras do curso](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/pages/readings/)
