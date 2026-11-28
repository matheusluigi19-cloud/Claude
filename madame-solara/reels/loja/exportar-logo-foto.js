// Camada do logo em alta resolução (2160x3840), para aplicar em fotos: node exportar-logo-foto.js saida.png
const { chromium } = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(__dirname, 'sobreposicao.html') + '?camada=logo');
  await p.evaluate(() => document.fonts.ready);
  await p.evaluate(() => Promise.all([...document.images].map(i => i.decode().catch(() => {}))));
  await p.waitForTimeout(300);
  await p.screenshot({ path: process.argv[2], omitBackground: true });
  await b.close();
})();
