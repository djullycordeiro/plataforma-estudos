# Plataforma de estudos

Um site pessoal para responder a três perguntas: o que estudar nesta semana, o que fazer agora e o que fazer quando uma sessão não acontece.

Feito com Python, Flask e SQLite. Roda só no seu computador ou, com senha, em uma conta grátis do PythonAnywhere.

## Abrir

Dois cliques em `abrir.bat`. O site abre em http://127.0.0.1:5000 e fica no ar enquanto a janela preta estiver aberta.

Para ver o site cheio, com uma semana inventada, abra um terminal nesta pasta e rode `abrir.bat exemplo`. Os dados de exemplo ficam em outro arquivo e não se misturam com os seus.

Você precisa do Python 3.13 instalado. Na primeira vez, o `abrir.bat` cria um ambiente separado, em `.virtualenvs\plataforma-estudos` na sua pasta de usuário, e instala nele o que está em `requirements.txt`.

## O que cada tela faz

| Tela | Para quê |
|---|---|
| Hoje | Mostra quanto falta, a próxima tarefa e o botão Começar. |
| Foco | Conta o tempo da tarefa em ciclos, com pausas entre eles. No Chrome e no Edge, Minimizar abre uma janelinha que fica por cima dos outros programas. |
| Semana | Mostra o plano em sete janelas. No celular, as tarefas vêm em lista, dia por dia. Arraste uma tarefa para passar para outro dia. Quando algo não é feito, oferece reduzir, manter, adiar ou cortar. Quando os seus erros mudam a ordem, sugere trocar uma sessão. |
| Biblioteca | As aulas de cada matéria e trilha, por unidade, com busca no texto. Cada aula termina nos exercícios do mesmo assunto. |
| Montar a semana | Sugere os assuntos, diz o motivo de cada um e divide nos dias em que você tem tempo. |
| Exercícios | SQL e Python rodam e são corrigidos na página. As questões de prova são feitas no papel e anotadas aqui. Há também questões da Maratona Feminina de Programação (MFP), do Codeforces e do LeetCode, para resolver aqui e enviar lá. |
| Erros | Mostra onde você mais erra, o tipo de erro que se repete, o que resolver agora e o que isso mudou na ordem de estudo. Fica no painel de Exercícios. |
| Trilhas | SQL e algoritmos, do primeiro ao último conteúdo, com material e exercícios. |
| Matérias | Disciplinas, aulas, conteúdos e há quantos dias você não estuda cada uma. |
| Cursos | Cursos de outros sites, quase todos grátis, por área, com o motivo de cada um. Dá para salvar, marcar o que você está fazendo, registrar o que já concluiu e pôr um deles na semana. |
| Agenda | Provas, prazos, eventos e quantas horas cabem em cada dia. |
| Ajustes | Duração do foco e das pausas, usuário do Codeforces, widget do iPhone, cópia dos dados e senha. |

## Onde ficam os dados

Em `dados/estudos.db`, um arquivo só. A cada dia de uso o site guarda uma cópia em `dados/copias` e mantém as 14 mais recentes. Para voltar a uma cópia, feche o site e ponha a cópia no lugar de `estudos.db`.

As imagens das provas ficam em `dados/questoes`.

A pasta `dados` está no `.gitignore`: ela não vai para o GitHub. Prova de professor não é material para publicar.

## Como a semana é montada

O código está em `estudos/sugestoes.py`. Primeiro ele escolhe a matéria ou a trilha. Cada uma soma pontos:

| O que conta | Pontos |
|---|---|
| Prova ou prazo em até 7, 14, 30 ou 60 dias | 60, 45, 25 ou 10 |
| Sem estudo há 14, 7 ou 3 dias | 15, 10 ou 5 |
| Trilha de prioridade alta, média ou baixa | 20, 12 ou 6 |
| Matéria em curso ou prevista | 20 ou 6 |
| Cada objetivo a que ela serve | 5 |
| Cada questão para refazer | 4, até o limite de 24 |

No empate, vem antes a matéria com mais horas de aula.

A cada rodada, entra um assunto de quem tem mais pontos por sessão já recebida. Assim, quem está na frente ganha mais sessões, mas não todas.

Depois ele escolhe o assunto. Nas matérias, vale a chance de cair vezes o que falta para você acertar tudo, e a base de um assunto vem antes dele. O que está na ementa e nunca caiu vem por último. Nas trilhas, vem o próximo da ordem que ainda não está pronto. A chance é uma contagem do passado, não uma previsão.

