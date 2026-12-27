---
de: Discreta
assunto: Demonstração formal
resumo: Como sair das premissas e chegar à conclusão, uma linha de cada vez, com a regra que autoriza cada passo.
conferida: 2026-12-26
---

## Quem comeu o bolo? {#problema}

O bolo sumiu da mesa. Você sabe três coisas:

1. Foi o cachorro ou foi o gato.
2. Se foi o cachorro, há migalhas no chão.
3. Não há migalhas no chão.

Você responde “foi o gato” sem pensar. Agora explique para alguém que duvida de tudo, um passo de cada vez:

- Se tivesse sido o cachorro, haveria migalhas. Não há. Então **não foi o cachorro**.
- Foi um dos dois, e não foi o cachorro. Então **foi o gato**.

Isso é uma **demonstração formal**. Cada passo usa só o que já está garantido e uma regra que ninguém discute. Nesta aula você aprende o nome das regras e, o mais difícil, como encontrar o caminho quando ele não é óbvio.

## Prova ou tabela? {#prova}

A [tabela-verdade](discreta/tabela-verdade#consequencia) também resolveria o caso do bolo, com 8 linhas. Mas com 6 letras seriam 64, e com “todo” e “algum” ela nem existe. A prova resolve em poucas linhas.

Ela é uma lista numerada. Cada linha é uma premissa, ou segue de linhas anteriores por **uma** regra, com o nome dela ao lado. Com $c$ para “foi o cachorro”, $g$ para “foi o gato” e $m$ para “há migalhas”:

| Linha | Frase | Por quê |
|---|---|---|
| 1 | $c \lor g$ | premissa |
| 2 | $c \to m$ | premissa |
| 3 | $\neg m$ | premissa |
| 4 | $\neg c$ | *modus tollens* em 2 e 3 |
| 5 | $g$ | silogismo disjuntivo em 1 e 4 |

Isso se resume assim: $c \lor g,\; c \to m,\; \neg m \vdash g$. O sinal $\vdash$ quer dizer que, das frases da esquerda, dá para **provar** a da direita.

## As regras {#regras}

| Regra | Se você tem | Pode escrever |
|---|---|---|
| *modus ponens* | $p \to q$ e $p$ | $q$ |
| *modus tollens* | $p \to q$ e $\neg q$ | $\neg p$ |
| silogismo hipotético | $p \to q$ e $q \to r$ | $p \to r$ |
| silogismo disjuntivo | $p \lor q$ e $\neg p$ | $q$ |
| conjunção | $p$ e $q$ | $p \land q$ |
| simplificação | $p \land q$ | $p$, ou então $q$ |
| adição | $p$ | $p \lor q$, com qualquer $q$ |

As letras são **moldes**. No lugar de $p$ cabe uma frase inteira: de $(a \land b) \to c$ e de $a \land b$, o *modus ponens* dá $c$.

A adição parece inútil, mas salva quando uma premissa exige um “ou” e você só tem um dos lados.

::: cuidado Duas que parecem regras e não são
De $p \to q$ e $q$ **não** sai $p$. De $p \to q$ e $\neg p$ **não** sai $\neg q$. “Se está sem bateria, o celular não liga. Ele não liga.” Isso não prova que falta bateria: ele pode ter quebrado.
:::

## Trocar uma frase por outra igual {#leis}

Além das regras, você pode trocar uma frase por uma equivalente:

| Lei | Esta frase | É igual a esta |
|---|---|---|
| dupla negação | $\neg\neg p$ | $p$ |
| implicação | $p \to q$ | $\neg p \lor q$ |
| contrapositiva | $p \to q$ | $\neg q \to \neg p$ |
| De Morgan | $\neg(p \land q)$ | $\neg p \lor \neg q$ |
| De Morgan | $\neg(p \lor q)$ | $\neg p \land \neg q$ |
| absorção | $p \lor (p \land q)$ | $p$ |
| terceiro excluído | $p \lor \neg p$ | sempre verdadeira |

E a **distributiva**, que aqui vale para os dois sinais:

$$
\begin{aligned}
p \land (q \lor r) &\equiv (p \land q) \lor (p \land r) \\
p \lor (q \land r) &\equiv (p \lor q) \land (p \lor r)
\end{aligned}
$$

A ordem e os parênteses podem mudar à vontade quando **todos** os sinais são “e”, ou todos são “ou”.

Há uma diferença importante. Uma **lei** vale nos dois sentidos, e pode ser usada em um pedaço da frase. Uma **regra** vale em um sentido só, e na linha **inteira**. De $(p \land q) \to r$ não dá para simplificar o começo e tirar $p \to r$.

## Supor para provar {#supor}

Às vezes as premissas não se encaixam sozinhas. Aí você **supõe** algo a mais, vê aonde isso leva e, no fim, presta contas da suposição. Há três usos.

**Provar um “se p, então q”.** Suponha $p$ e chegue em $q$. Pronto: $p \to q$ está provado. Você não disse que $p$ é verdade, só que $q$ viria junto.

**Provar por absurdo.** Suponha o contrário do que quer e chegue a uma contradição:

::: formula Redução ao absurdo {#absurdo}
$$ \neg p \to (q \land \neg q) \;\vdash\; p $$
representa: Se negar $p$ leva a algo impossível, então $p$ é verdade.
letras:
- $p$ | o que você quer provar
- $\neg p$ | a suposição, que é jogada fora no fim
- $q \land \neg q$ | uma contradição: uma frase e a negação dela
usar: Quando a conclusão é uma negação, ou quando não há por onde começar.
condicoes: A contradição pode ser com uma premissa. As outras linhas têm que estar garantidas, para a culpa ser só da suposição.
reconhecer: “Por redução ao absurdo”, “por contradição”, “mostre que não existe”.
relacoes: Para provar $\neg p$, suponha $p$. O *modus tollens* é um absurdo de duas linhas.
:::

**Provar por casos.** Quando há um “ou”, suponha um lado de cada vez:

::: formula Prova por casos {#casos}
$$ p \lor q, \;\; p \to r, \;\; q \to r \;\vdash\; r $$
representa: Se há duas possibilidades e as duas levam ao mesmo lugar, você chega lá de qualquer jeito.
letras:
- $p$ e $q$ | as possibilidades
- $r$ | o que você quer provar
usar: Quando há um “ou” e nenhuma pista de qual lado é o verdadeiro.
condicoes: Os casos precisam cobrir todas as possibilidades, e $r$ tem que sair em **cada um**.
reconhecer: Uma premissa com “ou”, sem a negação de nenhum dos lados por perto.
relacoes: Sem “ou” nas premissas, crie um: $p \lor \neg p$ vale sempre, pelo terceiro excluído. Outro nome desta regra é eliminação do “ou”.
:::

## Como achar o caminho {#estrategia}

Não comece pelas premissas. Olhe para a **conclusão** e pergunte de que jeito ela poderia aparecer:

| Quero provar | Tente |
|---|---|
| $p \land q$ | provar um, provar o outro e juntar |
| $p \lor q$ | provar um dos lados, ou supor $\neg p$ e chegar em $q$ |
| $p \to q$ | supor $p$ e chegar em $q$ |
| $\neg p$ | *modus tollens*, ou supor $p$ e achar um absurdo |
| uma letra só | achar a premissa em que ela está presa e ver o que falta para soltá-la |

Depois olhe para o que você tem:

| Tenho | Faça |
|---|---|
| $p \land q$ | separe logo |
| $p \to q$ | procure $p$, ou então $\neg q$ |
| $p \lor q$ | procure a negação de um lado. Sem ela, faça casos |
| $\neg(\ldots)$ | abra com De Morgan |

Ande nos dois sentidos até se encontrarem. Só então passe a limpo, na ordem das premissas para a conclusão.

## Com “todo” e “algum” {#quantificadores}

São quatro regras para tirar e pôr os [quantificadores](discreta/traduzir#quantificadores):

| Regra | Se você tem | Pode escrever |
|---|---|---|
| instanciação universal | $\forall x\, P(x)$ | $P(c)$, com qualquer $c$ |
| instanciação existencial | $\exists x\, P(x)$ | $P(c)$, com um nome **novo** |
| generalização existencial | $P(c)$ | $\exists x\, P(x)$ |
| generalização universal | $P(c)$, com $c$ **qualquer** | $\forall x\, P(x)$ |

O plano é sempre o mesmo: **tire** os quantificadores, use as regras de antes, e **ponha** de volta.

“Todo pinguim é uma ave. Toda ave tem penas. Há um pinguim na praia. Logo, algo na praia tem penas.”

| Linha | Frase | Por quê |
|---|---|---|
| 1 | $\forall x\,(P(x) \to A(x))$ | premissa |
| 2 | $\forall x\,(A(x) \to T(x))$ | premissa |
| 3 | $\exists x\,(P(x) \land R(x))$ | premissa |
| 4 | $P(c) \land R(c)$ | inst. existencial em 3 |
| 5 | $P(c)$ | simplificação em 4 |
| 6 | $P(c) \to A(c)$ | inst. universal em 1 |
| 7 | $A(c)$ | *modus ponens* em 6 e 5 |
| 8 | $A(c) \to T(c)$ | inst. universal em 2 |
| 9 | $T(c)$ | *modus ponens* em 8 e 7 |
| 10 | $R(c) \land T(c)$ | 4 e 9, separando e juntando |
| 11 | $\exists x\,(R(x) \land T(x))$ | gen. existencial em 10 |

::: cuidado O “algum” vem primeiro
$\exists x\, A(x)$ diz que alguém existe, sem dizer quem. Batize essa pessoa de $c$, um nome que ainda não apareceu. Se você usar o “todo” antes, o $c$ já terá dono, e nada garante que sejam a mesma pessoa. Comece pelos $\exists$ e depois aplique os $\forall$ ao mesmo $c$. Dois “alguns” pedem dois nomes.
:::

## Quando o argumento não vale {#invalido}

Se ele não vale, nenhuma prova vai aparecer. Para mostrar isso, basta **um contraexemplo**: valores que deixam todas as premissas verdadeiras e a conclusão falsa. Force a conclusão a ser F e veja se dá para manter as premissas em V. Travou em uma prova? Gaste dois minutos procurando um.

::: confira
De $p \to q$, $r \to q$ e $r$, dá para concluir $p$?
resposta:
**Não.** Dá para concluir $q$, por *modus ponens*. Para $p$ há um contraexemplo: $p$ falsa, $q$ e $r$ verdadeiras. As três premissas ficam verdadeiras, e $p$ é falsa.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “inferência”, “prova formal”, $\vdash$ | linhas numeradas, com as [regras](#regras) |
| “prove, sem tabela, que é tautologia” ou “que é equivalente” | as [leis](#leis), mudando um lado até virar o outro |
| “por redução ao absurdo” | [suponha a negação](#absurdo) |
| “todos”, “alguns” | [tire os quantificadores](#quantificadores), começando pelo $\exists$ |
| um “ou” entre as premissas | a negação de um lado, ou [casos](#casos) |
| “verifique se é válido” | tente provar. Se travar, procure um [contraexemplo](#invalido) |
| “use consequência lógica” | é a [tabela](discreta/tabela-verdade#consequencia), e não a prova |
| “prove que $A \subseteq B$” | pegue um $x$ qualquer de $A$: veja [Conjuntos](discreta/conjuntos#provar) |

## Exemplos resolvidos {#exemplos}

::: exemplo Soltar uma letra presa
Prove: $(p \land q) \to r,\; p,\; q \lor s,\; \neg s \vdash r$.
resolucao:
**Pensando de trás para a frente.** O $r$ está preso na primeira premissa, e para soltá-lo preciso de $p \land q$. O $p$ eu já tenho. O $q$ está em $q \lor s$, e tenho $\neg s$. Fechou. Agora passe a limpo:

| Linha | Frase | Por quê |
|---|---|---|
| 1 | $(p \land q) \to r$ | premissa |
| 2 | $p$ | premissa |
| 3 | $q \lor s$ | premissa |
| 4 | $\neg s$ | premissa |
| 5 | $q$ | silogismo disjuntivo em 3 e 4 |
| 6 | $p \land q$ | conjunção de 2 e 5 |
| 7 | $r$ | *modus ponens* em 1 e 6 |
:::

::: exemplo O “ou” que ninguém deu
“Se chove, vou de ônibus. Se não chove, vou de bicicleta. De ônibus eu economizo. De bicicleta eu economizo.” Prove que eu economizo.
resolucao:
1. **Legenda.** $c$: chove. $o$: vou de ônibus. $b$: vou de bicicleta. $e$: economizo.
2. **A dificuldade.** Não sei se chove. Mas ou chove, ou não chove, e isso já é um “ou”.

| Linha | Frase | Por quê |
|---|---|---|
| 1 | $c \to o$ | premissa |
| 2 | $\neg c \to b$ | premissa |
| 3 | $o \to e$ | premissa |
| 4 | $b \to e$ | premissa |
| 5 | $c \to e$ | silogismo hipotético em 1 e 3 |
| 6 | $\neg c \to e$ | silogismo hipotético em 2 e 4 |
| 7 | $c \lor \neg c$ | terceiro excluído |
| 8 | $e$ | casos em 7, com 5 e 6 |
:::

::: exemplo Uma suposição que se destrói
“Se a testemunha fala a verdade, o portão estava aberto. Se ela fala a verdade, o portão estava fechado, e não aberto.” Prove que ela não fala a verdade.
resolucao:
Com $v$ para “fala a verdade” e $a$ para “estava aberto”, as premissas são $v \to a$ e $v \to \neg a$. A conclusão é uma negação, então vou supor o contrário:

| Linha | Frase | Por quê |
|---|---|---|
| 1 | $v \to a$ | premissa |
| 2 | $v \to \neg a$ | premissa |
| 3 | $v$ | **suposição** |
| 4 | $a$ | *modus ponens* em 1 e 3 |
| 5 | $\neg a$ | *modus ponens* em 2 e 3 |
| 6 | $a \land \neg a$ | conjunção de 4 e 5: absurdo |
| 7 | $\neg v$ | redução ao absurdo, de 3 a 6 |

Repare que as linhas de 3 a 6 só valem **dentro** da suposição. Depois da 7, ninguém pode usar o $a$ da linha 4.
:::

::: exemplo Uma equivalência sem tabela
Prove, com as leis, que $(p \land \neg q) \to r$ e $p \to (q \lor r)$ são equivalentes.
resolucao:
Parta de um lado e troque um pedaço de cada vez, até virar o outro:

| Frase | Lei usada |
|---|---|
| $(p \land \neg q) \to r$ | o ponto de partida |
| $\neg(p \land \neg q) \lor r$ | implicação |
| $(\neg p \lor \neg\neg q) \lor r$ | De Morgan |
| $(\neg p \lor q) \lor r$ | dupla negação |
| $\neg p \lor (q \lor r)$ | associativa |
| $p \to (q \lor r)$ | implicação, no sentido contrário |

**O truque** é quase sempre o mesmo: troque cada $\to$ por “não ou”, arrume, e no fim volte para a seta. Para provar que uma fórmula é **tautologia**, faça igual até sobrar algo como $p \lor \neg p$.
:::

::: exemplo Chegar em um “todo”
“Todo arquivo corrompido falha ao abrir. Nenhum arquivo falhou ao abrir. Logo, nenhum está corrompido.” Prove.
resolucao:
Com $C(x)$ para corrompido e $F(x)$ para falha, “nenhum falhou” é $\forall x\, \neg F(x)$.

| Linha | Frase | Por quê |
|---|---|---|
| 1 | $\forall x\,(C(x) \to F(x))$ | premissa |
| 2 | $\forall x\, \neg F(x)$ | premissa |
| 3 | $C(a) \to F(a)$ | inst. universal em 1, $a$ qualquer |
| 4 | $\neg F(a)$ | inst. universal em 2 |
| 5 | $\neg C(a)$ | *modus tollens* em 3 e 4 |
| 6 | $\forall x\, \neg C(x)$ | gen. universal em 5 |

A última linha só vale porque nada foi suposto sobre o arquivo $a$: ele poderia ser qualquer um. Se $a$ tivesse vindo de um “algum”, não daria.
:::

::: exemplo Vale ou não vale?
Decida e justifique: (a) $p \to q,\; q \to r,\; r \vdash p$. (b) $p \lor q,\; \neg p \lor r \vdash q \lor r$.
resolucao:
**(a) Não vale.** Force $p$ falsa e procure premissas verdadeiras: com $p$ e $q$ falsas e $r$ verdadeira, as três são verdadeiras. É um contraexemplo.

**(b) Vale.** Transforme os “ou” em setas, para poder encadear:

| Linha | Frase | Por quê |
|---|---|---|
| 1 | $p \lor q$ | premissa |
| 2 | $\neg p \lor r$ | premissa |
| 3 | $\neg q \to p$ | implicação em 1 |
| 4 | $p \to r$ | implicação em 2 |
| 5 | $\neg q \to r$ | silogismo hipotético em 3 e 4 |
| 6 | $q \lor r$ | implicação em 5 |

Na linha 3, $p \lor q$ é o mesmo que $\neg\neg q \lor p$, e isso é $\neg q \to p$.
:::

## Resumo {#resumo}

- Cada linha é premissa, suposição ou consequência de linhas anteriores por uma regra com nome.
- Leis trocam pedaços, nos dois sentidos. Regras usam a linha inteira, em um sentido.
- Comece pela conclusão: o formato dela diz o que tentar.
- “Se… então”: suponha o começo. Negação: suponha o contrário e ache o absurdo. “Ou”: casos.
- Quantificadores: tire, trabalhe, ponha de volta. O $\exists$ vem primeiro, com nome novo.
- Não vale? Um contraexemplo basta.

## Fontes {#fontes}

- Rosen, *Matemática discreta e suas aplicações*, 6. ed., McGraw-Hill, 2009, seções 1.5 (regras de inferência), 1.6 (introdução às demonstrações) e 1.7 (métodos e estratégia). [Sumário da edição em inglês](https://highered.mheducation.com/sites/0072880082/information_center_view0/table_of_contents.html)
- Oscar Levin, *Discrete Mathematics: An Open Introduction*, 4. ed., seções [1.3](https://discrete.openmathbooks.org/dmoi4/sec_logic-rules.html) (regras da lógica) e [1.4](https://discrete.openmathbooks.org/dmoi4/sec_logic-proofs.html) (tipos de prova).
- Magnus, Button, Trueman e Zach, [*forall x: Calgary*](https://forallx.openlogicproject.org/html/), livro aberto de lógica: capítulos 17 a 19 (dedução natural) e 36 e 37 (com quantificadores).
- Doerr e Levasseur, *Applied Discrete Structures*, seções [3.4](https://discretemath.org/ads/s-logic-laws.html) (leis da lógica) e [3.5](https://discretemath.org/ads/s-math-systems.html) (provas linha por linha).
- Gersting, *Fundamentos matemáticos para a ciência da computação*, LTC, 2004, capítulo 1, “Lógica formal”. É o livro básico da ementa.
