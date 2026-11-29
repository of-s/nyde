"""Atualiza o App da marca (index.html já gerado) para o padrão v5 da skill:
Início, 5 abas, "Tudo" primeiro, legenda com "+", zoom na tela cheia, grupos com contador e "+ ver todas", cor da marca."""
import sys
F = sys.argv[1]; h = open(F, encoding="utf-8").read()
def rep(a, b, n=1):
    global h
    assert a in h, "não achei: " + a[:80]
    h = h.replace(a, b, n)
CSS = r"""
:root{--marca:#89613A;--marca2:#B58B56;--cafe:#2B2118}
body{background:radial-gradient(120% 50% at 50% -8%,#FBF8F2 0%,rgba(251,248,242,0) 60%),linear-gradient(180deg,#F7F5F1,#F4F3F0 46%,#F1EEE8)}
.tabin{grid-template-columns:repeat(5,1fr)!important}.tabs a.on{color:var(--cafe)}.tabs a.on svg{stroke:var(--marca)}
.chip.on{background:var(--cafe);border-color:var(--cafe)}.grp h2 .ct{font:500 12px var(--body);letter-spacing:.14em;color:var(--marca2);margin-left:8px;vertical-align:middle}
.morebtn{display:block;margin:12px auto 0;border:1px solid var(--line);background:var(--paper);border-radius:99px;padding:9px 18px;font-size:13px;color:var(--marca)}
.vb .tx{display:-webkit-box;-webkit-line-clamp:3;-webkit-box-orient:vertical;max-height:none!important;overflow:hidden}.vb .tx.open{display:block;-webkit-line-clamp:unset}
.vm{touch-action:pinch-zoom pan-y}.vm img{touch-action:pinch-zoom;transition:transform .25s}.vm.z{overflow:auto;align-items:flex-start;justify-content:flex-start;touch-action:auto}.vm.z img{max-width:none;max-height:none;width:200%;transition:none}
/* início */
.ini{position:relative;min-height:calc(100vh - 160px);display:flex;flex-direction:column;padding:18px 4px 26px}
.ini::before{content:"";position:fixed;inset:0;z-index:-1;pointer-events:none;background:url(dl/pattern-tile.png) 0 0/150px 150px repeat;opacity:.05;-webkit-mask-image:linear-gradient(180deg,transparent 0%,transparent 44%,#000 60%,#000 86%,transparent 100%);mask-image:linear-gradient(180deg,transparent 0%,transparent 44%,#000 60%,#000 86%,transparent 100%)}
.ini .por{display:flex;flex-direction:column;align-items:center;gap:9px}.ini .por span{font-size:10.5px;letter-spacing:.34em;text-transform:uppercase;color:var(--mute)}.ini .por img{width:104px}
.ini .fio{width:36px;height:1px;margin:12px auto 0;background:linear-gradient(90deg,transparent,var(--marca2),transparent)}
.ini .her{display:flex;flex-direction:column;align-items:center;text-align:center;padding:14px 0 18px}
.ini .lw{position:relative;padding:14px;border-radius:50%}.ini .lw::before{content:"";position:absolute;inset:-14px;border-radius:50%;background:radial-gradient(closest-side,rgba(181,139,86,.22),rgba(181,139,86,0) 72%)}
.ini .lw::after{content:"";position:absolute;inset:4px;border-radius:50%;background:#F4F3F0;z-index:0}
.ini .lw img{position:relative;z-index:1;width:184px;filter:drop-shadow(0 12px 22px rgba(43,33,24,.22))}
.ini .bv{font:500 24px/1.2 var(--display);margin-top:18px;white-space:nowrap}.ini .bv i{font-style:italic;color:var(--marca)}
.ini .sb{font-size:13px;color:var(--mute);margin:8px auto 0;max-width:270px;line-height:1.5}
.ini .gd{display:grid;grid-template-columns:1fr 1fr;gap:13px;max-width:520px;width:100%;margin:6px auto 0}
.ini .bt{position:relative;border:1px solid var(--line);border-radius:18px;padding:17px 15px 16px;display:flex;flex-direction:column;gap:11px;text-decoration:none;color:var(--ink);overflow:hidden;background:linear-gradient(158deg,#fff,#FBFAF8 60%,#F5F2EC);box-shadow:0 8px 22px rgba(43,33,24,.07)}
.ini .bt::after{content:"";position:absolute;left:0;right:0;top:0;height:3px;background:linear-gradient(90deg,var(--cafe),var(--marca2))}
.ini .ic{width:42px;height:42px;border-radius:13px;display:flex;align-items:center;justify-content:center;background:linear-gradient(145deg,#B58B56,#89613A 55%,#59402B);box-shadow:0 5px 12px rgba(89,64,43,.3),inset 0 1px 0 rgba(255,255,255,.18)}
.ini .ic svg{width:22px;height:22px;fill:none;stroke:#FBF6EE;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round}
.ini .tt{font:600 20px/1 var(--display)}.ini .ds{font-size:11.5px;line-height:1.35;color:var(--mute)}
"""
rep("</style></head>", "</style></head>") if False else None
i = h.find('/* App do manual'); j = h.find('</style>', i); h = h[:j] + CSS + h[j:]
HOME = '<a href="#inicio" data-v="inicio"><svg viewBox="0 0 24 24"><path d="M3.5 11L12 4l8.5 7M6 9.5V20h12V9.5"/></svg><span>Início</span></a>\n'
rep('<a href="#agenda" data-v="agenda">', HOME + '<a href="#agenda" data-v="agenda">')
INI = r"""/* ---------- INÍCIO ---------- */
function inicio(){const ic={agenda:'<rect x="3" y="4.5" width="18" height="16" rx="2.5"/><path d="M3 9h18M8 2.5v4M16 2.5v4"/>',posts:'<rect x="3.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="3.5" width="7" height="7" rx="1.5"/><rect x="3.5" y="13.5" width="7" height="7" rx="1.5"/><rect x="13.5" y="13.5" width="7" height="7" rx="1.5"/>',videos:'<rect x="3" y="4.5" width="18" height="15" rx="2.5"/><path d="M10 9.2l5 2.8-5 2.8z"/>',marca:'<path d="M12 2.6l2.4 6.9H21l-5.3 4.2 2 6.9L12 16.8 6.3 20.6l2-6.9L3 9.5h6.6z"/>'};
 const B=[['agenda','Agenda','O que postar a cada dia, já com a legenda'],['posts','Posts','Todas as artes do feed e dos stories'],['videos','Vídeos','Reels com som e logo em movimento'],['marca','Marca','Logo, cores, fontes e papelaria']];
 app.innerHTML=`<section class="view wrap ini"><div class="por"><span>identidade criada por</span><img src="dl/nyde-logo-preto.svg" alt="NYDE Creative"></div><div class="fio"></div>
 <div class="her"><div class="lw"><img src="dl/penteadeiras-coutinho-logo-redonda-cafe.svg" alt="Penteadeiras Coutinho"></div><div class="bv">Bem-vinda à <i>sua marca</i></div><p class="sb">Tudo o que criamos para você, num lugar só. Toque para explorar.</p></div>
 <div class="gd">${B.map(([k,t,d])=>`<a class="bt" href="#${k}"><span class="ic"><svg viewBox="0 0 24 24">${ic[k]}</svg></span><span class="tt">${t}</span><span class="ds">${d}</span></a>`).join('')}</div></section>`}
"""
rep("/* ---------- AGENDA ---------- */", INI + "/* ---------- AGENDA ---------- */")
rep("const V={agenda,posts,videos,marca};", "const V={inicio,agenda,posts,videos,marca};")
rep("const v=(location.hash||'#agenda').slice(1);const f=V[v]||agenda;document.querySelectorAll('.tabs a').forEach(a=>a.classList.toggle('on',a.dataset.v===(V[v]?v:'agenda')));",
    "const v=(location.hash||'#inicio').slice(1);const f=V[v]||inicio;document.querySelectorAll('.tabs a').forEach(a=>a.classList.toggle('on',a.dataset.v===(V[v]?v:'inicio')));")
