const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({viewport:{width:800,height:480}, deviceScaleFactor:2});
 const f = 'file://' + __dirname + '/arayuz.html';
 for (const [q,n] of [['?s=0','1_surus'],['?s=1','2_enerji'],['?s=2','3_sistem'],['?s=3','4_otonom'],['?s=0&u=1','5_uyari'],['?s=0&u=2','6_acil']]) { await p.goto(f+q); await p.screenshot({path:`nextion_${n}.png`}); }
 await b.close(); })();
