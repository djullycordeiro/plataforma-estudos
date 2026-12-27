---
de: Discreta
assunto: Equivalência e ordem
resumo: As relações que separam um conjunto em grupos e as que põem as coisas em fila, com o diagrama de Hasse.
conferida: 2026-12-26
---

## Duas perguntas do dia a dia {#problema}

**“Dá no mesmo?”** Uma nota de 10 vale o mesmo que duas de 5. No relógio de ponteiros, 3 h e 15 h são o mesmo desenho. Você trata coisas diferentes como iguais, porque só um aspecto delas interessa.

**“O que vem antes?”** Para fazer um bolo, bater a massa vem antes de assar. Mas untar a forma e quebrar os ovos podem vir em qualquer ordem.

São os dois tipos mais importantes de [relação](discreta/relacoes). A primeira **agrupa**: é a equivalência. A segunda **organiza**: é a ordem. As duas são reflexivas e transitivas. A diferença está em uma palavra: a equivalência é simétrica, e a ordem é **anti**ssimétrica.

## Relação de equivalência {#equivalencia}

::: conceito Relação de equivalência {#rel-equivalencia}
```texto
reflexiva + simétrica + transitiva
```
representa: Uma relação que se comporta como “dá no mesmo”. Ela separa o conjunto em grupos, e dentro de cada grupo todos são iguais **naquele aspecto**.
letras:
- `reflexiva` | todo elemento dá no mesmo que ele próprio
- `simétrica` | se $a$ dá no mesmo que $b$, então $b$ dá no mesmo que $a$
- `transitiva` | se $a$ e $b$, e também $b$ e $c$, então $a$ e $c$
usar: Quando faz sentido juntar elementos em grupos sem sobra e sem repetição.
condicoes: As **três** têm que valer. Falhou uma, não é equivalência.
reconhecer: “Mostre que é uma relação de equivalência”, “determine as classes”. Costuma ser escrita com $\sim$.
relacoes: Troque “simétrica” por “antissimétrica” e ela vira uma [ordem](#ordem).
:::

**Um atalho para reconhecer:** toda relação do tipo “têm o **mesmo** alguma coisa” é de equivalência. Mesma cor, mesmo mês de nascimento, mesmo resto na divisão por 3. As três propriedades saem de graça, porque a igualdade as tem.

**Um exemplo provado.** Nos inteiros, $a \sim b$ quando $a - b$ é múltiplo de 3.

- **Reflexiva.** $a - a = 0$, e 0 é múltiplo de 3.
- **Simétrica.** Se $a - b = 3k$, então $b - a = 3(-k)$, que é múltiplo de 3.
- **Transitiva.** Se $a - b = 3k$ e $b - c = 3m$, some as duas: $a - c = 3(k + m)$.

Na transitiva, o truque é quase sempre este: **some** as duas igualdades, e o $b$ do meio desaparece.

## Classes: os grupos {#classes}

::: formula Classe de equivalência {#classe}
$$ [a] = \{x \in A \mid x \sim a\} $$
representa: O grupo de $a$: todos os que dão no mesmo que ele.
letras:
- $[a]$ | a classe de $a$
- $x \sim a$ | $x$ é equivalente a $a$
- $\mid$ | “tais que”
usar: Para listar os grupos. Comece por um elemento, ache todos os dele, e passe para um que ainda não apareceu.
condicoes: $\sim$ tem que ser de equivalência.
reconhecer: “Determine as classes”, “quantas classes”, “descreva o conjunto quociente”, que é o conjunto das classes.
relacoes: $[a] = [b]$ exatamente quando $a \sim b$. A classe pode ter vários nomes: qualquer elemento dela serve.
:::

![Três caixas. A primeira com 0, 3, 6, 9 e −3. A segunda com 1, 4, 7, 10 e −2. A terceira com 2, 5, 8, 11 e −1](eq-classes.svg "Os inteiros em três grupos: resto 0, resto 1 e resto 2 na divisão por 3.")

**As classes formam uma partição:** cada elemento está em uma, e só em uma. Por quê?

- **Ninguém fica de fora.** $a \sim a$, então $a$ está na classe $[a]$.
- **Ninguém está em duas.** Suponha que $c$ esteja em $[a]$ e em $[b]$. Então $a \sim c$ e $c \sim b$, e pela transitiva $a \sim b$. As duas classes eram a mesma.

O caminho contrário também funciona. Dada uma partição, “estar no mesmo grupo” é uma relação de equivalência. Por isso contar relações de equivalência e contar jeitos de separar em grupos é a mesma conta.

## Relação de ordem {#ordem}

::: conceito Ordem parcial {#ordem-parcial}
```texto
reflexiva + antissimétrica + transitiva
```
representa: Uma relação que se comporta como “vem antes de, ou é igual”. Ela organiza, sem dar voltas.
letras:
- `reflexiva` | cada elemento vem “antes ou junto” de si mesmo
- `antissimétrica` | se $a$ vem antes de $b$ e $b$ antes de $a$, são o mesmo
- `transitiva` | antes do que vem antes também é antes
usar: Para pré-requisitos, conjuntos dentro de conjuntos, divisores, versões de um arquivo.
condicoes: As três têm que valer. **Parcial** quer dizer que podem existir pares que não se comparam.
reconhecer: “É uma relação de ordem?”, “ordem parcial”, “conjunto parcialmente ordenado”. O símbolo costuma ser $\le$ ou parecido.
relacoes: Se quaisquer dois elementos se comparam, a ordem é **total**.
:::

| Relação | Onde | Que ordem é |
|---|---|---|
| $a \le b$ | nos números | total: dados dois números, um é menor ou são iguais |
| $A \subseteq B$ | nos subconjuntos de $\{1, 2\}$ | parcial: $\{1\}$ e $\{2\}$ não se comparam |
| $a \mid b$, “$a$ divide $b$” | nos inteiros positivos | parcial: 2 não divide 3, nem 3 divide 2 |

::: cuidado E o sinal de menor?
$a < b$ não é reflexiva, então não entra nesta definição. Ela é uma ordem **estrita**. Toda ordem parcial tem a sua versão estrita: é só tirar os pares $(a, a)$.
:::

## O diagrama de Hasse {#hasse}

Desenhar uma ordem com todas as setas vira um novelo. O **diagrama de Hasse** mostra só o necessário. Do desenho completo, tire tudo o que o leitor consegue deduzir:

1. **Os laços.** Toda ordem é reflexiva, então eles não informam nada.
2. **Os atalhos.** Se há um caminho de $a$ até $b$ passando por outro, apague a linha direta. A transitiva garante que ela existe.
3. **As pontas das setas.** Desenhe o menor **embaixo**. Toda linha se lê de baixo para cima.

O que sobra são as **coberturas**: $a$ se liga a $b$ quando vem antes dele e não há ninguém entre os dois.

![Diagrama dos divisores de 12. Embaixo o 1, ligado a 2 e 3. O 2 se liga a 4 e 6, o 3 se liga a 6. No alto o 12, ligado a 4 e 6](eq-hasse-12.svg "Os divisores de 12, na ordem “divide”. Não há linha do 2 ao 12, porque ela passa pelo 4.")

**Um jeito que não falha:** para cada elemento, liste os que estão acima dele. Ligue-o só aos **mais próximos**, aqueles que não estão acima de nenhum outro da lista. Para o 2, estão acima 4, 6 e 12. O 12 está acima do 4, então sai. Sobram 4 e 6.

No diagrama se leem quatro coisas. As duas primeiras são fáceis de confundir com as outras duas:

| Nome | O que é | Nos divisores de 12 |
|---|---|---|
| minimal | não há ninguém abaixo dele | 1 |
| maximal | não há ninguém acima dele | 12 |
| mínimo | está abaixo de **todos** | 1 |
| máximo | está acima de **todos** | 12 |

Pode haver vários maximais. Máximo, só um, ou nenhum. Se há dois maximais, nenhum dos dois é máximo, porque eles não se comparam.

![Um cubo em pé. Embaixo o vazio, depois a, b e c, depois ab, ac e bc, e no alto abc](eq-hasse-partes.svg "Os subconjuntos de {a, b, c}, na ordem “está contido”. O texto ab é o conjunto {a, b}.")

::: confira
Em uma ordem **total**, como fica o diagrama de Hasse?
resposta:
Uma linha só, um elemento em cima do outro. Como todos se comparam, não há dois na mesma altura.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “prove que é de equivalência” | as três provas, uma por parágrafo, com elementos quaisquer |
| “é de equivalência? Justifique” | procure a falha primeiro. A transitiva é a que mais falha |
| “ache as classes” | [comece por um elemento](#classe) e junte os dele. Repita com quem sobrou |
| “escreva a relação dada pela partição” | todos os pares dentro de cada grupo, com os $(a, a)$ |
| “é ordem parcial ou total?” | [as três propriedades](#ordem-parcial). Depois, procure dois que não se comparam |
| “desenhe o diagrama de Hasse” | [sem laços, sem atalhos, o menor embaixo](#hasse) |
| “maximal”, “máximo” | não há ninguém acima, ou está acima de todos |

## Exemplos resolvidos {#exemplos}

::: exemplo Uma equivalência que não é óbvia
Nos inteiros, $a \sim b$ quando $a^2 - b^2$ é múltiplo de 5. Prove que é de equivalência e ache as classes.
resolucao:
**Reflexiva.** $a^2 - a^2 = 0$, múltiplo de 5.

**Simétrica.** Se $a^2 - b^2 = 5k$, então $b^2 - a^2 = 5(-k)$.

**Transitiva.** Se $a^2 - b^2 = 5k$ e $b^2 - c^2 = 5m$, some: $a^2 - c^2 = 5(k + m)$.

**As classes.** $a^2 - b^2$ é múltiplo de 5 quando $a^2$ e $b^2$ deixam o mesmo resto. Só importa o resto de $a$, e há cinco casos:

| Resto de $a$ | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| Resto de $a^2$ | 0 | 1 | 4 | 4 | 1 |

São **três** classes: a dos múltiplos de 5, a dos números com resto 1 ou 4, e a dos números com resto 2 ou 3.

**Confira:** $7 \sim 3$? $49 - 9 = 40$, múltiplo de 5. Os restos são 2 e 3, na mesma classe.
:::

::: exemplo Quase uma equivalência
Dois horários são “próximos” quando diferem em no máximo 1 hora. É uma relação de equivalência?
resolucao:
1. **Reflexiva: sim.** A diferença de um horário para ele mesmo é 0.
2. **Simétrica: sim.** A distância é a mesma nos dois sentidos.
3. **Transitiva: não.** 13 h é próximo de 14 h, e 14 h é próximo de 15 h. Mas 13 h e 15 h diferem em 2 horas.

**Não é.** “Parecido”, “perto” e “quase igual” nunca são transitivos: de pouquinho em pouquinho se vai longe. Já “têm o mesmo valor arredondado” é, porque é do tipo “o mesmo”.
:::

::: exemplo Da partição para os pares
O conjunto $\{1, 2, 3, 4, 5\}$ foi separado em $\{1, 4\}$ e $\{2, 3, 5\}$. Escreva a relação de equivalência. Quantos pares ela tem?
resolucao:
1. **Do grupo $\{1, 4\}$:** $(1, 1)$, $(1, 4)$, $(4, 1)$, $(4, 4)$. São $2^2 = 4$.
2. **Do grupo $\{2, 3, 5\}$:** $(2, 2)$, $(2, 3)$, $(2, 5)$, $(3, 2)$, $(3, 3)$, $(3, 5)$, $(5, 2)$, $(5, 3)$, $(5, 5)$. São $3^2 = 9$.
3. **Total:** $4 + 9 = 13$ pares.

Um grupo com $k$ elementos dá $k^2$ pares: cada um com cada um, ele próprio incluído. Para conferir uma resposta, some os quadrados.
:::

::: exemplo Um Hasse com dois topos
Em $\{2, 3, 4, 6, 9, 12, 18\}$, use a ordem “$a$ divide $b$”. Desenhe o diagrama e ache minimais, maximais, mínimo e máximo.
resolucao:
**Liste quem está acima de cada um** e fique só com os mais próximos:

| Elemento | Acima dele | Ligar com |
|---|---|---|
| 2 | 4, 6, 12, 18 | 4 e 6 |
| 3 | 6, 9, 12, 18 | 6 e 9 |
| 4 | 12 | 12 |
| 6 | 12, 18 | 12 e 18 |
| 9 | 18 | 18 |

![Embaixo 2 e 3. No meio 4, 6 e 9. No alto 12 e 18. Linhas de 2 a 4 e 6, de 3 a 6 e 9, de 4 a 12, de 6 a 12 e 18, de 9 a 18](eq-hasse-dois.svg "Dois elementos sem ninguém abaixo, e dois sem ninguém acima.")

**Minimais:** 2 e 3. **Maximais:** 12 e 18. **Mínimo e máximo:** não existem. O 2 não divide o 3, e o 12 não divide o 18.

**A ordem é total?** Não: 4 e 9 não se comparam, por exemplo.
:::

::: exemplo Ordenar pares
Nos pares de números naturais, $(a, b) \le (c, d)$ quando $a \le c$ **e** $b \le d$. Prove que é uma ordem parcial. É total?
resolucao:
**Reflexiva.** $a \le a$ e $b \le b$, então $(a, b) \le (a, b)$.

**Antissimétrica.** Suponha $(a, b) \le (c, d)$ e $(c, d) \le (a, b)$. Da primeira coordenada, $a \le c$ e $c \le a$, então $a = c$. Da segunda, $b = d$. Os pares são iguais.

**Transitiva.** Suponha $(a, b) \le (c, d)$ e $(c, d) \le (e, f)$. Então $a \le c \le e$ e $b \le d \le f$. Logo, $(a, b) \le (e, f)$.

**Total? Não.** Compare $(1, 2)$ com $(2, 1)$: na primeira coordenada ganha um, na segunda o outro. É como escolher um celular pelo preço e pela bateria: às vezes nenhum é melhor nos dois.
:::

## Resumo {#resumo}

- Equivalência: reflexiva, **simétrica** e transitiva. Agrupa.
- “Têm o mesmo…” é sempre equivalência. “São parecidos” não é.
- As classes cobrem tudo e não se misturam. Um grupo de $k$ elementos dá $k^2$ pares.
- Ordem parcial: reflexiva, **antissimétrica** e transitiva. Total: quaisquer dois se comparam.
- Hasse: sem laços, sem atalhos, o menor embaixo.
- Maximal: ninguém acima. Máximo: acima de todos.

## Fontes {#fontes}

- Rosen, *Matemática discreta e suas aplicações*, 6. ed., McGraw-Hill, 2009, seções 8.5 (equivalência) e 8.6 (ordens parciais e Hasse). [Sumário da edição em inglês](https://highered.mheducation.com/sites/0072880082/information_center_view0/table_of_contents.html)
- Doerr e Levasseur, *Applied Discrete Structures*, seção [6.3](https://discretemath.org/ads/s-properties-of-relations.html) (propriedades, equivalência e ordem parcial).
- Oscar Levin, *Discrete Mathematics: An Open Introduction*, 4. ed., seção [2.6](https://discrete.openmathbooks.org/dmoi4/sec_gt-relations.html) (relações e grafos).
- Lehman, Leighton e Meyer, *Mathematics for Computer Science*, MIT 6.042J, 2015, seções 9.5 a 9.11 (ordens parciais e equivalência). [Leituras do curso](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/pages/readings/)
