// overlay frames (alpha) for the edited reel; node edit.js <in.mp4> <out.mp4>
const {chromium}=require('playwright'),path=require('path'),fs=require('fs'),{execFileSync}=require('child_process');
const {fontCss,BASE,STAR}=require('./common.js');const {label,sweep,SWJS}=require('./reels.js');const A=require('./anim.js');
const [IN,OUT]=process.argv.slice(2);const FPS=30,CUT=11.3,END=2.2,DUR=CUT+END;
const card=`<div id="card" style="position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 45%,#2E2E31,#232325 70%);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:26px;color:#ECEBE8;text-align:center">
<div class="lbl" style="font-size:22px;color:#C6A867">Prévia de edição</div><div style="font:400 64px/1.1 'Cormorant Garamond'">Estilo Nathalia Matos<br><i>Lash Design</i></div>
<div style="font:300 24px Jost;color:#8C8C91;letter-spacing:.06em;margin-top:30px">Vídeo de referência: @beatrizdelecante</div></div>`;
const html=`<html><head>${fontCss}<style>${BASE}html,body{background:transparent;width:1080px;height:1920px;overflow:hidden;position:relative}</style></head><body>
${label('l1','Antes')}${label('l2','Depois','O resultado')}${sweep}${card}
<script>${A.LOGOJS}${SWJS}function render(t){const $=i=>document.getElementById(i);
 const a=E.o(seg(t,.5,1.2))*(1-seg(t,4.7,5.1));$('l1').style.opacity=a;$('l1').style.transform='translateX('+(-30*(1-E.o(seg(t,.5,1.2))))+'px)';
 const b=E.o(seg(t,6.1,6.8))*(1-seg(t,10.6,11));$('l2').style.opacity=b;$('l2').style.transform='translateX('+(-30*(1-E.o(seg(t,6.1,6.8))))+'px)';
 sweepAt(t,5.0,1.2);if(t>=${CUT-0.6}&&t<${CUT+0.6})sweepAt(t,${CUT-0.6},1.2);
 const c=$('card');c.style.opacity=t>=${CUT}?1:0;const q=E.o(seg(t,${CUT}+.2,${CUT}+.9));c.querySelectorAll('div').forEach((d,i)=>{d.style.opacity=q;d.style.transform='translateY('+(16*(1-q))+'px)'})}
render(0)</script></body></html>`;
(async()=>{const dir='out/edit_frames';fs.mkdirSync(dir,{recursive:true});fs.writeFileSync('out/_e.html',html);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+path.resolve('out/_e.html'));await p.evaluate(()=>document.fonts.ready);
const N=Math.round(DUR*FPS);for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/FPS);await p.screenshot({path:`${dir}/f${String(i).padStart(4,'0')}.png`,omitBackground:true})}
await b.close();
execFileSync('ffmpeg',['-y','-loglevel','error','-i',IN,'-t',String(DUR),'-vf','scale=1080:1920:flags=lanczos,eq=contrast=1.06:saturation=0.96:gamma=1.02,colorbalance=rs=.03:gs=.01:bs=-.03:rm=.02:bm=-.02,vignette=PI/5,fps=30,setpts=N/30/TB','-af',`aresample=async=1,afade=t=out:st=${CUT-0.4}:d=1.4`,'-c:v','libx264','-crf','16','-preset','fast','-c:a','aac','-b:a','192k','out/_base.mp4']);
execFileSync('ffmpeg',['-y','-loglevel','error','-i','out/_base.mp4','-framerate',String(FPS),'-i',`${dir}/f%04d.png`,'-filter_complex','[0:v][1:v]overlay=0:0,format=yuv420p[out]','-map','[out]','-map','0:a','-c:v','libx264','-crf','18','-preset','medium','-c:a','copy','-movflags','+faststart','-t',String(DUR),OUT]);
console.log('ok',OUT)})();
