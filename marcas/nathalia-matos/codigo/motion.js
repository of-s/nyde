const B=require('./brand.js'),L=require('./logo.js'),A=require('./anim.js');const {K}=require('./common.js');
const {S,T,star,DEFS,SX1,SX2,SY2,C}=B;const r=L.r;const SYMC=(SX1+SX2)/2;
const G='#232325',BONE='#F7F6F3',MIST='#ECEBE8',GOLD='#C6A867',SIL='#8C8C91';
const VB=[SYMC-800,-745,1600,SY2+1385];
// name split in two words
function words(th,cx,y,W){const t=T[th];const full=L.txt(L.script,'Nathalia Matos',0,0,420);const k=W/(full.bb.x2-full.bb.x1);const x0=cx-W/2-full.bb.x1*k;
 const w1=L.txt(L.script,'Nathalia',0,0,420),adv=L.script.getAdvanceWidth('Nathalia ',420);const w2=L.txt(L.script,'Matos',adv,0,420);
 const g=(d,id)=>`<g id="${id}"><path fill="${t.name}" transform="translate(${r(x0)} ${y}) scale(${k})" d="${d}"/></g>`;
 return {a:g(w1.d,'w1'),b:g(w2.d,'w2'),bbA:[x0+w1.bb.x1*k,y+full.bb.y1*k-20,(w1.bb.x2-w1.bb.x1)*k,(full.bb.y2-full.bb.y1)*k+40],bbB:[x0+w2.bb.x1*k,y+full.bb.y1*k-20,(w2.bb.x2-w2.bb.x1)*k,(full.bb.y2-full.bb.y1)*k+40]}}
function partsSVG(th){const t=T[th];const w=words(th,SYMC,SY2+300,1180);const tg=B.tagG(th,SYMC,SY2+470,52,true,190);
 const win=(id,x,y,wd,h)=>`<clipPath id="c${id}"><rect x="${r(x)}" y="${r(y)}" width="${r(wd)}" height="${r(h)}"/></clipPath>`;
 const defs=DEFS.replace('</defs>',win('N',0,-660,720,680)+win('M',470,-660,920,680)+win('E',250,-520,1400,700)+win('A',...w.bbA)+win('B',...w.bbB)+win('T',SYMC-700,SY2+400,1400,110)+'</defs>');
 return `<svg viewBox="${VB.join(' ')}" style="width:100%;display:block;overflow:visible" xmlns="http://www.w3.org/2000/svg">${defs}
 <g clip-path="url(#cN)"><g id="pN"><path fill="${t.letters}" d="${S.N}"/></g></g><g clip-path="url(#cM)"><g id="pM"><path fill="${t.letters}" d="${S.M}"/></g></g>
 <g clip-path="url(#cE)"><g id="pE"><path fill="${t.lash}" d="${S.lash}"/><path fill="${t.sw}" d="${S.sw}"/></g></g>
 <g id="pS" style="transform-box:fill-box;transform-origin:center"><path fill="${t.star}" d="${star(470,120,28)}${star(510,165,15)}"/></g>
 <g clip-path="url(#cA)">${w.a}</g><g clip-path="url(#cB)">${w.b}</g><g clip-path="url(#cT)"><g id="pT">${tg.g}</g></g>
 <g id="pS3" style="transform-box:fill-box;transform-origin:center"><path fill="${t.star}" d="${star(SYMC,SY2+565,24,.17)}"/></g></svg>`}
