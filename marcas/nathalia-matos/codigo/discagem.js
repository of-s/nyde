const path=require('path');const F=p=>'file://'+path.resolve(p);const R=n=>F('out/real/'+n+'.jpg');
// fotos: [arquivo, posição do olho no círculo, posição em tela cheia]
const PH=[['r09-moletom-cinza','36% 48%','40% 50%'],['r10-olhar-castanho','62% 33%','50% 30%'],['r07-cachos-loiros','55% 38%','55% 40%'],['r06-olhos-verdes','42% 40%','50% 35%'],['r01-macro-castanho','50% 50%','50% 50%'],['r11-cabelo-longo','50% 32%','50% 28%'],['r08-cachos-escuros','38% 38%','40% 40%'],['r07-cachos-loiros','60% 42%','55% 40%'],['r04-olhos-fechados','40% 40%','50% 40%'],['r03-secagem','42% 38%','45% 40%'],['r05-macro-volume','45% 55%','45% 50%'],['r02-deitada','40% 30%','50% 40%']];
const KEYS=[['1',''],['2','ABC'],['3','DEF'],['4','GHI'],['5','JKL'],['6','MNO'],['7','PQRS'],['8','TUV'],['9','WXYZ'],['*',''],['0','+'],['#','']];
const ORDER=[0,1,2,3,4,5,6,7,8,9,11,10];// o 0 por último
const T0=.5,DT=.27;const TAP=T0+ORDER.length*DT+.35;const SEQ=[10,1,5,3,6,2,4,8,0];const SD=.62;const SEQ0=TAP+.55;const OUT=SEQ0+SEQ.length*SD;
const NUM='(21) 98802-3290';
module.exports={dur:OUT+3,outro:OUT,ev:[...ORDER.map((k,i)=>['tick',T0+i*DT]),['pop',TAP],['whoosh',TAP+.05],...SEQ.map((s,i)=>['tick',SEQ0+i*SD]),['chime',SEQ0+.05],['whoosh',OUT-.1],['pop',OUT+.35]],
html:`<div style="position:absolute;inset:0;background:#FFFFFF"></div>
<div id="pad" style="position:absolute;inset:0;transform-origin:540px 1240px">
<div id="num" style="position:absolute;left:0;right:0;top:330px;text-align:center;font:300 72px/1 Jost;color:#1A1A1B;letter-spacing:.01em;font-feature-settings:'lnum' 1"></div>
<div id="nm" class="lbl" style="position:absolute;left:0;right:0;top:430px;text-align:center;font-size:20px;color:#9A9AA0;opacity:0">Nathalia Matos · Lash Design</div>
${KEYS.map(([d,l],i)=>{const cx=290+(i%3)*250,cy=620+Math.floor(i/3)*210;return `<div style="position:absolute;left:${cx-92}px;top:${cy-92}px;width:184px;height:184px;border-radius:50%;background:#EFEFF1;display:flex;flex-direction:column;align-items:center;justify-content:center;color:#1A1A1B"><div style="font:300 ${d==='*'?84:74}px/1 Jost;margin-top:${l?0:6}px">${d}</div>${l?`<div style="font:500 17px Jost;letter-spacing:.2em;margin-top:2px">${l}</div>`:''}</div><div id="k${i}" style="position:absolute;left:${cx-92}px;top:${cy-92}px;width:184px;height:184px;border-radius:50%;overflow:hidden;opacity:0;box-shadow:0 6px 16px rgba(0,0,0,.18)"><img src="${R(PH[i][0])}" style="width:100%;height:100%;object-fit:cover;object-position:${PH[i][1]}"></div>`}).join('')}
<div style="position:absolute;left:448px;top:1418px;width:184px;height:184px;border-radius:50%;background:#2A2A2D;display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" style="width:80px"><path fill="#E9E9EC" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z"/></svg></div>
</div>
<div id="zm" style="position:absolute;left:448px;top:1148px;width:184px;height:184px;border-radius:50%;overflow:hidden;opacity:0;z-index:5"><img id="zi" src="${R(PH[10][0])}" style="width:100%;height:100%;object-fit:cover;object-position:${PH[10][1]}"></div>
<div id="fl" style="position:absolute;inset:0;background:#fff;opacity:0;z-index:6"></div>
<div id="sq" style="position:absolute;inset:0;opacity:0;z-index:4;background:#111">${SEQ.map((s,i)=>`<img id="s${i}" src="${R(PH[s][0])}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:${PH[s][2]};opacity:0">`).join('')}
<div style="position:absolute;inset:0;background:linear-gradient(180deg,rgba(14,14,15,.35),transparent 18%,transparent 65%,rgba(14,14,15,.85))"></div>
<div id="lb" class="lbl" style="position:absolute;left:0;right:0;bottom:300px;text-align:center;font-size:24px;color:#fff">Resultado real</div>
<div id="cn" style="position:absolute;left:0;right:0;bottom:240px;text-align:center;font:300 30px Jost;color:#D9D9DC;font-feature-settings:'lnum' 1"></div>
<div style="position:absolute;left:0;right:0;bottom:130px;text-align:center"><img src="${F('out/kit/nathalia-matos-logo-horizontal-para-fundo-escuro.svg')}" style="height:64px"></div></div>`,
js:`const ORDER=${JSON.stringify(ORDER)},T0=${T0},DT=${DT},TAP=${TAP},SEQ0=${SEQ0},SD=${SD},N=${SEQ.length},NUM=${JSON.stringify(NUM)};
const cl=x=>Math.max(0,Math.min(1,x)),back=x=>{x=cl(x);const c=1.7;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)},ein=x=>cl(x)**3;
function R(t){ORDER.forEach((k,i)=>{const e=document.getElementById('k'+k);const u=(t-T0-i*DT)/.22;e.style.opacity=cl(u*3);e.style.transform='scale('+(u<0?0:back(u))+')'});
 const typed=Math.floor(NUM.length*cl((t-T0)/(ORDER.length*DT)));document.getElementById('num').textContent=NUM.slice(0,typed);document.getElementById('nm').style.opacity=cl((t-T0-ORDER.length*DT)/.4);
 // toque no 0 e zoom
 const k0=document.getElementById('k10');if(t>TAP-.12&&t<TAP+.08)k0.style.transform='scale(.88)';
 const z=ein((t-TAP)/.5);const zm=document.getElementById('zm');zm.style.opacity=t>=TAP&&t<SEQ0+.1?1:0;const s=1+z*14;zm.style.transform='scale('+s+')';zm.style.borderRadius=(50*(1-z))+'%';zm.style.filter='blur('+(z*(1-z)*28)+'px)';
 document.getElementById('pad').style.transform='scale('+(1+z*.6)+')';document.getElementById('pad').style.filter='blur('+(z*10)+'px)';
 document.getElementById('fl').style.opacity=cl(1-Math.abs(t-(TAP+.5))/.12)*.85;
 const sq=document.getElementById('sq');sq.style.opacity=t>=SEQ0?1:0;let cur=Math.min(N-1,Math.floor((t-SEQ0)/SD));if(t<SEQ0)cur=-1;
 for(let i=0;i<N;i++){const e=document.getElementById('s'+i);e.style.opacity=i===cur?1:0;const lt=(t-SEQ0-i*SD);e.style.transform='scale('+(1.08-.06*cl(lt/SD))+')'}
 document.getElementById('cn').textContent=cur>=0?String(cur+1).padStart(2,'0')+' / '+String(N).padStart(2,'0'):''}`};
