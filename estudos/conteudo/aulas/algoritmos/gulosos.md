---
de: Algoritmos
assunto: Gulosos
resumo: Como resolver escolhendo o melhor a cada passo, sem voltar atrás, e como saber quando isso engana.
conferida: 2026-12-26
---

## Escolher e não voltar atrás {#problema}

Você tem 50 reais e quer comprar **a maior quantidade de itens** possível. Os preços são 18, 7, 25, 12, 9 e 30. O que você faz?

Quase todo mundo responde sem pensar: compra o mais barato, depois o segundo mais barato, até o dinheiro acabar. São 7, 9, 12 e 18, que somam 46. Quatro itens.

Isso é um **algoritmo guloso**: a cada passo, pega o que parece melhor **naquele momento** e nunca desfaz uma escolha. É rápido e curto de escrever. A parte difícil não é o código. É saber se ele está **certo**.

```python
def quantos_itens(precos, dinheiro):
    total = 0
    for p in sorted(precos):
        if p > dinheiro:
            break
        dinheiro -= p
        total += 1
    return total

precos = [18, 7, 25, 12, 9, 30]
print(quantos_itens(precos, 50))
```

```saida
4
```

## Por que funciona: a troca {#troca}

Como ter certeza de que ninguém consegue 5 itens, ou 4 de um jeito que o guloso nunca acharia? Com um argumento que serve para quase todos os gulosos, a **troca**:

1. Imagine a melhor compra possível, feita por outra pessoa.
2. Suponha que ela **não** tem o item mais barato, o de 7.
3. Troque qualquer item dela pelo de 7. A quantidade continua a mesma, e o gasto não aumenta.
4. Então existe uma melhor compra que **tem** o de 7. Começar por ele nunca atrapalha.
5. Sobraram 43 reais e os outros itens: é o mesmo problema, menor. O argumento vale de novo.

O que a troca mostra é que a escolha gulosa **nunca fecha a porta** para a melhor resposta. Se você consegue escrever esses passos para o seu problema, pode usar o guloso. Se não consegue, desconfie.

