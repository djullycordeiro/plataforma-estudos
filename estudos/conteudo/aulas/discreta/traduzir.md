---
de: Discreta
assunto: Traduzir para lógica
resumo: Como passar uma frase em português para símbolos, com “todo”, “algum” e “exceto”, e como negar cada uma sem errar.
conferida: 2026-12-26
---

## Duas frases que parecem iguais {#problema}

Um aviso no prédio diz: “**todos os elevadores não estão funcionando**”. Outro diz: “**nem todos os elevadores estão funcionando**”. No primeiro caso você vai de escada. No segundo, talvez não.

O português deixa muita coisa para quem lê adivinhar. A lógica não: cada símbolo quer dizer uma coisa só. Traduzir é escolher **qual** das leituras é a certa, e escrever de um jeito que ninguém entenda errado. É o que se faz ao transformar um pedido em uma consulta de banco de dados, ou uma regra em um `if`.

Esta aula usa os conectivos e a implicação da aula de [tabela-verdade](discreta/tabela-verdade).

## Frases inteiras: uma letra para cada {#letras}

Comece pelas frases sem “todo” nem “algum”. Cada frase simples vira uma letra, e as palavras de ligação viram conectivos:

| Em português | Em símbolos |
|---|---|
| $p$ e $q$. $p$, mas $q$. $p$, porém $q$ | $p \land q$ |
| $p$ ou $q$ | $p \lor q$ |
| se $p$, então $q$. $q$ sempre que $p$ | $p \to q$ |
| $p$ **somente se** $q$ | $p \to q$ |
| $q$ é necessário para $p$ | $p \to q$ |
| $p$ se, e somente se, $q$ | $p \leftrightarrow q$ |
| nem $p$, nem $q$ | $\neg p \land \neg q$ |
| não é verdade que $p$ e $q$ | $\neg(p \land q)$ |
| $p$, a menos que $q$ | $\neg q \to p$ |

Duas linhas merecem atenção. O **“mas”** é um “e”: a surpresa que ele traz não muda quando a frase é verdadeira. E o **“somente se”** inverte o que o ouvido espera. “Entro somente se tenho ingresso” diz que, se entrei, então tinha ingresso: a condição **necessária** fica depois da seta.

## Predicados: frases com um espaço em branco {#predicados}

“$x$ é gato” não é verdadeira nem falsa, até você dizer quem é $x$. Uma frase assim é um **predicado**, e se escreve $G(x)$. Ela tem três partes que a sua resposta precisa declarar:

- o **universo**, que diz quem $x$ pode ser: os animais, as pessoas, os números;
- a **legenda**, que diz o que cada letra significa: $G(x)$ é “$x$ é gato”;
- a **ordem**, quando há dois espaços: em $M(x, y)$, “$x$ é mais velho que $y$”, trocar as letras muda a frase.

## Todo e algum {#quantificadores}

Dois símbolos dizem **de quantos** a frase fala: $\forall$, “para todo”, e $\exists$, “existe pelo menos um”. Cada um anda com o seu conectivo.

