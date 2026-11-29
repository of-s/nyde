const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
const N=['logo-principal-premium','logo-principal-grafite','logo-principal-preto','logo-principal-branco','logo-principal-para-fundo-escuro','logo-horizontal-premium','logo-horizontal-grafite','monograma-premium','monograma-grafite','logo-redonda-grafite','selo-dourado-no-grafite','assinatura-grafite','assinatura-dourado'];
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const n of N){const f=path.resolve('out/kit/nathalia-matos-'+n+'.svg');const s=fs.readFileSync(f,'utf8');const vb=(s.match(/viewBox="([^"]+)"/)||[])[1].split(/[ ,]+/).map(Number);const w=200,h=Math.round(200*vb[3]/vb[2]*100)/100;
 fs.writeFileSync('out/_v.html',`<html><head><style>@page{size:${w}mm ${h}mm;margin:0}html,body{margin:0}img{display:block;width:${w}mm;height:${h}mm}</style></head><body><img src="file://${f}"></body></html>`);
 await p.goto('file://'+path.resolve('out/_v.html'));await p.waitForTimeout(200);await p.pdf({path:`out/vetores/nathalia-matos-${n}.pdf`,width:`${w}mm`,height:`${h}mm`,printBackground:true})}
await b.close()})();
