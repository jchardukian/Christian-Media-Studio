// Renders brand/brand.html to PNGs: node brand/render.js
const { chromium } = require('playwright'); const path = require('path');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2600, height: 2300 } });
  await p.goto('file://' + path.join(__dirname, 'brand.html')); await p.evaluate(() => document.fonts.ready);
  await (await p.$('#avatar')).screenshot({ path: path.join(__dirname, '../deliverables/brand/avatar_800.png') });
  await (await p.$('#banner')).screenshot({ path: path.join(__dirname, '../deliverables/brand/banner_2560x1440.png') });
  await b.close();
})();
