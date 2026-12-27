---
de: Informática
assunto: Propriedade intelectual e software
resumo: De quem é um programa, o que a lei protege, o que uma licença permite e por que “está na internet” não quer dizer “é livre”.
conferida: 2026-12-26
---

## Achei este código na internet. Posso usar? {#problema}

Você procura como ler uma planilha e encontra uma função pronta, no repositório público de alguém. Ninguém pediu senha nem dinheiro. Dá para copiar para um site que você vai vender?

Outra: no estágio, à noite, no seu computador, você fez um programinha. Ele é seu ou da empresa?

As respostas que vêm na hora são “está público, então pode” e “eu que escrevi, então é meu”. A primeira está errada. A segunda depende de duas perguntas. No fim da aula você vai responder às duas e dizer em que artigo da lei está a resposta.

Esta aula explica a lei para estudar. Um caso de verdade pede a ajuda de quem trabalha com isso.

## Ser dono do que se copia {#ideia}

Se alguém leva a sua bicicleta, você fica sem ela. Com um programa é diferente: quem copia passa a ter um, e você continua com o seu. Nada sumiu. Mesmo assim, quem passou meses escrevendo pode ficar sem receber nada.

Por isso existe a **propriedade intelectual**, que é o direito sobre o que a mente cria. Quem tem esse direito decide quem pode copiar, mudar e vender.

Ela tem vários ramos. Três aparecem o tempo todo em software, e cada um protege uma coisa **diferente**:

| O que protege | Nome | Como se consegue | Quanto dura |
|---|---|---|---|
| o código, do jeito que foi escrito | **direito de autor** | sozinho, quando o programa é criado | 50 anos |
| uma invenção | **patente** | com um pedido e um exame | 20 anos, contados do pedido |
| o nome e o logotipo | **marca** | com um registro | 10 anos, e dá para renovar |

Quem examina os pedidos de patente e de marca é o INPI, o Instituto Nacional da Propriedade Industrial. Um mesmo aplicativo pode ter o código protegido pelo direito de autor e o nome protegido como marca.

::: cuidado Um programa não vira patente
A lei diz que um programa de computador **em si** não é invenção (Lei 9.279, art. 10). O código é protegido como texto, do mesmo jeito que um livro. O que o INPI examina, com regras próprias, são invenções que **funcionam com a ajuda** de um programa.
:::

## Direito de autor: o texto, e não a ideia {#direito-de-autor}

