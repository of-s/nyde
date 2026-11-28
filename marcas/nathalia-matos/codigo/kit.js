const B=require('./brand.js'),L=require('./logo.js'),fs=require('fs'),path=require('path');
const {C,T,svg,symbolG,star,DEFS}=B;const r=L.r;
const OUT='out/kit';fs.mkdirSync(OUT,{recursive:true});
const P='nathalia-matos-';const jobs=[];
const vbOf=s=>s.match(/viewBox="([^"]+)"/)[1].split(' ').map(Number);
function save(name,s,{w=3000,h=null,png=true,svgFile=true,jpg=false}={}){name=name.replace('branco_ouro','para-fundo-escuro');
 const vb=vbOf(s);if(!h)h=Math.round(w*vb[3]/vb[2]);
 if(svgFile)fs.writeFileSync(`${OUT}/${P}${name}.svg`,s);else fs.writeFileSync(`out/tmp_${name}.svg`,s);
 jobs.push({svg:svgFile?`${OUT}/${P}${name}.svg`:`out/tmp_${name}.svg`,png:`${OUT}/${P}${name}.png`,w,h});
}
// arc text
function arcText(font,str,cx,cy,R,size,fill,ls=0,start=0){
 const gl=[...str].map(ch=>{const g=font.charToGlyph(ch);return{g,w:g.advanceWidth*size/font.unitsPerEm+ls}});
 const total=gl.reduce((a,b)=>a+b.w,0);let acc=0,out='';
 for(const {g,w} of gl){const mid=acc+w/2;const th=start+(mid/(2*Math.PI*R))*360;const p=g.getPath(-(w-ls)/2,0,size);
  const d=p.commands.map(c=>c.type==='Z'?'Z':c.type==='Q'?`Q${r(c.x1)} ${r(c.y1)} ${r(c.x)} ${r(c.y)}`:c.type==='C'?`C${r(c.x1)} ${r(c.y1)} ${r(c.x2)} ${r(c.y2)} ${r(c.x)} ${r(c.y)}`:`${c.type}${r(c.x)} ${r(c.y)}`).join('');
  if(d)out+=`<path fill="${fill}" transform="translate(${cx} ${cy}) rotate(${r(th)}) translate(0 ${-R})" d="${d}"/>`;acc+=w}
 return {out,total};
}
// 1. transparentes
for(const t of['premium','branco_ouro','preto','grafite','prata','branco','dourado'])save('logo-principal-'+t,B.vertical(t));
for(const t of['premium','branco_ouro','preto','grafite','branco'])save('logo-horizontal-'+t,B.horizontal(t));
for(const t of['preto','grafite','branco','dourado'])save('assinatura-'+t,B.assinatura(t));
for(const t of['premium','branco_ouro','preto','grafite','branco'])save('monograma-'+t,B.monograma(t),{w:2048});
for(const t of['preto','branco'])save('monograma-simples-'+t,B.monograma(t,null,true),{w:2048});
// 2. sobre fundo 2400x1800
const onBg=(fn,t,bg)=>{const s=fn(t);const vb=vbOf(s);const W=vb[2]*1.55,H=W*0.75;const x=vb[0]-(W-vb[2])/2,y=vb[1]-(H-vb[3])/2;
 return s.replace(/viewBox="[^"]+"/,`viewBox="${r(x)} ${r(y)} ${r(W)} ${r(H)}"`).replace(/(<svg[^>]*>)/,`$1<rect x="${r(x)}" y="${r(y)}" width="${r(W)}" height="${r(H)}" fill="${bg}"/>`)};
const bgs=[['premium-no-osso','premium',C.bone],['premium-na-nevoa','premium',C.mist],['branco-e-ouro-no-grafite','branco_ouro','#232325'],['branco-no-preto','branco',C.ink],['grafite-no-osso','grafite',C.bone],['dourado-no-osso','dourado',C.bone],['preto-no-branco','preto','#FFFFFF']];
for(const [n,t,bg] of bgs)save('fundo-'+n,onBg(B.vertical,t,bg),{w:2400});
// 3. aplicações (quadradas 2048)
const sym=(t,s=1,opts={})=>{const cx=(B.SX1+B.SX2)/2,cy=(B.SY1+B.SY2)/2;return `<g transform="scale(${s}) translate(${r(-cx)} ${r(-cy)})">${symbolG(t,opts)}</g>`};
const sq=(body,t)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="-1000 -1000 2000 2000">${DEFS}${body}</svg>`;
save('avatar-grafite',sq(`<circle r="1000" fill="#232325"/>${sym('branco_ouro',0.92)}`),{w:2048});
save('avatar-osso',sq(`<circle r="1000" fill="${C.bone}"/>${sym('premium',0.92)}`),{w:2048});
save('avatar-nevoa',sq(`<circle r="1000" fill="${C.mist}"/>${sym('grafite',0.92)}`),{w:2048});
// selo
function selo(t,ring,bg){const STR='NATHALIA MATOS · LASH DESIGN · ',R=780;const a=arcText(L.jost,STR,0,0,R,92,T[t].tag,20,0);
 const ls=(2*Math.PI*R-a.total)/STR.length+20;
 const w1=arcText(L.jost,'NATHALIA MATOS',0,0,R,92,'',ls,0).total-ls;const st=-(w1/(2*Math.PI*R))*180;
 return sq(`${bg?`<circle r="1000" fill="${bg}"/>`:''}<circle r="930" fill="none" stroke="${ring}" stroke-width="6"/><circle r="620" fill="none" stroke="${ring}" stroke-width="3"/>${arcText(L.jost,STR,0,0,R,92,T[t].tag,ls,st).out}${sym(t,0.62,{stars:false})}<path fill="${T[t].star}" d="${star(0,430,40,.17)}"/>`)}
save('selo-grafite',selo('grafite',C.graf),{w:2048});
save('selo-branco',selo('branco',C.white),{w:2048});
save('selo-dourado-no-grafite',selo('branco_ouro',C.gold,'#232325'),{w:2048});
save('selo-premium-no-osso',selo('premium',C.silverD,C.bone),{w:2048});
save('icone-grafite',sq(`<rect x="-1000" y="-1000" width="2000" height="2000" fill="#232325"/>${sym('branco_ouro',1.05)}`),{w:2048});
save('icone-claro',sq(`<rect x="-1000" y="-1000" width="2000" height="2000" fill="${C.bone}"/>${sym('premium',1.05)}`),{w:2048});
save('icone-dourado',sq(`<rect x="-1000" y="-1000" width="2000" height="2000" fill="${C.gold}"/>${sym('branco',1.05,{stars:false})}`),{w:2048});
// favicon: simple NM, bigger
const symS=(t,s)=>{const cx=(33+1290)/2,cy=(-625+110)/2;return `<g transform="scale(${s}) translate(${-cx} ${-cy})">${symbolG(t,{simple:true})}</g>`};
save('favicon',sq(`<rect x="-1000" y="-1000" width="2000" height="2000" rx="360" fill="#232325"/>${symS('branco_ouro',1.25)}`),{w:512});
fs.writeFileSync('out/jobs.json',JSON.stringify(jobs));
console.log(jobs.length,'arquivos');
