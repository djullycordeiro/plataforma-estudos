---
de: Algoritmos
assunto: Strings
resumo: Como percorrer, cortar, comparar e montar textos, e por que montar texto do jeito errado fica lento.
conferida: 2026-12-26
---

## Um texto é uma fila de letras {#problema}

Uma *string* é uma sequência de caracteres em ordem. Letra, espaço, vírgula e algarismo contam como um caractere cada um. Tudo o que você sabe sobre percorrer uma [lista](algoritmos/lacos) vale aqui:

```python
palavra = "PYTHON"
print(len(palavra), palavra[0], palavra[-1])
for letra in palavra:
    print(letra, end=" ")
```

```saida
6 P N
P Y T H O N 
```

![A palavra PYTHON com as posições de 0 a 5 por cima e de menos 6 a menos 1 por baixo. As posições 1, 2 e 3 estão destacadas.](posicoes.svg "Cada letra tem dois números: um contado do começo e outro do fim. O trecho destacado é palavra\[1:4].")

A primeira posição é 0, e a última é `len(palavra) - 1`, ou simplesmente `-1`.

## Fatias {#fatias}

`palavra[a:b]` pega da posição `a` até **antes** da `b`:

```python
palavra = "PYTHON"
print(palavra[1:4])
print(palavra[:2])
print(palavra[2:])
print(palavra[::-1])
```

```saida
YTH
PY
THON
NOHTYP
```

- Sem o começo, parte do início. Sem o fim, vai até o final.
- O terceiro número é o passo. Com `-1`, anda de trás para a frente, e o texto sai invertido.
- O tamanho da fatia é `b - a`. Aqui, 4 − 1 = 3 letras.

Fatias nunca dão erro de posição: `palavra[2:100]` vai só até o fim. Já `palavra[100]` dá `IndexError`.

## Textos não mudam {#nao-mudam}

Diferente de uma lista, um texto pronto não pode ser alterado. `palavra[0] = "p"` dá erro. Os métodos abaixo **devolvem um texto novo**, e o original fica como estava:

```python
nome = "  Ana Lima "
nome.strip()
print("[" + nome + "]")
nome = nome.strip()
print("[" + nome + "]")
```

```saida
[  Ana Lima ]
[Ana Lima]
```

A segunda linha não fez nada de útil: criou um texto limpo e jogou fora. Guarde o resultado.

| Método | Devolve |
| `s.lower()` e `s.upper()` | tudo em minúsculas ou maiúsculas |
| `s.strip()` | sem os espaços das pontas |
| `s.replace("a", "o")` | com todos os “a” trocados por “o” |
| `s.split()` | uma lista com as palavras |
| `"-".join(lista)` | os textos da lista colados, com “-” entre eles |
| `s.count("a")` | quantas vezes aparece |
| `s.find("a")` | a primeira posição, ou −1 se não houver |
| `s.isalpha()` e `s.isdigit()` | se só tem letras, ou só algarismos |

## Perguntar se está dentro {#dentro}

`in` responde se um pedaço aparece no texto. É a forma curta de testar vários casos:

```python
letra = "e"
if letra in "aeiou":
    print("vogal")
print("lima" in "Ana Lima".lower())
```

```saida
vogal
True
```

Maiúscula e minúscula são letras diferentes: `"A" == "a"` é falso. Se o enunciado diz para não diferenciar, passe tudo para minúsculas **logo depois de ler**, e o resto do código não precisa se preocupar.

## Montar um texto aos poucos {#montar}

Para construir uma resposta letra por letra, o jeito natural é ir colando:

```python
frase = "bom dia"
saida = ""
for letra in frase:
    if letra != " ":
        saida += letra
print(saida)
```

```saida
bomdia
```

Funciona, mas esconde um custo. Como textos não mudam, cada `+=` pode criar um texto novo e copiar tudo o que já existia. Com n letras, as cópias somam 1 + 2 + 3 + … + n, que cresce com o quadrado de n. O Python às vezes consegue evitar a cópia, mas a documentação avisa para não contar com isso.

O jeito seguro é guardar os pedaços em uma lista e colar uma vez só, no fim:

