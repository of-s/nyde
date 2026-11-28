const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
const {fontCss,K,grain,STAR,BASE}=require('./common.js');
const PP=n=>'file://'+path.resolve('out/papelaria/_trim_'+n+'.png');
const G='#232325',INK='#1E1E20',BONE='#F7F6F3',MIST='#ECEBE8',GOLD='#C6A867',GR='#3A3A3D',SIL='#8C8C91';
const head=(c,n)=>`<div style="position:absolute;top:64px;left:72px;right:72px;display:flex;justify-content:space-between;font-size:15px;color:${c}" class="lbl"><span>Nathalia Matos</span><span>${n} / 12</span></div>`;
const foot=(c,t)=>`<div style="position:absolute;bottom:60px;left:72px;right:72px;display:flex;justify-content:space-between;align-items:center;font-size:15px;color:${c}" class="lbl"><span>${t}</span>${STAR(GOLD,18)}</div>`;
const shadow='0 2px 3px rgba(0,0,0,.18),0 18px 40px rgba(0,0,0,.22),0 40px 80px rgba(0,0,0,.12)';
// pattern
let pat='';{let s=5;const R=()=>{s=(s*16807)%2147483647;return s/2147483647};for(let y=-1;y<8;y++)for(let x=-1;x<5;x++){pat+=`<img src="${K('monograma-simples-branco.svg')}" style="position:absolute;width:150px;left:${x*250+(y%2?125:0)+40}px;top:${y*190+60}px;transform:rotate(${Math.round((R()-.5)*50)}deg);opacity:.07">`}}
const posts=[
 // 1 padrão
 [G,`${pat}<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center"><img src="${K('monograma-para-fundo-escuro.svg')}" style="width:560px"></div>${head('#8C8C91',1)}${foot('#8C8C91','A nova marca')}`],
 // 2 símbolo
 [BONE,`<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:56px"><img src="${K('monograma-premium.svg')}" style="width:760px"><div style="font:400 italic 34px 'Cormorant Garamond';color:${GR};text-align:center">N e M desenhados como um só traço,<br>terminando num cílio.</div></div>${head(SIL,2)}${foot(SIL,'O símbolo')}`],
 // 3 logo
 [G,`<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center"><img src="${K('logo-principal-para-fundo-escuro.svg')}" style="width:780px"></div>${head(SIL,3)}${foot(SIL,'Assinatura principal')}`],
 // 4 cartões de visita
 [MIST,`<div style="position:absolute;inset:0"><img src="${PP('cartao-visita-verso')}" style="position:absolute;width:640px;left:300px;top:720px;transform:rotate(-8deg);box-shadow:${shadow}"><img src="${PP('cartao-visita-frente')}" style="position:absolute;width:640px;left:130px;top:260px;transform:rotate(6deg);box-shadow:${shadow}"></div>${head(SIL,4)}${foot(SIL,'Cartão de visita')}`],
 // 5 fachada / placa redonda
 [`linear-gradient(180deg,#E9E7E3,#DAD8D3)`,`<div style="position:absolute;left:0;right:0;top:0;height:1000px;background:repeating-linear-gradient(90deg,#E4E2DD 0 118px,#DEDBD6 118px 120px)"></div><div style="position:absolute;left:0;right:0;top:1000px;bottom:0;background:#CFCCC6"></div><div style="position:absolute;left:250px;top:250px;width:580px;height:580px;border-radius:50%;background:${G};box-shadow:0 30px 60px rgba(0,0,0,.28),0 6px 10px rgba(0,0,0,.2);overflow:hidden"><img src="${K('selo-dourado-no-grafite.svg')}" style="width:100%;height:100%"></div><div style="position:absolute;left:530px;top:822px;width:20px;height:190px;background:linear-gradient(90deg,#999,#ddd,#888)"></div>${head('#77767A',5)}${foot('#77767A','Placa da fachada')}`],
 // 6 frase
 [G,`<div style="position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;padding:0 110px;color:${MIST}"><div class="lbl" style="font-size:16px;color:${GOLD};margin-bottom:40px">Manifesto</div><div style="font:400 96px/1.02 'Cormorant Garamond'">Seu olhar,<br>desenhado<br><i>com cuidado.</i></div><div style="font:300 26px/1.6 Jost;color:#A9A8AD;margin-top:48px;max-width:640px">Cada fio escolhido para o seu formato de olho. Leve, natural e feito para durar.</div></div>${head(SIL,6)}${foot(SIL,'Lash design')}`],
 // 7 fidelidade
 [BONE,`<div style="position:absolute;inset:0"><img src="${PP('cartao-fidelidade-frente')}" style="position:absolute;width:620px;left:110px;top:300px;transform:rotate(-5deg);box-shadow:${shadow}"><img src="${PP('cartao-fidelidade-verso')}" style="position:absolute;width:620px;left:340px;top:640px;transform:rotate(4deg);box-shadow:${shadow}"></div>${head(SIL,7)}${foot(SIL,'Cartão fidelidade')}`],
 // 8 cuidados
 [MIST,`<div style="position:absolute;inset:0"><img src="${PP('cartao-cuidados-frente')}" style="position:absolute;width:420px;left:110px;top:270px;transform:rotate(-4deg);box-shadow:${shadow}"><img src="${PP('cartao-cuidados-verso')}" style="position:absolute;width:420px;left:540px;top:330px;transform:rotate(3deg);box-shadow:${shadow}"></div>${head(SIL,8)}${foot(SIL,'Guia pós extensão')}`],
 // 9 paleta
 [BONE,`<div style="position:absolute;left:72px;right:72px;top:180px;bottom:150px;display:grid;grid-template-rows:2fr 1fr 1fr 1fr;gap:0">${[[G,'Grafite','#232325',MIST],['linear-gradient(100deg,#8E8E93,#E4E4E7 50%,#8E8E93)','Prata','#C2C2C6',INK],[GOLD,'Dourado','#C6A867',INK],[MIST,'Névoa','#ECEBE8',INK]].map(([b,n,h,c])=>`<div style="background:${b};display:flex;justify-content:space-between;align-items:flex-end;padding:28px 32px;color:${c}"><span style="font:400 44px 'Cormorant Garamond'">${n}</span><span class="lbl" style="font-size:15px">${h}</span></div>`).join('')}</div>${head(SIL,9)}${foot(SIL,'Paleta')}`],
 // 10 tipografia
 [G,`<div style="position:absolute;left:90px;right:90px;top:230px;color:${MIST};display:flex;flex-direction:column;gap:72px"><div><div class="lbl" style="font-size:14px;color:${GOLD}">Títulos · Cormorant Garamond</div><div style="font:500 150px/1 'Cormorant Garamond'">Aa Bb</div></div><div><div class="lbl" style="font-size:14px;color:${GOLD}">Assinatura · Mrs Saint Delafield</div><div style="font:400 120px/1.1 'Mrs Saint Delafield'">Nathalia Matos</div></div><div><div class="lbl" style="font-size:14px;color:${GOLD}">Textos · Jost Light</div><div style="font:300 34px/1.5 Jost;color:#BDBDC1">Extensão de cílios, volume brasileiro, fio a fio e lash lifting.</div><div class="lbl" style="font-size:26px;margin-top:22px">Lash design</div></div></div>${head(SIL,10)}${foot(SIL,'Tipografia')}`],
 // 11 perfil instagram (celular)
 [MIST,`<div style="position:absolute;left:300px;top:150px;width:480px;height:1000px;border-radius:64px;background:#111;padding:14px;box-shadow:${shadow}"><div style="width:100%;height:100%;border-radius:52px;background:#fff;overflow:hidden;padding:70px 26px 0;font-family:Jost;color:#222">
  <div style="display:flex;align-items:center;gap:22px"><img src="${K('avatar-grafite.svg')}" style="width:120px;border-radius:50%"><div style="display:flex;gap:22px;text-align:center;font-size:15px"><div><b style="font-weight:500;font-size:19px;display:block">128</b>posts</div><div><b style="font-weight:500;font-size:19px;display:block">4,2 mil</b>seguidores</div><div><b style="font-weight:500;font-size:19px;display:block">310</b>seguindo</div></div></div>
  <div style="font-size:16px;margin-top:16px;line-height:1.45"><b style="font-weight:500">Nathalia Matos · Lash Design</b><br>Extensão de cílios e lash lifting ✦<br>Agende pelo link abaixo</div>
  <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3px;margin:22px -26px 0">${['icone-grafite','icone-claro','fundo-premium-no-osso','avatar-osso','icone-dourado','selo-premium-no-osso','fundo-branco-e-ouro-no-grafite','monograma-premium','icone-grafite'].map(n=>`<div style="aspect-ratio:4/5;background:${BONE} url('${K(n+'.png')}') center/cover"></div>`).join('')}</div></div></div>${head(SIL,11)}${foot(SIL,'Perfil')}`],
 // 12 fechamento
 [BONE,`<div style="position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:60px"><img src="${K('logo-principal-premium.svg')}" style="width:720px"><div class="lbl" style="font-size:17px;color:${GR}">Agende seu horário · @nathaliamatos.lash</div></div>${head(SIL,12)}`],
];
(async()=>{fs.mkdirSync('out/feed',{recursive:true});const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(let i=0;i<posts.length;i++){const [bg,body]=posts[i];const dark=bg===G;
 fs.writeFileSync('out/_f.html',`<html><head>${fontCss}<style>${BASE}</style></head><body><div style="width:1080px;height:1350px;position:relative;overflow:hidden;background:${bg}">${body}${grain(dark?.12:.06)}</div></body></html>`);
 await p.goto('file://'+path.resolve('out/_f.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
 await p.screenshot({path:`out/feed/nathalia-matos-post-${String(i+1).padStart(2,'0')}.jpg`,type:'jpeg',quality:92});}
await b.close()})();
