// comps.js — Beyond Success editorial components for the full film. Each C[type](p) returns [html, upd(el,t,pr)].
// t = seconds since shot start, pr = 0..1 progress. Timeline comes from timeline.js (window.TL).
const P = n => n.startsWith('assets/') ? n : 'assets/photos/' + n;
const SEQ = (d, i) => `assets/seq/${d}/${String(i).padStart(3, '0')}.jpg`;
const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x));
const io = x => .5 - Math.cos(Math.PI * cl(x)) / 2;
const oc = x => 1 - Math.pow(1 - cl(x), 3);
const rise = (t, t0, dur = .3) => oc((t - t0) / dur);
const H = (cls, css, html = '') => `<div class="abs ${cls}" style="${css}">${html}</div>`;
const q = (el, s) => el.querySelector(s), qa = (el, s) => [...el.querySelectorAll(s)];
function cam(el, p, s0, s1, fx = 50, fy = 40) { const s = s0 + (s1 - s0) * io(p); el.style.transformOrigin = `${fx}% ${fy}%`; el.style.transform = `scale(${s})`; }
const GRAIN = '<div class="grain"></div>', VIG = '<div class="vig"></div>';
const TOPSHADE = '<div class="abs" style="left:0;right:0;top:0;height:300px;background:linear-gradient(rgba(0,0,0,.72),transparent)"></div>';
const BOTSHADE = '<div class="abs" style="left:0;right:0;bottom:0;height:420px;background:linear-gradient(transparent,rgba(0,0,0,.75))"></div>';
const ACC = { sky: 'var(--sky)', gold: 'var(--gold)', city: 'var(--city)', barca: 'var(--barca)', risk: 'var(--risk)', lime: 'var(--lime)', rma: '#E9E6DF' };
const slate = (txt, acc = 'lime') => H('slate', 'opacity:0;text-shadow:0 1px 5px rgba(0,0,0,.9),0 0 18px rgba(0,0,0,.8)', `<i style="background:${ACC[acc]}"></i><span class="lbl">${txt}</span>`);
const lt = (name, role, acc = 'lime') => H('LT', 'left:96px;top:54px;opacity:0;text-shadow:0 2px 6px rgba(0,0,0,.9),0 0 26px rgba(0,0,0,.95),0 0 60px rgba(0,0,0,.8)', `<div style="font:400 64px/1 InstSerif">${name}</div><div class="src" style="margin-top:6px">${role}</div><div style="width:120px;height:4px;background:${ACC[acc]};margin-top:14px"></div>`);
const label = (txt, pos = 'right:96px;bottom:54px') => H('src LB', pos, txt);
function ovUpd(el, t, p, subs) {   // shared overlay behaviour: slate / lower third fade in, subtitles by time
  const s = q(el, '.slate'); if (s) { const r = rise(t, .25); s.style.opacity = r; s.style.transform = `translateY(${(1 - r) * 12}px)`; }
  const l = q(el, '.LT'); if (l) l.style.opacity = rise(t, .3);
  (subs || []).forEach((x, i) => { const e = q(el, '.SB' + i); if (e) e.style.opacity = t >= x[0] && t < x[1] ? 1 : 0; });
}
const subsHtml = subs => (subs || []).map((x, i) => H('sub SB' + i, 'opacity:0', x[2])).join('');
const C = {};
// ---- footage: frame sequence (cropped clip) -------------------------------------------------
C.video = p => [`<img class="cover grade L" src="${SEQ(p.seq, 1)}" style="${p.bw ? 'filter:grayscale(1) contrast(1.1) brightness(.8)' : ''}">${VIG}${p.lt || p.slate ? TOPSHADE : ''}${p.subs ? BOTSHADE : ''}
    ${p.slate ? slate(p.slate, p.acc) : ''}${p.lt ? lt(p.lt[0], p.lt[1], p.acc) : ''}${p.label ? label(p.label) : ''}${subsHtml(p.subs)}${GRAIN}`,
  (el, t, pr) => { const f = q(el, '.L'); f.src = SEQ(p.seq, 1 + Math.min(p.n - 1, Math.floor((t + (p.off || 0)) * (p.r || 30) + (p.r ? .01 : 0))));
    const z = p.punch != null && t >= p.punch ? (p.z || 1.14) : 1; cam(f, pr, (p.s || [1, 1.05])[0] * z, (p.s || [1, 1.05])[1] * z, ...(p.f || [50, 40])); ovUpd(el, t, pr, p.subs); }];
// ---- photo, full frame or framed panel for vertical/small photos -----------------------------
C.photo = p => {
  const img = p.panel
    ? `<img class="cover BG" src="${P(p.img)}" style="filter:blur(28px) brightness(.35) saturate(.7);transform:scale(1.15)"><img class="abs L" src="${P(p.img)}" style="${p.panel === 'left' ? 'left:150px' : p.panel === 'right' ? 'right:150px' : 'left:50%;margin-left:-330px'};top:90px;height:900px;width:660px;object-fit:cover;object-position:${p.pos || '50% 25%'};box-shadow:0 30px 70px rgba(0,0,0,.6);border:10px solid #f4f1ea;${p.bw ? 'filter:grayscale(1)' : ''}">`
    : p.pan ? `<img class="abs grade L" src="${P(p.img)}" style="left:0;top:0;width:1920px;height:auto;${p.bw ? 'filter:grayscale(1) contrast(1.1) brightness(.75)' : ''}">`
    : `<img class="cover grade L" src="${P(p.img)}" style="object-position:${p.pos || '50% 30%'};${p.bw ? 'filter:grayscale(1) contrast(1.1) brightness(.75)' : ''}">`;
  return [`${img}${VIG}${p.lt || p.slate ? TOPSHADE : ''}${p.subs ? BOTSHADE : ''}${p.tint ? `<div class="abs" style="inset:0;background:${p.tint}"></div>` : ''}
    ${p.slate ? slate(p.slate, p.acc) : ''}${p.lt ? lt(p.lt[0], p.lt[1], p.acc) : ''}${p.label ? label(p.label) : ''}${p.tag ? H('TAG', 'left:96px;bottom:70px;padding:12px 22px;background:var(--risk);font:700 26px Inter;letter-spacing:.16em', p.tag) : ''}${subsHtml(p.subs)}${GRAIN}`,
  (el, t, pr) => { const s = p.s || [1.0, 1.09];
    if (p.pan) { const L = q(el, '.L'), over = p.over, y = (p.pan[0] + (p.pan[1] - p.pan[0]) * io(pr)) / 100; L.style.transformOrigin = '0 0'; L.style.transform = `translate3d(0,${-over * y}px,0)`; }
    else cam(q(el, '.L'), pr, s[0], s[1], ...(p.f || [50, 35])); ovUpd(el, t, pr, p.subs); }];
};
// ---- chapter reset ----------------------------------------------------------------------------
C.chapter = p => [`<img class="cover L" src="${P(p.img)}" style="object-position:${p.pos || '50% 30%'};filter:grayscale(1) brightness(.62)">
    <div class="abs" style="inset:0;background:linear-gradient(90deg,rgba(16,19,23,.95) 35%,rgba(16,19,23,.3))"></div>
    ${H('K', 'left:96px;top:330px;font:500 28px Inter;letter-spacing:.2em;color:' + ACC[p.acc || 'lime'], p.kicker)}
    ${H('T', 'left:90px;top:385px;font:700 170px/0.9 Barlow;letter-spacing:-.005em;clip-path:inset(0 100% 0 0)', p.title)}
    ${p.sub ? H('S', 'left:100px;top:' + (p.title.includes('<br>') ? 720 : 570) + 'px;font:500 34px Inter;color:#cfd3d8;opacity:0', p.sub) : ''}${GRAIN}`,
  (el, t, pr) => { cam(q(el, '.L'), pr, 1.0, 1.05, 70, 35); q(el, '.T').style.clipPath = `inset(0 ${100 - 100 * rise(t, .1, .45)}% 0 0)`; const s = q(el, '.S'); if (s) s.style.opacity = rise(t, .6); q(el, '.K').style.opacity = rise(t, 0, .25); }];
// ---- quote card ---------------------------------------------------------------------------------
C.quote = p => [`<img class="abs L" src="${P(p.img)}" style="right:0;top:0;width:58%;height:100%;object-fit:cover;object-position:${p.pos || '50% 25%'};filter:grayscale(1) brightness(.6)">
    <div class="abs" style="inset:0;background:linear-gradient(90deg,var(--ink) 44%,rgba(16,19,23,.15))"></div>
    ${H('', 'left:96px;top:54px', `<span class="lbl" style="color:${ACC[p.acc || 'lime']}">${p.kicker || 'On the record'}</span>`)}
    ${H('', 'left:88px;top:150px;font:700 200px/1 Barlow;color:' + ACC[p.acc || 'lime'], '“')}
    ${H('Q', 'left:96px;top:330px;width:1000px;font:700 58px/1.28 Inter', p.text)}
    ${H('W', 'left:96px;bottom:150px;opacity:0', `<div style="font:700 40px Inter">${p.who}</div><div class="src" style="margin-top:8px">${p.src}</div>`)}
    ${p.note ? label(p.note, 'left:96px;bottom:54px') : ''}${GRAIN}`,
  (el, t, pr) => { cam(q(el, '.L'), pr, 1.0, 1.07, 50, 30); const Q = q(el, '.Q'); const r = rise(t, .15, .4); Q.style.opacity = r; Q.style.transform = `translateY(${(1 - r) * 14}px)`; q(el, '.W').style.opacity = rise(t, .6); }];
// ---- big statement on black (turn) ------------------------------------------------------------
C.statement = p => [`<div class="abs" style="inset:0;background:#07080a"></div>${H('T', 'left:96px;right:96px;top:50%;transform:translateY(-50%);font:800 120px/1.04 Inter;letter-spacing:-.02em;opacity:0', p.text)}${GRAIN}`,
  (el, t) => { const T = q(el, '.T'); const r = rise(t, .25, .45); T.style.opacity = r; T.style.transform = `translateY(calc(-50% + ${(1 - r) * 18}px))`; }];
// ---- process calendar (chapter 3) ----------------------------------------------------------------
C.calendar = p => {
  const D = p.items; const w = (1920 - 192) / D.length;
  return [`<div class="abs" style="inset:0;background:radial-gradient(ellipse at 40% 40%,#1a1d22,#0b0c0f)"></div>${slate(p.title, 'risk')}
    <div class="abs" style="left:96px;right:96px;top:600px;height:3px;background:rgba(255,255,255,.2)"></div>
    ${D.map((d, i) => H('D' + i, `left:${96 + i * w}px;top:330px;width:${w - 30}px;opacity:0`, `<div style="font:700 66px/1 Barlow;color:${d[2] || '#fff'}">${d[0]}</div><div style="font:700 30px/1.2 Inter;margin-top:16px">${d[1]}</div>
      <div style="position:absolute;top:258px;left:0;width:22px;height:22px;border-radius:50%;background:${d[2] || '#fff'}"></div>`)).join('')}
    ${label(p.src || 'Sources: Premier League, Sky Sports, Manchester City', 'left:96px;bottom:54px')}${GRAIN}`,
  (el, t, pr) => { D.forEach((d, i) => { const e = q(el, '.D' + i); const r = rise(t, (p.at ? p.at[i] : .2 + i * .5), .35); e.style.opacity = r * (i <= (p.hi ?? 99) ? 1 : .35); e.style.transform = `translateY(${(1 - r) * 16}px)`; }); }];
};
// ---- document highlight (paper with real quoted line) -------------------------------------------
C.doc = p => [`<div class="abs" style="inset:0;background:#0c0e11"></div>
    <div class="abs PG paper" style="left:240px;top:150px;width:1440px;padding:56px 70px 64px;transform:rotate(-1.2deg);box-shadow:0 30px 70px rgba(0,0,0,.6)">
      <div style="display:flex;justify-content:space-between;font:700 22px Inter;letter-spacing:.14em;color:#5b6168"><span>${p.head}</span><span>${p.date}</span></div>
      <div style="height:3px;background:var(--ink);margin:18px 0 30px"></div>
      ${(p.pre || []).map(x => `<div style="height:16px;background:#cfc9bc;margin-bottom:22px;width:${x}%"></div>`).join('')}
      <div style="font:600 52px/1.32 Inter">${p.text.replace(/\*(.+?)\*/g, '<span class="hl" style="background:linear-gradient(transparent 52%,rgba(217,67,66,.45) 52%,rgba(217,67,66,.45) 94%,transparent 94%);background-repeat:no-repeat;background-size:0% 100%">$1</span>')}</div>
      ${(p.post || []).map(x => `<div style="height:16px;background:#cfc9bc;margin-top:26px;width:${x}%"></div>`).join('')}
    </div>${label(p.src, 'left:96px;bottom:54px')}${GRAIN}`,
  (el, t, pr) => { const g = q(el, '.PG'); g.style.transform = `rotate(-1.2deg) scale(${1 + .06 * io(pr)})`; g.style.opacity = rise(t, 0, .3); qa(el, '.hl').forEach((h, i) => h.style.backgroundSize = `${100 * rise(t, .8 + i * .5, .5)}% 100%`); }];
