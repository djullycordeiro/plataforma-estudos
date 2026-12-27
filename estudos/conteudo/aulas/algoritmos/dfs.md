---
de: Algoritmos
assunto: DFS
resumo: Como visitar tudo o que dá para alcançar indo até o fim de cada caminho antes de voltar.
conferida: 2026-12-26
---

## O labirinto e o fio {#problema}

Você está em um labirinto com um rolo de fio amarrado na entrada. A estratégia é simples: ande por um corredor até não poder mais. Aí volte pelo fio **até o último cruzamento** que ainda tem um corredor não explorado, e siga por ele. Marcando as paredes por onde passou, você visita tudo o que é possível alcançar e nunca anda em círculos.

A **DFS** faz isso em um [grafo](algoritmos/representar). A sigla vem de *depth-first search*, busca em profundidade. Ela vai o mais fundo que consegue por um caminho e só depois volta para tentar outro. A [BFS](algoritmos/bfs) espalha em ondas. A DFS mergulha.

![O mesmo grafo de sete pontos da aula de BFS, com o caminho da DFS destacado: 1, 2, 4, 3, 5, 6, e depois de voltar ao 5, o 7.](fundo.svg "Saindo do 1. As linhas claras são os caminhos usados, e o número ao lado é a ordem da visita.")

## Com recursão, são quatro linhas {#recursiva}

“Visite este e, para cada vizinho ainda não visto, faça a mesma coisa.” A frase já é [recursiva](algoritmos/recursao), e o código é a frase:

```python
def visitar(v, vizinhos, visto):
    visto.append(v)
    for w in vizinhos[v]:
        if w not in visto:
            visitar(w, vizinhos, visto)

vizinhos = {1: [2, 3], 2: [1, 4],
            3: [1, 4, 5], 4: [2, 3, 6],
            5: [3, 6, 7], 6: [4, 5],
            7: [5]}
visto = []
visitar(1, vizinhos, visto)
print(visto)
```

```saida
[1, 2, 4, 3, 5, 6, 7]
```

O fio do labirinto é a pilha de chamadas: quando `visitar(6)` termina sem achar ninguém novo, a execução volta para `visitar(5)`, que estava no meio do `for`, e ela segue para o 7.

