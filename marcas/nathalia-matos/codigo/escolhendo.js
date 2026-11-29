const path=require('path');const F=p=>'file://'+path.resolve(p);const R=n=>F('out/real/'+n+'.jpg');
const PH=[['r05-macro-volume','45% 55%','45% 52%'],['r10-olhar-castanho','62% 30%','58% 30%'],['r07-cachos-loiros','58% 40%','56% 40%'],['r06-olhos-verdes','45% 37%','46% 36%'],['r01-macro-castanho','52% 52%','52% 52%'],['r11-cabelo-longo','50% 30%','50% 28%'],['r08-cachos-escuros','38% 40%','40% 40%'],['r02-deitada','42% 30%','45% 32%'],['r04-olhos-fechados','42% 40%','45% 40%']];
const TW=360,TH=640;const IN=PH.map((_,i)=>.3+i*.22);const CO=[4,0,8,2,6,1,7,3,5];const COT=CO.map((_,i)=>2.6+i*.24);
const Z0=COT[COT.length-1]+.5,Z1=Z0+.55;const SEQ=[4,1,3,0,5,2,6,8,7];const SD=.78;const S0=Z1;const OUT=S0+SEQ.length*SD;
module.exports={dur:OUT+2.8,outro:OUT,ev:[...IN.map(t=>['tick',t]),...COT.map(t=>['pop',t]),['whoosh',Z0],...SEQ.map((s,i)=>['tick',S0+i*SD+.36]),['chime',S0+.4],['whoosh',OUT-.1],['pop',OUT+.35]],
html:`<div style="position:absolute;inset:0;background:#000"></div>
<div id="grid" style="position:absolute;inset:0;transform-origin:540px 960px">${PH.map((p,i)=>`<div id="g${i}" style="position:absolute;left:${(i%3)*TW}px;top:${Math.floor(i/3)*TH}px;width:${TW}px;height:${TH}px;overflow:hidden;opacity:0"><img id="gi${i}" src="${R(p[0])}" style="width:100%;height:100%;object-fit:cover;object-position:${p[1]};filter:grayscale(1) contrast(1.12)"></div>`).join('')}</div>
<div id="fs" style="position:absolute;inset:0;opacity:0">${SEQ.map((s,i)=>`<img id="f${i}" src="${R(PH[s][0])}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:${PH[s][2]};opacity:0">`).join('')}
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35),transparent 16%,transparent 80%,rgba(0,0,0,.45))"></div>
<div style="position:absolute;top:120px;left:0;right:0;text-align:center"><img src="${F('out/kit/nathalia-matos-assinatura-branco.svg')}" style="height:90px"></div>
<div id="cap" class="lbl" style="position:absolute;bottom:140px;left:0;right:0;text-align:center;font-size:20px;color:#fff">Escolha os seus cílios</div></div>`,
js:`const IN=${JSON.stringify(IN)},CO=${JSON.stringify(CO)},COT=${JSON.stringify(COT)},Z0=${Z0},Z1=${Z1},S0=${S0},SD=${SD},N=${SEQ.length};
const cl=x=>Math.max(0,Math.min(1,x)),ein=x=>{x=cl(x);return x*x*x},eo=x=>1-Math.pow(1-cl(x),3);
function R(t){for(let i=0;i<9;i++){const g=document.getElementById('g'+i);const u=cl((t-IN[i])/.18);g.style.opacity=u;g.style.transform='scale('+(1.08-.08*eo(u))+')';
  const k=CO.indexOf(i);const c=cl((t-COT[k])/.12);const fl=t>COT[k]&&t<COT[k]+.08?1.35:1;document.getElementById('gi'+i).style.filter='grayscale('+(1-c)+') contrast('+(1.12-.12*c)+') brightness('+fl+')'}
 const z=ein((t-Z0)/(Z1-Z0));const gr=document.getElementById('grid');gr.style.transform='scale('+(1+2*z)+')';gr.style.opacity=t<Z1?1:0;
 const fs=document.getElementById('fs');fs.style.opacity=t>=Z1-.05?1:0;let cur=Math.min(N-1,Math.floor((t-S0)/SD));if(t<S0)cur=-1;
 for(let i=0;i<N;i++){const e=document.getElementById('f'+i);if(i!==cur){e.style.opacity=0;continue}e.style.opacity=1;const lt=t-S0-i*SD;const c=cl((lt-.36)/.08);e.style.filter='grayscale('+(1-c)+') contrast('+(1.12-.12*c)+') brightness('+(lt>.36&&lt<.42?1.3:1)+')';e.style.transform='scale('+(1.1-.08*eo(lt/SD))+')'}}`};
