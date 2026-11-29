// Etapa 18: capas de destaque (ícones de traço fino) + foto de perfil + prévia em fila
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');const {fontCss,BASE}=require('./common.js');
const L=n=>'file://'+path.resolve('out/kit/nathalia-matos-'+n);
const IC=[
 ['sobre','Sobre','<circle cx="12" cy="8.2" r="3.6"/><path d="M4.8 20c1.3-3.8 4-5.6 7.2-5.6s5.9 1.8 7.2 5.6"/>'],
 ['tecnicas','Técnicas','<path d="M3 13c2.6-3.4 5.6-5 9-5s6.4 1.6 9 5"/><path d="M5.2 11.3L4 8.6M8 9.6L7.2 6.6M12 8.9V5.8M16 9.6l.8-3M18.8 11.3L20 8.6"/><path d="M6 14.6c1.8 1.6 3.8 2.4 6 2.4s4.2-.8 6-2.4"/>'],
 ['resultados','Resultados','<path d="M12 3.5l1.6 4.9 4.9 1.6-4.9 1.6L12 16.5l-1.6-4.9L5.5 10l4.9-1.6z"/><path d="M18.5 15.5l.7 2 2 .7-2 .7-.7 2-.7-2-2-.7 2-.7z"/>'],
 ['avaliacoes','Avaliações','<path d="M12 4l2.3 4.8 5.2.7-3.8 3.6.9 5.2L12 15.8l-4.6 2.5.9-5.2-3.8-3.6 5.2-.7z"/>'],
 ['agenda','Agenda','<rect x="4" y="5.5" width="16" height="14.5" rx="2.5"/><path d="M4 10h16M8.5 3.5v4M15.5 3.5v4M8 14h2M12 14h2M16 14h0"/>'],
 ['cuidados','Cuidados','<path d="M12 3.8c3.2 4 5 6.8 5 9.2a5 5 0 0 1-10 0c0-2.4 1.8-5.2 5-9.2z"/><path d="M9.6 13.6a2.6 2.6 0 0 0 2.4 2.4"/>'],
 ['duvidas','Dúvidas','<circle cx="12" cy="12" r="8.5"/><path d="M9.6 9.6a2.5 2.5 0 1 1 3.6 2.3c-.8.4-1.2 1-1.2 1.9v.4"/><circle cx="12" cy="16.8" r=".4"/>'],
 ['bastidores','Bastidores','<rect x="3.5" y="7" width="17" height="12" rx="2.5"/><path d="M8.5 7l1.4-2.2h4.2L15.5 7"/><circle cx="12" cy="13" r="3.3"/>'],
 ['promocoes','Promoções','<path d="M3.8 12.6V4.5h8.1l8.3 8.3-8.1 8.1z"/><circle cx="8.3" cy="9" r="1.5"/>'],
 ['contato','Contato','<path d="M6.6 4.5h2.9l1.4 3.8-1.9 1.3a10.6 10.6 0 0 0 5.4 5.4l1.3-1.9 3.8 1.4v2.9a1.8 1.8 0 0 1-1.9 1.8A15 15 0 0 1 4.8 6.4a1.8 1.8 0 0 1 1.8-1.9z"/>'],
];
const TH={clara:{bg:'#F2F1ED',ring:'#D6D5D1',ic:'#2A2A2D',sub:'#9A9994'},escura:{bg:'#232325',ring:'#3A3A3D',ic:'#D9D9DC',sub:'#8C8C91'}};
const capa=(svg,t)=>`<div style="position:absolute;inset:0;background:${t.bg}"></div>
<div style="position:absolute;left:240px;top:660px;width:600px;height:600px;border-radius:50%;border:2px solid ${t.ring};display:flex;align-items:center;justify-content:center">
<svg viewBox="0 0 24 24" style="width:290px;height:290px;fill:none;stroke:${t.ic};stroke-width:.9;stroke-linecap:round;stroke-linejoin:round">${svg}</svg></div>`;
(async()=>{const b=await chromium.launch();const p=await b.newPage();
 const shot=async(w,h,body,out,omit)=>{await p.setViewportSize({width:w,height:h});fs.writeFileSync('out/_ds.html',`<html><head>${fontCss}<style>${BASE}</style></head><body style="background:transparent"><div style="width:${w}px;height:${h}px;position:relative;overflow:hidden">${body}</div></body></html>`);await p.goto('file://'+path.resolve('out/_ds.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);await p.screenshot({path:out,type:out.endsWith('.png')?'png':'jpeg',quality:out.endsWith('.png')?undefined:93,omitBackground:!!omit})};
 const meta=[];
 for(const [v,t] of Object.entries(TH))for(const [k,n,svg] of IC){const f=`nathalia-matos-destaque-${k}-${v}.jpg`;await shot(1080,1920,capa(svg,t),'out/destaques/'+f);meta.push({f,n,v})}
 // foto de perfil
 for(const [v,bg,lg] of [['clara','#F2F1ED','monograma-premium.svg'],['escura','#232325','monograma-para-fundo-escuro.svg']]){const f=`nathalia-matos-foto-de-perfil-${v}.jpg`;await shot(1080,1080,`<div style="position:absolute;inset:0;background:${bg};display:flex;align-items:center;justify-content:center"><img src="${L(lg)}" style="width:600px"></div>`,'out/destaques/'+f);meta.push({f,n:'Foto de perfil',v,perfil:1})}
 // prévia em fila (como no perfil)
 for(const v of ['clara','escura']){const t=TH[v];const items=IC.slice(0,5);const W=1080,H=560;
  const row=items.map(([k,n,svg],i)=>`<div style="position:absolute;left:${60+i*200}px;top:210px;width:160px;text-align:center"><div style="width:150px;height:150px;margin:auto;border-radius:50%;padding:5px;border:2px solid #D6D5D1;background:#fff"><div style="width:100%;height:100%;border-radius:50%;background:${t.bg};display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" style="width:62px;fill:none;stroke:${t.ic};stroke-width:1.1;stroke-linecap:round;stroke-linejoin:round">${svg}</svg></div></div><div style="font:400 22px Jost;color:#262626;margin-top:12px">${n}</div></div>`).join('');
  const av=`<div style="position:absolute;left:60px;top:40px;display:flex;align-items:center;gap:26px"><div style="width:120px;height:120px;border-radius:50%;overflow:hidden;border:1px solid #DDD"><img src="${'file://'+path.resolve('out/destaques/nathalia-matos-foto-de-perfil-'+v+'.jpg')}" style="width:100%;height:100%"></div><div><div style="font:600 30px Jost;color:#111">lash_matos</div><div style="font:300 22px Jost;color:#555;margin-top:4px">Nathalia Matos · Lash Design</div></div></div>`;
  const f=`nathalia-matos-destaques-previa-${v}.jpg`;await shot(W,H,`<div style="position:absolute;inset:0;background:#fff"></div>${av}${row}`,'out/destaques/'+f);meta.push({f,n:'Prévia no perfil',v,prev:1})}
 fs.writeFileSync('out/destaques/meta.json',JSON.stringify(meta));await b.close()})();
