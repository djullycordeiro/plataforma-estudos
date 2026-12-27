---
de: Informática
assunto: Sociedade da informação
resumo: Por que a informação virou o centro da economia, o que muda quando copiar não custa quase nada, e quem fica de fora.
conferida: 2026-12-26
---

## Como um aplicativo grátis vale bilhões? {#problema}

Em fevereiro de 2014, o Facebook anunciou a compra do WhatsApp por cerca de 16 bilhões de dólares. O aplicativo não tinha fábrica nem loja. O que ele tinha era gente: mais de 450 milhões de pessoas por mês.

Agora o outro lado. Em 2025, 28 milhões de pessoas no Brasil não usavam a Internet. Quase metade delas deu o mesmo motivo principal: não saber usar.

As duas notícias são da mesma história. A informação passou a ocupar, na economia, o lugar que já foi da terra e das fábricas. Quem está dentro ganha muito. Quem está fora perde mais do que antes. Esta aula explica como isso funciona, dos dois lados.

## O que a informação tem de diferente {#informacao}

Se você dá um pão a alguém, fica sem ele. Se você ensina a receita, as duas pessoas ficam com ela. O pão acaba. A receita pode estar em mil cozinhas ao mesmo tempo.

Isso muda a conta de quem produz. Todo produto tem dois custos:

- o **custo fixo**, que se paga uma vez só: escrever o livro, programar o aplicativo;
- o **custo de cada cópia**, que se repete: o papel e a entrega do livro, ou os centavos de servidor por pessoa.

Fazer $n$ cópias custa o fixo mais $n$ vezes o custo de uma. Dividindo tudo por $n$, aparece quanto cada cópia custou, em média:

