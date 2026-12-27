---
de: Discreta
assunto: Tabela-verdade
resumo: Como descobrir em que casos uma frase composta é verdadeira, e usar isso para provar equivalências e testar argumentos.
conferida: 2026-12-26
---

## Uma promessa {#problema}

Alguém promete: “**se chover, eu te levo de carro**”. Em qual destas situações a promessa foi quebrada?

1. Choveu, e a pessoa te levou.
2. Choveu, e a pessoa não te levou.
3. Não choveu, e a pessoa te levou mesmo assim.
4. Não choveu, e a pessoa não te levou.

Só na segunda. Nas duas últimas não choveu, então a promessa nem foi posta à prova: ninguém pode dizer que ela foi quebrada.

Você acabou de montar uma **tabela-verdade**. Ela lista todas as situações possíveis e diz, em cada uma, se a frase é verdadeira ou falsa. Parece pouco, mas resolve de forma mecânica três perguntas difíceis: esta frase é sempre verdadeira? Estas duas dizem a mesma coisa? Este argumento está certo?

## Proposições e conectivos {#conectivos}

Uma **proposição** é uma frase que ou é verdadeira (V) ou é falsa (F), sem terceira opção. “7 é ímpar” é uma. “Que horas são?” e “feche a porta” não são. Cada proposição simples ganha uma letra: $p$, $q$, $r$.

Os **conectivos** juntam proposições em frases maiores:

| Símbolo | Lê-se | É verdadeira quando |
|---|---|---|
| $\neg p$ | não $p$ | $p$ é falsa |
| $p \land q$ | $p$ e $q$ | as duas são verdadeiras |
| $p \lor q$ | $p$ ou $q$ | pelo menos uma é verdadeira |
| $p \to q$ | se $p$, então $q$ | não acontece $p$ verdadeira com $q$ falsa |
| $p \leftrightarrow q$ | $p$ se, e somente se, $q$ | as duas têm o mesmo valor |

Com duas letras há quatro situações. Esta tabela é a única que vale a pena saber de cor:

| $p$ | $q$ | $p \land q$ | $p \lor q$ | $p \to q$ | $p \leftrightarrow q$ |
|---|---|---|---|---|---|
| V | V | V | V | V | V |
| V | F | F | V | F | F |
| F | V | F | V | V | F |
| F | F | F | F | V | V |

::: cuidado O “ou” da lógica aceita os dois
No dia a dia, “café ou suco” costuma querer dizer um só. Na lógica, $p \lor q$ também é verdadeira quando as duas são. Se o enunciado quer “um ou outro, mas não os dois”, escreva $(p \lor q) \land \neg(p \land q)$.
:::

### O conectivo que mais confunde {#implicacao}

A linha estranha é a terceira: $p$ falsa, $q$ verdadeira, e a implicação é verdadeira. Volte à promessa. Não choveu e a pessoa te levou: ela não quebrou nada. A implicação só fala do que acontece **quando $p$ é verdadeira**.