Por último, ele divide nos dias:

- de cada hora que você informou, 50 minutos viram estudo e 10 ficam livres;
- o mesmo dia só repete matéria quando não há outra;
- depois das 19h só entram sessões de até 30 minutos;
- dia marcado como sem estudo fica vazio, e dia sem tempo informado também.

## Como os erros mudam o estudo

O código está em `estudos/analise.py`. Não é inteligência artificial: são contas com o que você marca, e dá para refazer cada uma à mão.

**O acerto de cada assunto.** Entram as 10 últimas respostas dele. Certa vale 1, em parte vale meio e errada vale 0:

```
acerto = (soma + 2) ÷ (respostas + 4)
```

Com 1 certa, 1 em parte e 2 erradas, a soma é 1,5 e o acerto é (1,5 + 2) ÷ (4 + 4) = 0,44. O +2 e o +4 evitam conclusão apressada: sem eles, um erro só daria 0% e um acerto só daria 100%. Com eles, dão 40% e 60%.

**A ordem dos assuntos.** Nas matérias, a ordem vem desta conta, do maior valor para o menor:

```
valor = (provas em que caiu ÷ provas antigas) × (1 − acerto)
```

Com menos de 3 respostas, erro já faz o assunto subir, mas acerto ainda não o faz descer. Nas trilhas a ordem é fixa, e vai para o fim o assunto que tem todos os exercícios feitos e 70% certos ou mais.

**O tipo do erro.** Ao errar, um toque diz se você não sabia o conteúdo, errou a conta, leu errado ou ficou sem tempo. O site mostra o que fazer em cada caso. Quando “não sabia o conteúdo” se repete em um assunto, a próxima sessão dele volta a ser de estudo, e não de exercícios.

**Quando a questão volta.** Errada, em 2 dias. Feita em parte, em 4. Depois de corrigida, ela ainda volta em 7 e em 21 dias, para mostrar se ficou na memória. A que você acerta de primeira não volta.

**Testar código não é errar.** Rodar uma resposta que ainda não passou guarda o código como rascunho. Só vira erro se você disser o que faltou.

**A semana já montada só muda com o seu OK.** Quando um assunto passa na frente de uma sessão marcada, o site sugere a troca. “Trocar” dá para desfazer. “Deixar assim” encerra a conversa: aquela sessão não recebe outra sugestão.

## As aulas

Estão em `estudos/conteudo/aulas`: uma pasta por matéria ou trilha, e um arquivo de texto por assunto, que abre em qualquer editor. Todo assunto tem a sua, menos o Treino de 45 min, de SQL, que é só prática. Toda aula tem a explicação desde o começo, cartões de fórmulas, comandos ou conceitos, exemplos resolvidos, como reconhecer o assunto em uma questão, um resumo e as fontes.

Cada cartão responde às mesmas perguntas: o que representa, o que é cada letra e a unidade dela, quando usar, que condições precisam valer, como reconhecer na questão e com o que se liga.

- **De onde vem o conteúdo.** O texto é escrito para o site, com base nas fontes citadas no fim de cada aula. Dos livros pagos (Halliday, Boyce, Rosen, Cormen e Silberschatz), só o sumário foi lido: eles entram como leitura indicada, com capítulo e seção, e a conferência foi feita nas fontes de acesso livre. As questões de prova não entram nas aulas, porque estes arquivos podem ser publicados e as provas não.
- **O que é conferido.** As consultas SQL rodam de verdade no banco de treino, e o resultado que aparece é o que saiu. Os testes rodam cada programa em Python, comparam com a saída escrita na aula e refazem cada tabela-verdade.
- **Como a aula acha o assunto.** O alto do arquivo diz a matéria e o título do assunto. Quando o site abre, ele liga os dois. Depois dá para mudar o título sem perder a aula.
- **Ler uma aula não é dominar.** “Terminei de ler” marca o dia e passa o assunto para “estudando”. Quem diz que você domina é você.
- **Depois de um erro**, o site leva à parte da aula que ajuda: a explicação, se você não sabia o conteúdo; os exemplos, se errou a conta; como reconhecer, se leu errado.

Para escrever uma aula nova, copie uma que já existe. O que dá para usar no texto está no alto de `estudos/aulas.py`. Se faltar uma parte, se um link estiver errado ou se um exemplo não rodar, os testes avisam.

