// Natal com fotos reais: bolinhas reais (Canva) + trabalhos da Nathalia
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');const {fontCss,K,grain,BASE}=require('./common.js');
const MIST='#ECEBE8',SIL='#C2C2C6',INK='#1A1A1B';
const C=n=>'file://'+path.resolve('out/canva/'+n+'.jpg'),R=n=>'file://'+path.resolve('out/real/'+n+'.jpg');
const bg=(src,pos='50% 50%')=>`<img src="${src}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:${pos}">`;
const ph=(n,pos,st)=>`<div style="position:absolute;overflow:hidden;${st}"><img src="${R(n)}" style="width:100%;height:100%;object-fit:cover;object-position:${pos}"></div>`;
const top=(c,l)=>`<div class="lbl" style="position:absolute;top:60px;left:72px;right:72px;display:flex;justify-content:space-between;font-size:15px;color:${c};z-index:5"><span>Nathalia Matos</span><span>${l}</span></div>`;
const foot=c=>`<div style="position:absolute;bottom:58px;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;z-index:5"><span class="lbl" style="font-size:15px;color:${c}">@lash_matos</span><img src="${K('monograma-para-fundo-escuro.svg')}" style="height:46px"></div>`;
const frame='box-shadow:0 30px 70px rgba(0,0,0,.55),0 0 0 2px rgba(230,230,234,.55)';
const WA='📲 WhatsApp (21) 98802-3290',HT='#lashdesigner #extensaodecilios #natal #natalemprata #lashmatos';
const W=1080,H=1350,SW=1080,SH=1920;
const feed=[
 ['olhar-que-brilha',`${bg(C('bolinha-close'),'60% 40%')}<div style="position:absolute;inset:0;background:linear-gradient(90deg,rgba(14,14,15,.75),rgba(14,14,15,.1) 60%)"></div>${top('#D9D9DC','Natal')}
  <div style="position:absolute;left:72px;top:190px;width:520px;color:${MIST}"><div class="lbl" style="font-size:17px;color:${SIL}">Resultado real</div><div style="font:400 100px/1 'Cormorant Garamond';margin-top:22px">Um olhar<br>que <i style="color:${SIL}">brilha</i></div></div>
  ${ph('r05-macro-volume','45% 50%',`left:72px;top:620px;width:470px;height:560px;border-radius:6px;${frame}`)}${foot('#BDBDC1')}`,
  `Um olhar que brilha mais que a árvore de Natal ✨\n\nVolume, curvatura e acabamento pensados para você chegar nas festas com o olhar pronto.\n\n${WA}`],
 ['pronta-para-a-ceia',`${bg(C('bolinhas-prata'),'50% 0%')}<div style="position:absolute;inset:0;background:linear-gradient(180deg,transparent 30%,rgba(20,20,22,.85) 75%)"></div>${top('#ECEBE8','Natal')}
  ${ph('r11-cabelo-longo','50% 25%',`left:290px;top:260px;width:500px;height:640px;border-radius:250px 250px 0 0;${frame}`)}
  <div style="position:absolute;left:72px;right:72px;top:950px;text-align:center;color:${MIST}"><div style="font:400 90px/1 'Cormorant Garamond'">Pronta para <i style="color:${SIL}">a ceia</i></div><div style="font:300 27px/1.5 Jost;color:#D4D4D8;margin-top:16px">Sem rímel, sem retoque, com foto linda.</div></div>${foot('#D9D9DC')}`,
  `Pronta para a ceia 🎄\n\nNada de passar rímel correndo antes de sair. Com a extensão você já acorda com o olhar pronto e aproveita a noite toda.\n\n${WA}`],
 ['presente-para-voce',`${bg(C('bolinhas-laco'),'50% 70%')}<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,20,22,.7),rgba(20,20,22,.15) 50%,transparent)"></div>${top('#ECEBE8','Presente')}
  <div style="position:absolute;left:72px;right:72px;top:170px;text-align:center;color:${MIST}"><div style="font:400 84px/1.04 'Cormorant Garamond'">O presente mais bonito<br>é se ver <i style="color:${SIL}">assim</i></div></div>
  ${ph('r06-olhos-verdes','50% 30%',`left:420px;top:350px;width:240px;height:240px;border-radius:50%;${frame}`)}${foot('#ECEBE8')}`,
  `O presente mais bonito é se ver assim 🎁🤍\n\nNeste Natal, se dá de presente um olhar que dura semanas. Ou presenteie alguém com o vale-presente de cílios.\n\n${WA}`],
 ['seu-olhar-no-natal',`<div style="position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 30%,#2E2E31,#161617 75%)"></div><div style="position:absolute;left:0;right:0;top:0;height:420px;overflow:hidden">${bg(C('bolinhas-prata'),'50% 0%')}<div style="position:absolute;inset:0;background:linear-gradient(180deg,transparent 40%,#232325)"></div></div>${top('#ECEBE8','Natal')}
  ${ph('r07-cachos-loiros','55% 40%',`left:72px;top:440px;width:300px;height:400px;transform:rotate(-4deg);${frame}`)}${ph('r10-olhar-castanho','50% 30%',`left:390px;top:410px;width:300px;height:400px;${frame}`)}${ph('r08-cachos-escuros','35% 40%',`left:708px;top:440px;width:300px;height:400px;transform:rotate(4deg);${frame}`)}
  <div style="position:absolute;left:72px;right:72px;top:930px;text-align:center;color:${MIST}"><div style="font:400 96px/1 'Cormorant Garamond'">Seu olhar <i style="color:${SIL}">no Natal</i></div><div style="font:300 27px/1.5 Jost;color:#BDBDC1;margin-top:18px">Cada cliente com um desenho feito para ela.</div></div>${foot('#9A9994')}`,
  `Seu olhar no Natal ✨\n\nCada uma dessas clientes saiu daqui com um desenho de cílios feito para o formato do olho dela. Qual é o seu favorito?\n\n${WA}`],
];
const st=(c,l)=>`<div class="lbl" style="position:absolute;top:150px;left:0;right:0;text-align:center;font-size:18px;color:${c};z-index:5">${l}</div>`;
const sfoot=c=>`<div style="position:absolute;bottom:170px;left:0;right:0;text-align:center;z-index:5"><span class="lbl" style="font-size:18px;color:${c}">@lash_matos</span></div>`;
const stories=[
 ['story-natal-real-agenda',`${bg(C('bolinhas-story'))}${ph('r11-cabelo-longo','50% 25%',`left:270px;top:640px;width:540px;height:640px;border-radius:270px 270px 0 0;${frame}`)}${st('#D9D9DC','Agenda de Natal')}
  <div style="position:absolute;left:80px;right:80px;top:1350px;text-align:center;color:${MIST}"><div style="font:400 120px/1 'Cormorant Garamond'">Agenda <i style="color:${SIL}">aberta</i></div><div style="font:300 34px/1.5 Jost;color:#BDBDC1;margin-top:24px">Natal e Réveillon com o olhar pronto</div></div>${sfoot('#9A9994')}`,'Poste no dia 05/12 e use o sticker de link para o WhatsApp abaixo do texto.'],
 ['story-natal-real-brilhe',`${bg(C('bolinhas-story'))}${ph('r02-deitada','50% 35%',`left:270px;top:680px;width:540px;height:540px;border-radius:50%;${frame}`)}${st('#D9D9DC','Natal')}
  <div style="position:absolute;left:80px;right:80px;top:1300px;text-align:center;color:${MIST}"><div style="font:400 130px/1 'Mrs Saint Delafield';color:#E4E4E7">Brilhe no Natal</div><div style="font:300 34px/1.5 Jost;color:#BDBDC1;margin-top:10px">Resultado real · @lash_matos</div></div>`,'Use a enquete "Faria esse efeito para o Natal?".'],
 ['story-natal-real-vagas',`${bg(C('bolinhas-laco'),'50% 70%')}<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,20,22,.8),rgba(20,20,22,.2) 45%,transparent)"></div>${st('#D9D9DC','Vagas de Natal')}
  <div style="position:absolute;left:80px;right:80px;top:330px;text-align:center;color:${MIST}"><div style="font:400 116px/1 'Cormorant Garamond'">Ainda dá <i style="color:${SIL}">tempo</i></div><div style="font:300 36px/1.5 Jost;color:#D4D4D8;margin-top:28px">Faça até uma semana antes da festa<br>para os fios assentarem.</div></div>${sfoot('#ECEBE8')}`,'Cole o sticker de link para o WhatsApp no espaço escuro abaixo do texto.'],
 ['story-natal-real-festa',`${bg(C('bolinha-close'),'55% 40%')}<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,14,15,.2),rgba(14,14,15,.85) 70%)"></div>${ph('r01-macro-castanho','50% 55%',`left:110px;top:900px;width:400px;height:400px;border-radius:6px;${frame}`)}${st('#D9D9DC','Natal')}
  <div style="position:absolute;left:560px;right:80px;top:960px;color:${MIST}"><div style="font:400 92px/1 'Cormorant Garamond'">Olhar<br><i style="color:${SIL}">de festa</i></div><div style="font:300 30px/1.5 Jost;color:#BDBDC1;margin-top:24px">Resultado real.</div></div>${sfoot('#9A9994')}`,'Ótimo para repostar quando a cliente marcar você.'],
];
(async()=>{const b=await chromium.launch();const p=await b.newPage();fs.mkdirSync('out/natal-real',{recursive:true});
 const shot=async(w,h,body,out)=>{await p.setViewportSize({width:w,height:h});fs.writeFileSync('out/_nr.html',`<html><head>${fontCss}<style>${BASE}</style></head><body><div style="width:${w}px;height:${h}px;position:relative;overflow:hidden;background:#232325">${body}${grain(.05)}</div></body></html>`);await p.goto('file://'+path.resolve('out/_nr.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);await p.screenshot({path:out,type:'jpeg',quality:92})};
 const meta={feed:[],stories:[]};
 for(const [n,body,cap] of feed){const f=`nathalia-matos-natal-real-${n}.jpg`;await shot(W,H,body,'out/natal-real/'+f);meta.feed.push({f,cap:cap+'\n\n'+HT})}
 for(const [n,body,tip] of stories){const f=`nathalia-matos-${n}.jpg`;await shot(SW,SH,body,'out/natal-real/'+f);meta.stories.push({f,tip})}
 fs.writeFileSync('out/natal-real/meta.json',JSON.stringify(meta));await b.close()})();
