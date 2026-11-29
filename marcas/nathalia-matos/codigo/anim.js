const {chromium}=require('playwright'),path=require('path'),fs=require('fs'),{spawn}=require('child_process');
const B=require('./brand.js');const {fontCss,K,grain,STAR,BASE}=require('./common.js');
const {S,T,star,DEFS,SX1,SX2,SY2}=B;
const PP=n=>'file://'+path.resolve('out/papelaria/_trim_'+n+'.png');
const G='#232325',BONE='#F7F6F3',MIST='#ECEBE8',GOLD='#C6A867',GR='#3A3A3D',SIL='#8C8C91';
const SYMC=(SX1+SX2)/2;
// ---------- animated logo svg ----------
function logoSVG(th,{name=true,id='L'}={}){const t=T[th];
 const n=B.nameG(th,SYMC,SY2+300,1180),tg=B.tagG(th,SYMC,SY2+470,52,true,190);
 const vb=name?[SYMC-800,-745,1600,SY2+1385]:[-30,-700,SX2+60,SY2+760];
 const shine=th==='branco_ouro'?'#FFFFFF':'#FFFFFF';
 return `<svg id="${id}" xmlns="http://www.w3.org/2000/svg" viewBox="${vb.join(' ')}" style="width:100%;display:block;overflow:visible">${DEFS.replace('</defs>',`
 <linearGradient id="${id}shg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="${shine}" stop-opacity="0"/><stop offset=".5" stop-color="${shine}" stop-opacity=".85"/><stop offset="1" stop-color="${shine}" stop-opacity="0"/></linearGradient>
 <clipPath id="${id}cl"><path d="${S.N}${S.M}"/></clipPath>
 <linearGradient id="${id}fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff"/><stop offset=".85" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
 <mask id="${id}mSw" maskUnits="userSpaceOnUse"><rect id="${id}rSw" x="200" y="-800" width="0" height="1400" fill="url(#${id}fade)"/></mask>
 <mask id="${id}mLa" maskUnits="userSpaceOnUse"><rect id="${id}rLa" x="600" y="-800" width="0" height="1400" fill="url(#${id}fade)"/></mask>
 <mask id="${id}mNm" maskUnits="userSpaceOnUse"><rect id="${id}rNm" x="${SYMC-700}" y="${SY2}" width="0" height="600" fill="url(#${id}fade)"/></mask></defs>`)}
 <g id="${id}N"><path fill="${t.letters}" d="${S.N}"/></g><g id="${id}M"><path fill="${t.letters}" d="${S.M}"/></g>
 <g clip-path="url(#${id}cl)"><rect id="${id}sh" x="-600" y="-800" width="420" height="1200" fill="url(#${id}shg)" transform="skewX(-20)" opacity="0"/></g>
 <g mask="url(#${id}mLa)"><g id="${id}La"><path fill="${t.lash}" d="${S.lash}"/></g></g>
 <g mask="url(#${id}mSw)"><path fill="${t.sw}" d="${S.sw}"/></g>
 <g id="${id}s1" style="transform-box:fill-box;transform-origin:center"><path fill="${t.star}" d="${star(470,120,28)}"/></g>
 <g id="${id}s2" style="transform-box:fill-box;transform-origin:center"><path fill="${t.star}" d="${star(510,165,15)}"/></g>
 ${name?`<g mask="url(#${id}mNm)">${n.g}</g><g id="${id}tg">${tg.g}</g><g id="${id}s3" style="transform-box:fill-box;transform-origin:center"><path fill="${t.star}" d="${star(SYMC,SY2+565,24,.17)}"/></g>`:''}</svg>`}