const fullSVG=(th)=>B.vertical(th).replace('<svg ','<svg style="width:100%;display:block" ');
const monoSVG=(th)=>B.monograma(th,null,true).replace('<svg ','<svg style="width:100%;display:block" ');
function scenes(fmt){const W=1080,H=fmt==='9x16'?1920:1350;const lw=fmt==='9x16'?800:700;const top=(H-lw*VB[3]/VB[2])/2;
 const box=(inner,w=lw)=>`<div style="position:absolute;left:${(W-w)/2}px;width:${w}px;top:${(H-w*VB[3]/VB[2])/2}px">${inner}</div>`;
 const sfx=fmt==='9x16'?'':'-4x5';
 return [
 {name:'movimento-mascara'+sfx,w:W,h:H,dur:5,html:`<div style="position:absolute;inset:0;background:${BONE}"></div>${box(partsSVG('premium'))}`,
  js:`function render(t){const up=(id,a,dy)=>{const p=E.o(seg(t,a,a+.75));document.getElementById(id).setAttribute('transform','translate(0 '+(dy*(1-p))+')')};
  up('pN',.2,700);up('pM',.42,700);up('pE',.75,700);up('w1',1.25,260);up('w2',1.45,260);up('pT',1.9,110);
  for(const [k,a] of [['pS',1.2],['pS3',2.3]]){const p=E.o(seg(t,a,a+.6));const e=document.getElementById(k);e.style.transform='scale('+p+') rotate('+(-90*(1-p))+'deg)'}}`},
 {name:'movimento-padrao'+sfx,w:W,h:H,dur:5.5,html:(()=>{let g='';let s=3;const R=()=>{s=(s*16807)%2147483647;return s/2147483647};const cols=5,rows=fmt==='9x16'?9:7,cw=W/cols*1.0,ch=cw*0.75;
   for(let y=0;y<rows;y++)for(let x=0;x<cols;x++){const cx=(x+.5)*cw,cy=H/2+(y-(rows-1)/2)*ch*1.05;g+=`<div class="pt" data-r="${Math.round((R()-.5)*360)}" data-cx="${cx}" data-cy="${cy}" style="position:absolute;width:${cw*.78}px;left:${cx-cw*.39}px;top:${cy-cw*.39*.66}px">${monoSVG('branco')}</div>`}
   return `<div style="position:absolute;inset:0;background:${G}"></div><div id="grid" style="position:absolute;inset:0;transform-origin:${W/2}px ${H/2}px">${g}</div><div id="fin" style="position:absolute;inset:0;opacity:0">${box(fullSVG('branco_ouro'))}</div>`})(),
  js:`const P=[...document.querySelectorAll('.pt')];function render(t){const al=E.io(seg(t,.4,2.2));P.forEach((e,i)=>{const r0=+e.dataset.r;e.style.transform='rotate('+(r0*(1-al)+ (1-al)*t*20*(i%2?1:-1))+'deg)';e.style.opacity=.16+.1*al});
  const z=E.io(seg(t,2.4,3.6));const g=document.getElementById('grid');g.style.transform='scale('+(1+z*5)+')';g.style.opacity=1-seg(t,3.1,3.6);
  const f=E.o(seg(t,3.3,4.2));const fi=document.getElementById('fin');fi.style.opacity=f;fi.style.transform='scale('+(1.08-.08*f)+')'}`},
 {name:'movimento-cores'+sfx,w:W,h:H,dur:5,html:(()=>{const V=[['premium',BONE],['branco_ouro',G],['branco',C.ink],['dourado',BONE],['grafite',MIST],['branco','#8C8C91'],['preto','#FFFFFF'],['branco_ouro',G],['premium',BONE]];
   return V.map(([th,bg],i)=>`<div class="cv" style="position:absolute;inset:0;background:${bg};opacity:${i?0:1}">${box(fullSVG(th))}</div>`).join('')})(),
  js:`const V=[...document.querySelectorAll('.cv')];const TS=[0,.75,1.3,1.75,2.1,2.4,2.65,2.9,3.2];function render(t){let k=0;TS.forEach((s,i)=>{if(t>=s)k=i});V.forEach((e,i)=>{e.style.opacity=i===k?1:0;if(i===k){const p=E.o(seg(t,TS[i],TS[i]+.3));e.style.transform='scale('+(1.03-.03*p)+')'}})}`},
 {name:'movimento-selo'+sfx,w:W,h:H,dur:5.5,html:(()=>{const R=330,cx=W/2,cy=H/2;return `<div style="position:absolute;inset:0;background:${G}"></div>
   <svg style="position:absolute;inset:0" width="${W}" height="${H}"><circle id="ring" cx="${cx}" cy="${cy}" r="${R+60}" fill="none" stroke="${GOLD}" stroke-width="3" stroke-dasharray="${2*Math.PI*(R+60)}" transform="rotate(-90 ${cx} ${cy})"/><circle id="ring2" cx="${cx}" cy="${cy}" r="${R-100}" fill="none" stroke="#6b6b70" stroke-width="2" stroke-dasharray="${2*Math.PI*(R-100)}" transform="rotate(90 ${cx} ${cy})"/></svg>
   <img id="txt" src="${K('selo-branco.svg')}" style="position:absolute;width:${2*R*1.33}px;left:${cx-R*1.33}px;top:${cy-R*1.33}px;-webkit-mask:radial-gradient(circle,transparent 0 60%,#000 61%);mask:radial-gradient(circle,transparent 0 60%,#000 61%)">
   <div id="mono" style="position:absolute;width:${R*1.15}px;left:${cx-R*.575}px;top:${cy-R*.45}px">${monoSVG('branco_ouro')}</div>
   <div id="cap" class="lbl" style="position:absolute;left:0;right:0;top:${cy+R+130}px;text-align:center;color:${SIL};font-size:20px">Lash design</div>`})(),
  js:`function render(t){const $=i=>document.getElementById(i);const L1=2*Math.PI*390,L2=2*Math.PI*230;$('ring').setAttribute('stroke-dashoffset',L1*(1-E.io(seg(t,.2,1.6))));$('ring2').setAttribute('stroke-dashoffset',L2*(1-E.io(seg(t,.6,1.8))));
  const tx=E.o(seg(t,1.2,2.4));$('txt').style.opacity=tx;$('txt').style.transform='rotate('+(-120*(1-tx)+t*6)+'deg)';
  const m=E.o(seg(t,2.2,3.1));$('mono').style.opacity=m;$('mono').style.transform='translateY('+(40*(1-m))+'px) scale('+(.9+.1*m)+')';$('cap').style.opacity=E.o(seg(t,3,3.8))}`},
 {name:'movimento-cortina'+sfx,w:W,h:H,dur:4.5,html:`<div style="position:absolute;inset:0;background:${BONE}"></div><div id="lg">${box(fullSVG('premium'))}</div>
  <div id="cur" style="position:absolute;left:0;right:0;top:0;height:${H}px;background:${G};display:flex;align-items:flex-end;justify-content:center"><div style="width:100%;height:6px;background:linear-gradient(90deg,#6C6C71,#E4E4E7,#7A7A7F)"></div></div>
  <div id="m0" style="position:absolute;left:${(W-300)/2}px;width:300px;top:${H/2-110}px">${monoSVG('branco_ouro')}</div>`,
  js:`function render(t){const $=i=>document.getElementById(i);const m=E.o(seg(t,.2,.8))*(1-seg(t,1.3,1.6));$('m0').style.opacity=m;
  const c=E.io(seg(t,1.4,2.6));$('cur').style.transform='translateY('+(-${H}*c)+'px)';$('m0').style.transform='translateY('+(-${H}*c)+'px)';
  const l=E.o(seg(t,1.7,3));$('lg').style.transform='translateY('+(60*(1-l))+'px) scale('+(.96+.04*l)+')'}`},
 ]}
module.exports={scenes,partsSVG,fullSVG,monoSVG,VB,box:null};
if(require.main===module){const fmt=process.argv[2]||'9x16';A.renderAll(scenes(fmt),process.argv[3],'out/movimento')}
