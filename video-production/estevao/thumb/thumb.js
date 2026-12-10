const { chromium } = require('playwright'); const path = require('path');
const P = n => 'file://' + path.join(__dirname, '../assets/photos/cut/' + n + '.png');
const NM = path.join(__dirname, '../node_modules/@fontsource');
const html = `<!doctype html><html><head><style>@font-face{font-family:Anton;src:url(file://${NM}/anton/files/anton-latin-400-normal.woff2)}
*{margin:0}body{width:1280px;height:720px;background:#050505;overflow:hidden;position:relative}
.glow{position:absolute;left:420px;top:40px;width:700px;height:700px;background:radial-gradient(circle,rgba(198,255,0,.45),transparent 62%)}
.h{position:absolute;left:650px;bottom:-40px;height:740px;filter:grayscale(1) brightness(.55) contrast(1.2);opacity:.9}
.e{position:absolute;left:340px;bottom:-60px;height:740px;filter:drop-shadow(0 20px 40px rgba(0,0,0,.8)) contrast(1.08) saturate(1.1)}
.w{position:absolute;font:400 150px/0.9 Anton;color:#fff;text-shadow:0 8px 30px rgba(0,0,0,.8);letter-spacing:.01em}
</style></head><body><div class="glow"></div><img class="h" src="${P('th_hips')}"><img class="e" src="${P(process.env.EST || 'est_fists')}">
<div class="w" style="left:40px;top:200px">LET<br>HIM</div><div class="w" style="right:40px;top:250px;color:#C6FF00">PLAY.</div></body></html>`;
(async () => { const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1280, height: 720 } });
  require('fs').writeFileSync(path.join(__dirname,'_t.html'),html); await p.goto('file://'+path.join(__dirname,'_t.html')); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  await p.screenshot({ path: path.join(__dirname, 'thumb_main.jpg'), type: 'jpeg', quality: 92 }); await b.close(); })();
