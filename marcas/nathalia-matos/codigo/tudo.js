const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:390,height:844}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+process.cwd()+'/out/site/index.html#posts');await p.waitForTimeout(1500);await p.screenshot({path:'tudo.png'});
await p.locator('.th').nth(40).click();await p.waitForTimeout(700);const t=await p.evaluate(()=>document.querySelector('.vw')?.innerText.slice(0,80));console.log(t,errs);await b.close()})()
