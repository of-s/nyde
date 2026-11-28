const path=require('path');const R=n=>'file://'+path.resolve('out/real/'+n+'.jpg');
module.exports={dur:14,outro:11.6,ev:[['rip',1.0,.5],['rip',1.9,.7],['rip',2.9,1.1],['chime',4.2],['whoosh',5.2],['whoosh',11.5],['pop',11.85]],
html:`<img id="ph" src="${R('r05-macro-volume')}" style="position:absolute;inset:-40px;width:1160px;height:2000px;object-fit:cover;object-position:45% 50%">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,14,15,.55),rgba(14,14,15,.05) 35%,rgba(14,14,15,.1) 60%,rgba(14,14,15,.8))"></div>
<svg id="burst" width="1080" height="1920" style="position:absolute;inset:0;opacity:0"></svg>
<div id="tt" style="position:absolute;left:0;right:0;top:250px;text-align:center;opacity:0"><div style="font:400 92px/1 'Cormorant Garamond';letter-spacing:.05em;background:linear-gradient(180deg,#fff,#B9B9BE);-webkit-background-clip:text;color:transparent">AGENDA DE NATAL</div></div>
<div id="dt" style="position:absolute;left:0;right:0;bottom:300px;text-align:center;opacity:0"><div class="lbl" style="font-size:26px;color:#E4E4E7">Abre dia</div><div style="font:400 190px/1 'Cormorant Garamond';font-feature-settings:'lnum' 1;color:#fff;margin-top:10px">05.12</div><div style="font:300 30px Jost;color:#D4D4D8;margin-top:10px">Natal e Réveillon · Nathalia Matos Lash Design</div></div>
<svg id="pp" width="1080" height="1920" style="position:absolute;inset:0"><defs>
<filter id="tx" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="3" seed="4"/><feColorMatrix values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .52  0 0 0 .22 0"/><feComposite in2="SourceGraphic" operator="in"/><feBlend in="SourceGraphic" mode="multiply"/></filter>
<filter id="fs" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="8" stdDeviation="12" flood-opacity=".55"/></filter>
<radialGradient id="pg" cx=".5" cy=".45" r=".8"><stop offset="0" stop-color="#3A3A3D"/><stop offset="1" stop-color="#1E1E20"/></radialGradient>
<linearGradient id="fl" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#5A5A5E"/><stop offset=".5" stop-color="#9A9AA0"/><stop offset="1" stop-color="#4A4A4E"/></linearGradient></defs>
<path id="paper" fill="url(#pg)" fill-rule="evenodd" filter="url(#tx)"/><g id="flaps" filter="url(#fs)"></g></svg>
<div id="mono" style="position:absolute;left:0;right:0;top:1640px;text-align:center"><img src="${'file://'+path.resolve('out/kit/nathalia-matos-monograma-para-fundo-escuro.svg')}" style="height:70px;opacity:.85"></div>`,
js:`
let s=7;const rnd=()=>{s=(s*16807)%2147483647;return s/2147483647};
const CX=540,CY=930,NT=8,tips=[],jag=[];for(let i=0;i<NT;i++){const a=i/NT*Math.PI*2+(rnd()-.5)*.35-Math.PI/2;tips.push({a,k:.75+rnd()*.5});}
for(let i=0;i<NT*2;i++){const j=[];for(let q=0;q<7;q++)j.push((rnd()-.5));jag.push(j)}
const ease=x=>x<0?0:x>1?1:1-Math.pow(1-x,3);
function pts(tip,val){const P=[];for(let i=0;i<NT;i++){const t=tips[i],n=tips[(i+1)%NT];let a2=n.a;if(a2<t.a)a2+=Math.PI*2;const am=(t.a+a2)/2;P.push([CX+Math.cos(t.a)*tip*t.k,CY+Math.sin(t.a)*tip*t.k,i*2]);P.push([CX+Math.cos(am)*val,CY+Math.sin(am)*val,i*2+1]);}return P}
function rough(A,B,j,amp){let d='';for(let q=1;q<=7;q++){const u=q/8,x=A[0]+(B[0]-A[0])*u,y=A[1]+(B[1]-A[1])*u,nx=-(B[1]-A[1]),ny=B[0]-A[0],L=Math.hypot(nx,ny)||1;d+=' L'+(x+nx/L*j[q-1]*amp).toFixed(1)+' '+(y+ny/L*j[q-1]*amp).toFixed(1)}return d}
function R(t){
 const a1=ease((t-0.9)/0.5)*.25+ease((t-1.8)/0.6)*.25+ease((t-2.8)/1.6)*.5;
 const tip=a1*1500,val=Math.max(0,(a1-.3))*1.4*900;
 let d='M0 0H1080V1920H0Z';const flaps=[];
 if(tip>2){const P=pts(tip,val);d+=' M'+P[0][0]+' '+P[0][1];for(let i=0;i<P.length;i++){const A=P[i],B=P[(i+1)%P.length];d+=rough(A,B,jag[A[2]],Math.min(26,tip*.04))+' L'+B[0].toFixed(1)+' '+B[1].toFixed(1)}d+='Z';
  // abas (o verso do papel dobrando para fora)
  if(val>4)for(let i=0;i<P.length;i+=2){const T=P[i],Vp=P[(i+1)%P.length],Vm=P[(i-1+P.length)%P.length];const f=Math.min(1,val/500)*.55;
   const fold=(X)=>[X[0]+(X[0]-CX)*f*.35,X[1]+(X[1]-CY)*f*.35];const v1=fold(Vm),v2=fold(Vp);
   flaps.push('<path d="M'+Vm[0]+' '+Vm[1]+' L'+T[0]+' '+T[1]+' L'+Vp[0]+' '+Vp[1]+' L'+v2[0]+' '+v2[1]+' Q'+(T[0]+(T[0]-CX)*.06)+' '+(T[1]+(T[1]-CY)*.06)+' '+v1[0]+' '+v1[1]+'Z" fill="url(#fl)" opacity=".92"/>')}}
 document.getElementById('paper').setAttribute('d',d);document.getElementById('flaps').innerHTML=flaps.join('');
 document.getElementById('pp').style.opacity=t>5.2?Math.max(0,1-(t-5.2)/.5):1;
 const ph=document.getElementById('ph');ph.style.transform='scale('+(1.12-.1*ease((t-2)/6))+')';
 const tt=document.getElementById('tt'),dt=document.getElementById('dt'),bu=document.getElementById('burst');
 const a=ease((t-4.1)/.7);tt.style.opacity=a;tt.style.transform='translateY('+(30*(1-a))+'px)';
 const c=ease((t-5.4)/.8);dt.style.opacity=c;dt.style.transform='translateY('+(40*(1-c))+'px)';
 bu.style.opacity=t>4.2&&t<11.4?(.6+.4*Math.sin(t*9)):0;let L='';for(let i=0;i<9;i++){const an=-Math.PI/2+(i-4)*.32,r1=360,r2=405+(i%2)*20;L+='<line x1="'+(540+Math.cos(an)*r1)+'" y1="'+(470+Math.sin(an)*r1*.45)+'" x2="'+(540+Math.cos(an)*r2)+'" y2="'+(470+Math.sin(an)*r2*.45)+'" stroke="#E4E4E7" stroke-width="5" stroke-linecap="round"/>'}bu.innerHTML=L;
}`};
