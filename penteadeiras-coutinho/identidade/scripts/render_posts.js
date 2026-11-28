const {chromium}=require('playwright');const fs=require('fs');const D=__dirname;const OUT=D+'/../../feed';
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});fs.mkdirSync(OUT,{recursive:true});
for(const f of fs.readdirSync(D+'/feed_html').sort()){await p.goto('file://'+D+'/feed_html/'+f);await p.waitForTimeout(300);
await p.screenshot({path:OUT+'/penteadeiras-coutinho-post-'+f.replace('.html','.png')});}
const imgs=fs.readdirSync(OUT).filter(x=>x.endsWith('.png')).sort();
await p.setViewportSize({width:1080,height:1800});
await p.setContent('<body style="margin:0;background:#000;display:grid;grid-template-columns:repeat(3,1fr);gap:3px">'+imgs.map(i=>'<img style="width:100%" src="file://'+OUT+'/'+i+'">').join('')+'</body>');
await p.waitForTimeout(500);await p.screenshot({path:process.argv[2],fullPage:true});await b.close()})();
