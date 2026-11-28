const A=require('./anim.js');const {K,STAR}=require('./common.js');const {G,BONE,MIST,GOLD,GR,SIL}=A;
const IG=(s,stroke)=>`<svg width="${s}" height="${s}" viewBox="0 0 48 48" fill="none" stroke="${stroke}" stroke-width="3.4"><rect x="5" y="5" width="38" height="38" rx="11"/><circle cx="24" cy="24" r="9"/><circle cx="35" cy="13" r="1.6" fill="${stroke}" stroke="none"/></svg>`;
const GOLDG=`<svg width="0" height="0" style="position:absolute"><defs><linearGradient id="igg" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#9C7E43"/><stop offset=".5" stop-color="#E6CF97"/><stop offset="1" stop-color="#C6A867"/></linearGradient></defs></svg>`;
// sweep panel
const sweep=`<svg id="sw" viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none"><defs><linearGradient id="sl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6C6C71"/><stop offset=".5" stop-color="#E4E4E7"/><stop offset="1" stop-color="#7A7A7F"/></linearGradient></defs>
<g id="swg"><path d="M260 0 C-40 640 340 1280 0 1920 L1700 1920 C2040 1280 1660 640 1960 0 Z" fill="${G}"/><path d="M1960 0 C1660 640 2040 1280 1700 1920" fill="none" stroke="url(#sl)" stroke-width="10"/><path d="M260 0 C-40 640 340 1280 0 1920" fill="none" stroke="url(#sl)" stroke-width="10"/><image id="swm" href="${K('monograma-para-fundo-escuro.svg')}" x="760" y="760" width="560" height="400" preserveAspectRatio="xMidYMid meet"/></g></svg>`;
const SWJS=`function sweepAt(t,a,d){const p=seg(t,a,a+d);const q=(t-a)/d;let x;if(q<.375)x=1180-(1180+500)*E.o(q/.375);else if(q<.625)x=-500-40*((q-.375)/.25);else{const r=(q-.625)/.375;x=-540-(2300-540)*(r*r*r)}document.getElementById('swg').setAttribute('transform','translate('+x+' 0)');document.getElementById('sw').style.display=(p>0&&p<1)?'block':'none'}`;
const endcard=`<div id="end" style="position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 45%,#2E2E31,${G} 70%);display:flex;flex-direction:column;align-items:center;justify-content:center;color:${MIST}">${GOLDG}
 <img id="e1" src="${K('monograma-para-fundo-escuro.svg')}" style="width:420px">
 <div id="e2" style="margin-top:110px">${IG(150,'url(#igg)')}</div>
 <div style="overflow:hidden;margin-top:34px"><div id="e3" style="font:300 58px Jost;letter-spacing:.08em">@lash_matos</div></div>
 <div id="e4" class="lbl" style="margin-top:60px;font-size:20px;color:${GOLD}">Agende pelo WhatsApp</div>
 <div id="e5" style="font:300 32px Jost;letter-spacing:.08em;margin-top:16px;color:#BDBDC1">(21) 98802-3290</div></div>`;
const ENDJS=`function endAt(t,a){const $=i=>document.getElementById(i);$('end').style.opacity=t>=a?1:0;const q=t-a;
 const p1=E.o(seg(q,.1,.9));$('e1').style.opacity=p1;$('e1').style.transform='scale('+(.92+.08*p1)+')';
 const p2=E.o(seg(q,.5,1.2));$('e2').style.opacity=p2;$('e2').style.transform='scale('+(.4+.6*p2)+') rotate('+(-25*(1-p2))+'deg)';
 $('e3').style.transform='translateY('+(110*(1-E.o(seg(q,.9,1.6))))+'%)';
 for(const [k,s] of [['e4',1.4],['e5',1.6]]){const p=E.o(seg(q,s,s+.6));$(k).style.opacity=p;$(k).style.transform='translateY('+(16*(1-p))+'px)'}}`;
