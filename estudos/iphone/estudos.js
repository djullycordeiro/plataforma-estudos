// Estudos: as tarefas da semana na Tela de Início do iPhone.
//
// Este arquivo roda dentro do aplicativo Scriptable, e não no site. Ele pede a semana ao site, desenha a
// lista e avisa quando você marca uma tarefa. Para instalar, abra Ajustes > iPhone no site e siga os passos.
//
// Quem decide a hora de atualizar um widget é o iOS. Aqui só dá para pedir: "não antes de 20 minutos".

const CASA = 'https://ENDERECO';
const COFRE = 'estudos-chave';  // o nome da chave no Keychain, o cofre de senhas do iPhone
const MINUTOS = 20;

const COR = {
  fundo: new Color('#1B122C'), texto: new Color('#FFFFFF'), apagado: new Color('#BBAFD0'),
  vidro: new Color('#A48FD0'), acao: new Color('#FF2F8E'),
};

// ---------- o que fica guardado no iPhone ----------
// A última semana lida, para o widget não ficar vazio sem internet, e as marcas que ainda não chegaram ao site

const arquivos = FileManager.local();
const lugar = arquivos.joinPath(arquivos.documentsDirectory(), 'estudos.json');

function ler() {
  const vazio = { semana: null, lida: null, fila: {} };
  if (!arquivos.fileExists(lugar)) return vazio;  // a primeira vez: ainda não há nada guardado
  try {
    return { ...vazio, ...JSON.parse(arquivos.readString(lugar)) };
  } catch {
    return vazio;  // arquivo pela metade: melhor começar de novo do que parar aqui
  }
}

function gravar(guardado) {
  arquivos.writeString(lugar, JSON.stringify(guardado));
}

// ---------- conversa com o site ----------

async function pedir(caminho, dados) {
  const pedido = new Request(CASA + caminho);
  pedido.timeoutInterval = 15;
  pedido.headers = { 'X-Chave': Keychain.get(COFRE), 'Content-Type': 'application/json' };
  if (dados) {
    pedido.method = 'POST';
    pedido.body = JSON.stringify(dados);
  }
  const resposta = await pedido.loadString();
  const situacao = pedido.response.statusCode;
  if (situacao === 401) throw new Error('chave');
  if (situacao === 404) return null;  // a tarefa foi apagada no site
  return JSON.parse(resposta);        // se vier outra coisa que não a lista, dá erro e vale a última lida
}

// Manda o que você marcou, busca a semana e devolve o que há para mostrar
async function sincronizar() {
  const guardado = ler();
  const [numero, feita] = (args.widgetAction?.id ?? '').split(':');
  if (feita) {
    guardado.fila[numero] = feita === '1';
    const tarefa = guardado.semana?.tarefas.find((t) => String(t.id) === numero);
    if (tarefa) tarefa.feita = feita === '1';
    gravar(guardado);  // antes de falar com o site: se a internet cair agora, a marca não se perde
  }
  let problema = null;
  try {
    for (const [id, valor] of Object.entries(guardado.fila)) {
      await pedir(`/iphone/tarefas/${id}`, { feita: valor });
      delete guardado.fila[id];
      gravar(guardado);
    }
    guardado.semana = await pedir('/iphone/semana');
    guardado.lida = Date.now();
    gravar(guardado);
  } catch (erro) {
    problema = erro.message === 'chave' ? 'chave' : 'internet';
  }
  return { ...guardado, problema };
}

// ---------- o desenho ----------

function escrever(onde, texto, tamanho, cor = COR.texto, forte = false) {
  const linha = onde.addText(texto);
  linha.font = forte ? Font.boldSystemFont(tamanho) : Font.systemFont(tamanho);
  linha.textColor = cor;
  linha.lineLimit = 1;
  return linha;
}

function icone(onde, nome, tamanho, cor) {
  const simbolo = SFSymbol.named(nome);
  simbolo.applyFont(Font.systemFont(tamanho));
  const imagem = onde.addImage(simbolo.image);
  imagem.imageSize = new Size(tamanho, tamanho);
  imagem.tintColor = cor;
}

const placar = ({ tarefas }) => `${tarefas.filter((t) => t.feita).length} de ${tarefas.length}`;

