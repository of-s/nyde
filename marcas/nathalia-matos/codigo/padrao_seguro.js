// Regra v5: padrão só com símbolos inteiros. Gera, a partir dos SVGs do kit, versões por formato
// (recorte central) removendo todo símbolo que encosta ou passa da borda (margem M).
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
const SRC=['padrao-monograma-escuro','padrao-monograma-claro','padrao-cilio-escuro','padrao-cilio-claro','padrao-cilio-dourado'];
const FMT={'':[2400,2400],'-4x5':[1920,2400],'-9x16':[1350,2400],'-1x1':[2400,2400],'-faixa':[2400,380]};
const M=36;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2400,height:2400}});
for(const n of SRC){const src=fs.readFileSync(`out/kit/nathalia-matos-${n}.svg`,'utf8');
 for(const [suf,[cw,ch]] of Object.entries(FMT)){const x0=(2400-cw)/2,y0=(2400-ch)/2;
  await p.setContent(`<html><body style="margin:0">${src}</body></html>`);
  const out=await p.evaluate(([x0,y0,cw,ch,M])=>{const svg=document.querySelector('svg');
   const cand=[...svg.querySelectorAll('use')].concat([...svg.querySelectorAll('g > g[transform]')].filter(g=>!g.closest('defs')),[...svg.querySelectorAll('g > circle, g > path[transform], g > polygon')].filter(e=>!e.closest('defs')&&!e.closest('g[transform] g[transform]')));
   let rm=0,kept=0;for(const e of cand){if(!e.isConnected)continue;const r=e.getBoundingClientRect();if(r.width===0)continue;
    if(r.left<x0+M||r.top<y0+M||r.right>x0+cw-M||r.bottom>y0+ch-M){e.remove();rm++}else kept++}
   svg.setAttribute('viewBox',`${x0} ${y0} ${cw} ${ch}`);svg.setAttribute('width',cw);svg.setAttribute('height',ch);
   // fundo cobre o recorte
   const bg=svg.querySelector('rect');if(bg){bg.setAttribute('x',x0);bg.setAttribute('y',y0);bg.setAttribute('width',cw);bg.setAttribute('height',ch)}
   return {s:svg.outerHTML,rm,kept}},[x0,y0,cw,ch,M]);
  const name=suf===''?n:n+suf;fs.writeFileSync(`out/kit/nathalia-matos-${name}.svg`,out.s);
  await p.setViewportSize({width:cw,height:ch});await p.setContent(`<html><body style="margin:0;background:transparent">${out.s}</body></html>`);await p.screenshot({path:`out/kit/nathalia-matos-${name}.png`,clip:{x:0,y:0,width:cw,height:ch},omitBackground:true});
  await p.setViewportSize({width:2400,height:2400});console.log(name,'removidos',out.rm,'inteiros',out.kept)}}
await b.close()})();
