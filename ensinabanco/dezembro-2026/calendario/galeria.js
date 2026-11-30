/* Celular: "Baixar" salva direto na galeria.
   iPhone/iPad: abre a folha de compartilhar com as imagens (opção "Salvar imagem" / "Salvar N imagens").
   Android: baixa cada imagem separada (sem .zip), que aparece na galeria em Downloads.
   Computador: continua igual (PNG ou .zip). */
(() => {
  const touch = matchMedia('(pointer:coarse)').matches;
  if (!touch) return;
  const iOS = /iPad|iPhone|iPod/.test(navigator.userAgent) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  const canFiles = !!(navigator.canShare && navigator.canShare({ files: [new File([''], 'a.png', { type: 'image/png' })] }));
  const useShare = iOS && canFiles;
  const useMulti = !iOS && !(typeof claude !== 'undefined' && claude.use);
  if (!useShare && !useMulti) return;

  const css = document.createElement('style');
  css.textContent = `.gal-t{position:fixed;left:50%;bottom:calc(18px + env(safe-area-inset-bottom,0px));transform:translateX(-50%);z-index:90;
    background:#0B1A14;color:#fff;border:1px solid rgba(53,224,143,.4);border-radius:18px;padding:14px 16px;display:flex;gap:12px;align-items:center;
    box-shadow:0 10px 30px rgba(0,0,0,.45);font:600 14px/1.35 Poppins,system-ui,sans-serif;width:min(92vw,420px)}
    .gal-t[hidden]{display:none}.gal-t span{flex:1}.gal-t button{flex:none;border:0;border-radius:999px;padding:11px 16px;font:800 14px Poppins,system-ui,sans-serif;
    background:linear-gradient(90deg,#2FC6D6,#35E08F);color:#06170F;cursor:pointer}.gal-t .x{background:transparent;color:#9BB;padding:8px}`;
  document.head.appendChild(css);
  const toast = document.createElement('div'); toast.className = 'gal-t'; toast.hidden = true;
  toast.innerHTML = '<span></span><button type="button" class="go">Salvar na galeria</button><button type="button" class="x" aria-label="Fechar">✕</button>';
  document.body.appendChild(toast);
  const tMsg = toast.querySelector('span'), tGo = toast.querySelector('.go');
  toast.querySelector('.x').onclick = () => { toast.hidden = true; };
  const say = (m, btn) => { tMsg.textContent = m; tGo.hidden = !btn; toast.hidden = false; if (!btn) setTimeout(() => { toast.hidden = true; }, 3500); };

  const abs = s => new URL(s, location.href).href;
  function imgsOf(el) {
    const wk = el.closest('.wk') || (el.classList.contains('wkdl') ? el.closest('h3') || el.parentElement : null);
    if (wk && el.classList.contains('wkdl')) {
      const out = []; let n = wk.nextElementSibling;
      while (n && !(n.matches && n.matches('h3.wk'))) { n.querySelectorAll && n.querySelectorAll('.strip img').forEach(i => out.push(i)); n = n.nextElementSibling; }
      return out;
    }
    const box = el.closest('section.post, .sh-in');
    return box ? [...box.querySelectorAll('.strip img')] : [];
  }
  function sources(el) {
    const one = el.dataset.file || (el.tagName === 'A' && !/\.zip$/i.test(el.getAttribute('href') || '') ? el.getAttribute('href') : null);
    if (one) {
      // se o slide está mostrando a versão com CTA, salva a que está na tela
      const fig = el.closest('figure'); const im = fig && fig.querySelector('img');
      const src = im && im.src.startsWith('data:') ? im.src : abs(one);
      return [{ src, name: el.dataset.name || el.getAttribute('download') || one.split('/').pop() }];
    }
    const base = (el.dataset.name || el.getAttribute('download') || (el.getAttribute('href') || 'post').split('/').pop()).replace(/\.zip$/i, '');
    return imgsOf(el).map((im, k) => ({ src: im.src, name: base + '-' + String(k + 1).padStart(2, '0') + '.png' }));
  }
  async function toFiles(list) {
    return Promise.all(list.map(async x => {
      const b = await (await fetch(x.src)).blob();
      return new File([b], x.name, { type: b.type || (x.name.endsWith('.mp4') ? 'video/mp4' : 'image/png') });
    }));
  }
  let pending = null;
  async function share(files) {
    try { await navigator.share({ files }); toast.hidden = true; pending = null; return true; }
    catch (e) { if (e && e.name === 'AbortError') { toast.hidden = true; return true; } return false; }
  }
  tGo.onclick = async () => { if (pending && !(await share(pending))) say('Não deu para abrir o compartilhar. Segure o dedo na imagem e toque em "Salvar na Fotos".'); };

  document.addEventListener('click', async e => {
    const el = e.target.closest('[data-file],[data-zip],a[download],a.wkdl');
    if (!el || el.closest('.ctabox')) return;
    const list = sources(el);
    if (!list.length) return;
    e.preventDefault(); e.stopImmediatePropagation();
    if (useMulti) {
      for (const x of list) { const a = document.createElement('a'); a.href = x.src; a.download = x.name; document.body.appendChild(a); a.click(); a.remove(); await new Promise(r => setTimeout(r, 450)); }
      say(list.length > 1 ? list.length + ' imagens baixadas. Elas aparecem na galeria, no álbum Downloads.' : 'Imagem baixada. Ela aparece na galeria, no álbum Downloads.');
      return;
    }
    say('Preparando ' + (list.length > 1 ? list.length + ' imagens…' : 'a imagem…'));
    let files;
    try { files = await toFiles(list); } catch (err) { say('Não consegui preparar o arquivo. Tente de novo.'); return; }
    pending = files;
    if (await share(files)) return;
    // o iPhone pede um toque novo depois de preparar: mostra o botão
    const vid = files.some(f => f.type.startsWith('video'));
    say(files.length > 1 ? files.length + ' imagens prontas. Toque e escolha "Salvar ' + files.length + ' imagens".' : (vid ? 'Vídeo pronto. Toque e escolha "Salvar vídeo".' : 'Imagem pronta. Toque e escolha "Salvar imagem".'), true);
  }, true);
})();
