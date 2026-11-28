const B=require('./brand.js'),fs=require('fs');const {C,DEFS,symbolG,star}=B;const r=n=>Math.round(n*10)/10;
const OUT='out/kit';const P='nathalia-matos-';const jobs=[];
const vbOf=s=>s.match(/viewBox="([^"]+)"/)[1].split(' ').map(Number);
function save(name,s,w){const vb=vbOf(s);fs.writeFileSync(`${OUT}/${P}${name}.svg`,s);jobs.push({svg:`${OUT}/${P}${name}.svg`,png:`${OUT}/${P}${name}.png`,w,h:Math.round(w*vb[3]/vb[2])})}
const onBg=(s,bg)=>{const vb=vbOf(s);const W=vb[2]*1.55,H=W*0.75;const x=vb[0]-(W-vb[2])/2,y=vb[1]-(H-vb[3])/2;
 return s.replace(/viewBox="[^"]+"/,`viewBox="${r(x)} ${r(y)} ${r(W)} ${r(H)}"`).replace(/(<svg[^>]*>)/,`$1<rect x="${r(x)}" y="${r(y)}" width="${r(W)}" height="${r(H)}" fill="${bg}"/>`)};
// cores da marca: principal grafite, apoio dourado
save('fundo-branco-no-dourado',onBg(B.vertical('branco'),C.gold),2400);
save('fundo-grafite-no-dourado',onBg(B.vertical('grafite'),C.gold),2400);
save('fundo-dourado-no-grafite',onBg(B.vertical('dourado'),'#232325'),2400);
// logo redonda: circulo na cor da marca com logo vertical dentro
const cx=(B.SX1+B.SX2)/2;
function redonda(th,bg){const s=B.vertical(th);const vb=vbOf(s);const ccx=vb[0]+vb[2]/2,ccy=vb[1]+vb[3]/2,R=vb[3]*0.72;
 const inner=s.replace(/^<svg[^>]*>/,'').replace(/<\/svg>$/,'');
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${r(ccx-R)} ${r(ccy-R)} ${r(2*R)} ${r(2*R)}"><circle cx="${r(ccx)}" cy="${r(ccy)}" r="${r(R)}" fill="${bg}"/>${inner}</svg>`}
save('logo-redonda-dourada',redonda('branco',C.gold),2048);
save('logo-redonda-grafite',redonda('branco_ouro','#232325'),2048);
save('logo-redonda-osso',redonda('premium',C.bone),2048);
// traço reforçado (cursiva e LASH DESIGN mais grossos) para tamanhos pequenos
function reforca(s,col,wn,wt){let i=0;return s.replace(/<path fill="([^"]+)" transform="translate\(([^)]+)\) scale\(([^)]+)\)"/g,(m,f,t,k)=>{i++;const w=i===1?wn:wt;return `<path fill="${f}" stroke="${f}" stroke-width="${w}" stroke-linejoin="round" transform="translate(${t}) scale(${k})"`})}
for(const th of ['preto','grafite','branco','dourado']){save('logo-principal-reforcado-'+th,reforca(B.vertical(th),null,14,3.5),1200);save('logo-horizontal-reforcado-'+th,reforca(B.horizontal(th),null,14,3.5),1200)}
save('logo-horizontal-reforcado-para-fundo-escuro',reforca(B.horizontal('branco_ouro'),null,14,3.5),1200);
// ícones do site: só o símbolo simplificado
const sq=(body)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1000 -1000 2000 2000">${DEFS}${body}</svg>`;
const symS=(th,s,thick)=>{const c=(33+1290)/2,cy=(-625+110)/2;let g=symbolG(th,{simple:true});if(thick)g=g.replace(/<path fill="([^"]+)" d=/g,'<path fill="$1" stroke="$1" stroke-width="'+thick+'" stroke-linejoin="round" d=');return `<g transform="scale(${s}) translate(${-c} ${-cy})">${g}</g>`};
const fav=sq(`<rect x="-1000" y="-1000" width="2000" height="2000" rx="360" fill="#232325"/>${symS('branco',1.3,28)}`);
fs.writeFileSync(`${OUT}/${P}favicon-32.svg`,fav);jobs.push({svg:`${OUT}/${P}favicon-32.svg`,png:`${OUT}/${P}favicon-32.png`,w:32,h:32});
const apple=sq(`<rect x="-1000" y="-1000" width="2000" height="2000" fill="#232325"/>${symS('branco_ouro',1.15,10)}`);
fs.writeFileSync(`${OUT}/${P}apple-touch-icon-180.svg`,apple);jobs.push({svg:`${OUT}/${P}apple-touch-icon-180.svg`,png:`${OUT}/${P}apple-touch-icon-180.png`,w:180,h:180});
const and=sq(`<rect x="-1000" y="-1000" width="2000" height="2000" fill="#232325"/>${symS('branco_ouro',1.0,0)}`);
fs.writeFileSync(`${OUT}/${P}icone-512.svg`,and);jobs.push({svg:`${OUT}/${P}icone-512.svg`,png:`${OUT}/${P}icone-512.png`,w:512,h:512});
fs.writeFileSync('out/jobs_extra.json',JSON.stringify(jobs));console.log(jobs.length)
