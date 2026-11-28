const {chromium}=require('playwright'),path=require('path'),fs=require('fs');const {fontCss,K,grain,BASE}=require('./common.js');
const PB='file://'+path.resolve('out/foto/retrato-src.jpg');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:630}});
fs.writeFileSync('out/_pv.html',`<html><head>${fontCss}<style>${BASE}</style></head><body><div style="width:1200px;height:630px;position:relative;overflow:hidden;background:#232325">
<img src="${PB}" style="position:absolute;left:0;top:0;width:560px;height:630px;object-fit:cover;object-position:62% 30%">
<div style="position:absolute;left:380px;top:0;width:260px;height:630px;background:linear-gradient(90deg,rgba(35,35,37,0),#232325)"></div>
<div style="position:absolute;left:600px;right:50px;top:0;bottom:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:34px">
<img src="${K('logo-principal-para-fundo-escuro.svg')}" style="width:440px">
<div class="lbl" style="font-size:15px;color:#C6A867;letter-spacing:.34em">Agende pelo WhatsApp · @lash_matos</div></div>${grain(.08)}</div></body></html>`);
await p.goto('file://'+path.resolve('out/_pv.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.screenshot({path:'out/kit/nathalia-matos-previa-link-1200x630.jpg',type:'jpeg',quality:90});await b.close()})()
