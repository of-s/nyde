const {chromium}=require('playwright');const fs=require('fs');const [J,OUT,SHEET]=process.argv.slice(2);
(async()=>{const jobs=JSON.parse(fs.readFileSync(J));fs.mkdirSync(OUT,{recursive:true});const b=await chromium.launch();const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
for(const j of jobs){await p.setViewportSize({width:j.w,height:j.h});await p.goto('file://'+j.html);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);
await p.screenshot({path:OUT+'/'+j.out,type:'jpeg',quality:92});}
if(SHEET){await p.setViewportSize({width:1500,height:900});await p.setContent('<body style="margin:0;background:#333;display:grid;grid-template-columns:repeat(8,1fr);gap:4px;align-items:start">'+jobs.map(j=>'<img style="width:100%" src="file://'+OUT+'/'+j.out+'">').join('')+'</body>');await p.waitForTimeout(800);await p.screenshot({path:SHEET,fullPage:true})}
await b.close();console.log('ok',jobs.length)})();
