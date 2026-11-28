const {F,SH}=require('./common_rv.js');
const TXT='A AGENDA DE NATAL ABRE DIA 05.12 · NATAL E RÉVEILLON · ';
module.exports={dur:13,outro:10.6,ev:[['type',.5,5.2],['chime',5.9],['whoosh',10.5],['pop',10.85]],
html:`${SH}<img id="bg" src="${F('out/foto/retrato-src.jpg')}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:70% 22%">
<div style="position:absolute;inset:0;background:radial-gradient(60% 40% at 50% 42%,rgba(20,20,22,.05),rgba(20,20,22,.55))"></div>
<svg width="1080" height="1920" style="position:absolute;inset:0"><defs><path id="cp" d="M540,800 m-380,0 a380,380 0 1,1 760,0 a380,380 0 1,1 -760,0"/></defs>
<g id="rot" style="transform-origin:540px 800px"><text style="font:500 52px Jost;letter-spacing:6px" fill="#fff"><textPath href="#cp" id="tp"></textPath></text></g></svg>
<div id="ft" style="position:absolute;left:0;right:0;bottom:250px;text-align:center;opacity:0"><img src="${F('out/kit/nathalia-matos-logo-principal-para-fundo-escuro.svg')}" style="width:400px;filter:drop-shadow(0 4px 20px rgba(0,0,0,.5))"></div>`,
js:`const TXT=${JSON.stringify(TXT)};
function R(t){const n=Math.floor(TXT.length*cl((t-.5)/5.2));let h='';for(let i=0;i<n;i++){const ch=TXT[i];const hl=(i>=26&&i<31);h+='<tspan fill="'+(hl?'#E3CFA0':'#fff')+'">'+(ch===' '?'\\u00a0':ch)+'</tspan>'}document.getElementById('tp').innerHTML=h;
 document.getElementById('rot').style.transform='rotate('+(-90+t*-9)+'deg)';
 const a=ease((t-6)/.8);const ft=document.getElementById('ft');ft.style.opacity=a;ft.style.transform='translateY('+(30*(1-a))+'px)';
 document.getElementById('bg').style.transform='scale('+(1.05+.06*ease(t/12))+')'}`};
