const {chromium}=require('playwright'),path=require('path'),fs=require('fs');const {pattern,monogram}=require('./padrao.js');const {fontCss,grain,BASE,K}=require('./common.js');
const D='out/padrao';const F=n=>'file://'+path.resolve(D+'/'+n);
// arquivos do kit (sem degradê)
const kit=[['padrao-cilio-escuro',pattern({el:'cilio',W:2400,H:2400,size:250,cell:230,rowH:200,seed:5,fade:false})],
 ['padrao-cilio-claro',pattern({el:'cilio',W:2400,H:2400,size:250,cell:230,rowH:200,seed:5,fade:false,fill:'#3A3A3D',bg:'#F7F6F3'})],
 ['padrao-cilio-dourado',pattern({el:'cilio',W:2400,H:2400,size:250,cell:230,rowH:200,seed:5,fade:false,fill:'#FFFFFF',bg:'#C6A867'})],
 ['padrao-monograma-escuro',monogram({W:2400,H:2400,fade:false})],
 ['padrao-monograma-claro',monogram({W:2400,H:2400,fade:false,fill:'#3A3A3D',star:'#B39250',bg:'#F7F6F3'})]];
for(const [n,s] of kit)fs.writeFileSync(`out/kit/nathalia-matos-${n}.svg`,s);
fs.writeFileSync('out/jobs_pad.json',JSON.stringify(kit.map(([n])=>({svg:`out/kit/nathalia-matos-${n}.svg`,png:`out/kit/nathalia-matos-${n}.png`,w:2400,h:2400}))));
fs.writeFileSync(D+'/car.svg',pattern({el:'cilio',size:250,cell:230,rowH:200,seed:5}));fs.writeFileSync(D+'/feed.svg',monogram({}));
const head=(c,l)=>`<div class="lbl" style="position:absolute;top:64px;left:72px;right:72px;display:flex;justify-content:space-between;font-size:15px;color:${c}"><span>Nathalia Matos</span><span>${l}</span></div>`;
const arts=[['out/carrossel/nathalia-matos-carrossel-12-padrao.jpg',`<img src="${F('car.svg')}" style="position:absolute;inset:0"><div style="position:absolute;left:0;right:0;top:0;height:190px;background:linear-gradient(180deg,#232325 35%,rgba(35,35,37,0))"></div>${head('#9A9994','Lash design')}<div style="position:absolute;left:80px;bottom:110px;color:#F7F6F3"><div style="font:500 40px Jost">Padrão</div><div class="lbl" style="font-size:17px;color:#BDBDC1;margin-top:14px;letter-spacing:.42em">O cílio do NM em movimento</div></div>`],
 ['out/feed/nathalia-matos-post-01.jpg',`<img src="${F('feed.svg')}" style="position:absolute;inset:0"><div style="position:absolute;left:0;right:0;top:0;height:190px;background:linear-gradient(180deg,#232325 35%,rgba(35,35,37,0))"></div>${head('#9A9994','Lash design')}<div style="position:absolute;left:80px;bottom:110px;color:#F7F6F3"><div style="font:500 40px Jost">Padrão</div><div class="lbl" style="font-size:17px;color:#BDBDC1;margin-top:14px;letter-spacing:.42em">O monograma da marca</div></div>`]];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [out,body] of arts){fs.writeFileSync('out/_pa.html',`<html><head>${fontCss}<style>${BASE}</style></head><body><div style="width:1080px;height:1350px;position:relative;overflow:hidden">${body}${grain(.1)}</div></body></html>`);
 await p.goto('file://'+path.resolve('out/_pa.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:out,type:'jpeg',quality:92})}
await b.close()})();
