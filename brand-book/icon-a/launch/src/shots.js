// Screenshots #p2 and #p3 of src/posts.html at 1080x1350. Usage: node shots.js <outDir>
const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
await p.goto('file://'+path.join(__dirname,'posts.html'),{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(800);
for(const [id,name] of [['#p2','ARVERNA-Launch-Post-2-set-in-stone'],['#p3','ARVERNA-Launch-Post-3-full-stop']]){ const el=await p.$(id); await el.screenshot({path:path.join(process.argv[2],name+'.png')}); }
await b.close();})();
