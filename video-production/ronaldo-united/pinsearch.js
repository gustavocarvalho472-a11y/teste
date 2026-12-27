// node pinsearch.js KEY N "query" ... : open the Pinterest search page in Chromium, scroll, save the page so pinterest_dl.py can fetch the originals
const { chromium } = require('playwright'); const fs = require('fs');
(async () => { const b = await chromium.launch(); const a = process.argv.slice(2);
  await Promise.all(Array.from({ length: a.length / 2 }, (_, i) => (async () => { const [k, q] = [a[2 * i], a[2 * i + 1]]; const p = await b.newPage({ viewport: { width: 1600, height: 2200 } });
    try { await p.goto('https://www.pinterest.com/search/pins/?q=' + encodeURIComponent(q), { timeout: 45000, waitUntil: 'domcontentloaded' }); const s = new Set(); for (let n = 0; n < 5; n++) { await p.waitForTimeout(2500); for (const u of await p.$$eval('img', e => e.map(x => x.src))) if (u.includes('pinimg')) s.add(u); await p.mouse.wheel(0, 2200); } fs.writeFileSync(`pinsrc/${k}.html`, [...s].join('\n')); console.log(k, s.size); } catch (e) { console.log(k, 'ERR', e.message.slice(0, 80)); } await p.close(); })()));
  await b.close(); })();
