const {chromium}=require('playwright');(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto(`file://${__dirname}/case2.html`);await p.evaluate(()=>document.fonts.ready);await p.waitForFunction(()=>[...document.images].every(i=>i.complete));await p.waitForTimeout(800);
const bad=await p.evaluate(()=>[...document.images].filter(i=>!i.naturalWidth).map(i=>i.src));if(bad.length)console.log('faltando',bad);
for(let i=1;i<=17;i++)await p.locator('#c'+i).screenshot({path:`${__dirname}/out2/c-${String(i).padStart(2,'0')}.jpg`,type:'jpeg',quality:92});await b.close();console.log('ok')})();