// ---- scenarios (decision tree) -----------------------------------------------------------------
const SC = [['01', 'SUCCESSFUL APPEAL', 'Findings overturned or reduced', 'City keep full control of any negotiation'],
            ['02', 'FINANCIAL PENALTY', 'A fine, no sporting sanction', 'No automatic change to where Haaland plays'],
            ['03', 'POINTS DEDUCTION', 'Size decided by the commission', 'Europe or league status could be at risk'],
            ['04', 'EXPULSION', 'Possible, not the same as relegation', 'Club would have to re-apply to the pyramid']];
C.scenarios = p => [`<div class="abs" style="inset:0;background:#0d0f12"></div>${slate('What could actually happen?', 'risk')}
    ${SC.map((c, i) => `<div class="abs S${i}" style="left:${96 + (i % 2) * 870}px;top:${190 + Math.floor(i / 2) * 370}px;width:858px;height:340px;padding:40px 44px;opacity:0">
      <div class="BGc" style="position:absolute;inset:0;background:#171a1f;border-left:8px solid rgba(255,255,255,.2)"></div>
      <div style="position:relative"><div class="N" style="font:700 80px/1 Barlow;color:#9aa0a7">${c[0]}</div><div style="font:800 50px Inter;margin-top:10px">${c[1]}</div>
      <div style="font:500 30px Inter;margin-top:14px;opacity:.85">${c[2]}</div><div style="font:500 30px Inter;margin-top:6px;opacity:.85">${c[3]}</div></div></div>`).join('')}
    ${label('Scenarios only · no probabilities assigned · sanctions not yet decided', 'left:96px;bottom:40px')}${GRAIN}`,
  (el, t) => { SC.forEach((c, i) => { const e = q(el, '.S' + i); const show = p.all || i <= p.hi; const act = i === p.hi;
      e.style.opacity = show ? (act || p.all ? 1 : .45) * rise(t, p.all ? .1 + i * .25 : (act ? .1 : 0), .3) : 0;
      const b = q(e, '.BGc'); b.style.background = act ? 'var(--paper)' : '#171a1f'; b.style.borderLeftColor = act ? 'var(--risk)' : 'rgba(255,255,255,.2)';
      e.style.color = act ? 'var(--ink)' : '#fff'; q(e, '.N').style.color = act ? 'var(--risk)' : '#9aa0a7'; }); }];
// ---- illustrative league table with deduction ----------------------------------------------------
C.table = p => { const rows = p.rows;
  return [`<div class="abs" style="inset:0;background:#0d0f12"></div>${slate('Illustrative table · hypothetical deduction', 'risk')}
    <div class="abs" style="left:420px;top:150px;width:1080px">${rows.map((r, i) => `<div class="R R${i}" style="display:flex;align-items:center;height:72px;border-bottom:1px solid rgba(255,255,255,.12);font:700 36px Inter;${r[2] ? 'background:rgba(134,191,232,.14)' : ''}">
      <div style="width:80px;color:#8a9098;font-family:Barlow;font-size:44px">${i + 1}</div><div style="flex:1">${r[0]}</div><div class="PT" style="width:160px;text-align:right;font:700 48px Barlow">${r[1]}</div></div>`).join('')}</div>
    ${H('X', 'left:1540px;top:0;font:700 64px Barlow;color:var(--risk);opacity:0', p.minus)}
    ${label('Illustration only · not a prediction · no sanction has been decided', 'left:96px;bottom:54px')}${GRAIN}`,
  (el, t, pr) => { const k = rows.findIndex(r => r[2]); const r = rise(t, 1.2, .5); const rowH = 72;
    const from = k, to = p.to; const pos = from + (to - from) * io((t - 1.6) / 1.2);
    const R = q(el, '.R' + k); R.style.transform = `translateY(${(pos - from) * rowH}px)`; R.style.position = 'relative'; R.style.zIndex = 2; R.style.background = 'rgba(217,67,66,.25)';
    rows.forEach((x, i) => { if (i === k) return; const e = q(el, '.R' + i); const shift = (i > from && i <= to && pos >= i - .5) ? -rowH : 0; e.style.transform = `translateY(${shift}px)`; e.style.transition = 'none'; });
    const X = q(el, '.X'); X.style.top = (150 + pos * rowH + 4) + 'px'; X.style.opacity = r; q(R, '.PT').textContent = t > 1.2 ? p.after : rows[k][1]; }];
};
// ---- split two-up -----------------------------------------------------------------------------
C.split = p => [`<div class="abs LH" style="left:0;top:0;width:50%;height:100%;overflow:hidden">${p.limg ? `<img class="cover A" src="${P(p.limg)}" style="object-position:${p.lpos || '50% 30%'};filter:saturate(.8) brightness(.78)">` : ''}<div class="abs" style="inset:0;background:${p.ltint || 'rgba(0,0,0,.2)'}"></div></div>
    <div class="abs RH" style="right:0;top:0;width:50%;height:100%;overflow:hidden">${p.rimg ? `<img class="cover B" src="${P(p.rimg)}" style="object-position:${p.rpos || '50% 30%'};filter:saturate(.8) brightness(.78)">` : ''}<div class="abs" style="inset:0;background:${p.rtint || 'rgba(0,0,0,.2)'}"></div></div>
    <div class="abs" style="left:50%;top:0;width:3px;height:100%;background:#fff;margin-left:-1px"></div>
    ${p.center ? `<img class="abs HC" src="${P(p.center)}" style="left:50%;bottom:0;height:${p.ch || 820}px;transform:translateX(-50%);opacity:0">` : ''}
    ${H('', 'left:96px;top:' + (p.ty || 70) + 'px', `<div class="lbl" style="color:${ACC[p.lacc || 'city']}">${p.lk || ''}</div><div style="font:700 ${p.fs || 84}px/1 Barlow;margin-top:8px">${p.lt}</div>`)}
    ${H('', 'right:96px;top:' + (p.ty || 70) + 'px;text-align:right', `<div class="lbl" style="color:${ACC[p.racc || 'risk']}">${p.rk || ''}</div><div style="font:700 ${p.fs || 84}px/1 Barlow;margin-top:8px">${p.rt}</div>`)}
    ${p.band ? H('BD', 'left:50%;bottom:54px;transform:translateX(-50%);background:rgba(16,19,23,.9);padding:16px 28px;white-space:nowrap;font:700 28px Inter;letter-spacing:.14em;opacity:0', p.band) : ''}${GRAIN}`,
  (el, t, pr) => { const w = io(t / .45); q(el, '.LH').style.clipPath = `inset(0 ${100 - 100 * w}% 0 0)`; q(el, '.RH').style.clipPath = `inset(0 0 0 ${100 - 100 * w}%)`;
    const A = q(el, '.A'), B = q(el, '.B'); if (A) cam(A, pr, 1, 1.06); if (B) cam(B, pr, 1.06, 1);
    const h = q(el, '.HC'); if (h) { const r = rise(t, .45, .4); h.style.opacity = r; h.style.transform = `translateX(-50%) translateY(${(1 - r) * 40}px) scale(${1 + .03 * io(pr)})`; }
    const b = q(el, '.BD'); if (b) b.style.opacity = rise(t, .9); }];
// ---- three decision cards (callback) ------------------------------------------------------------
const CARDS = [['01', 'THE APPEAL', 'var(--risk)', 'DOC', 'London · decision due early 2027'], ['02', 'THE PLAYER', 'var(--city)', 'hcel_17.jpg', 'Contract until 2034'], ['03', 'BARCELONA', 'var(--barca)', 'nou_00.jpg', 'Can they make it work?']];
C.cards = p => [`<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 40%,#1a1e24,#090b0d)"></div>${slate(p.title || 'Three decisions')}
    ${CARDS.map((c, i) => `<div class="card C${i}" style="left:${150 + i * 560}px;top:230px;opacity:0;background:#111">
      ${c[3] == 'DOC' ? `<div style="position:absolute;inset:0;background:#1a1d22"><div class="paper" style="position:absolute;left:60px;top:70px;width:400px;height:330px;padding:30px;transform:rotate(-3deg)"><div style="font:700 16px Inter;letter-spacing:.14em;color:#555">APPEAL BOARD · LONDON</div><div style="font:700 110px/1 Barlow;color:var(--risk);margin-top:10px">114</div><div style="font:700 18px Inter;letter-spacing:.1em">BREACHES · CONTESTED</div>${[90, 75, 85].map(w => `<div style="height:10px;background:#c9c3b6;margin-top:14px;width:${w}%"></div>`).join('')}</div></div>` : `<img src="${P(c[3])}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:50% 70%">`}
      <div style="position:absolute;inset:0;background:linear-gradient(transparent 35%,rgba(10,12,14,.92))"></div>
      <div style="position:absolute;left:0;top:0;width:100%;height:10px;background:${c[2]}"></div>
      <div style="position:absolute;left:36px;bottom:40px"><div style="font:700 120px/0.9 Barlow;color:${c[2]}">${c[0]}</div><div style="font:800 52px Inter;margin-top:8px">${c[1]}</div><div class="src" style="margin-top:10px;font-size:20px">${(p.notes || [])[i] || c[4]}</div></div>
      <div class="CK" style="position:absolute;right:26px;top:30px;width:64px;height:64px;border-radius:50%;border:3px solid ${c[2]};opacity:0;font:700 38px Inter;display:flex;align-items:center;justify-content:center;color:${c[2]}">?</div></div>`).join('')}
    ${p.link ? `<svg class="abs LK" style="left:0;top:0" width="1920" height="1080"><path d="M410 880 C 600 960, 760 960, 970 880 S 1340 800, 1530 880" stroke="var(--lime)" stroke-width="4" fill="none" stroke-dasharray="1400" stroke-dashoffset="1400"/></svg>` : ''}${GRAIN}`,
  (el, t, pr) => { CARDS.forEach((c, i) => { const r = rise(t, (p.cs ?? .2) + i * .4, .35), e = q(el, '.C' + i); const act = p.hi == null || p.hi === i;
      e.style.opacity = r * (act ? 1 : .35); e.style.transform = `translateY(${(1 - r) * 40}px) rotate(${[-2.5, 1, 3][i] * (0.4 + .6 * r)}deg) scale(${(act && p.hi != null ? 1.04 : 1) + .02 * io(pr)})`;
      if (p.link) q(e, '.CK').style.opacity = rise(t, 1.6 + i * .3); });
    const L = q(el, '.LK path'); if (L) L.style.strokeDashoffset = 1400 * (1 - io((t - 2.2) / 1.4)); ovUpd(el, t, pr); }];
