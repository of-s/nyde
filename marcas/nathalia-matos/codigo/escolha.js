const path=require('path');const F=p=>'file://'+path.resolve(p);const R=n=>F('out/real/'+n+'.jpg');
const PR=[['Volume Brasileiro','O queridinho do dia a dia','Cheio, leve e natural. Para acordar pronta todos os dias.','r10-olhar-castanho','62% 33%'],
['Volume Fox','O olhar gatinho','Alongado e levantado, como um delineado que não sai.','r11-cabelo-longo','38% 30%'],
['Volume Glamour','Para brilhar nas festas','Marcante e sofisticado, com mais curvatura.','r07-cachos-loiros','55% 40%'],
['Mega Volume','O máximo de volume','Denso, escuro e dramático, sem pesar.','r05-macro-volume','42% 55%'],
['Lash Lifting','Seus fios, curvados','Curvatura natural, sem extensão. Dura de 6 a 8 semanas.','r06-olhos-verdes','42% 38%']];
const POS=[[355,700],[725,700],[200,1000],[540,1000],[880,1000]];const RAD=140;
const S0=1.0,SD=1.9,ALL=S0+PR.length*SD,OUT=ALL+2.3;
let rs=5;const rnd=()=>{rs=(rs*16807)%2147483647;return rs/2147483647};
const bok=Array.from({length:46},()=>{const x=rnd()*1080,y=120+rnd()*720,r=10+rnd()*48,c=rnd()<.7?`rgba(255,${180+rnd()*50|0},${110+rnd()*60|0},${.35+rnd()*.45})`:`rgba(230,230,240,${.25+rnd()*.3})`;return `<div style="position:absolute;left:${x-r}px;top:${y-r}px;width:${2*r}px;height:${2*r}px;border-radius:50%;background:radial-gradient(circle,${c} 0%,${c.replace(/[\d.]+\)$/,'0)')} 70%);filter:blur(${2+rnd()*5}px)"></div>`}).join('');
module.exports={dur:OUT+2.8,outro:OUT,ev:[['whoosh',.3],...PR.map((p,i)=>['tick',S0+i*SD]),['chime',ALL],['whoosh',OUT-.1],['pop',OUT+.35]],
html:`<div style="position:absolute;inset:0;background:linear-gradient(180deg,#1B1714 0%,#231C17 35%,#15120F 58%,#0E0D0D 100%)"></div>
<div id="bk" style="position:absolute;inset:0">${bok}</div>
<div style="position:absolute;left:0;right:0;top:300px;height:520px;background:linear-gradient(180deg,transparent,rgba(10,9,9,.55) 60%,rgba(10,9,9,.8))"></div>
<svg style="position:absolute;left:0;top:1180px;width:1080px;height:740px"><defs><linearGradient id="mg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2B2B2E"/><stop offset=".5" stop-color="#1A1A1C"/><stop offset="1" stop-color="#0C0C0D"/></linearGradient><filter id="vb"><feGaussianBlur stdDeviation=".8"/></filter></defs><rect width="1080" height="740" fill="url(#mg)"/><g filter="url(#vb)"><path d="M-20 120 C 200 90, 380 260, 620 210 S 980 320, 1120 260" fill="none" stroke="#B8B8C0" stroke-opacity="0.22" stroke-width="1.6"/><path d="M-20 420 C 260 380, 420 520, 700 470 S 1000 560, 1120 520" fill="none" stroke="#B8B8C0" stroke-opacity="0.16" stroke-width="1.2"/><path d="M300 0 C 360 160, 280 330, 420 520 S 560 700, 520 760" fill="none" stroke="#B8B8C0" stroke-opacity="0.12" stroke-width="1"/><path d="M820 0 C 760 200, 900 360, 840 560" fill="none" stroke="#B8B8C0" stroke-opacity="0.1" stroke-width="1"/><path d="M-20 640 C 300 600, 600 690, 1120 640" fill="none" stroke="#B8B8C0" stroke-opacity="0.12" stroke-width="1.2"/></g><rect width="1080" height="160" fill="url(#mg)" opacity="0"/><rect width="1080" height="4" fill="#8A8A90" opacity=".55"/><ellipse cx="540" cy="26" rx="560" ry="26" fill="#000" opacity=".18" filter="url(#vb)"/></svg>
<div class="lbl" style="position:absolute;top:150px;left:0;right:0;text-align:center;font-size:28px;letter-spacing:.5em;color:#ECEBE8;z-index:5">NATHALIA MATOS</div>
<div style="position:absolute;top:200px;left:0;right:0;text-align:center;z-index:5"><span class="lbl" style="font-size:16px;color:#BDBDC1">Lash design · escolha o seu</span></div>
${PR.map((p,i)=>{const [x,y]=POS[i];return `<div id="c${i}" style="position:absolute;left:${x-RAD}px;top:${y-RAD}px;width:${2*RAD}px;height:${2*RAD}px;border-radius:50%;overflow:hidden;box-shadow:0 0 0 3px rgba(220,220,228,.5),0 25px 50px rgba(0,0,0,.6)"><img src="${R(p[3])}" style="width:100%;height:100%;object-fit:cover;object-position:${p[4]}"></div>
<div id="n${i}" class="lbl" style="position:absolute;left:${x-150}px;width:300px;top:${y+RAD+16}px;text-align:center;font-size:15px;color:#ECEBE8;opacity:0">${p[0]}</div>`}).join('')}
<div id="tx" style="position:absolute;left:90px;right:90px;top:1330px;color:#ECEBE8;z-index:5">${PR.map((p,i)=>`<div id="t${i}" style="position:absolute;left:0;right:0;opacity:0"><div class="lbl" style="font-size:18px;color:#C2C2C6">${p[1]}</div><div style="font:400 92px/1 'Cormorant Garamond';margin-top:14px">${p[0].replace(/ (\S+)$/,' <i style="color:#D9D9DC">$1</i>')}</div><div style="font:300 30px/1.5 Jost;color:#C9C9CC;margin-top:18px;max-width:780px">${p[2]}</div></div>`).join('')}</div>
<div id="fin" style="position:absolute;left:0;right:0;top:1420px;text-align:center;color:#ECEBE8;opacity:0;z-index:5"><div style="font:400 84px/1 'Cormorant Garamond'">Qual é <i style="color:#D9D9DC">o seu?</i></div><div class="lbl" style="font-size:20px;color:#C2C2C6;margin-top:24px">Agende pelo WhatsApp (21) 98802-3290</div></div>`,
js:`const S0=${S0},SD=${SD},ALL=${ALL},N=${PR.length};const cl=x=>Math.max(0,Math.min(1,x)),sm=x=>{x=cl(x);return x*x*(3-2*x)};
function R(t){const a=sm(t/.8);document.getElementById('bk').style.transform='scale('+(1.05-.05*sm(t/14))+')';
 for(let i=0;i<N;i++){const st=S0+i*SD;let on=sm((t-st)/.35)*(1-sm((t-st-SD+.25)/.35));if(t>=ALL)on=sm((t-ALL)/.5);
  const lv=.28+.72*on;const c=document.getElementById('c'+i);c.style.filter='brightness('+(lv*a)+') saturate('+(.6+.4*on)+')';c.style.transform='scale('+(1+.07*on*(t<ALL?1:0))+')';c.style.boxShadow='0 0 0 3px rgba(220,220,228,'+(.25+.5*on)+'),0 0 '+(60*on)+'px rgba(255,230,200,'+(.35*on)+'),0 25px 50px rgba(0,0,0,.6)';
  
  document.getElementById('t'+i).style.opacity=t<ALL?on:0;document.getElementById('t'+i).style.transform='translateY('+(20*(1-on))+'px)';
  }
 document.getElementById('fin').style.opacity=sm((t-ALL-.4)/.6)}`};
