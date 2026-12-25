// Menu des langues : retient le choix du visiteur et garde la section affichée
{
  const m=document.querySelector('.lm');
  m.addEventListener('click',e=>{const a=e.target.closest('a[data-l]');if(!a)return;try{localStorage.setItem('cw-lang',a.dataset.l)}catch{}});
  document.addEventListener('click',e=>{if(!m.contains(e.target))m.open=false});
  document.addEventListener('keydown',e=>{if(e.key==='Escape'&&m.open){m.open=false;m.querySelector('summary').focus()}});
}