// ---- simple graphic list (costs / checklist) ------------------------------------------------------
C.list = p => [`<div class="abs" style="inset:0;background:${p.bg || '#0d0f12'}"></div>${slate(p.title, p.acc)}
    ${p.items.map((x, i) => H('I' + i, `left:${p.cols ? 96 + (i % 2) * 870 : 96}px;top:${p.cols ? 200 + Math.floor(i / 2) * 360 : 190 + i * 190}px;width:${p.cols ? 840 : 1728}px;height:${p.cols ? 330 : 170}px;background:#171a1f;border-left:8px solid ${ACC[p.acc || 'lime']};padding:${p.cols ? '44px' : '34px 44px'};opacity:0`,
      `<div style="display:flex;gap:30px;align-items:baseline"><div style="font:700 ${p.cols ? 90 : 76}px/1 Barlow;color:${ACC[p.acc || 'lime']}">${String(i + 1).padStart(2, '0')}</div><div><div style="font:800 ${p.cols ? 54 : 48}px/1.1 Inter">${x[0]}</div><div style="font:500 30px/1.3 Inter;color:#c4c9cf;margin-top:12px">${x[1] || ''}</div></div></div>`)).join('')}
    ${p.note ? label(p.note, 'left:96px;bottom:40px') : ''}${GRAIN}`,
  (el, t) => { p.items.forEach((x, i) => { const e = q(el, '.I' + i); const r = rise(t, (p.at ? p.at[i] : .2 + i * .45), .3); e.style.opacity = r; e.style.transform = `translateX(${(1 - r) * -24}px)`; }); }];
// ---- the five minutes (score + goal timeline) -------------------------------------------------------
C.minutes = p => [`<img class="cover L" src="${P('nou_00.jpg')}" style="filter:brightness(.3) saturate(.6)"><div class="abs" style="inset:0;background:linear-gradient(180deg,rgba(11,20,50,.5),rgba(140,36,68,.35))"></div>
    ${slate('Camp Nou · 8 December 2026 · Champions League', 'barca')}
    ${H('SC paper', 'left:50%;top:170px;transform:translateX(-50%);padding:24px 44px;font:700 88px/1 Barlow;white-space:nowrap', 'BARCELONA 2–1 MAN CITY')}
    <div class="abs" style="left:160px;right:160px;top:640px;height:6px;background:rgba(255,255,255,.25)"></div>
    <div class="abs BAR" style="left:${160 + 1600 * 73 / 90}px;top:636px;height:14px;width:0;background:var(--lime)"></div>
    ${[[34, 'Fermín', 'var(--barca)'], [73, 'Haaland', 'var(--city)'], [78, 'Raphinha', 'var(--barca)']].map((g, i) => H('G' + i, `left:${160 + 1600 * g[0] / 90 - 10}px;top:${i == 2 ? 680 : 520}px;opacity:0`,
      `<div style="font:700 70px/1 Barlow;color:${g[2]}">${g[0]}′</div><div style="font:700 30px Inter">${g[1]}</div>`)).join('')}
    ${H('F', 'left:50%;top:820px;transform:translateX(-50%);font:700 54px Barlow;letter-spacing:.04em;color:var(--lime);opacity:0;white-space:nowrap', 'FIVE MINUTES')}
    ${label('Graphic · no match footage', 'right:96px;bottom:54px')}${GRAIN}`,
  (el, t, pr) => { cam(q(el, '.L'), pr, 1, 1.06); [0, 1, 2].forEach(i => q(el, '.G' + i).style.opacity = rise(t, [.2, .9, 2.0][i])); q(el, '.BAR').style.width = 1600 * 5 / 90 * io((t - 1.2) / .9) + 'px'; q(el, '.F').style.opacity = rise(t, 2.3); ovUpd(el, t, pr); }];
// ---- contract document (illustrative) ---------------------------------------------------------------
C.contract = p => [`<div class="abs" style="inset:0;background:#0d0f12"></div>
    <div class="abs PG paper" style="left:520px;top:80px;width:880px;height:1000px;padding:70px;transform:rotate(1.5deg);box-shadow:0 30px 70px rgba(0,0,0,.6)">
      <div style="font:700 22px Inter;letter-spacing:.16em;color:#555">PLAYER CONTRACT · MANCHESTER CITY FC</div>
      <div style="font:800 56px/1.1 Inter;margin-top:26px">Erling Braut Haaland</div>
      ${[92, 80, 88, 70].map(w => `<div style="height:14px;background:#cfc9bc;margin-top:24px;width:${w}%"></div>`).join('')}
      <div style="margin-top:44px;font:600 40px Inter">Term ends: <span class="hl" style="font:700 64px Barlow;background:linear-gradient(transparent 55%,rgba(134,191,232,.7) 55%,rgba(134,191,232,.7) 92%,transparent 92%);background-repeat:no-repeat;background-size:0% 100%">JUNE 2034</span></div>
      ${[86, 94, 60, 90, 78].map(w => `<div style="height:14px;background:#cfc9bc;margin-top:24px;width:${w}%"></div>`).join('')}
      <div style="margin-top:44px;font:600 34px Inter;color:#777">Release clause for sanctions: <span style="color:var(--risk)">none publicly verified</span></div>
    </div>${H('src', 'left:96px;bottom:54px', 'Illustrative layout · not the real contract')}${GRAIN}`,
  (el, t, pr) => { q(el, '.PG').style.transform = `rotate(1.5deg) scale(${1 + .06 * io(pr)})`; q(el, '.hl').style.backgroundSize = `${100 * rise(t, .8, .5)}% 100%`; }];
// ---- end card -------------------------------------------------------------------------------------
C.end = p => [`<div class="abs" style="inset:0;background:#08090b"></div>
    ${H('', 'left:96px;top:120px', '<span class="lbl" style="color:var(--lime)">Beyond Success</span>')}
    ${H('', 'left:96px;top:190px;font:700 90px/1 Barlow', 'WATCH NEXT')}
    <div class="abs" style="left:96px;top:330px;width:1020px;height:574px;border:2px solid rgba(255,255,255,.25)"></div>
    <div class="abs" style="left:1250px;top:330px;width:574px;height:574px;border:2px solid rgba(255,255,255,.25);border-radius:50%"></div>${GRAIN}`, () => {}];
// ---- legacy shots from the approved preview (stage.html) are imported verbatim as type 'pre' --------
// ---- big number ------------------------------------------------------------------------------------
C.number = p => [`<div class="abs" style="inset:0;background:radial-gradient(ellipse at 30% 50%,#1b1f25,#0b0d10)"></div>
    ${p.img ? `<img class="abs L" src="${P(p.img)}" style="right:0;top:0;width:55%;height:100%;object-fit:cover;object-position:${p.pos || '50% 25%'};filter:grayscale(.1) brightness(.92)"><div class="abs" style="inset:0;background:linear-gradient(90deg,#0d0f12 45.2%,rgba(13,15,18,.5) 60%,rgba(13,15,18,0) 78%)"></div>` : ''}
    ${slate(p.kicker, p.acc)}${H('N', 'left:90px;top:200px;font:700 400px/0.86 Barlow;opacity:0', p.n)}
    <div class="abs U" style="left:104px;top:560px;height:10px;width:0;background:${ACC[p.acc || 'lime']}"></div>
    ${H('K', 'left:100px;top:600px;width:900px;font:800 60px/1.1 Inter;opacity:0', p.cap)}${p.sub ? H('K2', 'left:100px;top:760px;width:900px;font:500 32px Inter;color:#cfd3d8;opacity:0', p.sub) : ''}
    ${p.src ? label(p.src, 'left:96px;bottom:54px') : ''}${GRAIN}`,
  (el, t, pr) => { const n = q(el, '.N'); const r = rise(t, .05, .22); n.style.opacity = r; n.style.transform = `translateY(${(1 - r) * 30}px)`; const L = q(el, '.L'); if (L) cam(L, pr, 1, 1.07, 50, 30);
    q(el, '.U').style.width = 640 * rise(t, .35, .3) + 'px'; q(el, '.K').style.opacity = rise(t, .5); const k2 = q(el, '.K2'); if (k2) k2.style.opacity = rise(t, 1.0); ovUpd(el, t, pr); }];
// ---- TV monitor (low-res studio footage shown inside an editorial frame) ---------------------------
C.monitor = p => [`<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 40%,#22262d,#0a0b0d)"></div>
    <div class="abs MON" style="left:210px;top:100px;width:1500px;height:844px;background:#000;border:14px solid #15171b;border-radius:6px;box-shadow:0 40px 90px rgba(0,0,0,.7),0 0 0 2px rgba(255,255,255,.08);overflow:hidden">
      <img class="L" src="${SEQ(p.seq, 1)}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;filter:contrast(1.05) saturate(.9)">
      <div style="position:absolute;inset:0;background:repeating-linear-gradient(transparent 0 3px,rgba(0,0,0,.06) 3px 4px)"></div></div>
    ${H('', 'left:210px;top:42px', `<span class="lbl" style="color:${ACC[p.acc || 'lime']}">${p.kicker || ''}</span>`)}
    ${p.lt ? H('LT', 'left:250px;top:770px;opacity:0;background:rgba(10,10,12,.85);padding:16px 26px', `<div style="font:700 40px Inter">${p.lt[0]}</div><div class="src" style="margin-top:4px">${p.lt[1]}</div>`) : ''}
    ${(p.subs || []).map((x, i) => H('sub SB' + i, 'opacity:0;bottom:40px', x[2])).join('')}${GRAIN}`,
  (el, t, pr) => { const f = q(el, '.L'); f.src = SEQ(p.seq, 1 + Math.min(p.n - 1, Math.floor(t * 30))); const m = q(el, '.MON'); m.style.transform = `scale(${1 + .04 * io(pr)})`; ovUpd(el, t, pr, p.subs); }];
// ---- results run + counters (motion stats) ----------------------------------------------------------
C.results = p => { const R = p.rows; const bg = p.img ? `<img class="cover L" src="${P(p.img)}" style="object-position:${p.pos || '50% 50%'};filter:saturate(1.15) brightness(.55) contrast(1.1)">` : '';
  return [`<div class="abs" style="inset:0;background:#0b0c0f"></div>${bg}
    <div class="abs" style="inset:0;background:linear-gradient(90deg,rgba(11,12,15,.93) 0%,rgba(11,12,15,.6) 50%,rgba(60,6,4,.55) 75%,rgba(11,12,15,.85)),linear-gradient(0deg,rgba(11,12,15,.9),transparent 40%)"></div>
    ${p.crest ? `<img class="abs CR" src="${P(p.crest)}" style="right:120px;top:120px;height:820px;opacity:0;filter:grayscale(.2) drop-shadow(0 30px 60px rgba(0,0,0,.6))">` : ''}
    <div class="abs" style="left:0;top:0;width:100%;height:12px;background:linear-gradient(90deg,#DA291C 0 70%,#FBE122 70% 74%,#000 74%)"></div>
    ${p.crest ? `<img class="abs" src="${P(p.crest)}" style="left:96px;top:44px;height:64px">` : ''}
    ${p.crest ? H('', 'left:180px;top:52px;font:800 22px Inter;letter-spacing:.2em;color:#fff', 'MANCHESTER UNITED') + H('', 'left:180px;top:82px', `<span class="lbl" style="color:#FBE122">${p.kicker}</span>`) : slate(p.kicker, 'risk')}
    <div class="abs" style="left:96px;top:150px;width:860px">${R.map((r, i) => `<div class="RW R${i}" style="position:relative;display:flex;align-items:center;height:132px;margin-bottom:18px;background:rgba(18,19,23,.88);backdrop-filter:blur(6px);border-left:10px solid ${r[3] === 'W' ? '#3DBE6A' : 'var(--risk)'};opacity:0">
        <div style="width:150px;font:700 30px Inter;letter-spacing:.14em;color:#9aa0a7;padding-left:30px">${r[0]}</div>
        <div style="flex:1;font:800 46px Inter">${r[1]}</div>
        <div style="width:190px;font:700 84px/1 Barlow;text-align:right;padding-right:30px">${r[2]}</div>
        <div class="ST" style="position:absolute;right:-118px;top:22px;width:88px;height:88px;border-radius:50%;border:5px solid ${r[3] === 'W' ? '#3DBE6A' : 'var(--risk)'};color:${r[3] === 'W' ? '#3DBE6A' : 'var(--risk)'};font:800 50px/78px Barlow;text-align:center;transform:rotate(-12deg) scale(1.6);opacity:0;background:rgba(11,12,15,.9)">${r[3]}</div></div>`).join('')}</div>
    ${(p.counters || []).map((c, i) => H('K' + i, `right:96px;top:${150 + i * 330}px;width:700px;text-align:right;opacity:0`, `<div class="KN" style="font:700 210px/0.9 Barlow;color:${c[2] || '#fff'}">0</div><div style="font:800 30px Inter;letter-spacing:.08em;margin-top:8px;white-space:nowrap">${c[1]}</div>`)).join('')}
    ${p.final ? H('FN', 'left:0;right:0;bottom:64px;text-align:center;font:800 64px Inter;letter-spacing:-.01em;opacity:0', p.final) : ''}
    ${label(p.src || '', 'left:96px;bottom:24px')}${GRAIN}`,
  (el, t, pr) => { const L = q(el, '.L'); if (L) cam(L, pr, 1, 1.1, 50, 45); const cr = q(el, '.CR'); if (cr) { const r = rise(t, .1, .6); cr.style.opacity = .16 * r * (1 - .45 * rise(t, (p.cstart ?? 4.2) - .3, .5)); cr.style.transform = `scale(${1.08 - .08 * io(pr)}) rotate(${-4 + 4 * io(pr)}deg)`; }
    R.forEach((r, i) => { const t0 = .15 + i * (p.step || .75); const e = q(el, '.R' + i), rr = rise(t, t0, .25); e.style.opacity = rr; e.style.transform = `translateX(${(1 - rr) * -60}px)`;
      const s = q(e, '.ST'), sr = rise(t, t0 + .3, .15); s.style.opacity = sr; s.style.transform = `rotate(-12deg) scale(${1.6 - .6 * sr})`; });
    const c0 = (p.cstart ?? 4.2); (p.counters || []).forEach((c, i) => { const e = q(el, '.K' + i); const r = rise(t, c0 + i * .5, .3); e.style.opacity = r;
      const v = c[0] * io((t - c0 - i * .5) / 1.2); q(e, '.KN').textContent = (c[3] || '') + Math.round(v) + (c[4] || ''); });
    const f = q(el, '.FN'); if (f) { const r = rise(t, p.fstart ?? 7.6, .3); f.style.opacity = r; f.style.transform = `translateY(${(1 - r) * 16}px)`; } ovUpd(el, t, pr); }];
};
// ---- statement with photo background and line-by-line reveal --------------------------------------------
C.statement2 = p => [`<img class="cover L" src="${P(p.img)}" style="object-position:${p.pos || '50% 40%'};filter:grayscale(1) brightness(.5) contrast(1.1)">
    <div class="abs" style="inset:0;background:linear-gradient(90deg,rgba(7,8,10,.9) 30%,rgba(7,8,10,.35))"></div>
    ${p.lines.map((l, i) => H('SL' + i, `left:96px;top:${(1080 - p.lines.length * 132) / 2 + i * 132}px;font:800 118px/1.05 Inter;letter-spacing:-.02em;opacity:0;white-space:nowrap`, l)).join('')}${GRAIN}`,
  (el, t, pr) => { cam(q(el, '.L'), pr, 1.0, 1.1, ...(p.f || [60, 40])); p.lines.forEach((l, i) => { const e = q(el, '.SL' + i), r = rise(t, .15 + i * (p.gap || .5), .35); e.style.opacity = r; e.style.transform = `translateY(${(1 - r) * 24}px)`; }); }];

// ---- match card: two crests, score, date, stamp ------------------------------------------------------
const CR = k => `assets/photos/crest/${k}.svg`;
C.match = p => [`<div class="abs" style="inset:0;background:#0a0b0d"></div>${p.img ? `<img class="cover L" src="${P(p.img)}" style="object-position:${p.pos || '50% 50%'};filter:grayscale(.6) brightness(.32) contrast(1.1)">` : ''}
    <div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(10,11,13,.35),rgba(10,11,13,.9) 75%)"></div>
    ${H('KK', 'left:0;right:0;top:120px;text-align:center;opacity:0', `<span class="lbl" style="color:${ACC[p.acc || 'risk']};font-size:26px">${p.kicker || ''}</span>`)}
    <img class="abs HA" src="${CR(p.home)}" style="left:${p.score ? 250 : 420}px;top:300px;height:380px;width:380px;object-fit:contain;opacity:0;filter:drop-shadow(0 20px 40px rgba(0,0,0,.6))">
    <img class="abs AW" src="${CR(p.away)}" style="right:${p.score ? 250 : 420}px;top:300px;height:380px;width:380px;object-fit:contain;opacity:0;filter:drop-shadow(0 20px 40px rgba(0,0,0,.6))">
    ${p.score ? H('SC', 'left:0;right:0;top:330px;text-align:center;font:700 300px/1 Barlow;letter-spacing:.02em;opacity:0', p.score) : H('SC', 'left:0;right:0;top:400px;text-align:center;font:700 130px/1 Barlow;opacity:0;color:#8a9098', 'v')}
    ${H('NM', 'left:0;right:0;top:720px;text-align:center;font:800 44px Inter;letter-spacing:.04em;opacity:0', p.names || '')}
    ${p.stamp ? H('STP', `left:50%;top:820px;transform:translateX(-50%) rotate(-3deg);border:5px solid ${ACC[p.acc || 'risk']};color:${ACC[p.acc || 'risk']};padding:12px 30px;font:800 40px Inter;letter-spacing:.08em;white-space:nowrap;opacity:0;background:rgba(10,11,13,.8)`, p.stamp) : ''}
    ${p.src ? label(p.src, 'left:96px;bottom:40px') : ''}${subsHtml(p.subs)}${GRAIN}`,
  (el, t, pr) => { const L = q(el, '.L'); if (L) cam(L, pr, 1, 1.08); q(el, '.KK').style.opacity = rise(t, .05, .3);
    const a = rise(t, .15, .4), b = rise(t, .3, .4); const HA = q(el, '.HA'), AW = q(el, '.AW');
    HA.style.opacity = a; HA.style.transform = `translateX(${(1 - a) * -80}px) scale(${1 + .04 * io(pr)})`; AW.style.opacity = b; AW.style.transform = `translateX(${(1 - b) * 80}px) scale(${1 + .04 * io(pr)})`;
    const sc = q(el, '.SC'), r = rise(t, .55, .25); sc.style.opacity = r; sc.style.transform = `scale(${1.3 - .3 * r})`; q(el, '.NM').style.opacity = rise(t, .8);
    const st = q(el, '.STP'); if (st) { const s = rise(t, p.stampAt ?? 1.4, .18); st.style.opacity = s; st.style.transform = `translateX(-50%) rotate(-3deg) scale(${1.5 - .5 * s})`; } ovUpd(el, t, pr, p.subs); }];
// ---- printed photo (low-res / archive): tilted print on dark paper, caption -----------------------------
C.print = p => [`<img class="cover BG" src="${P(p.img)}" style="filter:blur(30px) brightness(.28) saturate(.6);transform:scale(1.2)">
    <div class="abs PR" style="left:50%;top:50%;width:${p.w || 1180}px;padding:22px 22px ${p.cap ? 96 : 22}px;background:#f1ede4;box-shadow:0 40px 90px rgba(0,0,0,.7);transform:translate(-50%,-50%) rotate(${p.rot ?? -2}deg)">
      <img src="${P(p.img)}" style="display:block;width:100%;height:${p.h || 700}px;object-fit:cover;object-position:${p.pos || '50% 40%'};${p.bw ? 'filter:grayscale(1) contrast(1.1)' : ''}">
      ${p.cap ? `<div style="position:absolute;left:30px;bottom:26px;font:700 36px Inter;color:#14161a">${p.cap}</div><div style="position:absolute;right:30px;bottom:32px;font:600 22px 'IBM Plex Mono',monospace;color:#6a6e74;letter-spacing:.08em">${p.year || ''}</div>` : ''}</div>
    ${p.slate ? slate(p.slate, p.acc) : ''}${p.label ? label(p.label) : ''}${subsHtml(p.subs)}${GRAIN}`,
  (el, t, pr) => { const e = q(el, '.PR'), r = rise(t, .05, .4); e.style.transform = `translate(-50%,-50%) rotate(${(p.rot ?? -2) * (1.6 - .6 * r)}deg) scale(${(.94 + .06 * r) * (1 + .05 * io(pr))})`; e.style.opacity = r; ovUpd(el, t, pr, p.subs); }];
// ---- duo: two portraits side by side with names ------------------------------------------------------
C.duo = p => { const n = p.items.length, gw = 16, w = (1920 - gw * (n - 1)) / n;
  return [`<div class="abs" style="inset:0;background:#0b0c0f"></div>${p.items.map((x, i) => `<div class="abs D${i}" style="left:${i * (w + gw)}px;top:0;width:${w}px;height:1080px;overflow:hidden;opacity:0">
      <img class="cover" src="${P(x[0])}" style="object-position:${x[3] || '50% 25%'};filter:${p.bw ? 'grayscale(1) contrast(1.1) brightness(.78)' : 'saturate(.9) brightness(.8)'}"><div class="abs" style="inset:0;background:linear-gradient(transparent 55%,rgba(10,11,13,.92))"></div>
      ${x[1] ? `<div style="position:absolute;left:60px;bottom:70px"><div style="font:400 60px/1 InstSerif">${x[1]}</div><div class="src" style="margin-top:8px">${x[2] || ''}</div></div>` : ''}</div>`).join('')}
    ${p.slate ? slate(p.slate, p.acc) : ''}${GRAIN}`,
  (el, t, pr) => { p.items.forEach((x, i) => { const e = q(el, '.D' + i), im = q(e, 'img'); e.style.opacity = 1; cam(im, pr, 1.04, 1.12, 50, 25); }); ovUpd(el, t, pr); }]; };

// =================================================================== KDB components
// ---- Belgium map: Drongen -> Genk (cold archive look) --------------------------------------------
const MAPB = { top: 51.56, bottom: 49.45, left: 2.50, right: 6.45 };   // calibrated on the location map
C.map = p => { const W = 980, Hh = W * 988 / 1136, L = 600, T = 110;
  const pt = (lat, lon) => [L + W * (lon - MAPB.left) / (MAPB.right - MAPB.left), T + Hh * (MAPB.top - lat) / (MAPB.top - MAPB.bottom)];
  const pts = p.pts.map(x => ({ ...x, xy: pt(x.lat, x.lon) })); const [a, b] = [pts[0].xy, pts[1].xy];
  const len = Math.hypot(b[0] - a[0], b[1] - a[1]);
  return [`<div class="abs" style="inset:0;background:radial-gradient(ellipse at 60% 50%,#1d2228,#0a0c0e 70%)"></div>
    ${p.img ? `<img class="cover BG" src="${P(p.img)}" style="filter:grayscale(1) brightness(.18) blur(2px)">` : ''}
    <img class="abs MP" src="${P('crest/map.svg')}" style="left:${L}px;top:${T}px;width:${W}px;height:${Hh}px;filter:grayscale(1) invert(1) brightness(.6) contrast(1.4);mix-blend-mode:screen;opacity:0">
    <svg class="abs" style="left:0;top:0" width="1920" height="1080"><line class="LN" x1="${a[0]}" y1="${a[1]}" x2="${b[0]}" y2="${b[1]}" stroke="var(--lime)" stroke-width="4" stroke-dasharray="${len}" stroke-dashoffset="${len}"/></svg>
    ${pts.map((x, i) => `<div class="abs PT${i}" style="left:${x.xy[0] - 11}px;top:${x.xy[1] - 11}px;width:22px;height:22px;border-radius:50%;background:${i ? 'var(--lime)' : '#fff'};box-shadow:0 0 0 8px rgba(198,255,0,.15);opacity:0"></div>
      <div class="abs PL${i}" style="left:${x.xy[0] + (x.dx ?? 30)}px;top:${x.xy[1] + (x.dy ?? -30)}px;opacity:0;white-space:nowrap"><div class="serif" style="font-size:64px;line-height:1">${x.name}</div><div class="src" style="margin-top:4px">${x.sub || ''}</div></div>`).join('')}
    ${p.dist ? H('DS', `left:${(a[0] + b[0]) / 2 - 120}px;top:${(a[1] + b[1]) / 2 + 26}px;width:240px;text-align:center;opacity:0`, `<span class="lbl" style="color:var(--lime)">${p.dist}</span>`) : ''}
    ${p.kicker ? H('', 'left:96px;top:54px', `<span class="lbl" style="color:#cfd3d8">${p.kicker}</span>`) : ''}${p.label ? label(p.label) : ''}${subsHtml(p.subs)}${GRAIN}`,
  (el, t, pr) => { const m = q(el, '.MP'); m.style.opacity = .9 * rise(t, 0, .6); m.style.transform = `scale(${1.04 - .04 * io(pr)})`;
    const t0 = p.t0 ?? .5; pts.forEach((x, i) => { const r = rise(t, t0 + i * (p.dt ?? 1.6), .3); q(el, '.PT' + i).style.opacity = r; const l = q(el, '.PL' + i); l.style.opacity = rise(t, t0 + .15 + i * (p.dt ?? 1.6), .4); l.style.transform = `translateY(${(1 - r) * 12}px)`; });
    q(el, '.LN').style.strokeDashoffset = len * (1 - io((t - t0 - .3) / ((p.dt ?? 1.6) - .3)));
    const d = q(el, '.DS'); if (d) d.style.opacity = rise(t, t0 + (p.dt ?? 1.6) + .3, .4); ovUpd(el, t, pr, p.subs); }]; };
// ---- document page (first-person essay) with highlighted real lines -------------------------------
C.doc = p => [`<div class="abs" style="inset:0;background:#0c0d0f"></div>${p.img ? `<img class="cover BG" src="${P(p.img)}" style="filter:grayscale(1) brightness(.22) blur(3px);transform:scale(1.1)">` : ''}
    <div class="abs PG paper" style="left:${p.x ?? 430}px;top:${p.y ?? 70}px;width:1060px;padding:70px 84px;box-shadow:0 40px 90px rgba(0,0,0,.65);transform-origin:50% 40%">
      <div style="display:flex;justify-content:space-between;font:500 18px Mono;letter-spacing:.2em;color:#6c6f74"><span>${p.pub || 'THE PLAYERS\u2019 TRIBUNE'}</span><span>${p.date || 'APRIL 2019'}</span></div>
      <div class="serif" style="font-size:92px;line-height:1;margin-top:26px;color:#111">${p.title || 'Let Me Talk'}</div>
      <div style="font:500 20px Mono;letter-spacing:.16em;color:#6c6f74;margin-top:14px">${p.by || 'BY KEVIN DE BRUYNE'}</div>
      ${(p.before || [96, 88, 92]).map(w => `<div style="height:13px;background:#d3cdbf;margin-top:22px;width:${w}%"></div>`).join('')}
      ${p.lines.map((l, i) => `<div class="serif QL QL${i}" style="font-style:italic;font-size:${p.fs || 58}px;line-height:1.18;margin-top:${i ? 14 : 34}px;color:#111"><span class="mk HL${i}" style="background-size:0% 100%">${l}</span></div>`).join('')}
      ${(p.after || [90, 70]).map(w => `<div style="height:13px;background:#d3cdbf;margin-top:22px;width:${w}%"></div>`).join('')}
    </div>${p.label ? label(p.label, 'left:96px;bottom:54px') : ''}${GRAIN}`,
  (el, t, pr) => { const g = q(el, '.PG'), r = rise(t, 0, .5); g.style.opacity = r; g.style.transform = `translateY(${(1 - r) * 30}px) rotate(${p.rot ?? -1.2}deg) scale(${1 + (p.zoom ?? .1) * io(pr)})`;
    p.lines.forEach((l, i) => { const h = q(el, '.HL' + i); h.style.backgroundSize = `${100 * io((t - (p.hl ?? .8) - i * (p.hd ?? .9)) / (p.hs ?? .9))}% 100%`; }); }];
// ---- newspaper clippings, blurred (we suggest, we do not show) --------------------------------------
C.clips = p => [`<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 45%,#2a0d0e,#070607 75%)"></div>
    ${[[-6, 260, 160, 760], [4, 880, 120, 700], [-2, 560, 470, 820]].map((c, i) => `<div class="abs CP CP${i} paper" style="left:${c[1]}px;top:${c[2]}px;width:${c[3]}px;padding:34px 40px;transform:rotate(${c[0]}deg);opacity:0;box-shadow:0 30px 60px rgba(0,0,0,.6)">
      <div style="font:500 16px Mono;letter-spacing:.18em;color:#8a2b2b">${['BELGIË', 'SPORT', 'RODE DUIVELS'][i]} · 2014</div>
      <div style="font:800 ${[58, 50, 54][i]}px/1.05 Inter;margin-top:14px;color:#111;filter:blur(${p.blur ?? 7}px)">${['Xxxxxxx xxx xxxxx xx xxxxxxx xxxxx', 'Xxxx xxxxx: xxxx xxx xxxxxxx', 'Xxxxxxxx xx xxxxx xxx xxxxxxxxx'][i]}</div>
      ${[92, 80, 88, 60].map(w => `<div style="height:11px;background:#cfc8b8;margin-top:16px;width:${w}%;filter:blur(2px)"></div>`).join('')}</div>`).join('')}
    <div class="abs" style="inset:0;background:rgba(120,10,12,.18);mix-blend-mode:multiply"></div>
    ${H('', 'left:96px;top:54px', `<span class="lbl" style="color:var(--risk)">${p.kicker || 'Belgian press · 2014'}</span>`)}${GRAIN}`,
  (el, t, pr) => { [0, 1, 2].forEach(i => { const e = q(el, '.CP' + i), r = rise(t, .1 + i * .45, .3); e.style.opacity = r; e.style.transform = `rotate(${[-6, 4, -2][i]}deg) translateY(${(1 - r) * -40}px) scale(${1.02 + .03 * io(pr)})`; }); }];
// ---- single word over photo (ABANDONED / BETRAYED / GLORIFIED) ----------------------------------------
C.word = p => [`<div class="abs" style="right:0;top:0;width:${p.iw || 64}%;height:100%;overflow:hidden"><img class="cover L" src="${P(p.img)}" style="object-position:${p.pos || '50% 30%'};filter:${p.filter || 'saturate(.8) brightness(.8)'}"></div>
    <div class="abs" style="inset:0;background:linear-gradient(90deg,rgb(8,9,11) ${100 - (p.iw || 64) - .1}%,rgba(8,9,11,.5) 56%,rgba(8,9,11,0) 78%)"></div><div class="vig"></div>
    ${H('W', 'left:96px;top:360px;font:800 ' + (p.fs || 230) + 'px/0.9 Barlow;letter-spacing:-.005em;opacity:0;white-space:nowrap;color:' + (p.color || '#fff'), p.word)}
    ${p.sub ? H('WS', 'left:104px;top:' + (360 + (p.fs || 230) * (p.word.includes('<br>') ? 1.8 : 1) + 24) + 'px;width:820px;font-size:56px;line-height:1.1;opacity:0', `<span class="serif" style="font-style:italic">${p.sub}</span>`) : ''}${GRAIN}`,
  (el, t, pr) => { cam(q(el, '.L'), pr, 1.0, 1.08, ...(p.f || [60, 35])); const w = q(el, '.W'), r = rise(t, .1, .35); w.style.opacity = r; w.style.transform = `translateY(${(1 - r) * 20}px)`; const e = q(el, '.WS'); if (e) e.style.opacity = rise(t, .5, .4); }];
// ---- film title -----------------------------------------------------------------------------------------
C.title2 = p => [`<img class="cover L" src="${P(p.img)}" style="object-position:${p.pos || '50% 30%'};filter:saturate(.8) brightness(.42)">
    <div class="abs" style="inset:0;background:linear-gradient(0deg,rgba(8,9,11,.9),rgba(8,9,11,.15) 60%)"></div>
    ${H('T1', 'left:0;right:0;top:560px;text-align:center;font-size:66px;opacity:0', '<span class="serif" style="font-style:italic">' + (p.t1 || 'Football will never see another') + '</span>')}
    ${H('T2', 'left:0;right:0;top:640px;text-align:center;font:800 200px/0.92 Barlow;letter-spacing:.01em;opacity:0', p.t2 || 'KEVIN DE BRUYNE')}
    <div class="abs U" style="left:50%;top:850px;height:6px;width:0;background:var(--sky);transform:translateX(-50%)"></div>${GRAIN}`,
  (el, t, pr) => { cam(q(el, '.L'), pr, 1.04, 1.12, 50, 30); q(el, '.T1').style.opacity = rise(t, .2, .6); const t2 = q(el, '.T2'), r = rise(t, .8, .5); t2.style.opacity = r; t2.style.letterSpacing = `${.08 - .07 * r}em`; q(el, '.U').style.width = 520 * rise(t, 1.3, .6) + 'px'; }];
// ---- transfer comparison: two crests, two years, two fees -------------------------------------------------
C.transfer = p => [`<div class="abs" style="inset:0;background:#0b0c0f"></div>${p.img ? `<img class="cover L" src="${P(p.img)}" style="object-position:${p.pos || '50% 30%'};filter:grayscale(1) brightness(.22)">` : ''}
    ${p.rows.map((r, i) => `<div class="abs TR TR${i}" style="left:${150 + i * 840}px;top:240px;width:780px;opacity:0">
      <div style="display:flex;align-items:center;gap:26px"><img src="assets/photos/crest/${r[0]}.svg" style="height:120px"><div style="font:700 44px Barlow;color:#8a9098">→</div><img src="assets/photos/crest/${r[1]}.svg" style="height:120px"></div>
      <div style="font:500 24px Mono;letter-spacing:.2em;color:#cfd3d8;margin-top:40px">${r[2]}</div>
      <div class="NB" style="font:800 230px/0.9 Barlow;margin-top:6px;color:${r[4] || '#fff'}">${r[3]}</div>
      <div class="serif" style="font-size:44px;font-style:italic;margin-top:18px;color:#cfd3d8">${r[5] || ''}</div></div>`).join('')}
    <div class="abs" style="left:958px;top:250px;width:2px;height:600px;background:rgba(255,255,255,.18)"></div>
    ${p.src ? label(p.src, 'left:96px;bottom:54px') : ''}${GRAIN}`,
  (el, t, pr) => { const L = q(el, '.L'); if (L) cam(L, pr, 1, 1.06); p.rows.forEach((r, i) => { const e = q(el, '.TR' + i), k = rise(t, .2 + i * (p.gap || 1.2), .4); e.style.opacity = k; e.style.transform = `translateY(${(1 - k) * 24}px)`; }); }];
// ---- tactical vision: pass trajectory + defensive line over a still ---------------------------------------
C.tactic = p => [`<img class="cover L" src="${P(p.img)}" style="object-position:${p.pos || '50% 50%'};filter:saturate(.9) brightness(.72) contrast(1.08)">
    <svg class="abs" style="left:0;top:0" width="1920" height="1080">
      <line class="DL" x1="${p.line[0]}" y1="${p.line[1]}" x2="${p.line[2]}" y2="${p.line[3]}" stroke="#fff" stroke-width="3" stroke-dasharray="14 12" opacity="0"/>
      <path class="PS" d="${p.path}" fill="none" stroke="var(--lime)" stroke-width="6" stroke-linecap="round" stroke-dasharray="3000" stroke-dashoffset="3000"/>
      <circle class="RZ" cx="${p.zone[0]}" cy="${p.zone[1]}" r="${p.zone[2]}" fill="rgba(198,255,0,.16)" stroke="var(--lime)" stroke-width="3" opacity="0"/></svg>
    ${H('', 'left:96px;top:54px', `<span class="lbl" style="color:var(--lime)">${p.kicker || ''}</span>`)}
    ${p.cap ? H('CP', 'left:96px;bottom:70px;font-size:52px;opacity:0', `<span class="serif" style="font-style:italic">${p.cap}</span>`) : ''}${GRAIN}`,
  (el, t, pr) => { cam(q(el, '.L'), pr, 1.0, 1.05, 50, 50); q(el, '.DL').setAttribute('opacity', .85 * rise(t, .2, .4)); q(el, '.PS').style.strokeDashoffset = 3000 * (1 - io((t - .8) / 1.4));
    q(el, '.RZ').setAttribute('opacity', rise(t, 2.1, .3)); const c = q(el, '.CP'); if (c) c.style.opacity = rise(t, 2.4, .4); }];

// =================================================================== ENDRICK components
// ---- portrait phone video (zona mista): sharp vertical panel over its own blurred copy -------------------
C.vpanel = p => [`<img class="cover BG" src="${SEQ(p.seq, 1)}" style="filter:blur(34px) brightness(.32) saturate(.7);transform:scale(1.25)">
    <div class="abs PN" style="left:${p.x ?? 679}px;top:40px;width:562px;height:1000px;overflow:hidden;box-shadow:0 40px 90px rgba(0,0,0,.7);border:8px solid #f4f1ea">
      <img class="L" src="${SEQ(p.seq, 1)}" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:${p.pos || '50% 30%'}"></div>
    ${p.slate ? slate(p.slate, p.acc) : ''}${p.lt ? lt(p.lt[0], p.lt[1], p.acc) : ''}${p.label ? label(p.label) : ''}
    ${(p.subs || []).map((x, i) => H('sub SB' + i, 'opacity:0;bottom:70px;padding:0 120px', x[2])).join('')}${GRAIN}`,
  (el, t, pr) => { const n = 1 + Math.min(p.n - 1, Math.floor(t * 30)); const f = q(el, '.L'), b = q(el, '.BG'); f.src = SEQ(p.seq, n); b.src = f.src;
    cam(f, pr, (p.s || [1, 1.06])[0], (p.s || [1, 1.06])[1], ...(p.f || [50, 35])); ovUpd(el, t, pr, p.subs); }];
// =================================================================== VAN DIJK components
const CUTBG = p => `<img class="cover BG" src="${P(p.bg)}" style="object-position:${p.bgpos || '50% 50%'};filter:${p.bgf || 'grayscale(.75) brightness(.42) contrast(1.1) blur(3px)'}">
    <div class="abs" style="inset:0;background:radial-gradient(ellipse at ${p.cx ?? 68}% 45%,rgba(198,255,0,.10),rgba(8,9,11,.55) 60%)"></div>`;
const CUTIMG = (p, cls = 'CT') => `<img class="abs ${cls}" src="${P(p.cut)}" style="left:${p.x ?? 1000}px;top:${p.y ?? 60}px;height:${p.h ?? 1120}px;opacity:0;filter:drop-shadow(0 0 2px rgba(255,255,255,.9)) drop-shadow(0 0 2px rgba(255,255,255,.7)) drop-shadow(0 30px 50px rgba(0,0,0,.7))">`;
// ---- cut-out player over a deep, slower background (parallax) + optional name / words ----------------------
C.cutout = p => [`${CUTBG(p)}
    ${p.big ? H('BW', `left:${p.bx ?? 90}px;top:${p.by ?? 330}px;font:800 ${p.bs ?? 210}px/.88 Barlow;letter-spacing:-.005em;color:${p.bc || '#fff'};opacity:0;white-space:nowrap`, p.big) : ''}
    ${CUTIMG(p)}
    <div class="abs" style="left:0;right:0;bottom:0;height:300px;background:linear-gradient(transparent,rgba(8,9,11,.8))"></div>
    ${p.small ? H('SM', `left:${(p.bx ?? 90) + 8}px;top:${p.sy ?? 760}px;width:${p.sw ?? 900}px;font-size:${p.ss ?? 50}px;line-height:1.15;opacity:0`, `<span class="serif" style="font-style:italic">${p.small}</span>`) : ''}
    ${p.slate ? slate(p.slate, p.acc) : ''}${p.lt ? lt(p.lt[0], p.lt[1], p.acc) : ''}${subsHtml(p.subs)}${GRAIN}`,
  (el, t, pr) => { cam(q(el, '.BG'), pr, 1.06, 1.1, 50, 50); const c = q(el, '.CT'), r = rise(t, .02, .45); c.style.opacity = r; c.style.transformOrigin = '50% 30%'; c.style.transform = `translate(${(1 - r) * 70 - 14 * io(pr)}px,0) scale(${1 + .05 * io(pr)})`;
    const b = q(el, '.BW'); if (b) { const k = rise(t, p.bt ?? .2, .4); b.style.opacity = k; b.style.transform = `translateX(${(1 - k) * -50 + 14 * io(pr)}px)`; } const s = q(el, '.SM'); if (s) s.style.opacity = rise(t, p.st ?? .7, .4); ovUpd(el, t, pr, p.subs); }];
// ---- typed quote over a full-bleed photo: words appear as they are said --------------------------------------
C.tquote = p => { const words = p.text.split(' '); 
  return [`<div class="abs" style="right:0;top:0;width:62%;height:100%;overflow:hidden"><img class="cover L" src="${P(p.img)}" style="object-position:${p.pos || '50% 30%'};filter:${p.filter || 'saturate(.85) brightness(.88)'}"></div>
    <div class="abs" style="inset:0;background:linear-gradient(90deg,rgb(8,9,11) 37.9%,rgba(8,9,11,.55) 54%,rgba(8,9,11,0) 72%)"></div><div class="vig"></div>
    ${H('', `left:96px;top:${p.ty ?? 250}px;width:${p.w ?? 900}px`, `<div style="font:800 170px/.6 Barlow;color:var(--lime);height:74px">“</div><div class="serif" style="font-size:${p.fs ?? 78}px;line-height:1.12">${words.map((w, i) => `<span class="W${i}" style="opacity:0">${w.replace(/[*“”]/g, '')} </span>`).join('')}</div>
      <div class="WH" style="margin-top:44px;opacity:0"><div style="width:90px;height:4px;background:var(--lime);margin-bottom:18px"></div><div style="font:700 34px Inter">${p.who}</div><div class="src" style="margin-top:8px">${p.src}</div></div>`)}${GRAIN}`,
  (el, t, pr) => { cam(q(el, '.L'), pr, 1.0, 1.08, ...(p.f || [60, 30])); const D = p.dur || 5; let hl = false;
    words.forEach((w, i) => { if (w.startsWith('*')) hl = true; const e = q(el, '.W' + i); e.style.opacity = rise(t, (p.t0 ?? .1) + D * i / words.length, .16); if (hl) e.style.color = 'var(--lime)'; if (w.endsWith('*')) hl = false; });
    q(el, '.WH').style.opacity = rise(t, p.wt ?? .5, .4); }]; };
// ---- the two offers, side by side: crest, giant "1 + 1" -------------------------------------------------------
C.offers = p => [`<div class="abs" style="inset:0;background:#0b0c0f"></div>${p.items.map((x, i) => `<div class="abs O${i}" style="left:${i * 964}px;top:0;width:956px;height:1080px;overflow:hidden">
      <img class="cover BG" src="${P(x.img)}" style="object-position:${x.pos || '50% 25%'};filter:grayscale(.3) brightness(${x.br || .85})"><div class="abs" style="inset:0;background:linear-gradient(0deg,rgba(8,9,11,.97) 34%,rgba(8,9,11,.72) 52%,rgba(8,9,11,0) 78%)"></div>
      <img class="abs CC" src="${CR(x.crest)}" style="left:80px;top:70px;height:120px;filter:drop-shadow(0 8px 20px rgba(0,0,0,.6))">
      <div class="abs" style="left:80px;top:430px"><div class="lbl KK" style="color:${x.c || '#fff'}">${x.k}</div>
        <div style="display:flex;align-items:baseline;gap:26px;margin-top:4px"><div class="N1" style="font:800 330px/.86 Barlow;color:${x.c || '#fff'};opacity:0">${x.a}</div><div class="N2" style="font:800 200px/.86 Barlow;color:rgba(255,255,255,.55);opacity:0">+ ${x.b}</div></div>
        <div class="N3" style="font:700 36px/1.25 Inter;margin-top:22px;opacity:0">${x.cap}</div></div></div>`).join('')}
    ${p.src ? label(p.src, 'right:60px;bottom:40px') : ''}${GRAIN}`,
  (el, t, pr) => { p.items.forEach((x, i) => { const e = q(el, '.O' + i), t0 = x.at ?? i * 3, r = rise(t, t0, .4); const bg = q(e, '.BG'); cam(bg, pr, 1.03, 1.1, 50, 25); bg.style.filter = `grayscale(${1 - .7 * r}) brightness(${.24 + ((x.br || .85) - .24) * r})`; q(e, '.CC').style.opacity = .35 + .65 * r; q(e, '.KK').style.opacity = r;
      const a = q(e, '.N1'), ar = rise(t, t0 + .25, .25); a.style.opacity = ar; a.style.transform = `translateY(${(1 - ar) * 40}px)`; q(e, '.N2').style.opacity = rise(t, t0 + (x.bt ?? 1.5), .3); q(e, '.N3').style.opacity = rise(t, t0 + .5, .4); }); }];
// ---- cut-out fixed on the right, giant numbers swapping on the left -------------------------------------------
C.nums = p => [`${CUTBG(p)}${CUTIMG(p)}
    ${p.items.map((x, i) => `<div class="abs M${i}" style="left:96px;top:250px;opacity:0"><div class="lbl" style="color:var(--lime)">${x[3] || ''}</div><div style="font:800 ${x[4] || 400}px/.86 Barlow;margin-top:14px;white-space:nowrap">${x[1]}</div><div style="font:800 46px/1.15 Inter;margin-top:20px;width:860px">${x[2]}</div></div>`).join('')}
    ${p.src ? label(p.src, 'left:96px;bottom:54px') : ''}${GRAIN}`,
  (el, t, pr) => { cam(q(el, '.BG'), pr, 1.06, 1.12, 50, 50); const c = q(el, '.CT'), r = rise(t, .02, .45); c.style.opacity = r; c.style.transformOrigin = '50% 30%'; c.style.transform = `translateX(${(1 - r) * 70}px) scale(${1 + .06 * io(pr)})`;
    p.items.forEach((x, i) => { const e = q(el, '.M' + i), n = p.items[i + 1], a = rise(t, x[0], .22), z = n ? rise(t, n[0] - .12, .12) : 0; e.style.opacity = a * (1 - z); e.style.transform = `translateY(${(1 - a) * 46 - z * 30}px)`; }); }];
// ---- columns of players, each one lit when he is named, with a stamp (FREE / fee) ------------------------------
C.exits = p => { const n = p.items.length, gw = 12, w = (1920 - gw * (n - 1)) / n;
  return [`<div class="abs" style="inset:0;background:#0b0c0f"></div>${p.items.map((x, i) => `<div class="abs X${i}" style="left:${i * (w + gw)}px;top:0;width:${w}px;height:1080px;overflow:hidden">
      <img class="cover IM" src="${P(x.img)}" style="object-position:${x.pos || '50% 25%'}"><div class="abs" style="inset:0;background:linear-gradient(transparent 45%,rgba(8,9,11,.95))"></div>
      <div class="abs NM" style="left:44px;bottom:64px;right:30px"><div style="font:400 ${(p.fs || 58) * 1.12}px/1 InstSerif">${x.name}</div><div class="src" style="margin-top:10px">${x.sub || ''}</div></div>
      <div class="abs ST" style="left:40px;bottom:${p.sb || 210}px;font:800 ${x.ss || p.ss || 130}px/.9 Barlow;color:var(--lime);opacity:0;text-shadow:0 8px 30px rgba(0,0,0,.6);white-space:nowrap">${x.stamp}</div></div>`).join('')}
    ${p.band ? H('BD', `left:50%;top:${p.bdy ?? 70}px;transform:translateX(-50%);background:rgba(8,9,11,.9);border-left:10px solid var(--lime);padding:20px 40px;white-space:nowrap;font:800 84px/1 Barlow;opacity:0`, p.band) : ''}
    ${p.slate ? slate(p.slate, p.acc) : ''}${p.src ? label(p.src, 'right:60px;bottom:26px') : ''}${GRAIN}`,
  (el, t, pr) => { p.items.forEach((x, i) => { const e = q(el, '.X' + i), t0 = x.at ?? i * 1.2, r = rise(t, t0, .4), im = q(e, '.IM'); cam(im, pr, 1.03, 1.1, 50, 25); im.style.filter = `grayscale(${1 - r}) brightness(${.28 + .62 * r}) contrast(1.05)`; q(e, '.NM').style.opacity = r;
      const s = q(e, '.ST'), k = rise(t, t0 + (x.sd ?? .35), .2); s.style.opacity = k; s.style.transform = `scale(${1.35 - .35 * k})`; s.style.transformOrigin = '0 100%'; });
    const b = q(el, '.BD'); if (b) { const k = rise(t, p.bt ?? 5, .35); b.style.opacity = k; b.style.transform = `translateX(-50%) translateY(${(1 - k) * -30}px)`; } ovUpd(el, t, pr); }]; };
// ---- results without the captain ---------------------------------------------------------------------------------
C.games = p => [`<img class="cover L" src="${P(p.img)}" style="object-position:${p.pos || '50% 50%'};filter:grayscale(.35) brightness(.72)"><div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 50%,rgba(8,9,11,.1),rgba(8,9,11,.7))"></div>
    ${slate(p.kicker, p.acc)}${p.rows.map((r, i) => `<div class="abs R${i}" style="left:260px;top:${p.rows.length > 1 ? 230 + i * 330 : 390}px;width:1400px;height:290px;background:rgba(14,16,19,.9);border-left:12px solid ${r[3] || 'var(--risk)'};opacity:0">
      <img class="abs" src="${CR('liv')}" style="left:90px;top:45px;height:200px"><img class="abs" src="${CR(r[0])}" style="right:80px;top:45px;height:200px;width:200px;object-fit:contain;${r[0] === 'tot' ? 'filter:brightness(0) invert(1)' : ''}">
      <div class="abs" style="left:0;right:0;top:34px;text-align:center;font:800 210px/1 Barlow">${r[1]}</div><div class="abs src" style="left:0;right:0;bottom:22px;text-align:center">${r[2]}</div></div>`).join('')}${p.src ? label(p.src, 'right:96px;bottom:40px') : ''}${GRAIN}`,
  (el, t, pr) => { cam(q(el, '.L'), pr, 1, 1.07); p.rows.forEach((r, i) => { const e = q(el, '.R' + i), k = rise(t, (p.at || [.1, 1.4])[i], .35); e.style.opacity = k; e.style.transform = `translateX(${(1 - k) * -70}px)`; }); ovUpd(el, t, pr); }];
// ---- the three endings: three tall panels, the one being told is lit ------------------------------------------------
C.doors = p => { const w = 632; return [`<div class="abs" style="inset:0;background:#0b0c0f"></div>${p.items.map((x, i) => `<div class="abs D${i}" style="left:${i * (w + 12)}px;top:0;width:${w}px;height:1080px;overflow:hidden">
      <img class="cover IM" src="${P(x.img)}" style="object-position:${x.pos || '50% 25%'}"><div class="abs" style="inset:0;background:linear-gradient(rgba(8,9,11,.25),transparent 30%,rgba(8,9,11,.95) 88%)"></div>
      <div class="abs NO" style="left:46px;top:50px;font:800 150px/.8 Barlow;color:var(--lime);opacity:0">${i + 1}</div>
      <div class="abs TX" style="left:46px;right:30px;bottom:80px;opacity:0"><div style="font:800 88px/.92 Barlow">${x.t}</div><div class="serif" style="font-size:42px;font-style:italic;line-height:1.1;margin-top:16px;color:#dfe2e6">${x.s}</div></div></div>`).join('')}${GRAIN}`,
  (el, t, pr) => { p.items.forEach((x, i) => { const e = q(el, '.D' + i), r = rise(t, x.at, .4), nx = p.items[i + 1], off = nx ? rise(t, nx.at, .4) : 0, im = q(e, '.IM'); cam(im, pr, 1.03, 1.12, 50, 25);
      const lit = r * (1 - .6 * off); im.style.filter = `grayscale(${1 - lit}) brightness(${.45 + .45 * lit})`; q(e, '.NO').style.opacity = r; q(e, '.TX').style.opacity = r * (1 - .45 * off); q(e, '.TX').style.transform = `translateY(${(1 - r) * 24}px)`; }); }]; };
// ---- film title -------------------------------------------------------------------------------------------------------
C.title4 = p => [`${CUTBG(p)}
    ${H('T2', 'left:44px;top:445px;font:800 190px/.86 Barlow;letter-spacing:-.005em;opacity:0;white-space:nowrap', p.wa)}${H('T4', 'right:44px;top:445px;font:800 190px/.86 Barlow;letter-spacing:-.005em;opacity:0;white-space:nowrap', p.wb)}${CUTIMG(p)}
    <div class="abs" style="left:0;right:0;bottom:0;height:260px;background:linear-gradient(transparent,rgba(8,9,11,.85))"></div>
    ${H('T1', `left:50px;top:${424 - (p.t1s ?? 84)}px;font-size:${p.t1s ?? 84}px;opacity:0`, `<span class="serif" style="font-style:italic">${p.t1}</span>`)}
    ${H('T3', 'right:50px;top:630px;text-align:right;font-size:96px;opacity:0', `<span class="serif" style="font-style:italic">${p.t3pre ?? 'with '}<span style="color:var(--lime)">${p.t3}</span></span>`)}${GRAIN}`,
  (el, t, pr) => { cam(q(el, '.BG'), pr, 1.05, 1.12, 50, 40); const c = q(el, '.CT'), r0 = rise(t, .05, .5); c.style.opacity = r0; c.style.transformOrigin = '50% 40%'; c.style.transform = `translateY(${(1 - r0) * 40}px) scale(${1.02 + .05 * io(pr)})`;
    q(el, '.T1').style.opacity = rise(t, .3, .5); [['.T2', -1, .7], ['.T4', 1, .95]].forEach(([k, d, t0]) => { const a = q(el, k), r = rise(t, t0, .4); a.style.opacity = r; a.style.transform = `translateX(${(1 - r) * 90 * d}px)`; }); q(el, '.T3').style.opacity = rise(t, 1.5, .5); }];
// ---- film title, words on the left, two faces on the right (Mourinho / Vinicius) ---------------------------
C.title5 = p => [`${CUTBG(p)}${CUTIMG(p)}
    <div class="abs" style="inset:0;background:linear-gradient(90deg,rgba(8,9,11,.92) 18%,rgba(8,9,11,.55) 46%,rgba(8,9,11,0) 66%)"></div>
    ${H('T1', 'left:96px;top:290px;font-size:104px;opacity:0', `<span class="serif" style="font-style:italic">${p.t1}</span>`)}
    ${H('T2', 'left:90px;top:405px;font:800 300px/.86 Barlow;letter-spacing:-.005em;opacity:0;white-space:nowrap', p.w)}
    ${H('T3', 'left:96px;top:690px;font-size:104px;opacity:0;white-space:nowrap', `<span class="serif" style="font-style:italic;color:var(--lime)">${p.t3}</span>`)}${GRAIN}`,
  (el, t, pr) => { cam(q(el, '.BG'), pr, 1.05, 1.12, 50, 40); const c = q(el, '.CT'), r0 = rise(t, .05, .5); c.style.opacity = r0; c.style.transformOrigin = '50% 40%'; c.style.transform = `translateX(${(1 - r0) * 60}px) scale(${1.0 + .05 * io(pr)})`;
    q(el, '.T1').style.opacity = rise(t, .25, .4); const a = q(el, '.T2'), r = rise(t, .7, .35); a.style.opacity = r; a.style.transform = `translateX(${(1 - r) * -70}px)`; q(el, '.T3').style.opacity = rise(t, 1.5, .5); }];
// ---- TOP 10 board: 10 at the top, 1 at the bottom (hidden until the reveal); the lit row glows lime ----------------
const T10 = [[10, 'Real Madrid’s revolving door', 'JAN · JUN', 'alonso_06', '50% 25%'], [9, 'De Bruyne comes home', 'NOV', 'kdbnap_06', '50% 20%'],
  [8, 'The World Cup comes to America', 'JUN · JUL', 'pochusa_00', '50% 25%'], [7, 'Salah says goodbye', 'MAY', 'salahbye_02', '50% 30%'],
  [6, 'Guardiola leaves City', 'MAY', 'pepbye_02', '50% 30%'], [5, 'Harry Kane finally wins', 'OCT', 'kanebdo_07', '50% 25%'],
  [4, 'PSG rule Europe again', 'MAY', 'gabriel_13', '50% 30%'], [3, 'United, bottom at Christmas', 'DEC', 'mubottom_13', '50% 30%'],
  [2, 'Arsenal end the wait', 'MAY', 'arsTV_12', '50% 40%'], [1, 'Spain, and Messi’s last World Cup', 'JUL', 'ferranwc_08', '50% 25%']];
C.top10 = p => { const lit = p.lit ?? 0, big = p.bg ? [0, '', '', p.bg, p.bgpos || '50% 30%'] : (T10.find(r => r[0] === lit) || T10[9]);
  return [`<div class="abs" style="inset:0;background:#07080a"></div>
    <img class="abs BIG" src="assets/pin/${big[3]}.jpg" style="right:0;top:0;width:900px;height:1080px;object-fit:cover;object-position:${big[4]};filter:${lit === 1 && p.hide1 ? 'blur(30px) brightness(.35)' : 'grayscale(.35) brightness(.5)'};-webkit-mask-image:linear-gradient(90deg,transparent,#000 45%)">
    ${H('HD', 'left:96px;top:58px;display:flex;align-items:center;gap:16px', `<i style="display:block;width:12px;height:12px;background:var(--lime)"></i><span class="lbl">${p.title || 'The 10 moments that defined football in 2026'}</span>`)}
    ${T10.map(([n, t, k, im, pos], i) => H('RW R' + n, `left:96px;top:${150 + i * 88}px;width:1180px;height:78px;display:flex;align-items:center;gap:26px;opacity:0`,
      `<div class="BAR" style="position:absolute;left:-22px;top:6px;width:8px;height:66px;background:var(--lime);opacity:0"></div>
       <div class="NM" style="width:96px;text-align:right;font:700 78px/1 Barlow;color:${n === lit ? 'var(--lime)' : '#fff'}">${n}</div>
       <div class="TH" style="width:136px;height:76px;overflow:hidden;flex:none;${n === 1 && p.hide1 ? 'filter:blur(9px) brightness(.7)' : ''}"><img src="assets/pin/${im}.jpg" style="width:100%;height:100%;object-fit:cover;object-position:${pos}"></div>
       <div class="TT" style="flex:1;font:400 60px/1 InstSerif;white-space:nowrap;${n === 1 && p.hide1 ? 'filter:blur(16px)' : ''}">${n === 1 && p.hide1 ? 'Number one is hidden' : t}</div>
       ${n === 1 && p.hide1 ? '<div class="Q" style="position:absolute;left:280px;top:4px;font:700 70px/1 Barlow;color:var(--lime);letter-spacing:.2em">? ? ?</div>' : ''}
       <div class="src" style="width:130px;text-align:right">${k}</div>`)).join('')}${GRAIN}`,
  (el, t, pr) => { const B = q(el, '.BIG'); cam(B, pr, 1.02, 1.08, 50, 30);
    T10.forEach(([n], i) => { const e = q(el, '.R' + n); const t0 = p.stagger ? (p.t0 ?? .15) + i * (p.dt ?? .42) : 0, r = p.stagger ? rise(t, t0, .3) : 1;
      const base = !lit ? 1 : n === lit ? 1 : (p.done && n > lit ? .55 : .32); e.style.opacity = r * base;
      const k = n === lit ? rise(t, p.litAt ?? .1, .35) : 0; e.style.transform = `translateX(${(1 - r) * -40 + k * 18}px) scale(${1 + .035 * k})`; e.style.transformOrigin = '0 50%';
      q(e, '.BAR').style.opacity = k; });
    if (p.reveal != null) { const r = rise(t, p.reveal, .6), e = q(el, '.R1'); q(e, '.TT').style.filter = `blur(${16 * (1 - r)}px)`; q(e, '.TH').style.filter = `blur(${9 * (1 - r)}px)`; const Q = q(e, '.Q'); if (Q) Q.style.opacity = 1 - r;
      if (r > .5) q(e, '.TT').textContent = T10[9][1]; B.style.filter = `blur(${30 * (1 - r)}px) brightness(${.35 + .15 * r})`; }
    const Q = q(el, '.R1 .Q'); if (Q && p.reveal == null) Q.style.opacity = .6 + .4 * Math.abs(Math.sin(t * 3)); }]; };

// ================================================================ RONALDO / UNITED film — custom graphics
// ---- the scoreboard in the corner (drawn by the stage over every shot between TL.score windows)
const SBHTML = (r = '?') => `<div style="display:flex;align-items:stretch;height:112px;background:rgba(9,10,12,.9);border-left:7px solid var(--lime);box-shadow:0 12px 40px rgba(0,0,0,.45)">
  <div style="padding:13px 22px 0 22px"><div style="font:700 21px Inter;color:#fff;white-space:nowrap">Ronaldo alone</div><div style="font:700 68px/.98 Barlow;color:var(--lime)">145</div></div>
  <div style="width:1px;background:rgba(255,255,255,.25);margin:18px 0"></div>
  <div style="padding:13px 24px 0 22px"><div style="font:700 21px Inter;color:#fff;white-space:nowrap">His 4 replacements</div><div style="font:700 68px/.98 Barlow;color:#fff">${r}</div></div></div>`;
// ---- goals as seats: two stands of 145 seats; the right stand stays dark until the strikers light theirs
const SEATC = ['#8FB8FF', '#FF5A4F', '#FFB020', '#F1EDE3'];
C.seats = p => { const cols = 29, rows = 5, sw = 24, sh = 30, gx = 5, gy = 13; const fill = p.fill || []; const tot = fill.reduce((a, x) => a + x[1], 0);
  const stand = (cls, left) => H(cls, `left:${left}px;top:610px;width:${cols * (sw + gx)}px;height:${rows * (sh + gy)}px;transform:perspective(900px) rotateX(16deg);transform-origin:50% 100%`,
    Array.from({ length: cols * rows }, (_, i) => { const c = i % cols, r = rows - 1 - Math.floor(i / cols); return `<div class="s" style="position:absolute;left:${c * (sw + gx)}px;top:${r * (sh + gy)}px;width:${sw}px;height:${sh}px;border-radius:7px 7px 3px 3px;background:#23272d;box-shadow:inset 0 -7px 0 rgba(0,0,0,.35)"></div>`; }).join(''));
  return [`<img class="cover BG" src="${P(p.img)}" style="object-position:${p.pos || '50% 60%'};filter:grayscale(.5) brightness(.34) contrast(1.1)"><div class="abs" style="inset:0;background:linear-gradient(rgba(8,9,11,.35),rgba(8,9,11,.55) 45%,rgba(8,9,11,.92))"></div>
    ${H('', 'left:118px;top:172px', '<span style="font:700 38px Inter">Ronaldo alone</span> <span class="src" style="margin-left:10px">Al Nassr</span>')}${H('NL', 'left:108px;top:232px;font:700 350px/.86 Barlow;color:var(--lime)', '0')}
    ${H('', 'left:1000px;top:172px', '<span style="font:700 38px Inter">His 4 replacements</span> <span class="src" style="margin-left:10px">Man United</span>')}${H('NR', 'left:992px;top:232px;font:700 350px/.86 Barlow;color:#fff', p.fill ? '0' : '?')}
    ${stand('SL', 118)}${stand('SR', 1000)}
    ${fill.map((x, i) => H('LG LG' + i, `left:${1000 + i * 212}px;top:872px;opacity:0`, `<div style="display:flex;align-items:center;gap:12px"><i style="width:18px;height:18px;border-radius:4px;background:${SEATC[i]}"></i><span style="font:700 27px Inter">${x[0]} ${x[1]}</span></div>`)).join('')}
    ${p.fill ? '' : H('', 'left:1000px;top:872px', '<span class="lbl" style="color:#9aa0a8">Goals in the same four years</span>')}
    ${H('', 'left:118px;top:872px', `<span class="lbl" style="color:#9aa0a8">${p.lsub || 'Goals since he left United'}</span>`)}${GRAIN}`,
  (el, t, pr) => { cam(q(el, '.BG'), pr, 1.02, 1.08, 50, 60);
    const a = p.lt0 == null ? 145 : Math.round(145 * io((t - p.lt0) / (p.ld || 2.2))); q(el, '.NL').textContent = a; qa(el, '.SL .s').forEach((s, i) => { if (i < a) { s.style.background = 'var(--lime)'; s.style.boxShadow = 'inset 0 -7px 0 rgba(0,0,0,.18),0 0 14px rgba(198,255,0,.28)'; } });
    if (p.fill) { let base = 0, n = 0; const S = qa(el, '.SR .s'); fill.forEach((x, i) => { const k = Math.round(x[1] * io((t - x[2]) / (x[3] || .6))); for (let j = 0; j < k; j++) { S[base + j].style.background = SEATC[i]; } n += k; base += x[1]; q(el, '.LG' + i).style.opacity = rise(t, x[2], .25); });
      const e = q(el, '.NR'); const done = p.total != null && t >= p.total; e.textContent = done ? tot : n; const r = done ? 1 + .1 * Math.max(0, 1 - (t - p.total) / .35) : 1; e.style.transformOrigin = '0 60%'; e.style.transform = `scale(${r})`; }
    else { const e = q(el, '.NR'); e.style.opacity = .55 + .45 * Math.abs(Math.sin(t * 2.2)); } }]; };
// ---- the four suspects: cleared ones go grey with a line through the name; the last one glows
C.suspects = p => { const w = 400, gp = 26, x0 = (1920 - 4 * w - 3 * gp) / 2; const IT = p.items;
  return [`<div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 35%,#1c2026,#08090b)"></div>${H('', 'left:0;right:0;top:92px;text-align:center;font:400 92px/1 InstSerif', p.title || 'Who was the problem?')}
    ${IT.map((x, i) => H('CD CD' + i, `left:${x0 + i * (w + gp)}px;top:250px;width:${w}px;height:640px;opacity:0`, `<div style="position:absolute;inset:0;overflow:hidden;background:#000"><img src="${P(x.img)}" style="width:100%;height:100%;object-fit:cover;object-position:${x.pos || '50% 20%'}"><div style="position:absolute;inset:0;background:linear-gradient(transparent 55%,rgba(6,7,9,.92))"></div></div>
      <div class="BD" style="position:absolute;inset:0;border:5px solid var(--lime);opacity:0"></div><div style="position:absolute;left:26px;right:26px;bottom:28px"><div class="src">${i + 1}</div><div style="position:relative;display:inline-block;font:700 62px/1 Barlow;margin-top:6px;white-space:nowrap">${x.name}<div class="LN" style="position:absolute;left:-6px;top:52%;height:7px;width:0;background:var(--risk)"></div></div></div>`)).join('')}${GRAIN}`,
  (el, t, pr) => { IT.forEach((x, i) => { const e = q(el, '.CD' + i), r = p.intro ? rise(t, .1 + i * (p.dt || .28), .35) : 1; const off = x.out === true ? 1 : x.out != null ? rise(t, x.out, .4) : 0, on = x.on != null ? rise(t, x.on, .4) : 0;
      e.style.opacity = r * (1 - .55 * off); e.style.transform = `translateY(${(1 - r) * 40}px) scale(${1 + .035 * on})`; q(e, 'img').style.filter = `grayscale(${Math.max(off, .25 * (1 - on))}) brightness(${1 - .35 * off})`; q(e, '.LN').style.width = `calc(${100 * off}% + ${12 * off}px)`; q(e, '.BD').style.opacity = on; }); }]; };
// ---- the managers, one after another: portrait columns, the sacked ones go grey -------------------------------
C.managers = p => { const n = p.items.length, gw = 10, w = (1920 - gw * (n - 1)) / n;
  return [`<div class="abs" style="inset:0;background:#08090b"></div>${p.items.map((x, i) => H('M' + i, `left:${i * (w + gw)}px;top:0;width:${w}px;height:1080px;overflow:hidden;opacity:0`, `<img src="${P(x.img)}" style="width:100%;height:100%;object-fit:cover;object-position:${x.pos || '50% 20%'}"><div class="abs" style="inset:0;background:linear-gradient(transparent 60%,rgba(6,7,9,.95))"></div>
      <div class="abs" style="left:34px;bottom:74px"><div style="font:400 62px/1 InstSerif">${x.name}</div>${x.big ? `<div style="font:700 84px/1 Barlow;color:var(--lime);margin-top:8px">${x.when}</div>` : `<div class="src" style="margin-top:12px;color:${x.gone ? '#FF8A80' : 'var(--lime)'}">${x.when}</div>`}</div>`)).join('')}${GRAIN}`,
  (el, t, pr) => p.items.forEach((x, i) => { const e = q(el, '.M' + i), r = rise(t, x.t, .3), g = x.gone != null ? rise(t, x.gone, .4) : 0; e.style.opacity = 1; e.lastElementChild.style.opacity = r; const m = q(e, 'img'); m.style.filter = `grayscale(${Math.max(g, 1 - r)}) brightness(${Math.min(1 - .45 * g, .3 + .7 * r)})`; m.style.transformOrigin = '50% 25%'; m.style.transform = `scale(${1 + .05 * io(pr)})`; })]; };
// ---- subscribe card tied to the scoreboard ---------------------------------------------------------------------
C.cta = p => [`<img class="cover L" src="${p.seq ? SEQ(p.seq, 1) : P(p.img)}" style="object-position:${p.pos || '50% 30%'};filter:brightness(.6) saturate(.8)"><div class="vig"></div>
    ${H('BX', 'left:0;right:0;top:250px;display:flex;justify-content:center;gap:120px;opacity:0', `<div style="text-align:right"><div style="font:700 36px Inter">Ronaldo alone</div><div style="font:700 330px/.86 Barlow;color:var(--lime);margin-top:14px">145</div></div><div style="width:2px;background:rgba(255,255,255,.3)"></div><div><div style="font:700 36px Inter">His 4 replacements</div><div class="QM" style="font:700 330px/.86 Barlow;margin-top:14px">?</div></div>`)}
    ${H('PL', 'left:50%;top:700px;width:560px;margin-left:-280px;height:120px;border-radius:60px;background:var(--lime);color:#0b0c0e;display:flex;align-items:center;justify-content:center;gap:22px;font:800 52px Inter;opacity:0', `<span class="TX">Subscribe</span>`)}
    ${H('CR', 'left:0;top:0;width:64px;height:64px;opacity:0', '<svg viewBox="0 0 24 24" width="74" height="74"><path d="M4 2l15 11-7 1 4 7-3 1.6-4-7-5 5z" fill="#fff" stroke="#0b0c0e" stroke-width="1.4"/></svg>')}
    ${H('CP', 'left:0;right:0;top:850px;text-align:center;opacity:0', `<span class="serif" style="font-style:italic;font-size:54px">${p.note || 'The count goes on until the end of the season'}</span>`)}${GRAIN}`,
  (el, t, pr) => { const L = q(el, '.L'); if (p.seq) L.src = SEQ(p.seq, 1 + Math.min(p.n - 1, Math.floor(t * (p.r || 25) + .01))); cam(L, pr, 1, 1.05, 50, 40); const b = q(el, '.BX'), r = rise(t, .1, .4); b.style.opacity = r; b.style.transform = `translateY(${(1 - r) * 24}px)`; q(el, '.QM').style.opacity = .55 + .45 * Math.abs(Math.sin(t * 2.2));
    const a = p.at ?? 3, k = rise(t, a, .35), c = p.click ?? a + 1.1, d = t >= c; const pl = q(el, '.PL'); pl.style.opacity = k; pl.style.transform = `translateY(${(1 - k) * 30}px) scale(${1 - .06 * Math.max(0, 1 - Math.abs(t - c) / .14)})`; q(el, '.TX').textContent = d ? 'Subscribed ✓' : 'Subscribe'; pl.style.background = d ? '#F1EDE3' : 'var(--lime)';
    const m = q(el, '.CR'), g = io((t - a - .25) / .75); m.style.opacity = t > a + .2 && t < c + .7 ? 1 : 0; m.style.transform = `translate(${1500 - 400 * g}px,${1000 - 240 * g}px)`; q(el, '.CP').style.opacity = rise(t, .8, .5); }];
// ---- end screen: next film + subscribe, with the count as the reason ---------------------------------------------
C.end2 = p => [`<img class="cover L" src="${P(p.img)}" style="object-position:${p.pos || '50% 40%'};filter:grayscale(1) brightness(.22)"><div class="abs" style="inset:0;background:rgba(8,9,11,.35)"></div>
    ${H('', 'left:96px;top:96px', '<span class="lbl" style="color:var(--lime)">Beyond Success</span>')}${H('', 'left:96px;top:142px;font:400 108px/1 InstSerif', 'The next story')}
    <div class="abs" style="left:96px;top:300px;width:1060px;height:596px;border:3px solid rgba(255,255,255,.3);background:rgba(0,0,0,.35)"></div>
    <div class="abs" style="left:1330px;top:330px;width:400px;height:400px;border:3px solid var(--lime);border-radius:50%;background:rgba(0,0,0,.35)"></div>
    ${H('', 'left:1230px;top:770px;width:600px;text-align:center;font:800 54px/1.1 Inter', 'Subscribe')}${H('', 'left:1230px;top:842px;width:600px;text-align:center', '<span class="serif" style="font-style:italic;font-size:46px;color:#d8dadd">The count goes on until May</span>')}${GRAIN}`,
  (el, t, pr) => cam(q(el, '.L'), pr, 1, 1.06, 50, 40)];

// ---- the thumbnail, alive: Ronaldo and 145 on the left, the four replacements and the question mark on the right ------------
C.versus = p => [`<img class="cover BG" src="${P(p.img)}" style="object-position:50% 60%;filter:brightness(.2) saturate(.4) blur(9px)"><div class="abs" style="inset:0;background:radial-gradient(ellipse 720px 720px at 26% 36%,rgba(198,255,0,.42),rgba(198,255,0,.08) 58%,transparent 78%),radial-gradient(ellipse 690px 630px at 78% 40%,rgba(217,67,66,.38),transparent 75%)"></div>
    <img class="abs FR" src="assets/cut/four.png" style="left:0;top:0;width:1920px;height:1080px;opacity:0;filter:brightness(.96)"><img class="abs RO" src="assets/cut/r10.png" style="left:-90px;top:-9px;height:1590px;opacity:0;-webkit-mask-image:linear-gradient(90deg,#000 84%,transparent 99%);filter:contrast(1.06) brightness(1.06) drop-shadow(0 20px 60px rgba(0,0,0,.95))">
    <div class="abs" style="inset:0;background:linear-gradient(transparent 52%,rgba(5,6,7,.9))"></div>
    ${H('VA', 'left:40px;bottom:-14px;font:800 440px/1 Barlow;color:var(--lime);opacity:0;text-shadow:0 14px 60px rgba(0,0,0,.95)', '145')}${H('VB', 'right:250px;bottom:-18px;font:800 500px/1 Barlow;opacity:0;text-shadow:0 14px 60px rgba(0,0,0,.95)', '?')}${GRAIN}`,
  (el, t, pr) => { t += p.t0 || 0; if (p.zoom) { el.style.transformOrigin = '100% 100%'; el.style.transform = `scale(${1.26 + .07 * io(pr)})`; } cam(q(el, '.BG'), pr, 1.04, 1.1, 50, 50); const r = rise(t, 0, .35), f = rise(t, .3, .5), a = rise(t, .1, .25), b = rise(t, p.qAt, .25);
    const R = q(el, '.RO'), F = q(el, '.FR'); R.style.opacity = r; R.style.transformOrigin = '40% 20%'; R.style.transform = `translateX(${(1 - r) * -90}px) scale(${1 + .035 * io(pr)})`; F.style.opacity = f; F.style.transformOrigin = '75% 30%'; F.style.transform = `translateX(${(1 - f) * 110}px) scale(${1 + .03 * io(pr)})`;
    const A = q(el, '.VA'), B = q(el, '.VB'); A.style.opacity = a; A.style.transformOrigin = '0 100%'; A.style.transform = `scale(${1.25 - .25 * a})`; B.style.opacity = b * (.72 + .28 * Math.abs(Math.cos((t - p.qAt) * 2.2))); B.style.transformOrigin = '50% 100%'; B.style.transform = `scale(${1.3 - .3 * b})`; }];
