const {F,L,INK,SB,head,badge}=require('./bbcommon.js');
const logo=L('logo-principal-para-fundo-escuro.svg');
module.exports={W:1080,H:1350,dur:6,outro:99,ev:[['whoosh',.4],['chime',1.6],['tick',3.6]],
html:`<div style="position:absolute;inset:0;background:radial-gradient(90% 70% at 50% 40%,#2F2F33,#18181A 80%)"></div>${head(1,true)}
<div id="lg" style="position:absolute;left:190px;top:330px;width:700px;height:560px"><img src="${logo}" style="width:100%;height:100%;object-fit:contain">
<div id="sh" style="position:absolute;inset:0;-webkit-mask-image:url('${logo}');-webkit-mask-size:contain;-webkit-mask-repeat:no-repeat;-webkit-mask-position:center;mix-blend-mode:screen"><div id="band" style="position:absolute;top:-20%;bottom:-20%;width:220px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.95),transparent);transform:skewX(-18deg)"></div></div></div>
<svg id="sp" width="1080" height="1350" style="position:absolute;inset:0"><path id="st" transform="translate(800 420) scale(2.2)" d="M0 -10Q1.2 -1.2 10 0Q1.2 1.2 0 10Q-1.2 1.2 -10 0Q-1.2 -1.2 0 -10Z" fill="#fff" opacity="0"/></svg>
<div style="position:absolute;left:64px;right:64px;bottom:150px;height:70px;display:flex;gap:10px">${['#232325',SB,'#B39250','#ECECEE'].map(c=>`<div class="sw" style="flex:1;background:${c};border:1px solid rgba(255,255,255,.08);transform:scaleY(0);transform-origin:bottom"></div>`).join('')}</div>${badge(true)}`,
js:`const cl=x=>Math.max(0,Math.min(1,x)),ease=x=>1-Math.pow(1-cl(x),3);
function R(t){const a=ease(t/1.2);const lg=document.getElementById('lg');lg.style.opacity=a;lg.style.transform='scale('+(.94+.06*a)+')';
 const u=((t-1.2)%2.6+2.6)%2.6/1.4;document.getElementById('band').style.left=(-260+u*1100)+'px';document.getElementById('band').style.opacity=t>1.2&&u<1?1:0;
 const s=cl(1-Math.abs(t-1.9)/.45);const st=document.getElementById('st');st.setAttribute('opacity',s);st.setAttribute('transform','translate(800 420) scale('+(1.4+1.6*s)+') rotate('+(t*60)+')');
 document.querySelectorAll('.sw').forEach((e,i)=>e.style.transform='scaleY('+ease((t-2.2-i*.18)/.5)+')')}`};
