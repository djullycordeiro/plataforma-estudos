---
de: Algoritmos
assunto: Dicionário
resumo: Como achar uma informação pelo nome dela, e não pela posição, para contar, agrupar e lembrar.
conferida: 2026-12-26
---

## Procurar pelo nome, e não pela posição {#problema}

Uma lista guarda coisas por posição: a primeira, a segunda. Mas quase sempre a gente quer procurar por outra coisa: o telefone **da Ana**, o preço **do caderno**.

Com uma lista de pares, seria preciso olhar um por um até achar. Em uma lista com 200.000 nomes, cada busca pode custar 200.000 passos. Um **dicionário** guarda pares de **chave** e **valor** de um jeito que encontra a chave quase direto, seja qual for o tamanho.

```python
precos = {"caderno": 24.9, "lápis": 1.2}
print(precos["lápis"])
precos["régua"] = 4.0        # chave nova: cria
precos["lápis"] = 1.5        # chave que já existe: troca
print(precos)
```

```saida
1.2
{'caderno': 24.9, 'lápis': 1.5, 'régua': 4.0}
```

Cada chave aparece uma vez só. Gravar de novo na mesma chave apaga o valor anterior.

## Quando a chave não existe {#falta}

`precos["borracha"]` dá `KeyError`, porque não há essa chave. Há duas saídas: perguntar antes, ou pedir um valor reserva.

```python
precos = {"caderno": 24.9}
if "borracha" in precos:
    print(precos["borracha"])
print(precos.get("borracha", 0))
print(precos.get("caderno", 0))
```

```saida
0
24.9
```

`"borracha" in precos` olha as **chaves**, e não os valores.

