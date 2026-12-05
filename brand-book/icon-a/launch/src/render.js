// Renders src/post1.html frame by frame. Usage: node render.js <framesDir>
const { chromium } = require('playwright'); const path=require('path');
(async()=>{const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1350},deviceScaleFactor:1});
await p.goto('file://'+path.join(__dirname,'post1.html'),{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(800);
const F=await p.evaluate(()=>fit()); console.log('font',F);
const fps=30,N=240; const el=await p.$('#stage');
for(let i=0;i<N;i++){ await p.evaluate(t=>render(t),i/fps); await el.screenshot({path:path.join(process.argv[2],'f'+String(i).padStart(4,'0')+'.png')}); }
await b.close(); console.log('done',N);})();
