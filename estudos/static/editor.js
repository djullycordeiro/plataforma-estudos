// O quadro de escrever código. Sem este arquivo ele continua funcionando, só com menos conforto.
// Tab põe 4 espaços, Enter repete o recuo da linha de cima e Ctrl + Enter roda.

const editor = document.querySelector('.editor');

if (editor) {
  let soltarTab = false;  // depois de Esc, o próximo Tab sai do quadro, para quem navega pelo teclado

  function escrever(texto) {
    // execCommand mantém o Ctrl + Z funcionando, o que mexer em editor.value não faz
    document.execCommand('insertText', false, texto);
  }

  editor.addEventListener('keydown', (tecla) => {
    const { selectionStart: aqui, value } = editor;
    const linha = value.slice(value.lastIndexOf('\n', aqui - 1) + 1, aqui);

    if (tecla.key === 'Escape') {
      soltarTab = true;
      return;
    }
    if (tecla.key === 'Tab' && !tecla.shiftKey && !soltarTab) {
      tecla.preventDefault();
      escrever('    ');
    } else if (tecla.key === 'Enter' && (tecla.ctrlKey || tecla.metaKey)) {
      tecla.preventDefault();
      editor.form.requestSubmit();
    } else if (tecla.key === 'Enter') {
      tecla.preventDefault();
      const recuo = linha.match(/^ */)[0];
      escrever('\n' + recuo + (/:\s*$/.test(linha) ? '    ' : ''));
    }
    soltarTab = false;
  });
}