::: comando d.get(chave, reserva) {#get}
```python
valor = d.get(chave, reserva)
```
representa: Devolve o valor da chave. Se ela não existe, devolve a reserva, sem erro e sem criar nada.
letras:
- `d` | O dicionário.
- `chave` | O que se procura. Pode ser texto, número ou tupla.
- `reserva` | O que devolver quando não há a chave. Sem ela, volta `None`.
usar: Quando a falta da chave é normal, como na primeira vez que algo aparece em uma contagem.
condicoes: Não serve para detectar erro. Se a chave deveria estar lá, prefira `d[chave]`, que avisa.
reconhecer: Você está prestes a escrever `if chave in d: … else: …` só para ter um valor inicial.
relacoes: `d[chave] = d.get(chave, 0) + 1` é a linha que [conta](#contar).
:::

## Contar quantas vezes cada coisa aparece {#contar}

Este é o uso mais comum. A chave é o item, e o valor é quantas vezes ele já apareceu:

```python
votos = ["A", "B", "A", "C", "A", "B"]
conta = {}
for voto in votos:
    conta[voto] = conta.get(voto, 0) + 1
print(conta)
```

```saida
{'A': 3, 'B': 2, 'C': 1}
```

Leia a linha do meio da direita para a esquerda: pega quanto já tinha, ou 0 se for a primeira vez, soma 1 e guarda de volta.

| Voto | conta antes | conta depois |
| A | vazio | A: 1 |
| B | A: 1 | A: 1, B: 1 |
| A | A: 1, B: 1 | A: 2, B: 1 |

O Python tem isso pronto em `Counter`, que também sabe dizer os mais comuns:

```python
from collections import Counter

conta = Counter(["A", "B", "A", "C", "A", "B"])
print(conta["A"], conta["Z"])
print(conta.most_common(2))
```

```saida
3 0
[('A', 3), ('B', 2)]
```

Em entrevista, saiba fazer dos dois jeitos. O primeiro mostra que você entende. O segundo mostra que você conhece a linguagem.

## Agrupar {#agrupar}

Às vezes o valor não é um número, e sim uma **lista** dos itens daquele grupo:

```python
nomes = ["Ana", "Bruno", "Alice", "Bia", "Caio"]
por_letra = {}
for nome in nomes:
    por_letra.setdefault(nome[0], []).append(nome)
print(por_letra)
```

```saida
{'A': ['Ana', 'Alice'], 'B': ['Bruno', 'Bia'], 'C': ['Caio']}
```

`setdefault(chave, [])` devolve a lista daquela chave. Se ela não existe, cria com a lista vazia e devolve essa. Aí o `append` põe o nome dentro. É o [GROUP BY](sql/group-by) do Python: a chave é o critério da pilha.

## Lembrar do que já passou {#lembrar}

Dá para usar um dicionário como **memória** dentro de um laço. A pergunta deixa de ser “existe alguém, na lista inteira, que combina com este?” e vira “eu **já vi** alguém que combina com este?”.

Exemplo: em que posições está o primeiro valor que se repete?

```python
valores = [8, 3, 5, 3, 8]
onde = {}
for i, valor in enumerate(valores):
    if valor in onde:
        print(valor, onde[valor], i)
        break
    onde[valor] = i
```

```saida
3 1 3
```

Sem o dicionário, seria preciso comparar cada valor com todos os anteriores: um laço dentro do outro, $O(n^2)$. Com ele, cada item custa uma pergunta, e o total é $O(n)$.

A ordem das linhas importa: **primeiro pergunta, depois guarda**. Se guardasse antes, o item encontraria a si mesmo.

## Percorrer {#percorrer}

```python
estoque = {"lápis": 350, "régua": 90}
for nome in estoque:
    print(nome)
for nome, quantos in estoque.items():
    print(nome, quantos)
print(max(estoque, key=estoque.get))
```

```saida
lápis
régua
lápis 350
régua 90
lápis
```

- O `for` direto passa pelas chaves. Com `.items()`, vêm a chave e o valor.
- A ordem é a de criação das chaves.
- `max(estoque, key=estoque.get)` dá a **chave** de maior valor. Ele percorre as chaves e compara o valor de cada uma.

## Por que é rápido {#por-dentro}

Imagine um guarda-volumes com 1.000 armários e uma regra que transforma qualquer nome em um número de 0 a 999. Para guardar as coisas da Ana, calcule o número dela e vá direto ao armário. Para buscar, calcule de novo. Não é preciso abrir os outros.

Essa regra se chama **função de espalhamento**, ou *hash*. Dois nomes podem cair no mesmo armário. O Python resolve isso olhando outro lugar próximo, e aumenta o número de armários quando começa a encher. Por isso o custo é $O(1)$ **em média**: quase sempre direto, com uma ou outra volta a mais.

Duas consequências práticas:

- **A chave não pode mudar.** Se mudasse, o número do armário mudaria, e nada mais seria encontrado. Texto, número e tupla servem. Lista não: `d[[1, 2]] = 3` dá `TypeError`. Use a tupla `(1, 2)`.
- **Um conjunto (`set`) é a mesma ideia sem o valor.** Quando você só quer saber se algo já apareceu, `set` basta.

::: confira
Qual é a diferença entre `conta[x] += 1` e `conta[x] = conta.get(x, 0) + 1`?
resposta:
O primeiro precisa que a chave já exista, porque lê o valor antes de somar. Na primeira vez que `x` aparece, dá `KeyError`. O segundo começa do 0 quando ela não existe. Com `Counter`, o primeiro funciona, porque uma chave que falta vale 0.
:::

## Como reconhecer na questão {#reconhecer}

- **“Quantas vezes cada”, “o mais frequente”:** contar.
- **“Agrupe por”, “separe em”:** agrupar, com listas nos valores.
- **“Existe um par que…”:** lembrar do que já passou. Para cada item, calcule o que faltaria para formar o par e pergunte se já viu.
- **“O primeiro que se repete”, “o primeiro que não se repete”:** contar ou lembrar.
- **Dois laços procurando alguém que combina:** quase sempre o de dentro vira uma pergunta ao dicionário.

## Exemplos resolvidos {#exemplos}

::: exemplo Grupos de anagramas
Duas palavras são anagramas quando têm as mesmas letras em outra ordem, como “amor” e “roma”. Junte as palavras de uma lista em grupos de anagramas.

resolucao:
1. **É agrupar.** Falta decidir a chave: algo que seja **igual** para “amor” e “roma” e diferente para as outras.
2. **A chave:** as letras em ordem alfabética. “amor” vira “amor”, e “roma” também vira “amor”.
3. **No Python:** `sorted("roma")` devolve uma lista de letras. Lista não pode ser chave, então cole com `"".join`.

```python
palavras = ["amor", "caso", "roma", "saco", "lua", "ramo"]
grupos = {}
for p in palavras:
    chave = "".join(sorted(p))
    grupos.setdefault(chave, []).append(p)
for grupo in grupos.values():
    print(*grupo)
```

```saida
amor roma ramo
caso saco
lua
```

A parte difícil em problemas de agrupar é inventar a chave. Pergunte: “o que os itens do mesmo grupo têm em comum?”.
:::

::: exemplo Dois números com diferença 4
Diga se há, na lista, dois números cuja diferença é exatamente 4. A lista pode ter 200.000 números.

resolucao:
1. **O óbvio:** testar todos os pares. São uns 20 bilhões. [Não cabe](algoritmos/complexidade#limites).
2. **Virar a pergunta:** estou no número 10. Com quem ele formaria par? Só com 6 ou com 14. Então pergunte se já vi um desses dois.
3. **A memória:** só interessa se já apareceu. Um conjunto basta.
4. **A ordem:** primeiro pergunta, depois guarda.

```python
def tem_par(lista):
    vistos = set()
    for x in lista:
        if x - 4 in vistos or x + 4 in vistos:
            return True
        vistos.add(x)
    return False

print(tem_par([10, 3, 25, 14]))
print(tem_par([1, 2, 3]))
```

```saida
True
False
```

Por que só olhar para trás é suficiente? Em qualquer par, um dos dois aparece depois. Quando ele chega, o outro já está guardado.
:::

## Resumo {#resumo}

- Dicionário liga chave a valor e encontra a chave em $O(1)$, em média.
- `d[chave]` dá erro se a chave falta. `d.get(chave, reserva)` não dá.
- Contar: `conta[x] = conta.get(x, 0) + 1`, ou `Counter`.
- Agrupar: `grupos.setdefault(chave, []).append(item)`.
- Lembrar: primeiro pergunta, depois guarda. Tira um laço inteiro.
- A chave precisa ser algo que não muda: texto, número ou tupla.

## Fontes {#fontes}

- Documentação do Python em português, dicionários. [Ler](https://docs.python.org/pt-br/3/builtins/stdtypes.html#mapping-types-dict-frozendict)
- Documentação do Python em português, `collections.Counter`. [Ler](https://docs.python.org/pt-br/3/library/collections.html#counter-objects)
- Documentação do Python em português, complexidade de tempo das operações, parte dos dicionários. [Ler](https://docs.python.org/pt-br/3/builtins/time-complexity.html#dict-frozendict)
- Antti Laaksonen, *Competitive Programmer's Handbook*, seções 4.2, Set structures, 4.3, Map structures, e 4.6, Comparison to sorting. [Livro](https://cses.fi/book/book.pdf)
