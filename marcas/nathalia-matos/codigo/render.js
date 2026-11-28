const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
(async()=>{const jobs=JSON.parse(fs.readFileSync(process.argv[2]));const b=await chromium.launch();const p=await b.newPage();
for(const j of jobs){await p.setViewportSize({width:j.w,height:j.h});
 fs.writeFileSync('out/_r.html',`<html><body style="margin:0;background:transparent"><img src="file://${path.resolve(j.svg)}" style="width:${j.w}px;height:${j.h}px;display:block"></body></html>`);
 await p.goto('file://'+path.resolve('out/_r.html'));await p.waitForFunction(()=>document.images[0].complete);
 await p.screenshot({path:j.png,omitBackground:!j.jpg,type:j.png.endsWith('.jpg')?'jpeg':'png',quality:j.png.endsWith('.jpg')?92:undefined});}
await b.close()})()