## Os cursos complementares

A lista está em `estudos/conteudo/cursos/cursos.json`, dividida por área. Cada curso traz o que ensina, o que pede antes, nível, duração, idioma, preço, certificado, link e o motivo de estar ali. Entram cursos grátis e alguns que pedem a assinatura do AWS Skill Builder. Nesses, o campo `acesso` diz “na assinatura” ou “só no plano anual”, e a lista mostra isso na linha do curso. O idioma é só uma informação: não conta a favor nem contra. O que foi conferido e ficou de fora aparece no fim da página, com o motivo.

- **De onde vêm os dados.** Da página oficial de cada curso, lida no dia que está no alto do arquivo ou, se ele entrou depois, no próprio curso. Quando a página não diz alguma coisa, como as horas ou o certificado, o site conta isso em vez de calcular por conta própria.
- **O que fica no banco.** Só o que é seu: o que você salvou, está fazendo ou concluiu, e os cursos que você acrescentou.
- **“No seu ritmo”** divide a duração do curso pelas horas por semana que você informou na Agenda.

Para trocar uma recomendação, mude o arquivo. Se um curso que você marcou sair de lá, ele continua nos seus.

## O foco em ciclos

O código está em `estudos/cronometro.py`. A sessão é uma só, com um tempo de foco, uma pausa curta, outro foco e, depois de alguns ciclos, uma pausa longa. O padrão é 25, 5 e 15 minutos, com 4 ciclos.

- **Só o foco conta como estudo.** A pausa é a sessão com o relógio parado.
- **Sessão começada não é sessão concluída.** Quem encerra antes do fim fica com o tempo guardado, e a tarefa continua aberta.
- **Quando a pausa acaba, o foco espera por você.** Ele não recomeça sozinho, para não contar tempo de quem não voltou.
- **Não sobra um pedaço pequeno.** Se depois da pausa faltariam menos de 10 minutos, o ciclo vai direto até o fim.
- **A janelinha** usa um recurso do navegador chamado Document Picture-in-Picture. O navegador escolhe onde ela abre na primeira vez, e depois se lembra de onde você a deixou. Ela fecha se você fechar a aba do site.

## Exercícios

Os de SQL e Python estão em `estudos/conteudo/exercicios`, em arquivos que dá para ler e mudar. Quando o site abre, o banco fica igual aos arquivos, e as suas tentativas continuam lá.

- **SQL:** a sua consulta e a solução rodam em um banco de treino, na memória, e os resultados são comparados. Depois tudo se repete com outros dados.
- **Python:** a resposta roda em outro programa, `estudos/executor.py`, com 5 segundos para passar em todos os testes.

### Questões da MFP, do Codeforces e do LeetCode

Estão em `03_mfp.toml`, `04_codeforces.toml` e `05_leetcode.toml`. São 62 questões das MFPs de 2023 a 2026, 64 do Codeforces e 51 do LeetCode, da mais fácil à mais difícil em cada etapa.

- **O enunciado é um resumo escrito para este site**, com exemplos próprios e o link do original. O texto e os testes de lá não são copiados, porque são de quem os escreveu.
- **Passar aqui não garante passar lá.** Os testes daqui são menores. Quem dá a palavra final é o juiz do Codeforces ou do LeetCode.
- **Enviar.** Nenhum dos dois aceita receber código de outro site. O botão copia o seu código e abre a página de envio: lá você só cola e escolhe a linguagem.
- **O resultado do Codeforces volta sozinho.** Com o seu usuário em Ajustes, `estudos/fontes.py` lê a lista pública dos seus envios. Os envios feitos dentro de grupos, como o da MFP, não aparecem nessa lista: esses você marca com “Passou lá” ou “Não passou”.
- **Tirar da lista** esconde uma questão sem apagar as suas tentativas. Dá para trazer de volta.

Questão de papel se cadastra no site, em Exercícios, Nova questão. Para trazer várias de uma vez, monte uma pasta como `estudos/conteudo/exemplo` e rode:

```powershell
& "$HOME\.virtualenvs\plataforma-estudos\Scripts\python.exe" -m estudos.importar "CAMINHO_DA_PASTA"
```

O que vem assim entra como “a conferir”, até você comparar com o original. Importar de novo não repete nem apaga nada.

## Como o código está dividido