::: formula Implicação {#formula-implicacao}
$$ p \to q \;\equiv\; \neg p \lor q $$
representa: A promessa “se $p$, então $q$”. Só há um jeito de quebrá-la: $p$ acontecer e $q$ não.
letras:
- $p$ | a **hipótese**, o que vem depois do “se”
- $q$ | a **conclusão**, o que vem depois do “então”
- $\equiv$ | “é equivalente a”: as duas têm a mesma tabela
usar: Em frases com “se”, “sempre que”, “quando”, “basta”.
condicoes: Não fala de causa. “Se 2 é ímpar, então o céu é verde” é verdadeira, só porque a hipótese é falsa.
reconhecer: “$p$ é suficiente para $q$”, “$q$ é necessário para $p$”, “$p$ somente se $q$”: todas são $p \to q$.
relacoes: Equivale à **contrapositiva**, $\neg q \to \neg p$. **Não** equivale à recíproca, $q \to p$. Negada, vira $p \land \neg q$.
:::

A contrapositiva faz sentido na promessa: se a pessoa não te levou, então não choveu. A recíproca não: se ela te levou, pode ter sido por gentileza.

::: confira
Qual é a negação de “se eu estudo, então eu passo”?
resposta:
“Eu estudo **e** não passo.” A negação é a única situação que quebra a promessa. “Se eu estudo, então não passo” é outra promessa, e não a negação desta.
:::

## Montar a tabela de qualquer fórmula {#montar}

::: formula Quantas linhas {#linhas}
$$ \text{linhas} = 2^n $$
representa: O número de situações diferentes que as letras podem formar.
letras:
- $n$ | quantas letras **diferentes** a fórmula tem
usar: Antes de começar, para riscar a tabela no tamanho certo.
condicoes: Letra repetida conta uma vez só.
reconhecer: Em toda questão de tabela-verdade.
relacoes: Cada letra tem 2 valores, e as escolhas se multiplicam. Duas letras dão 4 linhas, três dão 8, quatro dão 16.
:::

1. **Preencha as letras em ordem.** Com três letras: a primeira coluna é VVVVFFFF, a segunda é VVFFVVFF, a terceira é VFVFVFVF. Assim nenhuma situação se repete nem falta.
2. **Abra uma coluna para cada pedaço**, de dentro para fora. Primeiro o que está entre parênteses.
3. **Preencha uma coluna por vez**, de cima a baixo, olhando só para as colunas de que ela depende.
4. **A última coluna é a fórmula inteira.**

Sem parênteses, a ordem é: primeiro $\neg$, depois $\land$ e $\lor$, depois $\to$, e por último $\leftrightarrow$. Entre $\land$ e $\lor$ os livros variam. Na dúvida, ponha os parênteses.

Por exemplo, $(p \lor q) \land \neg p$:

| $p$ | $q$ | $p \lor q$ | $\neg p$ | $(p \lor q) \land \neg p$ |
|---|---|---|---|---|
| V | V | V | F | F |
| V | F | V | F | F |
| F | V | V | V | V |
| F | F | F | V | F |

Ela só é verdadeira na terceira linha, em que $p$ é falsa e $q$ é verdadeira. Guarde isso: vai voltar daqui a pouco.

### Três nomes para a última coluna {#tautologia}

- **Tautologia:** só V. É verdadeira em qualquer situação, como $p \lor \neg p$.
- **Contradição:** só F, como $p \land \neg p$.
- **Contingência:** tem V e F. Depende da situação.

## Equivalência: duas frases, a mesma tabela {#equivalencia}

Duas fórmulas são **equivalentes**, $A \equiv B$, quando as últimas colunas são iguais linha por linha. Aí uma pode trocar a outra em qualquer lugar. É o mesmo que dizer que $A \leftrightarrow B$ é uma tautologia.

::: formula Leis de De Morgan {#de-morgan}
$$
\begin{aligned}
\neg(p \land q) &\equiv \neg p \lor \neg q \\
\neg(p \lor q) &\equiv \neg p \land \neg q
\end{aligned}
$$
representa: Como negar um “e” e um “ou”. O “não” entra nos parênteses, e o conectivo troca.
letras:
- $p$, $q$ | duas proposições quaisquer, simples ou compostas
usar: Para negar frases e para simplificar condições de programa.
condicoes: O “não” passa para **cada** parte, e o conectivo muda sempre.
reconhecer: “Não é verdade que… e…”, “a negação de… é”.
relacoes: Com a dupla negação, $\neg\neg p \equiv p$, e a [implicação](#formula-implicacao), dá para negar qualquer fórmula.
:::

Faz sentido em português. “Não é verdade que comprei pão **e** leite” quer dizer que faltou um **ou** o outro, e não que faltaram os dois.

Para mostrar que duas fórmulas **não** são equivalentes, uma linha diferente basta. Escreva os valores dessa linha na resposta: é o **contraexemplo**.

## Consequência lógica: o argumento vale? {#consequencia}

Um argumento tem **premissas**, que você aceita, e uma **conclusão**, que diz seguir delas. Ele é **válido** quando é impossível as premissas serem todas verdadeiras e a conclusão ser falsa.

::: formula Consequência lógica {#formula-consequencia}
$$ A_1,\; A_2,\; \ldots \;\models\; B $$
representa: Em toda situação em que as premissas são todas verdadeiras, a conclusão também é.
letras:
- $A_1$, $A_2$ | as premissas
- $B$ | a conclusão
- $\models$ | lê-se “tem como consequência lógica”
usar: Quando pedem para mostrar por tabela, ou por consequência lógica, que um argumento é válido.
condicoes: Só importam as linhas em que **todas** as premissas são V. Nas outras, a conclusão pode ser qualquer coisa.
reconhecer: “Logo”, “portanto”, “podemos concluir que”.
relacoes: É o mesmo que $(A_1 \land A_2 \land \ldots) \to B$ ser tautologia. O sinal $\vdash$ é outra coisa: uma prova passo a passo, com regras.
:::

O roteiro:

1. **Dê uma letra a cada frase simples.** Escreva a legenda.
2. **Traduza** cada premissa e a conclusão.
3. **Monte a tabela**, com uma coluna para cada premissa e uma para a conclusão.
4. **Marque as linhas críticas**, em que todas as premissas são V.
5. **Olhe a conclusão nelas.** Se for V em todas, o argumento é válido. Se for F em uma só, não é, e essa linha é o contraexemplo.

Lembra da tabela de $(p \lor q) \land \neg p$? Ela junta duas premissas, $p \lor q$ e $\neg p$. A única linha crítica tem $q$ verdadeira. Logo, $p \lor q, \neg p \models q$. É como você pensa ao procurar a chave: está na mesa ou na mochila, não está na mesa, então está na mochila.

Cinco formas aparecem o tempo todo. Duas parecem certas e não são:

| Premissas | Conclusão | Vale? |
|---|---|---|
| $p \to q$ e $p$ | $q$ | sim, *modus ponens* |
| $p \to q$ e $\neg q$ | $\neg p$ | sim, *modus tollens* |
| $p \lor q$ e $\neg p$ | $q$ | sim, silogismo disjuntivo |
| $p \to q$ e $q$ | $p$ | **não**: a conclusão tinha outra causa possível |
| $p \to q$ e $\neg p$ | $\neg q$ | **não**: $q$ pode acontecer assim mesmo |

::: cuidado Válido não quer dizer verdadeiro
“Todo peixe voa. A sardinha é um peixe. Logo, a sardinha voa.” O argumento é **válido**: se as premissas fossem verdadeiras, a conclusão seria. O problema está em uma premissa, e não no raciocínio. A tabela julga a forma, e não o assunto.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado pede | O que fazer |
|---|---|
| “construa a tabela” | [uma coluna por pedaço](#montar) |
| “é tautologia?” | veja se a última coluna é toda V |
| “verifique a equivalência” | as duas fórmulas na mesma tabela, e compare |
| “use consequência lógica” | [linhas críticas](#consequencia) |
| “o argumento é válido?” | traduza, e procure um contraexemplo |
| “use inferência”, ou o sinal $\vdash$ | não é tabela: é prova passo a passo, com regras |
| a negação de uma frase | [De Morgan](#de-morgan), ou $p \land \neg q$ na implicação |

## Exemplos resolvidos {#exemplos}

::: exemplo Uma equivalência com três letras
Verifique por tabela que $p \to (q \land r) \equiv (p \to q) \land (p \to r)$.
resolucao:
1. **Tamanho.** Três letras, 8 linhas.
2. **Pedaços.** Do lado esquerdo, $q \land r$ e depois a implicação. Do direito, as duas implicações e depois o “e”. Chame de $A$ o lado esquerdo e de $B$ o direito.
3. **A tabela:**

   | $p$ | $q$ | $r$ | $q \land r$ | $A$ | $p \to q$ | $p \to r$ | $B$ |
   |---|---|---|---|---|---|---|---|
   | V | V | V | V | V | V | V | V |
   | V | V | F | F | F | V | F | F |
   | V | F | V | F | F | F | V | F |
   | V | F | F | F | F | F | F | F |
   | F | V | V | V | V | V | V | V |
   | F | V | F | F | V | V | V | V |
   | F | F | V | F | V | V | V | V |
   | F | F | F | F | V | V | V | V |

4. **Compare.** As colunas $A$ e $B$ são iguais nas 8 linhas. As fórmulas são equivalentes.

Em português: prometer “se chover, levo você e o seu irmão” é o mesmo que fazer duas promessas separadas.
:::

::: exemplo Um argumento com três premissas
“Se eu treino, fico com fome. Se fico com fome, janto cedo. Não jantei cedo. Logo, não treinei.” É válido?
resolucao:
1. **Legenda.** $p$: eu treino. $q$: fico com fome. $r$: janto cedo.
2. **Tradução.** Premissas: $p \to q$, $q \to r$ e $\neg r$. Conclusão: $\neg p$.
3. **A tabela:**

   | $p$ | $q$ | $r$ | $p \to q$ | $q \to r$ | $\neg r$ | $\neg p$ |
   |---|---|---|---|---|---|---|
   | V | V | V | V | V | F | F |
   | V | V | F | V | F | V | F |
   | V | F | V | F | V | F | F |
   | V | F | F | F | V | V | F |
   | F | V | V | V | V | F | V |
   | F | V | F | V | F | V | V |
   | F | F | V | V | V | F | V |
   | F | F | F | V | V | V | V |

4. **Linhas críticas.** Só na última as três premissas são V.
5. **A conclusão nela** é V. O argumento é **válido**.

Dá para conferir sem tabela: se $r$ é falsa, $q$ tem que ser falsa, e aí $p$ também. É o *modus tollens* duas vezes.
:::

::: exemplo Um argumento que engana
“Se o arquivo é grande, o envio demora. O envio demorou. Logo, o arquivo é grande.” É válido?
resolucao:
1. **Legenda.** $p$: o arquivo é grande. $q$: o envio demora.
2. **Tradução.** Premissas: $p \to q$ e $q$. Conclusão: $p$.
3. **A tabela:**

   | $p$ | $q$ | $p \to q$ |
   |---|---|---|
   | V | V | V |
   | V | F | F |
   | F | V | V |
   | F | F | V |

4. **Linhas críticas.** Premissas verdadeiras na primeira e na terceira linha.
5. **A conclusão nelas.** Na primeira, $p$ é V. Na terceira, $p$ é **F**. O argumento **não é válido**.

O contraexemplo, em português: o arquivo é pequeno, e o envio demorou porque a internet estava lenta. As duas premissas continuam verdadeiras.
:::

::: exemplo Sempre verdadeira?
A fórmula $(p \land (p \to q)) \to q$ é uma tautologia?
resolucao:
1. **De dentro para fora:** $p \to q$, depois o “e” com $p$, depois a implicação final. Chame de $A$ a fórmula $p \land (p \to q)$.

   | $p$ | $q$ | $p \to q$ | $A$ | $A \to q$ |
   |---|---|---|---|---|
   | V | V | V | V | V |
   | V | F | F | F | V |
   | F | V | V | F | V |
   | F | F | V | F | V |

2. **A última coluna é toda V.** É tautologia.

Ela é o *modus ponens* escrito como uma fórmula só. Isso liga as duas ideias da aula: um argumento é válido exatamente quando “as premissas implicam a conclusão” é uma tautologia.
:::

## Resumo {#resumo}

- $p \to q$ só é falsa com $p$ verdadeira e $q$ falsa.
- São $2^n$ linhas. Uma coluna para cada pedaço, de dentro para fora.
- Só V: tautologia. Só F: contradição.
- Equivalentes: a mesma coluna. Uma linha diferente derruba.
- Negar: o “e” vira “ou”, o “ou” vira “e”, e $p \to q$ vira $p \land \neg q$.
- Argumento válido: em toda linha com as premissas V, a conclusão é V.

## Fontes {#fontes}

- Gersting, *Fundamentos matemáticos para a ciência da computação*, LTC, 2004, capítulo 1, “Lógica formal”. É o livro básico da ementa.
- Rosen, *Matemática discreta e suas aplicações*, 6. ed., McGraw-Hill, 2009, seções 1.1 (lógica proposicional), 1.2 (equivalências) e 1.5 (regras de inferência). [Sumário da edição em inglês](https://highered.mheducation.com/sites/0072880082/information_center_view0/table_of_contents.html)
- Oscar Levin, *Discrete Mathematics: An Open Introduction*, 4. ed., seções [1.1](https://discrete.openmathbooks.org/dmoi4/sec_logic-statements.html), [1.2](https://discrete.openmathbooks.org/dmoi4/sec_logic-implications.html) e [1.3](https://discrete.openmathbooks.org/dmoi4/sec_logic-rules.html). Livro aberto, com exercícios que corrigem na hora.
- Lehman, Leighton e Meyer, *Mathematics for Computer Science*, MIT 6.042J, 2015, capítulo 3: seção 3.3 (equivalência e validade). [PDF](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_session4.pdf)
- *Stanford Encyclopedia of Philosophy*, verbete [Propositional Logic](https://plato.stanford.edu/entries/logic-propositional/). Para ir além.
