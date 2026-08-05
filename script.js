const input = document.querySelector('#file-input');
const dropzone = document.querySelector('#dropzone');
const fileCard = document.querySelector('#file-card');
const fileName = document.querySelector('#file-name');
const fileMeta = document.querySelector('#file-meta');
const remove = document.querySelector('#remove-file');
const start = document.querySelector('#transcribe');
const progressPanel = document.querySelector('#progress-panel');
const progressBar = document.querySelector('#progress-bar');
const progressLabel = document.querySelector('#progress-label');
const result = document.querySelector('#result-panel');

function readableSize(bytes) { return `${(bytes / 1024 / 1024).toFixed(1).replace('.', ',')} MB`; }
function useFile(file) {
  if (!file) return;
  fileName.textContent = file.name;
  fileMeta.textContent = `${file.type.startsWith('video') ? 'Vídeo' : 'Áudio'} · ${readableSize(file.size)}`;
  dropzone.hidden = true; fileCard.hidden = false; start.disabled = false; result.hidden = true;
}
input.addEventListener('change', () => useFile(input.files[0]));
['dragenter','dragover'].forEach(event => dropzone.addEventListener(event, event => { event.preventDefault(); dropzone.classList.add('dragging'); }));
['dragleave','drop'].forEach(event => dropzone.addEventListener(event, event => { event.preventDefault(); dropzone.classList.remove('dragging'); }));
dropzone.addEventListener('drop', event => useFile(event.dataTransfer.files[0]));
remove.addEventListener('click', () => { input.value = ''; dropzone.hidden = false; fileCard.hidden = true; start.disabled = true; });
start.addEventListener('click', () => {
  start.disabled = true; progressPanel.hidden = false; result.hidden = true; progressPanel.scrollIntoView({ behavior: 'smooth', block: 'center' });
  const states = [[18,'Preparando áudio…'],[46,'Identificando palavras…'],[76,'Organizando a transcrição…'],[100,'Finalizando…']];
  states.forEach(([value,label], index) => setTimeout(() => { progressBar.style.width = `${value}%`; progressLabel.textContent = label; if (value === 100) setTimeout(() => { progressPanel.hidden = true; result.hidden = false; result.scrollIntoView({behavior:'smooth',block:'start'}); start.disabled = false; }, 500); }, index * 650));
});
document.querySelector('#copy-button').addEventListener('click', event => { navigator.clipboard.writeText(document.querySelector('#transcript').innerText); event.currentTarget.textContent = 'Copiado!'; setTimeout(() => event.currentTarget.textContent = 'Copiar', 1500); });
document.querySelector('.download-button').addEventListener('click', () => { const blob = new Blob([document.querySelector('#transcript').innerText], {type:'text/plain'}); const link = Object.assign(document.createElement('a'), {href:URL.createObjectURL(blob),download:'transcricao.txt'}); link.click(); URL.revokeObjectURL(link.href); });
