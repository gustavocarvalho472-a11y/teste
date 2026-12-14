// FORCED / OUT? thumbnails, 1280x720 rendered at 2x. A = City shirt, B = Barça concept shirt (illustration, no crest).
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const R = p => 'file://' + path.join(__dirname, '..', p);
const NM = path.join(__dirname, '../node_modules/@fontsource');
const font = `@font-face{font-family:Barlow;font-weight:800;src:url(file://${NM}/barlow-condensed/files/barlow-condensed-latin-800-normal.woff2)}`;
const base = `*{margin:0;padding:0}body{width:1280px;height:720px;overflow:hidden;background:#000;position:relative}img{position:absolute}
.w{position:absolute;top:50%;transform:translateY(-50%);font:800 150px/0.86 Barlow;letter-spacing:-.01em;text-transform:uppercase}`;
const body = shirt => `
  <img src="${R('assets/photos/lap_06_cut.png')}" style="right:-10px;bottom:0;height:560px;filter:grayscale(.35) brightness(.55) contrast(1.05) blur(.6px)">
  <div style="position:absolute;inset:0;background:radial-gradient(ellipse at 52% 55%,transparent 30%,rgba(0,0,0,.75))"></div>
  <img src="${R(shirt)}" style="left:51%;bottom:-30px;height:690px;transform:translateX(-50%);filter:drop-shadow(0 0 40px rgba(0,0,0,.9)) contrast(1.06) saturate(1.05)">
  <div class="w" style="left:40px;color:#fff">FORCED</div>
  <div class="w" style="right:40px;color:#E0322F;text-align:right">OUT?</div>`;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 2 });
  for (const [k, shirt] of Object.entries({ A_city: 'assets/photos/hcel_27_cut.png', B_barca: 'thumb/hal_barca.png' })) {
    const f = path.join(__dirname, `_${k}.html`); fs.writeFileSync(f, `<!doctype html><html><head><meta charset="utf-8"><style>${font}${base}</style></head><body>${body(shirt)}</body></html>`);
    await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
    await p.screenshot({ path: path.join(__dirname, `thumb_${k}.jpg`), type: 'jpeg', quality: 93 }); fs.unlinkSync(f);
  }
  await b.close(); console.log('ok');
})();
