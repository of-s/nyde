const {chromium}=require('playwright'),path=require('path'),fs=require('fs');const K=n=>'file://'+path.resolve('out/kit/nathalia-matos-'+n);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:700}});
fs.writeFileSync('out/_s.html',`<body style="margin:0;background:#fff;font:12px monospace;display:grid;grid-template-columns:repeat(4,auto);gap:18px;padding:20px;align-items:end">
<div>normal 180px<br><img src="${K('logo-principal-preto.png')}" style="width:180px"></div><div>reforçado 180px<br><img src="${K('logo-principal-reforcado-preto.png')}" style="width:180px"></div>
<div>normal horiz 220<br><img src="${K('logo-horizontal-preto.png')}" style="width:220px"></div><div>reforçado horiz 220<br><img src="${K('logo-horizontal-reforcado-preto.png')}" style="width:220px"></div>
<div>favicon 32 real<br><img src="${K('favicon-32.png')}" style="width:32px"></div><div>favicon 32 ampliado<br><img src="${K('favicon-32.png')}" style="width:160px;image-rendering:pixelated"></div>
<div>180<br><img src="${K('apple-touch-icon-180.png')}" style="width:90px"></div><div>redonda dourada<br><img src="${K('logo-redonda-dourada.png')}" style="width:160px"></div>
<div>redonda grafite<br><img src="${K('logo-redonda-grafite.png')}" style="width:160px"></div><div>branco no dourado<br><img src="${K('fundo-branco-no-dourado.png')}" style="width:220px"></div><div>grafite no dourado<br><img src="${K('fundo-grafite-no-dourado.png')}" style="width:220px"></div><div>dourado no grafite<br><img src="${K('fundo-dourado-no-grafite.png')}" style="width:220px"></div></body>`);
await p.goto('file://'+path.resolve('out/_s.html'));await p.waitForTimeout(500);await p.screenshot({path:'small.png',fullPage:true});await b.close()})()
