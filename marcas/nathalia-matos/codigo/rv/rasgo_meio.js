const {F,SH}=require('./common_rv.js');
module.exports={dur:13,outro:10.6,ev:[['rip',0.9,.6],['rip',1.8,.9],['rip',2.9,.9],['chime',3.9],['whoosh',10.5],['pop',10.85]],
html:`${SH}<div id="card" style="position:absolute;inset:0;background:#F4F3F0">
<div style="position:absolute;left:0;right:0;top:560px;text-align:center;color:#1A1A1B"><div style="font:400 168px/.9 'Cormorant Garamond';letter-spacing:.01em">AGENDA</div><div style="font:400 120px/1 'Cormorant Garamond';margin-top:10px">DE NATAL</div>
<div class="lbl" style="font-size:26px;color:#3A3A3D;margin-top:34px">e Réveillon · abre 05.12</div>
<img src="${F('out/kit/nathalia-matos-logo-principal-premium.svg')}" style="width:380px;margin-top:70px"></div></div>
<svg width="1080" height="1920" style="position:absolute;inset:0"><defs>
<filter id="tx" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".75" numOctaves="3" seed="9"/><feColorMatrix values="0 0 0 0 .4  0 0 0 0 .4  0 0 0 0 .42  0 0 0 .28 0"/><feComposite in2="SourceGraphic" operator="in"/><feBlend in="SourceGraphic" mode="multiply"/></filter>
<filter id="fib" x="-10%" y="-10%" width="120%" height="120%"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="2" seed="2"/><feDisplacementMap in="SourceGraphic" scale="22"/></filter>
<filter id="sd" x="-10%" y="-10%" width="120%" height="120%"><feDropShadow dx="0" dy="6" stdDeviation="10" flood-opacity=".6"/></filter>
<linearGradient id="pg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3B3B3F"/><stop offset=".5" stop-color="#2A2A2D"/><stop offset="1" stop-color="#202022"/></linearGradient></defs>
<g filter="url(#sd)"><path id="edge" fill="#ECECEE" fill-rule="evenodd" filter="url(#fib)"/><path id="paper" fill="url(#pg)" fill-rule="evenodd" filter="url(#tx)"/></g></svg>`,
js:`let s=11;const rnd=()=>{s=(s*16807)%2147483647;return s/2147483647};
const N=64,base=[];for(let i=0;i<N;i++){const a=i/N*Math.PI*2-Math.PI/2;base.push({a,r:(1+.13*Math.sin(2*a+1)+.07*Math.sin(3*a+2)+.05*Math.sin(5*a))*(.94+rnd()*.12),k:1})}
function hole(R0,off){let d='';base.forEach((b,i)=>{const sx=560,sy=700;const r=R0*b.r;const x=540+Math.cos(b.a)*r*sx/600,y=930+Math.sin(b.a)*r*sy/600;d+=(i?'L':'M')+x.toFixed(1)+' '+y.toFixed(1)});return d+'Z'}
function R(t){s=11;for(let i=0;i<N*2;i++)rnd();
 const g=ease((t-.8)/.4)*.15+ease((t-1.7)/.5)*.25+ease((t-2.8)/1.0)*.6;const R0=g*690;
 const P='M-50 -50H1130V1970H-50Z ';
 document.getElementById('paper').setAttribute('d',P+(R0>1?hole(R0,0):''));
 document.getElementById('edge').setAttribute('d',P+(R0>1?hole(Math.max(0,R0-30),0):''));
 const c=document.getElementById('card');c.style.transform='scale('+(1.08-.08*ease((t-2.5)/5))+')';
 document.querySelector('svg').style.transform='scale('+(1+.04*ease((t-3)/6))+')';}`};