rep("const CATN={todos:'Todos',", "const CATN={todos:'Tudo',")
# posts: pílula marcada continua e clique não troca de aba
rep("app.querySelectorAll('[data-c]').forEach(b=>b.onclick=()=>{PF=b.dataset.c;posts()});", "app.querySelectorAll('[data-c]').forEach(b=>b.onclick=e=>{e.preventDefault();PF=b.dataset.c;const x=scrollY;posts();scrollTo(0,x)});")
# vídeos: filtros com Tudo, grupos vazios somem, contador e "+ ver todas"
a = h.find("function videos(){"); b = h.find("/* ---------- MARCA ---------- */")
old = h[a:b]; g0 = old.find("const G="); g1 = old.find("];", g0) + 2; G = old[g0:g1]
NEWV = "let VF='tudo';const OPEN={};\nfunction more(id,n){return n>8&&!OPEN[id]?`<button class=\"morebtn\" data-more=\"${id}\">+ ver todas (${n})</button>`:''}\n" + \
"function videos(){" + G + r"""
 const GG=G.filter(g=>DATA.vids.some(x=>x.c===g[0]));const show=GG.filter(g=>VF==='tudo'||g[0]===VF);
 app.innerHTML=`<section class="view wrap"><p class="eyb">Vídeos</p><h1 class="h1">Reels e <i>animações</i></h1>
 <div class="chips"><button class="chip${VF==='tudo'?' on':''}" data-vf="tudo">Tudo<small>${DATA.vids.length}</small></button>${GG.map(g=>`<button class="chip${VF===g[0]?' on':''}" data-vf="${g[0]}">${g[1]}<small>${DATA.vids.filter(x=>x.c===g[0]).length}</small></button>`).join('')}</div>
 ${show.map(([c,n,d])=>{const all=DATA.vids.filter(x=>x.c===c);const id='v-'+c;const l=(all.length>8&&!OPEN[id])?all.slice(0,6):all;return `<div class="grp"><h2>${n}<span class="ct">${all.length}</span></h2><p>${d}</p><div class="g2">${l.map((x,i)=>`<div><button class="th" style="aspect-ratio:${x.t==='img'?'1/1':(x.r||'9/16')};${x.dark?'background:#4a4a4e;padding:12%':''}" data-g="${c}" data-i="${i}"><img src="${E(thumbSrc(x)||'')}" alt="" loading="lazy" style="${x.dark?'object-fit:contain':''}">${x.t==='vid'?'<span class="play"></span>':''}</button><p class="cap1">${E(x.n)}</p></div>`).join('')}</div>${more(id,all.length)}</div>`}).join('')}</section>`;
 app.querySelectorAll('[data-vf]').forEach(b=>b.onclick=e=>{e.preventDefault();VF=b.dataset.vf;videos()});
 app.querySelectorAll('[data-more]').forEach(b=>b.onclick=e=>{e.preventDefault();OPEN[b.dataset.more]=1;const y=scrollY;videos();scrollTo(0,y)});
 app.querySelectorAll('.th').forEach(b=>b.onclick=()=>{const c=b.dataset.g;const l=DATA.vids.filter(x=>x.c===c).map(x=>({...x,meta:G.find(g=>g[0]===c)[1]}));openV(l,+b.dataset.i)})}
"""
h = h[:a] + NEWV + h[b:]
# marca: "Tudo" primeiro, contador e "+ ver todas"
rep("<div class=\"jump\">${[...M.map(s=>[s.id,s.n]),", "<div class=\"jump\">${[['topo','Tudo'],...M.map(s=>[s.id,s.n]),")
rep("`<a class=\"chip\" href=\"#marca\" data-j=\"${id}\">${n}</a>`", "`<a class=\"chip${id==='topo'?' on':''}\" href=\"#marca\" data-j=\"${id}\">${n}</a>`")
rep("${M.map((s,si)=>`<div class=\"grp\" id=\"m-${s.id}\"><h2>${s.n}</h2><p>${E(s.d)}</p><div class=\"kg\">${s.it.map((x,i)=>",
    "${M.map((s,si)=>`<div class=\"grp\" id=\"m-${s.id}\"><h2>${s.n}<span class=\"ct\">${s.it.length}</span></h2><p>${E(s.d)}</p><div class=\"kg\">${((s.it.length>8&&!OPEN['m-'+s.id])?s.it.slice(0,6):s.it).map((x,i)=>")
