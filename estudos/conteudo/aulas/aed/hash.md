---
de: AED
assunto: Dicionário e busca
resumo: Três jeitos de procurar, como a tabela hash calcula onde está a chave e o que ela faz quando duas caem no mesmo lugar.
conferida: 2026-12-26
---

## Procurar sem procurar {#problema}

Você deixou o casaco no guarda-volumes de um teatro. Há três jeitos de achar:

- olhar **cabide por cabide**;
- se os cabides estão em ordem de número, ir ao meio, ver se o seu está antes ou depois, e repetir;
- ter na mão um papel que diz **em qual cabide** ele está. Você vai direto.

O terceiro é o melhor, mas parece trapaça: alguém teve que anotar o lugar. A **tabela hash** consegue isso sem anotar nada. Ela **calcula** o lugar a partir do próprio nome.

## Três buscas {#buscas}

| Busca | O que exige | Custo |
|---|---|---|
| sequencial | nada | $O(n)$ |
| binária | a lista em ordem | $O(\log n)$ |
| por hash | uma função que calcula o lugar | $O(1)$ em média |

Com um milhão de itens, são até 1.000.000 de comparações, no máximo 20, ou quase sempre uma ou duas.

A [busca binária](algoritmos/busca-binaria) tem uma aula só dela. O defeito é que manter a lista em ordem custa caro: cada item novo empurra os outros, e isso é $O(n)$. A tabela hash procura **e** insere rápido.

## Da chave para o lugar {#funcao}

Um **dicionário** guarda pares: uma **chave**, que serve para procurar, e um **valor**. Por dentro, ele é um vetor de $m$ casas. A **função de hash** transforma a chave no número de uma casa:

