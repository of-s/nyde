// Grava o app Central do Gerente (cópia local) em uso, com indicador de toque.
// uso: node gravar.js <caminho-do-index.html> <pasta-saida> <roteiro: tour|abordagens>
const { chromium } = require('playwright');
const fs = require('fs');
const [,, APP, OUT, ROT] = process.argv;
const W = 390, H = 844, DSF = 2;
(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: W, height: H }, deviceScaleFactor: DSF,
    recordVideo: { dir: OUT, size: { width: W * DSF, height: H * DSF } } });
  const p = await ctx.newPage();
  const t0 = Date.now(); const marks = {};
  const mark = (k) => { marks[k] = (Date.now() - t0) / 1000; };
  const wait = (ms) => p.waitForTimeout(ms);
  await p.goto('file://' + APP); await wait(2500);
  await p.evaluate(() => {
    document.getElementById('eb-gate').classList.remove('on'); showHub();
    const fb = document.getElementById('eb-fb-wrap'); if (fb) fb.style.display = 'none';
    const st = document.createElement('style');
    st.textContent = '.tapdot{position:fixed;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:rgba(53,224,143,.45);border:3px solid #35E08F;pointer-events:none;z-index:99999;animation:tp .7s ease-out forwards}@keyframes tp{from{transform:scale(.4);opacity:1}to{transform:scale(1.5);opacity:0}}';
    document.head.appendChild(st);
    window.__tap = (x, y) => { const d = document.createElement('div'); d.className = 'tapdot'; d.style.left = x + 'px'; d.style.top = y + 'px'; document.body.appendChild(d); setTimeout(() => d.remove(), 800); };
  });
  async function tap(loc) {
    await loc.scrollIntoViewIfNeeded(); await wait(250);
    const bb = await loc.boundingBox();
    await p.evaluate(([x, y]) => window.__tap(x, y), [bb.x + bb.width / 2, bb.y + bb.height / 2]);
    await wait(250); await loc.click(); await wait(500);
  }
  async function scrollSmooth(dy, ms = 1200) {
    const steps = 30; for (let i = 0; i < steps; i++) { await p.mouse.wheel(0, dy / steps); await wait(ms / steps); }
  }
  async function type(sel, txt) { await tap(p.locator(sel)); await p.locator(sel).pressSequentially(txt, { delay: 90 }); await wait(250); }
  await wait(600); mark('inicio');

  if (ROT === 'tour') {
    await wait(1600); mark('ferramentas');
    await scrollSmooth(700, 2200); await wait(600);
    await scrollSmooth(900, 2200); await wait(600);
    await scrollSmooth(-1600, 1500); await wait(300);
    const mods = p.locator('#mods .mod');
    const abrir = async (i, k) => {
      mark(k); await tap(mods.nth(i)); await wait(2300);
      await scrollSmooth(260, 900); await wait(500);
      await p.evaluate(() => showHub()); await wait(700);
    };
    await abrir(0, 'abordagens'); await abrir(1, 'cartao'); await abrir(2, 'consorcio');
    await abrir(3, 'credito'); await abrir(4, 'seguro'); await abrir(5, 'carreira');
    mark('fim'); await wait(800);
  }

  if (ROT === 'abordagens') {
    await wait(800); mark('abrir');
    await tap(p.locator('#mods .mod').nth(0)); await wait(1400);
    mark('dados');
    await type('#fCliente', 'Maria'); await type('#fGerente', 'João');
    await type('#fCargo', 'Gerente'); await type('#fBanco', 'Itaú');
    await wait(500); mark('banco');
    await tap(p.locator('button', { hasText: /^Itaú$/ }).first()); await wait(900);
    mark('produto');
    await tap(p.locator('.fam-name', { hasText: /^Consórcio$/ }).filter({ visible: true }).first()); await wait(900);
    await tap(p.locator('.acc-name', { hasText: 'Consórcio (Itaú)' }).filter({ visible: true }).first()); await wait(900);
    mark('abordagem');
    await tap(p.getByText('Pensando em trocar de carro?').filter({ visible: true }).first()); await wait(600);
    await p.getByText('Pensando em trocar de carro?').filter({ visible: true }).first().evaluate(e => e.scrollIntoView({ behavior: 'smooth', block: 'start' })); await wait(900);
    await p.evaluate(() => window.scrollBy({ top: -90, behavior: 'smooth' })); await wait(2600);
    mark('copiar');
    await tap(p.locator('.btn-copy').filter({ visible: true }).first()); await wait(2200);
    mark('fim'); await wait(600);
  }

  const vid = await p.video().path();
  await ctx.close(); await b.close();
  fs.renameSync(vid, OUT + '/' + ROT + '.webm');
  fs.writeFileSync(OUT + '/' + ROT + '.json', JSON.stringify(marks, null, 1));
  console.log(ROT, JSON.stringify(marks));
})();
