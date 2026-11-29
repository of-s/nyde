const {chromium}=require('playwright'),path=require('path'),fs=require('fs');const {fontCss,BASE}=require('./common.js');
const {F,L,OSSO,INK,MU,GOLD,SB,head,badge}=require('./rv/bbcommon.js');
const crop=(src,pos,st)=>`<div style="position:absolute;overflow:hidden;${st}"><img src="${src}" style="width:100%;height:100%;object-fit:cover;object-position:${pos}"></div>`;
const P=[
 [2,false,OSSO,`${head(2)}
  <div style="position:absolute;left:64px;top:130px;width:620px;height:620px;background:#fff;display:flex;align-items:center;justify-content:center;box-shadow:0 16px 40px rgba(0,0,0,.06)"><img src="${L('logo-principal-premium.svg')}" style="width:460px"></div>
  <div style="position:absolute;left:700px;top:130px;width:316px;height:620px;display:flex;flex-direction:column;gap:10px">${[['Grafite','#232325','#fff','#232325'],['Prata',SB,INK,'#C4C4C8'],['Dourado','#B39250','#fff','#B39250'],['Névoa','#ECECEE',INK,'#ECECEE']].map(([n,c,t,h])=>`<div style="flex:1;background:${c};position:relative"><span class="lbl" style="position:absolute;left:16px;bottom:12px;font-size:12px;color:${t}">${n}</span><span style="position:absolute;right:14px;bottom:10px;font:400 12px Jost;color:${t};opacity:.8">${h.toUpperCase()}</span></div>`).join('')}</div>
  <div style="position:absolute;left:64px;top:766px;width:470px;height:470px;background:#232325;display:flex;align-items:center;justify-content:center"><img src="${L('monograma-para-fundo-escuro.svg')}" style="width:300px"></div>
  <div style="position:absolute;left:546px;top:766px;width:470px;height:470px;background:${SB};display:flex;align-items:center;justify-content:center"><img src="${L('assinatura-grafite.svg')}" style="width:380px"></div>${badge(false)}`],
 [4,false,'#ECEBE8',`${head(4)}
  ${crop(F('out/portfolio/board/q4-cartoes.jpg'),'50% 50%','left:64px;top:120px;width:560px;height:560px')}
  ${crop(F('out/portfolio/board/q9-copos.jpg'),'50% 50%','left:636px;top:120px;width:380px;height:274px')}
  ${crop(F('out/portfolio/board/q2-ecobag.jpg'),'50% 45%','left:636px;top:406px;width:380px;height:274px')}
  ${crop(F('out/portfolio/board/q8-placa.jpg'),'50% 50%','left:64px;top:692px;width:380px;height:544px')}
  ${crop(F('out/portfolio/board/q6-app.jpg'),'50% 40%','left:456px;top:692px;width:560px;height:544px')}${badge(false)}`],
 [6,true,'#232325',`${head(6,true)}
  <div style="position:absolute;left:64px;top:150px;color:#ECEBE8"><div style="font:400 150px/1 'Cormorant Garamond'">Aa</div><div class="lbl" style="font-size:14px;color:#9A9AA0;margin-top:14px">Cormorant · títulos</div></div>
  <div style="position:absolute;left:440px;top:140px;color:#ECEBE8"><div style="font:400 160px/1 'Mrs Saint Delafield'">Aa</div><div class="lbl" style="font-size:14px;color:#9A9AA0;margin-top:4px">Assinatura</div></div>
  <div style="position:absolute;left:760px;top:155px;color:#ECEBE8"><div style="font:300 140px/1 Jost">Aa</div><div class="lbl" style="font-size:14px;color:#9A9AA0;margin-top:20px">Jost · textos</div></div>
  <div style="position:absolute;left:64px;right:64px;top:430px;height:1px;background:rgba(255,255,255,.15)"></div>
  <div style="position:absolute;left:64px;top:480px;width:470px;height:470px;border-radius:50%;overflow:hidden"><img src="${L('selo-dourado-no-grafite.svg')}" style="width:100%;height:100%"></div>
  <div style="position:absolute;left:580px;top:500px;right:64px;color:#ECEBE8"><div style="font:400 54px/1.1 'Cormorant Garamond'">Seu olhar,<br><i style="color:#D9D9DC">desenhado com cuidado</i></div><div style="font:300 22px/1.6 Jost;color:#BDBDC1;margin-top:24px">Grafite, prata e um toque de dourado. O NM com o cílio é o símbolo da marca.</div></div>
  <div style="position:absolute;left:64px;right:64px;top:1020px;height:150px;overflow:hidden"><img src="${L('padrao-cilio-escuro-faixa.svg')}" style="width:100%;height:100%;object-fit:cover;opacity:.9"></div>${badge(true)}`],
];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [n,dk,bg,body] of P){fs.writeFileSync('out/_bb.html',`<html><head>${fontCss}<style>${BASE}</style></head><body><div style="width:1080px;height:1350px;position:relative;overflow:hidden;background:${bg}">${body}</div></body></html>`);await p.goto('file://'+path.resolve('out/_bb.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:`out/bb/nyde-brand-board-nathalia-matos-0${n}.jpg`,type:'jpeg',quality:93})}
await b.close()})();
