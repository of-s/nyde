const ot=require('opentype.js'),fs=require('fs');
const F=p=>ot.parse(fs.readFileSync(p).buffer.slice(0));
const FS='node_modules/@fontsource/';
const serif=F(FS+'cormorant-garamond/files/cormorant-garamond-latin-500-normal.woff');
const script=F(FS+'mrs-saint-delafield/files/mrs-saint-delafield-latin-400-normal.woff');
const jost=F(FS+'jost/files/jost-latin-400-normal.woff');
const r=n=>Math.round(n*10)/10;
const pd=p=>p.commands.map(c=>c.type==='Z'?'Z':c.type==='Q'?`Q${r(c.x1)} ${r(c.y1)} ${r(c.x)} ${r(c.y)}`:c.type==='C'?`C${r(c.x1)} ${r(c.y1)} ${r(c.x2)} ${r(c.y2)} ${r(c.x)} ${r(c.y)}`:`${c.type}${r(c.x)} ${r(c.y)}`).join('');
function txt(font,s,x,y,size,ls=0){ // returns {d,bb}
  if(!ls){const p=font.getPath(s,x,y,size);return {d:pd(p),bb:p.getBoundingBox()}}
  let d='',cx=x,bb={x1:1e9,y1:1e9,x2:-1e9,y2:-1e9};
  for(const ch of s){const g=font.charToGlyph(ch);const p=g.getPath(cx,y,size);d+=pd(p);const b=p.getBoundingBox();if(ch!==' '){bb.x1=Math.min(bb.x1,b.x1);bb.y1=Math.min(bb.y1,b.y1);bb.x2=Math.max(bb.x2,b.x2);bb.y2=Math.max(bb.y2,b.y2)}cx+=g.advanceWidth*size/font.unitsPerEm+ls}
  return {d,bb};
}
// cubic bezier helpers
const bz=(p,t)=>{const u=1-t;return [u*u*u*p[0][0]+3*u*u*t*p[1][0]+3*u*t*t*p[2][0]+t*t*t*p[3][0],u*u*u*p[0][1]+3*u*u*t*p[1][1]+3*u*t*t*p[2][1]+t*t*t*p[3][1]]};
function chain(segs){return t=>{const n=segs.length;let i=Math.min(n-1,Math.floor(t*n));return bz(segs[i],t*n-i)}}
function tapered(fn,wfn,N=240){const L=[],R=[];for(let i=0;i<=N;i++){const t=i/N,a=fn(t),b=fn(Math.min(1,t+1e-3)),c=fn(Math.max(0,t-1e-3));let dx=b[0]-c[0],dy=b[1]-c[1];const l=Math.hypot(dx,dy)||1;const nx=-dy/l,ny=dx/l,w=wfn(t)/2;L.push([a[0]+nx*w,a[1]+ny*w]);R.push([a[0]-nx*w,a[1]-ny*w])}
 const pts=L.concat(R.reverse());return 'M'+pts.map(p=>r(p[0])+' '+r(p[1])).join('L')+'Z'}
// seeded rand
function rng(s){return()=>{s=(s*16807)%2147483647;return (s-1)/2147483646}}

const P={mx:478}; // M offset
function symbol(o={}){
  const mx=o.mx??P.mx;
  const N=txt(serif,'N',0,0,1000), M=txt(serif,'M',mx,0,1000);
  // swoosh centerline: start low-left, rise, sweep right, curl up at outer corner
  const segs=[
    [[330,110],[400,30],[480,-40],[610,-70]],
    [[610,-70],[760,-100],[880,-50],[1010,-75]],
    [[1010,-75],[1130,-95],[1210,-160],[1290,-300]],
  ];
  const f=chain(segs);
  const sw=tapered(f,t=>{ if(t<.15)return 1.5+t/.15*15; if(t>.85)return 1.5+(1-t)/.15*15; return 16.5+Math.sin((t-.15)/.7*Math.PI)*9});
  const R=rng(o.seed??11);let lash='';const strands=[];
  const n=o.n??320, t0=.42, t1=.985;
  for(let i=0;i<n;i++){
    const t=t0+(t1-t0)*Math.pow(R(),.75);
    const a=f(t),b=f(t+.002);let dx=b[0]-a[0],dy=b[1]-a[1];const l=Math.hypot(dx,dy);dx/=l;dy/=l;
    const nx=-dy,ny=dx;
    const k=(t-t0)/(t1-t0);
    const len=(90+Math.sin(Math.min(1,k*1.15)*Math.PI*0.62)*210)*(0.7+R()*0.4)*(1-0.3*k*k);
    const ang=(0.45+k*0.55+(R()-.5)*0.4);
    const ux=nx*Math.cos(ang)+dx*Math.sin(ang), uy=ny*Math.cos(ang)+dy*Math.sin(ang);
    const curl=(0.06+R()*0.12)*len;
    const ex=a[0]+ux*len, ey=a[1]+uy*len-curl;
    const cx=a[0]+ux*len*0.55, cy=a[1]+uy*len*0.55+curl*0.15;
    const w0=3.8+R()*2.8;strands.push([a[0],a[1],dx,dy,len,ang,curl,w0,k]);
    const q=t2=>{const u=1-t2;return [u*u*a[0]+2*u*t2*cx+t2*t2*ex,u*u*a[1]+2*u*t2*cy+t2*t2*ey]};
    lash+=tapered(q,t2=>w0*Math.pow(1-t2,1.2)+0.3,20);
  }
  return {N:N.d,M:M.d,sw,lash,strands,bb:{x1:0,y1:-640,x2:1400,y2:400}};
}
module.exports={serif,script,jost,txt,symbol,tapered,chain,rng,r};
if(require.main===module){
  const s=symbol();
  const svg=`<svg xmlns="http://www.w3.org/2000/svg" viewBox="-60 -720 1560 1160" width="1200"><rect x="-60" y="-720" width="1560" height="1160" fill="#fff"/><g fill="#2a2a2c"><path d="${s.N}"/><path d="${s.M}"/><path d="${s.lash}" fill="#111"/><path d="${s.sw}" fill="#8a8a8e"/></g></svg>`;
  fs.writeFileSync('sym.svg',svg);
}
