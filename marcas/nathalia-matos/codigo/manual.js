const fs=require('fs');
const P='nathalia-matos-';
const kit=fs.readdirSync('out/kit').filter(f=>/\.(png|svg|jpg)$/.test(f));
const feed=fs.readdirSync('out/feed').sort();
const anim=[['abertura-logo-feed','Abertura do logo','Feed 4:5 · 7 s'],['abertura-logo-stories','Abertura do logo','Stories e Reels 9:16 · 7 s'],['agenda-aberta-stories','Agenda aberta','Stories 9:16 · 8 s'],['manifesto','Manifesto','Feed 4:5 · 8 s'],['papelaria','Papelaria','Feed 4:5 · 8 s'],['monograma-loop','Monograma em loop','Quadrado 1:1 · 6 s, emenda sem corte']];
const animF=anim.map(a=>P+a[0]+'.mp4');
const mov=[['movimento-cilios-escuro','Cílios abrindo · escuro','O risco se desenha, os fios nascem e o olho abre · 9:16'],['movimento-cilios-claro','Cílios abrindo · claro','Mesma animação no fundo osso · 9:16'],['movimento-cilios-escuro-4x5','Cílios abrindo · escuro 4:5','Para feed e carrossel'],['movimento-cilios-claro-4x5','Cílios abrindo · claro 4:5','Para feed e carrossel'],['movimento-mascara','Máscara','Letras sobem uma a uma'],['movimento-padrao','Padrão','Monogramas giram, alinham e dão zoom'],['movimento-cores','Cores','Passa pelas versões de cor'],['movimento-selo','Selo','Anel se desenha e o NM entra'],['movimento-cortina','Cortina','Painel sobe revelando o logo']];
const movF=mov.map(m=>P+m[0]+'.mp4');
const car=fs.readdirSync('out/carrossel').sort();
const rid=[['reels-acelera-retrato','Acelera retrato','Com as fotos da Nathalia, termina no logo sobre a foto · 8 s'],['reels-acelera-escuro','Acelera escuro','Logo fixa, fundos cada vez mais rápidos · 8 s'],['reels-acelera-claro','Acelera claro','Mesma ideia em fundos claros · 8 s'],['reels-manifesto','Manifesto','Tipografia em movimento · 19 s']];
const ridF=rid.map(r=>P+r[0]+'.mp4');
const reels=fs.readdirSync('out/reels').filter(f=>f.startsWith(P));
const PLAN=require('./plano.js')();const CALJS=fs.readFileSync(__dirname+'/cal_client.js','utf8').replace('__PLAN__',()=>JSON.stringify(PLAN).replace(/</g,'\\u003c'));
const CT=require('./conteudo_dados.js');const ctF=CT.map((_,i)=>P+'conteudo-'+String(i+1).padStart(2,'0')+'.jpg');
const FONTES=[['Revista Oeste: tendência de extensões mais naturais em 2026','https://revistaoeste.com/oestegeral/2026/05/05/diga-adeus-as-extensoes-de-cilios-exageradas-esta-e-a-tendencia-que-domina-os-saloes-em-2026/'],['Catraca Livre: a tendência mais natural nos salões em 2026','https://catracalivre.com.br/saude-bem-estar/diga-adeus-as-extensoes-de-cilios-exageradas-a-tendencia-mais-natural-que-esta-conquistando-os-saloes-em-2026/'],['Daily Front Row: mais individualidade, menos moldes','https://fashionweekdaily.com/2026-trends-in-eyelash-extensions-more-individuality-fewer-templates/'],['ALLASH: tendências de extensão de cílios 2026','https://allash.us/lash-guide/eyelash-extension-trends-2026'],['Lashfine: tendências 2026 (materiais e tecnologia)','https://qdlashfine.com/eyelash-extensions-trends-2026/'],['KYA: wet look e cílios marrons','https://kya-shop.com/blogs/kya-beauty-guide-summer-edition/5-eyelash-extension-trends-redefining-the-look-in-2026'],['Estudo do ciclo do cílio (PMC/NIH, 2020)','https://pmc.ncbi.nlm.nih.gov/articles/PMC7482127/figure/f3'],['StatPearls: anatomia do cílio','https://www.ncbi.nlm.nih.gov/books/NBK537278/'],['João da Beleza: cola e umidade','https://joaodabeleza.com.br/blogs/blog-extensao-de-cilios/cola-de-cilios-para-alta-umidade'],['Academia Americana de Oftalmologia: segurança das extensões','https://www.aao.org/eye-health/drugs/eyelash-extension-facts-safety'],['EyeWiki (AAO): extensões de cílios','https://eyewiki.aao.org/Eyelash_Extensions'],['Itatiaia: oftalmologista explica cuidados','https://www.itatiaia.com.br/saude/extensao-de-cilios-oftalmologista-explica-cuidados-e-alerta-para-riscos/'],['A União: cresce a busca por beleza no fim do ano','https://www.auniao.pb.gov.br/noticias/economia/cresce-a-busca-por-servicos-de-beleza-no-fim-do-ano'],['Diário do Pará: salões bombando para as festas','https://diariodopara.com.br/para/saloes-de-beleza-estao-bombando-para-as-festas-do-final-de-ano/'],['Folha Vitória: salões projetam aumento no fim do ano','https://www.folhavitoria.com.br/economia/saloes-de-beleza-projetam-aumento-de-ate-70-no-faturamento-no-es/'],['Droga Raia: lash lifting e extensão','https://www.drogaraia.com.br/blog/beleza/maquiagem/lash-lifting-e-extensao'],['Vitat: lash lifting e extensão','https://vitat.com.br/lash-lifting-e-extensao/']];
const NT=JSON.parse(fs.readFileSync('out/natal/meta.json','utf8'));const nfF=NT.feed.map(x=>x.f),nsF=NT.stories.map(x=>x.f),ncF=NT.capas.map(x=>x.f);
const AN=JSON.parse(fs.readFileSync('out/anonovo/meta.json','utf8'));const afF=AN.feed.map(x=>x.f),asF=AN.stories.map(x=>x.f);
const ES=JSON.parse(fs.readFileSync('out/estilos/meta.json','utf8'));const esF=ES.map(x=>x.f);
const pap=fs.readdirSync('out/papelaria').filter(f=>f.startsWith(P));
const ALL=[...esF,...afF,...asF,...nfF,...nsF,...ncF,...ctF,...kit,...feed,...pap,...animF,...reels,...movF,...car,...ridF];
const esc=s=>s.replace(/&/g,'&amp;').replace(/</g,'&lt;');
const CHK='repeating-conic-gradient(#E6E5E1 0 25%,#F2F1EE 0 50%) 0 0/18px 18px';
function tile(label,base,bg,{wide=false,dark=false,pad='12%'}={}){
 const files=[base+'.png',base+'.svg'].filter(f=>kit.includes(P+f));
 return `<figure class="tile${wide?' wide':''}"><div class="pv" style="background:${bg};padding:${pad}"><img src="dl/${P}${base}.svg" alt="${esc(label)}"></div><figcaption><span>${esc(label)}</span><span class="btns">${files.map(f=>`<button class="dl" data-f="${P}${f}">↓ ${f.split('.').pop().toUpperCase()}</button>`).join('')}</span></figcaption></figure>`}
