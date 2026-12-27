// A tela de foco: o relógio andando, a janela acendendo, o som no fim de cada ciclo e a janelinha flutuante.
// Quem conta o tempo de verdade é o servidor (cronometro.py). Quando um ciclo acaba ou você aperta um botão,
// este arquivo pede a página de novo e troca só o miolo dela.

const segundos = new Worker(document.currentScript.dataset.relogio);
const tituloDaPagina = document.title;
let tela;       // o <main> que está na página
let acabaEm;    // quando a contagem de agora chega a zero, ou null se nada está contando
let janelinha;  // a janela flutuante, quando está aberta

// ---------- a tela ----------

function preparar() {
  tela = document.querySelector('.tela-foco');
  const contando = ['foco', 'pausa'].includes(tela.dataset.fase);
  acabaEm = contando ? Date.now() + Number(tela.dataset.restam) * 1000 : null;

  // Sem recarregar a página, a janelinha continua aberta. "Terminei" e "Continuo depois" saem daqui de vez.
  tela.querySelectorAll('form[data-troca]').forEach((formulario) => formulario.addEventListener('submit', (envio) => {
    envio.preventDefault();
    trocar(formulario.action, { method: 'POST', body: new URLSearchParams(new FormData(formulario)) });
  }));
  const minimizar = tela.querySelector('.minimizar');
  if (minimizar && 'documentPictureInPicture' in window) {
    minimizar.hidden = Boolean(janelinha);
    minimizar.addEventListener('click', abrirJanelinha);
  }
  mostrar();
  desenharJanelinha();
}

async function trocar(endereco, pedido) {
  acabaEm = null;
  try {
    const resposta = await fetch(endereco, pedido);
    const pagina = new DOMParser().parseFromString(await resposta.text(), 'text/html');
    const nova = pagina.querySelector('.tela-foco');
    if (!resposta.ok || !nova) throw new Error('a sessão acabou em outro lugar');
    tela.replaceWith(document.adoptNode(nova));
    preparar();
  } catch {
    location.href = '/foco';  // sem internet ou sem sessão: deixa o navegador mostrar o que houve
  }
}

function mostrar() {
  if (acabaEm === null) {
    document.title = tituloDaPagina;
    return;
  }
  const restam = Math.max(0, Math.ceil((acabaEm - Date.now()) / 1000));
  const texto = String(Math.floor(restam / 60)).padStart(2, '0') + ':' + String(restam % 60).padStart(2, '0');
  escrever(tela.querySelector('.relogio'), texto);
  if (janelinha) escrever(janelinha.document.querySelector('.relogio'), texto);
  if (tela.dataset.fase === 'foco') {
    const luz = (Number(tela.dataset.contados) + Number(tela.dataset.restam) - restam) / Number(tela.dataset.meta);
    tela.querySelector('.vitral').style.setProperty('--luz', luz);
    janelinha?.document.body.style.setProperty('--luz', luz);
  }
  document.title = `${texto} ${tituloDaPagina}`;
  if (restam === 0) acabou();
}

// Um <span> por algarismo, para o relógio não tremer quando o número muda
function escrever(relogio, texto) {
  relogio.replaceChildren(...Array.from(texto, (letra) => {
    const span = relogio.ownerDocument.createElement('span');
    span.textContent = letra;
    return span;
  }));
}

async function acabou() {
  const { som, avisos, fase } = tela.dataset;
  await trocar('/foco');  // o servidor confere o tempo e diz o que vem agora
  if (tela.dataset.fase === fase) return;  // para ele ainda falta um instante: pergunta de novo no próximo segundo
  if (som === '1') tocar(fase === 'foco');
  if (avisos === '1') notificar();
}

// ---------- som e aviso ----------

let audio;
document.addEventListener('click', () => audio?.resume());  // o navegador só libera o som depois de um toque