::: comando "".join(pedacos) {#join}
```python
pedacos = []
for letra in texto:
    if condicao:
        pedacos.append(letra)
saida = "".join(pedacos)
```
representa: Cola todos os textos de uma lista em um só, de uma vez.
letras:
- `""` | O que vai entre os pedaços. Vazio cola direto. `" "` separa por espaço.
- `.join(…)` | Recebe a lista e devolve o texto pronto.
- `pedacos.append(…)` | Junta mais um pedaço à lista, sem copiar o resto.
usar: Sempre que a resposta é um texto montado dentro de um laço.
condicoes: Todos os itens precisam ser textos. Para números, use `" ".join(map(str, numeros))`.
reconhecer: “Mostre o texto sem…”, “troque cada…”, “monte a palavra…”.
relacoes: É o caminho de volta do `split`. O motivo do custo está em [Complexidade](algoritmos/complexidade).
:::

## Letras são números por dentro {#codigos}

Cada caractere tem um código. `ord` mostra o código, e `chr` faz o caminho contrário:

```python
print(ord("a"), ord("b"), ord("z"))
print(chr(ord("a") + 3))
print(ord("d") - ord("a"))
```

```saida
97 98 122
d
3
```

As letras de “a” a “z”, sem acento, têm códigos seguidos. Isso permite duas coisas: avançar no alfabeto somando, e transformar uma letra em posição, de 0 a 25, com `ord(letra) - ord("a")`.

Você não precisa decorar que “a” é 97. Escreva `ord("a")`, que é mais claro.

## Comparar com a letra vizinha {#vizinha}

Muitas questões perguntam sobre letras seguidas. É a mesma ideia de [comparar com o anterior](algoritmos/lacos#anterior): comece na posição 1 e olhe para trás.

```python
texto = "aabccc"
trocas = 0
for i in range(1, len(texto)):
    if texto[i] != texto[i - 1]:
        trocas += 1
print(trocas)
```

```saida
2
```

Houve duas trocas: de “a” para “b” e de “b” para “c”. Logo, o texto tem 3 blocos de letras iguais. O número de blocos é sempre o de trocas mais 1, se o texto não for vazio.

::: confira
O que sai de `print("banana".replace("an", "x"))`? E de `print("banana".count("ana"))`?
resposta:
`bxxa`, porque “an” aparece duas vezes: b-an-an-a. E a contagem dá 1, e não 2. As duas ocorrências de “ana” dividem uma letra, e o `count` não conta pedaços que se sobrepõem. Para contar com sobreposição, percorra as posições e compare `texto[i:i + 3]` com `"ana"`.
:::

## Como reconhecer na questão {#reconhecer}

- **“Quantas letras”, “quantas vogais”:** laço com um contador, ou `count`.
- **“Lido de trás para a frente”:** `texto[::-1]`.
- **“Letras seguidas”, “blocos”:** comparar com a vizinha.
- **“Quantas vezes cada letra aparece”:** um [dicionário](algoritmos/dicionario#contar).
- **“Sem diferenciar maiúsculas”:** `lower()` logo na leitura.
- **“Avance 3 letras no alfabeto”:** `ord` e `chr`.
- **“Palavras da frase”:** `split()`.

## Exemplos resolvidos {#exemplos}

::: exemplo As iniciais de um nome
A entrada tem um nome completo. Mostre as iniciais em maiúsculas, com um ponto depois de cada uma. Ignore “da”, “de”, “do”, “das”, “dos” e “e”.

resolucao:
1. **Separar em palavras:** `split()`. Ele também resolve espaços repetidos.
2. **Escolher:** pular as palavras que estão na lista de ignoradas. Para não depender de maiúsculas, compare em minúsculas.
3. **Pegar a inicial:** `palavra[0].upper()`.
4. **Montar:** juntar os pedaços com `"".join`.

```python
nome = input()
fora = ["da", "de", "do", "das", "dos", "e"]
iniciais = []
for palavra in nome.split():
    if palavra.lower() not in fora:
        iniciais.append(palavra[0].upper() + ".")
print("".join(iniciais))
```

```entrada
Ada de Souza lima
```

```saida
A.S.L.
```
:::

::: exemplo Avançar no alfabeto
Troque cada letra minúscula pela que está 3 posições à frente. Depois do “z”, volta para o “a”. O que não é letra fica como está. É a cifra que a tradição atribui a Júlio César.

resolucao:
1. **De letra para número:** `ord(c) - ord("a")` dá uma posição de 0 a 25.
2. **Avançar:** somar 3. O “x” é 23 e viraria 26, que não existe. Precisa dar a volta.
3. **Dar a volta:** o resto da divisão por 26. 26 % 26 = 0, que é o “a”. 27 % 26 = 1, o “b”.
4. **De número para letra:** `chr(ord("a") + posicao)`.
5. **O resto do texto:** só mexe se `"a" <= c <= "z"`.

```python
texto = "oi, xyz"
saida = []
for c in texto:
    if "a" <= c <= "z":
        posicao = (ord(c) - ord("a") + 3) % 26
        saida.append(chr(ord("a") + posicao))
    else:
        saida.append(c)
print("".join(saida))
```

```saida
rl, abc
```

O resto da divisão é o truque para qualquer coisa que dá a volta: relógio, dias da semana, posições em círculo. A aula de [Matemática](algoritmos/matematica#resto) fala mais disso.
:::

## Resumo {#resumo}

- Texto é uma sequência. A primeira posição é 0 e a última é −1.
- `s[a:b]` vai de `a` até antes de `b`. `s[::-1]` inverte.
- Texto não muda. Todo método devolve um novo, e você precisa guardar.
- Para montar dentro de um laço, junte em uma lista e use `join`.
- `ord` e `chr` ligam letras e números.
- Para letras seguidas, compare com a anterior, a partir da posição 1.

## Fontes {#fontes}

- Documentação do Python em português, métodos de texto. [Ler](https://docs.python.org/pt-br/3/builtins/stdtypes.html#string-methods)
- Documentação do Python em português, operações comuns de sequências, com as notas sobre fatias e sobre o custo de colar textos. [Ler](https://docs.python.org/pt-br/3/builtins/stdtypes.html#common-sequence-operations)
- Documentação do Python em português, `ord` e `chr`. [Ler](https://docs.python.org/pt-br/3/builtins/functions.html#ord)
- Allen Downey, *Pense em Python*, 2. ed., tradução de Sheila Gomes, capítulo 8, Strings. [Ler](https://penseallen.github.io/PensePython2e/08-strings.html)
