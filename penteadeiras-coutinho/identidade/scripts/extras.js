const {chromium}=require('playwright');const fs=require('fs');const {execSync}=require('child_process');const J=JSON.parse(fs.readFileSync(process.argv[2]));
(async()=>{const b=await chromium.launch();const p=await b.newPage();const MM=96/25.4;
for(const j of J){
 if(j.kind==='img'){let w=j.w,h=j.h,sc=1;if(j.mm){w=Math.round(j.mm[0]*MM);h=Math.round(j.mm[1]*MM);sc=1100/w}
  await p.setViewportSize({width:w,height:h});const pg=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:j.mm?sc:1});await pg.goto('file://'+j.html);await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(200);
  const clip=j.mm?{x:j.bleed*MM,y:j.bleed*MM,width:w-2*j.bleed*MM,height:h-2*j.bleed*MM}:undefined;
  await pg.screenshot({path:j.out,type:'jpeg',quality:92,clip});await pg.close()}
 else{const parts=[];for(const [i,h] of j.htmls.entries()){const pg=await b.newPage();await pg.goto('file://'+h);await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(200);
  const o=j.out.replace('.pdf',`-${i}.pdf`);await pg.pdf({path:o,width:j.mm[0]+'mm',height:j.mm[1]+'mm',printBackground:true,pageRanges:'1'});parts.push(o);await pg.close()}
  const py=`from pypdf import PdfWriter\nw=PdfWriter()\n`+parts.map(x=>`w.append('${x}')`).join('\n')+`\nw.write('${j.out}')`;fs.writeFileSync('/tmp/claude-0/-home-user/47715751-8055-571b-9cee-45412d0b7bce/scratchpad/m.py',py);execSync('python3 /tmp/claude-0/-home-user/47715751-8055-571b-9cee-45412d0b7bce/scratchpad/m.py');parts.forEach(x=>fs.unlinkSync(x))}}
await b.close();console.log('ok',J.length)})();
