// node render_stage.js stills t1 t2 ...   |   node render_stage.js frames <out_dir> [fps]
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const [mode, ...args] = process.argv.slice(2);
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await pg.goto('file://' + path.join(__dirname, process.env.STAGE || 'stage.html')); await pg.evaluate(() => document.fonts.ready);
  if (mode !== 'frames') {
    fs.mkdirSync('build/' + mode, { recursive: true });
    for (const t of args) { await pg.evaluate(t => render(+t), t); await pg.screenshot({ path: `build/${mode}/t${t}.png` }); console.log('still', t); }
  } else {
    const out = args[0], fps = +(args[1] || 30); fs.mkdirSync(out, { recursive: true });
    const dur = await pg.evaluate(() => DUR), t0 = await pg.evaluate(() => window.T0 || 0), n = Math.round(dur * fps), end = +(args[3] || n);
    for (let i = Math.max(+(args[2] || 0), Math.round(t0 * fps)); i < Math.min(n, end); i++) { await pg.evaluate(t => render(t), i / fps); await pg.screenshot({ path: `${out}/${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 90 }); if (i % 150 == 0) console.log(i, '/', n); }
  }
  await b.close();
})();
