---
de: Informática
assunto: Moedas digitais e desafios da computação
resumo: Como uma moeda funciona sem um banco no meio, da assinatura à mineração, e os seis grandes problemas que a computação tem pela frente.
conferida: 2026-12-26
---

## Por que não dá para copiar dinheiro? {#problema}

Você manda uma foto para dez pessoas. Todas ficam com ela, e você também. Agora troque a foto por uma “moeda” digital. Se ela é só um arquivo, o que impede você de mandar a mesma moeda para dez pessoas?

Com dinheiro de papel isso não acontece, porque a nota sai da sua mão. No Pix, quem cuida disso é o banco: ele anota que o seu saldo diminuiu.

Em 2008, um texto de nove páginas, assinado com o nome Satoshi Nakamoto, propôs um dinheiro digital **sem banco nenhum**. É o Bitcoin. Nesta aula você monta a ideia peça por peça, e roda em Python a parte mais famosa, a mineração.

A aula explica como a coisa funciona. Ela não diz se vale a pena comprar.

## Quem anota os pagamentos? {#livro}

Dinheiro digital é, no fundo, uma **lista de pagamentos**. Quem tem a lista inteira, desde o começo, sabe quanto cada pessoa tem. No banco, a lista fica com ele. Sem banco, a saída é dar uma cópia para todo mundo. E aí aparece o problema de verdade.

Ana tem 10 e assina **dois** pagamentos de 10, um para Bia e um para Caio. Cada cópia da lista recusa o que não tem saldo. Mas os recados chegam em ordens diferentes:

```python
def aplicar(lista):
    saldo = {"Ana": 10,
             "Bia": 0, "Caio": 0}
    for de, para, valor in lista:
        if saldo[de] >= valor:
            saldo[de] -= valor
            saldo[para] += valor
    return saldo

p1 = ("Ana", "Bia", 10)
p2 = ("Ana", "Caio", 10)
print(aplicar([p1, p2]))
print(aplicar([p2, p1]))
```
```saida
{'Ana': 0, 'Bia': 10, 'Caio': 0}
{'Ana': 0, 'Bia': 0, 'Caio': 10}
```

As duas cópias são honestas e seguem a mesma regra. Mesmo assim, uma diz que o dinheiro é da Bia, e a outra, que é do Caio. O que falta é todo mundo concordar com **a ordem**.

