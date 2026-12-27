// Só bate os segundos. Roda à parte (é um "worker") porque o navegador atrasa os relógios de uma aba
// que não está à vista, e os daqui não: assim o aviso toca na hora, mesmo com você em outro programa.
setInterval(() => postMessage(null), 1000);
