const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
const {fontCss,K,grain,STAR,BASE}=require('./common.js');
const PX=12; // px per mm
const CT={ig:'@nathaliamatos.lash',wa:'(00) 00000-0000',end:'Rua Exemplo, 123 · Cidade'};
const G='#232325',BONE='#F7F6F3',GOLD='#C6A867',GR='#3A3A3D',SIL='#8C8C91';
// faces: [name, wmm, hmm, html]
const faces=[];
const face=(name,w,h,inner,bg)=>faces.push({name,w,h,html:`<div class="f" style="width:${(w+6)*PX}px;height:${(h+6)*PX}px;background:${bg};position:relative;overflow:hidden"><div style="position:absolute;inset:${3*PX}px;">${inner}</div>${grain(bg===G?.10:.05)}</div>`});
// cartão de visita 90x50
face('cartao-visita-frente',90,50,`<div style="height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:${3*PX}px"><img src="${K('monograma-para-fundo-escuro.svg')}" style="height:${21*PX}px"></div>`,G);
face('cartao-visita-verso',90,50,`<div style="height:100%;display:grid;grid-template-columns:1.15fr 1px 1fr;align-items:center;padding:0 ${7*PX}px;gap:${6*PX}px;color:${GR}">
 <div style="text-align:center"><img src="${K('assinatura-grafite.svg')}" style="width:100%"></div>
 <div style="height:${26*PX}px;background:#C9C8C4"></div>
 <div style="font-size:${2.55*PX}px;line-height:1.9;font-weight:300;letter-spacing:.03em">
   <div class="lbl" style="font-size:${1.9*PX}px;color:${SIL};margin-bottom:${1.6*PX}px">Agendamentos</div>
   <div>${CT.wa}</div><div>${CT.ig}</div><div style="font-size:${2.1*PX}px;white-space:nowrap">${CT.end}</div>
   <div style="margin-top:${1.6*PX}px">${STAR(GOLD,2.6*PX)}</div></div></div>`,BONE);
// fidelidade
face('cartao-fidelidade-frente',90,50,`<div style="height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:${2.2*PX}px;color:#ECEBE8">
 <img src="${K('monograma-para-fundo-escuro.svg')}" style="height:${15*PX}px">
 <div class="lbl" style="font-size:${2.3*PX}px;letter-spacing:.45em;color:${GOLD}">Cartão Fidelidade</div></div>`,G);
const slots=Array.from({length:10},(_,i)=>`<div style="width:${9.5*PX}px;height:${9.5*PX}px;border-radius:50%;border:${0.25*PX}px solid ${i==9?GOLD:'#B9B8B4'};display:flex;align-items:center;justify-content:center;font:300 ${2.2*PX}px Jost;color:${i==9?GOLD:'#A4A39F'}">${i==9?STAR(GOLD,3.6*PX):i+1}</div>`).join('');
face('cartao-fidelidade-verso',90,50,`<div style="height:100%;display:flex;flex-direction:column;justify-content:center;padding:0 ${7*PX}px;gap:${3*PX}px;color:${GR}">
 <div style="display:flex;justify-content:space-between;align-items:baseline"><div style="font:500 ${4.2*PX}px 'Cormorant Garamond';letter-spacing:.02em">Seu olhar, sempre em dia</div><div class="lbl" style="font-size:${1.7*PX}px;color:${SIL}">Nathalia Matos</div></div>
 <div style="display:grid;grid-template-columns:repeat(5,auto);justify-content:space-between;row-gap:${2*PX}px">${slots}</div>
 <div style="display:flex;justify-content:space-between;font-size:${1.9*PX}px;font-weight:300;letter-spacing:.04em;color:#6E6D70"><span>A cada 9 manutenções, a 10ª é um presente nosso.</span><span>Nome ______________</span></div></div>`,BONE);