const G='#232325';
const sec=(id,n,t,lead,body)=>`<section id="${id}"><header class="sh"><span class="num">${n}</span><h2>${t}</h2>${lead?`<p class="lead">${lead}</p>`:''}</header>${body}</section>`;
const versoes=[['Prata premium','logo-principal-premium','#fff'],['Para fundo escuro','logo-principal-para-fundo-escuro',G],['Preto','logo-principal-preto',CHK],['Grafite','logo-principal-grafite',CHK],['Prata chapado','logo-principal-prata',CHK],['Dourado','logo-principal-dourado',CHK],['Branco','logo-principal-branco','#9A9994']];
const horiz=[['Horizontal prata','logo-horizontal-premium','#fff'],['Horizontal para fundo escuro','logo-horizontal-para-fundo-escuro',G],['Horizontal preto','logo-horizontal-preto',CHK],['Horizontal branco','logo-horizontal-branco','#9A9994']];
const reforc=[['Vertical preto','logo-principal-reforcado-preto',CHK],['Vertical grafite','logo-principal-reforcado-grafite',CHK],['Vertical dourado','logo-principal-reforcado-dourado',CHK],['Vertical branco','logo-principal-reforcado-branco','#9A9994'],['Horizontal preto','logo-horizontal-reforcado-preto',CHK],['Horizontal para fundo escuro','logo-horizontal-reforcado-para-fundo-escuro','#232325']];
const assin=[['Assinatura preta','assinatura-preto',CHK],['Assinatura grafite','assinatura-grafite',CHK],['Assinatura dourada','assinatura-dourado',CHK],['Assinatura branca','assinatura-branco','#9A9994']];
const fundos=[['Branco no dourado','fundo-branco-no-dourado'],['Grafite no dourado','fundo-grafite-no-dourado'],['Dourado no grafite','fundo-dourado-no-grafite'],['Prata no osso','fundo-premium-no-osso'],['Prata na névoa','fundo-premium-na-nevoa'],['Prata e ouro no grafite','fundo-branco-e-ouro-no-grafite'],['Branco no preto','fundo-branco-no-preto'],['Grafite no osso','fundo-grafite-no-osso'],['Dourado no osso','fundo-dourado-no-osso'],['Preto no branco','fundo-preto-no-branco']];
const mono=[['Monograma prata','monograma-premium','#fff'],['Monograma para fundo escuro','monograma-para-fundo-escuro',G],['Monograma preto','monograma-preto',CHK],['Monograma grafite','monograma-grafite',CHK],['Monograma branco','monograma-branco','#9A9994'],['Simplificado preto','monograma-simples-preto',CHK],['Simplificado branco','monograma-simples-branco','#9A9994']];
const fotos=[['Logo sobre foto 4:5','logo-sobre-foto-4x5.jpg','Feed e destaque'],['Logo sobre foto 9:16','logo-sobre-foto-9x16.jpg','Stories e capa de Reels'],['Avatar com foto','avatar-foto.png','Foto de perfil com filete dourado'],['Avatar com selo','avatar-foto-selo.png','Foto dentro do selo da marca']];
const padroes=[['Cílio · escuro','padrao-cilio-escuro'],['Cílio · claro','padrao-cilio-claro'],['Cílio · dourado','padrao-cilio-dourado'],['Monograma · escuro','padrao-monograma-escuro'],['Monograma · claro','padrao-monograma-claro']];
const apl=[['Logo redonda dourada','logo-redonda-dourada'],['Logo redonda grafite','logo-redonda-grafite'],['Logo redonda osso','logo-redonda-osso'],['Avatar grafite','avatar-grafite'],['Avatar osso','avatar-osso'],['Avatar névoa','avatar-nevoa'],['Selo grafite','selo-grafite'],['Selo prata e ouro','selo-dourado-no-grafite'],['Selo no osso','selo-premium-no-osso'],['Selo branco','selo-branco'],['Ícone grafite','icone-grafite'],['Ícone claro','icone-claro'],['Ícone dourado','icone-dourado'],['Favicon','favicon']];
const cores=[['Grafite','#232325','Fundo principal, cartões, placa'],['Grafite médio','#3A3A3D','Textos e assinatura'],['Prata escura','#8C8C91','Rótulos e filetes'],['Prata','#C2C2C6','Brilho do metal'],['Névoa','#ECEBE8','Fundo de apoio'],['Osso','#F7F6F3','Papel e fundo claro'],['Dourado','#C6A867','Só nas estrelas e detalhes']];
const papel=[['Cartão de visita','visita','90 × 50 mm','Papel couché 300 g, laminação fosca. Se possível, hot stamping prata no monograma.'],['Cartão fidelidade','fidelidade','90 × 50 mm','Verso sem laminação, para carimbar ou escrever.'],['Cartão de cuidados','cuidados','100 × 150 mm','Entregue após cada aplicação.'],['Cartão de agradecimento','agradecimento','100 × 70 mm','Vai junto com a primeira aplicação.'],['Tag','tag','50 × 90 mm','Com furo para o fitilho. A faca (linha de corte) está na última página do PDF.'],['Adesivo lacre','lacre','Ø 50 mm','Para fechar sacolinhas e embalagens. A faca está na última página do PDF.']];
const html=`<title>Nathalia Matos Lash Design</title>
<link rel="artifact-thumbnail" href="thumb.jpg">
<meta property="og:image" content="thumb.jpg">
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&family=Jost:wght@300;400;500&family=Mrs+Saint+Delafield&display=swap">
<style>
/* Manual editorial claro: coluna central, quadros de arquivo em grade, filetes finos */
:root{--bg:#F7F6F3;--paper:#FFFFFF;--ink:#232325;--soft:#5C5B5F;--mute:#8C8C91;--line:#DEDCD7;--gold:#B39250;--goldL:#C6A867;
--display:'Cormorant Garamond',Georgia,serif;--body:'Jost','Helvetica Neue',Arial,sans-serif;--sig:'Mrs Saint Delafield','Snell Roundhand',cursive;color-scheme:light}
*{box-sizing:border-box}
body{background:var(--bg);color:var(--ink);font:300 16px/1.6 var(--body);-webkit-font-smoothing:antialiased}
.wrap{max-width:1180px;margin:0 auto;padding-left:max(16px,env(safe-area-inset-left,0px));padding-right:max(16px,env(safe-area-inset-right,0px))}
.lbl{font:400 12px/1.4 var(--body);letter-spacing:.32em;text-transform:uppercase;color:var(--mute)}
nav.top{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:var(--bg);border-bottom:1px solid var(--line);transform:translateZ(0)}
body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:10;background:var(--bg)}
nav.top .wrap{display:flex;align-items:center;gap:20px;padding-block:12px}
nav.top img{height:28px}
nav.top .links{display:flex;gap:18px;overflow-x:auto;scrollbar-width:none;flex:1;min-width:0}
nav.top .links a{font:400 11px var(--body);letter-spacing:.22em;text-transform:uppercase;color:var(--soft);text-decoration:none;white-space:nowrap}
nav.top .links a:hover{color:var(--ink)}
.hero{padding-block:72px 56px;text-align:center}
.hero img.lg{width:min(520px,82%)}
.hero h1{font:400 clamp(34px,5vw,56px)/1.05 var(--display);margin:36px 0 10px;text-wrap:balance}
.hero p{max-width:60ch;margin:0 auto;color:var(--soft)}
.cta{display:inline-flex;align-items:center;gap:10px;margin-top:28px;background:var(--ink);color:#F7F6F3;border:0;padding:15px 26px;font:400 12px var(--body);letter-spacing:.26em;text-transform:uppercase;cursor:pointer}
.cta:hover{background:#000}.cta:focus-visible,.dl:focus-visible,.sw:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
.status{min-height:1.4em;font-size:13px;color:var(--soft);margin-top:12px}
section{padding-block:64px;border-top:1px solid var(--line)}
.sh{display:grid;grid-template-columns:72px 1fr;column-gap:16px;margin-bottom:32px}
.sh .num{font:400 15px var(--display);color:var(--gold);padding-top:10px}
.sh h2{font:400 clamp(30px,3.6vw,42px)/1.1 var(--display);margin:0}
.sh .lead{grid-column:2;max-width:62ch;color:var(--soft);margin:10px 0 0}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(250px,1fr));gap:18px}
.grid.big{grid-template-columns:repeat(auto-fill,minmax(260px,1fr))}
.tile{margin:0;background:var(--paper);border:1px solid var(--line);display:flex;flex-direction:column}
.tile .pv{aspect-ratio:4/3;display:flex;align-items:center;justify-content:center;max-width:100%}
.tile .pv img{max-width:100%;max-height:100%;object-fit:contain}
.tile figcaption{display:flex;justify-content:space-between;align-items:center;gap:8px;padding:10px 12px;font-size:13px;border-top:1px solid var(--line);flex-wrap:wrap}
.btns{display:flex;gap:6px}
.dl{background:none;border:1px solid var(--line);padding:6px 9px;font:400 11px var(--body);letter-spacing:.12em;color:var(--ink);cursor:pointer}
.dl:hover{border-color:var(--ink)}
.dl.busy{opacity:.5}
.compare{display:grid;grid-template-columns:1fr 1fr;gap:18px}
.compare figure{margin:0;background:var(--paper);border:1px solid var(--line)}
.compare img{display:block;width:100%;aspect-ratio:1;object-fit:contain;background:#fff}
.compare figcaption{padding:12px 14px;font-size:13px;color:var(--soft)}
.compare figcaption b{font-weight:500;color:var(--ink);display:block;letter-spacing:.2em;text-transform:uppercase;font-size:11px;margin-bottom:4px}
ul.changes{list-style:none;padding:0;margin:28px 0 0;display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px 28px}
ul.changes li{border-top:1px solid var(--line);padding-top:12px;font-size:15px}
ul.changes b{font-weight:500;display:block}
.swatches{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:14px}
.sw{border:1px solid var(--line);background:var(--paper);text-align:left;padding:0;cursor:pointer;font:inherit;color:inherit}
.sw i{display:block;aspect-ratio:3/2}
.sw span{display:block;padding:10px 12px;font-size:13px;line-height:1.5}
.sw b{font-weight:500;display:block}.sw code{font:400 12px var(--body);letter-spacing:.12em;color:var(--mute)}
.types{display:grid;gap:18px}
.type{background:var(--paper);border:1px solid var(--line);padding:26px 28px;display:grid;grid-template-columns:1fr 1.4fr;gap:20px;align-items:center}
.type .spec{font-size:14px;color:var(--soft)}.type .spec b{display:block;font-weight:500;color:var(--ink);font-size:15px}
.rules{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:18px}
.card{background:var(--paper);border:1px solid var(--line);padding:22px}
.card h3{font:400 24px var(--display);margin:0 0 10px}
.donts{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:14px}
.dont{margin:0;background:var(--paper);border:1px solid var(--line)}
.dont div{aspect-ratio:4/3;display:flex;align-items:center;justify-content:center;overflow:hidden;padding:12%;position:relative}
.dont div::after{content:"";position:absolute;inset:auto 0 0 auto;width:26px;height:26px;margin:8px;border-radius:50%;background:#B5483E url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 10 10'%3E%3Cpath d='M3 3l4 4M7 3l-4 4' stroke='white' stroke-width='1.2'/%3E%3C/svg%3E") center/14px no-repeat}
.dont figcaption{padding:9px 12px;font-size:13px;color:var(--soft);border-top:1px solid var(--line)}
.clear{position:relative;background:var(--paper);border:1px solid var(--line);padding:34px;display:flex;justify-content:center}
.clear .box{position:relative;outline:1px dashed var(--goldL);outline-offset:0;padding:9%;width:min(520px,100%)}
.clear .box img{display:block;width:100%;outline:1px solid var(--line)}
.clear .tag{position:absolute;top:6px;left:8px;font-size:11px;color:var(--gold);letter-spacing:.14em}
.paper{display:grid;gap:22px}
.pp{background:var(--paper);border:1px solid var(--line);display:grid;grid-template-columns:1.6fr 1fr;align-items:center}
.pp .imgs{display:flex;gap:12px;padding:22px;background:#ECEBE8;align-items:center;justify-content:center;flex-wrap:wrap}
.pp .imgs img{width:calc(50% - 6px);box-shadow:0 1px 2px rgba(0,0,0,.15),0 10px 24px rgba(0,0,0,.12)}
.pp .info{padding:22px 26px;display:flex;flex-direction:column;gap:10px}
.pp h3{font:400 28px var(--display);margin:0}
.pp p{margin:0;font-size:14px;color:var(--soft)}
.feed{display:grid;grid-template-columns:repeat(3,1fr);gap:4px;max-width:720px;margin:0 auto}
.feed button{padding:0;border:0;background:none;cursor:pointer;display:block}
.feed img{display:block;width:100%;aspect-ratio:4/5;object-fit:cover}
.vids{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:18px;align-items:start}
.vid{margin:0;background:var(--paper);border:1px solid var(--line)}
.vid video{display:block;width:100%;background:#ECEBE8}
.vid figcaption{padding:12px 14px;display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap}
.vid figcaption b{font-weight:500;display:block;font-size:14px}.vid figcaption small{font-size:12px;color:var(--mute)}
.rl{display:grid;grid-template-columns:minmax(0,300px) 1fr;gap:28px;align-items:start}
.steps{list-style:none;counter-reset:s;padding:0;margin:0;display:grid;gap:14px}
.steps li{counter-increment:s;display:grid;grid-template-columns:44px 1fr;border-top:1px solid var(--line);padding-top:12px;font-size:15px}
.steps li::before{content:counter(s,decimal-leading-zero);font:400 18px var(--display);color:var(--gold)}
.steps b{font-weight:500}.steps small{display:block;color:var(--mute);font-size:12px;letter-spacing:.08em}
.pieces{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px;margin-top:26px}
.piece{background:var(--paper);border:1px solid var(--line);padding:14px;display:flex;flex-direction:column;gap:8px;font-size:13px;color:var(--soft)}
.piece b{color:var(--ink);font-weight:500;font-size:14px}.piece img{background:#4a4a4e;padding:10px;max-height:120px;object-fit:contain}
@media (max-width:640px){.rl{grid-template-columns:1fr}}
.car{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:10px}
.cs{margin:0;position:relative;background:var(--paper);border:1px solid var(--line);display:flex;flex-direction:column}
.cs img,.cs video{display:block;width:100%;aspect-ratio:4/5;object-fit:cover}
.cs .dl{border:0;border-top:1px solid var(--line);padding:8px}
.cn{position:absolute;top:6px;left:6px;background:rgba(35,35,37,.75);color:#F7F6F3;font:400 11px var(--body);padding:3px 7px;z-index:2}
.ghostb{background:transparent;color:var(--ink);border:1px solid var(--ink)}.ghostb:hover{background:transparent}
.gst{min-height:1.3em;font-size:13px;color:var(--soft);margin-top:10px}
.icons{display:grid;grid-template-columns:repeat(auto-fill,minmax(220px,1fr));gap:18px}
.pvl{display:grid;grid-template-columns:minmax(0,1.3fr) 1fr;gap:22px;align-items:center;background:var(--paper);border:1px solid var(--line);padding:16px}
.pvl img{width:100%;display:block}
@media (max-width:640px){.pvl{grid-template-columns:1fr}}
.ct{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}
.cp{margin:0;background:var(--paper);border:1px solid var(--line);display:flex;flex-direction:column;min-width:0}
.cp img{display:block;width:100%;aspect-ratio:4/5;object-fit:cover}
.cp figcaption{padding:10px 12px;display:flex;flex-direction:column;gap:8px;font-size:13px}
.cpm{display:flex;justify-content:space-between;gap:8px}.cpd{font-weight:500;font-variant-numeric:tabular-nums}.cpc{color:var(--mute);letter-spacing:.12em;text-transform:uppercase;font-size:11px}
.cp details summary{cursor:pointer;font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:var(--soft)}
.cp textarea{width:100%;box-sizing:border-box;margin-top:8px;font:300 13px/1.5 var(--body);border:1px solid var(--line);padding:8px;resize:vertical;background:var(--bg);color:var(--ink)}
.fontes{margin-top:20px;font-size:14px}.fontes summary{cursor:pointer;color:var(--soft)}.fontes li{margin:6px 0}.fontes a{color:var(--ink)}
.st{display:grid;grid-template-columns:repeat(auto-fill,minmax(140px,1fr));gap:12px}
.st img{display:block;width:100%;object-fit:cover}.stp{margin:0;font-size:12px;line-height:1.5;color:var(--soft)}
.capas{display:grid;grid-template-columns:repeat(auto-fill,minmax(110px,1fr));gap:14px}.capas figure{margin:0;text-align:center;display:flex;flex-direction:column;gap:8px;align-items:center;font-size:13px}.capas img{width:100%;max-width:120px;border-radius:50%;box-shadow:0 2px 8px rgba(0,0,0,.12)}
.dicas{margin-top:40px;background:var(--paper);border:1px solid var(--line);padding:22px}
img[data-g]{cursor:zoom-in}
.hero{padding-block:34px 10px}.hero img.lg{width:min(300px,62%)}
.hsub{font:400 12px/1.5 var(--body)!important;letter-spacing:.3em;text-transform:uppercase;color:var(--mute)!important;margin-top:18px!important}
.hub{padding-block:10px 40px;display:flex;flex-direction:column;align-items:center}.hub>.hg{align-self:stretch;max-width:760px;margin-inline:auto;width:100%}.hgrid{width:100%}.hg{margin:26px 0 12px}
.hgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px;max-width:760px}

.hb{display:flex;flex-direction:column;gap:4px;text-decoration:none;color:var(--ink);background:var(--paper);border:1px solid var(--line);padding:8px 8px 12px;min-width:0}
.hb:hover{border-color:var(--ink)}.hb:focus-visible{outline:2px solid var(--gold);outline-offset:2px}
.ht{display:block;aspect-ratio:4/5;overflow:hidden;background:#ECEBE8;margin-bottom:6px}
.hgrid.sm .ht{aspect-ratio:1}
.ht img{width:100%;height:100%;object-fit:cover;display:block}
.hb b{font:500 13px/1.25 var(--body)}.hb small{font-size:11px;line-height:1.3;color:var(--mute)}
@media (min-width:700px){.hgrid{gap:14px}.hb b{font-size:15px}.hb small{font-size:12px}}
.sw4{display:grid!important;grid-template-columns:1fr 1fr}.sw4 i{display:block}
.ht em{display:flex;height:100%;align-items:center;justify-content:center;font:400 46px var(--display);font-style:normal;background:#232325;color:#ECEBE8}
.hall{text-align:center;margin-top:28px}
.cal{max-width:760px;margin:10px auto 0;padding-block:10px 20px}
.calh{display:flex;justify-content:space-between;align-items:flex-end;margin-bottom:14px}.calt{font:400 34px/1.1 var(--display);margin:6px 0 0}
.caln{display:flex;gap:6px}.caln .dl{font-size:20px;padding:6px 14px}
.calw,.calg{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:4px}
.calw span{text-align:center;font:500 11px var(--body);color:var(--mute);letter-spacing:.14em;padding-bottom:6px}
.cd{position:relative;aspect-ratio:4/5;border:1px solid var(--line);background:var(--paper);padding:0;cursor:pointer;overflow:hidden;font:inherit;color:inherit;min-width:0}
.cd img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;opacity:.9}
.cd b{position:absolute;left:4px;top:3px;font:500 12px var(--body);background:rgba(247,246,243,.9);padding:1px 5px;color:var(--ink);z-index:2}
.cd .dots{position:absolute;right:4px;bottom:4px;display:flex;gap:2px;z-index:2}.cd .dots i,.leg i{width:7px;height:7px;border-radius:50%;display:inline-block}
.d1{background:#232325}.d2{background:#A9A9AE}.d3{background:#C6A867}
.cd.off{background:transparent;border-color:transparent;cursor:default}.cd.sel{outline:2px solid var(--gold);outline-offset:1px}
.cd.today b{background:var(--ink);color:#fff}
.leg{display:flex;gap:16px;justify-content:center;font-size:12px;color:var(--soft);margin:12px 0 4px}.leg span{display:flex;gap:6px;align-items:center}
.gtip{text-align:center;font-size:12px;color:var(--soft);margin:4px 0 0}.gtip b{font-weight:500;color:var(--ink)}
.diah .gday{font-size:10px;padding:7px 9px}
.dia{margin-top:14px;background:var(--paper);border:1px solid var(--line);padding:16px}
.diah{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:12px}.diah h3{font:400 26px var(--display);margin:0}
.dg{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.di{display:flex;flex-direction:column;gap:6px;min-width:0}.di .lbl{font-size:10px}
.di img,.di video{width:100%;aspect-ratio:4/5;object-fit:cover;display:block;background:#ECEBE8;cursor:zoom-in}
.di video{cursor:default}
.di details summary{cursor:pointer;font-size:11px;letter-spacing:.12em;text-transform:uppercase;color:var(--soft)}
.di textarea{width:100%;box-sizing:border-box;font:300 12px/1.45 var(--body);border:1px solid var(--line);padding:6px;resize:vertical;background:var(--bg);color:var(--ink)}
.di .dl{font-size:10px;padding:6px}.di p{margin:0;font-size:11px;line-height:1.4;color:var(--soft)}
.di a{font-size:11px;color:var(--soft)}
@media (min-width:700px){.cd b{font-size:14px}.dg{gap:16px}.di .lbl{font-size:11px}}
#tst{position:fixed;left:50%;bottom:calc(24px + env(safe-area-inset-bottom,0px));transform:translateX(-50%) translateY(20px);opacity:0;transition:.3s;background:#232325;color:#F7F6F3;padding:13px 20px;font:400 14px/1.4 var(--body);z-index:60;max-width:calc(100% - 32px);text-align:center;pointer-events:none}#tst.on{opacity:1;transform:translateX(-50%) translateY(0)}
.lbh{color:#BDBDC1;font-size:13px;margin:0;text-align:center}.lbh b{color:#fff;font-weight:500}
.tip{max-width:720px;margin:20px auto 0;font-size:14px;color:var(--soft);text-align:center}
.lb{position:fixed;inset:0;background:rgba(20,20,22,.97);z-index:20;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:16px;padding:calc(env(safe-area-inset-top,0px) + 16px) max(16px,env(safe-area-inset-right,0px)) calc(env(safe-area-inset-bottom,0px) + 16px) max(16px,env(safe-area-inset-left,0px))}
.lb[hidden]{display:none}
.lb img{max-height:78vh;max-width:100%}
.lb .row{display:flex;gap:10px}
.lb button{background:#F7F6F3;color:#232325;border:0;padding:12px 20px;font:400 12px var(--body);letter-spacing:.2em;text-transform:uppercase;cursor:pointer}
.lb button.ghost{background:transparent;color:#F7F6F3;border:1px solid #6b6b70}
footer{padding-block:48px 64px;text-align:center;border-top:1px solid var(--line);color:var(--mute);font-size:13px}
@media (max-width:640px){.sh{grid-template-columns:1fr}.sh .lead{grid-column:1}.sh .num{padding:0}.compare,.type,.pp{grid-template-columns:1fr}.grid,.grid.big{grid-template-columns:1fr 1fr}.tile figcaption{flex-direction:column;align-items:flex-start}}
@media (prefers-reduced-motion:reduce){*{scroll-behavior:auto!important}}
</style>
<nav class="top"><div class="wrap"><img src="dl/${P}monograma-premium.svg" alt="NM"><div class="links"><a href="#antes">O que mudou</a><a href="#logo">Logo</a><a href="#fundos">Fundos</a><a href="#monograma">Monograma</a><a href="#aplicacoes">Aplicações</a><a href="#cores">Cores</a><a href="#tipografia">Tipografia</a><a href="#regras">Regras</a><a href="#papelaria">Papelaria</a><a href="#feed">Feed</a><a href="#animadas">Animadas</a><a href="#reels">Antes e depois</a><a href="#carrossel">Carrossel</a><a href="#reels-som">Reels com som</a><a href="#conteudo">33 posts</a><a href="#natal">Natal em prata</a><a href="#anonovo">Ano Novo</a><a href="#estilos">Estilos</a></div></div></nav>
<main class="wrap">
<div class="hero"><img class="lg" src="dl/${P}logo-principal-premium.svg" alt="Nathalia Matos Lash Design">
<p class="hsub">Manual da marca · tudo pronto para usar e postar</p></div>
<section id="calendario" class="cal"><div class="calh"><div><p class="lbl" style="margin:0">Calendário de postagens</p><h2 class="calt" id="calm">Dezembro 2026</h2></div><div class="caln"><button class="dl" id="calp" aria-label="Mês anterior">‹</button><button class="dl" id="caln" aria-label="Próximo mês">›</button></div></div>
<div class="calw">${['D','S','T','Q','Q','S','S'].map(d=>`<span>${d}</span>`).join('')}</div><div class="calg" id="calg"></div>
<div class="leg"><span><i class="d1"></i>Feed</span><span><i class="d2"></i>Stories</span><span><i class="d3"></i>Extra</span></div><p class="gtip">No iPhone: toque em ↓ e escolha <b>Salvar imagem</b> ou <b>Salvar vídeo</b> para ir direto para a galeria.</p>
<div class="dia" id="dia"></div></section>
<div class="hub"><p class="lbl hg">Para postar</p><div class="hgrid">${[
['natal','Natal em prata','6 posts, 10 stories e capas',`dl/${P}natal-agenda-de-natal.jpg`],
['anonovo','Ano Novo','8 posts e 4 stories',`dl/${P}anonovo-brinde.jpg`],
['conteudo','33 posts','Calendário até 31/12',`dl/${P}conteudo-02.jpg`],
['estilos','Estilos de post','14 formatos',`dl/${P}estilo-lembretes.jpg`],
['carrossel','Carrossel','20 slides',`dl/${P}carrossel-01-capa.jpg`],
['reels-som','Reels com som','Acelera e Manifesto',`img/poster-reels-acelera-retrato.jpg`]].map(([id,t,d,src])=>`<a class="hb" href="#${id}"><span class="ht"><img src="${src}" alt=""></span><b>${t}</b><small>${d}</small></a>`).join('')}</div>
<p class="lbl hg">Marca</p><div class="hgrid sm">${[
['logo','Logo',`dl/${P}logo-principal-para-fundo-escuro.svg`,'#232325'],
['fundos','Fundos e fotos',`dl/${P}logo-sobre-foto-4x5.jpg`,''],
['monograma','Monograma',`dl/${P}monograma-premium.svg`,'#F7F6F3'],
['aplicacoes','Aplicações',`dl/${P}avatar-foto-selo.png`,'#ECEBE8'],
['papelaria','Papelaria',`dl/${P}cartao-visita-frente.jpg`,''],
['cores','Cores','','sw'],
['animadas','Logo em movimento',`img/p-${P}movimento-cilios-escuro.jpg`,''],

['feed','Feed da marca',`dl/${P}post-04.jpg`,''],['reels','Antes e depois',`img/poster-reels-modelo.jpg`,'']].map(([id,t,src,bg])=>`<a class="hb" href="#${id}"><span class="ht ${bg==='sw'?'sw4':''}" style="${bg&&bg!=='sw'&&bg!=='aa'?'background:'+bg+';padding:14%':''}">${bg==='sw'?'<i style="background:#232325"></i><i style="background:linear-gradient(110deg,#8E8E93,#E4E4E7 50%,#8E8E93)"></i><i style="background:#C6A867"></i><i style="background:#ECEBE8"></i>':bg==='aa'?'<em>Aa</em>':`<img src="${src}" alt="" style="${bg?'object-fit:contain':''}">`}</span><b>${t}</b></a>`).join('')}</div>
<div class="hall"><button class="cta ghostb" id="all">↓ Baixar tudo (.zip)</button><div class="status" id="st" role="status"></div></div></div>
${sec('antes','01','O que mudou','Juntei o melhor das três versões e redesenhei tudo em vetor, para ficar nítido do favicon à fachada.',`
<div class="compare"><figure><img src="img/antes.jpg" alt="Logo anterior"><figcaption><b>Antes</b>Imagem com efeito 3D, só funciona em fundo branco e perde qualidade ao ampliar.</figcaption></figure>
<figure><img src="dl/${P}fundo-premium-no-osso.svg" alt="Logo novo"><figcaption><b>Depois</b>Vetor limpo, versões chapadas para bordado, carimbo e gravação, e versões para fundo escuro.</figcaption></figure></div>
<ul class="changes"><li><b>Um só traço</b>A perna do N vira a primeira perna do M, deixando o monograma mais leve.</li><li><b>Cílio desenhado em vetor</b>Fio a fio, mais denso na raiz e com o canto externo alongado, como um olho gatinho.</li><li><b>Estrelas douradas</b>Da versão 3: duas sob o traço e uma de fecho. São o único ponto de cor.</li><li><b>Filetes da versão 1</b>Só ao lado de LASH DESIGN, deixando o nome respirar.</li></ul>`)}
${sec('logo','02','Logo','Use a versão vertical sempre que houver espaço. A horizontal é para faixas estreitas, como topo de site e rodapé de e-mail. A assinatura é para quando o monograma já aparece por perto.',`
<p class="lbl">Vertical</p><div class="grid">${versoes.map(([a,b,c])=>tile(a,b,c,{dark:c===G})).join('')}</div>
<p class="lbl" style="margin-top:36px">Horizontal</p><div class="grid big">${horiz.map(([a,b,c])=>tile(a,b,c,{pad:'8%'})).join('')}</div>
<p class="lbl" style="margin-top:36px">Assinatura</p><div class="grid big">${assin.map(([a,b,c])=>tile(a,b,c,{pad:'10%'})).join('')}</div><p class="lbl" style="margin-top:36px">Traço reforçado · para tamanhos pequenos</p><p style="font-size:14px;color:var(--soft);margin:0 0 14px;max-width:62ch">O nome em cursiva é fininho e some quando o logo fica com menos de 200 px de largura. Nesses casos (menu de site, assinatura de e-mail, etiqueta pequena) use estas versões, com o traço mais grosso.</p><div class="grid">${reforc.map(([a,b,c])=>tile(a,b,c,{pad:'10%'})).join('')}</div>`)}
${sec('fundos','03','Sobre fundos','Artes prontas em 2400 × 1800 px, para apresentação, stories e e-mail.',`<div class="grid big">${fundos.map(([a,b])=>tile(a,b,'#fff',{pad:'0'})).join('')}</div><p class="lbl" style="margin-top:36px">Sobre foto · o logo fica sempre embaixo, nunca sobre o rosto</p><div class="grid">${fotos.map(([a,f,d])=>`<figure class="tile"><div class="pv" style="background:#3a3a3d;padding:6%"><img src="dl/${P}${f}" alt="${esc(a)}"></div><figcaption><span>${esc(a)}<br><small style="color:var(--mute)">${d}</small></span><span class="btns"><button class="dl" data-f="${P}${f}">↓ ${f.split('.').pop().toUpperCase()}</button></span></figcaption></figure>`).join('')}</div>`)}
${sec('monograma','04','Monograma','NM com o cílio é o símbolo da marca. O simplificado, sem cílio, é para tamanhos muito pequenos, bordado e carimbo.',`<div class="grid">${mono.map(([a,b,c])=>tile(a,b,c)).join('')}</div>`)}
${sec('aplicacoes','05','Aplicações','Foto de perfil, selo para embalagens e fachada, ícones para destaques do Instagram e favicon do site.',`<div class="grid">${apl.map(([a,b])=>tile(a,b,'#fff',{pad:'8%'})).join('')}</div><p class="lbl" style="margin-top:36px">Padrão da marca · 2400 × 2400</p><p style="font-size:14px;color:var(--soft);margin:0 0 14px;max-width:62ch">Para papel de seda, sacolinha, caixa de cílios, fundo de stories e destaque. O SVG pode ser ampliado para qualquer tamanho de impressão.</p><div class="grid">${padroes.map(([a,b])=>tile(a,b,'#fff',{pad:'0'})).join('')}</div><p class="lbl" style="margin-top:36px">Ícones para site e celular · só o símbolo</p><div class="icons">
<figure class="tile"><div class="pv" style="background:#fff;gap:22px;padding:8%"><img src="dl/${P}favicon-32.png" alt="" style="width:32px;height:32px"><img src="dl/${P}favicon-32.png" alt="Favicon ampliado" style="width:128px;height:128px;image-rendering:pixelated"></div><figcaption><span>Favicon 32 px<br><small style="color:var(--mute)">Aba do navegador · tamanho real e ampliado</small></span><span class="btns"><button class="dl" data-f="${P}favicon-32.png">↓ PNG</button></span></figcaption></figure>
<figure class="tile"><div class="pv" style="background:#fff;padding:8%"><img src="dl/${P}apple-touch-icon-180.png" alt="" style="width:120px;border-radius:26px"></div><figcaption><span>Ícone 180 px<br><small style="color:var(--mute)">iPhone (apple-touch-icon)</small></span><span class="btns"><button class="dl" data-f="${P}apple-touch-icon-180.png">↓ PNG</button></span></figcaption></figure>
<figure class="tile"><div class="pv" style="background:#fff;padding:8%"><img src="dl/${P}icone-512.png" alt="" style="width:150px;border-radius:30px"></div><figcaption><span>Ícone 512 px<br><small style="color:var(--mute)">Android e redes</small></span><span class="btns"><button class="dl" data-f="${P}icone-512.png">↓ PNG</button></span></figcaption></figure></div>
<p class="lbl" style="margin-top:36px">Prévia de link · 1200 × 630</p><div class="pvl"><img src="dl/${P}previa-link-1200x630.jpg" alt="Prévia de link"><div><p style="margin:0 0 10px;font-size:15px">Imagem que aparece quando o link é enviado no WhatsApp, Instagram ou Facebook: a foto da Nathalia de um lado e uma logo só do outro.</p><p style="margin:0 0 14px;font-size:14px;color:var(--soft)">Quando ela tiver site ou página de link na bio, essa imagem entra nas tags do site (og:image) junto com os ícones acima.</p><button class="dl" data-f="${P}previa-link-1200x630.jpg">↓ JPG</button></div></div>`)}
${sec('cores','06','Cores','Grafite e prata são a base. O dourado entra pouco, só nas estrelas e em detalhes. Toque numa cor para copiar o código.',`<div class="swatches">${cores.map(([n,h,u])=>`<button class="sw" data-hex="${h}"><i style="background:${n==='Prata'?'linear-gradient(110deg,#8E8E93,#E4E4E7 50%,#8E8E93)':h}"></i><span><b>${n}</b><code>${h}</code><br>${u}</span></button>`).join('')}</div>`)}
${sec('tipografia','07','Tipografia','As três fontes são gratuitas no Google Fonts e funcionam no Canva.',`<div class="types">
<div class="type"><div style="font:500 64px/1 var(--display)">Aa Bb Cc</div><div class="spec"><b>Cormorant Garamond</b>Títulos, frases e números. Peso 400 ou 500, itálico para destaque.</div></div>
<div class="type"><div style="font:400 64px/1.1 var(--sig)">Nathalia Matos</div><div class="spec"><b>Mrs Saint Delafield</b>Só para o nome. Nunca em frases ou textos longos.</div></div>
<div class="type"><div><div style="font:300 22px/1.5 var(--body)">Extensão de cílios, volume brasileiro e lash lifting.</div><div class="lbl" style="color:var(--ink);margin-top:8px;font-size:14px">Lash design</div></div><div class="spec"><b>Jost</b>Textos em Light 300. Rótulos em caixa alta com letras bem espaçadas.</div></div></div>`)}
${sec('regras','08','Regras de uso','',`<div class="rules"><div class="clear"><div class="box"><span class="tag">X</span><img src="dl/${P}monograma-preto.svg" alt="Área de proteção"></div></div>
<div class="card"><h3>Respiro e tamanho mínimo</h3><p>Deixe em volta do logo um espaço livre igual à altura da perna do N dividida por quatro, marcado em X.</p><p>Tamanho mínimo: logo vertical com 3 cm de largura no impresso e 180 px na tela. Abaixo disso, use o monograma simplificado.</p></div></div>
<p class="lbl" style="margin-top:36px">Evite</p><div class="donts">
<figure class="dont"><div style="background:#fff"><img src="dl/${P}logo-principal-premium.svg" style="transform:scaleX(1.45)" alt=""></div><figcaption>Esticar ou achatar</figcaption></figure>
<figure class="dont"><div style="background:#fff"><img src="dl/${P}logo-principal-premium.svg" style="transform:rotate(-14deg)" alt=""></div><figcaption>Girar</figcaption></figure>
<figure class="dont"><div style="background:#C88FA0"><img src="dl/${P}logo-principal-premium.svg" alt=""></div><figcaption>Fundos coloridos que brigam com o prata</figcaption></figure>
<figure class="dont"><div style="background:#232325"><img src="dl/${P}logo-principal-preto.svg" alt=""></div><figcaption>Versão escura em fundo escuro</figcaption></figure>
<figure class="dont"><div style="background:#fff"><img src="dl/${P}logo-principal-premium.svg" style="filter:drop-shadow(6px 8px 4px rgba(0,0,0,.5))" alt=""></div><figcaption>Sombras e efeitos</figcaption></figure></div>`)}
${sec('papelaria','09','Papelaria','Os PDFs já têm 3 mm de sangria em volta, é só mandar para a gráfica. Já estão com o WhatsApp (21) 98802-3290 e o Instagram @lash_matos.',`<div class="paper">${papel.map(([t,k,s,d])=>`<div class="pp"><div class="imgs"><img src="dl/${P}cartao-${k}-frente.jpg" alt="${t} frente"><img src="dl/${P}cartao-${k}-verso.jpg" alt="${t} verso"></div><div class="info"><span class="lbl">${s} · frente e verso</span><h3>${t}</h3><p>${d}</p><div class="btns"><button class="dl" data-f="${P}cartao-${k}-grafica.pdf">↓ PDF gráfica</button><button class="dl" data-f="${P}cartao-${k}-frente.jpg">↓ Frente</button><button class="dl" data-f="${P}cartao-${k}-verso.jpg">↓ Verso</button></div></div></div>`).join('')}</div>`)}
${sec('feed','10','Feed de apresentação','12 artes em 1080 × 1350 px. Toque numa arte para ver grande e salvar.',`<div class="feed">${feed.map((f,i)=>`<button data-i="${i}" aria-label="Arte ${i+1}"><img src="dl/${f}" alt="Arte ${i+1}"></button>`).join('')}</div>
<p class="tip">No Instagram a última arte postada aparece primeiro. Para o perfil ficar igual a esta grade, poste de trás para frente: da 12 até a 1.</p>
<div style="text-align:center;display:flex;gap:12px;justify-content:center;flex-wrap:wrap"><button class="cta gal" data-set="feed">Salvar todas na galeria</button><button class="cta ghostb" id="feedall">↓ .zip (computador)</button></div><div class="gst" style="text-align:center"></div>`)}
${sec('animadas','11','Artes animadas','Vídeos MP4 prontos para Reels, Stories e feed. Sem música, para você escolher o áudio direto no Instagram.',`<div class="vids">${anim.map(([f,t,d])=>`<figure class="vid"><video src="dl/${P}${f}.mp4" poster="img/poster-${f}.jpg" muted loop playsinline autoplay preload="metadata"></video><figcaption><span><b>${t}</b><small>${d}</small></span><button class="dl" data-f="${P}${f}.mp4">↓ MP4</button></figcaption></figure>`).join('')}</div>
<p class="lbl" style="margin:44px 0 14px">Logo em movimento · 9:16 · sem som</p><div class="vids">${mov.map(([f,t,d])=>`<figure class="vid"><video src="dl/${P}${f}.mp4" poster="img/p-${P}${f}.jpg" muted loop playsinline autoplay preload="metadata"></video><figcaption><span><b>${t}</b><small>${d}</small></span><button class="dl" data-f="${P}${f}.mp4">↓ MP4</button></figcaption></figure>`).join('')}</div>
<div style="text-align:center;margin-top:22px"><button class="cta gal" data-set="mov">Salvar todos na galeria</button><div class="gst"></div></div>
<p class="tip">Dica: poste a abertura do logo como Reels e fixe no perfil. A agenda aberta funciona bem nos Stories com o sticker de link do WhatsApp por cima do botão.</p>`)}
${sec('reels','12','Reels antes e depois','Modelo no formato antes, passada de mão, depois e encerramento com o @. Os quadros pontilhados mostram onde entram os vídeos da Nathalia.',`<div class="rl"><figure class="vid"><video src="dl/${P}reels-modelo.mp4" poster="img/poster-reels-modelo.jpg" muted loop playsinline autoplay preload="metadata"></video><figcaption><span><b>Modelo completo</b><small>9:16 · 15 s</small></span><button class="dl" data-f="${P}reels-modelo.mp4">↓ MP4</button></figcaption></figure>
<div><p class="lbl" style="margin:0 0 14px">Como gravar</p><ol class="steps">
<li><span><b>Antes</b> · cliente de olhos fechados ou de máscara, celular na vertical, olhando para a câmera.<small>3 A 4 SEGUNDOS</small></span></li>
<li><span><b>Transição</b> · a Nathalia passa a mão na frente da lente, bem perto, cobrindo tudo.<small>1 SEGUNDO</small></span></li>
<li><span><b>Depois</b> · comece a gravar com a mão na lente, tire a mão e a cliente abre os olhos e sorri.<small>4 A 6 SEGUNDOS</small></span></li>
<li><span><b>Close</b> · aproxime dos cílios, de lado, com luz de frente.<small>2 SEGUNDOS</small></span></li>
<li><span><b>Encerramento</b> · cole o vídeo de encerramento no final.<small>4 SEGUNDOS</small></span></li></ol>
<p style="font-size:14px;color:var(--soft);margin-top:18px">No CapCut: junte os vídeos, cole a <b>transição</b> por cima do corte entre o antes e o depois e use <b>Recortar &gt; Chroma key</b> para tirar o verde. Coloque as <b>etiquetas</b> como sobreposição. No Instagram, dá para colocar as etiquetas como figurinha de foto.</p></div></div>
<div class="pieces">
<div class="piece"><b>Transição com fundo verde</b>Varredura grafite com o monograma, 1,4 s.<button class="dl" data-f="${P}reels-transicao-chroma.mp4">↓ MP4</button></div>
<div class="piece"><b>Encerramento</b>Monograma, Instagram, @lash_matos e WhatsApp, 4,5 s.<button class="dl" data-f="${P}reels-encerramento.mp4">↓ MP4</button></div>
${reels.filter(f=>f.includes('etiqueta')).map(f=>`<div class="piece"><img src="dl/${f}" alt=""><b>${f.replace(P+'etiqueta-','').replace('.png','').replace(/-/g,' ')}</b><button class="dl" data-f="${f}">↓ PNG</button></div>`).join('')}</div>`)}
${sec('carrossel','13','Carrossel da marca','20 slides em 4:5 para o perfil da Nathalia, com imagens e vídeos. No Instagram, escolha até 20 itens na ordem abaixo.',`<div class="car">${car.map((f,i)=>`<figure class="cs"><span class="cn">${i+1}</span>${f.endsWith('.mp4')?`<video src="dl/${f}" poster="img/p-${f.replace('.mp4','.jpg')}" muted loop playsinline autoplay preload="metadata"></video>`:`<img src="dl/${f}" data-g="car" data-f="${f}" alt="Slide ${i+1}">`}<button class="dl" data-f="${f}">↓ ${f.endsWith('.mp4')?'MP4':'JPG'}</button></figure>`).join('')}</div>
<div style="text-align:center;margin-top:24px"><button class="cta gal" data-set="car">Salvar todos na galeria</button><div class="gst"></div></div>
<p class="tip">Os números servem só para a ordem. Nos slides não tem contador, então dá para trocar a ordem se quiser.</p>`)}
${sec('reels-som','14','Reels de identidade com som','Som próprio, criado para estes vídeos, sem direitos autorais. Toque no vídeo para ouvir.',`<div class="vids">${rid.map(([f,t,d])=>`<figure class="vid"><video src="dl/${P}${f}.mp4" poster="img/poster-${f}.jpg" controls playsinline preload="metadata"></video><figcaption><span><b>${t}</b><small>${d}</small></span><button class="dl" data-f="${P}${f}.mp4">↓ MP4</button></figcaption></figure>`).join('')}</div>
<div style="text-align:center;margin-top:22px"><button class="cta gal" data-set="rid">Salvar todos na galeria</button><div class="gst"></div></div>
<p class="tip">O Acelera retrato intercala as fotos da Nathalia com as cenas da marca. O logo fica no peito, abaixo do rosto.</p>`)}
${sec('conteudo','15','Conteúdo · 33 posts','Calendário de 29/11 a 31/12 com os procedimentos, novidades do lash design, curiosidades, cola, aplicação, cuidados e agenda de fim de ano. Toque em "Legenda" para ver e copiar o texto de cada post.',`<div class="ct">${CT.map((p,i)=>`<figure class="cp"><img src="dl/${ctF[i]}" data-g="ct" data-f="${ctF[i]}" alt="${esc(p.title||p.q||p.name)}" loading="lazy"><figcaption><div class="cpm"><span class="cpd">${p.d}</span><span class="cpc">${esc(p.cat)}</span></div><details><summary>Legenda</summary><textarea readonly rows="9" id="cap${i}">${esc(p.cap)}</textarea><div class="btns"><button class="dl cpy" data-t="cap${i}">Copiar legenda</button></div></details><button class="dl" data-f="${ctF[i]}">↓ JPG</button></figcaption></figure>`).join('')}</div>
<div style="text-align:center;margin-top:24px"><button class="cta gal" data-set="ct">Salvar todos na galeria</button><div class="gst"></div></div>
<p class="tip">As datas são uma sugestão: 7 posts de agenda e fim de ano estão espalhados no meio do conteúdo para manter o feed vendendo. Os números e as notícias vêm da pesquisa abaixo; os posts trazem a fonte quando citam dados.</p>
<details class="fontes"><summary>Fontes da pesquisa</summary><ul>${FONTES.map(([t,u])=>`<li><a href="${u}" target="_blank" rel="noopener">${esc(t)}</a></li>`).join('')}</ul></details>`)}
${sec('natal','16','Natal em prata','Posts de agenda e stories com decoração de Natal em prata e grafite, combinando com o logo. Toque em qualquer imagem para ver grande.',`<p class="lbl" style="margin:0 0 14px">Feed · 6 posts</p><div class="ct">${NT.feed.map((p,i)=>`<figure class="cp"><img src="dl/${p.f}" data-g="nf" data-f="${p.f}" alt="Post de Natal ${i+1}"><figcaption><details><summary>Legenda</summary><textarea readonly rows="9" id="ncap${i}">${esc(p.cap)}</textarea><div class="btns"><button class="dl cpy" data-t="ncap${i}">Copiar legenda</button></div></details><button class="dl" data-f="${p.f}">↓ JPG</button></figcaption></figure>`).join('')}</div>
<p class="lbl" style="margin:40px 0 14px">Stories · 10 artes 9:16</p><div class="st">${NT.stories.map((p,i)=>`<figure class="cp"><img src="dl/${p.f}" data-g="ns" data-f="${p.f}" alt="Story ${i+1}" style="aspect-ratio:9/16"><figcaption><p class="stp">${esc(p.tip)}</p><button class="dl" data-f="${p.f}">↓ JPG</button></figcaption></figure>`).join('')}</div>
<p class="lbl" style="margin:40px 0 14px">Capas de destaque</p><div class="capas">${NT.capas.map(c=>`<figure><img src="dl/${c.f}" alt="Capa ${esc(c.t)}"><figcaption>${esc(c.t)}</figcaption><button class="dl" data-f="${c.f}">↓ PNG</button></figure>`).join('')}</div>
<div class="dicas"><p class="lbl" style="margin:0 0 14px">Dicas de stories para dezembro</p><ol class="steps">
<li><span><b>Poste todos os dias</b> · de 3 a 5 stories em sequência: bastidor do atendimento, resultado e chamada para agendar.<small>CONSTÂNCIA</small></span></li>
<li><span><b>Link do WhatsApp</b> · em todo story de agenda, coloque o sticker de link no espaço livre abaixo do título.<small>CONVERSÃO</small></span></li>
<li><span><b>Converse com quem assiste</b> · use enquete, caixinha de perguntas e o "Você sabia?". Responda quem participou.<small>INTERAÇÃO</small></span></li>
<li><span><b>Contagem regressiva</b> · crie uma para o Natal e outra para o Réveillon. Quem toca em "lembrar" recebe aviso.<small>URGÊNCIA</small></span></li>
<li><span><b>Mostre o resultado</b> · antes e depois de clientes, sempre com autorização delas, e o rosto da Nathalia de vez em quando.<small>CONFIANÇA</small></span></li>
<li><span><b>Organize os destaques</b> · Agenda, Cuidados, Resultados, Natal e Dúvidas, com as capas prateadas acima.<small>PERFIL</small></span></li></ol></div>
<div style="text-align:center;margin-top:24px"><button class="cta gal" data-set="nall">Salvar todos na galeria</button><div class="gst"></div></div>`)}
${sec('anonovo','17','Ano Novo','Posts e stories para a virada e para começar 2027: metas, planejamento, simpatias, brinde e agenda de janeiro. Toque em qualquer imagem para ver grande.',`<p class="lbl" style="margin:0 0 14px">Feed · 8 posts</p><div class="ct">${AN.feed.map((p,i)=>`<figure class="cp"><img src="dl/${p.f}" data-g="af" data-f="${p.f}" alt="Post de Ano Novo ${i+1}"><figcaption><details><summary>Legenda</summary><textarea readonly rows="9" id="acap${i}">${esc(p.cap)}</textarea><div class="btns"><button class="dl cpy" data-t="acap${i}">Copiar legenda</button></div></details><button class="dl" data-f="${p.f}">↓ JPG</button></figcaption></figure>`).join('')}</div>
<p class="lbl" style="margin:40px 0 14px">Stories · 4 artes 9:16</p><div class="st">${AN.stories.map((p,i)=>`<figure class="cp"><img src="dl/${p.f}" data-g="as" data-f="${p.f}" alt="Story ${i+1}" style="aspect-ratio:9/16"><figcaption><p class="stp">${esc(p.tip)}</p><button class="dl" data-f="${p.f}">↓ JPG</button></figcaption></figure>`).join('')}</div>
<p class="tip">Sugestão de ordem: Simpatias e Metas na semana do Natal ao Réveillon, Brinde e Feliz 2027 no dia 31, e Ano novo olhar renovado, Resolução, Planner, Desejo e Férias na primeira quinzena de janeiro.</p>
<div style="text-align:center;margin-top:20px"><button class="cta gal" data-set="aall">Salvar todos na galeria</button><div class="gst"></div></div>`)}
${sec('estilos','18','Estilos de post','14 formatos inspirados em templates de Instagram, refeitos com a identidade da Nathalia: frase em arco, palavra repetida com celular, foto com cartão, conversa, três celulares, checklist, citação, ciclo, lembretes, ligação, horários, menu, post salvo e "diga adeus ao rímel".',`<div class="ct">${ES.map((p,i)=>`<figure class="cp"><img src="dl/${p.f}" data-g="es" data-f="${p.f}" alt="Estilo ${i+1}"><figcaption><details><summary>Legenda</summary><textarea readonly rows="9" id="ecap${i}">${esc(p.cap)}</textarea><div class="btns"><button class="dl cpy" data-t="ecap${i}">Copiar legenda</button></div></details><button class="dl" data-f="${p.f}">↓ JPG</button></figcaption></figure>`).join('')}</div>
<div style="text-align:center;margin-top:20px"><button class="cta gal" data-set="es">Salvar todos na galeria</button><div class="gst"></div></div>`)}
</main>
<footer><div class="wrap">Nathalia Matos · Lash Design · Manual da marca · NYDE Creative</div></footer>
<div class="lb" id="lb" hidden><img id="lbimg" alt=""><p class="lbh">Ou segure o dedo na imagem e toque em <b>Salvar na Fotos</b></p><div class="row"><button class="ghost" id="lbp">‹</button><button id="lbs">Salvar arte</button><button class="ghost" id="lbn">›</button><button class="ghost" id="lbx">Fechar</button></div></div>
<script src="jszip.min.js"></script>
<script>
const FEED=${JSON.stringify(feed)},ALL=${JSON.stringify(ALL)};const SETS={es:${JSON.stringify(esF)},af:${JSON.stringify(afF)},as:${JSON.stringify(asF)},aall:${JSON.stringify([...afF,...asF])},nf:${JSON.stringify(nfF)},ns:${JSON.stringify(nsF)},nall:${JSON.stringify([...nfF,...nsF,...ncF])},ct:${JSON.stringify(ctF)},feed:FEED,mov:${JSON.stringify(movF)},car:${JSON.stringify(car)},rid:${JSON.stringify(ridF)}};const POS={};
const st=document.getElementById('st');let dlP=null;
const getDl=()=>dlP||(dlP=(window.claude&&claude.use)?claude.use('downloads').catch(()=>null):Promise.resolve(null));
function say(t){st.textContent=t}
const FC={};const MT=n=>n.endsWith('.mp4')?'video/mp4':n.endsWith('.png')?'image/png':n.endsWith('.svg')?'image/svg+xml':n.endsWith('.pdf')?'application/pdf':'image/jpeg';
async function getFile(n){if(FC[n])return FC[n];const r=await fetch('dl/'+n);const b=await r.blob();FC[n]=new File([b],n,{type:b.type||MT(n)});return FC[n]}
function canShareFiles(fs){try{return !!(navigator.canShare&&navigator.share&&navigator.canShare({files:fs}))}catch(e){return false}}
async function toGallery(fs){if(!canShareFiles(fs))return 'nos';try{await navigator.share({files:fs});return 'ok'}catch(e){return e&&e.name==='AbortError'?'abort':(e&&e.name==='NotAllowedError'?'again':'fail')}}
const GAL=f=>/\.(jpg|jpeg|png|mp4)$/i.test(f);
if(!window.claude&&'IntersectionObserver' in window){const io=new IntersectionObserver(es=>es.forEach(en=>{if(!en.isIntersecting)return;const f=en.target.dataset.f;if(f&&/\.(jpg|jpeg|png)$/i.test(f))getFile(f).catch(()=>{});io.unobserve(en.target)}),{rootMargin:'200px'});const watch=()=>document.querySelectorAll('.dl[data-f]').forEach(b=>{if(!b._w){b._w=1;io.observe(b)}});watch();setInterval(watch,1500)}
document.addEventListener('pointerdown',e=>{const b=e.target.closest('.dl[data-f],#lbs');if(!b)return;const f=b.dataset.f||(typeof LIST!=='undefined'?LIST[cur]:null);if(f&&GAL(f)&&!window.claude)getFile(f).catch(()=>{})},{passive:true});
function aDown(name,blob){const a=document.createElement('a');a.href=URL.createObjectURL(blob);a.download=name;document.body.appendChild(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},4000)}
async function save(name,blob){const dl=await getDl();
 if(!dl){aDown(name,blob);return}
 try{await dl.save({filename:name,data:blob})}catch(e){const c=e&&e.code;
  if(c==='declined')return; if(c==='rate_limited'){say('Aguarde um instante e toque de novo.');return}
  if(c==='host_unavailable'||c==='unavailable'||c==='not_granted'){say('Este app não salva arquivos. Abra o link no navegador do celular ou no computador.');return}
  say('Não deu para salvar agora. Tente de novo.');}}
function toast(t,ms){let e=document.getElementById('tst');if(!e){e=document.createElement('div');e.id='tst';e.setAttribute('role','status');document.body.appendChild(e)}e.textContent=t;e.className='on';clearTimeout(e._t);e._t=setTimeout(()=>e.className='',ms||3200)}
function shareNow(fs){if(!canShareFiles(fs))return false;navigator.share({files:fs}).then(()=>toast('Salvo! Confira nas Fotos.')).catch(e=>{if(e&&e.name==='AbortError')return;toast('Toque de novo para abrir o menu de salvar.')});return true}
async function saveFile(f,btn){if(!window.claude&&GAL(f)){
  if(FC[f]){if(!shareNow([FC[f]])){window.open('dl/'+f,'_blank');toast('Segure o dedo na imagem e toque em Salvar na Fotos.',5000)}return}
  const lbl=btn&&btn.textContent;if(btn){btn.textContent='Preparando…';btn.classList.add('busy')}toast('Preparando a arte…',2000);
  try{await getFile(f)}catch(e){if(btn){btn.textContent=lbl;btn.classList.remove('busy')}toast('Não deu para baixar agora. Verifique a internet e tente de novo.');return}
  if(btn){btn.classList.remove('busy');btn.textContent='Toque para salvar';setTimeout(()=>{if(btn.textContent==='Toque para salvar')btn.textContent=lbl},8000)}
  toast('Pronto! Toque de novo para salvar na galeria.',4000);return}
 btn&&btn.classList.add('busy');try{const r=await fetch('dl/'+f);await save(f,await r.blob())}finally{btn&&btn.classList.remove('busy')}}
document.addEventListener('click',e=>{const cb=e.target.closest('.cpy');if(cb){const ta=document.getElementById(cb.dataset.t);navigator.clipboard?.writeText(ta.value).then(()=>{cb.textContent='Copiada ✓';setTimeout(()=>cb.textContent='Copiar legenda',1800)},()=>{ta.select();cb.textContent='Selecionada: copie'});return}const b=e.target.closest('.dl');if(b&&b.dataset.f)saveFile(b.dataset.f,b);
 const s=e.target.closest('.sw');if(s){const h=s.dataset.hex;navigator.clipboard?.writeText(h).then(()=>say('Cor '+h+' copiada.'),()=>say('Código da cor: '+h))}});
async function zip(list,name,btn){if(!window.JSZip){say('Não deu para montar o .zip aqui.');return}btn.disabled=true;const z=new JSZip();let n=0;
 for(const f of list){const r=await fetch('dl/'+f);const folder=f.includes('estilo-')?'estilos/':f.includes('anonovo-')?'ano-novo/':(f.includes('natal-')||f.includes('story-')||f.includes('capa-destaque'))?'natal-em-prata/':f.includes('conteudo-')?'conteudo-33-posts/':f.includes('carrossel-')?'carrossel/':f.includes('movimento-')?'movimento/':f.includes('acelera')||f.includes('reels-manifesto')?'reels-com-som/':f.includes('reels-')||f.includes('etiqueta')?'reels/':f.endsWith('.mp4')?'animadas/':f.includes('post-')?'feed/':f.includes('cartao-')?'papelaria/':f.endsWith('.svg')?'logos-svg/':'logos-png/';z.file(folder+f,await r.blob());say('Preparando '+(++n)+' de '+list.length+'…')}
 const blob=await z.generateAsync({type:'blob'});say('');btn.disabled=false;await save(name,blob)}
async function gallery(btn){const key=btn.dataset.set,list=SETS[key],out=btn.parentElement.querySelector('.gst')||btn.parentElement.nextElementSibling;const dl=await getDl();
 if(!dl){const gl=list.filter(GAL);if(gl.every(n=>FC[n])){if(!shareNow(gl.map(n=>FC[n]))){out.textContent='Seu navegador não abre o menu de salvar. Toque em cada arte e segure o dedo para Salvar na Fotos.'}else{out.textContent='Escolha "Salvar imagens" no menu.';btn.textContent='Salvar todos na galeria'}return}
  btn.disabled=true;let k=0;for(const n of gl){out.textContent='Preparando '+(++k)+' de '+gl.length+'…';try{await getFile(n)}catch(e){}}btn.disabled=false;btn.textContent='Pronto! Toque para salvar as '+gl.length;out.textContent='Tudo carregado. Toque no botão de novo.';toast('Tudo pronto! Toque de novo no botão.',4000);return}
 btn.disabled=true;let i=POS[key]||0;
 for(;i<list.length;i++){out.textContent='Salvando '+(i+1)+' de '+list.length+'…';const f=list[i];
  try{const r=await fetch('dl/'+f);await dl.save({filename:f,data:await r.blob()})}catch(e){const c=e&&e.code;POS[key]=i;btn.disabled=false;
   if(c==='declined'){btn.textContent='Continuar de onde parou ('+(i+1)+' de '+list.length+')';out.textContent='Pausado. Toque para continuar.';return}
   if(c==='rate_limited'){btn.textContent='Continuar ('+(i+1)+' de '+list.length+')';out.textContent='Aguarde um instante e toque para continuar.';return}
   out.textContent='Este app não salva arquivos. Abra o link no navegador do celular ou no computador.';return}}
 POS[key]=0;btn.disabled=false;btn.textContent='Salvar todos na galeria';out.textContent='Pronto: '+list.length+' arquivos salvos.'}
document.querySelectorAll('.gal').forEach(b=>b.onclick=()=>gallery(b));
${CALJS}
document.getElementById('all').onclick=e=>zip(ALL,'nathalia-matos-identidade-visual.zip',e.currentTarget);
document.getElementById('feedall').onclick=e=>zip(FEED,'nathalia-matos-feed.zip',e.currentTarget);
const lb=document.getElementById('lb'),li=document.getElementById('lbimg');let cur=0;
let LIST=FEED;const show=(i,list)=>{if(list)LIST=list;cur=(i+LIST.length)%LIST.length;li.src='dl/'+LIST[cur];if(!window.claude)getFile(LIST[cur]).catch(()=>{});li.alt='Arte '+(cur+1);lb.hidden=false};
const GROUPS={es:SETS.es,af:SETS.af,as:SETS.as,feed:FEED,ct:SETS.ct,car:SETS.car.filter(f=>f.endsWith('.jpg')),nf:SETS.nf,ns:SETS.ns};
document.addEventListener('click',e=>{const im=e.target.closest('img[data-g]');if(!im)return;show(GROUPS[im.dataset.g].indexOf(im.dataset.f),GROUPS[im.dataset.g])});
document.querySelectorAll('.feed button').forEach(b=>b.onclick=()=>show(+b.dataset.i,FEED));
document.getElementById('lbx').onclick=()=>lb.hidden=true;document.getElementById('lbp').onclick=()=>show(cur-1);document.getElementById('lbn').onclick=()=>show(cur+1);
document.getElementById('lbs').onclick=()=>saveFile(LIST[cur]);let tx=null;lb.addEventListener('touchstart',e=>{tx=e.touches[0].clientX},{passive:true});lb.addEventListener('touchend',e=>{if(tx===null)return;const dx=e.changedTouches[0].clientX-tx;if(Math.abs(dx)>50)show(cur+(dx<0?1:-1));tx=null});lb.addEventListener('click',e=>{if(e.target===lb)lb.hidden=true});
document.addEventListener('keydown',e=>{if(lb.hidden)return;if(e.key==='Escape')lb.hidden=true;if(e.key==='ArrowRight')show(cur+1);if(e.key==='ArrowLeft')show(cur-1)});
</script>`;
fs.writeFileSync('out/site/index.html',html);
const files={'img/antes.jpg':'out/site/img/antes.jpg','jszip.min.js':'out/site/jszip.min.js'};
for(const f of kit)files['dl/'+f]='out/kit/'+f;for(const f of feed)files['dl/'+f]='out/feed/'+f;for(const f of pap)files['dl/'+f]='out/papelaria/'+f;for(const f of fs.readdirSync('out/posters'))files['img/p-'+f]='out/posters/'+f;for(const f of esF)files['dl/'+f]='out/estilos/'+f;for(const f of [...afF,...asF])files['dl/'+f]='out/anonovo/'+f;for(const f of [...nfF,...nsF,...ncF])files['dl/'+f]='out/natal/'+f;for(const f of ctF)files['dl/'+f]='out/conteudo/'+f;for(const f of movF)files['dl/'+f]='out/movimento/'+f;for(const f of car)files['dl/'+f]='out/carrossel/'+f;for(const r of rid){files['dl/'+P+r[0]+'.mp4']='out/reels-identidade/'+P+r[0]+'.mp4';files['img/poster-'+r[0]+'.jpg']='out/reels-identidade/_poster_'+r[0]+'.jpg'}for(const f of reels)files['dl/'+f]='out/reels/'+f;files['img/poster-reels-modelo.jpg']='out/reels/_poster_reels-modelo.jpg';for(const a of anim){files['dl/'+P+a[0]+'.mp4']='out/animadas/'+P+a[0]+'.mp4';files['img/poster-'+a[0]+'.jpg']='out/animadas/_poster_'+a[0]+'.jpg'}
fs.writeFileSync('out/files.json',JSON.stringify(files));console.log(Object.keys(files).length)
