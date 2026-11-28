const L=require('./logo.js'),fs=require('fs');
const {txt,r}=L;
const C={ink:'#1E1E20',graf:'#3A3A3D',silverD:'#8C8C91',silver:'#C2C2C6',mist:'#ECEBE8',bone:'#F7F6F3',gold:'#C6A867',goldD:'#A88A4F',white:'#FFFFFF'};
function star(cx,cy,R,k=.2){const p=[];for(let i=0;i<8;i++){const a=i*Math.PI/4-Math.PI/2,rr=i%2?R*k:R;p.push([cx+Math.cos(a)*rr,cy+Math.sin(a)*rr])}
 // concave curved star
 let d=`M${r(p[0][0])} ${r(p[0][1])}`;for(let i=0;i<8;i+=2){const n=p[(i+2)%8];d+=`Q${r(cx+(p[i+1][0]-cx)*0.9)} ${r(cy+(p[i+1][1]-cy)*0.9)} ${r(n[0])} ${r(n[1])}`}return d+'Z'}
const S=L.symbol();
// themes: fill for each layer
const T={
 premium:{letters:'url(#gSil)',sw:'url(#gSw)',lash:C.ink,name:C.graf,tag:C.graf,line:C.silverD,star:'url(#gGold)'},
 preto:{letters:C.ink,sw:C.ink,lash:C.ink,name:C.ink,tag:C.ink,line:C.ink,star:C.ink},
 grafite:{letters:C.graf,sw:C.graf,lash:C.graf,name:C.graf,tag:C.graf,line:C.graf,star:C.graf},
 prata:{letters:C.silverD,sw:C.silverD,lash:C.silverD,name:C.silverD,tag:C.silverD,line:C.silverD,star:C.silverD},
 branco:{letters:C.white,sw:C.white,lash:C.white,name:C.white,tag:C.white,line:C.white,star:C.white},
 dourado:{letters:C.goldD,sw:C.goldD,lash:C.goldD,name:C.goldD,tag:C.goldD,line:C.goldD,star:C.goldD},
 branco_ouro:{letters:'url(#gSilL)',sw:C.white,lash:C.white,name:C.white,tag:C.mist,line:C.silver,star:'url(#gGold)'},
};
const DEFS=`<defs><linearGradient id="gSil" x1="0" y1="0" x2="0.35" y2="1"><stop offset="0" stop-color="#5E5E63"/><stop offset=".38" stop-color="#B9B9BE"/><stop offset=".52" stop-color="#E4E4E7"/><stop offset=".7" stop-color="#8E8E93"/><stop offset="1" stop-color="#4A4A4E"/></linearGradient>
<linearGradient id="gSilL" x1="0" y1="0" x2="0.35" y2="1"><stop offset="0" stop-color="#BDBDC1"/><stop offset=".45" stop-color="#FFFFFF"/><stop offset=".7" stop-color="#D2D2D6"/><stop offset="1" stop-color="#9C9CA1"/></linearGradient>
<linearGradient id="gSw" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#6C6C71"/><stop offset=".5" stop-color="#D6D6DA"/><stop offset="1" stop-color="#7A7A7F"/></linearGradient>
<linearGradient id="gGold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E6CF97"/><stop offset=".5" stop-color="#C6A867"/><stop offset="1" stop-color="#9C7E43"/></linearGradient></defs>`;
const usesDefs=t=>Object.values(T[t]).some(v=>String(v).startsWith('url'));

function symbolG(th,{simple=false,stars=true}={}){const t=T[th];
 let g=`<path fill="${t.letters}" d="${S.N}${S.M}"/>`;
 if(!simple)g+=`<path fill="${t.lash}" d="${S.lash}"/>`;
 g+=`<path fill="${t.sw}" d="${S.sw}"/>`;
 if(stars&&!simple)g+=`<path fill="${t.star}" d="${star(470,120,28)}${star(510,165,15)}"/>`;
 return g}
// symbol bounds approx x 33..1300, y -625..330
const name=txt(L.script,'Nathalia Matos',0,0,420);
const tagT=txt(L.jost,'LASH DESIGN',0,0,64,40);
function nameG(th,cx,y,W){const t=T[th];const k=W/(name.bb.x2-name.bb.x1);const w=(name.bb.x2-name.bb.x1)*k;const x=cx-w/2-name.bb.x1*k;
 return {g:`<path fill="${t.name}" transform="translate(${r(x)} ${y}) scale(${k})" d="${name.d}"/>`,w,top:y+name.bb.y1*k,bot:y+name.bb.y2*k}}
function tagG(th,cx,y,size,lines=true,lineLen=260){const t=T[th];const k=size/64;const w=(tagT.bb.x2-tagT.bb.x1)*k;const x=cx-w/2-tagT.bb.x1*k;
 let g=`<path fill="${t.tag}" transform="translate(${r(x)} ${y}) scale(${k})" d="${tagT.d}"/>`;
 const my=y-size*0.36;
 if(lines){const gap=size*1.1;g+=`<rect fill="${t.line}" x="${r(cx-w/2-gap-lineLen)}" y="${r(my-1.5)}" width="${lineLen}" height="3"/><rect fill="${t.line}" x="${r(cx+w/2+gap)}" y="${r(my-1.5)}" width="${lineLen}" height="3"/>`}
 return {g,w}}
function svg(vb,body,th,bg){const [x,y,w,h]=vb;return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="${vb.join(' ')}">${usesDefs(th)?DEFS:''}${bg?`<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${bg}"/>`:''}${body}</svg>`}

const nums=S.lash.match(/-?[\d.]+/g).map(Number);const LX=Math.max(...nums.filter((_,i)=>i%2==0)),LY=Math.max(...nums.filter((_,i)=>i%2));
const SX1=33,SX2=Math.max(LX,1300),SY1=-625,SY2=Math.max(LY,150);
const SYMC=(SX1+SX2)/2; // symbol center x
function vertical(th,bg){ // principal
 let b=symbolG(th);
 const n=nameG(th,SYMC,SY2+300,1180);
 const tg=tagG(th,SYMC,SY2+470,52,true,190);
 b+=n.g+tg.g+`<path fill="${T[th].star}" d="${star(SYMC,SY2+565,24,.17)}"/>`;
 return svg([SYMC-800,-745,1600,SY2+745+640],b,th,bg)}
function horizontal(th,bg){
 let b=`<g transform="translate(0 0)">${symbolG(th)}</g>`;
 const cx=SX2+120+650; const n=nameG(th,cx,-200,1300); const tg=tagG(th,cx,10,54,true,150);
 b+=n.g+tg.g;
 return svg([-70,-700,SX2+120+1300+140,SY2+700+70],b,th,bg)}
function monograma(th,bg,simple=false){return svg(simple?[-20,-680,1360,840]:[-20,-680,SX2+50,SY2+730],symbolG(th,{simple}),th,bg)}
function assinatura(th,bg){const n=nameG(th,0,0,1400);const tg=tagG(th,0,200,58,true,200);return svg([-820,-330,1640,600],n.g+tg.g,th,bg)}
module.exports={SX1,SX2,SY1,SY2,C,T,vertical,horizontal,monograma,assinatura,symbolG,star,svg,DEFS,S,nameG,tagG};
if(require.main===module){
 fs.mkdirSync('prev',{recursive:true});
 fs.writeFileSync('prev/v.svg',vertical('premium','#fff'));
 fs.writeFileSync('prev/h.svg',horizontal('premium','#fff'));
 fs.writeFileSync('prev/a.svg',assinatura('preto','#fff'));
 fs.writeFileSync('prev/m.svg',monograma('branco_ouro','#232325'));
}
