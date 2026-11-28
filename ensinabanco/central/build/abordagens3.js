// Captura 3 abordagens (produtos diferentes) e mede o balão da mensagem.
const { chromium } = require('playwright'); const fs = require('fs');
const [,, APP, OUT] = process.argv;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3 });
  const crops = JSON.parse(fs.readFileSync(OUT + '/crops.json')); const info = {};
  for (const [k, fam] of [['ab-consorcio', 'Consórcio'], ['ab-seguros', 'Seguros'], ['ab-consignado', 'Consignado']]) {
    await p.goto('file://' + APP); await p.waitForTimeout(2200);
    await p.evaluate(() => { document.getElementById('eb-gate').classList.remove('on'); showHub(); document.querySelectorAll('#mods .mod')[0].click(); }); await p.waitForTimeout(1200);
    await p.fill('#fCliente', 'Maria'); await p.fill('#fGerente', 'João'); await p.fill('#fCargo', 'Gerente'); await p.fill('#fBanco', 'Itaú');
    await p.locator('button', { hasText: /^Itaú$/ }).first().click(); await p.waitForTimeout(500);
    await p.locator('.fam-name', { hasText: new RegExp('^' + fam + '$') }).filter({ visible: true }).first().click(); await p.waitForTimeout(600);
    await p.locator('.acc-name').filter({ visible: true }).first().click(); await p.waitForTimeout(600);
    const items = p.locator('.lbl').filter({ visible: true }); const n = await items.count();
    const pick = items.nth(k === 'ab-consorcio' ? 1 : 0); const title = (await pick.innerText()).replace(/[☆✏️▸▾]/g, '').replace(/^\s*\d+\/\d+\s*/, '').trim();
    await pick.click(); await p.waitForTimeout(700);
    const bub = p.locator('.wa-bubble').filter({ visible: true }).first();
    await bub.evaluate(e => { e.scrollIntoView({ block: 'center' }); }); await p.waitForTimeout(500);
    const bb = await bub.boundingBox(); await p.screenshot({ path: OUT + '/' + k + '.png' });
    crops[k] = [Math.round(bb.x - 6), Math.round(bb.y - 6), Math.round(bb.width + 12), 190];
    info[k] = title; console.log(k, n, title, crops[k]);
  }
  fs.writeFileSync(OUT + '/crops.json', JSON.stringify(crops, null, 1)); fs.writeFileSync(OUT + '/abordagens.json', JSON.stringify(info, null, 1)); await b.close();
})();