// render code for logo, t0 = start offset, returns js function body
const LOGOJS=`
const E={o:x=>1-Math.pow(1-x,3),io:x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2};
const cl=x=>Math.max(0,Math.min(1,x));const seg=(t,a,b)=>cl((t-a)/(b-a));
function logo(id,t,loopShine){const $=s=>document.getElementById(id+s);if(!$('N'))return;
 const n=E.o(seg(t,.2,1.3)),m=E.o(seg(t,.45,1.55));
 $('N').style.opacity=n;$('N').setAttribute('transform','translate(0 '+(40*(1-n))+')');$('N').style.filter='blur('+(10*(1-n))+'px)';
 $('M').style.opacity=m;$('M').setAttribute('transform','translate(0 '+(40*(1-m))+')');$('M').style.filter='blur('+(10*(1-m))+'px)';
 const sw=E.io(seg(t,1.2,2.3));$('rSw').setAttribute('width',1300*sw);
 const la=E.io(seg(t,1.55,2.75));$('rLa').setAttribute('width',1100*la);
 $('La').setAttribute('transform','translate(0 '+(-25*(1-la))+')');
 for(const [k,a] of [['s1',2.5],['s2',2.7],['s3',4.4]]){const e=$(k);if(!e)continue;const p=seg(t,a,a+.6);const tw=t>a+.6?(.88+.12*Math.cos((t-a)*4.2)):1;e.style.transform='scale('+(E.o(p)*tw)+') rotate('+((1-E.o(p))*-90)+'deg)';e.style.opacity=cl(p*3)}
 if($('tg')){const nm=seg(t,2.5,3.9);$('rNm').setAttribute('width',1500*nm);
  const tg=E.o(seg(t,3.6,4.4));$('tg').style.opacity=tg;$('tg').setAttribute('transform','translate(0 '+(14*(1-tg))+')')}
 const sh=loopShine?((t%loopShine)/loopShine):seg(t,3.2,4.6);$('sh').setAttribute('x',-700+1900*sh);$('sh').setAttribute('opacity',sh>0&&sh<1?1:0);
}`;
// ---------- scenes ----------
const scenes=[
 {name:'abertura-logo-feed',w:1080,h:1350,dur:7,html:`<div style="position:absolute;inset:0;background:${BONE}"></div><div style="position:absolute;left:150px;right:150px;top:240px">${logoSVG('premium')}</div>
  <div id="cap" class="lbl" style="position:absolute;bottom:80px;left:0;right:0;text-align:center;font-size:16px;color:${SIL}">Nova identidade</div>`,
  js:`function render(t){logo('L',t);document.getElementById('cap').style.opacity=cl((t-4.8)/.8)}`},
 {name:'abertura-logo-stories',w:1080,h:1920,dur:7,html:`<div style="position:absolute;inset:0;background:radial-gradient(120% 70% at 50% 42%,#2E2E31,${G} 70%)"></div><div style="position:absolute;left:130px;right:130px;top:470px">${logoSVG('branco_ouro')}</div>
  <div id="cap" style="position:absolute;bottom:260px;left:0;right:0;text-align:center;color:${MIST}"><div class="lbl" style="font-size:18px;color:${GOLD}">Agende pelo direct</div><div style="font:300 26px Jost;margin-top:14px;color:#A9A8AD;letter-spacing:.06em">@lash_matos</div></div>`,
  js:`function render(t){logo('L',t);const c=E.o(seg(t,4.9,5.7));const e=document.getElementById('cap');e.style.opacity=c;e.style.transform='translateY('+(20*(1-c))+'px)'}`},
 {name:'monograma-loop',w:1080,h:1080,dur:6,loop:true,html:`<div style="position:absolute;inset:0;background:${G}"></div><div style="position:absolute;left:160px;right:160px;top:290px">${logoSVG('branco_ouro',{name:false})}</div>`,
  js:`function render(t){logo('L',10+t,3);const a=document.getElementById('Ls1'),b=document.getElementById('Ls2');a.style.transform='scale('+(.8+.2*Math.cos(t/6*2*Math.PI*2))+')';b.style.transform='scale('+(.75+.25*Math.cos(t/6*2*Math.PI*2+2))+')'}`},
 {name:'manifesto',w:1080,h:1350,dur:8,html:`<div style="position:absolute;inset:0;background:${G}"></div>
  <div style="position:absolute;inset:0;display:flex;flex-direction:column;justify-content:center;padding:0 110px;color:${MIST}">
  <div id="m0" class="lbl" style="font-size:16px;color:${GOLD};margin-bottom:40px">Manifesto</div>
  <div style="font:400 104px/1.04 'Cormorant Garamond'"><div style="overflow:hidden"><div id="m1">Seu olhar,</div></div><div style="overflow:hidden"><div id="m2">desenhado</div></div><div style="overflow:hidden;padding-bottom:8px"><div id="m3"><i>com cuidado.</i></div></div></div>
  <div id="m4" style="height:1px;background:${GOLD};margin:56px 0 36px;transform-origin:left;width:280px"></div>
  <div id="m5" style="font:300 28px/1.6 Jost;color:#A9A8AD;max-width:660px">Cada fio escolhido para o seu formato de olho. Leve, natural e feito para durar.</div></div>
  <div id="m6" style="position:absolute;bottom:90px;left:110px;right:110px;display:flex;justify-content:space-between;align-items:center"><img src="${K('monograma-para-fundo-escuro.svg')}" style="width:150px"><span class="lbl" style="font-size:15px;color:${SIL}">Nathalia Matos · Lash Design</span></div>`,
  js:`function render(t){const $=i=>document.getElementById(i);$('m0').style.opacity=E.o(seg(t,.2,1));
  ['m1','m2','m3'].forEach((k,i)=>{const p=E.o(seg(t,.5+i*.45,1.5+i*.45));$(k).style.transform='translateY('+(110*(1-p))+'%)'});
  $('m4').style.transform='scaleX('+E.io(seg(t,2.4,3.4))+')';const p5=E.o(seg(t,3,4));$('m5').style.opacity=p5;$('m5').style.transform='translateY('+(20*(1-p5))+'px)';
  $('m6').style.opacity=E.o(seg(t,4,5))}`},
 {name:'papelaria',w:1080,h:1350,dur:8,html:`<div style="position:absolute;inset:0;background:${MIST}"></div>
  <img id="c1" src="${PP('cartao-visita-frente')}" style="position:absolute;width:540px;left:70px;top:190px;box-shadow:0 2px 3px rgba(0,0,0,.18),0 18px 40px rgba(0,0,0,.22)">
  <img id="c2" src="${PP('cartao-fidelidade-verso')}" style="position:absolute;width:540px;left:470px;top:660px;box-shadow:0 2px 3px rgba(0,0,0,.18),0 18px 40px rgba(0,0,0,.22)">
  <img id="c3" src="${PP('cartao-cuidados-frente')}" style="position:absolute;width:320px;left:690px;top:130px;box-shadow:0 2px 3px rgba(0,0,0,.18),0 18px 40px rgba(0,0,0,.22)">
  <img id="c4" src="${PP('cartao-visita-verso')}" style="position:absolute;width:540px;left:80px;top:930px;box-shadow:0 2px 3px rgba(0,0,0,.18),0 18px 40px rgba(0,0,0,.22)">
  <div id="cap" style="position:absolute;bottom:70px;left:72px;right:72px;display:flex;justify-content:space-between;color:${SIL}" class="lbl"><span style="font-size:15px">Papelaria</span><span style="font-size:15px">Nathalia Matos</span></div>`,
  js:`function render(t){const C=[['c1',.2,-7,-60],['c3',.55,5,-40],['c2',.9,4,60],['c4',1.25,-3,70]];
  for(const [id,a,r,dx] of C){const p=E.o(seg(t,a,a+1.3));const f=Math.sin((t+a*3)*1.1)*6;const e=document.getElementById(id);
   e.style.opacity=cl(p*2);e.style.transform='translate('+(dx*(1-p))+'px,'+(160*(1-p)+f)+'px) rotate('+(r+(1-p)*r*2+Math.sin(t*.8+a)*.6)+'deg)'}
  document.getElementById('cap').style.opacity=E.o(seg(t,2.4,3.2))}`},
 {name:'agenda-aberta-stories',w:1080,h:1920,dur:8,html:`<div style="position:absolute;inset:0;background:${BONE}"></div>
  <div style="position:absolute;left:220px;right:220px;top:330px">${logoSVG('premium',{name:false})}</div>
  <div style="position:absolute;left:0;right:0;top:860px;text-align:center;color:${GR}">
   <div id="a1" class="lbl" style="font-size:20px;color:${SIL}">Nathalia Matos · Lash Design</div>
   <div style="font:400 150px/1 'Cormorant Garamond';margin-top:40px;overflow:hidden;padding-bottom:10px"><div id="a2">Agenda</div></div>
   <div style="font:400 italic 150px/1 'Cormorant Garamond';overflow:hidden;padding-bottom:20px"><div id="a3">aberta</div></div>
   <div id="a4" style="font:300 32px/1.6 Jost;color:#5C5B5F;margin-top:40px">Extensão de cílios · Lash lifting<br>Manutenção</div>
   <div id="a5" style="display:inline-block;margin-top:70px;border:1px solid ${GR};padding:26px 48px" class="lbl"><span style="font-size:20px">Agende pelo WhatsApp</span></div>
   <div id="a6" style="font:300 28px Jost;margin-top:28px;letter-spacing:.06em;color:#5C5B5F">(21) 98802-3290</div></div>`,
  js:`function render(t){logo('L',t*1.1);const $=i=>document.getElementById(i);$('a1').style.opacity=E.o(seg(t,2.2,3));
  $('a2').style.transform='translateY('+(110*(1-E.o(seg(t,2.6,3.6))))+'%)';$('a3').style.transform='translateY('+(110*(1-E.o(seg(t,2.9,3.9))))+'%)';
  for(const [k,a] of [['a4',3.7],['a5',4.2],['a6',4.5]]){const p=E.o(seg(t,a,a+.8));$(k).style.opacity=p;$(k).style.transform='translateY('+(20*(1-p))+'px)'}
  const pulse=t>5.5?(1+.025*Math.sin((t-5.5)*3.2)):1;$('a5').style.transform+=' scale('+pulse+')'}`},
];
async function renderAll(scenes,only,outDir='out/animadas'){fs.mkdirSync(outDir,{recursive:true});const FPS=30;
const b=await chromium.launch();
for(const sc of scenes){if(only&&sc.name!==only)continue;const p=await b.newPage({viewport:{width:sc.w,height:sc.h}});
 fs.writeFileSync('out/_a.html',`<html><head>${fontCss}<style>${BASE}body{width:${sc.w}px;height:${sc.h}px;position:relative;overflow:hidden}</style></head><body>${sc.html}${sc.noGrain?"":grain(.05)}<script>${LOGOJS}${sc.js};render(0)</script></body></html>`);
 await p.goto('file://'+path.resolve('out/_a.html'));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
 const out=`${outDir}/nathalia-matos-${sc.name}.mp4`;
 const HQ=process.env.HQ==='1';const ff=spawn('ffmpeg',HQ?['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','png','-i','-','-vf','noise=alls=3:allf=t,format=yuv420p','-c:v','libx264','-preset','slow','-crf','12','-profile:v','high','-level','4.2','-x264-params','aq-mode=3:deblock=-1,-1','-maxrate','16M','-bufsize','24M','-movflags','+faststart',out]:['-y','-loglevel','error','-f','image2pipe','-framerate',String(FPS),'-c:v','mjpeg','-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-preset','medium','-movflags','+faststart',out]);
 const N=sc.dur*FPS;for(let i=0;i<N;i++){await p.evaluate(t=>render(t),i/FPS);const buf=await p.screenshot(process.env.HQ==='1'?{type:'png'}:{type:'jpeg',quality:94});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r))}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));
 await p.evaluate(t=>render(t),sc.dur-0.01);await p.screenshot({path:`${outDir}/_poster_${sc.name}.jpg`,type:'jpeg',quality:88});
 console.log(sc.name,'ok');await p.close()}
await b.close()}
module.exports={logoSVG,LOGOJS,renderAll,G,BONE,MIST,GOLD,GR,SIL};
if(require.main===module)renderAll(scenes,process.argv[2]);
