// Série "Resultados reais" com fotos de trabalhos da Nathalia
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');const {fontCss,K,grain,BASE}=require('./common.js');
const G='#232325',INK='#1A1A1B',MIST='#ECEBE8',BONE='#F7F6F3',SIL='#C2C2C6',GR='#3A3A3D';
const SB=`linear-gradient(135deg,#9A9AA0 0%,#E9E9EC 35%,#C4C4C8 55%,#F4F4F6 72%,#A3A3A8 100%)`;
const R=n=>'file://'+path.resolve('out/real/'+n+'.jpg');
const cov=(n,pos='50% 50%')=>`<img src="${R(n)}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:${pos}">`;
const W=1080,H=1350,SW=1080,SH=1920;const WA='📲 Agende pelo WhatsApp (21) 98802-3290';const HT='#lashdesigner #extensaodecilios #cilios #lashdesign #resultadoreal #lashmatos';
const top=(c,l)=>`<div class="lbl" style="position:absolute;top:60px;left:72px;right:72px;display:flex;justify-content:space-between;font-size:15px;color:${c};z-index:5"><span>Nathalia Matos</span><span>${l}</span></div>`;
const foot=(c,dark)=>`<div style="position:absolute;bottom:58px;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;z-index:5"><span class="lbl" style="font-size:15px;color:${c}">@lash_matos</span><img src="${K('monograma-'+(dark?'para-fundo-escuro':'grafite')+'.svg')}" style="height:46px"></div>`;
const shade=(a,b)=>`<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,20,22,${a}) 0%,transparent 22%,transparent 50%,rgba(20,20,22,${b}) 82%)"></div>`;
const feed=[
 ['olhar-pronto',G,`${cov('r05-macro-volume','45% 50%')}${shade(.45,.95)}${top('#D9D9DC','Resultado real')}
  <div style="position:absolute;left:72px;right:72px;bottom:150px;color:${MIST}"><div style="font:400 104px/1 'Cormorant Garamond'">Olhar pronto,<br><i style="color:${SIL}">sem rímel</i></div><div style="font:300 28px/1.5 Jost;color:#C9C9CC;margin-top:24px">Fio a fio, pensado para o formato do seu olho.</div></div>${foot('#BDBDC1',true)}`,
  `Olhar pronto, sem rímel ✨\n\nCada fio é escolhido e colocado pensando no formato do seu olho. O resultado é esse: volume, curvatura e um olhar que acorda pronto.\n\n${WA}`],
 ['acordar-assim',G,`${cov('r10-olhar-castanho','50% 30%')}${shade(.35,.92)}${top('#ECEBE8','Resultado real')}
  <div style="position:absolute;left:72px;right:72px;bottom:150px;color:${MIST};text-align:center"><div style="font:400 120px/1 'Mrs Saint Delafield';color:#E4E4E7">Acordar assim</div><div style="font:300 28px/1.5 Jost;color:#C9C9CC;margin-top:10px">todos os dias, sem maquiagem.</div></div>${foot('#BDBDC1',true)}`,
  `Imagina acordar assim todos os dias 🤍\n\nSem rímel, sem curvex, sem pressa. A extensão deixa o seu olhar pronto desde o primeiro minuto do dia.\n\n${WA}`],
 ['cada-olhar',BONE,`${top(GR,'Resultados')}<div style="position:absolute;left:72px;right:72px;top:150px;text-align:center;color:${INK}"><div style="font:400 92px/1 'Cormorant Garamond'">Cada olhar,<br><i>um desenho</i></div></div>
  <div style="position:absolute;left:72px;width:455px;top:430px;height:720px;overflow:hidden;border-radius:240px 240px 0 0">${cov('r07-cachos-loiros','55% 40%')}</div>
  <div style="position:absolute;right:72px;width:455px;top:430px;height:720px;overflow:hidden;border-radius:240px 240px 0 0">${cov('r08-cachos-escuros','35% 40%')}</div>${foot(GR)}`,
  `Cada olhar, um desenho ✨\n\nNenhum resultado é igual ao outro porque nenhum olho é igual ao outro. Antes de começar, eu faço o mapeamento e escolho curvatura, espessura e tamanho para o seu rosto.\n\n${WA}`],
 ['natural-que-chama',SB,`${top(GR,'Resultado real')}<div style="position:absolute;left:150px;right:150px;top:150px;height:880px;background:#fff;padding:22px;box-shadow:0 30px 70px rgba(0,0,0,.25)"><div style="position:relative;width:100%;height:100%;overflow:hidden">${cov('r06-olhos-verdes','50% 32%')}</div></div>
  <div style="position:absolute;left:72px;right:72px;top:1075px;text-align:center;color:${INK}"><div style="font:400 74px/1.05 'Cormorant Garamond'">Natural <i>que chama atenção</i></div></div>${foot(GR)}`,
  `Natural que chama atenção 💚\n\nNem todo mundo quer volumão. Aqui o efeito é leve, valoriza a cor dos olhos e parece que você nasceu assim.\n\n${WA}`],
 ['pronta-para-as-festas',G,`<div style="position:absolute;left:180px;right:180px;top:150px;height:860px;overflow:hidden;border-radius:360px 360px 0 0">${cov('r11-cabelo-longo','50% 28%')}</div>${top('#9A9994','Festas')}
  <div style="position:absolute;left:72px;right:72px;top:1050px;text-align:center;color:${MIST}"><div style="font:400 88px/1 'Cormorant Garamond'">Pronta para <i style="color:${SIL}">as festas</i></div><div style="font:300 26px/1.5 Jost;color:#BDBDC1;margin-top:16px">Natal e Réveillon com o olhar marcante.</div></div>${foot('#9A9994',true)}`,
  `Pronta para as festas 🥂\n\nPara quem quer um olhar marcante nas fotos de Natal e Réveillon, sem precisar retocar a maquiagem a noite toda.\n\nGaranta o seu horário para as festas.\n${WA}`],
 ['o-cuidado-do-processo',BONE,`<div style="position:absolute;left:0;top:0;width:560px;height:1350px;overflow:hidden">${cov('r03-secagem','45% 45%')}</div>${top(GR,'Bastidores').replace('left:72px','left:620px')}
  <div style="position:absolute;left:620px;right:64px;top:330px;color:${INK}"><div style="font:400 76px/1.04 'Cormorant Garamond'">O cuidado<br><i>do processo</i></div><div style="font:300 26px/1.6 Jost;color:${GR};margin-top:34px">Higienização, mapeamento, aplicação fio a fio e secagem. Cada etapa no tempo certo para durar mais.</div>
  <div style="margin-top:40px;width:330px;height:330px;overflow:hidden;position:relative">${cov('r09-moletom-cinza','40% 50%')}</div></div>
  <div style="position:absolute;bottom:58px;left:620px;right:64px;display:flex;justify-content:space-between;align-items:center"><span class="lbl" style="font-size:15px;color:${GR}">@lash_matos</span><img src="${K('monograma-grafite.svg')}" style="height:46px"></div>`,
  `O cuidado do processo 🤍\n\nPor trás de cada resultado tem higienização, mapeamento do olhar, aplicação fio a fio e secagem no tempo certo. É isso que faz a extensão durar mais e ficar confortável.\n\n${WA}`],
];
const st=(c,l)=>`<div class="lbl" style="position:absolute;top:150px;left:0;right:0;text-align:center;font-size:18px;color:${c};z-index:5">${l}</div>`;
const sfoot=c=>`<div style="position:absolute;bottom:170px;left:0;right:0;text-align:center;z-index:5"><span class="lbl" style="font-size:18px;color:${c}">@lash_matos</span></div>`;
const stories=[
 ['story-resultado-olhar',G,`${cov('r02-deitada','50% 40%')}<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,20,22,.5),transparent 18%,transparent 55%,rgba(20,20,22,.92) 80%)"></div>${st('#ECEBE8','Resultado real')}
  <div style="position:absolute;left:80px;right:80px;top:1270px;text-align:center;color:${MIST}"><div style="font:400 104px/1 'Cormorant Garamond'">Feito com <i style="color:${SIL}">carinho</i></div></div>${sfoot('#BDBDC1')}`,'Marque a cliente (com a autorização dela) e use a enquete "Faria esse?".'],
 ['story-resultado-volume',G,`${cov('r08-cachos-escuros','40% 40%')}<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,20,22,.45),transparent 18%,transparent 58%,rgba(20,20,22,.9) 82%)"></div>${st('#ECEBE8','Resultado real')}
  <div style="position:absolute;left:80px;right:80px;top:1300px;text-align:center;color:${MIST}"><div style="font:400 100px/1 'Cormorant Garamond'">Do jeitinho <i style="color:${SIL}">que ela pediu</i></div></div>${sfoot('#BDBDC1')}`,'Use o sticker de link para o WhatsApp no espaço do meio.'],
 ['story-resultado-relax',G,`${cov('r04-olhos-fechados','50% 40%')}<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,20,22,.5),transparent 18%,transparent 55%,rgba(20,20,22,.92) 80%)"></div>${st('#ECEBE8','Bastidores')}
  <div style="position:absolute;left:80px;right:80px;top:1260px;text-align:center;color:${MIST}"><div style="font:400 96px/1 'Cormorant Garamond'">Momento de <i style="color:${SIL}">relaxar</i></div><div style="font:300 34px/1.5 Jost;color:#BDBDC1;margin-top:24px">Muita cliente cochila durante a aplicação 😴</div></div>${sfoot('#BDBDC1')}`,'Pergunte na caixinha: "Você também dorme na maca?".'],
];
(async()=>{const b=await chromium.launch();const p=await b.newPage();fs.mkdirSync('out/resultados',{recursive:true});
 const shot=async(w,h,bg,body,out)=>{await p.setViewportSize({width:w,height:h});fs.writeFileSync('out/_r.html',`<html><head>${fontCss}<style>${BASE}</style></head><body><div style="width:${w}px;height:${h}px;position:relative;overflow:hidden;background:${bg}">${body}${grain(.06)}</div></body></html>`);await p.goto('file://'+path.resolve('out/_r.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);await p.screenshot({path:out,type:'jpeg',quality:92})};
 const meta={feed:[],stories:[]};
 for(const [n,bg,body,cap] of feed){const f=`nathalia-matos-resultado-${n}.jpg`;await shot(W,H,bg,body,'out/resultados/'+f);meta.feed.push({f,cap:cap+'\n\n'+HT})}
 for(const [n,bg,body,tip] of stories){const f=`nathalia-matos-${n}.jpg`;await shot(SW,SH,bg,body,'out/resultados/'+f);meta.stories.push({f,tip})}
 fs.writeFileSync('out/resultados/meta.json',JSON.stringify(meta));await b.close()})();
