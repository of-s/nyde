// Nova interface (app) do manual da Nathalia Matos
const fs=require('fs');const P='nathalia-matos-';
const ML=fs.readFileSync('manual.js','utf8').split('\n');
const pick=n=>ML.find(l=>l.startsWith('const '+n+'='));
const D=new Function(['CHK','G','versoes','horiz','assin','reforc','fundos','mono','fotos','padroes','apl','cores','papel','anim','mov','rid'].map(n=>pick(n)).join('\n')+';return {versoes,horiz,assin,reforc,fundos,mono,fotos,padroes,apl,cores,papel,anim,mov,rid}')();
const files=JSON.parse(fs.readFileSync('out/files.json','utf8'));
const has=f=>!!files['dl/'+f];
const CT=require('./conteudo_dados.js');const NT=JSON.parse(fs.readFileSync('out/natal/meta.json','utf8'));const AN=JSON.parse(fs.readFileSync('out/anonovo/meta.json','utf8'));const ES=JSON.parse(fs.readFileSync('out/estilos/meta.json','utf8'));
const RS=JSON.parse(fs.readFileSync('out/resultados/meta.json','utf8'));
for(const x of [...RS.feed,...RS.stories])files['dl/'+x.f]='out/resultados/'+x.f;files['dl/nathalia-matos-reels-abrindo-os-olhos.mp4']='out/resultados/nathalia-matos-reels-abrindo-os-olhos.mp4';files['img/poster-reels-abrindo-os-olhos.jpg']='out/resultados/_poster_reels-abrindo-os-olhos.jpg';
const NR=JSON.parse(fs.readFileSync('out/natal-real/meta.json','utf8'));for(const x of [...NR.feed,...NR.stories])files['dl/'+x.f]='out/natal-real/'+x.f;
const AA=JSON.parse(fs.readFileSync('out/agenda-abre/meta.json','utf8'));for(const x of [...AA.feed,...AA.stories])files['dl/'+x.f]='out/agenda-abre/'+x.f;
const HM=JSON.parse(fs.readFileSync('out/humor/meta.json','utf8'));for(const x of HM.feed)files['dl/'+x.f]='out/humor/'+x.f;
const RVL=[["rasgo", "Papel rasgando em estrela", "Revela a foto real e a data 05.12 · 14 s"], ["rasgo-meio", "Papel rasgado no meio", "Abre um buraco no papel grafite e mostra o anúncio · 13 s"], ["parede", "Folha descolando da parede", "A folha branca descola e aparece o save the date · 13 s"], ["cartazes", "Cartazes colados", "Em breve, Agenda de Natal e Réveillon colados na parede · 13 s"], ["circulo", "Texto em círculo", "Texto girando em volta da foto da Nathalia · 13 s"], ["adesivos", "Adesivos", "Adesivo prata colado em vários fundos · 12 s"]];for(const [k] of RVL){files['dl/nathalia-matos-reels-revelacao-'+k+'.mp4']='out/rv/nathalia-matos-reels-revelacao-'+k+'.mp4';files['img/poster-reels-revelacao-'+k+'.jpg']='out/rv/_poster_reels-revelacao-'+k+'.jpg'}
const PLAN=require('./plano.js')();
const H='#lashdesigner #extensaodecilios #cilios #lashdesign #lashmatos';
const title=f=>f.replace(P,'').replace(/\.(jpg|png|mp4|svg)$/,'').replace(/^(natal|anonovo|estilo|story|carrossel)-/,'').replace(/^\d\d-/,'').replace(/-/g,' ').replace(/^./,c=>c.toUpperCase());
// ---------- POSTS ----------
const posts=[];
CT.forEach((p,i)=>posts.push({f:P+'conteudo-'+String(i+1).padStart(2,'0')+'.jpg',t:'img',r:'4/5',c:'conteudo',n:p.title||p.q||p.name,cap:p.cap,d:p.d}));
AA.feed.forEach(p=>posts.push({f:p.f,t:'img',r:'4/5',c:'agenda',n:title(p.f.replace('agenda-','')),cap:p.cap}));
HM.feed.forEach(p=>posts.push({f:p.f,t:'img',r:'4/5',c:'humor',n:title(p.f.replace('humor-','')),cap:p.cap}));
RS.feed.forEach(p=>posts.push({f:p.f,t:'img',r:'4/5',c:'resultados',n:title(p.f.replace('resultado-','')),cap:p.cap}));
NR.feed.forEach(p=>posts.push({f:p.f,t:'img',r:'4/5',c:'natal',n:title(p.f.replace('natal-real-','')),cap:p.cap}));
NT.feed.forEach(p=>posts.push({f:p.f,t:'img',r:'4/5',c:'natal',n:title(p.f),cap:p.cap}));
AN.feed.forEach(p=>posts.push({f:p.f,t:'img',r:'4/5',c:'anonovo',n:title(p.f.replace('anonovo-','')),cap:p.cap}));
ES.forEach(p=>posts.push({f:p.f,t:'img',r:'4/5',c:'estilos',n:title(p.f),cap:p.cap}));
fs.readdirSync('out/carrossel').sort().forEach((f,i)=>posts.push({f,t:f.endsWith('.mp4')?'vid':'img',poster:f.endsWith('.mp4')?'img/p-'+f.replace('.mp4','.jpg'):null,r:'4/5',c:'carrossel',n:'Slide '+(i+1)+' · '+title(f),cap:i===0?'Nova marca, o mesmo cuidado ✨\n\nArrasta para o lado e conhece a nova identidade 👉\n\n'+H:''}));
for(let i=1;i<=12;i++)posts.push({f:P+'post-'+String(i).padStart(2,'0')+'.jpg',t:'img',r:'4/5',c:'feed',n:'Arte '+i+' da marca',cap:'Nova identidade da Nathalia Matos Lash Design ✨\n\n'+H});
NT.stories.forEach(p=>posts.push({f:p.f,t:'img',r:'9/16',c:'stories',n:title(p.f),tip:p.tip}));
AA.stories.forEach(p=>posts.push({f:p.f,t:'img',r:'9/16',c:'stories',n:title(p.f),tip:p.tip}));
RS.stories.forEach(p=>posts.push({f:p.f,t:'img',r:'9/16',c:'stories',n:title(p.f),tip:p.tip}));
NR.stories.forEach(p=>posts.push({f:p.f,t:'img',r:'9/16',c:'stories',n:title(p.f.replace('story-natal-real-','story-')),tip:p.tip}));
AN.stories.forEach(p=>posts.push({f:p.f,t:'img',r:'9/16',c:'stories',n:title(p.f.replace('anonovo-','')),tip:p.tip}));
// ---------- VÍDEOS ----------
const vpost=k=>files['img/poster-'+k+'.jpg']?'img/poster-'+k+'.jpg':files['img/p-'+P+k+'.jpg']?'img/p-'+P+k+'.jpg':null;
const vids=[];
files['dl/nathalia-matos-reels-discagem.mp4']='out/rv/nathalia-matos-reels-discagem.mp4';files['img/poster-reels-discagem.jpg']='out/rv/_poster_reels-discagem.jpg';
files['dl/nathalia-matos-reels-escolha.mp4']='out/rv/nathalia-matos-reels-escolha.mp4';files['img/poster-reels-escolha.jpg']='out/rv/_poster_reels-escolha.jpg';
files['dl/nathalia-matos-reels-escolhendo.mp4']='out/rv/nathalia-matos-reels-escolhendo.mp4';files['img/poster-reels-escolhendo.jpg']='out/rv/_poster_reels-escolhendo.jpg';
files['dl/nathalia-matos-reels-sorteio.mp4']='out/rv/nathalia-matos-reels-sorteio.mp4';files['img/poster-reels-sorteio.jpg']='out/rv/_poster_reels-sorteio.jpg';
vids.push({f:P+'reels-sorteio.mp4',t:'vid',poster:'img/poster-reels-sorteio.jpg',r:'9/16',c:'revel',n:'Escolhendo até parar em um',tip:'A seleção pula entre as fotos, desacelera e para em um olhar · 14 s · com som próprio'});
vids.push({f:P+'reels-escolhendo.mp4',t:'vid',poster:'img/poster-reels-escolhendo.jpg',r:'9/16',c:'revel',n:'Escolhendo os cílios',tip:'Grade em preto e branco que vai ganhando cor e depois cada resultado em tela cheia · 14 s · com som próprio'});
vids.push({f:P+'reels-escolha.mp4',t:'vid',poster:'img/poster-reels-escolha.jpg',r:'9/16',c:'revel',n:'Escolha o seu procedimento',tip:'Os 5 procedimentos acendem um por vez com nome e descrição · 15 s · com som próprio'});
vids.push({f:P+'reels-discagem.mp4',t:'vid',poster:'img/poster-reels-discagem.jpg',r:'9/16',c:'revel',n:'Teclado com os resultados',tip:'O WhatsApp é discado tecla por tecla, cada número mostra uma foto real e a ligação abre os resultados · 16 s · com som de discagem'});
RVL.forEach(([k,n,d])=>vids.push({f:P+'reels-revelacao-'+k+'.mp4',t:'vid',poster:'img/poster-reels-revelacao-'+k+'.jpg',r:'9/16',c:'revel',n,tip:d+' · com som próprio'}));
vids.push({f:P+'reels-abrindo-os-olhos.mp4',t:'vid',poster:'img/poster-reels-abrindo-os-olhos.jpg',r:'9/16',c:'som',n:'Abrindo os olhos',tip:'Vídeo real de cliente, com som próprio · 16 s'});
D.rid.forEach(([k,n,d])=>vids.push({f:P+k+'.mp4',t:'vid',poster:vpost(k),r:'9/16',c:'som',n,tip:d+' · com som próprio'}));
D.mov.forEach(([k,n,d])=>vids.push({f:P+k+'.mp4',t:'vid',poster:vpost(k),r:k.includes('4x5')?'4/5':'9/16',c:'logo',n,tip:d}));
D.anim.forEach(([k,n,d])=>vids.push({f:P+k+'.mp4',t:'vid',poster:vpost(k),r:d.includes('9:16')?'9/16':d.includes('1:1')?'1/1':'4/5',c:'logo',n,tip:d}));
vids.push({f:P+'reels-modelo.mp4',t:'vid',poster:'img/poster-reels-modelo.jpg',r:'9/16',c:'antes',n:'Modelo antes e depois',tip:'Mostra onde entram os vídeos: antes, passada de mão, depois e encerramento.'});
vids.push({f:P+'reels-transicao-chroma.mp4',t:'vid',poster:'img/poster-reels-transicao.jpg',r:'9/16',c:'antes',n:'Transição com fundo verde',tip:'No CapCut: cole por cima do corte e use Recortar › Chroma key para tirar o verde.'});
vids.push({f:P+'reels-encerramento.mp4',t:'vid',poster:'img/poster-reels-encerramento.jpg',r:'9/16',c:'antes',n:'Encerramento com @',tip:'Cole no final dos seus Reels.'});
fs.readdirSync('out/reels').filter(f=>f.includes('etiqueta')).forEach(f=>vids.push({f,t:'img',r:'1/1',c:'antes',n:title(f.replace('etiqueta-','Etiqueta ')),tip:'PNG transparente para colocar por cima do vídeo.',dark:1}));
// ---------- MARCA ----------
const kt=(n,b,bg,extra={})=>({f:P+b+(has(P+b+'.png')?'.png':'.jpg'),svg:has(P+b+'.svg')?P+b+'.svg':null,pv:has(P+b+'.svg')?P+b+'.svg':P+b+(has(P+b+'.png')?'.png':'.jpg'),t:'img',r:'1/1',n,bg:bg&&bg.startsWith('repeating')?'chk':bg,...extra});
const M=[
 {id:'logo',n:'Logo',d:'Versão vertical, horizontal e assinatura. Use a vertical sempre que houver espaço.',it:[...D.versoes.map(([n,b,bg])=>kt(n,b,bg)),...D.horiz.map(([n,b,bg])=>kt(n,b,bg)),...D.assin.map(([n,b,bg])=>kt(n,b,bg))]},
 {id:'pequeno',n:'Para tamanhos pequenos',d:'Traço reforçado: use quando o logo ficar com menos de 200 px (menu de site, e-mail, etiqueta).',it:D.reforc.map(([n,b,bg])=>kt(n,b,bg))},
 {id:'monograma',n:'Monograma',d:'O NM com cílio é o símbolo. O simplificado serve para bordado, carimbo e tamanhos mínimos.',it:D.mono.map(([n,b,bg])=>kt(n,b,bg))},
 {id:'fundos',n:'Fundos e foto',d:'Artes prontas em 2400 × 1800 px e o logo sobre a foto da Nathalia.',it:[...D.fundos.map(([n,b])=>kt(n,b,'#fff',{full:1})),...D.fotos.map(([n,f,d])=>({f:P+f,pv:P+f,t:'img',r:'1/1',n,tip:d,full:1}))]},
 {id:'aplicacoes',n:'Aplicações',d:'Foto de perfil, selo, ícones, logos redondas e capas de destaque.',it:[...D.apl.map(([n,b])=>kt(n,b,'#ECEBE8')),...NT.capas.map(c=>({f:c.f,pv:c.f,t:'img',r:'1/1',n:'Capa de destaque · '+c.t,bg:'#ECEBE8'}))]},
 {id:'padroes',n:'Padrões',d:'Para papel de seda, sacolinha, caixa de cílios e fundo de stories.',it:D.padroes.map(([n,b])=>kt(n,b,'#fff',{full:1}))},
 {id:'site',n:'Site e link',d:'Ícones para site e celular (só o símbolo) e a prévia que aparece no WhatsApp.',it:[kt('Favicon 32 px','favicon-32','#fff'),kt('Ícone iPhone 180 px','apple-touch-icon-180','#fff'),kt('Ícone 512 px','icone-512','#fff'),{f:P+'previa-link-1200x630.jpg',pv:P+'previa-link-1200x630.jpg',t:'img',r:'1/1',n:'Prévia de link 1200 × 630',full:1}]},
];

