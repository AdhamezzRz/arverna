// node shots.js <outDir>  -> one 1080x1350 PNG per post
const { chromium } = require('playwright'); const path = require('path');
const NAMES = { p1: '1-hello', p2: '2-long-story-short', p3: '3-the-answer', p4: '4-starts-with-a', p5: '5-receipt', p6: '6-hard-to-miss' };
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 2300, height: 1400 }, deviceScaleFactor: 1 });
  await p.goto('file://' + path.join(__dirname, 'posts.html'), { waitUntil: 'networkidle' });
  await p.evaluate(async () => { await document.fonts.load('900 expanded 100px Archivo'); await document.fonts.load('500 17px "IBM Plex Mono"'); await document.fonts.ready; }); await p.waitForTimeout(600);
  for (const [id, n] of Object.entries(NAMES)) { if (process.argv[3] && process.argv[3] !== id) continue; await (await p.$('#' + id)).screenshot({ path: path.join(process.argv[2], 'ARVERNA-Post-' + n + '.png') }); }
  await b.close(); })();