Aqui `visto` é uma lista só para mostrar a ordem. Com muitos vértices, use um [conjunto](algoritmos/conjunto#visitados), porque `in` em lista é lento.

## Com a sua própria pilha {#pilha}

A versão recursiva tem um problema no Python: ele [para perto de 1.000 chamadas](algoritmos/recursao#por-dentro) em espera. Um grafo com 50.000 cidades em fila faria 50.000 chamadas, uma dentro da outra. A solução é guardar você os lugares para onde voltar:

::: comando DFS com pilha {#busca}
```python
def alcanca(vizinhos, inicio):
    visto = {inicio}
    pilha = [inicio]
    while pilha:
        v = pilha.pop()
        for w in vizinhos[v]:
            if w not in visto:
                visto.add(w)
                pilha.append(w)
    return visto
```
representa: Devolve o conjunto de todos os vértices a que dá para chegar saindo do início.
letras:
- `visto` | Quem já foi descoberto. Impede de andar em círculos.
- `pilha` | Os descobertos que ainda não mostraram os seus vizinhos.
- `pop()` | Pega o descoberto **mais recente**. É a única diferença para a BFS, que pega o mais antigo.
usar: Para saber o que dá para alcançar, contar grupos, achar círculos e explorar tudo.
condicoes: A distância não sai certa. Para o menor número de passos, use [BFS](algoritmos/bfs).
reconhecer: “Dá para chegar?”, “todos os que têm ligação, direta ou não”, “pinte a região inteira”.
relacoes: Repetida a partir de cada vértice ainda não visto, ela encontra os [componentes](algoritmos/componentes).
:::

A ordem de visita não é a mesma da versão recursiva, porque a pilha guarda todos os vizinhos de uma vez e atende o último primeiro. Para “quem dá para alcançar”, isso não muda nada.

**O custo** é o mesmo da BFS: $O(n + m)$. Cada vértice entra uma vez, e cada aresta é olhada em cada ponta.

## BFS ou DFS? {#qual}

| A pergunta | Use | Por quê |
| Menor número de passos | BFS | as ondas chegam em ordem de distância |
| Dá para chegar? | qualquer uma | as duas visitam tudo |
| Quantos grupos separados? | qualquer uma | idem |
| Há um círculo? | DFS | ela sabe qual é o caminho atual |
| Quantos há abaixo de cada um? | DFS recursiva | a resposta se monta na volta |

## O que a volta ensina {#volta}

Uma vantagem da versão recursiva é que, quando uma chamada termina, **tudo o que está abaixo dela já foi visitado**. Então ela pode devolver um resumo: quantos vértices há ali, qual é o maior valor, qual a profundidade. O primeiro exemplo usa isso.

Pense no que quer saber de um vértice e em como calcular a partir das respostas dos que estão abaixo. É a mesma pergunta da [recursão](algoritmos/recursao#confiar): “se eles me derem a resposta deles, o que falta para a minha?”.

::: cuidado O vizinho de onde você veio
Em ruas de mão dupla, se você foi do 1 para o 2, o 1 aparece na lista de vizinhos do 2, e já está visitado. Isso **não** é um círculo: é a mesma rua, vista da outra ponta. Quem procura círculos em um grafo sem direção precisa lembrar de onde veio e ignorar esse vizinho.
:::

::: confira
Na DFS com pilha, por que `visto.add(w)` fica junto do `append`, e não depois do `pop`?
resposta:
Para que cada vértice entre na pilha uma vez só. Se a marca viesse depois do `pop`, um vértice com cinco vizinhos poderia entrar cinco vezes antes de ser atendido. O resultado seria o mesmo, com mais memória, e seria preciso conferir de novo ao tirar.
:::

## Como reconhecer na questão {#reconhecer}

- **“Todos os que dá para alcançar”, direta ou indiretamente:** DFS ou BFS.
- **“Pinte”, “preencha”, “a região ligada a esta casa”:** a mesma busca, em um tabuleiro.
- **Hierarquia:** chefes e subordinados, pastas e arquivos. DFS recursiva, somando na volta.
- **“Uma tarefa que depende, no fim das contas, dela mesma”:** procurar círculo.
- **Grafo comprido, com 50.000 em fila:** use pilha, e não recursão.

## Exemplos resolvidos {#exemplos}

::: exemplo Quantas pessoas abaixo de cada chefe
Cada pessoa tem uma lista de subordinados diretos. Diga quantas pessoas alguém chefia ao todo, contando os subordinados dos subordinados.

resolucao:
1. **O menor caso:** quem não tem subordinados chefia 0 pessoas.
2. **Se cada subordinado me disser quantos chefia,** a minha resposta é a soma: para cada um, ele próprio mais os dele.
3. **Precisa marcar quem já foi visto?** Não. Cada pessoa tem um chefe só, então não há dois caminhos para chegar à mesma pessoa.
4. **A profundidade** é o número de níveis da empresa. Fica longe do limite de 1.000.

```python
def abaixo(pessoa, equipe):
    total = 0
    for s in equipe[pessoa]:
        total += 1 + abaixo(s, equipe)
    return total

equipe = {"rui": ["lia", "ivo"],
          "lia": ["téo", "ana"],
          "ana": ["edu"],
          "ivo": [], "téo": [], "edu": []}
for p in ["rui", "lia", "ivo"]:
    print(p, abaixo(p, equipe))
```

```saida
rui 5
lia 3
ivo 0
```

A resposta da Lia se monta na volta: o Téo devolve 0, a Ana devolve 1, por causa do Edu, e a soma é (1 + 0) + (1 + 1) = 3.
:::

::: exemplo Tarefas que esperam umas pelas outras
Cada tarefa tem uma lista das tarefas de que depende. Se A espera B, B espera C e C espera A, nenhuma começa nunca. Descubra se há uma espera em círculo.

resolucao:
1. **O grafo tem direção:** a seta sai da tarefa e vai para aquela de que ela depende.
2. **Encontrar uma tarefa já vista não basta.** O site depende do login e do banco, e o login também depende do banco. O banco é encontrado duas vezes, e não há círculo nenhum.
3. **O que caracteriza o círculo** é encontrar uma tarefa que está **no caminho atual**, ou seja, cuja visita começou e ainda não terminou.
4. **Então são três situações:** ainda não vista, **aberta** (no caminho atual) e **fechada** (já terminou, sem problema).

```python
def tem_circulo(depende):
    estado = {}

    def visitar(t):
        estado[t] = "aberta"
        for d in depende[t]:
            if d not in estado:
                if visitar(d):
                    return True
            elif estado[d] == "aberta":
                return True
        estado[t] = "fechada"
        return False

    for t in depende:
        if t not in estado and visitar(t):
            return True
    return False

print(tem_circulo({
    "site": ["login", "banco"],
    "login": ["banco"], "banco": []}))
print(tem_circulo({
    "A": ["B"], "B": ["C"],
    "C": ["A"]}))
```

```saida
False
True
```

O laço do fim começa uma busca em cada tarefa ainda não vista, porque o grafo pode ter partes separadas. A linha que faz tudo é `estado[t] = "fechada"`: ela só roda quando tudo abaixo de `t` já foi conferido.
:::

## Resumo {#resumo}

- DFS vai até o fim de um caminho, volta ao último ponto com opção e tenta a próxima.
- Recursiva: visite, marque e chame para cada vizinho não visto.
- Com pilha: igual à BFS, trocando `popleft` por `pop`. Use quando o grafo pode ser comprido.
- Visita tudo em $O(n + m)$, mas **não** dá a menor distância.
- A versão recursiva pode montar respostas na volta.
- Círculo com direção: encontrar alguém que ainda está aberto.

## Fontes {#fontes}

- Antti Laaksonen, *Competitive Programmer's Handbook*, seções 12.1, Depth-first search, página 117, e 12.3, Applications, página 121. [Livro](https://cses.fi/book/book.pdf)
- cp-algorithms, *Depth First Search*. [Ler](https://cp-algorithms.com/graph/depth-first-search.html)
- cp-algorithms, *Checking a graph for acyclicity and finding a cycle in O(M)*. [Ler](https://cp-algorithms.com/graph/finding-cycle.html)
- MIT 6.006, primavera de 2020, aula 10, Depth-First Search. [Notas de aula](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/)
