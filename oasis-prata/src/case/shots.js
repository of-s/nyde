const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
const u='file:///home/user/nydeprojetos/oasis-prata/index.html';
const m=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:2});
for(const h of ['inicio','agenda','posts']){await m.goto(u+'#'+h);await m.waitForTimeout(2500);await m.screenshot({path:`app/m-${h}.png`});}
const d=await b.newPage({viewport:{width:1280,height:800}});for(const h of ['inicio','posts']){await d.goto(u+'#'+h);await d.waitForTimeout(2500);await d.screenshot({path:`app/d-${h}.png`});}
await b.close();console.log('ok')})();
