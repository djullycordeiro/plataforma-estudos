// Marcou "Mostrar um aviso do navegador": pede a permissão na hora. Sem ela, a caixa não fica marcada.

const avisos = document.querySelector('#avisos');

avisos?.addEventListener('change', async () => {
  if (!avisos.checked) return;
  const resposta = 'Notification' in window ? await Notification.requestPermission() : 'denied';
  if (resposta !== 'granted') {
    avisos.checked = false;
    document.querySelector('#recado-avisos').textContent = 'Este navegador está bloqueando os avisos daqui. Libere nas permissões do site, ao lado do endereço.';
  }
});
