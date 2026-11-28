const path=require('path');
exports.F=p=>'file://'+path.resolve(p);
exports.wall=(id,base,seed=3,freq=.55)=>`<filter id="${id}" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="${freq}" numOctaves="4" seed="${seed}" result="n"/><feDiffuseLighting in="n" lighting-color="${base}" surfaceScale="3.2" result="l"><feDistantLight azimuth="235" elevation="58"/></feDiffuseLighting><feComposite in="l" in2="SourceGraphic" operator="in"/></filter>`;
exports.SH=`<script>const ease=x=>x<0?0:x>1?1:1-Math.pow(1-x,3);const back=x=>{x=Math.max(0,Math.min(1,x));const c=1.70158;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};const cl=x=>Math.max(0,Math.min(1,x));</script>`;
