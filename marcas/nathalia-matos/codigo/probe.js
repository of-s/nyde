const ot=require('opentype.js');
const fs=require("fs");const f=ot.parse(fs.readFileSync('node_modules/@fontsource/cormorant-garamond/files/cormorant-garamond-latin-500-normal.woff'));
for(const c of 'NM'){const g=f.charToGlyph(c);const p=g.getPath(0,0,1000);console.log(c,g.advanceWidth,JSON.stringify(p.getBoundingBox()))}
console.log(f.unitsPerEm, f.ascender)
