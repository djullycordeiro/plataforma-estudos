---
de: AED
assunto: Recursão
resumo: Como escrever uma função que chama a si mesma, o que acontece por dentro e como evitar que ela refaça as mesmas contas.
conferida: 2026-12-26
---

## Em que lugar da fila eu estou? {#problema}

Você está no meio de uma fila enorme e quer saber a sua posição, sem sair do lugar. Pergunte à pessoa da frente: “qual é a sua posição?”. Ela também não sabe, então pergunta à da frente dela. A pergunta vai andando, até chegar à primeira pessoa. Essa sabe a resposta sem perguntar a ninguém: “1”.

Aí a resposta volta. Cada pessoa soma 1 ao que ouviu e responde para trás. Quando chega em você, está pronta.

Repare em duas coisas. Todo mundo fez **a mesma pergunta**, só que com uma fila menor na frente. E alguém tinha que saber responder sem perguntar, ou ela nunca voltaria. Isso é **recursão**.

## Uma função que chama a si mesma {#ideia}

A fila, em Python:

```python
def posicao(na_frente):
    if na_frente == 0:
        return 1
    return posicao(na_frente - 1) + 1

print(posicao(0), posicao(3))
```
```saida
1 4
```

Toda função recursiva tem as mesmas duas partes:

::: conceito Função recursiva {#forma}
```python
def resolver(problema):
    if pequeno:
        return resposta_direta
    parte = resolver(menor)
    return completar(parte)
```
representa: Uma função que resolve um problema usando a resposta do mesmo problema em um tamanho menor.
letras:
- o **caso base** | o `if`: um problema tão simples que se responde sem chamar ninguém
- o **passo** | a chamada `resolver(menor)`: a mesma função, com um problema menor
- o final | `completar(parte)`: o que falta fazer com a resposta que voltou
usar: Quando o problema tem dentro dele cópias menores de si mesmo: sequências definidas pelos termos anteriores, pastas dentro de pastas, [árvores](aed/arvores).
condicoes: Cada chamada tem que ficar **mais perto** do caso base, e não pode pular por cima dele.
reconhecer: “Usando recursão”, “defina recursivamente”, uma fórmula em que $f(n)$ aparece dos dois lados.
relacoes: É a mesma forma da indução, que você vê em Matemática Discreta: um caso inicial e um passo. Tudo o que se faz com recursão também se faz com laço, e o contrário.
:::

### O que acontece por dentro {#pilha}

Cada chamada fica **parada**, esperando a de baixo responder. O computador empilha essas chamadas em uma área da memória, a **pilha de execução**. Esta versão da soma de 1 até $n$ mostra a ida e a volta:

```python
def soma(n, recuo=""):
    print(recuo + f"soma({n})")
    if n == 1:
        resposta = 1
    else:
        resposta = n + soma(n - 1, recuo + "   ")
    print(recuo + f"devolve {resposta}")
    return resposta

soma(4)
```
```saida
soma(4)
   soma(3)
      soma(2)
         soma(1)
         devolve 1
      devolve 3
   devolve 6
devolve 10
```

Leia de cima até o meio: é a ida, e nenhuma conta foi feita ainda. Do meio até o fim: é a volta, e é nela que as somas acontecem.

A pilha tem limite. O Python para com um `RecursionError` perto de mil chamadas empilhadas, que é o limite de fábrica. Por isso, para percorrer uma lista de um milhão de itens, use um laço.

::: cuidado Sem chegada, a recursão não para
Sem o caso base, ou com um passo que não chega nele, a função se chama até estourar a pilha. É o equivalente recursivo do laço infinito.
:::

## Como escrever a sua {#escrever}

O segredo é **não** tentar acompanhar todas as chamadas na cabeça. Faça quatro perguntas:

1. **O que a função devolve?** Uma frase, sem falar de como.
2. **Qual é o menor problema**, e qual é a resposta dele?
3. **Se alguém me desse a resposta do problema menor, o que faltaria fazer?** Acredite que ela vem certa. É o “salto de fé”.
4. **O problema fica mesmo menor** a cada chamada, até cair no caso base?

Um exemplo: escrever um texto ao contrário.

1. `ao_contrario(texto)` devolve as letras na ordem inversa.
2. O menor texto é o vazio, e a resposta é ele mesmo.
3. Se eu tivesse o resto do texto já invertido, faltaria pôr a primeira letra no **fim**.
4. O resto tem uma letra a menos. Chega ao vazio.

```python
def ao_contrario(texto):
    if texto == "":
        return ""
    return ao_contrario(texto[1:]) + texto[0]

print(ao_contrario("amor"))
```
```saida
roma
```

Cada pergunta virou um pedaço do código. A linha do `return` é a resposta da terceira.

## De uma sequência para o código {#sequencia}

É o pedido mais comum em prova: dão uma definição matemática e pedem a função. A definição **já é** a recursão. Quantos valores iniciais ela tiver, tantos casos base a função terá.

De quantos jeitos dá para subir uma escada de $n$ degraus, subindo 1 ou 2 por vez? O último passo foi de 1 ou de 2. Então os jeitos de chegar ao degrau $n$ são os de chegar ao $n - 1$ mais os de chegar ao $n - 2$:

$$
\begin{aligned}
f(0) &= 1, \quad f(1) = 1 \\
f(n) &= f(n-1) + f(n-2)
\end{aligned}
$$

```python
def jeitos(n):
    if n <= 1:
        return 1
    return jeitos(n - 1) + jeitos(n - 2)

print([jeitos(n) for n in range(8)])
```
```saida
[1, 1, 2, 3, 5, 8, 13, 21]
```

::: cuidado Dois termos para trás, dois casos base
Se a fórmula usa $f(n-2)$, um caso base só não basta. Com apenas `if n == 0`, a chamada `jeitos(1)` pediria `jeitos(-1)`, que passa direto pelo zero e nunca mais para.
:::

## Quando a recursão refaz as contas {#custo}

A função `jeitos` está certa, e é um desastre para números grandes. Veja quem ela chama para responder `jeitos(5)`:

![Árvore de chamadas de jeitos(5): o 3 aparece duas vezes, o 2 três vezes e o 1 cinco vezes](chamadas.svg "Em rosa, a mesma conta feita duas vezes, com tudo o que vem embaixo dela.")

São 15 chamadas para responder uma pergunta com 6 respostas diferentes. Cada degrau a mais multiplica o trabalho por uns 1,6. Com 30 degraus já são 2.692.537 chamadas. Esse crescimento é **exponencial**, e a prova costuma chamar isso de “recursão cega”: ela não lembra do que já calculou.

A saída é lembrar:

::: conceito Memoização {#memo}
```python
prontos = {0: 1, 1: 1}

def jeitos(n):
    if n not in prontos:
        prontos[n] = jeitos(n - 1) + jeitos(n - 2)
    return prontos[n]
```
representa: Uma recursão que anota cada resposta. Antes de calcular, ela olha se já está anotada.
letras:
- `prontos` | o caderno de respostas, que já começa com os casos base
- `if n not in prontos` | só calcula o que ainda não calculou
- `prontos[n] = ...` | anota antes de devolver
usar: Quando a mesma pergunta aparece várias vezes na árvore de chamadas.
condicoes: A resposta só pode depender dos parâmetros. Se ela muda com o tempo, a anotação fica velha.
reconhecer: “Alternativa mais eficiente”, “evitar recalcular”, uma recursão com **duas ou mais** chamadas no passo.
relacoes: Cada valor é calculado uma vez só: o tempo cai de exponencial para $O(n)$, e a memória gasta é $O(n)$. Em Python, `@functools.cache` em cima da função faz o mesmo.
:::

Dá para ir além. Cada termo só precisa dos dois anteriores, então um **laço** com duas variáveis resolve, sem caderno e sem pilha:

```python
def jeitos(n):
    anterior, atual = 1, 1
    for _ in range(n - 1):
        anterior, atual = atual, anterior + atual
    return atual

print(jeitos(5), jeitos(100))
```
```saida
8 573147844013817084101
```

| Versão | Tempo | Memória |
|---|---|---|
| recursão cega | exponencial | $O(n)$, a pilha |
| com memoização | $O(n)$ | $O(n)$ |
| com laço | $O(n)$ | $O(1)$ |

::: confira
A função `ao_contrario` precisa de memoização?
resposta:
Não. Ela faz **uma** chamada só em cada passo, então nenhuma conta se repete. A memoização ajuda quando as chamadas se abrem em duas ou mais e voltam a se encontrar.
:::

## Recursão ou laço? {#quando}

- **Laço**, quando é uma coisa depois da outra: percorrer uma lista, somar, contar. É mais rápido e não gasta pilha.
- **Recursão**, quando os dados se abrem em partes iguais ao todo: pastas, árvores, expressões com parênteses. Com laço, você teria que cuidar de uma pilha à mão.
- **Recursão**, também, quando dividir o problema ao meio o deixa muito menor, como na potência do exemplo abaixo.

## Como reconhecer na questão {#reconhecer}

| O enunciado diz | O que fazer |
|---|---|
| dá $f(0)$, $f(1)$ e $f(n)$ em função dos anteriores | [copie a definição](#sequencia) para o código |
| “implemente usando recursão” | caso base, passo, e nada de laço |
| “alternativa mais eficiente” | [memoização](#memo), ou um laço com duas variáveis |
| “o que esta função devolve?” | faça a tabela da [ida e da volta](#pilha) com um número pequeno |
| “por que não termina?” | o passo não chega no caso base |
| pastas, árvores, listas dentro de listas | uma chamada para cada filho |

## Exemplos resolvidos {#exemplos}

::: exemplo Uma sequência de prova
Uma sequência começa com $S(0) = 1$ e $S(1) = 3$, e segue $S(n) = 3S(n-1) - S(n-2)$. Escreva a função recursiva, e depois uma versão mais rápida.
resolucao:
1. **Casos base.** São dois valores iniciais, então dois casos.
2. **O passo** é a própria fórmula:

   ```python
   def s(n):
       if n == 0:
           return 1
       if n == 1:
           return 3
       return 3 * s(n - 1) - s(n - 2)

   print([s(n) for n in range(7)])
   ```
   ```saida
   [1, 3, 8, 21, 55, 144, 377]
   ```

3. **Confira à mão** um termo: $S(2) = 3 \cdot 3 - 1 = 8$. Certo.
4. **O problema.** São duas chamadas por passo, então as contas se repetem e o tempo é exponencial.
5. **A versão rápida** guarda só os dois últimos:

   ```python
   def s(n):
       anterior, atual = 1, 3
       for _ in range(n):
           anterior, atual = atual, 3 * atual - anterior
       return anterior

   print([s(n) for n in range(7)])
   ```
   ```saida
   [1, 3, 8, 21, 55, 144, 377]
   ```

O tempo passou para $O(n)$, e a memória, para $O(1)$. Devolver `anterior`, e não `atual`, faz a função acertar também com $n = 0$.
:::

::: exemplo O tamanho de uma pasta
Uma pasta tem arquivos, com tamanho, e outras pastas. Qual é o tamanho total?
resolucao:
1. **O que devolve.** A soma de tudo o que há dentro, em qualquer nível.
2. **Caso base.** Um arquivo: o tamanho dele.
3. **Passo.** Uma pasta: a soma dos tamanhos de cada coisa que está nela. Cada uma é um arquivo ou outra pasta, e a **mesma** função resolve as duas.

   ```python
   def tamanho(item):
       if isinstance(item, int):
           return item
       return sum(tamanho(dentro) for dentro in item.values())

   casa = {
       "fotos": {"praia.jpg": 40, "festa": {"bolo.jpg": 25, "video.mp4": 300}},
       "notas.txt": 1,
   }
   print(tamanho(casa))
   ```
   ```saida
   366
   ```

4. **Fica menor?** Cada chamada desce um nível, e as pastas têm fim.

Não importa quantas pastas haja uma dentro da outra. Com laços, você precisaria saber isso antes, ou montar uma pilha.
:::

::: exemplo Potência com poucas multiplicações
Calcule $2^{100}$ sem multiplicar 99 vezes.
resolucao:
1. **A ideia.** $2^{100}$ é $2^{50}$ vezes ele mesmo. Basta calcular $2^{50}$ **uma vez**, e multiplicar o resultado por si.
2. **Se o expoente é ímpar**, sobra um fator: $2^{25} = 2^{12} \cdot 2^{12} \cdot 2$.
3. **Caso base.** Qualquer número elevado a zero é 1.

   ```python
   def potencia(base, expoente):
       if expoente == 0:
           return 1
       metade = potencia(base, expoente // 2)
       if expoente % 2 == 0:
           return metade * metade
       return metade * metade * base

   print(potencia(2, 10), potencia(2, 100))
   ```
   ```saida
   1024 1267650600228229401496703205376
   ```

4. **O custo.** O expoente cai pela metade a cada chamada: 100, 50, 25, 12, 6, 3, 1, 0. São 8 chamadas, e não 100. O tempo é $O(\log n)$.

O cuidado está em guardar `metade` em uma variável. Quem escreve `potencia(base, expoente // 2) * potencia(base, expoente // 2)` calcula tudo duas vezes, e perde a vantagem inteira.
:::

::: exemplo Por que esta não termina?
Esta função deveria contar quantos pares de meias há em $n$ meias. Com 6 ela devolve 3. Com 7, dá erro. Por quê?

```python
def pares(n):
    if n == 0:
        return 0
    return 1 + pares(n - 2)

print(pares(6))
```
```saida
3
```

resolucao:
1. **Siga as chamadas com 7:** 7, 5, 3, 1, −1, −3… O zero foi pulado.
2. **A causa.** O passo anda de 2 em 2, e o caso base só reconhece um número. Falta o caso do ímpar.
3. **O conserto.** O caso base precisa pegar todo mundo que chega: menos de duas meias não formam par.

   ```python
   def pares(n):
       if n < 2:
           return 0
       return 1 + pares(n - 2)

   print(pares(6), pares(7))
   ```
   ```saida
   3 3
   ```

Regra prática: se o passo tira $k$, teste a função com $k$ números seguidos.
:::

## Resumo {#resumo}

- Caso base: responde sem chamar ninguém. Passo: chama com um problema menor.
- As contas acontecem na volta. Cada chamada parada ocupa um lugar na pilha.
- Para escrever, acredite que a chamada menor funciona, e diga o que falta.
- Sequência com dois termos para trás: dois casos base.
- Duas chamadas no passo quase sempre pedem memoização, ou um laço.
- Dados dentro de dados pedem recursão. Uma coisa depois da outra pede laço.

## Fontes {#fontes}

- Allen Downey, *Pense em Python*, 2. ed., seções 5.8 a 5.11 ([recursão e recursão infinita](https://penseallen.github.io/PensePython2e/05-cond-recur.html)) e 6.5 a 6.7 ([o salto de fé](https://penseallen.github.io/PensePython2e/06-funcoes-result.html)). Livro aberto, em português.
- Miller e Goldman, MIT 6.031, *Software Construction*, 2021, leitura 14, [Recursion](https://web.mit.edu/6.031/www/fa21/classes/14-recursion/): [a estrutura](https://web.mit.edu/6.031/www/fa21/classes/14-recursion/#structure_of_recursive_implementations), [recursão ou laço](https://web.mit.edu/6.031/www/fa21/classes/14-recursion/#when_to_use_recursion_rather_than_iteration) e [os erros comuns](https://web.mit.edu/6.031/www/fa21/classes/14-recursion/#common_mistakes_in_recursive_implementations).
- Cormen, Leiserson, Rivest e Stein, *Algoritmos: teoria e prática*, 3. ed., Campus, 2012, seção 2.3, sobre dividir para conquistar. É da bibliografia da disciplina.
- Documentação do Python: [functools.cache](https://docs.python.org/pt-br/3/library/functools.html#functools.cache), a memoização pronta, e [sys.getrecursionlimit](https://docs.python.org/pt-br/3/library/sys.html#sys.getrecursionlimit), o limite da pilha.
