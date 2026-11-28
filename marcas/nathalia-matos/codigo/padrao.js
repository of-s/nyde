const B=require('./brand.js');const fs=require('fs');const {S}=B;
// elementos: bbox em unidades do logo
const EL={
 nm:{d:[S.N+S.M],bb:[33,-625,1290,25]},
 cilio:{d:[S.lash,S.sw],bb:[300,-480,1520,160]},
};
function pattern({el='cilio',W=1080,H=1350,cell=216,size=170,fill='#C9C8C4',bg='#232325',seed=7,fade=true,rowH=null}){
 const E=EL[el];const [x0,y0,x1,y1]=E.bb;const ew=x1-x0,eh=y1-y0;const sc=size/Math.max(ew,eh);const cx=(x0+x1)/2,cy=(y0+y1)/2;
 let s=seed;const R=()=>{s=(s*16807)%2147483647;return s/2147483647};
 const rh=rowH||cell*0.88;let g='';
 for(let r=-1;r*rh<H+rh;r++)for(let c=-1;c*cell<W+cell;c++){const x=c*cell+cell/2+(r%2?cell/2:0),y=r*rh+rh/2;const rot=[0,90,180,270][Math.floor(R()*4)];
  g+=`<use href="#el" transform="translate(${x} ${y}) rotate(${rot}) scale(${sc.toFixed(4)}) translate(${-cx} ${-cy})"/>`}
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}"><defs><g id="el">${E.d.map(d=>`<path d="${d}"/>`).join('')}</g><linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset=".62" stop-color="${bg}" stop-opacity="0"/><stop offset="1" stop-color="${bg}" stop-opacity=".92"/></linearGradient></defs><rect width="${W}" height="${H}" fill="${bg}"/><g fill="${fill}">${g}</g>${fade?`<rect width="${W}" height="${H}" fill="url(#fd)"/>`:''}</svg>`}
module.exports={pattern,EL};
if(require.main===module){fs.mkdirSync('out/padrao',{recursive:true});
 fs.writeFileSync('out/padrao/t-nm.svg',pattern({el:'nm',size:175}));fs.writeFileSync('out/padrao/t-cilio.svg',pattern({el:'cilio',size:190}));}
function monogram({W=1080,H=1350,cell=240,size=150,fill='#C9C8C4',star='#C6A867',bg='#232325',fade=true}){
 const E=EL.nm;const [x0,y0,x1,y1]=E.bb;const sc=size/(x1-x0);const cx=(x0+x1)/2,cy=(y0+y1)/2;const rh=cell*0.62;let g='',st='';
 for(let r=-1;r*rh<H+rh;r++)for(let c=-1;c*cell<W+cell;c++){const x=c*cell+cell/2+(r%2?cell/2:0),y=r*rh+rh/2;
  if(r%2===0)g+=`<g transform="translate(${x} ${y}) scale(${sc.toFixed(4)}) translate(${-cx} ${-cy})"><path d="${E.d[0]}"/></g>`;
  else st+=`<path transform="translate(${x} ${y})" d="M0 -16Q2 -2 16 0Q2 2 0 16Q-2 2 -16 0Q-2 -2 0 -16Z"/>`}
 return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}"><defs><linearGradient id="fd" x1="0" y1="0" x2="0" y2="1"><stop offset=".62" stop-color="${bg}" stop-opacity="0"/><stop offset="1" stop-color="${bg}" stop-opacity=".92"/></linearGradient></defs><rect width="${W}" height="${H}" fill="${bg}"/><g fill="${fill}">${g}</g><g fill="${star}">${st}</g>${fade?`<rect width="${W}" height="${H}" fill="url(#fd)"/>`:''}</svg>`}
module.exports.monogram=monogram;
if(require.main===module){fs.writeFileSync('out/padrao/t-cilio2.svg',pattern({el:'cilio',size:250,cell:230,rowH:200,seed:5}));fs.writeFileSync('out/padrao/t-mono.svg',monogram({}))}