function cabecalho(widget, { semana, lida, problema }, pequeno) {
  const linha = widget.addStack();
  linha.centerAlignContent();
  escrever(linha, pequeno ? 'Semana' : semana.semana, 13, COR.apagado, true);
  linha.addSpacer();
  const hora = new Date(lida).toTimeString().slice(0, 5);
  escrever(linha, problema ? `de ${hora}` : placar(semana), 13, COR.apagado);
  linha.addSpacer(6);
  const atualizar = linha.addStack();
  icone(atualizar, problema ? 'wifi.slash' : 'arrow.clockwise', 13, COR.apagado);
  atualizar.setAction('Atualizar', { id: 'atualizar' });
}

function tarefa(widget, t, pequeno) {
  const linha = widget.addStack();
  linha.centerAlignContent();
  linha.spacing = 8;
  icone(linha, t.feita ? 'checkmark.circle.fill' : 'circle', 18, t.prioridade === 'alta' && !t.feita ? COR.acao : COR.vidro);
  escrever(linha, t.titulo, 15, t.feita ? COR.apagado : COR.texto).minimumScaleFactor = 0.85;
  linha.addSpacer();
  if (!pequeno && !t.feita) escrever(linha, t.quando, 12, t.atrasada ? COR.acao : COR.apagado);
  linha.setAction(`${t.feita ? 'Desmarcar' : 'Marcar'} ${t.titulo}`, { id: `${t.id}:${t.feita ? 0 : 1}` });
}

// Se não couber tudo, o último lugar fica para a tarefa que você acabou de marcar. Assim dá para desfazer um toque errado
function escolher(tarefas, cabem) {
  if (tarefas.length <= cabem) return tarefas;
  const ultima = tarefas.slice(cabem).find((t) => t.feita && t.agora_ha_pouco);
  return ultima ? [...tarefas.slice(0, cabem - 1), ultima] : tarefas.slice(0, cabem);
}

function desenhar(estado, tamanho) {
  const widget = new ListWidget();
  widget.refreshAfterDate = new Date(Date.now() + MINUTOS * 60000);
  const { semana, problema } = estado;

  if (tamanho?.startsWith('accessory')) {  // na Tela Bloqueada cabe só um resumo
    const falta = semana ? semana.tarefas.filter((t) => !t.feita) : [];
    widget.addText(semana ? placar(semana) : 'Estudos');
    if (tamanho === 'accessoryRectangular' && falta[0]) escrever(widget, falta[0].titulo, 13);
    return widget;
  }

  widget.backgroundColor = COR.fundo;
  widget.url = `${CASA}/semana`;
  widget.setPadding(14, 14, 12, 14);
  if (!semana || problema === 'chave') {
    escrever(widget, problema === 'chave' ? 'Falta a chave' : 'Sem internet', 17, COR.texto, true);
    widget.addSpacer(4);
    escrever(widget, problema === 'chave' ? 'Abra o Scriptable e toque neste script.' : 'Tento de novo daqui a pouco.', 13, COR.apagado).lineLimit = 3;
    return widget;
  }
  const pequeno = tamanho === 'small';
  cabecalho(widget, estado, pequeno);
  escolher(semana.tarefas, ['small', 'medium'].includes(tamanho) ? 4 : 11).forEach((t) => {
    widget.addSpacer(8);
    tarefa(widget, t, pequeno);
  });
  if (!semana.tarefas.length) {
    widget.addSpacer(10);
    escrever(widget, 'Nada marcado nesta semana.', 15);
  }
  widget.addSpacer();
  return widget;
}

// ---------- começar ----------

async function pedirChave() {
  const janela = new Alert();
  janela.title = 'Chave do iPhone';
  janela.message = 'Copie a chave no site, em Ajustes > iPhone, e cole aqui.';
  janela.addSecureTextField('chave', '');
  janela.addAction('Guardar');
  janela.addCancelAction('Agora não');
  if (await janela.present() === -1) return false;
  Keychain.set(COFRE, janela.textFieldValue(0).trim());
  return true;
}

let estado = { semana: null, problema: 'chave' };
if (Keychain.contains(COFRE)) estado = await sincronizar();
while (config.runsInApp && estado.problema === 'chave' && await pedirChave()) estado = await sincronizar();

const widget = desenhar(estado, config.runsInApp ? 'large' : config.widgetFamily);
Script.setWidget(widget);
if (config.runsInApp) await widget.presentLarge();
Script.complete();
