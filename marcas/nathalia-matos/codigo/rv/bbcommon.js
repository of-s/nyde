const path=require('path');const F=p=>'file://'+path.resolve(p);const L=n=>F('out/kit/nathalia-matos-'+n);
const OSSO='#F2F1ED',INK='#232325',MU='#7A7A80',GOLD='#B39250';
const SB='linear-gradient(135deg,#9A9AA0 0%,#E9E9EC 35%,#C4C4C8 55%,#F4F4F6 72%,#A3A3A8 100%)';
const head=(n,dark)=>`<div class="lbl" style="position:absolute;top:58px;left:64px;right:64px;display:flex;justify-content:space-between;font-size:16px;color:${dark?'#BDBDC1':MU};z-index:20"><span>Brand board · Nathalia Matos</span><span>0${n}/06</span></div>`;
const badge=dark=>`<div style="position:absolute;right:52px;bottom:48px;width:60px;height:60px;border-radius:50%;background:${dark?'#2E2E31':'#F7F7F5'};box-shadow:0 6px 18px rgba(0,0,0,.14);display:flex;align-items:center;justify-content:center;z-index:20"><svg viewBox="0 0 40 40" style="width:32px"><path d="M12 25V17a8 8 0 0 1 16 0v8" fill="none" stroke="${dark?'#F2F1ED':'#1A1A1B'}" stroke-width="3.4"/><line x1="11" y1="31" x2="29" y2="31" stroke="${dark?'#F2F1ED':'#1A1A1B'}" stroke-width="1.6"/></svg></div>`;
module.exports={F,L,OSSO,INK,MU,GOLD,SB,head,badge};