rep("<span>${E(x.n)}</span></button>`).join('')}</div></div>`).join('')}", "<span>${E(x.n)}</span></button>`).join('')}</div>${more('m-'+s.id,s.it.length)}</div>`).join('')}")
rep("app.querySelectorAll('[data-j]').forEach(a=>a.onclick=e=>{e.preventDefault();const t=document.getElementById('m-'+a.dataset.j);",
    "app.querySelectorAll('[data-more]').forEach(b=>b.onclick=e=>{e.preventDefault();OPEN[b.dataset.more]=1;const y=scrollY;marca();scrollTo(0,y)});\n app.querySelectorAll('[data-j]').forEach(a=>a.onclick=e=>{e.preventDefault();app.querySelectorAll('[data-j]').forEach(z=>z.classList.toggle('on',z===a));if(a.dataset.j==='topo'){scrollTo({top:0,behavior:'smooth'});return}const t=document.getElementById('m-'+a.dataset.j);")
# legenda com "+"
rep("${txt.length>180?'<button class=\"more\" id=\"vmore\">Ver legenda completa</button>':''}", "${txt.length>110||txt.split('\\n').length>3?'<button class=\"more\" id=\"vmore\">+ Ver legenda completa</button>':''}")
rep("if($('#vmore'))$('#vmore').onclick=e=>{$('#vtx').classList.add('open');e.currentTarget.remove()};",
    "if($('#vmore'))$('#vmore').onclick=e=>{const o=$('#vtx').classList.toggle('open');e.currentTarget.textContent=o?'Ver menos':'+ Ver legenda completa'};")
# zoom: duplo toque amplia, pinça liberada, arrastar só sem zoom e com um dedo
rep("let x0=null;const m=$('#vm');m.ontouchstart=e=>{x0=e.touches[0].clientX};m.ontouchend=e=>{if(x0===null||VL.length<2)return;",
    "let x0=null,lt=0;const m=$('#vm');const zt=()=>{if(m.querySelector('img'))m.classList.toggle('z')};m.ondblclick=zt;m.ontouchstart=e=>{if(e.touches.length>1||m.classList.contains('z')){x0=null;return}x0=e.touches[0].clientX};m.ontouchend=e=>{const n=Date.now();if(n-lt<300&&e.changedTouches.length===1){zt();lt=0;x0=null;return}lt=n;if(x0===null||VL.length<2||(window.visualViewport&&visualViewport.scale>1.05))return;")
open(F, "w", encoding="utf-8").write(h); print("ok")
