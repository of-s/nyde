const {chromium}=require('playwright'),path=require('path'),fs=require('fs'),{spawn,execFileSync}=require('child_process');
const {fontCss,K}=require('./common.js');
const BG=i=>'file://'+path.resolve(`out/acelera/escuro/bg_${String(i).padStart(2,'0')}.png`);
const html=`<html><head>${fontCss}<style>*{margin:0}body{background:#000}</style></head><body><canvas id="cv" width="1080" height="1920"></canvas>
<script>
const W=1080,H=1920,cv=document.getElementById('cv'),x=cv.getContext('2d');
const INK='#1A1A1B',BONE='#F7F6F3',GOLD='#C6A867',GOLDL='#E6CF97',MIST='#ECEBE8';
const cl=v=>Math.max(0,Math.min(1,v)),seg=(t,a,b)=>cl((t-a)/(b-a)),eo=p=>1-Math.pow(1-p,3),eio=p=>p<.5?4*p*p*p:1-Math.pow(-2*p+2,3)/2;
const SER="'Cormorant Garamond'",SANS="Jost";
const img=s=>{const i=new Image();i.src=s;return i};
const BGS=[${[1,2,4,8,10].map(i=>`img('${BG(i)}')`).join(',')}];const MONO=img('${K('monograma-branco.png')}');const LOGO=img('${K('logo-principal-para-fundo-escuro.png')}');
let PTS=[];const EVENTS=[];
// --- timeline
const W1=['Seu','olhar','merece','cuidado.'],T1=W1.map((_,i)=>.35+.78*i);
const P2=[['Cada fio','no lugar certo.'],['Leve,','natural,'],['feito para','durar.'],['Do seu jeito,','para o seu olhar.']],T2=3.6,HP=1.15;
const T3=T2+HP*3+.35,T4=T3+.85,T5=T4+3.2,SV=['Volume Brasileiro','Volume Fox','Volume Glamour','Lash Lifting','Mega Volume'],CUT=.5,T6=T5+SV.length*CUT,T7=T6+2.3,END=T7+2.9;
T1.forEach(t=>EVENTS.push(['bounce',t]));for(let k=0;k<3;k++)EVENTS.push(['swing',T2+HP*(k+.5)]);EVENTS.push(['fan',T3]);EVENTS.push(['lamp',T4+.6]);
SV.forEach((_,i)=>EVENTS.push(['cut',T5+i*CUT]));EVENTS.push(['particles',T6]);EVENTS.push(['riser',T7-1.3]);EVENTS.push(['impact',T7]);
window.META={END,EVENTS};
function ball(px,py,r,c=GOLD,sq=0){x.save();x.translate(px,py);x.scale(1+sq,1-sq);x.beginPath();x.arc(0,0,r,0,7);const g=x.createRadialGradient(-r*.35,-r*.35,r*.1,0,0,r);g.addColorStop(0,GOLDL);g.addColorStop(1,c);x.fillStyle=g;x.fill();x.restore()}
function txt(s,px,py,size,c,font=SER,style='',align='center',ls=0){x.font=style+' '+size+'px '+font;x.fillStyle=c;x.textAlign=align;x.textBaseline='alphabetic';if(ls){x.letterSpacing=ls+'px'}else x.letterSpacing='0px';x.fillText(s,px,py)}
function part1(t){const i=Math.max(0,T1.filter(v=>t>=v).length-1);const dark=i%2===0;x.fillStyle=t<T1[0]?INK:(dark?INK:BONE);x.fillRect(0,0,W,H);
 const fg=dark||t<T1[0]?BONE:INK;
 if(t>=T1[0]){const w=W1[i];const p=eo(seg(t,T1[i],T1[i]+.25));x.save();x.translate(540,1010);x.scale(.85+.15*p,.85+.15*p);x.globalAlpha=p;txt(w,0,0,i===3?170:190,fg,SER,i===3?'italic 400':'400');x.restore()}
 // ball path
 const land=k=>{x.font=(k===3?'italic 400 170px ':'400 190px ')+SER;const w=x.measureText(W1[k]).width;return [540+w/2-30,1010-125]};
 let k=T1.findIndex(v=>t<v);if(k===-1)k=W1.length;let bx,by,sq=0;
 if(k===0){const [lx,ly]=land(0);const p=seg(t,0,T1[0]);bx=lx;by=-60+(ly+60)*p*p}
 else if(k<W1.length){const a=T1[k-1],b=T1[k];const p=(t-a)/(b-a);const [x0,y0]=land(k-1),[x1,y1]=land(k);bx=x0+(x1-x0)*p;by=y0+(y1-y0)*p-520*4*p*(1-p);sq=Math.max(0,.25-(t-a)*2.5)}
 else{const a=T1[3];const p=(t-a);const [x0,y0]=land(3);bx=x0+p*300;by=y0-520*p*2+1300*p*p;sq=Math.max(0,.25-p*2.5)}
 ball(bx,by-26,26,GOLD,sq)}
function part2(t){x.fillStyle=BONE;x.fillRect(0,0,W,H);const q=(t-T2)/HP;const A=.62;const th=-A*Math.cos(Math.PI*Math.min(q,3));const L=1180,px=540,py=-60;const bx=px+L*Math.sin(th),by=py+L*Math.cos(th);
 const k=Math.min(2,Math.floor(Math.max(0,q)));const p=q-k;const right=k%2===0; // moving right on even
 const draw=(ph,a=1)=>{x.globalAlpha=a;txt(ph[0],540,1030,128,INK,SER,'400');txt(ph[1],540,1190,128,INK,SER,'italic 400');x.globalAlpha=1};
 if(q>=3){draw(P2[3])}else{const a=eo(seg(t,T2,T2+.4));
  x.save();x.beginPath();right?x.rect(bx,0,W,H):x.rect(0,0,bx,H);x.clip();draw(P2[k],k===0?a:1);x.restore();
  x.save();x.beginPath();right?x.rect(0,0,bx,H):x.rect(bx,0,W,H);x.clip();if(p>0)draw(P2[k+1]);x.restore()}
 x.strokeStyle='#9A9994';x.lineWidth=2;x.beginPath();x.moveTo(px,0);x.lineTo(bx,by);x.stroke();ball(bx,by,62)}
function part3(t){part2(T3);const p=eio(seg(t,T3,T3+.75));const n=9;x.fillStyle=INK;for(let i=0;i<n;i++){const s=Math.PI+i*Math.PI/n,pp=cl(p*1.6-i*.07);if(pp<=0)continue;x.beginPath();x.moveTo(540,H+40);x.arc(540,H+40,2400,s,s+Math.PI/n*pp+.002);x.closePath();x.fill()}}
function part4(t){x.fillStyle=INK;x.fillRect(0,0,W,H);const drop=eo(seg(t,T4,T4+.55));const ly=-80+(470+80)*drop;
 x.strokeStyle='#5c5c60';x.lineWidth=2;x.beginPath();x.moveTo(540,0);x.lineTo(540,ly-70);x.stroke();
 x.fillStyle='#3A3A3D';x.beginPath();x.moveTo(500,ly-40);x.lineTo(580,ly-40);x.lineTo(565,ly-78);x.lineTo(515,ly-78);x.closePath();x.fill();
 const on=seg(t,T4+.6,T4+.75);const cone=eo(seg(t,T4+.6,T4+1.3));
 if(on>0){const g=x.createRadialGradient(540,ly,10,540,ly,90);g.addColorStop(0,'rgba(255,236,190,'+(.55*on)+')');g.addColorStop(1,'rgba(255,236,190,0)');x.fillStyle=g;x.fillRect(400,ly-140,280,280)}
 ball(540,ly,40,on>0?'#E6CF97':GOLD);
 if(cone>0){const half=Math.tan(.6*cone)*1500;x.save();x.beginPath();x.moveTo(540,ly+20);x.lineTo(540-half,H+200);x.lineTo(540+half,H+200);x.closePath();
  const g=x.createLinearGradient(0,ly,0,H);g.addColorStop(0,'rgba(255,240,205,.22)');g.addColorStop(1,'rgba(255,240,205,.05)');x.fillStyle=g;x.fill();x.clip();
  txt('Seu olhar,',540,1080,132,BONE,SER,'400');txt('desenhado',540,1230,132,BONE,SER,'400');txt('com cuidado.',540,1380,132,GOLDL,SER,'italic 400');x.restore()}}
function part5(t){const i=Math.min(SV.length-1,Math.floor((t-T5)/CUT));const p=(t-T5-i*CUT)/CUT;const im=BGS[i%BGS.length];const z=1.08-.08*eo(p);
 x.drawImage(im,(W-W*z)/2,(H-H*z)/2,W*z,H*z);x.fillStyle='rgba(0,0,0,.25)';x.fillRect(0,0,W,H);
 const s=SV[i];const a=eo(seg(p,0,.25));x.globalAlpha=a;txt(s.toUpperCase(),540,990,s.length>14?50:60,BONE,SANS,'400','center',18);x.globalAlpha=1}
function part6(t){x.fillStyle=INK;x.fillRect(0,0,W,H);const p=seg(t,T6,T6+1.6);
 for(let i=0;i<PTS.length;i++){const P=PTS[i];const q=eio(cl(p*1.5-P.d*.5));const px=P.sx+(P.tx-P.sx)*q,py=P.sy+(P.ty-P.sy)*q;x.fillStyle=P.c;x.globalAlpha=.35+.65*q;x.fillRect(px-1.6,py-1.6,3.2,3.2)}x.globalAlpha=1;
 const f=seg(t,T6+1.5,T6+2.1);if(f>0){x.globalAlpha=f;const w=720,h=w*MONO.height/MONO.width;x.drawImage(MONO,(W-w)/2,860-h/2,w,h);x.globalAlpha=1}}
function part7(t){const g=x.createRadialGradient(540,860,50,540,960,1300);g.addColorStop(0,'#2E2E31');g.addColorStop(1,'#232325');x.fillStyle=g;x.fillRect(0,0,W,H);
 const p=eo(seg(t,T7,T7+.8));const w=760*(1.04-.04*p),h=w*LOGO.height/LOGO.width;x.globalAlpha=p;x.drawImage(LOGO,(W-w)/2,880-h/2,w,h);
 const q=eo(seg(t,T7+.8,T7+1.5));x.globalAlpha=q;txt('@LASH_MATOS  ·  (21) 98802-3290',540,1560,26,GOLD,SANS,'400','center',6);x.globalAlpha=1;
 const fl=1-seg(t,T7,T7+.25);if(fl>0){x.fillStyle='rgba(255,255,255,'+(fl*.8)+')';x.fillRect(0,0,W,H)}}
function frame(t){if(t<T2)part1(t);else if(t<T3)part2(t);else if(t<T4)part3(t);else if(t<T5)part4(t);else if(t<T6)part5(t);else if(t<T7)part6(t);else part7(t)}
async function prep(){await document.fonts.load('400 100px "Cormorant Garamond"');await document.fonts.load('italic 400 100px "Cormorant Garamond"');await document.fonts.load('400 40px Jost');
 await Promise.all([...BGS,MONO,LOGO].map(i=>i.decode()));
 const oc=document.createElement('canvas');const w=720,h=Math.round(w*MONO.height/MONO.width);oc.width=w;oc.height=h;const o=oc.getContext('2d');o.drawImage(MONO,0,0,w,h);const d=o.getImageData(0,0,w,h).data;
 let s=11;const R=()=>{s=(s*16807)%2147483647;return s/2147483647};
 for(let yy=0;yy<h;yy+=5)for(let xx=0;xx<w;xx+=5){if(d[(yy*w+xx)*4+3]>140){const a=R()*6.283,rr=600+R()*900;PTS.push({tx:(W-w)/2+xx,ty:860-h/2+yy,sx:540+Math.cos(a)*rr,sy:960+Math.sin(a)*rr*1.4,d:R(),c:R()<.12?GOLD:(R()<.5?'#ECEBE8':'#BDBDC1')})}}
 return PTS.length}
</script></body></html>`;
(async()=>{fs.mkdirSync('out/reels-identidade',{recursive:true});fs.writeFileSync('out/_k.html',html);const b=await chromium.launch({args:['--allow-file-access-from-files']});const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+path.resolve('out/_k.html'));const n=await p.evaluate(()=>prep());const meta=await p.evaluate(()=>window.META);console.log('pts',n,'dur',meta.END.toFixed(2));
fs.writeFileSync('out/k_events.json',JSON.stringify(meta));
const only=process.argv[2];if(only==='check'){for(const t of (process.argv[3]||'1').split(',').map(Number)){await p.evaluate(t=>frame(t),t);await p.screenshot({path:`kchk_${t}.jpg`,type:'jpeg',quality:70,clip:{x:0,y:0,width:1080,height:1920}})}await b.close();return}
const FPS=30,N=Math.round(meta.END*FPS);const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','out/_k.mp4']);
for(let i=0;i<N;i++){await p.evaluate(t=>frame(t),i/FPS);const buf=await p.screenshot({type:'jpeg',quality:93});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('video ok')})();