const label=(id,t,sub)=>`<div id="${id}" style="position:absolute;left:64px;top:240px;color:#fff;background:rgba(30,30,32,.62);backdrop-filter:blur(6px);padding:22px 34px 24px;border-radius:4px"><div style="display:flex;align-items:center;gap:16px"><span>${STAR(GOLD,30)}</span><span class="lbl" style="font-size:30px;letter-spacing:.42em;font-weight:500">${t}</span></div>${sub?`<div style="font:400 italic 56px 'Cormorant Garamond';margin-top:10px">${sub}</div>`:''}</div>`;
const handle=`<div id="hd" style="position:absolute;right:60px;top:120px;display:flex;align-items:center;gap:12px;color:#fff;font:400 24px Jost;letter-spacing:.06em;opacity:.85;text-shadow:0 1px 8px rgba(0,0,0,.55);filter:drop-shadow(0 1px 4px rgba(0,0,0,.4))">${IG(30,'#fff')}@lash_matos</div>`;
const slot=(id,bg,fg,n,t,d)=>`<div id="${id}" style="position:absolute;inset:0;background:${bg};overflow:hidden"><div class="zz" style="position:absolute;inset:-4%;background:repeating-linear-gradient(135deg,transparent 0 46px,rgba(127,127,127,.06) 46px 48px)"></div>
 <div style="position:absolute;left:90px;right:90px;top:560px;bottom:560px;border:2px dashed ${fg};border-radius:28px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:${fg};gap:22px;padding:40px">
 <div class="lbl" style="font-size:22px">Vídeo ${n}</div><div style="font:400 72px 'Cormorant Garamond'">${t}</div><div style="font:300 30px/1.5 Jost;max-width:640px">${d}</div></div></div>`;
const scenes=[
 {name:'reels-modelo',w:1080,h:1920,dur:15,html:`${slot('v1','linear-gradient(160deg,#3A3A3D,#1E1E20)','#9A9994','1','Antes','Cliente de olhos fechados ou de máscara, olhando para a câmera. A Nathalia passa a mão na frente da lente.')}
  ${slot('v2','linear-gradient(160deg,#F7F6F3,#DAD8D3)','#77767A','2','Depois','A cliente abre os olhos, sorri e mostra os cílios. Feche bem perto no final.')}
  ${label('l1','Antes')}${label('l2','Depois','Volume brasileiro')}${handle}${sweep}${endcard}`,
  js:`${SWJS}${ENDJS}function render(t){const $=i=>document.getElementById(i);$('v1').style.display=t<4.8?'block':'none';$('v2').style.display=t>=4.8&&t<11?'block':'none';
  for(const v of ['v1','v2'])$(v).querySelector('.zz').style.transform='scale('+(1+.03*Math.sin(t*.6))+')';
  const a=E.o(seg(t,.4,1.2))*(1-seg(t,4.2,4.5));$('l1').style.opacity=a;$('l1').style.transform='translateX('+(-30*(1-E.o(seg(t,.4,1.2))))+'px)';
  const b=E.o(seg(t,5.6,6.4))*(1-seg(t,10.4,10.8));$('l2').style.opacity=b;$('l2').style.transform='translateX('+(-30*(1-E.o(seg(t,5.6,6.4))))+'px)';
  $('hd').style.opacity=t<11?.85:0;sweepAt(t,4.2,1.2);sweepAt2(t);endAt(t,11)}
  function sweepAt2(t){if(t>=10.4&&t<11.6)sweepAt(t,10.4,1.2)}`},
 {name:'reels-transicao-chroma',noGrain:true,w:1080,h:1920,dur:1.4,html:`<div style="position:absolute;inset:0;background:#00B140"></div>${sweep}`,js:`${SWJS}function render(t){sweepAt(t,.1,1.2)}`},
 {name:'reels-encerramento',w:1080,h:1920,dur:4.5,html:endcard,js:`${ENDJS}function render(t){endAt(t,0)}`},
];
module.exports={label,IG,sweep,SWJS};if(require.main===module)A.renderAll(scenes,process.argv[2],'out/reels');
