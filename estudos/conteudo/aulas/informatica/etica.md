---
de: Informática
assunto: Ética profissional
resumo: Os deveres de quem faz sistemas, a diferença entre legal e certo, e um roteiro para analisar qualquer caso.
conferida: 2026-12-26
---

## A entrega é amanhã {#problema}

Você trabalha no aplicativo de uma rede de farmácias. É quinta-feira, e a entrega é na sexta. Testando outra coisa, você muda um número no endereço da página e aparece a receita médica de outra pessoa. Muda de novo, e aparece mais uma. Qualquer pessoa pode fazer isso.

Você avisa quem chefia. A resposta: “Ninguém vai descobrir. A gente entrega e arruma depois.”

E agora? Nenhuma linha de código resolve essa parte. Mas ela também não depende só de coragem ou de opinião. Existem deveres escritos para quem trabalha com computação, e existe um jeito organizado de pensar. No fim da aula, você volta a este caso com os dois na mão.

## É permitido, foi combinado, é certo? {#tres}

São três perguntas diferentes, e cada uma tem um dono:

| Pergunta | Quem responde | O que acontece se você não cumpre |
|---|---|---|
| É permitido? | a **lei** | processo, multa, prisão |
| Foi combinado? | o **contrato** e as regras da empresa | advertência, demissão |
| É certo? | a **ética** | alguém é prejudicado, e a confiança acaba |

Quase sempre as três dão a mesma resposta. A ética aparece quando elas discordam, ou quando a lei ainda não falou do assunto, o que é comum com tecnologia nova.

Um caso em que elas discordam: o cliente pergunta se o prazo está mantido. Você já sabe que não, e responde “está tudo sob controle”. Nenhuma polícia vai aparecer. Mesmo assim, você enganou alguém que vai tomar decisões com base nessa resposta.

Outra dupla que cai em prova é **moral** e **ética**. No dia a dia, as duas palavras se misturam. No estudo, a **moral** é o conjunto de regras e valores que um grupo segue. A **ética** é a reflexão sobre essas regras: por que elas existem, e se são boas. “Aqui ninguém fala mal do código do colega” é uma regra moral da equipe. Perguntar se essa regra protege as pessoas ou esconde erros é fazer ética.

## O código de ética da SBC {#codigo}

A Sociedade Brasileira de Computação, a SBC, tem um código de ética. A versão atual é de 2024 e vem de uma linha internacional: adapta o código da federação mundial, a IFIP, que adaptou o da ACM, dos Estados Unidos. Ele vale para quem trabalha, para quem ensina e para quem **estuda** computação.