::: conceito Direito de autor sobre o programa {#autor}
representa: O direito de decidir quem pode copiar, mudar e distribuir um programa. A lei trata o código como uma obra escrita (Lei 9.609, art. 2).
letras:
- o que protege | o código escrito, e nunca a ideia por trás dele
- quem tem | quem criou, ou quem contratou [o trabalho](#trabalho)
- quando começa | na criação, sem precisar de registro
- quanto dura | 50 anos, contados do dia 1º de janeiro do ano seguinte ao da publicação
- o que não acaba | poder dizer que você é quem criou
usar: Sempre que alguém copia, muda, distribui ou vende código que outra pessoa escreveu.
condicoes: Tem que haver cópia do que foi **escrito**. Quem teve a mesma ideia e escreveu o próprio código não copiou nada.
reconhecer: “Quem tem os direitos sobre o programa?”, “é preciso registrar?”, “por quanto tempo?”.
relacoes: Um livro tem o mesmo tipo de proteção, por mais tempo: 70 anos depois da morte do autor. A [licença](#licenca) é como o dono deixa outras pessoas usarem.
:::

### Por que a ideia fica de fora

Imagine que a primeira pessoa a fazer um programa de mensagens ficasse dona da ideia “trocar mensagens pelo celular”. Ninguém mais poderia fazer outro, nem melhor, nem mais barato.

Por isso a lei deixa de fora as ideias, os métodos e os conceitos matemáticos (Lei 9.610, art. 8). Para quem programa, isso tem um efeito prático: o **algoritmo** da busca binária é de todos, e o **código** de busca binária que você escreveu é seu.

### Dois lados do mesmo direito

| Lado | O que inclui | Dá para vender? |
|---|---|---|
| **patrimonial**, o do dinheiro | copiar, mudar, distribuir, vender | sim |
| **moral**, o da pessoa | ser reconhecido como autor, e impedir mudanças que prejudiquem a sua reputação | não |

Em um livro, o lado moral tem mais partes. Em um programa, a lei deixou só essas duas. Faz sentido: um programa precisa ser consertado e mudado o tempo todo, muitas vezes por quem não o escreveu.

### Precisa registrar? {#registro}

Não. O direito nasce junto com o programa. O registro no INPI é uma escolha, e serve de **prova**: se um dia houver uma briga na Justiça sobre quem escreveu, existe um documento.

O código fica guardado com você. O INPI recebe só um **resumo digital** dele, o *hash*: uma conta que transforma um arquivo de qualquer tamanho em um texto curto, de tamanho fixo. Mude uma letra, e o resumo muda inteiro:

```python
from hashlib import sha256

def resumo(texto):
    conta = sha256(texto.encode())
    # só o começo, para caber na tela
    return conta.hexdigest()[:16]

print(resumo("print('oi')"))
print(resumo("print('Oi')"))
```
```saida
a5679aef045083f2
26f99c90d86887ba
```

Quem guardou o arquivo refaz a conta e mostra que o resumo é o mesmo do certificado. Por isso ele tem que ser guardado sem **nenhuma** mudança: com uma letra a mais, a prova não serve. O mesmo resumo é a peça central das [moedas digitais](informatica/moedas#corrente).

## O programa feito no trabalho {#trabalho}

O programa feito **por causa** do trabalho é de quem contratou, e não de quem escreveu. O pagamento é o salário combinado. A regra está no art. 4 da Lei 9.609 e vale para quem tem emprego, trabalha em órgão público, presta serviço, tem bolsa ou faz **estágio**.

A razão é que o programa é o próprio serviço contratado. Quem constrói uma casa também não fica dono dela.

Para o programa ser seu, as duas respostas têm que ser “não”:

1. Ele tem **relação com o contrato**?
2. Você **usou algo da empresa**, como computador, material, informação ou segredo?

![Duas perguntas. Se tem a ver com o contrato, é de quem contratou. Se não tem, mas usou algo da empresa, depende do caso. Se não usou nada, é seu](de-quem-e.svg "Só o caminho dos dois “não” garante que o programa é seu.")

::: cuidado O contrato pode mudar a regra
A lei vale “salvo estipulação em contrário”, ou seja, se o contrato não disser outra coisa. Leia essa parte antes de assinar, e antes de começar em casa um projeto parecido com o do trabalho.
:::

## Licença: a permissão por escrito {#licenca}

Se todo código nasce protegido, como tanta gente usa o código dos outros? Com uma **licença**: um texto em que o dono diz o que você pode fazer, e com que condições. A lei brasileira manda que o uso de um programa tenha um contrato de licença (Lei 9.609, art. 9). Quem “compra” um programa pronto não vira dono dele. Recebe uma licença para usar.

::: cuidado Sem licença não quer dizer livre
Quer dizer o contrário: ninguém recebeu permissão. No GitHub, os termos do site deixam você **ver** um repositório público e fazer um *fork* dele. Copiar o código para o seu projeto já é outra coisa. Se precisa dele, peça ao dono que inclua uma licença.
:::

### Código aberto e software livre {#livre}

Algumas licenças dão a permissão de antemão, para qualquer pessoa. Quem define essas licenças são duas organizações. A Free Software Foundation fala em **software livre** e em quatro liberdades: usar para o que quiser, estudar e mudar, passar adiante, e passar adiante a sua versão mudada. A Open Source Initiative fala em **código aberto**, e tem uma lista de dez critérios.

“Livre” aqui é de **liberdade**, e não de preço. Dá para vender software livre.

::: conceito Licença de código aberto {#aberta}
representa: Um texto que acompanha o código, quase sempre em um arquivo chamado `LICENSE`, e dá a mesma permissão a qualquer pessoa.
letras:
- quem dá | o dono dos direitos, e só ele
- o que permite | usar, estudar, mudar, distribuir e vender
- o que exige | muda de licença para licença, como mostra a tabela abaixo
- o que não dá | garantia: se o programa falhar, o autor não responde por isso
usar: Antes de pôr no seu projeto uma biblioteca, um trecho de código, um ícone ou uma fonte.
condicoes: A permissão só vale para quem cumpre o que ela exige.
reconhecer: “Pode usar em um produto pago?”, “precisa divulgar o código?”, “copyleft”.
relacoes: Não tira o [direito de autor](#autor) de ninguém. A licença só funciona porque existe um dono que pode dar a permissão.
:::

As mais comuns, da que pede menos para a que pede mais:

| Licença | Pode vender? | O que ela exige |
|---|---|---|
| MIT | sim | manter o aviso com o nome do autor e o texto da licença |
| Apache 2.0 | sim | o mesmo, e dizer o que você mudou |
| LGPL 3 | sim | abrir o código da **biblioteca** e das suas mudanças nela, mas não o do programa que só a usa |
| GPL 3 | sim | ao distribuir, abrir o código do programa **inteiro**, com a mesma licença |
| AGPL 3 | sim | o mesmo da GPL, e também quando uma versão modificada funciona como um site |

As duas primeiras são **permissivas**. As outras têm **copyleft**: quem recebeu a liberdade tem que passá-la adiante. O que muda entre elas é até onde essa obrigação chega.

Repare na palavra **distribuir**. Quem usa um site não recebe uma cópia do programa que roda no servidor, então a GPL não obriga a abrir nada. A AGPL foi escrita para esse caso.

::: confira
Uma pessoa usa um aplicativo de lista de compras, gosta, e faz outro com as mesmas funções. Escreve todo o código sozinha. Ela copiou o programa?
resposta:
Não. O que ela aproveitou foi a ideia, que não é protegida. A lei ainda diz que dois programas podem se parecer porque fazem a mesma tarefa (Lei 9.609, art. 6). Seria diferente se ela tivesse copiado trechos do código ou os desenhos das telas. E usar o mesmo nome ou logotipo seria um problema de **marca**.
:::

## O que dá para fazer sem pedir {#sem-pedir}

O art. 6 da Lei 9.609 lista quatro situações que não ofendem o direito de ninguém:

- fazer **uma** cópia de segurança do programa que você comprou;
- citar um trecho para **ensinar**, dizendo qual é o programa e quem é o dono;
- fazer um programa parecido porque a tarefa obriga: duas calculadoras têm que somar igual;
- juntar o programa a um sistema seu, se isso for tecnicamente indispensável, sem mudar o essencial dele e só para o seu uso.

Violar os direitos de quem criou é crime (art. 12). A pena é detenção de seis meses a dois anos, ou multa. Para quem copia para vender, sobe para reclusão de um a quatro anos, e multa.

## Como reconhecer na questão {#reconhecer}

| O enunciado fala de | Pense em |
|---|---|
| código copiado, prazo, registro | [direito de autor](#autor) |
| nome ou logotipo parecido | marca |
| invenção, aparelho | patente, lembrando que programa em si não é invenção |
| empregado, estágio, bolsa | as [duas perguntas](#trabalho) |
| biblioteca dentro de um produto | a [licença](#aberta) dela, e se há distribuição |
| “teve a mesma ideia”, “faz a mesma coisa” | a ideia é livre, só o texto é protegido |

## Exemplos resolvidos {#exemplos}

::: exemplo Três programas de um estágio
Uma pessoa faz estágio em uma loja virtual, para cuidar do site. Nesse tempo ela escreve três programas: o carrinho de compras da loja; um jogo da memória, em casa, no próprio computador; e um comparador de preços, também em casa, que usa a lista de fornecedores da loja. De quem é cada um?
resolucao:
1. **A regra.** O estágio segue a mesma regra do emprego.
2. **O carrinho** é o serviço contratado. É da loja.
3. **O jogo.** Tem relação com o contrato? Não. Usou algo da empresa? Não. É dela.
4. **O comparador.** A segunda resposta é “sim”: ele usa uma informação da empresa. E a primeira é duvidosa, porque preços de loja são assunto do trabalho. A lei já não garante que seja dela.
5. **A resposta completa** diz qual das duas perguntas decidiu cada caso. Só “é da empresa” não mostra que você conhece a regra.
:::

::: exemplo Um aplicativo com três peças
Você vai vender um aplicativo de celular sem mostrar o código. Ele usa uma biblioteca com licença MIT, outra com GPL 3 e um trecho copiado de um repositório sem licença. O que precisa mudar?
resolucao:
1. **A biblioteca MIT** pode ficar. Inclua no aplicativo o aviso com o nome do autor e o texto da licença.
2. **A biblioteca GPL.** Quem instala o aplicativo recebe uma cópia dele. Isso é **distribuir**, e a GPL passa a exigir o código do aplicativo inteiro. Não combina com código fechado.
3. **O trecho sem licença** não pode ficar. Ninguém deu permissão.
4. **As saídas.** No lugar da GPL, uma biblioteca de licença permissiva, ou um acordo à parte com o dono dela. No lugar do trecho, código seu: a ideia dele é livre.

Há ainda outro caminho: aceitar a GPL, abrir o código e vender assim mesmo. Isso é permitido.
:::

::: exemplo Até quando vale?
Um programa foi publicado em 2010. Um livro saiu no mesmo ano, e quem o escreveu morreu em 2015. Quando cada um deixa de ter a proteção do lado patrimonial?
resolucao:
1. **O programa.** São 50 anos, contados de 1º de janeiro do ano seguinte ao da **publicação**. A conta começa em 2011:

   $$ 2011 + 50 = 2061 $$

   Vale até o fim de 2060.
2. **O livro.** São 70 anos, contados de 1º de janeiro do ano seguinte ao da **morte** do autor. A conta começa em 2016:

   $$ 2016 + 70 = 2086 $$

   Vale até o fim de 2085.
3. **O que não trocar.** São duas diferenças: o número de anos, e o acontecimento que dá a largada.

Depois disso, a obra está em **domínio público**: qualquer pessoa pode copiar e vender. A autoria não muda: continua sendo de quem criou.
:::

## Resumo {#resumo}

- A lei protege o código escrito. A ideia, o método e a conta são de todos.
- O direito nasce com o programa. O registro no INPI é uma prova, e não uma condição.
- Programa: 50 anos da publicação. Livro: 70 anos da morte do autor.
- O que você faz por causa do trabalho é de quem contratou, e isso inclui o estágio.
- Sem licença, não pode usar. Com licença, cumpra o que ela exige.
- MIT e Apache pedem pouco. GPL e AGPL pedem que o código continue aberto.

## Fontes {#fontes}

- [Lei 9.609, de 1998](https://www.planalto.gov.br/ccivil_03/leis/l9609.htm), a Lei do Software: arts. 2 (autoria, prazo e registro), 4 (o programa feito no trabalho), 6 (o que não ofende), 9 (a licença) e 12 (as penas).
- [Lei 9.610, de 1998](https://www.planalto.gov.br/ccivil_03/leis/l9610.htm), a Lei de Direitos Autorais: arts. 8 (o que fica de fora), 24 e 27 (o lado moral) e 41 (o prazo do livro).
- [Lei 9.279, de 1996](https://www.planalto.gov.br/ccivil_03/leis/l9279.htm), a Lei da Propriedade Industrial: arts. 10 (programa em si não é invenção), 40 (prazo da patente), 122, 129 e 133 (marca).
- INPI: [guia básico](https://www.gov.br/inpi/pt-br/servicos/programas-de-computador/guia-basico) e [perguntas frequentes](https://www.gov.br/inpi/pt-br/acesso-a-informacao/perguntas-frequentes/programas-de-computador) sobre o registro de programas, com os prazos e os custos de hoje.
- Choose a License, do GitHub: [comparação das licenças](https://choosealicense.com/licenses/) e [o que acontece sem licença](https://choosealicense.com/no-permission/).
- Projeto GNU, [O que é o software livre?](https://www.gnu.org/philosophy/free-sw.pt-br.html), em português, e Open Source Initiative, [The Open Source Definition](https://opensource.org/osd).
