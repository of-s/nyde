const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:390,height:844},deviceScaleFactor:1});const errs=[];p.on('pageerror',e=>errs.push(e.message));
const U='file://'+process.cwd()+'/out/site/index.html';
for(const v of ['agenda','posts','videos','marca']){await p.goto(U+'#'+v);await p.waitForTimeout(1500);await p.screenshot({path:'ui_'+v+'.png',fullPage:false});}
await p.goto(U+'#posts');await p.waitForTimeout(800);await p.locator('.th').nth(1).click();await p.waitForTimeout(600);await p.screenshot({path:'ui_viewer.png'});
const sw=await p.evaluate(()=>document.documentElement.scrollWidth);console.log('sw',sw,errs);await b.close()})()
