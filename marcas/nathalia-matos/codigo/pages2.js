const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:430,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file:///home/user/nydeprojetos/nathalia-matos/index.html');await p.evaluate(async()=>{for(let y=0;y<document.body.scrollHeight;y+=800){scrollTo(0,y);await new Promise(r=>setTimeout(r,25))}});await p.waitForTimeout(2000);
const r=await p.evaluate(()=>({n:document.images.length,broken:[...document.images].filter(i=>i.complete&&i.naturalWidth===0).map(i=>i.getAttribute('src')),sw:document.documentElement.scrollWidth}));
console.log(JSON.stringify(r),errs);await b.close()})()
