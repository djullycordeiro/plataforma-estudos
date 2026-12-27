---
de: AED
assunto: TAD
resumo: O que é um tipo abstrato de dados, como projetar um a partir de um enunciado e como justificar a estrutura escolhida.
conferida: 2026-12-26
---

## Trocar o motor sem reaprender a dirigir {#problema}

Quem sabe dirigir usa o volante, os pedais e a marcha. Se o carro troca o motor a gasolina por um elétrico, a pessoa continua dirigindo do mesmo jeito. O que ela conhece são os **controles**. O que está debaixo do capô pode mudar.

Um programa grande precisa da mesma separação. Imagine que dez partes de um sistema guardam a lista de quem está em uma sala, e todas mexem direto na lista. No dia em que alguém descobrir que uma lista é lenta para isso, as dez partes terão de mudar. Se todas usassem só os controles, `entrar`, `sair` e `esta`, bastaria mudar um lugar.

Projetar esses controles, antes de pensar no motor, é o assunto desta aula.

## O que é um TAD {#tad}

TAD quer dizer **tipo abstrato de dados**. Uma palavra por vez:

- **Tipo:** um conjunto de valores e o que se pode fazer com eles. O tipo inteiro são os números e as contas com eles.
- **Abstrato:** só importa o que cada operação faz. Como ela faz fica escondido.

Você já usa vários. Ao escrever `nomes.append("Ana")`, você sabe o que vai acontecer com a lista, e não precisa saber como o Python arruma a memória.

Três palavras parecidas, que as provas gostam de separar:

| Nome | Responde a | Exemplos |
|---|---|---|
| **TAD** | o que dá para fazer, e com que regras | pilha, fila, conjunto |
| **Estrutura de dados** | como os valores ficam guardados | vetor, lista encadeada, tabela hash |
| **Classe** | como escrever isso na linguagem | `class Sala:` |

Um TAD pode ser feito com estruturas diferentes. Uma pilha funciona com um vetor ou com uma [lista encadeada](aed/listas), e quem usa a pilha não percebe a diferença.

![Quem usa só enxerga as operações. Por baixo, a sala pode ser guardada em uma lista ou em um conjunto](camadas.svg "A linha tracejada é a parede: ninguém de fora passa dela.")

## O mesmo TAD, dois motores {#dois-motores}

O TAD `Sala` sabe quem está dentro. Ele tem uma regra: ninguém aparece duas vezes. Primeiro, com uma **lista**:

```python
class Sala:
    """Quem está na sala agora. Ninguém aparece duas vezes."""

    def __init__(self):
        self._nomes = []

    def entrar(self, nome):
        if nome not in self._nomes:
            self._nomes.append(nome)

    def sair(self, nome):
        if nome in self._nomes:
            self._nomes.remove(nome)

    def esta(self, nome):
        return nome in self._nomes

    def quantos(self):
        return len(self._nomes)

sala = Sala()
sala.entrar("Ana")
sala.entrar("Bia")
sala.entrar("Ana")
print(sala.quantos(), sala.esta("Bia"), sala.esta("Caio"))
```
```saida
2 True False
```

Agora com um **conjunto**, que já não aceita repetidos:

```python
class Sala:
    """Quem está na sala agora. Ninguém aparece duas vezes."""

    def __init__(self):
        self._nomes = set()

    def entrar(self, nome):
        self._nomes.add(nome)

    def sair(self, nome):
        self._nomes.discard(nome)

    def esta(self, nome):
        return nome in self._nomes

    def quantos(self):
        return len(self._nomes)

sala = Sala()
sala.entrar("Ana")
sala.entrar("Bia")
sala.entrar("Ana")
print(sala.quantos(), sala.esta("Bia"), sala.esta("Caio"))
```
```saida
2 True False
```

As linhas que **usam** a sala são iguais nos dois, e o resultado também. O que mudou foi o custo. Na lista, `esta` procura um por um, $O(n)$. No conjunto, vai direto, $O(1)$ em média. Se isso é novidade, veja a aula de [complexidade](algoritmos/complexidade).

## Descrever uma operação {#descrever}

O contrato de cada operação diz o que ela pede e o que ela entrega, sem dizer como:

