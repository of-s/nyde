// node view.js out.png width file1.svg [file2.svg...]
const {chromium}=require('playwright'),path=require('path'),fs=require('fs');
(async()=>{const [out,w,...files]=process.argv.slice(2);
const html='<body style="margin:0;background:#ddd">'+files.map(f=>`<img src="file://${path.resolve(f)}" style="width:${w}px;display:block;margin:4px">`).join('')+'</body>';
fs.writeFileSync('_v.html',html);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:+w+10,height:300}});await p.goto('file://'+path.resolve('_v.html'));await p.waitForTimeout(500);await p.screenshot({path:out,fullPage:true});await b.close()})()
