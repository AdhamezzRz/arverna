// Prints every .page section as its own PDF (avoids Chromium's shrink-to-fit across pages). Merge afterwards with pdfunite.
const { chromium } = require('playwright');
(async()=>{const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1600,height:1000}});
await p.goto('file://'+process.argv[2],{waitUntil:'networkidle'}); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(1500);
const n=await p.evaluate(()=>document.querySelectorAll('.page').length);
for(let i=0;i<n;i++){ await p.evaluate(i=>{[...document.querySelectorAll('.page')].forEach((pg,j)=>pg.style.display=(j==i?'block':'none'))},i);
 await p.pdf({path:process.argv[3]+'/pg'+String(i+1).padStart(2,'0')+'.pdf',width:'1600px',height:'1000px',printBackground:true,margin:{top:0,right:0,bottom:0,left:0}});}
console.log('pages',n); await b.close();})();
