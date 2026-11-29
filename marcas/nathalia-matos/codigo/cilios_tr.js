const B=require('./brand.js'),A=require('./anim.js');const {S,T,star,DEFS,SX1,SX2,SY2,C}=B;
const SYMC=(SX1+SX2)/2;const VB=[SYMC-800,-745,1600,SY2+1385];
const ST=S.strands.map(s=>s.map(v=>Math.round(v*1000)/1000));
function svg(th){const t=T[th];const n=B.nameG(th,SYMC,SY2+300,1180),tg=B.tagG(th,SYMC,SY2+470,52,true,190);
 return `<svg viewBox="${VB.join(' ')}" style="width:100%;display:block;overflow:visible" xmlns="http://www.w3.org/2000/svg">${DEFS.replace('</defs>',`
 <linearGradient id="fd" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff"/><stop offset=".9" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
 <mask id="mSw" maskUnits="userSpaceOnUse"><rect id="rSw" x="300" y="-800" width="0" height="1400" fill="url(#fd)"/></mask>
 <mask id="mNm" maskUnits="userSpaceOnUse"><rect id="rNm" x="${SYMC-700}" y="${SY2}" width="0" height="600" fill="url(#fd)"/></mask>
 <radialGradient id="glow"><stop offset="0" stop-color="${th==='branco_ouro'?'#E6CF97':'#C6A867'}" stop-opacity=".35"/><stop offset="1" stop-color="#C6A867" stop-opacity="0"/></radialGradient></defs>`)}
 <g id="cam">
 <ellipse id="gl" cx="1000" cy="-60" rx="520" ry="260" fill="url(#glow)" opacity="0"/>
 <g id="gN"><path fill="${t.letters}" d="${S.N}"/></g><g id="gM"><path fill="${t.letters}" d="${S.M}"/></g>
 <path id="lash" fill="${t.lash}" d=""/>
 <g mask="url(#mSw)"><path fill="${t.sw}" d="${S.sw}"/></g>
 <g id="s1" style="transform-box:fill-box;transform-origin:center"><path fill="${t.star}" d="${star(470,120,28)}"/></g>
 <g id="s2" style="transform-box:fill-box;transform-origin:center"><path fill="${t.star}" d="${star(510,165,15)}"/></g></g>
 <g mask="url(#mNm)">${n.g}</g><g id="tg">${tg.g}</g>
 <g id="s3" style="transform-box:fill-box;transform-origin:center"><path fill="${t.star}" d="${star(SYMC,SY2+565,24,.17)}"/></g></svg>`}
const JS=`const ST=${JSON.stringify(ST)};
function strand(s,g,o){const [ax,ay,dx,dy,len,ang,curl,w0,k]=s;if(g<=0)return '';const nx=-dy,ny=dx;
 const angC=-0.55+0.15*k,curlC=-curl*0.8;const a=angC+(ang-angC)*o,c=(curlC+(curl-curlC)*o)*g,L=len*g*(0.8+0.2*o);
 const ux=nx*Math.cos(a)+dx*Math.sin(a),uy=ny*Math.cos(a)+dy*Math.sin(a);
 const ex=ax+ux*L,ey=ay+uy*L-c,cx=ax+ux*L*.55,cy=ay+uy*L*.55+c*.15;const W=w0*Math.min(1,.4+g*.8);
 const N=12,Lp=[],Rp=[];for(let i=0;i<=N;i++){const t=i/N,u=1-t;const px=u*u*ax+2*u*t*cx+t*t*ex,py=u*u*ay+2*u*t*cy+t*t*ey;
  const tx=2*u*(cx-ax)+2*t*(ex-cx),ty=2*u*(cy-ay)+2*t*(ey-cy);const l=Math.hypot(tx,ty)||1;const w=(W*Math.pow(1-t,1.2)+.3)/2;
  Lp.push((px-ty/l*w).toFixed(1)+' '+(py+tx/l*w).toFixed(1));Rp.push((px+ty/l*w).toFixed(1)+' '+(py-tx/l*w).toFixed(1))}
 return 'M'+Lp.join('L')+'L'+Rp.reverse().join('L')+'Z'}
const J=ST.map((s,i)=>((i*7919)%97)/97);
function render(t){const $=i=>document.getElementById(i);
 $('rSw').setAttribute('width',1400*E.io(seg(t,.25,1.35)));
 const o=E.io(seg(t,2.5,3.7));let d='';ST.forEach((s,i)=>{const st=1.0+s[8]*1.25+J[i]*.35;const g=E.o(seg(t,st,st+.65));d+=strand(s,g,o)});$('lash').setAttribute('d',d);
 $('gl').setAttribute('opacity',(seg(t,2.6,3.4)*(1-seg(t,4,5)))*1);
 const z=1+0.75*(1-E.io(seg(t,3.2,4.7)));$('cam').setAttribute('transform','translate(1000 -100) scale('+z+') translate(-1000 100)');
 for(const [id,a] of [['gN',3.9],['gM',4.1]]){const p=E.o(seg(t,a,a+.9));const e=$(id);e.style.opacity=p;e.setAttribute('transform','translate(0 '+(50*(1-p))+')');e.style.filter='blur('+(8*(1-p))+'px)'}
 for(const [k,a] of [['s1',4.7],['s2',4.9],['s3',6.1]]){const p=E.o(seg(t,a,a+.6));const tw=t>a+.6?(.88+.12*Math.cos((t-a)*4)):1;$(k).style.transform='scale('+(p*tw)+') rotate('+(-90*(1-p))+'deg)';$(k).style.opacity=Math.min(1,p*3)}
 $('rNm').setAttribute('width',1500*seg(t,4.8,6.1));const q=E.o(seg(t,5.7,6.4));$('tg').style.opacity=q;$('tg').setAttribute('transform','translate(0 '+(14*(1-q))+')')}`;
function scenesTr(){const out=[];for(const [v,th] of [['claro','premium'],['escuro','branco_ouro']]){const W=1080,H=1080,lw=760;const h=lw*VB[3]/VB[2];out.push({name:'logo-animada-transparente-'+v,w:W,h:H,dur:7.5,html:`<div style="position:absolute;left:${(W-lw)/2}px;width:${lw}px;top:${(H-h)/2}px">${svg(th)}</div>`,js:JS})}return out}
const fs=require('fs'),path=require('path');(async()=>{const {chromium}=require('playwright'),{spawn}=require('child_process');const {fontCss,BASE}=require('./common.js');fs.mkdirSync('out/transparente',{recursive:true});const b=await chromium.launch();
for(const sc of scenesTr()){const p=await b.newPage({viewport:{width:sc.w,height:sc.h}});fs.writeFileSync('out/_tr.html',`<html><head>${fontCss}<style>${BASE}html,body{background:transparent!important}body{width:${sc.w}px;height:${sc.h}px;position:relative;overflow:hidden}</style></head><body>${sc.html}<script>${A.LOGOJS}${sc.js};render(0)</script></body></html>`);
 await p.goto('file://'+path.resolve('out/_tr.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
 const out=`out/transparente/nathalia-matos-${sc.name}.webm`;const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','png','-i','-','-c:v','libvpx-vp9','-pix_fmt','yuva420p','-b:v','4M','-auto-alt-ref','0',out]);
 for(let i=0;i<sc.dur*30;i++){await p.evaluate(t=>render(t),i/30);const buf=await p.screenshot({type:'png',omitBackground:true});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await p.evaluate(t=>render(t),sc.dur-.01);await p.screenshot({path:`out/transparente/_poster_${sc.name}.png`,omitBackground:true});console.log(sc.name);await p.close()}
await b.close()})();
