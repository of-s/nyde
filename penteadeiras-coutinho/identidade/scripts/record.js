// node record.js W H pasta_saida sufixo anim1 anim2 ...
const {chromium}=require('playwright');const fs=require('fs');const {execSync}=require('child_process');const D=__dirname;
const [W,H,OUT,SUF,...KEYS]=process.argv.slice(2);const FPS=30;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:+W,height:+H}});p.on('pageerror',e=>console.log('ERR',e.message));
fs.mkdirSync(OUT,{recursive:true});
for(const k of KEYS){await p.goto(`file://${D}/anim.html?w=${W}&h=${H}`);await p.waitForTimeout(400);const T=await p.evaluate(k=>setup(k),k);
 const dir=`${D}/fr_${k}${SUF}`;fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);const N=Math.round((T+0.8)*FPS);
 for(let i=0;i<N;i++){await p.evaluate(([k,t])=>frame(k,t),[k,Math.min(i/FPS,T)]);await p.screenshot({path:`${dir}/${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:93});}
 const name=`penteadeiras-coutinho-movimento-${k}${SUF}`;
 execSync(`ffmpeg -y -loglevel error -framerate ${FPS} -i ${dir}/%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart ${OUT}/${name}.mp4`);
 execSync(`cp ${dir}/${String(N-1).padStart(4,'0')}.jpg ${OUT}/${name}.jpg`);
 fs.rmSync(dir,{recursive:true,force:true});console.log('ok',k,SUF,N)}
await b.close()})();