// cuidados 100x150
const tips=[['As primeiras 24 horas','Evite molhar os fios, vapor, sauna e piscina.'],['Higiene diária','Lave com shampoo próprio para cílios e uma escovinha macia.'],['Penteie todos os dias','Use a escovinha de cílios, de baixo para cima, com os fios secos.'],['Nada de óleo','Evite demaquilante bifásico, cremes oleosos e rímel.'],['Mãos longe dos olhos','Não esfregue, não puxe e não use curvex.'],['Durma de barriga para cima','Assim os fios não amassam no travesseiro.'],['Manutenção','Volte a cada 15 a 21 dias para manter o volume.']];
face('cartao-cuidados-frente',100,150,`<div style="height:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:${10*PX}px;color:#ECEBE8;text-align:center">
 <img src="${K('logo-principal-para-fundo-escuro.svg')}" style="width:${72*PX}px">
 <div><div class="lbl" style="font-size:${2.6*PX}px;color:${GOLD};letter-spacing:.5em">Cuidados</div><div style="font:300 ${2.6*PX}px Jost;letter-spacing:.12em;margin-top:${1.5*PX}px;color:#BDBDC1">pós extensão de cílios</div></div></div>`,G);
face('cartao-cuidados-verso',100,150,`<div style="height:100%;display:flex;flex-direction:column;padding:${11*PX}px ${10*PX}px ${9*PX}px;color:${GR}">
 <div class="lbl" style="font-size:${2*PX}px;color:${SIL}">Guia de cuidados</div>
 <div style="font:500 ${7.2*PX}px/1.05 'Cormorant Garamond';margin:${2.5*PX}px 0 ${6*PX}px">Para seus cílios<br>durarem mais</div>
 <div style="display:flex;flex-direction:column;gap:${3.6*PX}px;flex:1">${tips.map(([t,d],i)=>`<div style="display:grid;grid-template-columns:${7*PX}px 1fr;align-items:baseline"><span style="font:400 ${3.4*PX}px 'Cormorant Garamond';color:${GOLD}">0${i+1}</span><div><div style="font:500 ${2.7*PX}px Jost;letter-spacing:.02em">${t}</div><div style="font:300 ${2.45*PX}px/1.5 Jost;color:#5C5B5F">${d}</div></div></div>`).join('')}</div>
 <div style="display:flex;justify-content:space-between;align-items:center;border-top:1px solid #D6D5D1;padding-top:${3*PX}px;font:300 ${2.3*PX}px Jost;letter-spacing:.04em"><span>${CT.wa} · ${CT.ig}</span>${STAR(GOLD,3*PX)}</div></div>`,BONE);
module.exports={faces};
if(require.main===module)(async()=>{
 fs.mkdirSync('out/papelaria',{recursive:true});
 const b=await chromium.launch();const p=await b.newPage();
 for(const f of faces){const W=(f.w+6)*PX,H=(f.h+6)*PX;await p.setViewportSize({width:W,height:H});
  fs.writeFileSync('out/_p.html',`<html><head>${fontCss}<style>${BASE}</style></head><body>${f.html}</body></html>`);
  await p.goto('file://'+path.resolve('out/_p.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);
  await p.screenshot({path:`out/papelaria/${f.name}.png`});
  // trimmed preview (no bleed) for mockups
  await p.screenshot({path:`out/papelaria/_trim_${f.name}.png`,clip:{x:3*PX,y:3*PX,width:f.w*PX,height:f.h*PX}});
 }
 // print PDFs: one per piece (frente+verso), page size with 3mm bleed
 for(const piece of['cartao-visita','cartao-fidelidade','cartao-cuidados']){const fs2=faces.filter(f=>f.name.startsWith(piece));const f=fs2[0];
  const html=`<html><head>${fontCss}<style>${BASE}@page{size:${f.w+6}mm ${f.h+6}mm;margin:0}.pg{width:${f.w+6}mm;height:${f.h+6}mm;overflow:hidden;page-break-after:always}.pg>.f{transform:scale(${(1/PX)*(96/25.4)});transform-origin:0 0}</style></head><body>${fs2.map(x=>`<div class="pg">${x.html}</div>`).join('')}</body></html>`;
  fs.writeFileSync('out/_pdf.html',html);await p.goto('file://'+path.resolve('out/_pdf.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
  await p.pdf({path:`out/papelaria/nathalia-matos-${piece}-grafica.pdf`,width:`${f.w+6}mm`,height:`${f.h+6}mm`,printBackground:true});}
 await b.close()})();
