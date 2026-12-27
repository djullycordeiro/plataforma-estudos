// Leva o seu código ao Codeforces ou ao LeetCode e busca o resultado dos envios.
// Nenhum dos dois aceita receber código de outro site: por isso ele vai pela área de transferência (copiar.js).

const botoes = document.querySelectorAll('.levar');

function avisar(texto) {
  document.querySelectorAll('.recado').forEach((recado) => { recado.textContent = texto; });
}

// Pergunta ao site, que pergunta ao Codeforces. A página não recarrega, para não perder o que você digitou.
async function perguntar(endereco, dados) {
  const corpo = new URLSearchParams({ json: 1, codigo: document.querySelector('[name="codigo"]').value, ...dados });
  try {
    const resposta = await fetch(endereco, { method: 'POST', body: corpo });
    return resposta.ok ? await resposta.json() : null;
  } catch {
    return null;
  }
}

if (botoes.length) {
  const { questao, fim, perguntar: endereco } = botoes[0].dataset;
  let esperando = false;  // só depois de abrir a página de envio

  botoes.forEach((botao) => botao.addEventListener('click', async (clique) => {
    const editor = document.querySelector('.editor');
    if (!editor) return;  // sem editor não há o que copiar, e o link abre sozinho
    clique.preventDefault();
    const copiou = await copiar(editor.value.trimEnd() + '\n' + fim);
    esperando = Boolean(endereco);
    const aba = window.open(botao.href, '_blank');
    if (aba) aba.opener = null;  // a página de lá não ganha acesso a esta
    avisar((copiou ? 'Código copiado.' : 'Não deu para copiar. Selecione o código no quadro e copie com Ctrl + C.')
      + (aba ? '' : ' O navegador bloqueou a outra aba: use o link do original, no começo da página.'));
  }));

  // Quando você volta para esta aba, procura o resultado por até um minuto e meio
  document.addEventListener('visibilitychange', async () => {
    if (document.hidden || !esperando) return;
    esperando = false;
    for (let vez = 0; vez < 18 && !document.hidden; vez += 1) {
      const achado = await perguntar(endereco, { pedido: 1 });
      if (achado?.novas.includes(Number(questao))) {
        avisar(achado.texto);
        return;
      }
      avisar(achado?.na_fila.includes(Number(questao)) ? 'O Codeforces está corrigindo…' : 'Esperando o seu envio aparecer…');
      await new Promise((pronto) => { setTimeout(pronto, 5000); });
    }
    avisar('Ainda não achei um envio novo. Se você enviou, marque o que aconteceu.');
    esperando = true;
  });
}

// Na lista do Codeforces: busca os envios novos ao abrir, no máximo de dez em dez minutos
const lista = document.querySelector('[data-conferir]');
if (lista) {
  perguntar(lista.action, {}).then((achado) => {
    if (achado?.novas.length) location.reload();
    else if (achado) {
      const recado = lista.querySelector('[role="status"]');
      if (achado.texto) recado.textContent = achado.texto;
      else if (recado.textContent.includes('ainda não')) recado.textContent = 'Seus envios, vistos agora.';
    }
  });
}