::: formula Custo médio de uma cópia {#custo-medio}
$$ c = \frac{F}{n} + m $$
representa: Quanto custa cada cópia quando o gasto de criar é dividido por todas elas.
letras:
- $c$ | custo médio de cada cópia | reais
- $F$ | custo fixo, pago uma vez só | reais
- $n$ | quantidade de cópias, ou de pessoas atendidas | sem unidade
- $m$ | custo de fazer mais uma cópia | reais
usar: Para comparar um produto físico com um digital, e para achar quantas cópias pagam a criação.
condicoes: $F$ não pode mudar com a quantidade. Se atender mais gente obriga a contratar mais gente, esse gasto não é fixo.
reconhecer: “Custo para desenvolver”, “custo por usuário”, “a partir de quantas pessoas compensa”.
relacoes: Quando $n$ cresce, a parte $\frac{F}{n}$ encolhe, e o custo médio chega perto de $m$. No produto digital, $m$ é quase zero.
:::

Veja com números inventados. Criar custa R\$ 60 000 nos dois casos. Cada livro impresso custa R\$ 18. Cada pessoa a mais no aplicativo custa R\$ 0,02:

| Cópias | Cada livro | Cada usuário |
|---|---|---|
| 100 | R\$ 618,00 | R\$ 600,02 |
| 10 000 | R\$ 24,00 | R\$ 6,02 |
| 1 000 000 | R\$ 18,06 | R\$ 0,08 |

![Duas curvas que descem. A do livro para perto de 18 reais. A do aplicativo continua até quase zero](custo.svg "O livro nunca custa menos que o papel. O aplicativo quase não tem piso.")

Com pouca gente, os dois são caros. Com muita, o livro para nos R\$ 18, e o aplicativo quase não custa nada. Por isso dá para oferecer um aplicativo **sem cobrar**. O dinheiro vem de outro lugar: de anúncios, de uma versão paga com mais recursos, ou de uma taxa sobre o que se vende ali dentro.

O mesmo motivo explica por que copiar sem permissão é tão fácil, e por que existe uma lei só para o [direito de quem cria](informatica/software#direito-de-autor).

## Quanto mais gente, mais vale {#rede}

Um telefone sozinho não serve para nada. Com dois, dá para fazer uma ligação. Cada aparelho novo melhora a vida de quem já tinha o seu. Isso é o **efeito de rede**: o produto fica melhor porque **outras** pessoas também usam.

Dá para contar. Em um grupo de $n$ pessoas, cada uma pode falar com as outras $n-1$. A conta $n(n-1)$ pega cada dupla duas vezes: Ana com Bia, e Bia com Ana. Por isso se divide por 2:

::: formula Duplas possíveis em uma rede {#duplas}
$$ d = \frac{n(n-1)}{2} $$
representa: Quantas conversas entre duas pessoas são possíveis em um grupo.
letras:
- $d$ | quantidade de duplas
- $n$ | quantidade de pessoas na rede
usar: Para mostrar por que uma rede grande atrai mais gente do que uma pequena, mesmo que a pequena seja melhor.
condicoes: Qualquer pessoa pode falar com qualquer outra. O número mostra o **ritmo** do crescimento, e não o preço da empresa: ninguém conversa com todo mundo.
reconhecer: “Efeito de rede”, “todo mundo já está lá”, “ninguém consegue sair”.
relacoes: É a conta das [combinações](algoritmos/combinatoria#combinacoes) de duas pessoas. Junto com o [custo médio](#custo-medio), explica por que as empresas digitais correm para crescer.
:::

| Pessoas | Duplas |
|---|---|
| 10 | 45 |
| 1 000 | 499 500 |
| 10 000 | 49 995 000 |

De 1 000 para 10 000 pessoas, a rede ficou 10 vezes maior. As duplas ficaram 100 vezes mais numerosas. Disso saem três consequências:

1. **Quem já é grande cresce mais.** Cada pessoa nova escolhe a rede onde os amigos estão, e com isso deixa essa rede ainda melhor.
2. **Existe um tamanho mínimo**, a *massa crítica*. Abaixo dele, ninguém entra porque não tem ninguém.
3. **Sair custa caro.** Trocar de aplicativo é perder os contatos, as conversas e o costume. Isso se chama **custo de troca**.

Agora dá para responder à pergunta do começo. Escrever outro programa de mensagens é possível. Convencer 450 milhões de pessoas a mudar juntas é que é difícil. O que valia tanto era a rede.

## Da terra à informação {#sociedades}

Toda sociedade usou informação. O que muda é o **recurso principal**, aquele que organiza o trabalho e o poder:

| Sociedade | Recurso principal | Quem sai na frente |
|---|---|---|
| agrária | a terra | quem tem terra e gente para plantar |
| industrial | a energia barata, que move as máquinas | quem tem fábrica |
| da informação | a informação barata, que circula em redes | quem junta, trata e usa a informação |

A última virada veio da eletrônica e das telecomunicações, que deixaram muito barato guardar e transmitir. O sociólogo Manuel Castells descreveu essa fase com cinco características:

::: conceito Sociedade da informação {#sociedade}
representa: A fase em que criar, tratar e transmitir informação puxa a economia e organiza boa parte da vida das pessoas.
letras:
- a informação é a matéria-prima | a tecnologia existe para trabalhar sobre a própria informação
- os efeitos entram em tudo | toda atividade humana usa informação, então toda atividade muda
- a lógica é de rede | o que importa são as ligações, e não só as peças
- a flexibilidade | dá para mudar, desfazer e reorganizar sem começar do zero
- a convergência | tecnologias que eram separadas viram um sistema só
usar: Para explicar por que um setor mudou, ou para classificar um exemplo do enunciado.
condicoes: Ter aparelhos não basta. A expressão fala de um jeito de produzir e de viver. O melhor é usar o plural, **sociedades** da informação: cada país e cada grupo está em um ponto diferente.
reconhecer: “Novo paradigma”, “Castells”, “sociedade em rede”, “sociedade pós-industrial”.
relacoes: O [custo médio](#custo-medio) e o [efeito de rede](#duplas) são o motor econômico dela. A [exclusão digital](#exclusao) é o outro lado.
:::

Um aplicativo de trânsito mostra as cinco de uma vez:

| Característica | No aplicativo de trânsito |
|---|---|
| matéria-prima | a posição de cada celular vira o mapa das ruas cheias |
| entra em tudo | muda a entrega, o táxi e até a escolha de onde morar |
| rede | cada motorista que usa melhora o mapa dos outros |
| flexibilidade | a rota se refaz no meio do caminho |
| convergência | satélite, mapa, telefone e Internet no mesmo aparelho |

## Da informação à inteligência {#inteligencia}

Juntar informação ficou fácil. Transformar isso em uma boa decisão ainda dá trabalho. São quatro degraus, e uma loja mostra cada um:

| Degrau | Na loja |
|---|---|
| dado | 12 |
| informação | restam 12 pacotes de arroz |
| conhecimento | aos sábados, a loja vende uns 40 |
| decisão | comprar mais até sexta-feira |

Por muito tempo, o computador cuidou dos dois primeiros degraus, e uma pessoa cuidava dos outros. Com a **inteligência artificial**, a máquina aprende o padrão com os dados e já propõe a decisão. É por isso que se fala em **sociedade da inteligência**.

O governo do Japão tem um nome para essa fase: *Society 5.0*. A lista dele é caça, agricultura, indústria, informação e, por fim, uma sociedade que liga o mundo físico ao digital para resolver problemas das pessoas. Note que ele a apresenta como uma **meta**, e não como algo que já existe.

E a mudança não chega igual para todo mundo. No Brasil de 2025, 32% de quem usa a Internet já tinha usado inteligência artificial generativa. Na classe A eram 69%. Nas classes D e E, 16%.

## Quem fica de fora {#exclusao}

**Exclusão digital** parece ser só “não ter Internet”. São três perguntas, e um “não” em qualquer uma deixa a pessoa de fora:

1. **Tem acesso?** Existe rede, aparelho e dinheiro para pagar?
2. **Sabe usar?** Consegue procurar, conferir se é verdade e se proteger?
3. **Tira proveito?** O uso vira estudo, trabalho, saúde, direitos?

### O retrato do Brasil

A pesquisa TIC Domicílios de 2025 ouviu pessoas de 10 anos ou mais em todo o país. Olhe duas perguntas dela lado a lado:

![Barras por classe social. Usa a Internet: A 99%, B 95%, C 87%, D e E 74%. Só pelo celular, entre quem usa: A 5%, B 35%, C 67%, D e E 87%](acesso.svg "A primeira pergunta quase iguala as classes. A segunda separa.")

Se você olhar só a primeira, o problema parece quase resolvido. A segunda mostra que o acesso não é o mesmo. Tente escrever um trabalho, montar uma planilha ou programar em uma tela de celular, com um pacote de dados que pode acabar.

Outros números da mesma pesquisa:

- Dos 28 milhões que não usam, 16 milhões têm 60 anos ou mais, e 20 milhões estudaram no máximo até o Fundamental.
- Entre quem usa, 50% conferem se uma informação é verdadeira, 18% já usaram uma fórmula em planilha e 6% já programaram.

A segunda linha é sobre gente que **já está** na Internet. O que falta a ela tem outro nome:

::: conceito Analfabetismo digital {#analfabetismo}
representa: Não conseguir usar a tecnologia para resolver as coisas da própria vida, mesmo com um aparelho na mão.
letras:
- o que falta | habilidade, e não equipamento
- o que a pessoa não consegue | procurar, preencher, conferir, proteger-se
- o que resolve | ensino, ajuda de alguém e telas mais simples
- o que não resolve sozinho | entregar um aparelho
usar: Quando a pessoa tem o aparelho e a rede, e mesmo assim fica de fora.
condicoes: Não é “tudo ou nada”. Quem usa rede social o dia inteiro pode não saber anexar um documento.
reconhecer: “Tem celular, mas não consegue marcar a consulta”, “caiu em um golpe”, “não sabe conferir uma notícia”.
relacoes: É a segunda das três perguntas da [exclusão digital](#exclusao). O contrário dele é o **letramento digital**, nome que aparece na lei.
:::

::: confira
Uma escola recebeu 30 computadores e Internet rápida. Um ano depois, quase ninguém usa a sala. Qual das três perguntas ficou sem resposta, e o que você faria?
resposta:
A primeira foi resolvida: há acesso. Falta a segunda, **saber usar**, e talvez a terceira. Se os professores não sabem o que fazer com a sala na aula deles, ela fica fechada. O próximo passo é formar os professores e escolher um uso concreto, como a pesquisa de uma matéria. Comprar mais 30 computadores não mudaria nada.
:::

### O que a lei diz

| Lei | O que diz sobre o assunto |
|---|---|
| Marco Civil da Internet (12.965, de 2014) | o acesso à Internet é essencial ao exercício da cidadania (art. 7) |
| Lei Geral de Proteção de Dados (13.709, de 2018) | quem usa os dados de alguém tem que cumprir [dez princípios](informatica/etica#lei) |
| Política Nacional de Educação Digital (14.533, de 2023) | quatro eixos: inclusão, escola, capacitação e pesquisa |

Repare que a lei de 2023 cobre as duas primeiras perguntas: rede e equipamento para as escolas, e treino de habilidades para as pessoas.

## A tecnologia não decide sozinha {#determinismo}

“A Internet acabou com as locadoras.” “A inteligência artificial vai acabar com os empregos.” Nessas frases, a tecnologia age sozinha, e as pessoas só assistem. Essa ideia se chama **determinismo tecnológico**, e quem estuda o assunto costuma criticá-la.

A mesma técnica dá resultados diferentes conforme as escolhas de cada lugar: quem paga, quem tem acesso, o que a lei permite, o que se ensina na escola. Boa parte do próprio avanço da eletrônica e das redes veio de decisões de governos.

Por isso, uma boa análise olha os dois lados e pergunta **o que decide** entre eles:

| Assunto | O que pode melhorar | O que pode piorar |
|---|---|---|
| trabalho | a máquina fica com a parte repetitiva | profissões perdem espaço, e o trabalho entra em casa |
| convivência | falar com quem está longe | falar menos com quem está perto |
| privacidade | serviços feitos para você | alguém sabe aonde você vai e o que compra |
| tempo | resolver no celular o que pedia fila | avisos o dia inteiro |

## Como reconhecer na questão {#reconhecer}

| O enunciado fala de | Pense em |
|---|---|
| custo de criar, custo por usuário | [custo médio](#custo-medio) |
| “todo mundo já está lá” | [efeito de rede](#duplas) e custo de troca |
| matéria-prima, rede, convergência | as [cinco características](#sociedade) |
| tem o aparelho e não consegue usar | [analfabetismo digital](#analfabetismo) |
| muita gente com acesso, resultados desiguais | as [três perguntas](#exclusao) |
| “a tecnologia causou”, “é inevitável” | [determinismo](#determinismo), para criticar |

## Exemplos resolvidos {#exemplos}

::: exemplo Quando o curso se paga?
Gravar um curso em vídeo custa R\$ 24 000. Cada estudante a mais custa R\$ 1,50, de servidor e taxa de pagamento. Qual é o custo médio com 500 e com 20 000 estudantes? A partir de quantos ele fica abaixo de R\$ 13,50?
resolucao:
1. **Os dois custos.** O fixo é $F = 24\,000$. O de cada pessoa é $m = 1{,}5$.
2. **Com 500 estudantes:**

   $$ c = \frac{24\,000}{500} + 1{,}5 = 49{,}5 $$

3. **Com 20 000:**

   $$ c = \frac{24\,000}{20\,000} + 1{,}5 = 2{,}7 $$

4. **O limite de R\$ 13,50.** Tire o $m$ dos dois lados e isole o $n$:

   $$ \frac{24\,000}{n} = 13{,}5 - 1{,}5 = 12 $$

   $$ n = \frac{24\,000}{12} = 2\,000 $$

**Confira:** com 2 000 estudantes, $12 + 1{,}5 = 13{,}5$. Acima disso, o custo médio é menor. São R\$ 49,50 com 500 pessoas e R\$ 2,70 com 20 000.
:::

::: exemplo O aplicativo melhor perdeu
Em uma cidade, um aplicativo de mensagens tem 20 000 pessoas. Chega outro, mais rápido e mais bonito, e em um ano junta só 2 000. Explique por que quase ninguém troca, e o que ele poderia fazer.
resolucao:
1. **As duplas do antigo:**

   $$ \begin{aligned} d &= \frac{20\,000 \cdot 19\,999}{2} \\ &= 199\,990\,000 \end{aligned} $$

2. **As duplas do novo:**

   $$ \begin{aligned} d &= \frac{2\,000 \cdot 1\,999}{2} \\ &= 1\,999\,000 \end{aligned} $$

3. **A comparação.** O antigo tem 10 vezes mais gente e 100 vezes mais conversas possíveis. Quem troca ganha rapidez e perde quase todos os contatos.
4. **O custo de troca.** Além dos contatos, ficam para trás as conversas antigas e os grupos.
5. **O que fazer.** Começar por um grupo pequeno em que todos se falam, como uma escola, para chegar à massa crítica ali dentro. Ou conversar com o aplicativo antigo, como o e-mail faz: quem usa um serviço escreve para quem usa outro.

**Confira:** a resposta não diz que o novo é ruim. O enunciado disse que ele é melhor. O que decide é a rede.
:::

::: exemplo A prefeitura põe tudo no aplicativo
Uma cidade tem 40 000 pessoas de 10 anos ou mais, das quais 6 000 têm 60 ou mais. A prefeitura quer marcar consultas **só** por um aplicativo. Use as médias do país: 85% usam a Internet, 54% entre quem tem 60 ou mais, e 65% de quem usa só tem o celular. Quem fica de fora?
resolucao:
1. **Quem não usa a Internet** são $100 - 85 = 15$ em cada 100:

   $$ 0{,}15 \cdot 40\,000 = 6\,000 $$

2. **Entre as pessoas de 60 ou mais**, são $100 - 54 = 46$ em cada 100:

   $$ 0{,}46 \cdot 6\,000 = 2\,760 $$

3. **Quem usa só o celular**, entre os 34 000 que usam:

   $$ 0{,}65 \cdot 34\,000 = 22\,100 $$

4. **A decisão.** Fechar o atendimento comum tira a consulta de umas 6 000 pessoas, e quase metade delas tem 60 ou mais, uma idade em que a consulta costuma fazer mais falta. O aplicativo pode existir, desde que o telefone e o balcão continuem.
5. **O projeto.** Mais da metade da cidade só vai ver a tela do celular. Então ela tem que ser pensada primeiro para ele, com letra grande e pouco uso de dados.

**Confira:** $6\,000 + 34\,000 = 40\,000$. As médias são do país: antes de decidir, a prefeitura deveria medir a própria cidade.
:::

::: exemplo Qual das cinco características?
Classifique cada situação: (a) a geladeira, o relógio e o celular trocam informação entre si; (b) uma loja muda os preços do site várias vezes por dia; (c) uma empresa vive de vender previsões feitas com dados do clima; (d) até a pesca passou a usar aplicativos.
resolucao:
1. **(a) Convergência.** Aparelhos que eram separados passam a funcionar como um sistema só.
2. **(b) Flexibilidade.** O processo é refeito a toda hora, sem recomeçar do zero.
3. **(c) A informação é a matéria-prima.** Entra dado, sai previsão, e é a previsão que se vende.
4. **(d) Os efeitos entram em tudo.** Uma das atividades mais antigas que existem também mudou.
5. **A que faltou** é a lógica de rede. Ela também aparece em (a): o valor está nas ligações entre os aparelhos.

**Confira:** uma situação pode mostrar mais de uma característica. Na prova, escreva a principal e diga o motivo. Sem o motivo, quem corrige não sabe se você entendeu.
:::

::: exemplo Uma resposta escrita
“A tecnologia vai acabar com a desigualdade.” Você concorda? Justifique.
resolucao:
1. **Ache a ideia escondida.** A frase põe a tecnologia como quem age sozinha. É [determinismo](#determinismo).
2. **Dê o lado que apoia.** Copiar informação custa quase nada. Uma aula gravada uma vez pode chegar a milhões de pessoas.
3. **Dê o lado contrário, com um dado.** Nas classes D e E, 87% de quem usa a Internet só tem o celular. Na classe A, são 5%. A mesma aula não chega igual.
4. **Diga o que decide.** Rede paga, equipamento e ensino de habilidades são escolhas de governos, escolas e empresas.
5. **Feche respondendo.** “Discordo em parte. A tecnologia pode diminuir a desigualdade, mas não sozinha: sem acesso e sem habilidade, ela aumenta a vantagem de quem já tinha.”

**Confira:** a resposta tem conceito, argumento a favor, dado contra e conclusão. Uma opinião sem dado, ou um dado sem conclusão, fica pela metade.
:::

## Resumo {#resumo}

- Criar informação custa caro, e copiar custa quase nada: $c = \frac{F}{n} + m$, com $m$ perto de zero.
- Uma rede vale mais quando tem mais gente. As duplas crescem como $\frac{n(n-1)}{2}$.
- Cinco características: matéria-prima, entra em tudo, rede, flexibilidade e convergência.
- Sociedade da inteligência: a máquina passa a propor decisões, e não só a guardar dados.
- Exclusão digital são três perguntas: tem acesso, sabe usar, tira proveito.
- Analfabetismo digital é falta de habilidade, e não de aparelho.
- A tecnologia não decide sozinha. Pergunte quem escolheu e quem ficou de fora.

## Fontes {#fontes}

- Jorge Werthein, [A sociedade da informação e seus desafios](https://www.scielo.br/j/ci/a/rmmLFLLbYsjPrkNrbkrK7VF/?lang=pt), *Ciência da Informação*, v. 29, n. 2, 2000, p. 71–77: a mudança da energia para a informação, as cinco características de Castells, a crítica ao determinismo e as perdas.
- Cetic.br, TIC Domicílios 2025: [principais resultados](https://cetic.br/media/analises/tic_domicilios_2025_principais_resultados.pdf) e [resumo executivo](https://www.cetic.br/media/docs/publicacoes/2/pt-br/20260511173151/tic_domicilios_2025_resumoexecutivo%20pt.pdf), de onde vêm os números do Brasil.
- Cetic.br, [Conectividade significativa](https://cetic.br/pt/publicacao/conectividade-significativa-propostas-para-medicao-e-o-retrato-da-populacao-no-brasil/), 2024: por que ter acesso não basta, e como a exclusão digital repete a exclusão social.
- Hal Varian, [Economics of Information Technology](https://people.ischool.berkeley.edu/~hal/Papers/mattioli/mattioli.html), 2003, em inglês: custo fixo alto, cópia quase de graça, custo de troca e efeito de rede.
- [Marco Civil da Internet](https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l12965.htm), arts. 4 e 7, e [Política Nacional de Educação Digital](https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2023/lei/l14533.htm), arts. 1 a 3.
- Governo do Japão, [Society 5.0](https://www8.cao.go.jp/cstp/english/society5_0/index.html), e Facebook, [o anúncio da compra do WhatsApp](https://about.fb.com/news/2014/02/facebook-to-acquire-whatsapp/), de 2014, em inglês.
- Da bibliografia da matéria, para ir além: Manuel Castells, *A Sociedade em Rede*, Paz e Terra, 2002, e Gilberto Dupas, *Ética e Poder na Sociedade da Informação*, Unesp, 2001.