::: conceito Contrato de uma operação {#contrato}
```python
def entrar(self, nome: str) -> bool:
    """Põe a pessoa na sala.

    Exige: nome não é vazio.
    Garante: a pessoa está na sala. Devolve True se ela
    acabou de entrar, e False se já estava.
    """
```
representa: Um combinado entre quem escreve o TAD e quem usa. Quem usa cumpre o “exige”. Quem escreve cumpre o “garante”.
letras:
- `entrar` | o nome, sempre um verbo
- `nome: str` | o que entra, e de que tipo
- `-> bool` | o que sai, e de que tipo
- `Exige` | o que precisa ser verdade **antes** de chamar
- `Garante` | o que será verdade **depois**
usar: Antes de escrever o corpo da função. Em uma prova, é a resposta para “qual é a assinatura?”.
condicoes: O contrato não pode citar a estrutura de dentro. “Põe no fim da lista” está errado: amanhã pode não haver lista.
reconhecer: “Defina a interface”, “quais operações públicas”, “assinatura dos métodos”.
relacoes: A **assinatura** é só a primeira linha. O contrato é ela mais o significado.
:::

As operações costumam ser de quatro tipos. Conferir se há pelo menos uma de cada, quando faz sentido, evita esquecer alguma:

| Tipo | O que faz | Em `Sala` |
|---|---|---|
| criadora | faz um valor novo | `Sala()` |
| modificadora | muda o valor que já existe | `entrar`, `sair` |
| observadora | conta algo, sem mudar nada | `esta`, `quantos` |
| produtora | faz um valor novo a partir de outro | juntar duas salas em uma terceira |

## Esconder o que está dentro {#esconder}

O sublinhado em `_nomes` avisa: isto é de dentro, não mexa. O Python não proíbe, e confia no aviso. Em Java e em C#, a palavra é `private`, e aí o compilador proíbe.

Por que tanto cuidado? Por causa da **invariante**: uma regra que tem que ser verdade o tempo todo. Em `Sala`, é “ninguém aparece duas vezes”. Se todo mundo passa pelas operações, só elas precisam cuidar da regra. Se alguém de fora escrever `sala._nomes.append("Ana")`, a regra quebra, e nenhuma linha da classe tem culpa.

::: cuidado Devolver a lista de dentro também abre a porta
Uma operação `todos()` que faz `return self._nomes` entrega a **própria** lista, e não uma cópia. Quem recebe pode mudar a sala sem querer. Devolva uma cópia: `return sorted(self._nomes)`.
:::

::: confira
Uma operação de um TAD Fila foi descrita assim: “devolve o elemento da posição zero do vetor”. O que está errado?
resposta:
O contrato fala do **vetor**, que é a estrutura de dentro. O certo é dizer o que a operação significa: “devolve quem está há mais tempo na fila”. Assim a fila pode ser feita com vetor, com lista encadeada ou com duas pilhas, sem mudar o contrato.
:::

## Como projetar um TAD {#projetar}

O enunciado costuma ser um texto comprido, com um cliente e vários requisitos. O caminho é este:

1. **Sublinhe os verbos.** Cada um tende a virar uma operação: registrar, desfazer, listar.
2. **Sublinhe os substantivos.** Eles são os dados: item, pessoa, prioridade.
3. **Escreva o contrato** de cada operação.
4. **Ache as regras** que nunca podem quebrar, e os casos estranhos: vazio, repetido, não encontrado.
5. **Só agora escolha a estrutura**, pela operação que mais vai ser usada.
6. **Escreva o código**, ou o pseudocódigo.
7. **Justifique:** diga por que esta estrutura serve e por que as outras não.

### Qual estrutura escolher {#escolher}

| O enunciado pede | Pense em |
|---|---|
| o último que entrou sai primeiro, voltar atrás | [pilha](aed/pilha-fila#pilha) |
| por ordem de chegada | [fila](aed/pilha-fila#fila) |
| achar rápido por um nome ou código | [dicionário](aed/hash) |
| não repetir, saber se está | conjunto |
| sempre o mais importante primeiro | [fila de prioridade](algoritmos/heap) (heap) |
| coisas dentro de coisas, categorias e subcategorias | [árvore](aed/arvores): cada item guarda a lista dos filhos |
| muitos ligados a muitos | dois dicionários de conjuntos, um em cada sentido |

Quase sempre a resposta combina duas. O importante é a justificativa ligar a estrutura à operação: “uso um dicionário porque a busca por placa acontece a cada entrada e a cada saída”.

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que ele quer |
|---|---|
| “projete um TAD” | operações, contratos, regras e estrutura |
| “operações públicas”, “interface” | os [contratos](#contrato), sem código |
| “assinatura dos métodos” | nome, parâmetros e o que devolve |
| “estruturas internas” | a [escolha](#escolher), e o porquê |
| “implemente em pseudocódigo” | o corpo das operações principais |
| “por que as outras não seriam apropriadas” | o custo ou a ordem que cada outra daria |

## Exemplos resolvidos {#exemplos}

::: exemplo Um estacionamento
Projete um TAD para um estacionamento com vagas numeradas. Um carro que entra vai para a vaga livre de menor número. É preciso achar em que vaga está cada placa, e saber quantas vagas sobram.
resolucao:
1. **Verbos:** entrar, sair, achar, contar. **Substantivos:** vaga e placa.
2. **Contratos.** `entrar(placa) -> vaga`, ou nada se estiver cheio. `sair(placa)`. `onde(placa) -> vaga`, ou nada se não estiver. `livres() -> inteiro`.
3. **Regras.** Uma placa ocupa uma vaga só. Cada vaga está livre ou ocupada, nunca as duas coisas.
4. **Estrutura.** Um **dicionário** da placa para a vaga, porque `onde` e `sair` procuram por placa. Um **conjunto** com as vagas livres.
5. **O código:**

   ```python
   class Estacionamento:
       """Vagas de 1 até o total. Cada placa ocupa uma vaga só."""

       def __init__(self, total):
           self._livres = set(range(1, total + 1))
           self._vaga_de = {}

       def entrar(self, placa):
           if placa in self._vaga_de:
               return self._vaga_de[placa]
           if not self._livres:
               return None
           vaga = min(self._livres)
           self._livres.remove(vaga)
           self._vaga_de[placa] = vaga
           return vaga

       def sair(self, placa):
           if placa in self._vaga_de:
               self._livres.add(self._vaga_de.pop(placa))

       def onde(self, placa):
           return self._vaga_de.get(placa)

       def livres(self):
           return len(self._livres)

   patio = Estacionamento(3)
   print(patio.entrar("AAA1"), patio.entrar("BBB2"), patio.entrar("CCC3"))
   print(patio.entrar("DDD4"))
   patio.sair("AAA1")
   print(patio.entrar("DDD4"), patio.onde("BBB2"), patio.livres())
   ```
   ```saida
   1 2 3
   None
   1 2 0
   ```

6. **Justificativa.** Só com uma lista de vagas, achar uma placa exigiria olhar uma por uma. O dicionário vai direto. O ponto fraco é `min(self._livres)`, que olha todas as vagas livres, $O(n)$. Para centenas de vagas não faz diferença. Para milhões, um heap daria a menor em $O(\log n)$, sem mudar nenhum contrato.
:::

::: exemplo Muitos ligados a muitos
Um site de jogos deixa pôr várias etiquetas em cada jogo, e a mesma etiqueta em vários jogos. Projete um TAD que responda rápido às duas perguntas: quais são as etiquetas deste jogo, e quais jogos têm esta etiqueta.
resolucao:
1. **Contratos.** `marcar(jogo, etiqueta)`, `desmarcar(jogo, etiqueta)`, `do_jogo(jogo) -> lista` e `com_etiqueta(etiqueta) -> lista`.
2. **Regra.** As duas respostas têm que concordar sempre: se o jogo tem a etiqueta, a etiqueta tem o jogo.
3. **Estrutura.** Com um dicionário só, uma das perguntas seria rápida, e a outra olharia tudo. Com **dois**, um em cada sentido, as duas vão direto.
4. **O código:**

   ```python
   class Etiquetas:
       """Liga jogos a etiquetas. Os dois dicionários sempre concordam."""

       def __init__(self):
           self._do_jogo = {}
           self._da_etiqueta = {}

       def marcar(self, jogo, etiqueta):
           self._do_jogo.setdefault(jogo, set()).add(etiqueta)
           self._da_etiqueta.setdefault(etiqueta, set()).add(jogo)

       def desmarcar(self, jogo, etiqueta):
           self._do_jogo.get(jogo, set()).discard(etiqueta)
           self._da_etiqueta.get(etiqueta, set()).discard(jogo)

       def do_jogo(self, jogo):
           return sorted(self._do_jogo.get(jogo, ()))

       def com_etiqueta(self, etiqueta):
           return sorted(self._da_etiqueta.get(etiqueta, ()))

   etiquetas = Etiquetas()
   etiquetas.marcar("Xadrez", "tabuleiro")
   etiquetas.marcar("Xadrez", "dois jogadores")
   etiquetas.marcar("Damas", "tabuleiro")
   print(etiquetas.do_jogo("Xadrez"))
   print(etiquetas.com_etiqueta("tabuleiro"))
   ```
   ```saida
   ['dois jogadores', 'tabuleiro']
   ['Damas', 'Xadrez']
   ```

5. **Justificativa.** O preço é guardar cada ligação duas vezes, e atualizar os dois lados juntos. É por isso que ninguém de fora pode mexer nos dicionários: mudar um só quebraria a regra. As duas consultas devolvem listas novas, e não os conjuntos de dentro.
:::

::: exemplo A resposta no papel
Como escrever o TAD `Sala` em uma prova, sem linguagem nenhuma?
resolucao:
1. **Diga o que ele é.** TAD Sala: as pessoas que estão em uma sala, sem repetição.
2. **Liste as operações com assinatura e efeito:**

   | Operação | Efeito |
   |---|---|
   | `entrar(nome: texto)` | a pessoa passa a estar na sala |
   | `sair(nome: texto)` | a pessoa deixa de estar. Se não estava, nada muda |
   | `esta(nome: texto): lógico` | verdadeiro se ela está |
   | `quantos(): inteiro` | número de pessoas |

3. **Diga a estrutura e o porquê, em uma frase.** Conjunto com tabela hash, porque `esta` é a operação mais usada e ele responde em $O(1)$ em média.
4. **Descarte as outras, em uma frase cada.** Lista: `esta` seria $O(n)$, e teria que evitar repetidos à mão. Fila: só dá acesso a quem chegou primeiro, e aqui sai qualquer um.

Uma resposta assim, curta e com os quatro pontos, vale mais que duas páginas de código sem justificativa.
:::

## Resumo {#resumo}

- TAD é o que se pode fazer. Estrutura de dados é como fica guardado.
- O contrato diz o que cada operação exige e garante, sem citar a estrutura.
- A invariante é a regra que nunca quebra. Esconder os dados é o que a protege.
- Projete nesta ordem: operações, contratos, regras, estrutura, código, justificativa.
- Escolha a estrutura pela operação mais usada, e diga por que as outras não servem.

## Fontes {#fontes}

- Miller e Goldman, MIT 6.031, *Software Construction*, 2021, leitura 10, [Abstract Data Types](https://web.mit.edu/6.031/www/fa21/classes/10-abstract-data-types/): os [quatro tipos de operação](https://web.mit.edu/6.031/www/fa21/classes/10-abstract-data-types/#classifying_types_and_operations) e a [independência da representação](https://web.mit.edu/6.031/www/fa21/classes/10-abstract-data-types/#representation_independence).
- Pat Morin, *Open Data Structures*, edição em Python, [seção 1.2, Interfaces](https://opendatastructures.org/ods-python/1_2_Interfaces.html). Livro aberto. Separa interface de implementação.
- Documentação do Python, tutorial, [seção 9.3](https://docs.python.org/pt-br/3/tutorial/classes.html#a-first-look-at-classes) (classes) e [seção 9.6](https://docs.python.org/pt-br/3/tutorial/classes.html#private-variables) (o sublinhado e o que é privado).
- Goodrich e Tamassia, *Estruturas de dados e algoritmos em Java*, Bookman, 2002. Está na bibliografia da disciplina, para quem prefere ver as classes em Java.