// ---------- novidades v5 ----------
const DS=JSON.parse(fs.readFileSync('out/destaques/meta.json','utf8'));for(const x of DS)files['dl/'+x.f]='out/destaques/'+x.f;
const MKF=['tag','ecobag','cartoes','cuidados','quadro'].map(k=>'nathalia-matos-mockup-foto-'+k+'.jpg');for(const f of MKF)files['dl/'+f]='out/mk/'+f;files['dl/creditos-fotos.txt']='out/mk/creditos-fotos.txt';
const MDA=fs.readdirSync('out/marcadagua').filter(f=>f.endsWith('.png'));for(const f of MDA)files['dl/'+f]='out/marcadagua/'+f;
const VET=fs.readdirSync('out/vetores').filter(f=>/\.(pdf|eps)$/.test(f)).sort();for(const f of VET)if(!f.endsWith('.eps'))files['dl/'+f]='out/vetores/'+f;
const TRA=fs.readdirSync('out/transparente').filter(f=>f.endsWith('.webm'));for(const f of TRA){files['dl/'+f]='out/transparente/'+f;const pv=f.replace('.webm','.png').replace('nathalia-matos-','_poster_');files['dl/'+pv]='out/transparente/'+pv}
const PADF=fs.readdirSync('out/kit').filter(f=>/^nathalia-matos-padrao-.*-(4x5|9x16|1x1|faixa)\.(png|svg)$/.test(f));for(const f of PADF)files['dl/'+f]='out/kit/'+f;
const VN={'logo-principal-premium':'Logo prata','logo-principal-grafite':'Logo grafite','logo-principal-preto':'Logo preto','logo-principal-branco':'Logo branco','logo-principal-para-fundo-escuro':'Logo fundo escuro','logo-horizontal-premium':'Horizontal prata','logo-horizontal-grafite':'Horizontal grafite','monograma-premium':'Monograma prata','monograma-grafite':'Monograma grafite','logo-redonda-grafite':'Logo redonda','selo-dourado-no-grafite':'Selo dourado','assinatura-grafite':'Assinatura grafite','assinatura-dourado':'Assinatura dourada'};
const NEWM=[
 {id:'mockfoto',n:'Mockups com foto real',d:'Fotos reais (Pexels, uso gratuito) com a marca aplicada: tag, ecobag, cartões, cuidados e quadro.',it:MKF.map(f=>({f,pv:f,t:'img',r:'1/1',n:{tag:'Tag',ecobag:'Ecobag',cartoes:'Cartões',cuidados:'Cuidados entre pedras',quadro:'Quadro na parede'}[f.match(/foto-(\w+)/)[1]],full:1}))},
 {id:'destaques',n:'Capas de destaque',d:'Ícones de traço fino. O desenho fica no círculo central, que é o que o Instagram mostra. Use todas claras ou todas escuras.',it:DS.map(x=>({f:x.f,pv:x.f,t:'img',r:'1/1',n:x.perfil?'Foto de perfil · '+x.v:x.prev?'Prévia no perfil · '+x.v:x.n+' · '+x.v,full:1}))},
 {id:'marcadagua',n:"Marca d'água",d:'PNG transparente com opacidade baixa, para proteger as fotos de resultado.',it:MDA.map(f=>({f,pv:f,t:'img',r:'1/1',n:f.replace('nathalia-matos-marca-dagua-','').replace('.png','').replace('-',' '),bg:f.includes('branca')?'#3A3A3D':'chk'}))},
 {id:'vetores',n:'Vetores para gráfica e Canva',d:'PDF e EPS vetoriais: abrem no Illustrator, no Corel e na gráfica sem perder qualidade. No Canva, use o SVG ou o PDF.',it:VET.slice().sort((a,b)=>{const ka=Object.keys(VN).indexOf(a.replace('nathalia-matos-','').replace(/\.(pdf|eps)$/,'')),kb=Object.keys(VN).indexOf(b.replace('nathalia-matos-','').replace(/\.(pdf|eps)$/,''));return ka-kb||a.localeCompare(b)}).map(f=>{const k=f.replace('nathalia-matos-','').replace(/\.(pdf|eps)$/,'');return {f,pv:P+k+'.svg',t:'img',r:'1/1',n:(VN[k]||k),fmt:f.endsWith('.pdf')?'PDF':'EPS',kitfile:1,bg:k.includes('branco')||k.includes('fundo-escuro')?'#3A3A3D':'#fff'}})},
 {id:'transparente',n:'Logo animada transparente',d:'Vídeo WEBM com fundo transparente, para colocar por cima dos seus vídeos no CapCut ou em outro editor.',it:TRA.map(f=>({f,pv:f.replace('.webm','.png').replace('nathalia-matos-','_poster_'),t:'img',r:'1/1',n:f.includes('claro')?'Para fundo claro':'Para fundo escuro',fmt:'WEBM',kitfile:1,bg:f.includes('escuro')?'#3A3A3D':'chk'}))},
];
const papel=D.papel.map(([n,k,s,d])=>({n,s,d,pdf:P+'cartao-'+k+'-grafica.pdf',fr:P+'cartao-'+k+'-frente.jpg',vs:P+'cartao-'+k+'-verso.jpg'}));
const ALL=Object.keys(files).filter(k=>k.startsWith('dl/')).map(k=>k.slice(3));
files['dl/nyde-logo-preto.svg']='out/kit/nyde-logo-preto.svg';files['img/padrao-tile.png']='out/site/img/padrao-tile.png';
DS.filter(x=>x.f.includes('-destaque-')).forEach(x=>posts.push({f:x.f,t:'img',r:'9/16',c:'destaques',n:'Destaque · '+x.n+' · '+x.v,tip:'Capa de destaque. No Instagram: Novo destaque › Editar capa › escolha esta imagem.'}));
{const i=M.findIndex(x=>x.id==='aplicacoes');M.splice(i+1,0,NEWM[0],NEWM[1]);const j=M.findIndex(x=>x.id==='padroes');M.splice(j+1,0,NEWM[2]);M.push(NEWM[3],NEWM[4])}
const DATA={posts,vids,M,papel,cores:D.cores,PLAN,ALL,V:Date.now().toString(36)};
// extra posters
files['img/poster-reels-transicao.jpg']='out/reels/_poster_reels-transicao-chroma.jpg';files['img/poster-reels-encerramento.jpg']='out/reels/_poster_reels-encerramento.jpg';
fs.writeFileSync('out/files.json',JSON.stringify(files));
const CSS=fs.readFileSync(__dirname+'/app.css','utf8'),JS=fs.readFileSync(__dirname+'/app_client.js','utf8');
const html=`<title>Nathalia Matos Lash Design</title>
<link rel="artifact-thumbnail" href="thumb.jpg">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&family=Jost:wght@300;400;500&family=Mrs+Saint+Delafield&display=swap">
<style>${CSS}</style>
<header class="top"><div class="tin"><img src="dl/${P}monograma-premium.svg" alt="" class="tlogo"><div class="tname"><b>Nathalia Matos</b><span>Lash Design · manual</span></div><button class="tall" id="tall" aria-label="Baixar tudo">Baixar tudo</button></div></header>
<main id="app"></main>
<nav class="tabs" aria-label="Seções"><div class="tabin">
<a href="#inicio" data-v="inicio"><svg viewBox="0 0 24 24"><path d="M3.5 11L12 4l8.5 7M6 9.5V20h12V9.5"/></svg><span>Início</span></a>
<a href="#agenda" data-v="agenda"><svg viewBox="0 0 24 24"><rect x="3.5" y="5" width="17" height="15.5" rx="2.5"/><path d="M3.5 10h17M8 3v4M16 3v4"/></svg><span>Agenda</span></a>
<a href="#posts" data-v="posts"><svg viewBox="0 0 24 24"><rect x="3.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.5"/></svg><span>Posts</span></a>
<a href="#videos" data-v="videos"><svg viewBox="0 0 24 24"><rect x="3.5" y="4.5" width="17" height="15" rx="3"/><path d="M10 9l5 3-5 3z"/></svg><span>Vídeos</span></a>
<a href="#marca" data-v="marca"><svg viewBox="0 0 24 24"><path d="M12 3l2.2 6.3L21 12l-6.8 2.7L12 21l-2.2-6.3L3 12l6.8-2.7z"/></svg><span>Marca</span></a></div></nav>
<div id="vw" class="vw" hidden></div><div id="tst" role="status"></div>
<script src="jszip.min.js"></script>
<script>const DATA=${JSON.stringify(DATA).replace(/</g,'\\u003c')};
${JS}</script>`;
fs.writeFileSync('out/site/index.html',html);console.log('ok',posts.length,vids.length,M.reduce((a,b)=>a+b.it.length,0),Math.round(html.length/1024)+'KB');
