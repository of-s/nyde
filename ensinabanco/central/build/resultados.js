// Captura as telas de RESULTADO das ferramentas (dados fictícios) e mede o elemento-chave para o zoom.
const { chromium } = require('playwright'); const fs = require('fs');
const [,, APP, OUT] = process.argv;
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3 });
  await p.goto('file://' + APP); await p.waitForTimeout(2500);
  const crops = {};
  const smallest = async (frame, texts) => (await frame.evaluateHandle((texts) => { const all = [...document.querySelectorAll('div,section,p')].filter(e => e.offsetParent && texts.every(t => e.innerText && e.innerText.toLowerCase().includes(t.toLowerCase())));
      all.sort((a, b) => a.innerText.length - b.innerText.length); return all[0]; }, texts)).asElement();
  const open = async (i) => { await p.evaluate(i => { document.getElementById('eb-gate').classList.remove('on'); showHub(); const f = document.getElementById('eb-fb-wrap'); if (f) f.style.display = 'none'; document.querySelectorAll('#mods .mod')[i].click(); }, i); await p.waitForTimeout(2500); };
  const fr = (n) => p.frames().find(x => x.name() === n);
  const save = async (name, loc, pad = 8) => {
    await loc.evaluate(e => e.scrollIntoView({ block: 'center' })); await p.waitForTimeout(600);
    if (!loc.boundingBox) throw new Error('sem elemento ' + name);
    const bb = await loc.boundingBox(); await p.screenshot({ path: OUT + '/' + name + '.png' });
    crops[name] = [Math.max(0, bb.x - pad), Math.max(0, bb.y - pad), Math.min(390, bb.width + pad * 2), bb.height + pad * 2].map(v => Math.round(v));
  };
  // Abordagens: a mensagem pronta
  await open(0);
  await p.fill('#fCliente', 'Maria'); await p.fill('#fGerente', 'João'); await p.fill('#fCargo', 'Gerente'); await p.fill('#fBanco', 'Itaú');
  await p.locator('button', { hasText: /^Itaú$/ }).first().click(); await p.waitForTimeout(600);
  await p.locator('.fam-name', { hasText: /^Consórcio$/ }).filter({ visible: true }).first().click(); await p.waitForTimeout(600);
  await p.locator('.acc-name', { hasText: 'Consórcio (Itaú)' }).filter({ visible: true }).first().click(); await p.waitForTimeout(600);
  await p.getByText('Pensando em trocar de carro?').filter({ visible: true }).first().click(); await p.waitForTimeout(700);
  await save('res-abordagens', p.locator('.wa-bubble').filter({ visible: true }).first()); crops['res-abordagens'][3] = 200;
  // Cartão: a arte pronta
  await open(1); { const f = fr('cartaoframe'); await save('res-cartao', await smallest(f, ['atendimento', 'produtos e serviços', 'renegociação']), 4); }
  // Consórcio: parcela mensal
  await open(2); { const f = fr('consorcioframe'); const nx = async () => { await f.locator('.wiz-next:visible').click(); await p.waitForTimeout(500) };
    await f.click('#btn-start'); await p.waitForTimeout(500); await nx(); await nx();
    await f.fill('#valor', '80.000,00'); await nx(); await f.fill('#prazo', '80'); await nx(); await f.fill('#adm', '1600'); await nx(); await f.fill('#fr', '2'); await nx(); await f.fill('#seg', '0,05'); await nx(); await nx(); await nx();
    for (let s = 0; s < 6 && await f.locator('.wiz-next:visible').count(); s++) await nx();
    await save('res-consorcio', await smallest(f, ['parcela mensal', 'sem seguro']), 4); }
  // Crédito: resumo com a parcela
  await open(3); { const f = fr('simframe'); await f.locator('button:has-text("Simular contrato novo")').click(); await p.waitForTimeout(600);
    await f.selectOption('#tipo', { index: 1 }).catch(() => {}); await f.fill('#credito', '30.000,00');
    const nx = async () => { await f.locator('.wiz-next:visible').last().click(); await p.waitForTimeout(600) };
    await nx(); await f.fill('#taxaN', '2,49'); await nx(); await f.fill('#prazoN', '48'); await nx(); await nx(); await nx();
    await save('res-credito', f.locator('#r-parcela').locator('xpath=..'), 6); }
  // Seguro: capital recomendado
  await open(4); { const f = fr('seguroframe'); await f.click('#startbtn'); await p.waitForTimeout(600);
    await f.fill('#nome', 'Maria'); await f.fill('#idade', '38'); await f.fill('#renda', '8000'); await f.fill('#anos', '5');
    await f.locator('.c-name').first().fill('Pedro'); await f.locator('.c-age').first().fill('6'); await f.locator('.c-ind').first().fill('24'); await f.locator('.c-cost').first().fill('1500');
    await f.fill('#dividas', '120000'); await p.waitForTimeout(700);
    await save('res-seguro', await smallest(f, ['capital segurado recomendado', 'temporária', 'vida inteira']), 4); }
  fs.writeFileSync(OUT + '/crops.json', JSON.stringify(crops, null, 1)); console.log(crops); await b.close();
})();
