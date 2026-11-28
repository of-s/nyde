// Mosaico como o perfil mostra: o último postado aparece primeiro (Nº12 no canto de cima à esquerda).
const {chromium}=require('playwright');const fs=require('fs');const [DIR,OUT]=process.argv.slice(2);
(async()=>{const fs2=fs.readdirSync(DIR).filter(f=>f.endsWith('.jpg')).sort().reverse();
const h=DIR+'/_mosaico.html';fs.writeFileSync(h,'<body style="margin:0;background:#fff"><div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3px">'+fs2.map(f=>'<img style="width:100%;aspect-ratio:3/4;object-fit:cover;display:block" src="'+f+'">').join('')+'</div></body>');
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:400}});await p.goto('file://'+h);await p.waitForTimeout(800);await p.screenshot({path:OUT,fullPage:true});fs.unlinkSync(h);await b.close()})();
