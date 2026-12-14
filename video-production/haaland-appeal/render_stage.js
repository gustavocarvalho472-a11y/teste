// node render_stage.js stills t1 t2 ...   |   node render_stage.js frames <out_dir> [fps]
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const [mode, ...args] = process.argv.slice(2);
  const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  const pg = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await pg.goto('file://' + path.join(__dirname, 'stage.html')); await pg.evaluate(() => document.fonts.ready);
  if (mode === 'stills') {
    fs.mkdirSync('build/stills', { recursive: true });
    for (const t of args) { await pg.evaluate(t => render(+t), t); await pg.screenshot({ path: `build/stills/t${t}.png` }); console.log('still', t); }
  } else {
    const out = args[0], fps = +(args[1] || 30); fs.mkdirSync(out, { recursive: true });
    const dur = await pg.evaluate(() => DUR), n = Math.round(dur * fps);
    for (let i = +(args[2] || 0); i < n; i++) { await pg.evaluate(t => render(t), i / fps); await pg.screenshot({ path: `${out}/${String(i).padStart(5, '0')}.jpg`, type: 'jpeg', quality: 90 }); if (i % 150 == 0) console.log(i, '/', n); }
  }
  await b.close();
})();
