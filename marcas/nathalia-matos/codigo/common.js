const path=require('path'),fs=require('fs');
const NM=path.resolve('node_modules/@fontsource');
const fontCss=`<link rel=stylesheet href="file://${NM}/jost/300.css"><link rel=stylesheet href="file://${NM}/jost/400.css"><link rel=stylesheet href="file://${NM}/jost/500.css"><link rel=stylesheet href="file://${NM}/cormorant-garamond/400.css"><link rel=stylesheet href="file://${NM}/cormorant-garamond/500.css"><link rel=stylesheet href="file://${NM}/cormorant-garamond/400-italic.css"><link rel=stylesheet href="file://${NM}/mrs-saint-delafield/400.css">`;
const K=p=>'file://'+path.resolve('out/kit/nathalia-matos-'+p);
const grain=(op=.06)=>`<svg style="position:absolute;inset:0;width:100%;height:100%;pointer-events:none;mix-blend-mode:multiply;opacity:${op}" xmlns="http://www.w3.org/2000/svg"><filter id="gr"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" stitchTiles="stitch"/><feColorMatrix values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 1 0"/></filter><rect width="100%" height="100%" filter="url(#gr)"/></svg>`;
const STAR=(c='#C6A867',s=20)=>`<svg width="${s}" height="${s}" viewBox="-10 -10 20 20" style="display:inline-block;vertical-align:middle"><path fill="${c}" d="M0 -10Q1.2 -1.2 10 0Q1.2 1.2 0 10Q-1.2 1.2 -10 0Q-1.2 -1.2 0 -10Z"/></svg>`;
const BASE=`*{box-sizing:border-box;margin:0;padding:0}body{font-family:Jost,sans-serif;-webkit-font-smoothing:antialiased}.lbl{text-transform:uppercase;letter-spacing:.32em;font-weight:400}`;
module.exports={fontCss,K,grain,STAR,BASE};