::: conceito Gasto duplo {#gasto-duplo}
representa: Usar o mesmo dinheiro digital em dois pagamentos.
letras:
- por que existe | um arquivo se copia, e uma nota de papel não
- como o banco resolve | uma lista só, e o banco decide a ordem
- como o Bitcoin resolve | muitas cópias da lista, e uma regra para concordar com a ordem
usar: Para explicar que problema uma moeda digital tem que resolver antes de qualquer outro.
condicoes: Só aparece quando não há alguém em quem todos confiam. Com um banco no meio, o problema já está resolvido.
reconhecer: “Por que não basta um arquivo?”, “para que serve a blockchain?”.
relacoes: A [assinatura](#assinatura) não resolve sozinha: Ana assinou os dois pagamentos, e as duas assinaturas são verdadeiras.
:::

São três peças: a **assinatura** diz quem pagou, a **corrente** mostra se alguém mexeu na lista, e a **prova de trabalho** decide a ordem.

## Peça 1: a assinatura {#assinatura}

Cada pessoa tem um par de números. A **chave privada** fica em segredo, e com ela se assina. A **chave pública** pode ser mostrada, e com ela qualquer um confere. Veja com números pequenos, usando [potência em módulo](discreta/modular#potencias):

```python
N = 3233     # todos sabem
PUB = 17     # pública: todos sabem
PRIV = 2753  # privada: só da Ana

def assinar(recado):
    return pow(recado, PRIV, N)

def conferir(recado, assinatura):
    volta = pow(assinatura, PUB, N)
    return volta == recado

recado = 1234   # "Ana paga 5 a Bia"
assinatura = assinar(recado)
print(assinatura)
print(conferir(recado, assinatura))
print(conferir(1235, assinatura))
```
```saida
1512
True
False
```

Uma chave desfaz o que a outra fez. Se alguém mudar o recado, a conta não volta. No Bitcoin a matemática é outra, com curvas, e a chave privada tem 256 bits. A ideia é a mesma.

Disso saem duas consequências práticas. Quem não tem a sua chave não paga no seu nome. E, se você perder a chave, **ninguém** recupera o dinheiro: não há gerente para ligar.

## Peça 2: a corrente de blocos {#corrente}

Como saber se alguém mudou uma linha antiga? Com o [resumo digital](informatica/software#registro), o *hash*: uma conta que transforma qualquer texto em um código curto, e que muda inteira se uma letra mudar. O truque é pôr, em cada bloco, o resumo do bloco **anterior**:

![Três blocos em fila. Cada um guarda o resumo do anterior e o seu pagamento, e uma seta liga cada bloco ao de trás](corrente.svg "Cada bloco aponta para o anterior pelo resumo dele.")

```python
from hashlib import sha256

def resumo(texto):
    conta = sha256(texto.encode())
    return conta.hexdigest()[:8]

def montar(pagamentos):
    corrente = []
    ultimo = "00000000"
    for p in pagamentos:
        ultimo = resumo(ultimo + p)
        corrente.append(ultimo)
    return corrente

lista = ["Ana recebe 10",
         "Ana paga 5 a Bia",
         "Bia paga 2 a Caio"]
print(*montar(lista))
lista[1] = "Ana paga 1 a Bia"
print(*montar(lista))
```
```saida
62b468d6 b95763db 5790adb6
62b468d6 0c13c23d 2f4acab9
```

Só o segundo pagamento mudou, e o terceiro resumo mudou junto. Quem guardou o **último** resumo descobre qualquer mudança em toda a história.

::: conceito Blockchain, a corrente de blocos {#blockchain}
representa: Uma lista de blocos em que cada um guarda o resumo do anterior. Mexer em um bloco estraga todos os que vêm depois.
letras:
- bloco | um grupo de pagamentos, com a hora e o resumo do bloco de trás
- resumo, ou hash | o código curto que identifica o conteúdo
- cópias | cada computador da rede guarda a lista inteira
usar: Quando várias partes precisam da mesma lista, só se acrescenta, e **ninguém** confia em um dono só.
condicoes: A corrente **mostra** a mudança, e não a impede. Também não garante que o dado era verdadeiro quando entrou.
reconhecer: “Registro distribuído”, “imutável”, “sem intermediário”.
relacoes: Por dentro, é uma [lista encadeada](aed/listas#lista) em que a seta é o resumo do nó anterior. A [prova de trabalho](#tentativas) é o que torna caro refazer tudo.
:::

::: cuidado Quase sempre, um banco de dados comum resolve
Se existe uma empresa ou um órgão em que todos confiam, uma tabela com histórico faz o mesmo serviço, mais rápido e mais barato. Pergunte primeiro: **quem** não confia em **quem**?
:::

## Peça 3: a prova de trabalho {#trabalho}

Falta tapar um buraco. Refazer resumos é rápido, então quem mudou uma linha poderia refazer o resto da corrente em um segundo. A solução é deixar cada bloco **caro de fazer e barato de conferir**.

A regra: o resumo do bloco tem que começar com uma certa quantidade de zeros. Como não dá para prever o resumo, só resta tentar. Você põe um número no fim do bloco e testa 0, 1, 2, 3…

```python
from hashlib import sha256

def resumo(texto):
    conta = sha256(texto.encode())
    return conta.hexdigest()

def minerar(bloco, zeros):
    n = 0
    while True:
        r = resumo(f"{bloco};{n}")
        if r.startswith("0" * zeros):
            return n + 1, r[:8]
        n += 1

bloco = "Ana paga 5 a Bia"
for z in (1, 2, 3, 4):
    print(z, *minerar(bloco, z))
```
```saida
1 7 09b3d298
2 871 00282c0f
3 3879 0008826d
4 57930 000066f4
```

A segunda coluna é a quantidade de tentativas. Achar o número certo custou 57 930 contas. **Conferir** custa uma. Cada letra do resumo pode ser uma de 16, de 0 a f, então a chance de sair zero é de 1 em 16:

::: formula Tentativas até achar um bloco {#tentativas}
$$ T = 16^z $$
representa: Quantas tentativas são necessárias, em média, para o resumo começar com $z$ zeros.
letras:
- $T$ | média de tentativas
- $z$ | quantidade de zeros exigidos, com o resumo escrito em base 16
usar: Para calcular quanto trabalho a rede exige, ou quanto tempo uma máquina levaria.
condicoes: É uma **média**. Pode sair na primeira tentativa ou demorar muito mais, e as tentativas que falharam não deixam a próxima mais fácil.
reconhecer: “Mineração”, “nonce”, “dificuldade”.
relacoes: Cada zero a mais multiplica o trabalho por 16. É um crescimento [exponencial](algoritmos/complexidade#notacao-o).
:::

Quem acha o bloco recebe bitcoins novos, mais as taxas dos pagamentos. Daí o nome **mineração**. A cada 2 016 blocos, a rede ajusta a dificuldade para sair um bloco a cada 10 minutos, em média. E a cada 210 000 blocos o prêmio cai pela metade: começou em 50 e está em 3,125.

## Qual corrente vale? {#consenso}

Às vezes, duas pessoas acham um bloco quase ao mesmo tempo, e a rede fica com duas versões. A regra é curta: **vale a corrente com mais trabalho**, que costuma ser a mais comprida. Quando sai o próximo bloco, um dos lados passa à frente, e o outro é abandonado.

![Uma corrente que se divide em duas. A de cima tem mais blocos e vale. A de baixo parou e foi abandonada](bifurcacao.svg "A rede segue o lado que cresceu mais.")

Agora dá para ver por que é difícil desfazer um pagamento. Ana paga à Bia, recebe o produto e tenta criar outra corrente em que esse pagamento não existe. Ela precisa refazer o bloco, e todos os que vieram depois, **mais rápido que o resto do mundo**. O artigo original calcula a chance de ela conseguir:

| Blocos depois do pagamento | Se ela tem 10% da força da rede | Se tem 30% |
|---|---|---|
| 1 | 20,5% | 62,8% |
| 5 | 0,09% | 17,7% |
| 10 | 0,0001% | 4,2% |

É por isso que lojas esperam alguns blocos antes de entregar algo caro. E é por isso que a segurança depende de ninguém ter mais da **metade** da força. Quem passa da metade sempre alcança, e pode desfazer os **próprios** pagamentos. Isso se chama ataque de 51%. Gastar as moedas dos outros continua impossível, porque faltam as chaves.

Existe outro jeito de escolher quem faz o bloco. Na **prova de participação**, o sorteio é entre quem deixou moedas presas como garantia, e quem trapaceia perde a garantia. A rede Ethereum trocou de sistema em 2022, e o consumo de energia dela caiu mais de 99,9%.

## Que dinheiro é esse? {#tipos}

“Moeda digital” virou nome de coisas muito diferentes. A pergunta que separa é **quem garante o valor**:

| Tipo | Quem garante | Exemplo |
|---|---|---|
| dinheiro em papel | o banco central | uma nota de R\$ 10 |
| dinheiro no banco | o seu banco, vigiado pelo banco central | o saldo que o Pix move |
| criptomoeda | ninguém: as regras do programa e quem as segue | bitcoin |
| moeda estável, ou *stablecoin* | uma empresa, que guarda dólares e promete trocar | fichas que valem 1 dólar |
| moeda digital de banco central | o banco central | projetos em teste em vários países |

::: confira
O Pix é uma moeda digital, como o bitcoin?
resposta:
Não. O Pix é um **meio de pagamento**: um jeito rápido de mover reais que já estão em uma conta. Quem anota é o banco, e a moeda continua sendo o real. O bitcoin é outra moeda, com outra lista e sem banco. Os dois só têm em comum aparecerem na tela do celular.
:::

No Brasil, o Banco Central testou a sua moeda digital, o **Drex**. No fim de 2025, a plataforma de testes com blockchain foi desligada, e o projeto passou a cuidar de garantias entre instituições. Até esta revisão, não há um real digital aberto ao público. É um assunto que muda: confira antes de uma prova.

## A lei e os limites {#lei}

A Lei 14.478, de 2022, chama esse grupo de **ativo virtual**: uma representação digital de valor, que se negocia por meios eletrônicos e serve para pagar ou investir. Ela deixa de fora o real, as moedas de outros países e os pontos de programas de fidelidade.

Quem compra, vende ou guarda ativos virtuais **para outras pessoas** precisa de autorização do Banco Central, com regras que valem desde fevereiro de 2026. E o golpe com ativo virtual tem crime próprio: reclusão de quatro a oito anos e multa (Código Penal, art. 171-A).

| Limite | Por quê |
|---|---|
| energia | a rede do Bitcoin gasta uns 138 TWh por ano, perto de 0,5% da eletricidade do mundo |
| erro sem volta | não há quem desfaça um envio para o endereço errado |
| chave perdida | sem a chave, o valor fica parado para sempre |
| preço | sobe e desce muito em pouco tempo, e atrapalha o uso como dinheiro |
| velocidade | um bloco a cada 10 minutos, com espaço limitado |

::: cuidado Lucro garantido não existe
“Rendimento fixo de 5% ao mês com cripto” é uma frase típica de golpe. Quem promete lucro certo com algo que varia tanto está escondendo de onde vem o dinheiro. Muitas vezes, ele vem de quem entrou depois.
:::

## Os grandes desafios da computação {#desafios}

As moedas digitais são um exemplo de tema que mistura técnica, lei e sociedade. Há outros. De tempos em tempos, a SBC reúne pesquisadores para escolher os problemas que a área deve atacar nos próximos dez anos. A primeira lista brasileira saiu em 2006. A de **2025 a 2035** tem seis:

| Desafio | A pergunta por trás |
|---|---|
| inteligência artificial responsável | como ter os benefícios sem espalhar injustiça e erro? |
| cibersegurança | como proteger tudo o que está ligado, com ataques que também usam inteligência artificial? |
| tecnologias quânticas | como construir e usar um tipo novo de computador e de rede? |
| Internet para todos | como dar acesso que sirva de verdade? |
| computação sustentável | como fazer mais gastando menos energia e menos material? |
| ecossistemas éticos e inclusivos | como criar tecnologia com quem vai usá-la, e contra a desinformação? |

Eles se cruzam com o que você já estudou:

- **O computador quântico ameaça a peça 1.** Um que fosse grande o bastante descobriria a chave privada a partir da pública, nas assinaturas de hoje. Isso vale para o Bitcoin e para os bancos. Por isso já se preparam métodos novos, resistentes a ele.
- **A energia não é só das moedas.** Computadores e redes gastam de 5% a 6% da eletricidade do mundo, segundo o mesmo documento, e a inteligência artificial puxa esse número para cima.
- **Internet para todos** é a discussão das [três perguntas](informatica/sociedade#exclusao): acesso, habilidade e proveito.
- **Falta gente.** Só em cibersegurança, a estimativa para o Brasil em 2024 era de 140 a 750 mil profissionais a menos do que o necessário.

## Como reconhecer na questão {#reconhecer}

| O enunciado fala de | Pense em |
|---|---|
| a mesma moeda usada duas vezes | [gasto duplo](#gasto-duplo) |
| chave privada, quem pagou | [assinatura](#assinatura) |
| “imutável”, resumo do bloco anterior | [corrente de blocos](#blockchain) |
| zeros no começo, tentativas, mineração | [prova de trabalho](#tentativas) |
| duas versões da lista | vale a que tem [mais trabalho](#consenso) |
| Pix, stablecoin, Drex, bitcoin | [quem garante](#tipos) o valor |
| “próximos dez anos”, SBC | os [seis desafios](#desafios) |

## Exemplos resolvidos {#exemplos}

::: exemplo Quanto cada pessoa tem?
Dudu começa com 20. A lista tem, nesta ordem: Dudu paga 12 a Eva; Eva paga 5 a Gil; Dudu paga 10 a Gil; Gil paga 3 a Dudu. Que pagamento é recusado, e com quanto cada pessoa fica?
resolucao:
1. **Comece com** Dudu 20, Eva 0, Gil 0.
2. **Dudu paga 12 a Eva.** Dudu 8, Eva 12.
3. **Eva paga 5 a Gil.** Eva 7, Gil 5.
4. **Dudu paga 10 a Gil.** Ele só tem 8. **Recusado.**
5. **Gil paga 3 a Dudu.** Gil 2, Dudu 11.

**Confira:** $11 + 7 + 2 = 20$. Pagamento nenhum cria dinheiro. Se o último viesse antes, Dudu teria 11, e o de 10 passaria. A ordem muda tudo.
:::

::: exemplo Quanto tempo para minerar?
Uma máquina testa 1 milhão de resumos por segundo. Quanto ela leva, em média, para achar um que comece com 5 zeros? E com 8?
resolucao:
1. **Com 5 zeros:**

   $$ 16^5 = 1\,048\,576 $$

   A 1 milhão por segundo, dá cerca de **1 segundo**.
2. **Com 8 zeros:**

   $$ 16^8 = 4\,294\,967\,296 $$

   São uns 4 295 segundos, ou **72 minutos**.
3. **O que aconteceu.** Três zeros a mais multiplicam por $16^3 = 4\,096$.

**Confira:** $1{,}048576 \cdot 4\,096 \approx 4\,295$. E são médias: em uma vez a máquina pode achar em 10 minutos, e em outra, em 3 horas.
:::

::: exemplo Mudaram um pagamento antigo
A corrente tem 1 000 blocos. Alguém com 10% da força da rede quer mudar um pagamento do bloco 995. Quantos blocos precisa refazer? A chance é alta?
resolucao:
1. **O bloco mudado** é o 995. O resumo dele muda.
2. **Os seguintes** guardam o resumo do anterior. De 996 a 1 000, todos param de valer. São 5.
3. **A conta:** $1 + 5 = 6$ blocos para refazer.
4. **E a rede não para.** Enquanto a pessoa refaz os seis, os outros 90% continuam criando blocos novos.
5. **A chance.** São 5 blocos depois do pagamento, com 10% da força. É a linha do meio da [tabela](#consenso): 0,09%, menos de 1 em 1 000.

**Confira:** com 30% da força, seriam 17,7%. O que protege não é a matemática ser impossível, e sim ser cara demais.
:::

::: exemplo Quantos bitcoins vão existir?
O prêmio começa em 50 por bloco e cai pela metade a cada 210 000 blocos. Some tudo.
resolucao:
1. **O primeiro período:** $210\,000 \cdot 50 = 10\,500\,000$.
2. **Os seguintes** valem metade, um quarto, um oitavo… do primeiro:

   $$ 1 + \frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \ldots = 2 $$

3. **O total:**

   $$ 10\,500\,000 \cdot 2 = 21\,000\,000 $$

4. **Quanto falta?** Depois de quatro períodos, já saíram $\frac{15}{16}$ do total, ou 93,75%. O resto leva mais de cem anos.

**Confira:** $1 + \frac{1}{2} + \frac{1}{4} + \frac{1}{8} = \frac{15}{8}$, e $\frac{15}{8}$ é $\frac{15}{16}$ de 2. Como o prêmio é arredondado para baixo, o total real fica um pouco abaixo de 21 milhões.
:::

::: exemplo Precisa de blockchain?
Diga se uma corrente de blocos ajuda: (a) as notas de uma escola; (b) um registro que cinco países rivais querem dividir; (c) a lista de compras de uma família; (d) provar que um documento existia em certa data.
resolucao:
1. **A pergunta** é a mesma: há um dono em quem todos confiam?
2. **(a) Não.** A escola é a dona das notas. Um banco de dados com histórico e cópia de segurança resolve.
3. **(b) Pode ajudar.** Nenhum país aceita que a lista fique com outro. Cada um guarda a sua cópia, e ninguém muda o passado sem ser visto.
4. **(c) Não.** Uma folha na geladeira.
5. **(d) Ajuda.** Guarda-se o **resumo** do documento em um bloco. Mais tarde, quem tiver o arquivo refaz a conta. O documento em si não precisa aparecer.

**Confira:** a letra (b) tem “rivais”, e essa é a palavra que decide. Nas letras (a) e (c), a tecnologia só complicaria.
:::

## Resumo {#resumo}

- Gasto duplo é usar a mesma moeda digital duas vezes. O banco resolve com uma lista só dele.
- A assinatura prova quem pagou. A chave privada perdida não volta.
- Em uma corrente de blocos, mudar um bloco estraga todos os seguintes.
- A prova de trabalho deixa cada bloco caro de fazer e barato de conferir: $16^z$ tentativas, em média.
- Vale a corrente com mais trabalho. O risco é alguém ter mais da metade da força.
- Pix move reais. Criptomoeda não tem quem garanta. A estável depende de uma empresa.
- Os desafios da SBC até 2035: inteligência artificial, segurança, quântica, Internet para todos, energia e inclusão.

## Fontes {#fontes}

- Satoshi Nakamoto, [Bitcoin: A Peer-to-Peer Electronic Cash System](https://bitcoin.org/bitcoin.pdf), 2008, em inglês: o gasto duplo, a corrente, a prova de trabalho e, na seção 11, a conta das chances.
- Bitcoin.org, [guia de quem programa](https://developer.bitcoin.org/devguide/block_chain.html) e [o que é preciso saber](https://bitcoin.org/en/you-need-to-know), em inglês: a dificuldade, o prêmio, os riscos.
- Arvind Narayanan e outros, [Bitcoin and Cryptocurrency Technologies](https://bitcoinbook.cs.princeton.edu/), Princeton, em inglês, com rascunho gratuito: os caps. 1 e 2 são a melhor continuação desta aula.
- Banco da Inglaterra, [o que é dinheiro](https://www.bankofengland.co.uk/explainers/what-is-money) e [o que são stablecoins](https://www.bankofengland.co.uk/explainers/what-are-stablecoins-and-how-do-they-work), em inglês.
- [Lei 14.478](https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2022/lei/l14478.htm), de 2022, arts. 2 e 3, e [Código Penal](https://www.planalto.gov.br/ccivil_03/decreto-lei/del2848compilado.htm), art. 171-A. As regras para as empresas estão nas Resoluções 519 e 520 do Banco Central, de 2025.
- Sobre o Drex: [TCU](https://portal.tcu.gov.br/imprensa/noticias/drex-criacao-do-real-digital-pelo-bc-e-avaliada-pelo-tcu) e [Exame](https://exame.com/future-of-money/o-que-vai-acontecer-com-o-drex-em-2026-mudancas-nova-fase-projeto/).
- Energia: Universidade de Cambridge, [estudo de 2025](https://www.jbs.cam.ac.uk/2025/cambridge-study-sustainable-energy-rising-in-bitcoin-mining/) sobre o Bitcoin, e [Ethereum](https://ethereum.org/energy-consumption/), em inglês.
- SBC, [Grandes Desafios da Computação 2025–2035](https://books-sol.sbc.org.br/index.php/sbc/catalog/book/164), Resumo Executivo, 2025.
