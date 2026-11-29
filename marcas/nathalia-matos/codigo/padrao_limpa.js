// limpa um SVG de padrão: remove símbolos que encostam/passam da borda (uso: node padrao_limpa.js arquivo.svg [margem])
const {chromium}=require('playwright'),fs=require('fs');const f=process.argv[2],M=+(process.argv[3]||36);
(async()=>{const b=await chromium.launch();const src=fs.readFileSync(f,'utf8');const vb=src.match(/viewBox="([^"]+)"/)[1].split(/[ ,]+/).map(Number);
const p=await b.newPage({viewport:{width:vb[2],height:vb[3]}});await p.setContent(`<html><body style="margin:0">${src.replace(/<svg /,'<svg style="display:block" ')}</body></html>`);
const r=await p.evaluate(([W,H,M])=>{const svg=document.querySelector('svg');svg.setAttribute('width',W);svg.setAttribute('height',H);
 const cand=[...svg.querySelectorAll('use')].concat([...svg.querySelectorAll('g > g[transform]')].filter(g=>!g.closest('defs')),[...svg.querySelectorAll('g > circle, g > path[transform], g > polygon')].filter(e=>!e.closest('defs')&&!e.closest('g[transform] g[transform]')));
 let rm=0;for(const e of cand){if(!e.isConnected)continue;const q=e.getBoundingClientRect();if(!q.width)continue;if(q.left<M||q.top<M||q.right>W-M||q.bottom>H-M){e.remove();rm++}}return {s:svg.outerHTML,rm}},[vb[2],vb[3],M]);
fs.writeFileSync(f,r.s);console.log(f,'removidos',r.rm);await b.close()})();
