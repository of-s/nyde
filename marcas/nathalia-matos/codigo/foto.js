const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
const {fontCss,K,grain,BASE}=require('./common.js');
const PB='file://'+path.resolve('out/foto/retrato-src.jpg'),PA='file://'+path.resolve('out/foto/retrato-circulo-src.jpg');
const G='#232325',GOLD='#C6A867',SIL='#8C8C91';
const head=(c,l)=>`<div class="lbl" style="position:absolute;top:64px;left:72px;right:72px;display:flex;justify-content:space-between;font-size:15px;color:${c};z-index:9"><span>Nathalia Matos</span><span>${l}</span></div>`;
const J=[
 ['kit','logo-sobre-foto-4x5',1080,1350,`<img src="${PB}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:60% 30%;filter:contrast(1.04) saturate(.92)"><div style="position:absolute;inset:0;background:linear-gradient(180deg,transparent 52%,rgba(20,20,22,.88) 86%)"></div><img src="${K('logo-horizontal-para-fundo-escuro.svg')}" style="position:absolute;left:150px;width:780px;bottom:110px">`],
 ['kit','logo-sobre-foto-9x16',1080,1920,`<img src="${PB}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:72% 0%;filter:contrast(1.04) saturate(.92)"><div style="position:absolute;inset:0;background:linear-gradient(180deg,transparent 55%,rgba(20,20,22,.9) 82%)"></div><img src="${K('logo-principal-para-fundo-escuro.svg')}" style="position:absolute;left:290px;width:500px;bottom:150px">`],
 ['kit','avatar-foto',1080,1080,`<div style="position:absolute;inset:0;border-radius:50%;overflow:hidden;background:#2a2a2c"><img src="${PA}" style="width:100%;height:100%;object-fit:cover"></div><div style="position:absolute;inset:14px;border-radius:50%;border:5px solid ${GOLD}"></div>`,true],
 ['kit','avatar-foto-selo',1080,1080,`<div style="position:absolute;inset:0;border-radius:50%;background:${G}"></div><img src="${K('selo-dourado-no-grafite.svg')}" style="position:absolute;inset:0;width:100%;height:100%"><div style="position:absolute;left:225px;top:225px;width:630px;height:630px;border-radius:50%;overflow:hidden"><img src="${PA}" style="width:100%;height:100%;object-fit:cover;transform:scale(1.12)"></div>`,true],
 ['car','sobre-foto',1080,1350,`<img src="${PB}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:60% 30%;filter:contrast(1.04) saturate(.92)"><div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,20,22,.35),transparent 18%,transparent 52%,rgba(20,20,22,.88) 86%)"></div><img src="${K('logo-horizontal-para-fundo-escuro.svg')}" style="position:absolute;left:150px;width:780px;bottom:110px">${head('#D6D5D1','Quem cuida do seu olhar')}`],
];
(async()=>{const b=await chromium.launch();const p=await b.newPage();
for(const [kind,name,w,h,body,alpha] of J){await p.setViewportSize({width:w,height:h});
 fs.writeFileSync('out/_f.html',`<html><head>${fontCss}<style>${BASE}body{background:transparent}</style></head><body><div style="width:${w}px;height:${h}px;position:relative;overflow:hidden">${body}${alpha?'':grain(.05)}</div></body></html>`);
 await p.goto('file://'+path.resolve('out/_f.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
 const out=kind==='kit'?`out/kit/nathalia-matos-${name}.${alpha?'png':'jpg'}`:`out/foto/car-${name}.jpg`;
 await p.screenshot({path:out,type:alpha?'png':'jpeg',quality:alpha?undefined:92,omitBackground:!!alpha});console.log(out)}
await b.close()})();
