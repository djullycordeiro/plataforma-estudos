---
de: Discreta
assunto: Conjuntos
resumo: As operações, como provar que dois conjuntos são iguais e como contar sem repetir ninguém.
conferida: 2026-12-26
---

## Duas listas de convidados {#problema}

Uma festa tem 30 convidados do trabalho e 25 da faculdade. Quantos pratos pôr na mesa? Se ninguém estiver nas duas listas, 55. Mas se 8 pessoas estão nas duas, elas foram contadas em dobro, e são **47**.

Um **conjunto** é uma coleção em que não importa a ordem e ninguém aparece duas vezes. Com essa ideia simples dá para contar sem errar, traduzir filtros de um sistema e provar igualdades. É também a língua em que o resto da matéria é escrito: relações, funções e grafos são conjuntos.

## Pertencer e estar contido {#pertencer}

| Símbolo | Lê-se | Exemplo |
|---|---|---|
| $x \in A$ | $x$ é um dos elementos de $A$ | $2 \in \{1, 2, 3\}$ |
| $A \subseteq B$ | todo elemento de $A$ está em $B$ | $\{1, 2\} \subseteq \{1, 2, 3\}$ |
| $\emptyset$ | o conjunto vazio, sem elementos | os meses com 40 dias |
| $n(A)$ | quantos elementos $A$ tem | $n(\{1, 2, 3\}) = 3$ |

Os livros também escrevem $|A|$ para a quantidade de elementos.

::: cuidado As chaves contam
$1 \in \{1, 2\}$ e $\{1\} \subseteq \{1, 2\}$ estão certos. Já $\{1\} \in \{1, 2\}$ está **errado**: os elementos são os números 1 e 2, e não o conjunto que tem o 1. Um conjunto pode ser elemento de outro, como em $\{\{1\}, 2\}$, e aí $\{1\}$ pertence a ele. Pense em caixas: uma caixa com um lápis não é um lápis.
:::

**O vazio está contido em todos os conjuntos.** Para $\emptyset \subseteq A$ ser falso, teria que existir um elemento do vazio fora de $A$. Não existe nenhum.

