const {chromium}=require('playwright');const path=require('path');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(let i=1;i<=9;i++){await p.goto('file://'+path.resolve(__dirname,'case.html')+'?s='+i);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.screenshot({path:path.resolve(__dirname,'out/nyde-case-oasis-'+String(i).padStart(2,'0')+'.jpg'),type:'jpeg',quality:92});}
await b.close();console.log('ok')})();
