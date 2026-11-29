const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:390,height:844}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+process.cwd()+'/out/site/index.html#agenda');await p.waitForTimeout(1200);await p.screenshot({path:'ev1.png'});
await p.click('.chipd[data-k="05/12"]');await p.waitForTimeout(1000);await p.screenshot({path:'ev2.png'});
await p.locator('.month').scrollIntoViewIfNeeded();await p.waitForTimeout(800);await p.locator('.month').screenshot({path:'ev3.png'});
console.log(errs,await p.evaluate(()=>document.documentElement.scrollWidth));await b.close()})()
