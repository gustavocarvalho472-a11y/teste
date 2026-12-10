// tactics.js — animated tactical boards rendered frame by frame (Playwright). Usage: node tactics.js build/tactics.json
// View: attacking third, goal at the top. Pitch coords: X = metres towards the goal (0..105), Y = metres across (0..68, left touchline = 0).
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const NM = path.join(__dirname, 'node_modules/@fontsource');
const specs = JSON.parse(fs.readFileSync(process.argv[2]));
const OUT = path.join(path.dirname(path.resolve(process.argv[2])), 'tactics'); fs.mkdirSync(OUT, { recursive: true });
const FPS = 25;
const html = `<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{font-family:Inter;font-weight:600;src:url(file://${NM}/inter/files/inter-latin-600-normal.woff2)}
@font-face{font-family:Inter;font-weight:800;src:url(file://${NM}/inter/files/inter-latin-800-normal.woff2)}
@font-face{font-family:Anton;src:url(file://${NM}/anton/files/anton-latin-400-normal.woff2)}
*{margin:0;padding:0}html,body{width:1920px;height:1080px;overflow:hidden;background:#0c1418}
</style></head><body><svg id="s" width="1920" height="1080" viewBox="0 0 1920 1080"></svg>
<script>
const S = 27.5, TOP = 46;
const P = (X, Y) => [(Y - 34) * S + 960, (105 - X) * S + TOP];
const ease = p => p <= 0 ? 0 : p >= 1 ? 1 : 0.5 - 0.5 * Math.cos(Math.PI * p);
const COL = { bar: ['#A3133F', '#fff'], bar2: ['#0B1C46', '#fff'], rma: ['#F3F2EE', '#111'], city: ['#7DB8E3', '#0b2235'], ghost: ['rgba(255,255,255,.18)', '#fff'], ars: ['#DB0007', '#fff'], key: ['#C6FF00', '#111'] };
function pitch() {
  const L = (x1, y1, x2, y2) => { const a = P(x1, y1), b = P(x2, y2); return '<line x1="' + a[0] + '" y1="' + a[1] + '" x2="' + b[0] + '" y2="' + b[1] + '"/>'; };
  const R = (x1, y1, x2, y2) => L(x1, y1, x1, y2) + L(x1, y2, x2, y2) + L(x2, y2, x2, y1) + L(x2, y1, x1, y1);
  let stripes = ''; for (let i = 0; i < 9; i++) { const a = P(105 - i * 5, 0); stripes += '<rect x="0" y="' + (a[1]) + '" width="1920" height="' + (5 * S) + '" fill="' + (i % 2 ? '#13221d' : '#152620') + '"/>'; }
  const c = P(105 - 11, 34), arc = 9.15 * S;
  return stripes + '<g stroke="rgba(255,255,255,.75)" stroke-width="3" fill="none">' + L(105, 0, 105, 68) + L(105, 0, 60, 0) + L(105, 68, 60, 68) + R(105, 13.84, 88.5, 54.16) + R(105, 24.84, 99.5, 43.16) +
    '<path d="M' + (c[0] - 7.3 * S) + ' ' + (c[1] + 5.5 * S) + ' A' + arc + ' ' + arc + ' 0 0 0 ' + (c[0] + 7.3 * S) + ' ' + (c[1] + 5.5 * S) + '"/>' + R(105, 30.34, 107, 37.66) + '</g>' +
    '<circle cx="' + c[0] + '" cy="' + c[1] + '" r="4" fill="rgba(255,255,255,.75)"/>';
}
function render(spec, t) {
  let o = pitch();
  const pos = {};
  for (const p of spec.players) {
    let x = p.x, y = p.y;
    for (const m of (spec.moves || []).filter(m => m.id === p.id)) { const k = ease((t - m.t0) / (m.t1 - m.t0)); if (t >= m.t0) { x = (m.fx ?? x) + (m.x - (m.fx ?? x)) * k; y = (m.fy ?? y) + (m.y - (m.fy ?? y)) * k; } }
    pos[p.id] = [x, y];
  }
  for (const z of (spec.zones || [])) { if (t < z.t0) continue; const a = Math.min(1, Math.max(0, (t - z.t0) / 0.5)) * (z.t1 && t > z.t1 ? Math.max(0, 1 - (t - z.t1) / 0.5) : 1); if (a <= 0) continue;
    const p1 = P(z.x + z.d, z.y), p2 = P(z.x, z.y + z.w); o += '<rect x="' + Math.min(p1[0], p2[0]) + '" y="' + Math.min(p1[1], p2[1]) + '" width="' + Math.abs(p2[0] - p1[0]) + '" height="' + Math.abs(p2[1] - p1[1]) + '" fill="' + (z.col || 'rgba(201,165,76,.22)') + '" stroke="' + (z.stroke || 'rgba(201,165,76,.8)') + '" stroke-width="2" stroke-dasharray="10 8" opacity="' + a + '"/>'; }
  for (const ar of (spec.arrows || [])) { if (t < ar.t0 || (ar.until && t > ar.until)) continue; const k = ease((t - ar.t0) / (ar.t1 - ar.t0));
    const a = ar.from.map ? P(...ar.from) : P(...pos[ar.from]), b = ar.to.map ? P(...ar.to) : P(...pos[ar.to]);
    const mx = (a[0] + b[0]) / 2 + (ar.bend || 0) * (b[1] - a[1]) * 0.25, my = (a[1] + b[1]) / 2 - (ar.bend || 0) * (b[0] - a[0]) * 0.25;
    const d = 'M' + a[0] + ' ' + a[1] + ' Q' + mx + ' ' + my + ' ' + b[0] + ' ' + b[1]; const len = Math.hypot(b[0] - a[0], b[1] - a[1]) * 1.15;
    const col = ar.col || '#C6FF00';
    o += '<path d="' + d + '" fill="none" stroke="' + col + '" stroke-width="5" stroke-linecap="round" stroke-dasharray="' + (ar.dash ? '16 12' : len) + '" stroke-dashoffset="' + (ar.dash ? 0 : len * (1 - k)) + '" opacity="' + (ar.dash ? k : 1) + '"/>';
    if (k > 0.97) { const ang = Math.atan2(b[1] - my, b[0] - mx); const h = 20; o += '<path d="M' + b[0] + ' ' + b[1] + ' L' + (b[0] - h * Math.cos(ang - .45)) + ' ' + (b[1] - h * Math.sin(ang - .45)) + ' L' + (b[0] - h * Math.cos(ang + .45)) + ' ' + (b[1] - h * Math.sin(ang + .45)) + ' Z" fill="' + col + '"/>'; } }
  for (const c of (spec.circles || [])) { if (t < c.t0 || (c.t1 && t > c.t1)) continue; const k = ease((t - c.t0) / 0.5); const q = typeof c.at === 'string' ? P(...pos[c.at]) : P(...c.at);
    o += '<circle cx="' + q[0] + '" cy="' + q[1] + '" r="' + ((c.r || 2.2) * S * (0.6 + 0.4 * k)) + '" fill="none" stroke="' + (c.col || '#C6FF00') + '" stroke-width="4" opacity="' + k + '"/>'; }
  for (const p of spec.players) { const q = P(...pos[p.id]); const [fill, txt] = COL[p.team] || COL.bar; const a = (p.t0 ? Math.min(1, Math.max(0, (t - p.t0) / 0.4)) : 1) * (p.t1 ? Math.max(0, Math.min(1, 1 - (t - p.t1) / 0.4)) : 1); if (a <= 0) continue;
    o += '<g opacity="' + a + '"><circle cx="' + q[0] + '" cy="' + q[1] + '" r="22" fill="' + fill + '" stroke="' + (p.hypo ? '#C6FF00' : 'rgba(255,255,255,.9)') + '" stroke-width="' + (p.hypo ? 4 : 3) + '"' + (p.hypo ? ' stroke-dasharray="7 5"' : '') + '/>' +
      (p.num ? '<text x="' + q[0] + '" y="' + (q[1] + 8) + '" text-anchor="middle" font-family="Inter" font-weight="800" font-size="20" fill="' + txt + '">' + p.num + '</text>' : '') +
      (p.name ? '<text x="' + q[0] + '" y="' + (q[1] + 52) + '" text-anchor="middle" font-family="Inter" font-weight="800" font-size="' + (p.big ? 28 : 21) + '" letter-spacing="2" fill="#fff" style="paint-order:stroke" stroke="rgba(0,0,0,.6)" stroke-width="5">' + p.name + '</text>' : '') + '</g>'; }
  for (const x of (spec.texts || [])) { if (t < x.t0 || (x.t1 && t > x.t1)) continue; const a = Math.min(1, (t - x.t0) / 0.4);
    o += '<text x="' + x.x + '" y="' + x.y + '" font-family="' + (x.big ? 'Anton' : 'Inter') + '" font-weight="800" font-size="' + (x.size || 30) + '" fill="' + (x.col || '#fff') + '" opacity="' + a + '" letter-spacing="' + (x.big ? 1 : 3) + '">' + x.text + '</text>'; }
  for (const im of (spec.imgs || [])) { if (t < (im.t0 || 0) || (im.t1 && t > im.t1)) continue; const a = Math.min(1, (t - (im.t0 || 0)) / 0.4) * (im.t1 ? Math.max(0, Math.min(1, (im.t1 - t) / 0.4)) : 1);
    o += '<image href="' + im.src + '" x="' + (im.x - im.h * (im.ar || 0.6) / 2) + '" y="' + (im.y - im.h) + '" height="' + im.h + '" opacity="' + a + '" style="filter:drop-shadow(0 12px 18px rgba(0,0,0,.5))"/>'; }
  // header + honesty label
  o += '<rect x="64" y="60" width="' + (16 + (spec.title || '').length * 17.5) + '" height="56" fill="rgba(8,10,12,.82)"/><text x="80" y="98" font-family="Inter" font-weight="800" font-size="28" letter-spacing="3" fill="#fff">' + (spec.title || '') + '</text>';
  const lab = spec.label || 'TACTICAL ILLUSTRATION';
  o += '<rect x="' + (1856 - lab.length * 12.2) + '" y="64" width="' + (lab.length * 12.2) + '" height="44" fill="rgba(8,10,12,.82)" stroke="rgba(255,255,255,.25)"/><text x="' + (1856 - lab.length * 12.2 + 14) + '" y="93" font-family="Inter" font-weight="600" font-size="16" letter-spacing="3" fill="#ddd">' + lab + '</text>';
  document.getElementById('s').innerHTML = o;
}
</script></body></html>`;
(async () => {
  const f = path.join(OUT, 'board.html'); fs.writeFileSync(f, html);
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 } });
  await p.goto('file://' + f); await p.evaluate(() => document.fonts.ready);
  for (const spec of specs) {
    const dir = path.join(OUT, spec.id); fs.mkdirSync(dir, { recursive: true });
    const n = Math.round(spec.dur * FPS); const done = fs.readdirSync(dir).length;
    if (done === n && !process.env.FORCE) { console.log(spec.id, 'cached'); continue; }
    for (let i = 0; i < n; i++) {
      await p.evaluate(([s, t]) => render(s, t), [spec, i / FPS]);
      await p.screenshot({ path: path.join(dir, String(i).padStart(5, '0') + '.jpg'), type: 'jpeg', quality: 90 });
    }
    console.log(spec.id, n, 'frames');
  }
  await b.close();
})();
