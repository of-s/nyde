const {chromium}=require('playwright'),path=require('path'),fs=require('fs');const {fontCss,BASE}=require('./common.js');
const L=n=>'file://'+path.resolve('out/kit/nathalia-matos-'+n);
const SB='linear-gradient(135deg,#9A9AA0 0%,#E9E9EC 35%,#C4C4C8 55%,#F4F4F6 72%,#A3A3A8 100%)';
const c=(f,w)=>`<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center"><img src="${L(f)}" style="width:${w}px"></div>`;
const Q=[
 ['l1','#F2F1ED',c('logo-principal-premium.svg',620)],
 ['l2','#232325',c('logo-principal-para-fundo-escuro.svg',620)],
 ['l3','#ECECEE',c('monograma-premium.svg',560)],
 ['l4','#232325',`<img src="${L('padrao-monograma-escuro-1x1.svg')}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover">`],
 ['l5','#FFFFFF',c('logo-horizontal-premium.svg',820)],
 ['l6','#232325',c('assinatura-dourado.svg',760)],
 ['l7','#F2F1ED',c('logo-redonda-grafite.svg',620)],
 ['l8',SB,c('monograma-grafite.svg',540)],
 ['l9','#2E2E31',c('selo-dourado-no-grafite.svg',620)],
];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1080}});fs.mkdirSync('out/portfolio/logos',{recursive:true});
for(const [n,bg,body] of Q){fs.writeFileSync('out/_lb.html',`<html><head>${fontCss}<style>${BASE}</style></head><body><div style="width:1080px;height:1080px;position:relative;overflow:hidden;background:${bg}">${body}</div></body></html>`);await p.goto('file://'+path.resolve('out/_lb.html'));await p.waitForTimeout(300);await p.screenshot({path:`out/portfolio/logos/${n}.jpg`,type:'jpeg',quality:94})}
await b.close()})();
