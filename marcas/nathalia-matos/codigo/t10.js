const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:390,height:844},hasTouch:true});const errs=[];p.on('pageerror',e=>errs.push(e.message));
const U='file://'+process.cwd()+'/out/site/index.html';
await p.goto(U);await p.waitForTimeout(1500);await p.screenshot({path:'ref/a1.png'});
await p.goto(U+'#posts');await p.waitForTimeout(800);await p.click('[data-c="stories"]');await p.waitForTimeout(500);
const st=await p.evaluate(()=>[location.hash,document.querySelector('.chip.on').textContent,document.querySelector('.tabs a.on').dataset.v]);console.log('posts',st);
await p.goto(U+'#videos');await p.waitForTimeout(800);await p.click('[data-vf="som"]');await p.waitForTimeout(500);console.log('videos',await p.evaluate(()=>[location.hash,document.querySelector('.chip.on').textContent,document.querySelectorAll('.grp').length]));await p.screenshot({path:'ref/a2.png'});
await p.goto(U+'#marca');await p.waitForTimeout(900);await p.screenshot({path:'ref/a3.png'});console.log('marca',await p.evaluate(()=>[document.querySelectorAll('.more2').length,document.querySelector('.chip.on').textContent]));
await p.click('[data-mf="padroes"]');await p.waitForTimeout(400);console.log('mf',await p.evaluate(()=>[location.hash,document.querySelectorAll('.grp').length]));
await p.goto(U+'#posts');await p.waitForTimeout(800);await p.locator('.th').nth(3).click();await p.waitForTimeout(600);await p.screenshot({path:'ref/a4.png'});
await p.locator('#vm img').dblclick();await p.waitForTimeout(400);console.log('zoom',await p.evaluate(()=>document.querySelector('#vm img').style.transform));
await p.click('#vmore').catch(()=>console.log('no more btn'));await p.waitForTimeout(300);await p.screenshot({path:'ref/a5.png'});
console.log(errs,await p.evaluate(()=>document.documentElement.scrollWidth));await b.close()})()
