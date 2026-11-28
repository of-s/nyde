const PLAN=__PLAN__;
(function(){const MES=['Janeiro','Fevereiro','Março','Abril','Maio','Junho','Julho','Agosto','Setembro','Outubro','Novembro','Dezembro'];
const months=[[2026,11],[2027,0]];let mi=0;const now=new Date();const tk=String(now.getDate()).padStart(2,'0')+'/'+String(now.getMonth()+1).padStart(2,'0');
let sel=(PLAN.find(p=>p.k===tk)||PLAN[0]).k;if(PLAN.find(p=>p.k===sel).y===2027)mi=1;
const E=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const thumb=it=>it.t==='vid'?it.poster:'dl/'+it.f;
function grid(){const [y,m]=months[mi];document.getElementById('calm').textContent=MES[m]+' '+y;const first=new Date(y,m,1),start=new Date(y,m,1-first.getDay());let h='';
 for(let i=0;i<42;i++){const dt=new Date(start.getFullYear(),start.getMonth(),start.getDate()+i);if(i>=35&&dt.getMonth()!==m)break;const k=String(dt.getDate()).padStart(2,'0')+'/'+String(dt.getMonth()+1).padStart(2,'0');const p=PLAN.find(x=>x.k===k&&x.y===dt.getFullYear());
  if(!p){h+=`<span class="cd off"><b style="background:transparent;color:var(--mute)">${dt.getDate()}</b></span>`;continue}
  h+=`<button class="cd${k===sel?' sel':''}${k===tk?' today':''}" data-k="${k}" aria-label="Dia ${k}"><img src="${E(thumb(p.items[0]))}" alt="" loading="lazy"><b>${dt.getDate()}</b><span class="dots"><i class="d1"></i><i class="d2"></i><i class="d3"></i></span></button>`}
 document.getElementById('calg').innerHTML=h;document.querySelectorAll('.cd[data-k]').forEach(b=>b.onclick=()=>{sel=b.dataset.k;grid();day();document.getElementById('dia').scrollIntoView({behavior:'smooth',block:'nearest'})});
 document.getElementById('calp').disabled=mi===0;document.getElementById('caln').disabled=mi===months.length-1}
function day(){const p=PLAN.find(x=>x.k===sel);const dt=new Date(p.y,p.m,p.d);const wd=['Domingo','Segunda','Terça','Quarta','Quinta','Sexta','Sábado'][dt.getDay()];
 const kinds=['Feed','Stories','Extra'];
 document.getElementById('dia').innerHTML=`<div class="diah"><h3>${wd}, ${p.d} de ${MES[p.m].toLowerCase()}</h3><button class="dl gday" data-k="${p.k}">Salvar os 3 na galeria</button></div><div class="dg">${p.items.map((it,i)=>`<div class="di"><span class="lbl">${kinds[i]}${it.lab!==kinds[i]?' · '+E(it.lab):''}</span>${it.t==='vid'?`<video src="dl/${E(it.f)}" poster="${E(it.poster)}" controls playsinline preload="none"></video>`:`<img src="dl/${E(it.f)}" data-day="${i}" alt="">`}${it.cap?`<details><summary>Legenda</summary><textarea readonly rows="7" id="dcap${i}">${E(it.cap)}</textarea><button class="dl cpy" data-t="dcap${i}">Copiar legenda</button></details>`:''}${it.tip?`<p>${E(it.tip)}</p>`:''}<button class="dl" data-f="${E(it.f)}">↓ ${it.t==='vid'?'MP4':'JPG'}</button><a href="#${E(it.sec)}">ver na seção</a></div>`).join('')}</div>`;
 if(!window.claude)p.items.forEach(it=>getFile(it.f).catch(()=>{}));
 document.querySelectorAll('#dia img[data-day]').forEach(im=>im.onclick=()=>{const list=p.items.filter(x=>x.t==='img').map(x=>x.f);show(list.indexOf(p.items[+im.dataset.day].f),list)})}
document.getElementById('calp').onclick=()=>{if(mi>0){mi--;grid()}};document.getElementById('caln').onclick=()=>{if(mi<months.length-1){mi++;grid()}};
document.addEventListener('click',async e=>{const b=e.target.closest('.gday');if(!b)return;const p=PLAN.find(x=>x.k===b.dataset.k);const names=p.items.map(i=>i.f);
 if(window.claude){for(const n of names)await saveFile(n,b);return}
 const ready=names.every(n=>FC[n]);if(!ready){b.textContent='Preparando…';for(const n of names)await getFile(n)}const r=await toGallery(names.map(n=>FC[n]));
 if(r==='again'||(!ready&&r==='fail')){b.textContent='Toque de novo para salvar';return}if(r==='nos'){for(const n of names)aDown(n,FC[n])}b.textContent='Salvar os 3 na galeria'});
grid();day()})();
