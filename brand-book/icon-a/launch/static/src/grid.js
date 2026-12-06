// node grid.js <outDir> -> the 12-post launch grid, numbered in posting order
const { chromium } = require('playwright'); const path = require('path');
const ORDER = [['p1', 'hello'], ['p2', 'long-story-short'], ['p3', 'the-answer'], ['p7', 'leather-jacket'], ['p8', 'jeans-three-colours'], ['p9', 'jumpsuit'],
  ['p5', 'receipt'], ['p10', 'coat'], ['p11', 'coat-three-ways'], ['p12', 'tracksuit'], ['p15', 'hard-to-miss'], ['p13', 'black-jeans']];
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2300, height: 1400 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(__dirname, 'posts.html'), { waitUntil: 'networkidle' });
  await p.evaluate(async () => { await document.fonts.load('900 expanded 100px Archivo'); await document.fonts.load('500 17px "IBM Plex Mono"'); await document.fonts.ready; await Promise.all([...document.images].map(i => i.decode().catch(() => 0))); }); await p.waitForTimeout(600);
  for (let i = 0; i < ORDER.length; i++) await (await p.$('#' + ORDER[i][0])).screenshot({ path: path.join(process.argv[2], 'ARVERNA-Grid-' + String(i + 1).padStart(2, '0') + '-' + ORDER[i][1] + '.png') });
  await b.close(); })();
