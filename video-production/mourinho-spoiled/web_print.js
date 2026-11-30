// Real article screenshot with lime highlights applied inside the page.
// list: node web_print.js list <url>      shot: node web_print.js shot <url> <out_prefix> '<json {hl:[...], date:"..", body:["start of para", ...], w:790}>'
const { chromium } = require('playwright');
const [mode, url, out, cfgS] = process.argv.slice(2); const cfg = cfgS ? JSON.parse(cfgS) : {};
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1440, height: 1000 }, deviceScaleFactor: 2, userAgent: 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36' });
  await p.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 }); await p.waitForTimeout(6000);
  for (const t of ['Accept All', 'Accept all', 'I Accept', 'Accept', 'Agree', 'AGREE', 'Got it', 'Continue']) { const btn = p.getByRole('button', { name: t }).first(); if (await btn.count()) { try { await btn.click({ timeout: 1200 }); await p.waitForTimeout(600); } catch (e) {} } }
  await p.evaluate(() => {
    document.querySelectorAll('[id*=onetrust],[class*=cookie],[id*=cookie],[class*=consent],[id*=consent],[id*=didomi],[class*=qc-cmp],[id*=sp_message],[class*=sp_message],iframe[src*=consent]').forEach(e => e.remove());
    for (const e of document.querySelectorAll('body *')) { const s = getComputedStyle(e); if ((s.position === 'fixed' || s.position === 'sticky') && e.getBoundingClientRect().height > 40) e.remove(); }
    document.documentElement.style.overflow = 'auto'; document.body.style.overflow = 'auto';
  });
  if (mode === 'list') {
    const r = await p.evaluate(() => { const h = document.querySelector('h1'); const out = [['H1', h ? h.innerText : '-']];
      document.querySelectorAll('time,[class*=date],[class*=Date],[class*=timestamp]').forEach((e, i) => { if (i < 6 && e.innerText.trim()) out.push(['DATE', e.innerText.trim().slice(0, 60)]); });
      document.querySelectorAll('p').forEach(e => { const t = e.innerText.trim(); if (t.length > 50) out.push([Math.round(e.getBoundingClientRect().top + scrollY), t.slice(0, 230)]); }); return out; });
    r.slice(0, 40).forEach(x => console.log(x[0], '|', x[1])); await b.close(); return;
  }
  const info = await p.evaluate((cfg) => {
    const css = document.createElement('style');
    css.textContent = `mark.hl{background:linear-gradient(180deg,transparent 52%,rgba(198,255,0,.95) 52%,rgba(198,255,0,.95) 92%,transparent 92%)!important;color:inherit!important;padding:0 2px}.dt{display:inline-block!important;outline:3px solid #C6FF00!important;outline-offset:5px;border-radius:999px;padding:0 6px}`;
    document.head.appendChild(css);
    const done = []; const norm = t => t.replace(/[\u2018\u2019\u02BC]/g, "'").replace(/[\u201C\u201D]/g, '"').replace(/\u00A0/g, ' ');
    const mark = (root, needle) => {
      const tw = document.createTreeWalker(root, NodeFilter.SHOW_TEXT); const nodes = []; let full = '';
      while (tw.nextNode()) { nodes.push([tw.currentNode, full.length]); full += tw.currentNode.nodeValue; }
      const i = norm(full).indexOf(norm(needle)); if (i < 0) return false; const j = i + needle.length;
      for (const [n, off] of nodes) { const a = Math.max(i, off), z = Math.min(j, off + n.nodeValue.length); if (a >= z) continue;
        const r = document.createRange(); r.setStart(n, a - off); r.setEnd(n, z - off); const m = document.createElement('mark'); m.className = 'hl'; r.surroundContents(m); }
      return true; };
    for (const n of cfg.hl || []) { for (const el of document.querySelectorAll('h1,p')) { if (mark(el, n)) { done.push(n.slice(0, 20)); break; } } }
    if (cfg.date) for (const el of document.querySelectorAll('time,span,div,p')) if (el.childElementCount === 0 && el.textContent.trim() === cfg.date) { el.classList.add('dt'); done.push('date'); break; }
    document.querySelectorAll('[class*=spinner],[class*=Spinner],[class*=loading],[class*=Loading]').forEach(e => e.remove());
    const h1 = document.querySelector('h1').getBoundingClientRect();
    const paras = (cfg.body || []).map(t => { for (const el of document.querySelectorAll('p')) if (el.innerText.trim().startsWith(t)) { const q = el.getBoundingClientRect(); return [q.top + scrollY, q.bottom + scrollY, q.left]; } return null; }).filter(Boolean);
    return { done, h1: [h1.left, h1.top + scrollY], paras };
  }, cfg);
  console.log(JSON.stringify(info));
  const w = cfg.w || 820, x = Math.max(0, info.h1[0] - 50);
  await p.evaluate(y => window.scrollTo(0, y), Math.max(0, info.h1[1] - 160)); await p.waitForTimeout(700);
  let sy = await p.evaluate(() => scrollY);
  await p.screenshot({ path: out + '_top.png', clip: { x, y: info.h1[1] - 110 - sy, width: w, height: cfg.th || 820 } });
  if (info.paras.length) {
    const top = Math.min(...info.paras.map(q => q[0])), bot = Math.max(...info.paras.map(q => q[1]));
    await p.evaluate(y => window.scrollTo(0, y), top - 150); await p.waitForTimeout(700); sy = await p.evaluate(() => scrollY);
    await p.screenshot({ path: out + '_body.png', clip: { x: Math.max(0, info.paras[0][2] - 50), y: top - 40 - sy, width: w, height: Math.min(980, bot - top + 80) } });
  }
  await b.close();
})();
