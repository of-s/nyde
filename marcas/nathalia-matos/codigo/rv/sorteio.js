const path=require('path');const F=p=>'file://'+path.resolve(p);const R=n=>F('out/real/'+n+'.jpg');
const PH=[['r05-macro-volume','45% 55%','45% 52%'],['r10-olhar-castanho','62% 30%','58% 30%'],['r07-cachos-loiros','58% 40%','56% 40%'],['r06-olhos-verdes','45% 37%','46% 36%'],['r01-macro-castanho','52% 52%','52% 52%'],['r11-cabelo-longo','50% 30%','50% 28%'],['r08-cachos-escuros','38% 40%','40% 40%'],['r02-deitada','42% 30%','45% 32%'],['r04-olhos-fechados','42% 40%','45% 40%']];
const TW=360,TH=640,G=6;const IN=PH.map((_,i)=>.2+i*.1);
// saltos: intervalos crescendo, terminando no alvo
const TARGET=5;let s=9;const rnd=()=>{s=(s*16807)%2147483647;return s/2147483647};
const J=[];let t=1.3,last=-1;const NJ=26;for(let k=0;k<NJ;k++){const u=k/(NJ-1);const dt=.06+.5*Math.pow(u,2.4);let idx;if(k===NJ-1)idx=TARGET;else{do{idx=Math.floor(rnd()*9)}while(idx===last||(k===NJ-2&&idx===TARGET))}J.push([t,idx]);last=idx;t+=dt}
const STOP=J[J.length-1][0],Z0=STOP+1.0,Z1=Z0+.6,OUT=Z1+3.2;
module.exports={dur:OUT+2.8,outro:OUT,ev:[...IN.map(x=>['tick',x]),...J.slice(0,-1).map(([x])=>['tick',x]),['pop',STOP],['chime',STOP+.02],['whoosh',Z0],['whoosh',OUT-.1],['pop',OUT+.35]],
html:`<div style="position:absolute;inset:0;background:#000"></div>
<div id="grid" style="position:absolute;inset:0;transform-origin:${(TARGET%3)*TW+TW/2}px ${Math.floor(TARGET/3)*TH+TH/2}px">${PH.map((p,i)=>`<div id="g${i}" style="position:absolute;left:${(i%3)*TW+G/2}px;top:${Math.floor(i/3)*TH+G/2}px;width:${TW-G}px;height:${TH-G}px;overflow:hidden;opacity:0"><img id="gi${i}" src="${R(p[0])}" style="width:100%;height:100%;object-fit:cover;object-position:${p[1]};filter:grayscale(1) brightness(.55)"><div id="gb${i}" style="position:absolute;inset:0;box-shadow:inset 0 0 0 0 #fff"></div></div>`).join('')}</div>
<div id="fs" style="position:absolute;inset:0;opacity:0"><img id="fi" src="${R(PH[TARGET][0])}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:${PH[TARGET][2]}">
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.4),transparent 18%,transparent 62%,rgba(0,0,0,.85))"></div>
<div style="position:absolute;top:120px;left:0;right:0;text-align:center"><img src="${F('out/kit/nathalia-matos-assinatura-branco.svg')}" style="height:90px"></div>
<div id="ft" style="position:absolute;left:0;right:0;bottom:230px;text-align:center;color:#fff;opacity:0"><div class="lbl" style="font-size:22px;color:#E4E4E7">Escolhido</div><div style="font:400 104px/1 'Cormorant Garamond';margin-top:14px">Esse é <i style="color:#D9D9DC">o seu olhar?</i></div><div class="lbl" style="font-size:19px;color:#D4D4D8;margin-top:26px">Agende pelo WhatsApp (21) 98802-3290</div></div></div>`,
js:`const IN=${JSON.stringify(IN)},J=${JSON.stringify(J)},STOP=${STOP},Z0=${Z0},Z1=${Z1},T=${TARGET};
const cl=x=>Math.max(0,Math.min(1,x)),ein=x=>{x=cl(x);return x*x*x},eo=x=>1-Math.pow(1-cl(x),3);
function R(t){let cur=-1;for(const [x,i] of J)if(t>=x)cur=i;
 for(let i=0;i<9;i++){const g=document.getElementById('g'+i);const u=cl((t-IN[i])/.15);g.style.opacity=u;
  const on=i===cur;const fin=t>=STOP&&i===T;const pulse=fin?(1+.03*Math.sin((t-STOP)*12)*Math.exp(-(t-STOP)*2)):1;
  document.getElementById('gi'+i).style.filter=on?'grayscale(0) brightness('+(fin&&t<STOP+.1?1.4:1.05)+')':'grayscale(1) brightness(.5)';
  document.getElementById('gb'+i).style.boxShadow=on?'inset 0 0 0 7px #fff':'none';g.style.transform='scale('+(on?(fin?1.04*pulse:1.04):1)+')';g.style.zIndex=on?2:1}
 const z=ein((t-Z0)/(Z1-Z0));const gr=document.getElementById('grid');gr.style.transform='scale('+(1+2.2*z)+')';gr.style.opacity=t<Z1?1:0;
 const fs=document.getElementById('fs');fs.style.opacity=t>=Z1-.05?1:0;document.getElementById('fi').style.transform='scale('+(1.12-.08*eo((t-Z1)/3))+')';
 const a=eo((t-Z1-.3)/.6);const ft=document.getElementById('ft');ft.style.opacity=a;ft.style.transform='translateY('+(30*(1-a))+'px)'}`};
