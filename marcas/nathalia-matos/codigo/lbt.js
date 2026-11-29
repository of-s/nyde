const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:430,height:900}});const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+process.cwd()+'/out/site/index.html');await p.waitForTimeout(1500);
await p.locator('#conteudo img[data-g]').nth(3).click();await p.waitForTimeout(400);const a=await p.evaluate(()=>[document.getElementById('lb').hidden,document.getElementById('lbimg').src.split('/').pop()]);
await p.locator('#lbn').click();const b2=await p.evaluate(()=>document.getElementById('lbimg').src.split('/').pop());await p.locator('#lbx').click();
await p.locator('#natal img[data-g="ns"]').first().click();await p.waitForTimeout(300);await p.screenshot({path:'lbshot.png'});
const sw=await p.evaluate(()=>document.documentElement.scrollWidth);console.log(a,b2,sw,errs);await b.close()})()
