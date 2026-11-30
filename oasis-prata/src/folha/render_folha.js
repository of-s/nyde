const {chromium}=require('playwright');const path=require('path');
const J=[['n1'],['n2'],['n3'],['n4'],['n5'],['n6'],['n7'],['n8'],['n9'],['st1',1080,1920],['st2',1080,1920],['st3',1080,1920],['logo'],['significado'],['versiculo'],['dona'],['cores'],['obrigada'],['pecas'],['padrao'],['circular'],['storyVerso',1080,1920],['storyContato',1080,1920],['cartaoFrente',1063,591],['cartaoVerso',1063,591],['cartaoObrigada',1063,591],['empilhada',1600,700,1],['circularPNG',1400,1400,1]];
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});
for(const [k,w=1080,h=1350,tr] of J){const p=await b.newPage({viewport:{width:w,height:h}});await p.goto('file://'+path.resolve(__dirname,'folha.html')+`?s=${k}&w=${w}&h=${h}`);
await p.evaluate(()=>document.fonts.ready);await p.waitForFunction(()=>[...document.images].every(i=>i.complete));await p.waitForTimeout(300);
await p.screenshot({path:path.resolve(__dirname,'out',`f-${k}.${tr?'png':'jpg'}`),type:tr?'png':'jpeg',quality:tr?undefined:92,omitBackground:!!tr});await p.close();}
await b.close();console.log('ok')})();
