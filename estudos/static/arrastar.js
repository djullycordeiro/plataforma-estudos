// Arrastar uma tarefa para outro dia, na Semana.
// No HTML, data-tarefa marca o que dá para arrastar e data-dia marca onde dá para soltar.
// Mouse e dedo chegam pelos mesmos eventos, os "pointer". Quem muda o dia é o servidor: soltar só envia um formulário.

const mudanca = document.querySelector('#mudar-de-dia');
const FOLGA = 6;  // pixels: se andou menos do que isso, foi um clique
let peca = null, cartao = null, alvo = null, inicio = null, arrastou = false;

function levantar(ponteiro) {
  arrastou = true;
  peca.setPointerCapture(ponteiro);  // os eventos continuam chegando mesmo fora da janela do navegador
  peca.classList.add('saindo');
  document.body.classList.add('arrastando');
  cartao = document.createElement('div');
  cartao.className = 'levando';
  cartao.textContent = peca.dataset.nome;
  document.body.append(cartao);
}

function levar(x, y) {  // o cartão anda embaixo do ponteiro, ou em cima dele quando a tela acaba
  const { offsetWidth: largura, offsetHeight: altura } = cartao;
  const esquerda = Math.max(8, Math.min(x - largura / 2, innerWidth - largura - 8));
  const topo = y + altura + 28 > innerHeight ? y - altura - 20 : y + 20;
  cartao.style.translate = `${esquerda}px ${topo}px`;
}

function mirar(lugar) {
  alvo?.classList.remove('alvo');
  alvo = lugar && lugar.dataset.dia !== peca.dataset.de ? lugar : null;
  alvo?.classList.add('alvo');
}

function largar() {
  if (cartao) mirar(null);
  cartao?.remove();
  peca?.classList.remove('saindo');
  document.body.classList.remove('arrastando');
  peca = cartao = null;
}

document.addEventListener('pointerdown', (e) => {
  if (!e.isPrimary || e.button !== 0) return;
  arrastou = false;
  peca = e.target.closest('[data-tarefa]');
  inicio = { x: e.clientX, y: e.clientY };
});

document.addEventListener('pointermove', (e) => {
  if (!peca || !e.isPrimary) return;
  if (!cartao && Math.hypot(e.clientX - inicio.x, e.clientY - inicio.y) < FOLGA) return;
  if (!cartao) levantar(e.pointerId);
  levar(e.clientX, e.clientY);
  mirar(document.elementFromPoint(e.clientX, e.clientY)?.closest('[data-dia]'));
});

document.addEventListener('pointerup', (e) => {
  if (!e.isPrimary) return;
  if (alvo) {
    mudanca.elements.tarefa.value = peca.dataset.tarefa;
    mudanca.elements.dia.value = alvo.dataset.dia;
    mudanca.submit();
  }
  largar();
});

// Desistir: a tecla Esc, ou o próprio sistema quando toma o toque para si
document.addEventListener('keydown', (e) => { if (e.key === 'Escape') largar(); });
document.addEventListener('pointercancel', largar);

// Depois de arrastar, o navegador ainda manda um clique, e ele abriria a tarefa
document.addEventListener('click', (e) => { if (arrastou && e.detail) e.preventDefault(); }, true);
