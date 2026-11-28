const {chromium}=require('playwright'),path=require('path'),fs=require('fs');const {fontCss,BASE}=require('./common.js');const {label,IG}=require('./reels.js');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:600}});
for(const [n,t,s] of [['etiqueta-antes','Antes',''],['etiqueta-depois','Depois',''],['etiqueta-depois-volume-brasileiro','Depois','Volume brasileiro'],['etiqueta-depois-fio-a-fio','Depois','Fio a fio'],['etiqueta-depois-efeito-molhado','Depois','Efeito molhado']]){
 fs.writeFileSync('out/_l.html',`<html><head>${fontCss}<style>${BASE}body{background:transparent}</style></head><body>${label('x',t,s).replace('top:240px','top:20px').replace('left:64px','left:20px')}</body></html>`);
 await p.goto('file://'+path.resolve('out/_l.html'));await p.evaluate(()=>document.fonts.ready);const el=await p.$('#x');const bb=await el.boundingBox();
 await p.screenshot({path:`out/reels/nathalia-matos-${n}.png`,omitBackground:true,clip:{x:bb.x-10,y:bb.y-10,width:bb.width+20,height:bb.height+20}});}
await b.close()})();
