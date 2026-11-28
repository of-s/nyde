// Captura telas do app (cópia local) em alta para os carrosséis.
const { chromium } = require('playwright');
const [,, APP, OUT] = process.argv;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3 });
  await p.goto('file://' + APP); await p.waitForTimeout(2500);
  const hub = async () => { await p.evaluate(() => { document.getElementById('eb-gate').classList.remove('on'); showHub(); const f = document.getElementById('eb-fb-wrap'); if (f) f.style.display = 'none'; }); await p.waitForTimeout(500); };
  const shot = (n) => p.screenshot({ path: OUT + '/' + n + '.png' });
  await hub(); await shot('hub');
  const open = async (i) => { await hub(); await p.locator('#mods .mod').nth(i).click(); await p.waitForTimeout(2500); };
  await open(0);
  await p.fill('#fCliente', 'Maria'); await p.fill('#fGerente', 'João'); await p.fill('#fCargo', 'Gerente'); await p.fill('#fBanco', 'Itaú');
  await p.locator('button', { hasText: /^Itaú$/ }).first().click(); await p.waitForTimeout(700); await shot('ab-dados');
  await p.locator('.fam-name', { hasText: /^Consórcio$/ }).filter({ visible: true }).first().click(); await p.waitForTimeout(700);
  await p.locator('.acc-name', { hasText: 'Consórcio (Itaú)' }).filter({ visible: true }).first().click(); await p.waitForTimeout(700);
  await p.locator('.acc-name', { hasText: 'Consórcio (Itaú)' }).filter({ visible: true }).first().evaluate(e => { e.scrollIntoView({ block: 'start' }); window.scrollBy(0, -70); });
  await p.waitForTimeout(500); await shot('ab-lista');
  const it = p.getByText('Pensando em trocar de carro?').filter({ visible: true }).first();
  await it.click(); await p.waitForTimeout(700); await it.evaluate(e => { e.scrollIntoView({ block: 'start' }); window.scrollBy(0, -90); });
  await p.waitForTimeout(500); await shot('ab-msg');
  const names = ['', 'cartao', 'consorcio', 'credito', 'seguro', 'carreira', '', 'metas'];
  for (let i = 1; i < names.length; i++) { if (!names[i]) continue; await open(i); await shot(names[i]); }
  await b.close(); console.log('ok');
})();
