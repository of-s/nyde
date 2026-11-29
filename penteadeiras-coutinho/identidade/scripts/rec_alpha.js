// logo animada com fundo transparente (webm VP9 com alfa) para usar em editor de vídeo
// node rec_alpha.js pasta_saida anim1:variante ...   (variante "escura" = logo para fundo claro, "clara" = para fundo escuro)
const {chromium}=require('playwright');const fs=require('fs');const {execSync}=require('child_process');const D=__dirname;
const [OUT,...KEYS]=process.argv.slice(2);const FPS=30,W=1080,H=1080;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:W,height:H}});p.on('pageerror',e=>console.log('ERR',e.message));
for(const kv of KEYS){const [k,v]=kv.split(':');await p.goto(`file://${D}/anim.html?w=${W}&h=${H}`);await p.waitForTimeout(400);
 const T=await p.evaluate(([k,v])=>{const T=setup(k);document.documentElement.style.background='transparent';document.body.style.background='transparent';st.style.background='transparent';
  if(v==='clara'){} return T},[k,v]);
 const dir=`${D}/fa_${k}_${v}`;fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);const N=Math.round((T+0.8)*FPS);
 for(let i=0;i<N;i++){await p.evaluate(([k,t])=>{frame(k,t);st.style.background='transparent'},[k,Math.min(i/FPS,T)]);await p.screenshot({path:`${dir}/${String(i).padStart(4,'0')}.png`,omitBackground:true})}
 const name=`penteadeiras-coutinho-logo-animada-${k}-${v}-transparente`;
 execSync(`ffmpeg -y -loglevel error -framerate ${FPS} -i ${dir}/%04d.png -c:v libvpx-vp9 -pix_fmt yuva420p -b:v 0 -crf 32 -auto-alt-ref 0 ${OUT}/${name}.webm`);
 execSync(`cp ${dir}/${String(N-1).padStart(4,'0')}.png ${OUT}/${name}.png`);fs.rmSync(dir,{recursive:true,force:true});console.log('ok',name,N)}
await b.close()})();
