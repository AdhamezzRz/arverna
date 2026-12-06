// Renders the three "it was always in there" films. Usage: node fall.js <framesRoot> [post]
// Writes <framesRoot>/<id>/f0000.png ..., <id>/cover.png and <id>/events.json
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const INK = '#2A2A28', IVORY = '#F5F2EC', LG = '#DDDDDA';
const word = 'arverna. arverna.';
const POSTS = {
  wear: { lines: ['i have', 'nothing', 'to wear.'], keep: [2, 5], bg: IVORY, ink: INK, dim: '#C6C6C2', wm: 'wm-ink', seed: 11, cy: 630, width: 900, tag: 'New look' },
  who: { lines: ['who are', 'you', 'wearing.'], keep: [2, 2], bg: LG, ink: INK, dim: '#B4B4B0', wm: 'wm-ink', seed: 23, cy: 630, width: 900, tag: 'New look' },
  name: { lines: Array(9).fill(word), keep: [4, 6], bg: INK, ink: IVORY, dim: '#5A5A56', wm: 'wm-ivory', seed: 5, cy: 640, width: 900, lh: 1.12, tag: 'New look', settle: 2.8, wave: 0.9, fast: true },
};
(async () => {
  const b = await chromium.launch(); const only = process.argv[3];
  for (const [id, cfg] of Object.entries(POSTS)) {
    if (only && only !== id) continue;
    const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
    await p.goto('file://' + path.join(__dirname, 'fall.html'), { waitUntil: 'networkidle' });
    await p.evaluate(async () => { await document.fonts.load('900 expanded 100px Archivo'); await document.fonts.load('500 17px "IBM Plex Mono"'); await document.fonts.ready; });
    await p.waitForTimeout(500);
    const info = await p.evaluate((cfg) => {
      // the name post is typed like someone hammering the keyboard: slow, then faster and faster
      if (cfg.fast) cfg.speed = (k, n) => Math.max(0.021, 0.14 * Math.pow(0.955, k));
      return init(cfg);
    }, cfg);
    const dir = path.join(process.argv[2], id); fs.mkdirSync(dir, { recursive: true });
    fs.writeFileSync(path.join(dir, 'events.json'), JSON.stringify(info.events));
    const el = await p.$('#c');
    await p.evaluate(() => draw(0, true)); await el.screenshot({ path: path.join(dir, 'cover.png') });
    const step = process.env.STEP ? +process.env.STEP : 1;
    for (let i = 0; i < info.N; i += step) { await p.evaluate((i) => draw(i), i); await el.screenshot({ path: path.join(dir, 'f' + String(i).padStart(4, '0') + '.png') }); }
    console.log(id, 'frames', info.N, 'font', info.F, 'dur', info.dur.toFixed(2), 'hits', info.events.hits.length, 'slide', info.events.slide);
    await p.close();
  }
  await b.close();
})();
