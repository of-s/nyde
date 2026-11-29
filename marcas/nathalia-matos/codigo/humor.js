// Série de humor sobre lash, estilo post de tweet, fundo prata
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');const {fontCss,K,grain,BASE}=require('./common.js');
const SB=`linear-gradient(135deg,#9A9AA0 0%,#E9E9EC 35%,#C4C4C8 55%,#F4F4F6 72%,#A3A3A8 100%)`;
const INK='#1A1A1B',GR='#3A3A3D',MUTE='#7A7A80';
const ic={c:'<path d="M4 5h16v11H9l-5 4z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>',r:'<path d="M7 7h10l-2.5-2.5M17 17H7l2.5 2.5M17 7v4M7 17v-4" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>',h:'<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z" fill="none" stroke="currentColor" stroke-width="1.6"/>',s:'<path d="M6 4h12v16l-6-4-6 4z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>'};
const card=(txt,dark,n)=>{const bg=dark?'#1F1F21':'#FFFFFF',fg=dark?'#ECEBE8':INK,mu=dark?'#9A9AA0':MUTE,ln=dark?'rgba(255,255,255,.12)':'rgba(26,26,27,.1)';
 return `<div style="position:absolute;left:80px;right:80px;top:50%;transform:translateY(-52%);background:${bg};border-radius:34px;padding:56px 60px 40px;box-shadow:0 40px 90px rgba(0,0,0,.28)">
 <div style="display:flex;align-items:center;gap:22px"><div style="width:96px;height:96px;border-radius:50%;background:${dark?SB:'#232325'};display:flex;align-items:center;justify-content:center"><img src="${K('monograma-'+(dark?'grafite':'para-fundo-escuro')+'.svg')}" style="width:66px"></div>
 <div><div style="font:500 34px/1.2 Jost;color:${fg}">Nathalia Matos</div><div style="font:300 28px/1.3 Jost;color:${mu};margin-top:4px">@lash_matos</div></div></div>
 <div style="font:400 56px/1.34 Jost;color:${fg};margin-top:40px;white-space:pre-line;letter-spacing:-.005em">${txt}</div>
 <div style="font:300 25px Jost;color:${mu};margin-top:36px;padding-bottom:26px;border-bottom:1px solid ${ln}">Lash Design · Rio de Janeiro</div>
 <div style="display:flex;justify-content:space-between;margin-top:26px;color:${mu};font:300 25px Jost">${[['c',''],['r',''],['h',''],['s','']].map(([k,v])=>`<span style="display:flex;align-items:center;gap:12px"><svg viewBox="0 0 24 24" style="width:34px;height:34px">${ic[k]}</svg>${v}</span>`).join('')}</div></div>`};
const H='#lashdesigner #extensaodecilios #humor #lashlife #lashmatos',WA='📲 WhatsApp (21) 98802-3290';
const P=[
 ['dormir-cedo','Eu: hoje eu durmo cedo.\n\nTambém eu, às 2h da manhã: assistindo vídeo de aplicação de cílios 👁️',0,'Quem mais? 🙋‍♀️ Marca aquela amiga que também vive nesse looping.'],
 ['bem-natural','Cliente: quero bem natural.\n\nTambém a cliente: me manda foto de Mega Volume 😅',1,'Tudo bem, a gente ama as duas versões 🤍 No atendimento eu te ajudo a escolher o efeito que combina com o seu olhar.'],
 ['acordo-assim','Rímel? Não conheço.\nEu acordo assim. ✨',0,'A melhor parte da extensão: acordar pronta. Vem descobrir 😉'],
 ['relacao-estavel','Minha relação mais estável é com a minha manutenção de cílios.\n\nFiel, pontual e sem drama. 🤍',1,'A cada 15 a 21 dias, sem falta 😂 Já marcou a sua?'],
 ['esporte-radical','Dormir de bruços com extensão de cílios é esporte radical.',0,'Dica de verdade: durma de barriga para cima ou de lado, e use uma fronha de cetim. Seus cílios agradecem 😴'],
 ['melhor-feedback','A cliente dormir na maca é o melhor feedback que uma lash designer pode receber. 😴',1,'Se você já cochilou aqui, comenta um 💤'],
 ['pisca-pisca','O pisca-pisca da árvore pode até queimar.\n\nO meu olhar, não. 🎄',0,'Natal com o olhar pronto ✨ A agenda abre dia 05/12.'],
 ['meta-reveillon','Meta para o Réveillon: chegar com o olhar pronto e fingir que nasci assim. 🥂',1,'Bora cumprir essa meta juntas? Vagas para o Réveillon a partir de 05/12.'],
 ['ja-posso-molhar','Eu, 5 minutos depois da aplicação:\n“já posso molhar?” 💧',0,'Resposta oficial: espera 24 horas 😂 Depois disso, pode e deve lavar todos os dias.'],
 ['piscando-pro-espelho','Fazer extensão e passar o resto do dia piscando para o espelho.\n\nQuem nunca? 😍',1,'Confessa nos comentários 👇'],
];
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});fs.mkdirSync('out/humor',{recursive:true});const meta={feed:[]};
 for(const [n,txt,dark,cap] of P){const f=`nathalia-matos-humor-${n}.jpg`;
  fs.writeFileSync('out/_h.html',`<html><head>${fontCss}<style>${BASE}</style></head><body><div style="width:1080px;height:1350px;position:relative;overflow:hidden;background:${SB}"><img src="${K('padrao-cilio-claro-4x5.png')}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.07;mix-blend-mode:multiply">${card(txt,dark,P.findIndex(x=>x[0]===n))}<div class="lbl" style="position:absolute;bottom:56px;left:0;right:0;text-align:center;font-size:15px;color:${GR}">Humor de lash · @lash_matos</div>${grain(.05)}</div></body></html>`);
  await p.goto('file://'+path.resolve('out/_h.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);await p.screenshot({path:'out/humor/'+f,type:'jpeg',quality:92});
  meta.feed.push({f,cap:txt.replace(/\n+/g,' ')+'\n\n'+cap+'\n\n'+WA+'\n\n'+H})}
 fs.writeFileSync('out/humor/meta.json',JSON.stringify(meta));await b.close()})();
