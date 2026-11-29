// gera em alta qualidade só as cenas usadas no case
process.env.HQ='1';
const Module=require('module');const A=require('./anim.js');const orig=A.renderAll;
A.renderAll=(sc,only,dir)=>orig(sc,only,'out/hqsrc');
const which=process.argv[2];
if(which==='cilios'){process.argv=[process.argv[0],'cilios.js','movimento-cilios-escuro-4x5'];require('./cilios.js')}
else {process.argv=[process.argv[0],'motion.js','4x5','movimento-selo-4x5'];require('./motion.js')}
