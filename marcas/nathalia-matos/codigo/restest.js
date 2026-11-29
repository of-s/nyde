const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:390,height:844}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
const U='file://'+process.cwd()+'/out/site/index.html';
await p.goto(U+'#posts');await p.waitForTimeout(800);const c=await p.$$eval('button',bs=>bs.map(b=>b.textContent.trim()).filter(t=>/Resultados/.test(t)));console.log(c);
await p.getByText('Resultados reais').first().click();await p.waitForTimeout(1200);await p.screenshot({path:'rt1.png'});
await p.goto(U+'#agenda');await p.waitForTimeout(800);await p.click('.chipd[data-k="07/12"]');await p.waitForTimeout(1200);await p.screenshot({path:'rt2.png'});
console.log(errs);await b.close()})()