| Arquivo | O que tem |
|---|---|
| `estudos/migracoes/` | As tabelas do banco, com um comentário em cada decisão. A 001 é o começo, a 002 traz as questões, a 003 o tipo do erro, a 004 as aulas e a 005 os cursos. |
| `estudos/plano.py` | As regras: o que atrasou, onde a tarefa cabe e o que cortar primeiro. |
| `estudos/sugestoes.py` | O que estudar na semana, e por quê. |
| `estudos/questoes.py` | As questões, as tentativas, o dia em que cada uma volta e a conta do que mais cai. |
| `estudos/analise.py` | O que as suas respostas dizem: onde você mais erra e que tipo de erro se repete. |
| `estudos/pratica.py` | A correção de SQL e de Python. |
| `estudos/aulas.py` | Lê o texto de cada aula e transforma em página. Também faz a busca da Biblioteca. |
| `estudos/formulas.py` | Desenha as fórmulas: lê a escrita do LaTeX e devolve MathML, que o navegador entende. |
| `estudos/catalogo.py` | Junta a lista de cursos com o que você marcou em cada um. |
| `estudos/importar.py` | Traz um pacote de provas para o banco. |
| `estudos/fontes.py` | As questões da MFP, do Codeforces e do LeetCode, e a leitura dos seus envios. |
| `estudos/cronometro.py` | O tempo de estudo, os ciclos e as pausas. |
| `estudos/telas/` | Um arquivo por tela: recebe o clique, chama as regras e escolhe a página. |
| `estudos/templates/` | O HTML de cada página. |
| `estudos/static/estilo.css` | As cores, as fontes e as medidas. |
| `estudos/formularios.py` | Confere tudo o que é digitado antes de gravar. |
| `estudos/seguranca.py` | Quem pode entrar e o que pode ser enviado. |
| `estudos/senha.py` | A senha do site na internet e a chave do iPhone. |
| `estudos/iphone/estudos.js` | O widget. Roda no iPhone, dentro do Scriptable. |
| `estudos/comandos.py` | Comandos para o console: senha esquecida e aviso de mudança de endereço. |
| `estudos/conteudo/` | As trilhas e os cursos, em JSON, os exercícios e as aulas. Ao abrir, o site cadastra as trilhas que faltam e não mexe nas outras. |

Para ler o código pela primeira vez, siga esta ordem: `001_inicio.sql`, `plano.py`, `telas/hoje.py` e `templates/hoje.html`.

## O que acontece quando você clica em Começar

1. O navegador envia um formulário para `/foco/comecar/12`, em que 12 é o número da tarefa.
2. `seguranca.py` confere se o envio saiu de uma página deste site.
3. A função `comecar`, em `telas/foco.py`, busca a tarefa e chama `cronometro.comecar`.
4. `cronometro.py` grava no banco a hora em que o relógio começou.
5. O site manda o navegador abrir `/foco`, que mostra quanto falta.

Quem conta o tempo é o servidor. O JavaScript de `foco.js` só atualiza os números na tela. Por isso dá para fechar o navegador no meio da sessão sem perder nada.

## Por que foi feito assim

- **Flask, e não um framework maior.** Cada endereço do site é uma função que dá para ler inteira.
- **Páginas prontas no servidor, quase sem JavaScript.** Menos peças para entender e manter. Os scripts são curtos, um por assunto: o relógio e a janelinha, a tecla Tab no editor, os botões de copiar, a busca dos envios e o arrastar da Semana.
- **SQLite.** O banco é um arquivo: não precisa instalar servidor, e copiar o arquivo já é o backup.
- **SQL escrito à mão, sem ORM.** ORM é uma camada que escreve o SQL por você. Aqui ele ficou de fora porque as consultas também servem de treino.
- **As regras não sabem o que é uma página.** `plano.py` recebe o banco e a hora e devolve dados. Assim cada regra pode ser testada sozinha.
- **Aulas em arquivos de texto, e não no banco.** Dá para ler, corrigir e ver o que mudou em cada uma. No banco fica só o que é seu: o dia em que você leu.
- **Fórmulas sem biblioteca de fora.** O navegador já desenha MathML. `formulas.py` tem umas 200 linhas e só conhece o que as aulas usam. Um comando desconhecido dá erro no teste.

## No iPhone

