---
de: Discreta
assunto: Relações
resumo: Como guardar “quem se liga a quem” em um conjunto de pares, combinar duas relações e testar as quatro propriedades.
conferida: 2026-12-26
---

## Quem segue quem {#problema}

Em uma rede social, Ana segue Bia. Bia segue Caio. Caio segue Bia e Davi. Duas perguntas:

- Se a rede sugere “pessoas seguidas por quem você segue”, o que aparece para Ana?
- Seguir é como ser irmão, que vale nos dois sentidos? Ou como ser mais velho?

Uma **relação** é o jeito de guardar isso em forma de conjunto, para que as perguntas virem conta. O [grafo](aed/grafos), a tabela de um banco de dados e o sinal $<$ são todos relações. A primeira pergunta se responde com a [composição](#composicao), e a segunda, com as [propriedades](#propriedades).

## O que é uma relação {#o-que-e}

Junte todos os pares possíveis de um elemento de $A$ com um de $B$. É o [produto cartesiano](discreta/conjuntos#operacoes) $A \times B$. Uma relação é uma **escolha** de alguns desses pares:

::: formula Relação de A em B {#relacao}
$$ R \subseteq A \times B $$
representa: $R$ é o conjunto dos pares que estão ligados. Quem não está na lista não está ligado.
letras:
- $R$ | a relação
- $A \times B$ | todos os pares $(a, b)$, com $a$ em $A$ e $b$ em $B$
- $a\,R\,b$ | outro jeito de escrever $(a, b) \in R$: “$a$ se liga a $b$”
usar: Sempre que a pergunta for sobre ligações entre coisas.
condicoes: A ordem importa: $(a, b)$ e $(b, a)$ são pares diferentes.
reconhecer: Uma lista de pares, ou uma regra como “$x\,R\,y$ se, e somente se, $x + y$ é par”.
relacoes: “Relação **em** $A$” é de $A$ em $A$. Uma [função](discreta/funcoes) é uma relação com uma exigência a mais.
:::

O exemplo da rede, com as iniciais: $R = \{(A, B),\, (B, C),\, (C, B),\, (C, D)\}$. São três jeitos de ver a mesma coisa: a lista, o desenho e a tabela.

![Quatro círculos, A, B, C e D. Setas de A para B, de B para C, de C para B e de C para D](rel-setas.svg "Cada par vira uma seta, do primeiro para o segundo.")

| de \ para | A | B | C | D |
|---|---|---|---|---|
| A | 0 | 1 | 0 | 0 |
| B | 0 | 0 | 1 | 0 |
| C | 0 | 1 | 0 | 1 |
| D | 0 | 0 | 0 | 0 |

Na tabela, a **linha** é o primeiro do par e a **coluna** é o segundo. O 1 marca o par que existe. É a mesma [matriz do grafo](aed/grafos#guardar).

## Operações {#operacoes}

Como uma relação é um conjunto, valem a união, a interseção e a diferença de sempre. Há duas operações novas.

**A inversa** troca a ordem de cada par: $R^{-1}$ é a lista de quem **é seguido** por quem. No desenho, vire todas as setas. Na tabela, troque linhas por colunas.

**A composição** junta duas relações, uma depois da outra:

::: formula Composição {#composicao}
$$
\begin{aligned}
& (a, c) \in S \circ R \iff \text{existe um } b \\
& \text{com } (a, b) \in R \text{ e } (b, c) \in S
\end{aligned}
$$
representa: Quem se alcança com **dois passos**: o primeiro por uma seta de $R$, o segundo por uma seta de $S$.
letras:
- $R$ | a relação usada **primeiro**
- $S$ | a relação usada depois
- $b$ | o ponto do meio, que some no resultado
usar: Para “o amigo do amigo”, “o chefe do pai”, e para calcular $R^2$.
condicoes: O fim de um par tem que ser o começo do outro. A ordem importa: $S \circ R$ e $R \circ S$ quase nunca são iguais.
reconhecer: O sinal $\circ$, ou $R^2$, que é $R \circ R$.
relacoes: É a composição de [funções](discreta/funcoes#composta), em que $g(f(x))$ também usa a $f$ primeiro.
:::

![Três colunas. Setas de 1 para x e y, de 2 para y, de 3 para z, e na segunda parte de x para 10 e de y para 20 e 30](rel-compor.svg "Siga duas setas. De 3 se chega em z, e dali não sai nada: o 3 fica de fora.")

No desenho, $R$ está à esquerda e $S$ à direita. Seguindo as setas:

$$
\begin{aligned}
S \circ R = \{&(1, 10),\, (1, 20),\, (1, 30), \\
&(2, 20),\, (2, 30)\}
\end{aligned}
$$

::: cuidado Quem vem primeiro?
Aqui, e na maioria dos livros, $S \circ R$ usa **primeiro o R**, que está à direita. Alguns autores escrevem na ordem contrária. Veja a definição do seu material antes de uma prova. Se o enunciado trouxer uma, vale ela.
:::

**As potências** repetem a relação: $R^1 = R$, $R^2 = R \circ R$, $R^3 = R^2 \circ R$. O par $(a, b)$ está em $R^n$ quando há um caminho de $a$ até $b$ com **exatamente** $n$ setas.

Agora a primeira pergunta tem resposta. $R^2 = \{(A, C),\, (B, B),\, (B, D),\, (C, C)\}$. Para Ana, a rede sugere Caio.

## As quatro propriedades {#propriedades}

![Quatro desenhos. Reflexiva: cada ponto com uma seta para si mesmo. Simétrica: setas de ida e volta. Antissimétrica: só ida. Transitiva: dois passos e um atalho direto](rel-propriedades.svg "O que procurar no desenho de cada propriedade.")

::: formula As propriedades de uma relação {#quatro}
$$
\begin{aligned}
& a\,R\,a \\
& a\,R\,b \to b\,R\,a \\
& (a\,R\,b \land b\,R\,a) \to a = b \\
& (a\,R\,b \land b\,R\,c) \to a\,R\,c
\end{aligned}
$$
representa: Na ordem: **reflexiva**, **simétrica**, **antissimétrica** e **transitiva**.
letras:
- $a$, $b$, $c$ | elementos **quaisquer** do conjunto. Podem até ser iguais entre si
- $R$ | uma relação em um conjunto só
usar: Para classificar a relação. Duas combinações delas têm nome: [equivalência e ordem](discreta/equivalencia).
condicoes: A frase tem que valer para **todos**. Uma única falha derruba a propriedade.
reconhecer: “Verifique se é reflexiva, simétrica…”.
relacoes: Todas, menos a primeira, são do tipo “se… então”. Quando o “se” nunca acontece, a propriedade **vale**.
:::

| Propriedade | Como derrubar | Na tabela de 0 e 1 |
|---|---|---|
| reflexiva | ache um $a$ sem o par $(a, a)$ | a diagonal tem que ser toda 1 |
| simétrica | ache uma ida sem volta | os dois lados da diagonal são espelho |
| antissimétrica | ache ida e volta entre dois **diferentes** | nunca há 1 dos dois lados do espelho |
| transitiva | ache dois passos sem o atalho | todo 1 de $R^2$ já é 1 em $R$ |

O roteiro para provar é sempre “pegue elementos **quaisquer** que cumprem o *se*, e chegue no *então*”. Para derrubar, basta um exemplo.

::: cuidado Antissimétrica não é o contrário de simétrica
A igualdade é as duas coisas: só liga cada um a si mesmo. Já $\{(1, 2),\, (2, 1),\, (1, 3)\}$ não é nenhuma: o par $(1, 3)$ não tem volta, e entre 1 e 2 há ida e volta. São duas perguntas separadas.
:::

::: cuidado Sem caminho, não há falha
Em $\{1, 2, 3\}$, a relação $\{(1, 2)\}$ é transitiva? Sim. Para falhar, seriam precisos dois passos seguidos sem o atalho, e não há dois passos seguidos. O mesmo vale para a relação vazia: ela é simétrica, antissimétrica e transitiva. Só não é reflexiva, porque essa não tem “se”.
:::

A segunda pergunta do começo: seguir não é simétrica, porque Ana segue Bia e não é seguida de volta. Também não é antissimétrica, por causa de Bia e Caio.

## Fechos: o mínimo que falta {#fechos}

O **fecho** de $R$ para uma propriedade é a **menor** relação que contém $R$ e tem aquela propriedade. Acrescente só o que falta:

| Fecho | O que acrescentar |
|---|---|
| reflexivo | os pares $(a, a)$ que não estão lá |
| simétrico | a volta de cada par, ou seja, $R \cup R^{-1}$ |
| transitivo | um atalho para cada caminho, de qualquer tamanho |

::: formula Fecho transitivo {#fecho-transitivo}
$$ R^{+} = R \cup R^2 \cup R^3 \cup \ldots \cup R^n $$
representa: Quem consegue chegar em quem, com quantos passos precisar.
letras:
- $R^{+}$ | o fecho transitivo de $R$
- $R^k$ | os pares ligados por um caminho de $k$ setas
- $n$ | quantos elementos o conjunto tem
usar: Para saber se dá para ir de um ponto a outro: voos com escala, dependências entre programas, quem herda de quem.
condicoes: Parar em $R^n$ basta. Um caminho com mais de $n$ setas passa duas vezes no mesmo lugar, e a volta pode ser cortada.
reconhecer: “Fecho transitivo”, “a menor relação transitiva que contém $R$”.
relacoes: É o que a [busca em grafos](aed/grafos#bfs) calcula, um ponto de partida por vez.
:::

![Quatro pontos em linha, com três setas seguidas, e três atalhos em destaque: do primeiro ao terceiro, do segundo ao quarto e do primeiro ao quarto](rel-fecho.svg "Em rosa, o que o fecho transitivo acrescenta.")

**Uma rodada só não basta.** Os atalhos novos criam caminhos novos. Repita até uma rodada inteira não acrescentar nada.

Dá para conferir suas respostas no computador. Este código usa conjuntos de pares, igual ao papel:

```python
R = {(1, 2), (2, 3), (3, 4), (4, 2)}

def compor(S, R):
    """Primeiro R, depois S."""
    return {(a, c) for a, b in R
            for x, c in S if x == b}

fecho = R
while True:
    mais = compor(fecho, fecho)
    if mais <= fecho:   # nada novo
        break
    fecho = fecho | mais

print(sorted(compor(R, R)))
print(len(fecho), "pares no fecho")
```

```saida
[(1, 3), (2, 4), (3, 2), (4, 3)]
12 pares no fecho
```

::: confira
Em um conjunto com 3 elementos, quantas relações existem? E quantas são reflexivas?
resposta:
São $3 \cdot 3 = 9$ pares possíveis, e cada um pode entrar ou não: $2^9 = 512$ relações. Nas reflexivas, os 3 pares $(a, a)$ são obrigatórios, e sobram 6 para escolher: $2^6 = 64$.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| “calcule $S \circ R$” | para cada par de $R$, procure em $S$ quem começa onde ele acaba |
| “$R^{-1}$” | troque a ordem de cada par |
| “$R^2$”, “$R^3$” | caminhos de 2 e de 3 setas |
| “verifique as propriedades” | as [quatro perguntas](#quatro), uma por vez, com prova ou contraexemplo |
| “fecho”, “a menor relação que…” | [acrescente o que falta](#fechos), até parar de mudar |
| “prove que, se $R$ é…, então…” | elementos quaisquer, e a definição |

## Exemplos resolvidos {#exemplos}

::: exemplo Inversa, composição e potência
Em $\{1, 2, 3, 4\}$, sejam $R = \{(1, 2),\, (2, 3),\, (3, 3),\, (4, 1)\}$ e $S = \{(1, 1),\, (2, 4),\, (3, 2)\}$. Calcule $R^{-1}$, $S \circ R$, $R \circ S$ e $R^2$.
resolucao:
**Inversa.** $R^{-1} = \{(2, 1),\, (3, 2),\, (3, 3),\, (1, 4)\}$.

**S ∘ R** usa $R$ e depois $S$:

| Em $R$ | Em $S$ | Resultado |
|---|---|---|
| $1 \to 2$ | $2 \to 4$ | $(1, 4)$ |
| $2 \to 3$ | $3 \to 2$ | $(2, 2)$ |
| $3 \to 3$ | $3 \to 2$ | $(3, 2)$ |
| $4 \to 1$ | $1 \to 1$ | $(4, 1)$ |

**R ∘ S** usa $S$ e depois $R$: $1 \to 1 \to 2$, $2 \to 4 \to 1$ e $3 \to 2 \to 3$. Dá $\{(1, 2),\, (2, 1),\, (3, 3)\}$, bem diferente.

**R²:** $1 \to 2 \to 3$, $2 \to 3 \to 3$, $3 \to 3 \to 3$ e $4 \to 1 \to 2$. Dá $\{(1, 3),\, (2, 3),\, (3, 3),\, (4, 2)\}$.
:::

::: exemplo Quatro testes em uma lista
Em $\{1, 2, 3\}$, a relação $R$ tem os pares $(1, 1)$, $(2, 2)$, $(3, 3)$, $(1, 2)$, $(2, 1)$, $(2, 3)$ e $(3, 2)$. Quais propriedades ela tem?
resolucao:
1. **Reflexiva: sim.** Os três pares $(a, a)$ estão lá.
2. **Simétrica: sim.** $(1, 2)$ tem $(2, 1)$, e $(2, 3)$ tem $(3, 2)$.
3. **Antissimétrica: não.** $(1, 2)$ e $(2, 1)$ estão lá, e $1 \ne 2$.
4. **Transitiva: não.** De 1 se vai a 2, e de 2 a 3, mas $(1, 3)$ não está na lista.

**Dica para a transitiva:** ignore os pares $(a, a)$, porque eles nunca causam falha. Olhe só os outros, dois a dois.
:::

::: exemplo Uma regra com números
Nos inteiros, $x\,R\,y$ quando $x \cdot y \ge 0$. Quais propriedades ela tem?
resolucao:
1. **Reflexiva: sim.** $x \cdot x = x^2 \ge 0$ para qualquer inteiro.
2. **Simétrica: sim.** Se $x \cdot y \ge 0$, então $y \cdot x \ge 0$, porque é o mesmo produto.
3. **Antissimétrica: não.** $2 \cdot 3 \ge 0$ e $3 \cdot 2 \ge 0$, com $2 \ne 3$.
4. **Transitiva: não.** Parece que sim, “ter o mesmo sinal”. Mas teste o **zero**: $1 \cdot 0 \ge 0$ e $0 \cdot (-1) \ge 0$, e $1 \cdot (-1) = -1$ é negativo.

Em regras com números, teste sempre o 0, o 1, um negativo e dois números iguais. É onde moram os contraexemplos.
:::

::: exemplo O fecho, rodada por rodada
Ache o fecho transitivo de $R = \{(1, 2),\, (2, 3),\, (3, 4),\, (4, 2)\}$ em $\{1, 2, 3, 4\}$.
resolucao:
1. **Caminhos de 2 setas,** $R^2$: $(1, 3)$, $(2, 4)$, $(3, 2)$ e $(4, 3)$. Todos novos.
2. **De 3 setas,** $R^3$: $(1, 4)$, $(2, 2)$, $(3, 3)$ e $(4, 4)$. Todos novos.
3. **De 4 setas,** $R^4$: $(1, 2)$, $(2, 3)$, $(3, 4)$ e $(4, 2)$. É a própria $R$: nada novo.
4. **O fecho** é a união: 12 pares. Estão lá todos os pares possíveis, menos os que **terminam em 1**.

**Confira com o desenho:** 2, 3 e 4 formam um ciclo, então de qualquer um deles se chega nos outros e em si mesmo. O 1 entra no ciclo, mas nenhuma seta volta para ele.
:::

::: exemplo Provar ou derrubar
$R$ e $S$ são relações transitivas no mesmo conjunto. É verdade que: (a) $R \cap S$ é transitiva? (b) $R \cup S$ é transitiva?
resolucao:
**(a) Verdade.** Sejam $a$, $b$ e $c$ quaisquer, com $(a, b)$ e $(b, c)$ em $R \cap S$. Então os dois pares estão em $R$, que é transitiva, e $(a, c) \in R$. Os dois também estão em $S$, e $(a, c) \in S$. Logo, $(a, c) \in R \cap S$.

**(b) Falso.** Um contraexemplo: $R = \{(1, 2)\}$ e $S = \{(2, 3)\}$. Cada uma sozinha é transitiva, porque não tem dois passos seguidos. Na união há $(1, 2)$ e $(2, 3)$, e falta $(1, 3)$.

**A diferença:** na interseção, os dois pares vêm da mesma relação. Na união, um pode vir de cada, e nenhuma das duas sabe do outro.
:::

## Resumo {#resumo}

- Uma relação é um conjunto de pares. Lista, setas e tabela mostram a mesma coisa.
- $S \circ R$: primeiro $R$, depois $S$. $R^n$: caminhos de $n$ setas.
- Reflexiva: todos os laços. Simétrica: toda ida tem volta.
- Antissimétrica: ida e volta só do elemento para ele mesmo.
- Transitiva: todo caminho de dois passos tem atalho. Sem caminho, vale.
- Fecho: acrescente só o que falta, e repita até parar de mudar.

## Fontes {#fontes}

- Rosen, *Matemática discreta e suas aplicações*, 6. ed., McGraw-Hill, 2009, seções 8.1 (relações e propriedades), 8.3 (representação) e 8.4 (fechos). [Sumário da edição em inglês](https://highered.mheducation.com/sites/0072880082/information_center_view0/table_of_contents.html)
- Doerr e Levasseur, *Applied Discrete Structures*, seções [6.1](https://discretemath.org/ads/s-basic-definitions.html) (definições), [6.3](https://discretemath.org/ads/s-properties-of-relations.html) (propriedades), [6.4](https://discretemath.org/ads/s-matrices-of-relations.html) (matrizes) e [6.5](https://discretemath.org/ads/s-closure-operations-on-relations.html) (fechos). Este livro escreve a composição na ordem contrária.
- Oscar Levin, *Discrete Mathematics: An Open Introduction*, 4. ed., seção [2.6](https://discrete.openmathbooks.org/dmoi4/sec_gt-relations.html) (relações e grafos).
- Lehman, Leighton e Meyer, *Mathematics for Computer Science*, MIT 6.042J, 2015, seções 4.3 a 4.5 (relações binárias e funções). [Leituras do curso](https://ocw.mit.edu/courses/6-042j-mathematics-for-computer-science-spring-2015/pages/readings/)
