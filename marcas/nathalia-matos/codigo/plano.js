// monta o plano de 3 posts por dia (29/11/2026 a 15/01/2027)
const fs=require('fs');const P='nathalia-matos-';
module.exports=function(){
const CT=require('./conteudo_dados.js');const NT=JSON.parse(fs.readFileSync('out/natal/meta.json','utf8'));const AN=JSON.parse(fs.readFileSync('out/anonovo/meta.json','utf8'));const ES=JSON.parse(fs.readFileSync('out/estilos/meta.json','utf8'));const NR=JSON.parse(fs.readFileSync('out/natal-real/meta.json','utf8'));const nr=k=>{const x=NR.feed.find(p=>p.f.includes(k));return {t:'img',f:x.f,cap:x.cap,lab:'Natal real',sec:'natal'}};const nrs=k=>{const x=NR.stories.find(p=>p.f.includes(k));return {t:'img',f:x.f,tip:x.tip,lab:'Stories',sec:'natal',v:1}};const AA=JSON.parse(fs.readFileSync('out/agenda-abre/meta.json','utf8'));const aa=k=>{const x=AA.feed.find(p=>p.f.includes(k));return {t:'img',f:x.f,cap:x.cap,lab:'Abertura',sec:'agenda'}};const aas=k=>{const x=AA.stories.find(p=>p.f.includes(k));return {t:'img',f:x.f,tip:x.tip,lab:'Stories',sec:'agenda',v:1}};const RS=JSON.parse(fs.readFileSync('out/resultados/meta.json','utf8'));
const H='#lashdesigner #extensaodecilios #cilios #lashdesign #lashmatos',WA='📲 Agende pelo WhatsApp (21) 98802-3290';
const nf=k=>{const x=NT.feed.find(p=>p.f.includes(k));return {t:'img',f:x.f,cap:x.cap,lab:'Natal',sec:'natal'}};
const ns=k=>{const x=NT.stories.find(p=>p.f.includes('story-'+k));return {t:'img',f:x.f,tip:x.tip,lab:'Stories',sec:'natal',v:1}};
const af=k=>{const x=AN.feed.find(p=>p.f.includes(k));return {t:'img',f:x.f,cap:x.cap,lab:'Ano Novo',sec:'anonovo'}};
const as=k=>{const x=AN.stories.find(p=>p.f.includes(k));return {t:'img',f:x.f,tip:x.tip,lab:'Stories',sec:'anonovo',v:1}};
const reel=(k,lab,cap)=>({t:'vid',f:P+k+'.mp4',poster:k.startsWith('movimento')?'img/p-'+P+k+'.jpg':'img/poster-'+k+'.jpg',cap:cap+'\n\n'+WA+'\n\n'+H,lab,sec:k.startsWith('movimento')?'animadas':'reels-som'});
const est0=ES.map(x=>({t:'img',f:x.f,cap:x.cap,lab:'Estilo',sec:'estilos'}));const res=RS.feed.map(x=>({t:'img',f:x.f,cap:x.cap,lab:'Resultado real',sec:'resultados'}));const est=[];est0.forEach((x,i)=>{if(i%2===0&&res[i/2])est.push(res[i/2]);est.push(x)});const HU=JSON.parse(fs.readFileSync('out/humor/meta.json','utf8')).feed.map(x=>({t:'img',f:x.f,cap:x.cap,lab:'Humor',sec:'humor'}));const FIX={'12/12':'esporte-radical','16/12':'dormir-cedo','18/12':'pisca-pisca','21/12':'bem-natural','25/12':'meta-reveillon'};const hu=k=>HU.find(x=>x.f.includes(k));const HUA=[...HU];HU.splice(0,HU.length,...HU.filter(x=>!Object.values(FIX).some(k=>x.f.includes(k))));const ord=['acordo-assim','ja-posso-molhar','melhor-feedback','relacao-estavel','piscando'];HU.sort((a,b)=>ord.findIndex(k=>a.f.includes(k))-ord.findIndex(k=>b.f.includes(k)));const mix=[];const L=Math.max(est.length,HU.length);for(let k=0;k<L;k++){if(HU[k])mix.push(HU[k]);if(est[k])mix.push(est[k])}est.length=0;est.push(...mix);let ei=0;const nextEst=()=>est[(ei++)%est.length];
const rs=k=>{const x=RS.stories.find(p=>p.f.includes(k));return {t:'img',f:x.f,tip:x.tip,lab:'Stories',sec:'resultados',v:1}};
const EXTRA={'28/11':aa('lista-de-espera'),'30/11':aa('agende-com-antecedencia'),'04/12':aa('ultima-hora'),'10/12':aa('planeje-suas-festas'),'12/12':reel('movimento-cilios-escuro','Reels','Do risco ao olhar pronto 👁️✨'),'27/12':aa('agenda-de-janeiro'),'29/11':{t:'img',f:P+'carrossel-01-capa.jpg',cap:'Nova marca, o mesmo cuidado ✨\n\nArrasta para o lado e conhece a nova identidade 👉 (poste os 20 slides do carrossel juntos)\n\n'+H,lab:'Carrossel',sec:'carrossel'},
 '01/12':nf('agenda-de-natal-abre'),'03/12':aa('marque-na-agenda'),'02/12':reel('reels-acelera-escuro','Reels','Nova identidade, mesmo cuidado com o seu olhar ✨'),'05/12':nf('agenda-de-natal-foto'),
 '06/12':nf('olhar-pronto'),'07/12':reel('reels-abrindo-os-olhos','Reels','Espera ela abrir os olhos… ✨'),'08/12':reel('reels-manifesto','Reels','Seu olhar, desenhado com cuidado 🤍'),'09/12':nr('olhar-que-brilha'),'11/12':nf('vale-presente'),'14/12':nr('pronta-para-a-ceia'),'19/12':nr('presente-para-voce'),'23/12':nr('seu-olhar-no-natal'),'13/12':nf('contagem-natal'),
 '15/12':reel('reels-acelera-claro','Reels','Cada detalhe pensado para o seu olhar ✨'),'17/12':nf('ultimas-vagas'),'20/12':reel('reels-acelera-retrato','Reels','Quem cuida do seu olhar 🤍'),
 '22/12':reel('movimento-cilios-claro','Reels','O olhar abrindo para as festas ✨'),'24/12':est.find(x=>x.f.includes('foto-com-frase')),'26/12':nf('reveillon-prata'),'28/12':af('simpatias'),'29/12':af('metas'),'30/12':reel('reels-acelera-escuro','Reels','Últimas vagas para a virada 🥂'),'31/12':af('brinde')};
for(const [d,k] of Object.entries(FIX))EXTRA[d]=HUA.find(x=>x.f.includes(k));
const JANF={'01/01':af('olhar-renovado'),'02/01':af('resolucao'),'03/01':af('desejo'),'04/01':af('planeje'),'05/01':af('ferias')};
const JANX=['movimento-mascara','movimento-padrao','movimento-cores','movimento-selo','movimento-cortina'];
const out=[];const d0=new Date(Date.UTC(2026,10,28));
for(let i=0;i<49;i++){const dt=new Date(d0.getTime()+i*864e5);const dd=String(dt.getUTCDate()).padStart(2,'0'),mm=String(dt.getUTCMonth()+1).padStart(2,'0'),key=dd+'/'+mm,wd=dt.getUTCDay();
 let feed,story,extra;
 const ci=CT.findIndex(p=>p.d===key);
 if(ci>=0){const p=CT[ci];feed={t:'img',f:P+'conteudo-'+String(ci+1).padStart(2,'0')+'.jpg',cap:p.cap,lab:'Feed',sec:'conteudo'}}
 else if(JANF[key])feed={...JANF[key],lab:'Feed'};
 else if(key==='28/11')feed={...aa('em-breve'),lab:'Feed'};
 else{const n=i-38;feed={t:'img',f:P+'post-'+String(((n%12)+12)%12+1).padStart(2,'0')+'.jpg',cap:'Conheça a nova identidade da Nathalia Matos Lash Design ✨\n\n'+WA+'\n\n'+H,lab:'Feed',sec:'feed'}}
 // stories
 const ab=mm==='11'||(mm==='12'&&+dd<5);
 const AB={'28/11':'faltam-poucos-dias','29/11':'lista-de-espera','01/12':'natal-ou-reveillon','02/12':'faltam-poucos-dias','04/12':'e-amanha'};
 const RVD={'28/11':'rasgo-meio','30/11':'parede','02/12':'cartazes','03/12':'circulo','05/12':'rasgo','06/12':'ADESIVO'};if(RVD[key])story={...reel(RVD[key]==='ADESIVO'?'reels-adesivo-na-rua':'reels-revelacao-'+RVD[key],'Reels ou story','A agenda de Natal e Réveillon abre dia 05/12 ✨'),sec:'revel'};else if(AB[key])story=aas(AB[key]);else if(key==='05/12')story=nrs('natal-real-agenda');
 else if(ab)story=ns('agenda-abre');
 else if(key==='24/12'||key==='25/12')story=ns('feliz-natal');
 else if(key==='31/12'||key==='01/01')story=as('feliz-2027');
 else if(mm==='01')story=(i%2)?as('agenda-janeiro'):as('meta-enquete');
 else if(wd===1)story=ns('vagas-da-semana');
 else if(key>='26/12'&&mm==='12'&&dd>='26')story=(i%2)?ns('enquete'):as('contagem-reveillon');
 else if(mm==='12'&&+dd>=18)story=[ns('contagem'),nrs('natal-real-festa'),ns('foto-agenda'),nrs('natal-real-vagas')][i%4];
 else story=[nrs('natal-real-brilhe'),rs('resultado-olhar'),nrs('natal-real-vagas'),ns('dica-24h'),ns('caixinha'),rs('resultado-volume'),ns('dica-oleo'),ns('dica-verao'),rs('resultado-relax'),ns('foto-agenda')][i%10];
 // extra
 if(EXTRA[key])extra=EXTRA[key];else if(mm==='01'&&+dd>=6&&+dd<=10)extra=reel(JANX[+dd-6],'Reels','Nathalia Matos · Lash Design ✨');else extra=nextEst();
 let ev=null;if(key==='05/12')ev='Abertura da agenda de Natal';else if(ab){const f=Math.round((Date.UTC(2026,11,5)-dt.getTime())/864e5);ev='Agenda de Natal abre dia 05/12 · falta'+(f>1?'m ':' ')+f+' dia'+(f>1?'s':'')}
 out.push({ev,k:key,y:dt.getUTCFullYear(),m:dt.getUTCMonth(),d:dt.getUTCDate(),wd,items:[feed,story,extra]});}
return out};
if(require.main===module){const p=module.exports();console.log(p.length,p[0],p.filter(x=>x.items.some(i=>!i)).length);const fs2=new Set();p.forEach(d=>d.items.forEach(i=>fs2.add(i.f)));console.log(fs2.size)}
