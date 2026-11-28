const {F,SH,wall}=require('./common_rv.js');
module.exports={dur:13,outro:10.6,ev:[['tap',.6],['peel',2.6,2.2],['whoosh',4.9],['chime',5.3],['whoosh',10.5],['pop',10.85]],
html:`${SH}<div id="cam" style="position:absolute;inset:0;transform-origin:50% 48%">
<svg width="1080" height="1920" style="position:absolute;inset:0"><defs>${wall('wl','#D2D2D5',5,.9)}</defs><rect width="1080" height="1920" fill="#fff" filter="url(#wl)"/></svg>
<div style="position:absolute;inset:0;background:radial-gradient(90% 60% at 40% 35%,rgba(255,255,255,.18),rgba(0,0,0,.18))"></div>
<div id="post" style="position:absolute;left:230px;top:560px;width:620px;height:820px;background:#F4F3F0;box-shadow:0 18px 40px rgba(0,0,0,.28);overflow:hidden">
 <img src="${F('out/canva/bolinhas-prata.jpg')}" style="position:absolute;left:0;top:0;width:620px;height:300px;object-fit:cover;object-position:50% 0;-webkit-mask-image:linear-gradient(180deg,#000 55%,transparent)">
 <div style="position:absolute;left:0;right:0;top:250px;text-align:center;color:#1A1A1B"><div style="font:400 96px/1 'Mrs Saint Delafield'">Save the date</div><div style="font:400 150px/1 'Cormorant Garamond';font-feature-settings:'lnum' 1;margin-top:6px">05.12</div><div class="lbl" style="font-size:17px;color:#3A3A3D;margin-top:18px">Abertura da agenda</div><div style="font:400 italic 40px 'Cormorant Garamond';color:#3A3A3D;margin-top:8px">Natal e Réveillon</div><img src="${F('out/kit/nathalia-matos-logo-principal-premium.svg')}" style="width:200px;margin-top:30px"></div></div>
<svg id="sv" width="1080" height="1920" style="position:absolute;inset:0;overflow:visible"><defs><linearGradient id="back" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#E9E9EB"/><stop offset="1" stop-color="#BDBDC1"/></linearGradient><filter id="ss" x="-30%" y="-30%" width="160%" height="160%"><feDropShadow dx="-6" dy="10" stdDeviation="12" flood-opacity=".35"/></filter></defs>
<g id="sheet"></g></svg></div>`,
js:`const X0=215,Y0=545,W0=650,H0=850;
function clip(poly,n,c){const out=[];for(let i=0;i<poly.length;i++){const A=poly[i],B=poly[(i+1)%poly.length];const da=(A[0]*n[0]+A[1]*n[1])-c,db=(B[0]*n[0]+B[1]*n[1])-c;if(da<=0)out.push(A);if((da<0)!==(db<0)){const u=da/(da-db);out.push([A[0]+(B[0]-A[0])*u,A[1]+(B[1]-A[1])*u])}}return out}
const P=a=>a.map(p=>p[0].toFixed(1)+','+p[1].toFixed(1)).join(' ');
function R(t){
 const rect=[[X0,Y0],[X0+W0,Y0],[X0+W0,Y0+H0],[X0,Y0+H0]];
 const corner=[X0+W0,Y0+H0];const n=[Math.cos(-2.2),Math.sin(-2.2)];n[0]=-0.62;n[1]=-0.785; // direção do descolar (para cima e para a esquerda)
 const L=Math.hypot(n[0],n[1]);n[0]/=L;n[1]/=L;
 const prog=ease((t-2.6)/2.3);const dist=prog*1300;const c=(corner[0]*n[0]+corner[1]*n[1])+dist;
 // parte ainda colada: pontos com (p·n) >= c  → clip com -n
 const stay=clip(rect,[-n[0],-n[1]],-c);
 const fold=clip(rect,n,c).map(p=>{const d=(p[0]*n[0]+p[1]*n[1])-c;return [p[0]-2*d*n[0],p[1]-2*d*n[1]]});
 let g='';if(t<5.1){const fly=0;
  if(stay.length>2)g+='<polygon points="'+P(stay)+'" fill="#FDFDFD" filter="url(#ss)"/>';
  if(fold.length>2&&prog>0)g+='<polygon points="'+P(fold)+'" fill="url(#back)" filter="url(#ss)"/>';
  // fitas
  if(stay.length>2&&prog<.85)g+='<rect x="'+(X0+40)+'" y="'+(Y0-22)+'" width="140" height="44" fill="rgba(236,232,220,.75)" transform="rotate(-8 '+(X0+110)+' '+Y0+')"/>';
 }
 document.getElementById('sheet').innerHTML=g;
 const shake=(t>.55&&t<.8)?Math.sin(t*90)*4:0;
 document.getElementById('cam').style.transform='translate('+shake+'px,0) scale('+(1+.12*ease((t-5)/5))+')';
}`};
