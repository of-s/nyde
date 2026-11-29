const path=require('path');const F=p=>'file://'+path.resolve(p);
const Q=['q1-logo','q2-ecobag','q3-padrao','q4-cartoes','q5-foto','q6-app','q7-paleta','q8-placa','q9-copos'];
const S=300,G=8,X0=(1080-(3*S+2*G))/2,Y0=470;
const IN=[0,1,2,3,4,5,6,7,8].map(i=>.5+i*.26);
const OUTO=[4,0,8,2,6,1,7,3];const OUTT=OUTO.map((q,i)=>4.5+i*.13);
const BACK=[3,7,1,6,2,8,0,4];const BACKT=BACK.map((q,i)=>5.9+i*.15);
module.exports={dur:11,outro:8.3,handle:'@nyde.creative',
ev:[...IN.map(t=>['tick',t]),['whoosh',4.4],...BACKT.map(t=>['tick',t]),['chime',7.3],['whoosh',8.2],['pop',8.55]],
html:`<div style="position:absolute;inset:0;background:#ECEAE6"></div>
<div class="lbl" id="t1" style="position:absolute;top:300px;left:0;right:0;text-align:center;font-size:20px;color:#7A7A80;opacity:0">Identidade visual</div>
<div id="t2" style="position:absolute;top:340px;left:0;right:0;text-align:center;font:400 54px 'Cormorant Garamond';color:#232325;opacity:0">Nathalia Matos <i style="color:#B39250">Lash Design</i></div>
${Q.map((q,i)=>`<img id="q${i}" src="${F('out/portfolio/board/'+q+'.jpg')}" style="position:absolute;left:${X0+(i%3)*(S+G)}px;top:${Y0+Math.floor(i/3)*(S+G)}px;width:${S}px;height:${S}px;opacity:0;box-shadow:0 6px 16px rgba(0,0,0,.08)">`).join('')}
<div class="lbl" id="t3" style="position:absolute;top:1490px;left:0;right:0;text-align:center;font-size:18px;color:#7A7A80;opacity:0">NYDE Creative</div>`,
js:`const IN=${JSON.stringify(IN)},OUTO=${JSON.stringify(OUTO)},OUTT=${JSON.stringify(OUTT)},BACK=${JSON.stringify(BACK)},BACKT=${JSON.stringify(BACKT)};
const cl=x=>Math.max(0,Math.min(1,x)),ease=x=>1-Math.pow(1-cl(x),3);
function R(t){for(let i=0;i<9;i++){let v=ease((t-IN[i])/.22);const o=OUTO.indexOf(i);if(o>=0&&t>OUTT[o])v=1-ease((t-OUTT[o])/.12);const b=BACK.indexOf(i);if(b>=0&&t>BACKT[b])v=ease((t-BACKT[b])/.2);const e=document.getElementById('q'+i);e.style.opacity=v;e.style.transform='scale('+(.86+.14*v)+')'}
 const a=ease((t-.2)/.6);document.getElementById('t1').style.opacity=a;document.getElementById('t2').style.opacity=ease((t-.4)/.6);document.getElementById('t3').style.opacity=ease((t-7.2)/.6)}`};