::: formula Casa de uma chave {#casa}
$$ h(k) = k \bmod m $$
representa: O número da casa em que a chave $k$ deve estar.
letras:
- $k$ | a chave, já transformada em número inteiro
- $m$ | quantas casas a tabela tem
- $h(k)$ | a casa, de 0 até $m - 1$
usar: Para guardar **e** para procurar. A mesma chave dá sempre a mesma casa.
condicoes: A chave não pode mudar depois de guardada. Escolha $m$ primo, longe de potências de 2 e de 10, quando a tabela usa só esta conta: assim um padrão nas chaves não se repete nas casas.
reconhecer: “Tabela de tamanho 7, com $h(k) = k \bmod 7$”.
relacoes: É o [resto da divisão](algoritmos/modulo). Se a chave é um texto, primeiro ela vira número.
:::

**De texto para número.** Somar os códigos das letras é uma ideia ruim: “amor” e “roma” têm as mesmas letras e cairiam sempre na mesma casa. O remédio é dar um peso para a posição: a cada letra, multiplique o que já tem por um número fixo e some a próxima.

```python
def soma(texto, m):
    return sum(ord(c) for c in texto) % m

def com_peso(texto, m):
    h = 0
    for c in texto:
        h = (h * 31 + ord(c)) % m
    return h

for f in (soma, com_peso):
    print(f("amor", 101), f("roma", 101))
```
```saida
27 27
48 5
```

Uma boa função de hash é rápida, dá sempre o mesmo resultado para a mesma chave e **espalha** as chaves por igual.

## Quando duas chaves caem juntas {#colisao}

Com 100 casas e 101 chaves, duas delas dividem uma casa, não importa a função. Mas não é preciso encher: em um grupo de 23 pessoas, a chance de duas fazerem aniversário no mesmo dia já passa de 50%, e são 365 dias.

Isso é uma **colisão**. Ela não é erro, é rotina. O que muda de uma tabela para outra é **o que fazer** com ela. Há duas respostas.

### Encadeamento: cada casa é uma lista {#encadeamento}

Cada casa guarda uma [lista](aed/listas) com tudo o que caiu ali. Para procurar, calcule a casa e percorra **só** a lista dela.

![Uma tabela de sete casas. A casa 1 tem uma lista com 15 e 22, a casa 2 tem 9 e 30, e a casa 4 tem 4 e 11](encadeada.svg "Chaves 15, 22, 9, 30, 4 e 11, com h(k) = k mod 7.")

### Endereçamento aberto: procure outra casa {#aberto}

Aqui cada casa guarda uma chave só. Se a casa está ocupada, tente a **seguinte**, e a próxima, dando a volta no fim. É a **sondagem linear**.

As mesmas chaves, na mesma ordem:

| Chave | Casa calculada | Onde ficou |
|---|---|---|
| 15 | 1 | 1 |
| 22 | 1, ocupada | 2 |
| 9 | 2, ocupada | 3 |
| 30 | 2 e 3 ocupadas | 4 |
| 4 | 4, ocupada | 5 |
| 11 | 4 e 5 ocupadas | 6 |

O 9 não colidia com ninguém pela conta: ele perdeu a casa para o 22, que já estava fora do lugar. As chaves formam um **bloco**, e quanto maior o bloco, mais ele cresce.

**Para procurar**, comece na casa calculada e ande até achar a chave ou até uma casa **vazia**. A vazia prova que a chave não está: se estivesse, teria sido posta ali.

::: cuidado Apagar não é esvaziar
Tire o 22 da casa 2 e deixe a casa vazia. Agora procure o 9: a conta manda para a casa 2, ela está vazia, e a busca responde “não existe”. Mas ele está na 3. No endereçamento aberto, quem sai deixa uma marca de **removido**: a busca passa por cima dela, e uma inserção pode usar o lugar.
:::

## Quando a tabela enche {#carga}

::: formula Fator de carga {#fator}
$$ \alpha = \frac{n}{m} $$
representa: Quão cheia está a tabela. No encadeamento, é também o tamanho médio de cada lista.
letras:
- $\alpha$ | o fator de carga
- $n$ | quantas chaves estão guardadas
- $m$ | quantas casas a tabela tem
usar: Para saber a hora de aumentar a tabela, ou quanto custa uma busca em média: perto de $1 + \alpha$ no encadeamento.
condicoes: No endereçamento aberto, $\alpha$ nunca passa de 1, e as buscas pioram muito antes disso.
reconhecer: “Fator de carga”, “a tabela está 75% cheia”.
relacoes: O $O(1)$ do dicionário só vale enquanto $\alpha$ fica abaixo de um limite fixo.
:::

Na sondagem linear, procurar uma chave que **não** está custa, em média:

| $\alpha$ | Casas olhadas |
|---|---|
| 0,5 | 2,5 |
| 0,75 | 8,5 |
| 0,9 | 50,5 |

Por isso as tabelas **dobram** de tamanho antes de encher. Como $m$ mudou, a casa de cada chave muda também, e todas precisam ser guardadas de novo. Essa vez custa $O(n)$.

E o $O(1)$? Dobrar é raro. Para chegar a $n$ chaves, as cópias somam $1 + 2 + 4 + \dots$, menos que $2n$ no total. Dividindo por $n$ inserções, dá menos de 2 cópias por chave. Esse custo dividido entre todas se chama **amortizado**.

## Uma tabela inteira {#codigo}

Com encadeamento e aumento automático:

```python
class Dicionario:
    def __init__(self):
        self._casas = [[], [], [], []]
        self._n = 0

    def _casa(self, chave):
        i = hash(chave) % len(self._casas)
        return self._casas[i]

    def guardar(self, chave, valor):
        casa = self._casa(chave)
        for par in casa:
            if par[0] == chave:
                par[1] = valor
                return
        casa.append([chave, valor])
        self._n += 1
        if self._n > len(self._casas):
            self._dobrar()

    def pegar(self, chave, reserva=None):
        for c, valor in self._casa(chave):
            if c == chave:
                return valor
        return reserva

    def _dobrar(self):
        pares = [p for casa in self._casas
                 for p in casa]
        self._casas = [
            [] for _ in range(2 * len(self._casas))]
        for par in pares:
            self._casa(par[0]).append(par)

d = Dicionario()
for i in range(10):
    d.guardar(i, i * i)
d.guardar(3, "novo")
print(d.pegar(3), d.pegar(7), d.pegar(99))
print(len(d._casas), "casas")
```
```saida
novo 49 None
16 casas
```

Repare no `par[0] == chave`. A casa certa não garante a chave certa, por causa das colisões. Por isso a tabela guarda **a chave inteira** e compara no fim.

## O que cuidar {#cuidados}

- **A chave não pode mudar.** Se mudasse, a conta daria outra casa, e ela ficaria perdida. É por isso que o Python recusa uma lista como chave.
- **O pior caso é $O(n)$**, quando todas caem na mesma casa. É raro com uma boa função, mas uma questão pode pedir.
- **Não há ordem.** Para pedir o menor, ou todos entre 10 e 20, a tabela não ajuda: use uma lista ordenada ou uma [árvore de busca](aed/arvores).

O `dict` do Python usa endereçamento aberto e lembra a ordem em que as chaves entraram. O `set` é a mesma ideia, sem os valores.

::: confira
Uma tabela com encadeamento tem 1.000 casas e 5.000 chaves bem espalhadas. Quantas comparações custa, em média, procurar uma chave que não está? E se dobrar o número de casas?
resposta:
O fator de carga é $5000/1000 = 5$. A lista da casa tem 5 chaves em média, e é preciso comparar com todas: **5**. Com 2.000 casas, $\alpha = 2{,}5$, e a média cai para **2,5**.
:::

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | Pense em |
|---|---|
| “busque pelo código, pelo nome, pelo CPF” | dicionário |
| “some, conte ou agrupe por…” | dicionário, com a categoria de chave |
| “já apareceu?”, “sem repetir” | conjunto |
| “a lista está em ordem” | busca binária |
| “do menor para o maior”, “entre 10 e 20” | árvore, e não hash |
| “$h(k) = k \bmod m$, insira…” | monte a [tabela](#colisao), uma chave por linha |
| “compare a opção com laço e a com dicionário” | conte: $O(n \cdot m)$ contra $O(n + m)$ |

## Exemplos resolvidos {#exemplos}

::: exemplo Uma tabela no papel
Insira 18, 41, 22, 44, 59 e 32 em uma tabela de 11 casas, com $h(k) = k \bmod 11$ e sondagem linear. Depois, quantas casas a busca do 33 olha?
resolucao:
Calcule o resto de cada uma e ande enquanto estiver ocupada:

| Chave | Resto | Onde ficou |
|---|---|---|
| 18 | 7 | 7 |
| 41 | 8 | 8 |
| 22 | 0 | 0 |
| 44 | 0, ocupada | 1 |
| 59 | 4 | 4 |
| 32 | 10 | 10 |

**Buscar o 33:** $33 \bmod 11 = 0$. A casa 0 tem 22, não é. A casa 1 tem 44, não é. A casa 2 está **vazia**: o 33 não está. A busca olhou 3 casas.

**Confira:** 6 chaves em 11 casas, e o fator de carga é $6/11 \approx 0{,}55$.
:::

::: exemplo Minutos por música
Um aplicativo guarda cada vez que alguém ouviu uma música: o nome e os minutos. São $r$ registros e $p$ músicas diferentes. Compare duas formas de somar os minutos de cada música: (1) para cada música, percorrer todos os registros; (2) um dicionário.
resolucao:
**Forma 1.** São $p$ músicas, com $r$ registros para cada uma: $O(p \cdot r)$.

**Forma 2.** Uma passada só. Cada registro acha a sua soma em $O(1)$ em média:

```python
registros = [("Lua", 3), ("Mar", 4),
             ("Lua", 2), ("Sol", 5)]
minutos = {}
for nome, m in registros:
    minutos[nome] = minutos.get(nome, 0) + m
print(minutos)
```
```saida
{'Lua': 5, 'Mar': 4, 'Sol': 5}
```

O total é $O(r)$. Com um milhão de registros e mil músicas, é 1 milhão de passos contra 1 bilhão.

**O outro lado.** O dicionário ocupa $O(p)$ de memória. Se a pergunta fosse sobre **uma** música só, um laço comum teria o mesmo $O(r)$ e dispensaria o dicionário.
:::

::: exemplo Uma função de hash ruim
Uma escola guarda os alunos em 100 casas, usando os dois últimos algarismos da matrícula. As matrículas têm o formato ano e número, como 202401 e 202402. São 40 alunos por ano. O que acontece?
resolucao:
1. **A conta.** Os dois últimos algarismos são o resto por 100, e vão de 01 a 40 em **todos** os anos.
2. **A consequência.** Só 40 das 100 casas são usadas. Com 10 anos de alunos, são 400 chaves em 40 casas: listas de 10. Bem espalhadas, seriam 4.
3. **O defeito** é que a função joga fora o ano, a parte que diferencia as chaves.
4. **O conserto.** Use um $m$ primo e longe de 100, como 127. As 400 chaves passam a ocupar as 127 casas, e a maior lista tem 4.

Ser primo não basta. Com 101, vizinho de 100, os anos continuam quase se repetindo, e só 49 casas são usadas.

Uma função boa usa a chave **toda**.
:::

::: exemplo Lista, busca binária ou hash?
Escolha para cada caso: (a) uma lista fixa de 5 cidades; (b) um catálogo que é montado uma vez por ano e consultado por nome e por faixa de preço; (c) milhões de acessos, para saber se um endereço já apareceu.
resolucao:
**(a) Busca sequencial.** Cinco comparações são menos trabalho que montar qualquer coisa.

**(b) Lista ordenada com busca binária**, uma por nome e outra por preço. Quase nunca muda, então o custo de ordenar é pago uma vez. E a faixa de preço exige ordem, o que a tabela hash não dá.

**(c) Conjunto.** Cada pergunta e cada inserção custam $O(1)$ em média. Manter uma lista ordenada custaria $O(n)$ a cada endereço novo.
:::

## Resumo {#resumo}

- Sequencial: $O(n)$. Binária: $O(\log n)$, com a lista em ordem. Hash: $O(1)$ em média, $O(n)$ no pior caso.
- A função de hash calcula a casa: $h(k) = k \bmod m$.
- Colisão é rotina. Encadeamento: uma lista em cada casa. Endereçamento aberto: anda até achar uma vaga.
- No endereçamento aberto, quem sai deixa uma marca.
- $\alpha = n/m$ diz quão cheia está. A tabela dobra e guarda tudo de novo, com custo amortizado $O(1)$.
- A chave não pode mudar, e a tabela não tem ordem.

## Fontes {#fontes}

- Cormen, Leiserson, Rivest e Stein, *Algoritmos: teoria e prática*, 3. ed., Campus, 2012, seções 11.2 (tabelas com encadeamento), 11.3 (funções de hash) e 11.4 (endereçamento aberto).
- Sedgewick e Wayne, *Algorithms*, 4. ed., Addison-Wesley, 2011, [seção 3.4](https://algs4.cs.princeton.edu/34hash/). Os custos médios da sondagem linear vêm dali.
- Morin, *Open Data Structures*, edição em Python, seções [5.1](https://opendatastructures.org/ods-python/5_1_ChainedHashTable_Hashin.html) (encadeamento) e [5.2](https://opendatastructures.org/ods-python/5_2_LinearHashTable_Linear_.html) (sondagem linear, com a marca de removido).
- MIT 6.006, primavera de 2020, aula 4, Hashing, que discute como escolher o tamanho da tabela. [Notas de aula](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)
- Documentação do Python, [dicionários](https://docs.python.org/pt-br/3/library/stdtypes.html#mapping-types-dict-frozendict), e o [código do `dict`](https://github.com/python/cpython/blob/main/Objects/dictobject.c), cujos comentários dizem por que ele usa endereçamento aberto.
