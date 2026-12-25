// Altimètre : interpole l'altitude entre les étapes pendant le défilement
{
  const stops=[...document.querySelectorAll('[data-m]')],g=document.getElementById('gauge'),out=g.querySelector('output'),
    links=[...g.querySelectorAll('a')],{sep,u}=g.dataset,calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
  let wait=false;
  const draw=()=>{
    wait=false;
    const y=innerHeight/2,p=stops.map(s=>{const r=s.getBoundingClientRect();return r.top+r.height/2});
    let i=p.findLastIndex(v=>v<=y),m;
    if(i<0){i=0;m=+stops[0].dataset.m}
    else if(i===p.length-1)m=+stops[i].dataset.m;
    else{let k=(y-p[i])/(p[i+1]-p[i]);k=calm?Math.round(k):Math.min(1,Math.max(0,(k-.3)/.4));const a=+stops[i].dataset.m,b=+stops[i+1].dataset.m;m=a+(b-a)*k*k*(3-2*k)}
    m=Math.round(m);
    out.textContent='\u2066'+(m<0?'−':'')+String(Math.abs(m)).replace(/(\d)(\d{3})$/,'$1'+sep+'$2')+'\u2069\u00a0'+u;
    const near=p.reduce((n,v,j)=>Math.abs(v-y)<Math.abs(p[n]-y)?j:n,0);
    links.forEach((a,j)=>a.classList.toggle('on',j===Math.max(0,near-1)));
    g.classList.toggle('off',stops.at(-1).getBoundingClientRect().bottom<innerHeight*.6);
  };
  const ask=()=>{if(!wait){wait=true;requestAnimationFrame(draw)}};
  addEventListener('scroll',ask,{passive:true});addEventListener('resize',ask);addEventListener('load',draw);draw();
}