::: conceito Algoritmo guloso {#guloso}
```python
itens.sort(key=criterio)
escolhidos = []
for item in itens:
    if cabe(item, escolhidos):
        escolhidos.append(item)
```
representa: Um método que ordena as opções por um critério e pega uma a uma, sem nunca desfazer.
letras:
- `criterio` | O que faz um item ser “o melhor agora”: o mais barato, o mais curto, o que acaba primeiro.
- `cabe` | A regra da questão: ainda há dinheiro, tempo ou espaço.
- `append` | A escolha, que é definitiva.
usar: Quando dá para provar pela troca que a melhor escolha do momento faz parte de alguma resposta ótima.
condicoes: Não basta parecer certo nem passar nos exemplos. Um único contraexemplo derruba o critério.
reconhecer: “O maior número de…”, “o menor número de…”, com n grande demais para testar os grupos.
relacoes: Quando uma escolha atrapalha as próximas, a saída é a [programação dinâmica](algoritmos/moedas), que compara os caminhos em vez de apostar em um.
:::

## O critério é a decisão {#criterio}

O laço é sempre o mesmo. O que muda de um problema para outro é **por qual valor ordenar**, e o critério óbvio pode ser o errado.

Um exemplo: três clientes esperam atendimento, e os serviços deles levam 10, 2 e 5 minutos. Em que ordem atender para que a **soma das esperas** seja a menor?

| Ordem | Espera de cada um | Soma |
| 10, 2, 5 | 0, 10 e 12 | 22 |
| 5, 2, 10 | 0, 5 e 7 | 12 |
| 2, 5, 10 | 0, 2 e 7 | 9 |

O critério certo é **o mais curto primeiro**. A troca explica: se um serviço longo está logo antes de um curto, inverter os dois faz o curto esperar bem menos e o longo esperar só um pouco mais. A soma cai. Enquanto houver um par fora de ordem, dá para melhorar. Então a melhor ordem é a que não tem nenhum par assim.

Atender primeiro o mais demorado, “para se livrar logo”, parece razoável e é o **pior** possível.

## Quando o guloso engana {#falha}

Uma máquina de troco tem moedas de 1, 7 e 10. Precisa dar 14, com o menor número de moedas. Pegando sempre a maior que cabe:

- **Guloso:** 10 + 1 + 1 + 1 + 1. São 5 moedas.
- **Melhor:** 7 + 7. São 2.

Ao pegar o 10, o guloso ficou com um resto ruim, 4, que só se paga com moedas de 1. A escolha boa de agora **estragou o depois**. A troca falha: quem tem 7 + 7 não consegue pôr um 10 no lugar de nada sem piorar.

Para pesos diferentes, o problema é parecido. Uma mochila aguenta 10 kg:

| Item | Peso | Valor | Valor por kg |
| A | 6 | 30 | 5 |
| B | 5 | 20 | 4 |
| C | 5 | 20 | 4 |

Pelo melhor valor por quilo, o guloso leva o A e para: valor 30, com 4 kg vazios. Levar B e C dá 40. O espaço que **sobra** também faz parte da conta, e o guloso não olha para ele. As duas questões são resolvidas em [Moedas](algoritmos/moedas) e [Mochila](algoritmos/mochila).

::: cuidado Como procurar um contraexemplo
Antes de confiar em um critério, gaste dois minutos tentando derrubá-lo. Use casos **pequenos**, com dois ou três itens, e exagere: um item enorme e muito valioso contra dois médios, um empate no critério, um item que quase cabe. Se tiver tempo, escreva uma [força bruta](algoritmos/forca-bruta) e compare os dois em entradas pequenas sorteadas. Um caso diferente basta para descartar o guloso.
:::

::: confira
O seu guloso passou nos três exemplos do enunciado. Ele está certo?
resposta:
Não dá para saber. Exemplos só mostram que ele acerta **aqueles** casos. No troco com moedas de 1, 7 e 10, o guloso acerta para 8, 10, 11, 17 e 20, e erra para 14. Para ter certeza, é preciso o argumento da troca. Sem ele, o que resta é procurar contraexemplos.
:::

## Como reconhecer na questão {#reconhecer}

- **Uma ordem natural resolve:** por preço, por duração, por hora de término.
- **Cada escolha só gasta um recurso,** e gastar menos nunca é pior.
- **n até 200.000:** o custo de um guloso é o de [ordenar](algoritmos/ordenacao), $O(n \log n)$.
- **Sinal de alerta:** o que sobra importa, ou os itens se combinam. “Exatamente”, “sem sobrar nada” e “encher” sugerem programação dinâmica.
- **O melhor critério não aparece?** Liste três candidatos e tente derrubar cada um. O que resistir é o que vale a pena provar.

## Exemplos resolvidos {#exemplos}

::: exemplo Quantas fotos bastam
Cada convidado fica na festa de uma hora até outra. O fotógrafo quer tirar o **menor número de fotos** de modo que todo convidado apareça em pelo menos uma. Os horários são (1, 4), (2, 3), (5, 8), (3, 6) e (7, 9), e quem está saindo naquela hora ainda aparece.

resolucao:
1. **Que momento é bom para uma foto?** Quanto mais tarde, mais gente chegou. Mas, se esperar demais, alguém vai embora sem aparecer.
2. **Quem obriga a decidir:** o convidado que vai embora **primeiro**. Ele precisa de uma foto até a hora da saída dele.
3. **A escolha gulosa:** tirar a foto exatamente nessa hora, a última possível. A troca: qualquer foto anterior que inclua essa pessoa pode ser adiada até a saída dela sem perder ninguém, porque ninguém saiu antes.
4. **O critério,** então, é a hora de **saída**. Percorra nessa ordem. Se o convidado chegou até a hora da última foto, já apareceu. Se chegou depois, precisa de uma nova.

```python
def fotos(horarios):
    por_saida = sorted(
        horarios, key=lambda h: h[1])
    ultima = -1  # nenhuma ainda
    tiradas = []
    for chega, sai in por_saida:
        if chega > ultima:
            ultima = sai
            tiradas.append(sai)
    return tiradas

festa = [(1, 4), (2, 3), (5, 8),
         (3, 6), (7, 9)]
print(fotos(festa))
```

```saida
[3, 8]
```

Às 3 estão os convidados (1, 4), (2, 3) e (3, 6). Às 8, (5, 8) e (7, 9). Se a ordem fosse pela **chegada**, o mesmo código daria `[4, 8]`, e o convidado (2, 3) ficaria sem foto.
:::

::: exemplo A viagem com menos paradas
Um carro anda 400 km com o tanque cheio. A viagem tem 1.000 km, e há postos nos quilômetros 150, 380, 500, 720 e 900. Saindo de tanque cheio, qual é o menor número de paradas? Considere que sempre há um posto ao alcance.

resolucao:
1. **A escolha gulosa:** só parar quando o próximo posto está longe demais. Ou seja, parar sempre no **mais distante** que dá para alcançar.
2. **A troca:** se a melhor viagem para antes disso, mude essa parada para o posto mais distante. O carro sai dele com o tanque cheio e mais à frente, então alcança tudo o que alcançava antes.
3. **O código:** olhe os lugares em ordem. Se o próximo não dá para alcançar desde o último abastecimento, abasteça no atual.
4. **O destino** entra na lista como o último lugar.

```python
def paradas(postos, destino, alcance):
    lugares = postos + [destino]
    cheio_em = 0
    onde = []
    for i in range(len(lugares) - 1):
        proximo = lugares[i + 1]
        if proximo - cheio_em > alcance:
            cheio_em = lugares[i]
            onde.append(lugares[i])
    return onde

postos = [150, 380, 500, 720, 900]
print(paradas(postos, 1000, 400))
```

```saida
[380, 720]
```

Do km 0, o 500 não dá, então abastece no 380. De lá, o 900 fica a 520 km, então abastece no 720. De lá, o destino fica a 280 km. São duas paradas, em uma passada só pela lista.
:::

## Resumo {#resumo}

- Guloso: ordene por um critério, pegue o melhor da vez e não volte atrás.
- O código é fácil. O trabalho é justificar o critério.
- **Troca:** mostre que qualquer resposta ótima pode ser mudada para incluir a sua escolha, sem piorar.
- Um contraexemplo derruba o critério. Procure em casos pequenos.
- Falha quando a escolha de agora estraga as próximas, como em troco e mochila.
- O custo costuma ser o de ordenar: $O(n \log n)$.

## Fontes {#fontes}

- Antti Laaksonen, *Competitive Programmer's Handbook*, capítulo 6, Greedy algorithms: 6.1, Coin problem, página 57, 6.2, Scheduling, página 58, e 6.3, Tasks and deadlines, página 60. [Livro](https://cses.fi/book/book.pdf)
- USACO Guide, *Introduction to Greedy Algorithms*. [Ler](https://usaco.guide/bronze/intro-greedy)
- USACO Guide, *Greedy Algorithms with Sorting*. [Ler](https://usaco.guide/silver/greedy-sorting)