::: formula Todo A é B {#todo}
$$ \forall x\,(A(x) \to B(x)) $$
representa: Quem está no grupo $A$ tem que estar em $B$. Sobre quem não está em $A$, a frase não diz nada.
letras:
- $\forall x$ | “para todo $x$” do universo
- $A(x)$ | o grupo de que a frase fala
- $B(x)$ | o que se diz desse grupo
usar: “Todo”, “cada”, “qualquer”, “quem… é…”, “se alguém é…, então…”.
condicoes: O conectivo é a **seta**. Com $\land$, a frase diria que todos no universo são $A$ e são $B$.
reconhecer: A frase continua valendo se você puser “se” no lugar de “todo”: “se é gato, então dorme muito”.
relacoes: Se ninguém é $A$, a frase é [verdadeira](#vazio). “Nenhum $A$ é $B$” é $\forall x\,(A(x) \to \neg B(x))$.
:::

::: formula Algum A é B {#existe}
$$ \exists x\,(A(x) \land B(x)) $$
representa: Há pelo menos um que está nos dois grupos ao mesmo tempo.
letras:
- $\exists x$ | “existe pelo menos um $x$” no universo
- $A(x)$ | o primeiro grupo
- $B(x)$ | o segundo grupo
usar: “Algum”, “existe”, “há”, “pelo menos um”, “tem gente que”.
condicoes: O conectivo é o **“e”**. Com a seta, bastaria existir alguém que **não** é $A$ para a frase ser verdadeira.
reconhecer: A frase aponta para alguém, sem dizer quem.
relacoes: “Algum” quer dizer um **ou mais**. Pode até ser que todos sejam.
:::

Por que cada um pede um conectivo? Ponha o universo “animais” e troque de propósito:

- $\forall x\,(G(x) \land D(x))$ diria que **todo animal** é gato e dorme muito. Um cachorro já desmente.
- $\exists x\,(G(x) \to D(x))$ seria verdadeira por causa de qualquer cachorro. Ele não é gato, a hipótese é falsa, e a implicação sai verdadeira. A frase não diria nada sobre gatos.

### As frases que mais caem {#frases}

| Em português | Em símbolos |
|---|---|
| Todo A é B | $\forall x\,(A(x) \to B(x))$ |
| Algum A é B | $\exists x\,(A(x) \land B(x))$ |
| Nenhum A é B | $\forall x\,(A(x) \to \neg B(x))$ |
| Algum A não é B. Nem todo A é B | $\exists x\,(A(x) \land \neg B(x))$ |
| Só os A são B | $\forall x\,(B(x) \to A(x))$ |
| Todo A é B, exceto os C | $\forall x\,((A(x) \land \neg C(x)) \to B(x))$ |

No **“só”**, a seta vira: “só os sócios entram” diz que quem entra é sócio, e não que todo sócio entra. No **“exceto”**, a exceção entra na hipótese com um “não”. A frase deixa de falar dos C: eles podem ser B ou não.

::: confira
Universo: os animais. $G(x)$: $x$ é gato. $P(x)$: $x$ é preto. Como fica “só há gatos pretos”, ou seja, todo gato que existe é preto?
resposta:
$\forall x\,(G(x) \to P(x))$. Aqui o “só” está ligado a “pretos”, e quem é obrigado a ser preto é o gato. Escreva a frase com “se” antes de traduzir: “se é gato, então é preto”.
:::

## Negar {#negar}

O contrário de “todos passaram” não é “ninguém passou”. Basta **um** que não passou para a primeira frase ser falsa.

::: formula Negação dos quantificadores {#formula-negacao}
$$
\begin{aligned}
\neg\forall x\,P(x) &\equiv \exists x\,\neg P(x) \\
\neg\exists x\,P(x) &\equiv \forall x\,\neg P(x)
\end{aligned}
$$
representa: O “não” atravessa o quantificador, e o quantificador troca.
letras:
- $P(x)$ | o que vem depois do quantificador, simples ou composto
- $\neg$ | o “não”, que passa para dentro
usar: Para negar qualquer frase com “todo”, “algum” ou “nenhum”.
condicoes: O universo é o mesmo dos dois lados. Só o quantificador e o “não” mudam.
reconhecer: “Negue a afirmação”, “qual é a negação de”, “o oposto de”.
relacoes: Depois de atravessar o quantificador, continue dentro dos parênteses com [De Morgan](discreta/tabela-verdade#de-morgan) e com $\neg(A \to B) \equiv A \land \neg B$.
:::

Negar “todo gato dorme muito”, um passo por vez:

$$
\begin{aligned}
&\neg\forall x\,(G(x) \to D(x)) \\
\equiv\; &\exists x\,\neg(G(x) \to D(x)) \\
\equiv\; &\exists x\,(G(x) \land \neg D(x))
\end{aligned}
$$

Em português: existe um gato que não dorme muito. É o gato que desmente a frase.

### Quando a frase conta {#contar}

Para negar uma quantidade, imagine todos os valores possíveis em uma fila e pegue **os que sobram**:

| Frase | Negação |
|---|---|
| pelo menos 3 | no máximo 2 |
| no máximo 2 | pelo menos 3 |
| mais da metade | metade ou menos |
| todos | pelo menos um não |
| nenhum | pelo menos um |

A frase e a negação nunca podem ser verdadeiras juntas, nem falsas juntas. É o teste para escolher a alternativa certa: se existe uma situação em que as duas são falsas, aquela não é a negação.

### Todo, quando não há nenhum {#vazio}

“Todos os celulares desta gaveta estão carregados.” A gaveta está vazia. A frase é verdadeira ou falsa?

**Verdadeira.** Para ser falsa, precisaria haver um celular descarregado na gaveta, e não há nenhum. Em símbolos, a hipótese $C(x)$ é falsa para todo mundo, então a implicação é sempre verdadeira.

O contrário também ensina. Se alguém garante que a frase é **falsa**, você descobre duas coisas de uma vez: **existe** pelo menos um celular na gaveta, e ele está descarregado.

## Dois quantificadores: a ordem muda tudo {#dois}

![À esquerda, três chaves, cada uma abrindo uma porta. À direita, uma chave só abrindo as três portas](chaves.svg "À esquerda, cada porta tem a sua chave. À direita, há uma chave mestra.")

Com $P(x)$ para “$x$ é porta”, $C(y)$ para “$y$ é chave” e $A(y, x)$ para “$y$ abre $x$”:

- **Toda porta tem uma chave que a abre:** $\forall x\,(P(x) \to \exists y\,(C(y) \land A(y, x)))$.
- **Há uma chave que abre todas as portas:** $\exists y\,(C(y) \land \forall x\,(P(x) \to A(y, x)))$.

Leia da esquerda para a direita, como uma sequência de escolhas. Na primeira, alguém escolhe a porta, e **depois** você acha a chave: ela pode mudar de porta para porta. Na segunda, você escolhe a chave **antes**, e ela tem que servir para todas.

A segunda garante a primeira. A primeira não garante a segunda.

::: cuidado “O maior de todos” e ele mesmo
“Existe alguém mais alto que todos” não pode virar só $\exists x\,\forall y\,M(x, y)$. O $y$ também passa pelo próprio $x$, e ninguém é mais alto que si mesmo. Ponha a exceção: $\exists x\,\forall y\,(y \ne x \to M(x, y))$.
:::

## Passo a passo {#metodo}

1. **Universo.** De que tipo de coisa a frase fala?
2. **Legenda.** Um predicado para cada característica e para cada relação.
3. **Quantificador.** É “todo” ou é “algum”? “Um” pode ser qualquer um dos dois: “um gato dorme muito” quer dizer todo gato.
4. **Grupo.** De quem se fala? Vai antes da seta, ou antes do “e”.
5. **O que se diz.** Vai depois.
6. **Leia de volta em português** e teste com um caso pequeno, de dois ou três elementos.

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que usar |
|---|---|
| todo, cada, quem, qualquer | [$\forall$ com seta](#todo) |
| algum, existe, há | [$\exists$ com “e”](#existe) |
| nenhum | $\forall$ com seta e “não” na conclusão |
| só, somente os | vire a seta |
| exceto, a não ser | “não” na hipótese |
| “todo… algum…” na mesma frase | [dois quantificadores](#dois): quem é escolhido primeiro? |
| negue, o oposto | [atravesse o “não”](#negar) |
| pelo menos, no máximo | [os números que sobram](#contar) |
| alguém que sempre mente | a frase dele é falsa: escreva a negação |

## Exemplos resolvidos {#exemplos}

::: exemplo Uma regra de alarme, e a negação dela
Traduza “o alarme toca somente se a porta está aberta e o sistema está ligado”. Depois negue.
resolucao:
1. **Legenda.** $T$: o alarme toca. $P$: a porta está aberta. $L$: o sistema está ligado.
2. **“Somente se”.** O que vem depois é necessário: vai depois da seta. Fica $T \to (P \land L)$.
3. **Negue a implicação.** $\neg(T \to (P \land L)) \equiv T \land \neg(P \land L)$.
4. **De Morgan no que sobrou.** $T \land (\neg P \lor \neg L)$.

Em português: o alarme toca, **e** a porta está fechada **ou** o sistema está desligado. É exatamente a situação que a regra proibia.
:::

::: exemplo Uma exceção
No universo dos livros, traduza e negue: “todo livro da estante é antigo, exceto os de programação”.
resolucao:
1. **Legenda.** $E(x)$: $x$ está na estante. $A(x)$: $x$ é antigo. $P(x)$: $x$ é de programação.
2. **O grupo.** Livros da estante que **não** são de programação: $E(x) \land \neg P(x)$.
3. **A frase.** $\forall x\,((E(x) \land \neg P(x)) \to A(x))$.
4. **Negue.** O quantificador troca, e a implicação vira “hipótese e não conclusão”:

   $$ \exists x\,(E(x) \land \neg P(x) \land \neg A(x)) $$

Em português: há na estante um livro que não é de programação e não é antigo. Repare que a negação não fala de nenhum livro de programação. Um livro de programação novo não desmente a frase.
:::

::: exemplo Servidores e pedidos
Com $S(x)$: “$x$ é servidor”, $Q(y)$: “$y$ é pedido” e $R(x, y)$: “$x$ responde $y$”, traduza: a) “Algum servidor responde a todos os pedidos.” b) “Todo pedido é respondido por algum servidor.” Uma garante a outra?
resolucao:
1. **A primeira escolhe o servidor antes.** $\exists x\,(S(x) \land \forall y\,(Q(y) \to R(x, y)))$.
2. **A segunda escolhe o pedido antes.** $\forall y\,(Q(y) \to \exists x\,(S(x) \land R(x, y)))$.
3. **Da primeira para a segunda:** garante. Aquele servidor serve de resposta para qualquer pedido.
4. **Da segunda para a primeira:** não garante. Com dois servidores e dois pedidos, cada um pode responder a um. Todo pedido tem resposta, e nenhum servidor responde a tudo.
:::

::: exemplo A negação certa, entre várias
Qual é a negação de “pelo menos um terço dos arquivos está corrompido”? a) Nenhum arquivo está corrompido. b) Dois terços estão bons. c) Menos de um terço está corrompido.
resolucao:
1. **Os valores possíveis.** Os arquivos corrompidos vão de nenhum até todos. A frase fica com um terço ou mais.
2. **Os que sobram.** Tudo que é **menor** que um terço.
3. **Teste cada alternativa.** A (a) é só o “nenhum”: com um quinto corrompido, ela e a frase são falsas juntas. A (b) quer dizer exatamente um terço corrompido, e aí a frase é verdadeira. A (c) cobre tudo o que sobrou, e só isso.

Resposta: **c**. As outras são frases diferentes da original, mas não são a negação dela.
:::

## Resumo {#resumo}

- Declare o universo e a legenda antes de escrever.
- “Todo” anda com a seta. “Algum” anda com o “e”.
- “Só” vira a seta. “Exceto” põe um “não” na hipótese.
- Negar: o quantificador troca, e o “não” entra.
- “Todo A é B” é verdadeira quando não existe nenhum A.
- Em $\forall\exists$, a segunda escolha pode depender da primeira. Em $\exists\forall$, não.

## Fontes {#fontes}

- Gersting, *Fundamentos matemáticos para a ciência da computação*, LTC, 2004, capítulo 1, “Lógica formal”. É o livro básico da ementa.
- Rosen, *Matemática discreta e suas aplicações*, 6. ed., McGraw-Hill, 2009, seções 1.1 (proposições), 1.3 (predicados e quantificadores) e 1.4 (quantificadores aninhados). [Sumário da edição em inglês](https://highered.mheducation.com/sites/0072880082/information_center_view0/table_of_contents.html)
- Oscar Levin, *Discrete Mathematics: An Open Introduction*, 4. ed., seções [1.1](https://discrete.openmathbooks.org/dmoi4/sec_logic-statements.html) e [1.2](https://discrete.openmathbooks.org/dmoi4/sec_logic-implications.html). Livro aberto, com exercícios que corrigem na hora.
- Lehman, Leighton e Meyer, *Mathematics for Computer Science*, MIT 6.042J, 2015, seção 3.6 (fórmulas com predicados, ordem e negação dos quantificadores). [PDF](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/mit6_042js15_session5.pdf)