// Duas notas subindo quando o foco acaba, e descendo quando a pausa acaba
function tocar(subindo) {
  audio ??= new AudioContext();
  const notas = subindo ? [523, 784] : [784, 523];
  notas.forEach((frequencia, n) => {
    const nota = audio.createOscillator();
    const volume = audio.createGain();
    const inicio = audio.currentTime + n * 0.28;
    nota.frequency.value = frequencia;
    volume.gain.setValueAtTime(0.0001, inicio);
    volume.gain.exponentialRampToValueAtTime(0.25, inicio + 0.03);
    volume.gain.exponentialRampToValueAtTime(0.0001, inicio + 0.7);
    nota.connect(volume).connect(audio.destination);
    nota.start(inicio);
    nota.stop(inicio + 0.75);
  });
}

function notificar() {
  if (!('Notification' in window) || Notification.permission !== 'granted') return;
  const texto = { pausa: 'Hora da pausa.', volta: 'A pausa acabou.', fim: 'Você terminou a tarefa?' }[tela.dataset.fase];
  try {
    const aviso = new Notification(texto, { body: tela.dataset.tarefa, icon: tela.dataset.gatinho, tag: 'foco' });
    aviso.onclick = () => { window.focus(); aviso.close(); };
  } catch { /* no Android este tipo de aviso não existe, e o som já tocou */ }
}

// ---------- a janelinha ----------
// O nome técnico é "Document Picture-in-Picture": uma janela pequena que fica por cima dos outros programas.
// Ela depende desta aba: se a aba fechar ou for para outra página, a janelinha fecha junto.

async function abrirJanelinha() {
  janelinha = await window.documentPictureInPicture.requestWindow({ width: 300, height: 330 });
  document.querySelectorAll('link[rel="stylesheet"]').forEach((estilo) => janelinha.document.head.append(estilo.cloneNode()));
  janelinha.document.documentElement.lang = 'pt-BR';
  janelinha.document.title = 'Foco';
  janelinha.document.body.className = 'janelinha';
  janelinha.addEventListener('pagehide', () => {
    janelinha = null;
    const minimizar = tela.querySelector('.minimizar');
    if (minimizar) minimizar.hidden = false;
  });
  tela.querySelector('.minimizar').hidden = true;
  desenharJanelinha();
}

function desenharJanelinha() {
  if (!janelinha) return;
  const pagina = janelinha.document;
  const criar = (tipo, classe, texto = '') => Object.assign(pagina.createElement(tipo), { className: classe, textContent: texto });

  const gato = Object.assign(criar('img', 'gato'), { src: tela.dataset.gatinho, alt: '' });
  const relogio = criar('div', 'relogio');
  escrever(relogio, tela.querySelector('.relogio').textContent.trim());
  relogio.setAttribute('role', tela.dataset.fase === 'fim' ? 'text' : 'timer');
  const frase = criar('p', '', '');
  frase.append(criar('b', '', tela.dataset.frase), criar('span', '', tela.dataset.tarefa));

  // Cada botão daqui aperta o botão igual da página
  const botoes = criar('div', 'botoes');
  tela.querySelectorAll('.botoes button').forEach((original) => {
    const copia = criar('button', original.className, original.textContent);
    copia.addEventListener('click', () => original.click());
    botoes.append(copia);
  });
  pagina.body.dataset.fase = tela.dataset.fase;
  pagina.body.style.setProperty('--luz', Number(tela.dataset.contados) / Number(tela.dataset.meta));
  pagina.body.replaceChildren(criar('div', 'luz'), gato, relogio, frase, botoes);
}

// ---------- começar ----------

if (document.querySelector('.tela-foco')) {
  preparar();
  segundos.onmessage = mostrar;

  // Com a janelinha aberta, os links abrem em outra aba: sair desta página fecharia a janelinha
  document.addEventListener('click', (clique) => {
    const link = clique.target.closest('a');
    if (link && janelinha) link.target = '_blank';
  });

  // Ao voltar para a aba, pergunta de novo ao servidor: a sessão pode ter mudado em outro aparelho
  let escondidaDesde = 0;
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) escondidaDesde = Date.now();
    else if (Date.now() - escondidaDesde > 60000 && tela.dataset.fase !== 'fim') trocar('/foco');
  });
}
