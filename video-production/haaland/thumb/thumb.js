// thumbnails 1280x720 (rendered 2x): "their nightmare." — white, Haaland centre in colour (concept shirt), Mbappé + Mourinho B&W behind
const { chromium } = require('playwright'); const path = require('path');
const NM = path.join(__dirname, '../node_modules/@fontsource'); const A = p => 'file://' + path.join(__dirname, '..', p);
const font = `@font-face{font-family:Inter;font-weight:800;src:url(file://${NM}/inter/files/inter-latin-800-normal.woff2)}@font-face{font-family:Inter;font-weight:700;src:url(file://${NM}/inter/files/inter-latin-700-normal.woff2)}`;
const base = `*{margin:0;padding:0}body{width:1280px;height:720px;overflow:hidden;background:#fff;position:relative;font-family:Inter}img{position:absolute;bottom:0}
.bw{filter:grayscale(1) contrast(1.1) brightness(1.02)}.t{position:absolute;font-weight:800;color:#0b0b0b;letter-spacing:-0.045em;line-height:.9}`;
const V = {
  main: `<img class="bw" src="${A('assets/photos/cut/mou_rmwhite.png')}" style="left:30px;height:540px">
    <img class="bw" src="${A('assets/photos/cut/mbp_serious.png')}" style="right:10px;height:470px">
    <img src="${A('thumb/hal_concept.png')}" style="left:50%;transform:translateX(-50%);height:585px;filter:drop-shadow(0 20px 34px rgba(0,0,0,.25)) saturate(1.05)">
    <div class="t" style="left:0;right:0;top:22px;text-align:center;font-size:100px">their nightmare.</div>`,
  alt: `<img class="bw" src="${A('assets/photos/cut/mbp_serious.png')}" style="right:0px;height:420px">
    <img class="bw" src="${A('assets/photos/cut/mou_rmwhite.png')}" style="right:300px;height:440px">
    <img src="${A('thumb/hal_concept.png')}" style="left:40px;height:700px;filter:drop-shadow(0 18px 30px rgba(0,0,0,.22))">
    <div class="t" style="right:48px;top:38px;text-align:right;font-size:96px">their<br>nightmare.</div>`,
};
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 2 });
  for (const [k, body] of Object.entries(V)) {
    const f = path.join(__dirname, `_${k}.html`); require('fs').writeFileSync(f, `<!doctype html><html><head><meta charset="utf-8"><style>${font}${base}</style></head><body>${body}</body></html>`); await p.goto('file://' + f);
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(200);
    await p.screenshot({ path: path.join(__dirname, `thumb_${k}.jpg`), type: 'jpeg', quality: 93 });
  }
  await b.close(); console.log('ok');
})();
