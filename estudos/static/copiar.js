// Copia um texto da página. Botões com data-copiar="#onde" já funcionam sozinhos.

async function copiar(texto) {
  try {
    await navigator.clipboard.writeText(texto);
    return true;
  } catch {
    // Alguns navegadores só deixam copiar o que está selecionado em um campo
    const campo = document.createElement('textarea');
    campo.value = texto;
    document.body.append(campo);
    campo.select();
    const copiou = document.execCommand('copy');
    campo.remove();
    return copiou;
  }
}

document.querySelectorAll('[data-copiar]').forEach((botao) => botao.addEventListener('click', async () => {
  const origem = document.querySelector(botao.dataset.copiar);
  const copiou = await copiar(origem.value ?? origem.textContent.trim());
  botao.parentElement.querySelector('[role="status"]').textContent = copiou ? 'Copiado.' : 'Não deu para copiar. Selecione o texto e copie à mão.';
}));