O widget mostra as tarefas da semana na Tela de Início, e um toque marca ou desmarca. Ele roda dentro do [Scriptable](https://apps.apple.com/br/app/scriptable/id1405459188), um aplicativo gratuito que executa JavaScript. Assim não é preciso criar um aplicativo nem pagar o programa de desenvolvedores da Apple. Os passos estão no site, em Ajustes, iPhone.

- **Como conversa com o site.** Ele pede `/iphone/semana` e envia as marcas para `/iphone/tarefas/<número>`. Em vez da senha, manda uma chave que só serve para isso e que você pode cancelar.
- **O iOS decide quando atualizar.** O script pede “não antes de 20 minutos”, mas o iPhone pode demorar mais. A seta do widget atualiza na hora.
- **Sem internet**, ele mostra a última lista e envia as suas marcas quando a conexão voltar.
- **O que falta conferir.** O script foi testado em um imitador do Scriptable no computador. Em um iPhone, o desenho pode mudar um pouco.

## Pôr na internet, no PythonAnywhere

A conta gratuita basta. Os comandos vão em um console **Bash** do PythonAnywhere, e `SEU_USUARIO` é o seu usuário de lá, em minúsculas no endereço.

1. Baixe o código e prepare o Python:

```text
git clone https://github.com/djullycordeiro/plataforma-estudos.git
mkvirtualenv --python=/usr/bin/python3.13 estudos
pip install -r plataforma-estudos/requirements.txt
```

2. Na aba **Web**, escolha **Add a new web app**, **Manual configuration** e **Python 3.13**. Em **Virtualenv**, escreva `estudos`.
3. Ainda na aba Web, abra o **WSGI configuration file**, apague tudo e ponha:

```python
import os
import sys

os.environ["ESTUDOS_ENDERECO"] = "SEU_USUARIO.pythonanywhere.com"
sys.path.insert(0, "/home/SEU_USUARIO/plataforma-estudos")

from estudos import criar_app
application = criar_app()
```

4. Ligue **Force HTTPS** e clique em **Reload**.
5. No console, veja o código do primeiro acesso com `cat plataforma-estudos/dados/codigo-de-acesso.txt`. Abra o site, digite o código e crie a senha.

Para levar os dados que já existem, baixe uma cópia em Ajustes, envie o `.zip` pela aba **Files** e abra dentro de `plataforma-estudos/dados` antes do passo 4.

**Uma vez por mês**, entre no PythonAnywhere e clique no botão da aba Web que mantém o site no ar. Sem isso, a conta gratuita desliga o site. Os dados não se perdem.

**Para atualizar o código:** `cd ~/plataforma-estudos && git pull`, e depois **Reload** na aba Web.

**Esqueceu a senha?** No console, dentro de `plataforma-estudos`: `workon estudos` e `flask --app estudos esqueci-a-senha`. Ele mostra um código para criar outra.

## Segurança

**Neste computador** não há senha, e o site só responde a ele. **Na internet**, quando existe a variável `ESTUDOS_ENDERECO`, nada abre sem senha, só por HTTPS e só nesse endereço.

- **A senha não fica guardada.** O banco tem um resumo dela (hash, com scrypt), que serve para conferir e não para descobrir. O mesmo vale para a chave do iPhone.
- **Primeiro acesso.** Só cria a senha quem tem o código que o site sorteia e escreve em `dados`.
- **Quem chuta espera.** Depois de 5 erros, o mesmo endereço de rede fica 15 minutos sem poder tentar.
- **Trocar a senha** tira do site todos os outros aparelhos.
- **Os exercícios de Python e SQL rodam no servidor**, com tempo contado. Isso é seguro porque só entra quem tem a senha. `ESTUDOS_RODA_CODIGO=0` desliga.
- **O que vale nos dois casos:** código secreto em cada formulário (contra envios feitos por outros sites), valores separados do SQL (contra injeção), texto digitado que nunca vira HTML ou script, e chave dos cookies sorteada em cada instalação, fora do código.

As fontes vêm do Google Fonts. Sem internet, o site funciona com as fontes do Windows.

## Testes

```powershell
$python = "$HOME\.virtualenvs\plataforma-estudos\Scripts\python.exe"
& $python -m pip install -r requirements-testes.txt
& $python -m pytest testes
```

Eles cobrem as regras do plano, das sugestões e da análise dos erros, a correção dos exercícios, as aulas, os cursos, o cronômetro, a senha, o widget, a segurança e o caminho de uso de cada tela. Levam de três a quatro minutos.

## O que ainda não tem

Exercícios em todos os assuntos das matérias, foto de questão enviada pelo site, leitura automática de prova, simulado com tempo e outras trilhas.