::: formula Conjunto das partes {#partes}
$$ n(\text{Partes}(A)) = 2^{n(A)} $$
representa: O conjunto das partes tem **todos** os subconjuntos de $A$, do vazio até o próprio $A$. A fórmula diz quantos são.
letras:
- $A$ | um conjunto qualquer
- $\text{Partes}(A)$ | o conjunto das partes de $A$. Nos livros, é um P enfeitado
- $n(\ldots)$ | quantos elementos
usar: Para listar subconjuntos sem esquecer nenhum: conte primeiro.
condicoes: $A$ finito.
reconhecer: “Todos os subconjuntos”, “conjunto das partes”, “de quantas formas escolher alguns, nenhum ou todos”.
relacoes: Cada elemento tem duas opções, entrar ou não. São $2 \cdot 2 \cdot 2 \ldots$, como nas [linhas da tabela-verdade](discreta/tabela-verdade#linhas).
:::

Para $A = \{a, b\}$, são $2^2 = 4$ partes: $\emptyset$, $\{a\}$, $\{b\}$ e $\{a, b\}$.

## As operações {#operacoes}

![Quatro quadros com círculos. Na união, os dois círculos estão pintados. Na interseção, só o meio. Na diferença, só a parte de A fora de B. No complementar, tudo fora do círculo A](venn.svg "A parte pintada é o resultado de cada operação.")

| Operação | Quem está nela | Palavras do enunciado |
|---|---|---|
| $A \cup B$ | quem está em $A$ **ou** em $B$ | “ou”, “pelo menos um” |
| $A \cap B$ | quem está em $A$ **e** em $B$ | “e”, “ao mesmo tempo”, “também” |
| $A - B$ | quem está em $A$, mas **não** em $B$ | “mas não”, “exceto” |
| $\overline{A}$ | quem está no universo e **não** em $A$ | “não é”, “fora de” |

O **universo** é o conjunto de tudo de que se está falando. Sem ele, o complementar não faz sentido.

Uma troca que resolve metade das provas: $A - B = A \cap \overline{B}$. Estar em $A$ e não em $B$ é estar em $A$ **e** fora de $B$.

Há ainda o **produto cartesiano** $A \times B$, o conjunto dos pares $(a, b)$ com o primeiro em $A$ e o segundo em $B$. Aqui a ordem importa. São $n(A) \cdot n(B)$ pares, e é com eles que se fazem as [relações](discreta/relacoes).

## As leis {#leis}

São as mesmas da [lógica](discreta/demonstracao#leis), porque $\cup$ é um “ou”, $\cap$ é um “e” e o complementar é um “não”:

| Lei | Fórmula |
|---|---|
| De Morgan | $\overline{A \cup B} = \overline{A} \cap \overline{B}$ |
| De Morgan | $\overline{A \cap B} = \overline{A} \cup \overline{B}$ |
| absorção | $A \cup (A \cap B) = A$ |
| complemento | $A \cap \overline{A} = \emptyset$ |

E a **distributiva**, que aqui vale para os dois sinais:

$$
\begin{aligned}
A \cap (B \cup C) &= (A \cap B) \cup (A \cap C) \\
A \cup (B \cap C) &= (A \cup B) \cap (A \cup C)
\end{aligned}
$$

## Provar {#provar}

**Para provar que $A \subseteq B$**, use sempre a mesma abertura: “Seja $x$ um elemento **qualquer** de $A$”. Use o que você sabe até chegar em “logo, $x \in B$”. Como $x$ era qualquer um, vale para todos.

::: formula Igualdade de conjuntos {#igualdade}
$$ A = B \iff A \subseteq B \;\text{ e }\; B \subseteq A $$
representa: Dois conjuntos são iguais quando cada um está dentro do outro. A prova tem duas partes, a ida e a volta.
letras:
- $A$ e $B$ | os conjuntos que você quer mostrar que são iguais
- $\iff$ | “se, e somente se”
usar: Para provar qualquer igualdade entre conjuntos.
condicoes: As duas partes são obrigatórias. Uma só prova que um está contido no outro.
reconhecer: “Prove que $A \cap (B \cup C) = \ldots$”, “mostre que são iguais”.
relacoes: Quando cada passo vale nos dois sentidos, ida e volta cabem em uma sequência só de “se, e somente se”.
:::

Veja a lei de De Morgan provada com uma sequência só. Cada linha diz o mesmo que a anterior:

| Dizer que | É o mesmo que |
|---|---|
| $x \in \overline{A \cup B}$ | $x \notin A \cup B$ |
| $x \notin A \cup B$ | não é verdade que $x \in A$ ou $x \in B$ |
| não ($x \in A$ ou $x \in B$) | $x \notin A$ **e** $x \notin B$ |
| $x \notin A$ e $x \notin B$ | $x \in \overline{A} \cap \overline{B}$ |

O passo do meio é o De Morgan da lógica. Por isso as leis são as mesmas.

**Para mostrar que é falso**, um contraexemplo com conjuntos bem pequenos basta.

::: cuidado O desenho ajuda, mas não prova
O diagrama de Venn mostra o que esperar e onde procurar um contraexemplo. Se a questão diz “prove”, escreva o argumento com o $x$, ou use as leis.
:::

## Contar {#contar}

::: formula Inclusão e exclusão {#inclusao}
$$
\begin{aligned}
n(A \cup B) = \;& n(A) + n(B) \\
& - n(A \cap B)
\end{aligned}
$$
representa: Quantas pessoas há ao todo em dois grupos que podem ter gente em comum.
letras:
- $n(A \cup B)$ | quem está em pelo menos um dos dois
- $n(A)$ e $n(B)$ | o tamanho de cada grupo, com quem está nos dois incluído
- $n(A \cap B)$ | quem está nos dois
usar: Quando os números do enunciado se sobrepõem. Isole a parte que falta.
condicoes: “189 têm conta” inclui quem tem outras coisas. Só exclui os outros quando o texto diz “**só**” ou “**apenas**”.
reconhecer: “Ao todo”, “pelo menos um”, “tanto um quanto o outro”.
relacoes: Quem não está em nenhum é o total menos $n(A \cup B)$.
:::

Com três grupos, some os três, tire os pares e **devolva** o trio:

$$
\begin{aligned}
& n(A \cup B \cup C) \\
&= n(A) + n(B) + n(C) \\
&\quad - n(A \cap B) - n(A \cap C) \\
&\quad - n(B \cap C) + n(A \cap B \cap C)
\end{aligned}
$$

Por que devolver? Quem está nos três foi somado 3 vezes e tirado 3 vezes. Sobrou zero, e ele precisa ser contado uma vez.

Se a questão pergunta “quantos **só** isto”, a fórmula não basta. Desenhe os três círculos e preencha **do centro para fora**: primeiro os três juntos, depois os pares, descontando o centro, e por último cada um sozinho.

![Três círculos com 5 no centro, 10, 8 e 12 nas partes de dois, e 30, 20 e 15 nas partes de um só](venn-tres.svg "As contas deste desenho estão no exemplo da pesquisa.")

::: confira
Em uma sala, 18 pessoas falam inglês, 11 falam espanhol e 6 falam os dois. Quantas falam só inglês? Quantas falam pelo menos um?
resposta:
Só inglês: $18 - 6 = 12$. Pelo menos um: $18 + 11 - 6 = 23$.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “descreva com operadores” | troque as palavras pela [tabela](#operacoes) |
| “prove que $A \subseteq B$” | “seja $x$ qualquer em $A$” |
| “prove que são iguais” | [ida e volta](#igualdade), ou as [leis](#leis) |
| “é verdadeiro ou falso?” | teste com conjuntos de um elemento antes de tentar provar |
| “quantos ao todo”, “quantos nos dois” | [inclusão e exclusão](#inclusao) |
| “quantos só…” | desenhe e preencha do centro para fora |
| “não é possível ter os dois” | essa interseção é vazia, e vale 0 na conta |
| “desenhe o diagrama de Venn” | “todo A é B” é um círculo dentro do outro. “Algum” é um $x$ na parte comum |

## Exemplos resolvidos {#exemplos}

::: exemplo Filtros de um aplicativo
O universo são todos os usuários. $P$ são os que pagam, $A$ os que usam Android e $B$ os que moram no Brasil. Escreva: (a) quem paga e não mora no Brasil; (b) quem não paga nem usa Android; (c) quem usa Android ou paga, mas não as duas coisas. E diga em português o que é $(A \cap B) - P$.
resolucao:
**(a)** $P - B$, ou $P \cap \overline{B}$.

**(b)** “Nem um, nem outro” é ficar fora da união: $\overline{P \cup A}$. Por De Morgan, é o mesmo que $\overline{P} \cap \overline{A}$.

**(c)** Junte tudo e tire o meio: $(A \cup P) - (A \cap P)$. Essa operação tem nome, **diferença simétrica**.

**Em português,** $(A \cap B) - P$ são os usuários de Android que moram no Brasil e não pagam.
:::

::: exemplo Uma igualdade com três conjuntos
Prove que $A - (B \cup C) = (A - B) \cap (A - C)$.
resolucao:
**Com um elemento qualquer.** Cada linha equivale à seguinte:

1. $x \in A - (B \cup C)$
2. $x \in A$ e $x \notin B \cup C$, pela definição de diferença
3. $x \in A$ e ($x \notin B$ e $x \notin C$), por De Morgan
4. ($x \in A$ e $x \notin B$) e ($x \in A$ e $x \notin C$), repetindo o $x \in A$, o que não muda nada
5. $x \in A - B$ e $x \in A - C$
6. $x \in (A - B) \cap (A - C)$

Como os passos valem nos dois sentidos, os conjuntos são iguais.

**Com as leis,** a prova fica mais curta: $A \cap \overline{B \cup C} = A \cap \overline{B} \cap \overline{C}$, e o lado direito, $(A \cap \overline{B}) \cap (A \cap \overline{C})$, é a mesma coisa.
:::

::: exemplo Os parênteses podem mudar de lugar?
É verdade que $A - (B - C) = (A - B) - C$, para quaisquer conjuntos?
resolucao:
1. **Teste pequeno.** Tome $A = \{1\}$, $B = \emptyset$ e $C = \{1\}$.
2. **Lado esquerdo.** $B - C = \emptyset$, e $A - \emptyset = \{1\}$.
3. **Lado direito.** $A - B = \{1\}$, e $\{1\} - C = \emptyset$.
4. **São diferentes.** A afirmação é **falsa**.

Com números acontece o mesmo: $5 - (3 - 1)$ não é $(5 - 3) - 1$. Para escolher um bom teste, veja no desenho em que região os dois lados discordam, e ponha um elemento só ali.
:::

::: exemplo A pesquisa com três programas
Das 120 pessoas ouvidas, 53 foram ao cinema no mês, 47 ao teatro e 40 a um show. Foram ao cinema e ao teatro 15, ao cinema e ao show 13, ao teatro e ao show 17. Cinco foram aos três. Quantas não foram a nada? Quantas foram a exatamente um?
resolucao:
**Quantas foram a algum:** some os grupos, $53 + 47 + 40 = 140$. Tire os pares, $15 + 13 + 17 = 45$. Devolva o trio, 5. Dá $140 - 45 + 5 = 100$. Então $120 - 100 = 20$ não foram a nada.

**Exatamente um** pede o desenho, do centro para fora:

1. **Nos três:** 5.
2. **Só em dois:** cinema e teatro, $15 - 5 = 10$. Cinema e show, $13 - 5 = 8$. Teatro e show, $17 - 5 = 12$.
3. **Só cinema:** $53 - 10 - 8 - 5 = 30$. **Só teatro:** $47 - 10 - 12 - 5 = 20$. **Só show:** $40 - 8 - 12 - 5 = 15$.
4. **Exatamente um:** $30 + 20 + 15 = 65$.

**Confira:** $65 + (10 + 8 + 12) + 5 = 100$, igual à primeira conta.
:::

::: exemplo Aulas no mesmo horário
Uma academia tem 150 alunos, e todos fazem musculação ou alguma aula. São 110 na musculação, 60 na dança e 45 na luta. Dança e luta são no mesmo horário, então ninguém faz as duas. Há 40 em musculação e dança. Quantos fazem **só** luta?
resolucao:
1. **Os zeros escondidos.** $n(D \cap L) = 0$. E, se ninguém faz dança e luta, também ninguém faz as três.
2. **Chame de $x$** os que fazem musculação e luta, e monte a conta: $110 + 60 + 45 - 40 - x = 150$.
3. **Resolva:** $175 - x = 150$, então $x = 25$.
4. **Só luta:** $45 - 25 = 20$.

**Confira** pelas partes: só musculação é $110 - 40 - 25 = 45$, só dança é $60 - 40 = 20$. Somando, $45 + 20 + 20 + 40 + 25 = 150$.
:::

::: exemplo Caixas dentro de caixas
Seja $S = \{a, \{b\}\}$. Liste as partes de $S$ e diga se é verdade: (i) $b \in S$; (ii) $\{b\} \in S$; (iii) $\{b\} \subseteq S$; (iv) $\{\{b\}\} \subseteq S$.
resolucao:
**Quantas partes?** $S$ tem **dois** elementos: o $a$ e a caixa $\{b\}$. São $2^2 = 4$:

$$ \emptyset, \quad \{a\}, \quad \{\{b\}\}, \quad \{a, \{b\}\} $$

**(i) Falso.** O $b$ solto não está lá, só dentro da caixa.

**(ii) Verdadeiro.** A caixa é um dos elementos.

**(iii) Falso.** Para estar contido, o elemento de $\{b\}$, que é o $b$, teria que estar em $S$.

**(iv) Verdadeiro.** O único elemento de $\{\{b\}\}$ é a caixa $\{b\}$, e ela está em $S$.
:::

## Resumo {#resumo}

- $\in$ liga um elemento a um conjunto. $\subseteq$ liga dois conjuntos.
- União é “ou”, interseção é “e”, complementar é “não”. $A - B = A \cap \overline{B}$.
- Provar $\subseteq$: “seja $x$ qualquer em $A$”. Provar $=$: ida e volta.
- Falso? Um contraexemplo pequeno.
- $n(A \cup B) = n(A) + n(B) - n(A \cap B)$. Com três, devolva o trio.
- “Só” pede desenho, do centro para fora.
- $A$ com $n$ elementos tem $2^n$ subconjuntos.

## Fontes {#fontes}

- Rosen, *Matemática discreta e suas aplicações*, 6. ed., McGraw-Hill, 2009, seções 2.1 (conjuntos), 2.2 (operações) e 7.5 (inclusão e exclusão). [Sumário da edição em inglês](https://highered.mheducation.com/sites/0072880082/information_center_view0/table_of_contents.html)
- Oscar Levin, *Discrete Mathematics: An Open Introduction*, 4. ed., seções [5.1](https://discrete.openmathbooks.org/dmoi4/sec_structures-sets.html) (conjuntos), [1.5](https://discrete.openmathbooks.org/dmoi4/sec_logic-structures.html) (provas com conjuntos) e [3.3](https://discrete.openmathbooks.org/dmoi4/sec_counting-non-disjoint.html) (contar com sobreposição).
- Doerr e Levasseur, *Applied Discrete Structures*, seções [1.2](https://discretemath.org/ads/s-basic_Set_Operations.html) (operações), [4.1](https://discretemath.org/ads/s-proof-methods-sets.html) (como provar) e [4.2](https://discretemath.org/ads/s-laws-of-set-theory.html) (leis).
- Lehman, Leighton e Meyer, *Mathematics for Computer Science*, MIT 6.042J, 2015, seções 4.1 e 4.2. [Leituras do curso](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/pages/readings/)