::: conceito Código de ética da SBC {#sbc}
representa: Os deveres que a área de computação assumiu em público, numerados e divididos em quatro partes.
letras:
- parte 1, princípios gerais | sociedade, evitar danos, honestidade, justiça, respeito à criação, privacidade, sigilo
- parte 2, no trabalho | qualidade, competência, regras, revisão, riscos, acesso autorizado, segurança
- parte 3, para quem lidera | o bem público no centro, e cuidado ao mudar ou desligar um sistema
- parte 4, cumprimento | seguir o código, e agir quando alguém o desrespeita
usar: Para dar nome ao que está em jogo em um caso. “Isso fere o 1.6” é um argumento. “Acho feio” não é.
condicoes: Ele não é lei, e ele mesmo avisa que não é um algoritmo: não entrega a resposta pronta. Quando dois deveres brigam, o que pesa mais é o bem público.
reconhecer: “Quais princípios foram violados?”, “o que o profissional deveria fazer?”.
relacoes: Várias partes dele também estão na [lei](#lei), como a privacidade e o acesso autorizado.
:::

Cada dever pode ser lido como uma pergunta. Estes são os que mais aparecem:

| Dever | A pergunta que ele faz |
|---|---|
| 1.1 sociedade | quem ganha e quem perde com isto? |
| 1.2 evitar danos | alguém pode se machucar, perder dinheiro ou ser exposto? |
| 1.3 honestidade | estou contando os limites e os problemas? |
| 1.4 justiça | algum grupo é tratado pior? dá para reclamar? |
| 1.5 criação dos outros | de quem é isto, e [com que licença](informatica/software#licenca)? |
| 1.6 privacidade | preciso mesmo deste dado? a pessoa sabe? |
| 1.7 sigilo | quem me contou isto espera que eu guarde? |
| 2.5 riscos | o que acontece quando falhar? |
| 2.6 competência | sei fazer isto, ou tenho que dizer que não sei? |
| 2.8 acesso | alguém me autorizou a entrar? |
| 2.9 segurança | está protegido, e dá para corrigir depois? |

Dois deles enganam:

- **Estar aberto não é estar autorizado (2.8).** Um sistema que qualquer pessoa consegue acessar não vira, por isso, um sistema que qualquer pessoa pode vasculhar.
- **O sigilo tem um limite (1.7).** Quando há prova de violação da lei, o caso pode ser levado às autoridades competentes. A elas, e não a uma rede social.

### E se a regra estiver errada?

O dever 2.3 manda conhecer e cumprir as regras. Ele também manda **contestar** as que causam dano, primeiro pelos caminhos que existem: uma conversa, um e-mail, um comitê. Quem decide descumprir uma regra tem que pensar nas consequências e responder por elas.

## Um roteiro para analisar um caso {#roteiro}

A opinião vem rápido, e é por isso que ela engana. O roteiro abaixo junta o código da SBC com o método do Centro Markkula, que estuda ética aplicada. Ele obriga a olhar os fatos antes da resposta:

::: conceito Roteiro de seis passos {#passos}
```texto
1 fatos
2 quem é atingido
3 deveres em conflito
4 saídas
5 escolha e teste
6 a quem contar
```
representa: A ordem em que se analisa um caso, da informação à ação.
letras:
- fatos | o que se sabe e o que ainda falta descobrir
- quem é atingido | todo mundo, inclusive quem não está na sala
- deveres em conflito | dois lados, cada um com o nome do dever
- saídas | pelo menos três, porque “fazer ou não fazer” quase nunca é tudo
- escolha e teste | se todos soubessem o que você decidiu, você manteria?
- a quem contar | quem tem poder para resolver, por escrito
usar: Em qualquer questão que conte uma história e pergunte o que fazer.
condicoes: Não pule os fatos. Uma resposta firme sobre um fato errado continua errada.
reconhecer: “Analise a situação”, “você concorda com a decisão?”, “o que deveria ter sido feito?”.
relacoes: O terceiro passo usa os deveres do [código da SBC](#sbc).
:::

### De volta à farmácia {#farmacia}

1. **Fatos.** Dá para ver receitas de outras pessoas trocando um número. O que falta descobrir: alguém já fez isso? O registro de acessos responde.
2. **Quem é atingido.** Os clientes, porque uma receita conta de que doença a pessoa trata. A farmácia, que perde a confiança e pode ser multada. A equipe, e você.
3. **Deveres em conflito.** De um lado, o prazo e a ordem de quem chefia (2.3). Do outro, evitar danos (1.2), privacidade (1.6) e segurança (2.9). O segundo lado protege gente que nem sabe do risco. Ele pesa mais.
4. **Saídas.** Entregar e calar. Adiar tudo. Contar na Internet. Ou entregar na sexta **com a tela de receitas desligada**, corrigir e ligar depois.
5. **Escolha e teste.** A última saída cumpre quase todo o prazo e não expõe ninguém. No teste, “entregar e calar” não passa: você não ia querer que os clientes lessem essa decisão. Contar na Internet ensina a falha a quem quer abusar dela.
6. **A quem contar.** A quem chefia, por escrito, com o risco e a proposta. Se não adiantar, à pessoa encarregada dos dados na empresa, função que a lei manda existir.

Repare que a boa resposta não foi “desobedecer”. Foi achar uma saída que quem chefia consegue aceitar.

## A lei que anda junto {#lei}

Alguns desses deveres já são lei no Brasil. A **LGPD**, a Lei Geral de Proteção de Dados, chama de **dado pessoal** tudo o que se liga a uma pessoa identificada ou que dê para identificar. Alguns são **sensíveis** e pedem mais cuidado: saúde, religião, opinião política, origem racial, biometria. A receita da farmácia é um deles.

O art. 6 traz dez princípios. Eles também funcionam como perguntas:

| Princípio | A pergunta |
|---|---|
| finalidade | para que você quer este dado? |
| adequação | o uso combina com o que foi dito à pessoa? |
| necessidade | dá para fazer com menos dados? |
| livre acesso | a pessoa consegue ver o que você guarda? |
| qualidade | está certo e atualizado? |
| transparência | a explicação é clara? |
| segurança | está protegido? |
| prevenção | o que foi feito **antes** de dar problema? |
| não discriminação | o uso prejudica alguém de forma ilegal? |
| responsabilização | você consegue provar que cumpriu os outros nove? |

Se os dados vazarem e houver risco para as pessoas, a empresa tem que avisar a autoridade nacional **e as próprias pessoas** (art. 48).

Na outra ponta está o Código Penal. Invadir o aparelho de alguém para obter, mudar ou destruir dados, sem autorização, é crime, com reclusão de um a quatro anos e multa (art. 154-A). Quem trabalha com segurança faz testes de invasão todos os dias. A diferença entre o trabalho e o crime é a **autorização**, de preferência escrita e dizendo até onde o teste vai.

::: confira
Um site de receitas de bolo pede o CPF para mostrar a página. Que princípios da LGPD estão em jogo?
resposta:
O primeiro é a **necessidade**: ninguém precisa de CPF para ler uma receita. Também a **finalidade**: para que ele seria usado? Se o site não explica, falta ainda a **transparência**. E há um risco à toa: um dado que não foi pedido não pode vazar.
:::

## Quando o programa machuca {#therac}

Entre junho de 1985 e janeiro de 1987, uma máquina de radioterapia chamada **Therac-25** deu, em seis acidentes conhecidos, doses de radiação muito acima do previsto. Houve mortes e ferimentos graves. O caso é estudado até hoje porque a causa estava, em parte, no programa.

A máquina tinha dois modos, e trocar de um para o outro levava uns 8 segundos. Se quem operava corrigisse os dados na tela nesse intervalo, o programa não percebia a mudança. A tela mostrava uma coisa, e a máquina fazia outra.

O mais importante vem agora. Um modelo **anterior** tinha o mesmo erro no programa, e ninguém se feriu. Ele tinha travas físicas: quando algo saía do lugar, um fusível queimava, e a máquina parava. No modelo novo, a empresa confiou no programa e tirou as travas.

![Dois caminhos. No modelo anterior, o programa erra, a trava física segura e a máquina para. No Therac-25, o programa erra, não há trava e a dose sai errada](travas.svg "O erro era o mesmo. O que mudou foi não haver mais nada depois dele.")

Leia o caso com o código da SBC na mão:

| O que aconteceu | Dever em jogo |
|---|---|
| a análise de segurança deixou o programa de fora | avaliar os riscos (2.5) |
| a tela dizia só “Malfunction 54”, e o manual não explicava | sistema seguro e fácil de usar (2.9) |
| a empresa respondia que a dose errada era impossível | honestidade sobre os limites (1.3) |
| os avisos dos hospitais não foram investigados a fundo | evitar danos (1.2) |

Procurar **a pessoa que errou uma linha** não explica o desastre. Todo programa tem erros. O que faltou foi tudo o que devia existir em volta: revisão, teste, trava, mensagem clara e alguém que levasse a sério o primeiro aviso.

## A profissão no Brasil {#profissao}

Para programar no Brasil, a lei não pede diploma nem registro em um conselho, como pede na medicina. A SBC defende essa liberdade. Ser livre não quer dizer sem regras: valem a lei, o contrato e o código de ética.

A área é grande, e cada caminho encontra uns deveres mais do que outros:

| Área | O que faz | O dever que mais aparece |
|---|---|---|
| desenvolvimento | constrói o sistema | qualidade e revisão (2.1 e 2.4) |
| testes | procura o erro antes de quem vai usar | dizer o que encontrou, mesmo na véspera (1.3) |
| dados e inteligência artificial | acha padrões e faz previsões | justiça e privacidade (1.4 e 1.6) |
| segurança | testa e vigia as defesas | acesso só com autorização (2.8) |
| infraestrutura | mantém tudo no ar | robustez e cuidado ao mudar (2.9 e 3.6) |

## Como reconhecer na questão {#reconhecer}

| O enunciado fala de | Pense em |
|---|---|
| uma história com uma decisão difícil | o [roteiro](#passos) |
| “quais princípios foram violados?” | os números do [código da SBC](#sbc) |
| dado pedido sem motivo, vazamento | [LGPD](#lei): necessidade, finalidade, segurança |
| entrar em um sistema “só para mostrar a falha” | acesso autorizado (2.8) e art. 154-A |
| um programa que acerta “na média” | justiça (1.4): meça cada grupo |
| “foi erro do programador” | o que faltou em volta, como no [Therac-25](#therac) |

## Exemplos resolvidos {#exemplos}

::: exemplo O programa que acerta 95%
Uma empresa usa um programa para escolher currículos. O teste teve 1 000 pessoas que deveriam passar: 900 do grupo A e 100 do grupo B. O programa recusou por engano 18 do grupo A e 32 do grupo B. A propaganda diz “95% de acerto”. É verdade? O que falta contar?
resolucao:
1. **A conta da propaganda:**

   $$ \frac{18 + 32}{1\,000} = 0{,}05 $$

   São 5% de erro, ou seja, 95% de acerto. O número é verdadeiro.
2. **A conta por grupo:**

   $$ \frac{18}{900} = 0{,}02 \qquad \frac{32}{100} = 0{,}32 $$

   O erro é de 2% no grupo A e de 32% no grupo B, 16 vezes maior.
3. **Por que a média escondeu.** O grupo A é nove vezes maior, e quase todo o peso é dele.
4. **Os deveres.** Justiça (1.4), porque um grupo é tratado pior. Honestidade (1.3), porque a propaganda esconde o limite. Riscos (2.5), porque o código pede cuidado extra com programas que aprendem com dados.
5. **O que fazer.** Mostrar o erro de cada grupo, ver se o B aparece pouco nos dados de treino, e dar um caminho para reclamar. A LGPD garante que a pessoa peça a revisão de uma decisão tomada só por um programa (art. 20).

**Confira:** $18 + 32 = 50$, e 50 em 1 000 são 5%. O caso é inventado, mas o problema é real: um estudo de 2018 mediu programas que tentam dizer, pela foto do rosto, se a pessoa é homem ou mulher. O erro chegava a 34,7% com mulheres de pele escura e ficava em até 0,8% com homens de pele clara.
:::

::: exemplo A porta aberta
Uma pessoa descobre que o sistema da escola mostra as notas de qualquer estudante, se você trocar o número no endereço. Para provar, ela baixa as notas da escola inteira e publica a lista. “O sistema estava aberto”, diz ela. Analise.
resolucao:
1. **Os fatos.** A falha existe, e a culpa por ela é de quem fez o sistema.
2. **O argumento dela.** Estar aberto não é estar autorizado (2.8). Achar uma janela aberta não dá o direito de entrar.
3. **O que ela causou.** As notas são dados pessoais. Quem se prejudicou foram os estudantes, que não têm culpa de nada: privacidade (1.6) e danos (1.2).
4. **O risco para ela.** Baixar dados de outras pessoas sem autorização pode virar caso de polícia, mesmo com boa intenção.
5. **O que fazer.** Parar na primeira prova, sem baixar mais nada. Avisar a escola por escrito, com o caminho da falha. Dar um prazo para a correção. Não divulgar enquanto estiver aberto.

**Confira:** a resposta cobra os dois lados. Dizer só “a escola errou” ou só “ela errou” deixa metade do caso de fora.
:::

::: exemplo O prazo que não dá
A empresa prometeu um sistema em 2 semanas. Você calcula 6. Quem chefia pede: “Diz que dá, e depois a gente vê.” O que você responde?
resolucao:
1. **Os deveres.** Honestidade (1.3): o cliente vai se planejar com essa data. Qualidade (2.1): para caber em 2 semanas, os testes vão embora.
2. **O outro lado.** A empresa pode perder o cliente, e isso afeta a equipe inteira.
3. **As saídas.** Prometer e falhar. Recusar. Ou oferecer em 2 semanas uma **parte** que já seja útil, e o resto em outra data.
4. **A resposta.** “Em 2 semanas dá para entregar o cadastro e a busca, testados. O pagamento precisa de mais 4. Posso mostrar a conta?”
5. **O registro.** Mande o cálculo por escrito. Se a decisão for outra, fica claro com que informação ela foi tomada.

**Confira:** você não mentiu, não deixou o cliente na mão e deu a quem chefia uma proposta para levar.
:::

::: exemplo A lanterna que quer a sua agenda
Um aplicativo de lanterna pede acesso aos contatos, à localização e ao microfone. Nos termos de uso, que têm 40 páginas, está escrito que os dados podem ser vendidos. É aceitável?
resolucao:
1. **Necessidade.** Acender a luz não depende de nenhum desses dados. O princípio já falhou.
2. **Finalidade e adequação.** A pessoa quer uma lanterna. Vender a agenda dela não combina com isso.
3. **Transparência.** Está escrito, mas em 40 páginas. A lei pede informação clara e fácil de achar.
4. **Quem é atingido.** Também os amigos: os números deles estão na agenda, e ninguém perguntou nada a eles.
5. **A conclusão.** O “aceito” no fim de um texto que ninguém lê não resolve. O aplicativo deveria pedir só a câmera, onde fica a luz, e viver de outra coisa, como uma versão paga.

**Confira:** a análise usa os princípios um a um. “É invasivo” seria só uma opinião.
:::

::: exemplo O código do emprego antigo
No emprego novo, você precisa de um módulo que já escreveu no anterior. Ele está no seu computador de casa. Dá para usar?
resolucao:
1. **De quem é.** O que foi feito por causa do trabalho é de [quem contratou](informatica/software#trabalho), mesmo que você tenha escrito cada linha.
2. **Os deveres.** Respeitar a criação dos outros (1.5) e o sigilo (1.7): o código pode mostrar como a outra empresa funciona.
3. **O que é seu.** O conhecimento. Você sabe como se resolve o problema, e a [ideia é livre](informatica/software#direito-de-autor).
4. **O que fazer.** Escrever de novo, do zero, sem abrir o arquivo antigo. Ou usar uma biblioteca de código aberto que faça o mesmo. E apagar a cópia de casa, que nem deveria existir.

**Confira:** a lei e a ética deram a mesma resposta. Nem sempre é assim, e por isso vale olhar as duas.
:::

## Resumo {#resumo}

- A lei diz se é permitido. O contrato diz se foi combinado. A ética pergunta se é certo.
- Moral é o conjunto de regras de um grupo. Ética é a reflexão sobre essas regras.
- O código da SBC dá nome e número aos deveres. Quando eles brigam, o bem público pesa mais.
- O roteiro: fatos, quem é atingido, deveres, saídas, escolha e a quem contar.
- LGPD: peça só o necessário, explique para quê, proteja e saiba provar.
- Estar aberto não é estar autorizado.
- Um desastre quase nunca vem de um erro só. Pergunte o que faltou em volta.

## Fontes {#fontes}

- SBC, [Código de Ética e Conduta Profissional](https://www.sbc.org.br/wp-content/uploads/2024/07/C-digo-de-tica-e-Conduta-Profissional_Resolucao_002-2024.pdf), Resolução 02, de 2024: os números dos deveres usados na aula são os dele.
- Markkula Center for Applied Ethics, [A Framework for Ethical Decision Making](https://www.scu.edu/ethics/ethics-resources/a-framework-for-ethical-decision-making/), 2021, em inglês: a base do roteiro.
- Antônio Macena Figueiredo e Dirce Guilhem, [Ética e moral](https://repositorio.unb.br/handle/10482/2334), *INTERthesis*, v. 5, n. 1, 2008, p. 29–46: a diferença entre as duas palavras.
- [Lei Geral de Proteção de Dados](https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm), Lei 13.709, de 2018: arts. 5 (dado pessoal e sensível), 6 (princípios), 20 (revisão), 41 (encarregado) e 48 (aviso de vazamento).
- [Código Penal](https://www.planalto.gov.br/ccivil_03/decreto-lei/del2848compilado.htm), art. 154-A, com a redação de 2021.
- Nancy Leveson e Clark Turner, [An Investigation of the Therac-25 Accidents](https://web.mit.edu/6.033/2004/wwwdocs/papers/Therac_1.html), *IEEE Computer*, v. 26, n. 7, 1993, p. 18–41, em inglês.
- Joy Buolamwini e Timnit Gebru, [Gender Shades](https://proceedings.mlr.press/v81/buolamwini18a.html), 2018, em inglês: os números sobre análise de rosto.
- SBC, [a liberdade do exercício profissional](https://www.sbc.org.br/wp-content/uploads/2024/07/16.05.31-Defesa-da-Liberdade-do-Exercicio-Profissional.pdf), 2016.
- Da bibliografia da matéria, para ir além: Patrícia Ashley (org.), *Ética e Responsabilidade Social nos Negócios*, Saraiva, 2005.
