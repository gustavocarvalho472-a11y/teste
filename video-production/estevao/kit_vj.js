// kit_vj.js — editorial kit for 'Chelsea Are Making a Dangerous Mistake With Estevao' (from the Vinicius film) (channel identity: lime #C6FF00 + black). Same contract as kitlib.js:
// OV.* = transparent 1920x1080 overlays, PL.* = full-frame plates (rendered 2x). Club palettes identify each story strand.
const path = require('path');
const NM = path.join(__dirname, 'node_modules/@fontsource');
const K = { PH: path.join(__dirname, 'assets/photos') };
const ff = (fam, file, w = 400, st = 'normal') => `@font-face{font-family:'${fam}';font-weight:${w};font-style:${st};src:url(file://${NM}/${file})}`;
const FONTS = [
  ff('Inter', 'inter/files/inter-latin-400-normal.woff2'), ff('Inter', 'inter/files/inter-latin-600-normal.woff2', 600), ff('Inter', 'inter/files/inter-latin-800-normal.woff2', 800),
  ff('Anton', 'anton/files/anton-latin-400-normal.woff2'), ff('Bebas', 'bebas-neue/files/bebas-neue-latin-400-normal.woff2'),
  ff('Serif', 'playfair-display/files/playfair-display-latin-400-normal.woff2'), ff('Serif', 'playfair-display/files/playfair-display-latin-700-normal.woff2', 700),
  ff('Serif', 'playfair-display/files/playfair-display-latin-400-italic.woff2', 400, 'italic'),
  ff('Mono', 'ibm-plex-mono/files/ibm-plex-mono-latin-400-normal.woff2'), ff('Mono', 'ibm-plex-mono/files/ibm-plex-mono-latin-600-normal.woff2', 600),
].join('');
// palettes: Barcelona (deep blue / grená / discreet gold), Real Madrid (white / grey / black / gold detail), City (sky blue, cold)
const C = { bar: '#06122B', barB: '#0B1D45', cfc: '#034694', gre: '#1d2408', gold: '#C6FF00', rma: '#F3F2EE', rmaG: '#9A9A98', ink: '#0E0E0E', city: '#C6FF00', cityD: '#16324A', paper: '#F1EEE7', red: '#E5322D', ars: '#DB0007', lime: '#C6FF00' };
const noise = (o, f = .85) => `url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='${f}' numOctaves='3' stitchTiles='stitch'/><feColorMatrix values='0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 ${o} 0'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")`;
const CSS = `*{margin:0;padding:0;box-sizing:border-box}html,body{width:1920px;height:1080px;overflow:hidden;color:#fff;font-family:Inter}${FONTS}
body.plate{background:#000}body.ov{background:transparent}.abs{position:absolute}.bg{position:absolute;inset:0;background-size:cover;background-position:center}
.grain{position:absolute;inset:-50px;background-image:${noise(.5)};opacity:.16;mix-blend-mode:overlay}.paper{background-color:${C.paper};background-image:${noise(.12, .6)}}
.cap{font:600 18px Inter;letter-spacing:.22em;text-transform:uppercase}.mono{font-family:Mono;letter-spacing:.12em}
.vig{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 45%,transparent 50%,rgba(0,0,0,.6))}
.tag{display:inline-block;font:600 15px Inter;letter-spacing:.2em;text-transform:uppercase;padding:8px 14px;background:rgba(10,10,10,.72);color:#e9e9e9;border:1px solid rgba(255,255,255,.18)}
.tape{position:absolute;width:150px;height:38px;background:rgba(236,228,200,.78);box-shadow:0 2px 6px rgba(0,0,0,.25)}`;
const img = n => n.startsWith('/') ? `file://${n}` : `file://${K.PH}/${n}`;
const torn = (w, seed = 7, h = 22) => { let p = `M0 0 H${w} V${h}`, x = w, r = seed; while (x > 0) { r = (r * 9301 + 49297) % 233280; x -= 10 + (r % 18); p += ` L${Math.max(0, x)} ${6 + ((r >> 3) % (h - 6))}`; } return `${p} L0 ${h} Z`; };
const hi = (s, col) => String(s).replace(/\*(.+?)\*/g, `<span style="color:${col}">$1</span>`);
const mark = (s, col = '#F5E663') => String(s).replace(/\*(.+?)\*/g, `<span style="background:linear-gradient(transparent 55%, ${col} 55%, ${col} 92%, transparent 92%)">$1</span>`);

// ---------------------------------------------------------------- overlays
const OV = {
  cta: p => `<div class="abs" style="right:96px;bottom:92px;display:flex;align-items:center;gap:16px;background:rgba(8,12,24,.78);border:1px solid rgba(255,255,255,.18);padding:14px 26px 14px 16px">
      <div style="width:44px;height:44px;background:${C.gre};display:flex;align-items:center;justify-content:center"><svg width="22" height="22" viewBox="0 0 24 24"><path d="M8 5v14l11-7z" fill="#fff"/></svg></div>
      <div><div style="font:800 26px Inter">${p.main || 'Subscribe'}</div><div class="cap" style="font-size:13px;color:#c9cfdd;margin-top:4px">${p.small || ''}</div></div></div>`,
  // documentary camera viewfinder (timecode is drawn live by the assembler)
  hud: p => `<div class="abs" style="inset:44px;border:1.5px solid rgba(255,255,255,.55)"></div>
    ${[['left:70px;top:70px', 'border-left:3px solid #fff;border-top:3px solid #fff'], ['right:70px;top:70px', 'border-right:3px solid #fff;border-top:3px solid #fff'], ['left:70px;bottom:70px', 'border-left:3px solid #fff;border-bottom:3px solid #fff'], ['right:70px;bottom:70px', 'border-right:3px solid #fff;border-bottom:3px solid #fff']].map(([a, b]) => `<div class="abs" style="${a};width:46px;height:46px;${b}"></div>`).join('')}
    <div class="abs" style="left:96px;top:86px;display:flex;align-items:center;gap:12px;font:600 22px Mono"><i style="display:block;width:16px;height:16px;border-radius:50%;background:${C.red};box-shadow:0 0 10px ${C.red}"></i>REC</div>
    <div class="abs" style="left:50%;top:50%;width:150px;height:96px;margin:-48px 0 0 -75px;border:1.5px solid rgba(255,255,255,.6)"></div>
    <div class="abs" style="left:50%;top:50%;width:14px;height:1.5px;margin-left:-7px;background:rgba(255,255,255,.7)"></div>
    <div class="abs mono" style="right:96px;bottom:88px;font-size:18px;color:rgba(255,255,255,.85)">${p.meta || 'ISO 800 · 1/50 · F2.8'}</div>
    <div class="abs mono" style="left:96px;bottom:88px;font-size:18px;color:rgba(255,255,255,.85)">${p.src || ''}</div>`,
  // discreet date / place line
  date: p => `<div class="abs" style="left:96px;top:92px;font:600 20px Inter;letter-spacing:.32em;color:#fff;text-shadow:0 1px 10px rgba(0,0,0,.8)">${p.text}</div>`,
  // name super
  lower: p => `<div class="abs" style="left:0;right:0;bottom:0;height:420px;background:linear-gradient(to top,rgba(0,0,0,.6),transparent)"></div>
    <div class="abs" style="left:96px;bottom:150px"><div style="width:56px;height:5px;background:${p.col || C.gre};margin-bottom:16px"></div>
    <div style="font:800 54px Inter;letter-spacing:-.01em">${p.name}</div><div class="cap" style="color:#d8d8d8;margin-top:8px">${p.role}</div></div>`,
  // soundbite subtitle
  sub: p => `<div class="abs" style="left:180px;right:180px;bottom:84px;text-align:center;font:600 42px/1.3 Inter;text-shadow:0 2px 4px rgba(0,0,0,.8),0 0 24px rgba(0,0,0,.6)">
    ${p.who ? `<div class="cap" style="font-size:15px;color:#cfcfcf;margin-bottom:10px">${p.who}</div>` : ''}${hi(p.text, p.col || '#F5D76E')}</div>`,
  shade: () => `<div class="abs" style="left:0;right:0;bottom:0;height:380px;background:linear-gradient(to top,rgba(0,0,0,.62),transparent)"></div>`,
  // labels that keep hypotheticals honest
  label: p => `<div class="abs" style="${p.pos || 'right:96px;top:92px'}"><span class="tag">${p.text}</span></div>`,
  // big word / short title over picture
  word: p => `<div class="abs" style="inset:0;display:flex;align-items:center;justify-content:center"><div style="font:400 ${p.size || 220}px/1 Anton;letter-spacing:.02em;color:#fff;text-shadow:0 8px 40px rgba(0,0,0,.6)">${p.text}</div></div>`,
  score: p => `<div class="abs" style="left:96px;top:86px;display:flex;align-items:stretch;font:400 40px Bebas;letter-spacing:.04em;box-shadow:0 10px 30px rgba(0,0,0,.45)">
      <div style="background:${p.c1 || C.bar};padding:10px 22px 4px">${p.home}</div><div style="background:#fff;color:${C.ink};padding:10px 22px 4px">${p.score}</div>
      <div style="background:${p.c2 || C.ink};padding:10px 22px 4px">${p.away}</div><div style="background:rgba(10,10,10,.75);padding:18px 20px 0;font:600 15px Inter;letter-spacing:.18em;color:#cfcfcf">${p.info}</div></div>`,
};

// ---------------------------------------------------------------- plates
const PL = {
  // white newspaper page: cutout + black headline (Scene 02); bg = 'white' | 'bar' to swap identity
  headline: p => `<div class="abs paper" style="inset:0${p.bg === 'bar' ? `;background:linear-gradient(120deg,${C.bar} 0%,${C.barB} 55%,${C.gre} 100%)` : ''}"></div><div class="grain"></div>
    <div class="abs" style="left:110px;top:90px;right:110px;display:flex;justify-content:space-between;border-bottom:3px solid ${p.bg === 'bar' ? '#fff' : C.ink};padding-bottom:16px;color:${p.bg === 'bar' ? '#fff' : C.ink}">
      <span style="font:700 30px Serif">${p.mast || 'The Football Review'}</span><span class="cap" style="font-size:16px;padding-top:12px">${p.date || ''}</span></div>
    ${p.side ? `<div class="abs" style="left:140px;top:250px;width:520px;height:640px;background:url(${img(p.side)}) ${p.sidepos || 'center 25%'}/cover;filter:grayscale(1) contrast(1.1);box-shadow:0 20px 40px rgba(0,0,0,.25)"></div>
      <div class="abs cap" style="left:140px;top:910px;font-size:14px;color:#555">${p.sidecap || ''}</div>` : ''}
    <div class="abs" style="left:${p.side ? 720 : 140}px;top:260px;width:${p.side ? 760 : 1100}px;color:${p.bg === 'bar' ? '#fff' : C.ink}">
      <div class="cap" style="font-size:18px;color:${p.bg === 'bar' ? C.gold : C.gre};margin-bottom:22px">${p.kicker || ''}</div>
      <div style="font:400 ${p.size || 132}px/.92 Anton;letter-spacing:.01em;text-transform:uppercase">${p.title}</div>
      <div style="font:italic 400 30px/1.4 Serif;margin-top:28px;max-width:700px;opacity:.85">${p.dek || ''}</div></div>
    ${p.cut ? `<img src="${img(p.cut)}" class="abs" style="right:${p.cutr ?? 40}px;bottom:0;height:${p.cuth || 1000}px">` : ''}`,
  // scrapbook: torn photos + tape + stamps on paper
  scrap: p => `<div class="abs paper" style="inset:0"></div><div class="grain"></div>
    ${(p.items || []).map((it, i) => `<div class="abs" style="left:${it.x}px;top:${it.y}px;width:${it.w}px;transform:rotate(${it.r || 0}deg);box-shadow:0 16px 30px rgba(0,0,0,.28)">
      <div style="height:${it.h}px;background:url(${img(it.photo)}) ${it.pos || 'center 25%'}/cover;filter:${it.bw ? 'grayscale(1) contrast(1.1)' : 'contrast(1.05) saturate(.9)'}"></div>
      <svg width="${it.w}" height="22" style="display:block"><path d="${torn(it.w, 7 + i * 13)}" fill="${C.paper}"/></svg>
      <div class="tape" style="left:${it.w / 2 - 75}px;top:-18px;transform:rotate(${(i % 2 ? 4 : -3)}deg)"></div>
      ${it.cap ? `<div class="abs cap" style="left:0;bottom:-34px;font-size:14px;color:#333">${it.cap}</div>` : ''}</div>`).join('')}
    ${(p.cuts || []).map(c => `<img src="${img(c.src)}" class="abs" style="left:${c.x}px;bottom:${c.b || 0}px;height:${c.h}px;filter:drop-shadow(0 20px 30px rgba(0,0,0,.35))${c.bw ? ' grayscale(1)' : ''}">`).join('')}
    ${(p.words || []).map(w => `<div class="abs" style="left:${w.x}px;top:${w.y}px;font:400 ${w.size || 120}px/.9 Anton;color:${w.col || C.ink};transform:rotate(${w.r || 0}deg)">${w.text}</div>`).join('')}
    ${(p.stamps || []).map(s => `<div class="abs cap" style="left:${s.x}px;top:${s.y}px;font-size:16px;color:#fff;background:${s.col || C.ink};padding:8px 14px;transform:rotate(${s.r || 0}deg)">${s.text}</div>`).join('')}`,
  // big stat on picture
  stat: p => `<div class="bg" style="background-image:url(${img(p.photo)});background-position:${p.pos || 'center'};filter:grayscale(${p.bw ? 1 : .2}) brightness(.4) contrast(1.1)"></div><div class="vig"></div><div class="grain"></div>
    <div class="abs" style="left:110px;top:${p.top || 300}px"><div class="cap" style="color:${p.col || C.city};font-size:20px">${p.kicker}</div>
      <div style="font:400 ${p.size || 300}px/.85 Anton;margin-top:20px">${p.big}</div><div style="font:600 30px Inter;color:#ddd;margin-top:24px;max-width:1000px">${p.label}</div></div>`,
  // concept composition: cutout over club colours, always labelled
  whatif: p => `<div class="abs" style="inset:0;background:${p.bgcss || `linear-gradient(90deg,${C.bar} 0%,${C.bar} 50%,${C.gre} 50%,${C.gre} 100%)`}"></div>
    <div class="abs" style="inset:0;background:repeating-linear-gradient(90deg,rgba(0,0,0,.0) 0 120px,rgba(0,0,0,.12) 120px 240px)"></div><div class="grain"></div>
    <div class="abs" style="left:110px;top:${p.ttop || 180}px;font:400 ${p.size || 230}px/.85 Anton;color:${p.tcol || '#fff'};letter-spacing:.01em">${p.title || 'WHAT<br>IF?'}</div>
    ${p.kicker ? `<div class="abs cap" style="left:116px;top:${(p.ttop || 180) - 50}px;color:${p.kcol || C.gold}">${p.kicker}</div>` : ''}
    ${p.sub ? `<div class="abs" style="left:116px;top:${p.subtop || 600}px;font:italic 400 34px Serif;color:#f0e6d0;max-width:640px">${p.sub}</div>` : ''}
    <img src="${img(p.cut)}" class="abs" style="right:${p.cutr ?? 120}px;bottom:0;height:${p.cuth || 1040}px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.45))${p.bw ? ' grayscale(1) contrast(1.08)' : ''}${p.flip ? ';transform:scaleX(-1)' : ''}">
    ${p.cut2 ? `<img src="${img(p.cut2)}" class="abs" style="left:${p.cut2l ?? 820}px;bottom:0;height:${p.cut2h || 980}px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.45))${p.cut2bw ? ' grayscale(1) contrast(1.08)' : ''}${p.flip2 ? ';transform:scaleX(-1)' : ''}">` : ''}
    <div class="abs" style="right:96px;top:80px"><span class="tag">${p.label || 'Illustration'}</span></div>`,
  // generations: two pages side by side
  gen: p => `<div class="abs paper" style="inset:0"></div><div class="grain"></div>
    <div class="abs" style="left:0;top:0;width:960px;height:1080px;background:url(${img(p.a)}) ${p.apos || 'center 20%'}/${p.asz || 'cover'};filter:${p.abw ? 'grayscale(1) contrast(1.12)' : 'none'}"></div>
    <div class="abs" style="left:960px;top:0;width:960px;height:1080px;background:url(${img(p.b)}) ${p.bpos || 'center 20%'}/${p.bsz || 'cover'};filter:${p.bbw ? 'grayscale(1) contrast(1.12)' : 'none'}"></div>
    <div class="abs" style="left:958px;top:0;width:4px;height:1080px;background:${C.paper}"></div>
    <div class="abs" style="left:0;right:0;bottom:0;height:360px;background:linear-gradient(to top,rgba(0,0,0,.8),transparent)"></div>
    <div class="abs" style="left:0;right:0;bottom:110px;text-align:center;font:400 150px/1 Anton;letter-spacing:.02em">${p.title}</div>
    ${p.kicker ? `<div class="abs cap" style="left:0;right:0;bottom:270px;text-align:center;color:#e6dcc4">${p.kicker}</div>` : ''}`,
  // final score card
  scorecard: p => `<div class="bg" style="background-image:url(${img(p.photo)});background-position:${p.pos || 'center'};filter:brightness(.32) saturate(.7) blur(2px);transform:scale(1.04)"></div><div class="grain"></div>
    <div class="abs" style="left:0;right:0;top:300px;text-align:center"><div class="cap" style="color:#ddd">${p.kicker}</div>
      <div style="display:flex;justify-content:center;align-items:center;gap:56px;margin-top:34px;font:400 120px/1 Anton">
        <span style="border-bottom:10px solid ${p.c1}">${p.home}</span><span style="font-size:170px">${p.score}</span><span style="border-bottom:10px solid ${p.c2}">${p.away}</span></div>
      <div style="font:600 26px Inter;color:#d0d0d0;margin-top:44px">${p.scorers || ''}</div></div>`,
  // split comparison Haaland (Barça side, conceptual) vs Mbappé (Madrid, real)
  split: p => `<div class="abs" style="left:0;top:0;width:960px;height:1080px;background:linear-gradient(160deg,${C.bar},${C.barB} 60%,${C.gre})"></div>
    <div class="abs" style="left:960px;top:0;width:960px;height:1080px;background:linear-gradient(160deg,#fafaf8,#d8d8d4)"></div><div class="grain"></div>
    <img src="${img(p.a)}" class="abs" style="left:${p.ax ?? 120}px;bottom:0;height:${p.ah || 960}px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.4))${p.abw ? ' grayscale(1) contrast(1.08)' : ''}${p.aflip ? ';transform:scaleX(-1)' : ''}">
    <img src="${img(p.b)}" class="abs" style="left:${p.bx ?? 1080}px;bottom:0;height:${p.bh || 960}px;filter:drop-shadow(0 30px 40px rgba(0,0,0,.3))${p.bbw ? ' grayscale(1) contrast(1.08)' : ''}${p.bflip ? ';transform:scaleX(-1)' : ''}">
    <div class="abs" style="left:0;right:0;top:${p.top || 70}px;text-align:center;font:400 ${p.size || 110}px/1 Anton;letter-spacing:.02em;color:#fff;mix-blend-mode:difference">${p.title}</div>
    ${p.sub ? `<div class="abs" style="left:0;right:0;top:${(p.top || 70) + (p.size || 110) + 16}px;text-align:center;font:400 ${Math.round((p.size || 110) * .62)}px/1 Anton;color:#fff;mix-blend-mode:difference">${p.sub}</div>` : ''}
    ${p.at ? `<div class="abs" style="left:0;width:960px;bottom:150px;text-align:center;font:400 96px/1 Anton;letter-spacing:.03em;color:#fff;text-shadow:0 6px 30px rgba(0,0,0,.6)">${p.at}</div>` : ''}
    ${p.bt ? `<div class="abs" style="left:960px;width:960px;bottom:150px;text-align:center;font:400 96px/1 Anton;letter-spacing:.03em;color:${C.ink}">${p.bt}</div>` : ''}
    <div class="abs" style="left:96px;bottom:80px"><span class="tag">${p.la || 'Conceptual'}</span></div><div class="abs" style="right:96px;bottom:80px"><span class="tag">${p.lb || 'Real Madrid'}</span></div>`,
  // contract document
  contract: p => `<div class="abs" style="inset:0;background:#1b1b1b"></div><div class="grain"></div>
    <div class="abs" style="left:150px;top:120px;width:860px;height:860px;background:url(${img(p.photo)}) ${p.pos || 'center'}/cover;filter:contrast(1.05) saturate(.85);box-shadow:0 30px 60px rgba(0,0,0,.5)"></div>
    <div class="abs paper" style="left:900px;top:170px;width:820px;padding:70px 70px 90px;color:${C.ink};transform:rotate(1.4deg);box-shadow:0 30px 60px rgba(0,0,0,.45)">
      <div class="cap" style="font-size:16px;color:#555">${p.kicker || 'Manchester City · Official'}</div><div style="height:2px;background:${C.ink};margin:18px 0 30px"></div>
      <div style="font:400 210px/.85 Anton;color:${C.red}">${p.big || '2034'}</div>
      <div style="font:800 40px/1.15 Inter;margin-top:24px">${p.title || 'Contract until summer 2034'}</div>
      <div style="font:400 24px/1.5 Inter;color:#333;margin-top:22px">${p.body || ''}</div>
      <svg class="abs" style="left:0;bottom:-21px" width="820" height="22"><path d="${torn(820)}" fill="${C.paper}"/></svg></div>
    <div class="abs" style="left:150px;bottom:60px"><span class="tag">${p.note || 'Document: illustrative · dates from the official announcement'}</span></div>`,
  // quote card with real attribution
  quote: p => `<div class="bg" style="background-image:url(${img(p.photo)});background-position:${p.pos || 'center 25%'};filter:grayscale(1) brightness(.36) contrast(1.15)"></div><div class="vig"></div><div class="grain"></div>
    <div class="abs" style="left:120px;top:${p.top || 300}px;width:${p.qw || 1150}px"><div style="font:400 200px/.6 Serif;color:${p.col || C.city};height:100px">“</div>
      <div style="font:italic 400 ${p.size || 76}px/1.18 Serif">${p.text}</div><div style="width:70px;height:4px;background:${p.col || C.city};margin:40px 0 18px"></div>
      <div class="cap" style="color:#d6d6d6">${p.who}</div>${p.note ? `<div style="font:400 24px Inter;color:#aaa;margin-top:16px">${p.note}</div>` : ''}</div>`,
  // final / chapter card on black
  title: p => `<div class="abs" style="inset:0;background:#050505"></div><div class="grain"></div>
    ${p.photo ? `<div class="bg" style="background-image:url(${img(p.photo)});background-position:${p.pos || 'center'};filter:grayscale(${p.bw ? 1 : 0}) brightness(.35)"></div>` : ''}
    <div class="abs" style="inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
      ${p.kicker ? `<div class="cap" style="color:${C.gold};margin-bottom:28px">${p.kicker}</div>` : ''}
      <div style="font:400 ${p.size || 170}px/.95 Anton;letter-spacing:.02em">${p.title}</div>
      ${p.sub ? `<div style="font:italic 400 34px Serif;color:#ddd;margin-top:30px">${p.sub}</div>` : ''}</div>`,
  // a vertical/small photo shown sharp: framed panel over its own blurred copy (editorial inset)
  side: p => `<div class="bg" style="background-image:url(${img(p.photo)});background-position:center;filter:blur(30px) brightness(.32) saturate(.7);transform:scale(1.2)"></div><div class="grain"></div>
    <div class="abs" style="${p.right ? 'right' : 'left'}:${p.m ?? 230}px;top:54px;width:${p.pw || 830}px;height:972px;background:url(${img(p.photo)}) ${p.pos || 'center 30%'}/cover;box-shadow:0 30px 80px rgba(0,0,0,.65);filter:${p.filter || 'contrast(1.05) saturate(.9)'}"></div>
    ${p.cap ? `<div class="abs" style="${p.right ? 'left' : 'right'}:${(p.m ?? 230)}px;bottom:80px"><span class="tag">${p.cap}</span></div>` : ''}`,
  // official starting XI card: names, highlight on the replacement, red marker on the absentee among the substitutes
  lineup: p => `<div class="bg" style="background-image:url(${img(p.photo)});background-position:${p.pos || 'center'};filter:grayscale(1) brightness(.28) blur(2px);transform:scale(1.04)"></div><div class="grain"></div>
    <div class="abs paper" style="left:250px;top:90px;width:1420px;height:900px;color:${C.ink};box-shadow:0 40px 80px rgba(0,0,0,.6);transform:rotate(-.6deg)">
      <div style="display:flex;justify-content:space-between;padding:46px 60px 18px;border-bottom:3px solid ${C.ink};margin:0 30px">
        <div><div class="cap" style="font-size:17px;color:#666">${p.kicker || ''}</div><div style="font:400 72px/1 Anton;margin-top:12px">${p.title || ''}</div></div>
        <div class="mono" style="font-size:18px;color:#444;text-align:right;padding-top:16px">${p.meta || ''}</div></div>
      <div style="display:flex;gap:70px;padding:26px 90px">
        <div style="flex:1.1"><div class="cap" style="font-size:14px;color:#888;margin-bottom:14px">Starting XI</div>
          ${(p.xi || []).map(([n, name]) => `<div style="font:600 38px/1.42 Inter;display:flex;gap:18px"><span class="mono" style="width:44px;color:#999">${n}</span><span style="${p.hi === name && p.step >= 1 ? `background:linear-gradient(transparent 12%, ${C.lime} 12%, ${C.lime} 88%, transparent 88%);padding:0 10px;margin-left:-10px` : ''}">${name}</span></div>`).join('')}</div>
        <div style="flex:1"><div class="cap" style="font-size:14px;color:#888;margin-bottom:14px">Substitutes</div>
          ${(p.subs || []).map(([n, name]) => `<div style="font:400 29px/1.5 Inter;display:flex;gap:16px;position:relative;color:${p.miss === name && p.step >= 2 ? C.ink : '#555'}"><span class="mono" style="width:40px;color:#aaa">${n}</span><span style="position:relative${p.miss === name && p.step >= 2 ? ';font-weight:800' : ''}">${name}
            ${p.miss === name && p.step >= 2 ? `<svg style="position:absolute;left:-30px;top:-12px" width="240" height="72" viewBox="0 0 210 64" preserveAspectRatio="none"><path d="M14 34 C 18 6, 190 2, 198 28 C 205 56, 30 64, 10 40 C 2 28, 40 10, 90 8" fill="none" stroke="${C.red}" stroke-width="5" stroke-linecap="round"/></svg>` : ''}</span></div>`).join('')}</div></div>
      ${p.note && p.step >= 2 ? `<div class="abs" style="right:70px;bottom:48px;font:italic 400 30px Serif;color:${C.red}">${p.note}</div>` : ''}</div>`,
  // the two numbers of the film: split composition
  numbers: p => `<div class="abs" style="left:0;top:0;width:960px;height:1080px;background:url(${img(p.a)}) ${p.apos || 'center 25%'}/cover;filter:brightness(.42) saturate(.85)"></div>
    <div class="abs" style="left:960px;top:0;width:960px;height:1080px;background:url(${img(p.b)}) ${p.bpos || 'center 25%'}/cover;filter:grayscale(1) brightness(.36) contrast(1.1)"></div>
    <div class="abs" style="left:958px;top:0;width:4px;height:1080px;background:${C.lime}"></div><div class="grain"></div>
    ${[[0, p.n1, p.l1, p.s1], [960, p.n2, p.l2, p.s2]].map(([x, n, l, sub], i) => `<div class="abs" style="left:${x}px;width:960px;top:${p.top || 250}px;text-align:center;opacity:${i === 1 && p.step === 0 ? 0 : 1}">
      <div style="font:400 360px/.85 Anton;color:${i ? '#fff' : C.lime}">${n}</div><div style="font:400 92px/1 Anton;letter-spacing:.06em;margin-top:18px">${l}</div>
      <div class="cap" style="margin-top:26px;color:#d8d8d8">${sub || ''}</div></div>`).join('')}`,
  // authentic headline as a press clipping over a blurred photo (outlet, date, marker on one phrase)
  clip: p => `<div class="bg" style="background-image:url(${img(p.photo)});background-position:${p.pos || 'center'};filter:brightness(.3) blur(3px) saturate(.7);transform:scale(1.05)"></div><div class="grain"></div>
    <div class="abs paper" style="left:${p.x ?? 300}px;top:${p.y ?? 210}px;width:${p.w || 1320}px;padding:46px 60px 56px;color:${C.ink};transform:rotate(${p.rot ?? -1}deg);box-shadow:0 40px 80px rgba(0,0,0,.6)">
      <div style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid ${C.ink};padding-bottom:14px">
        <span style="font:700 34px Serif">${p.outlet}</span><span class="mono" style="font-size:18px;color:#555">${p.date}</span></div>
      <div style="font:700 ${p.size || 58}px/1.14 Serif;margin-top:28px">${mark(p.head, p.mk || C.lime)}</div>
      ${p.dek ? `<div style="font:italic 400 28px/1.45 Serif;color:#444;margin-top:22px">${p.dek}</div>` : ''}
      <svg class="abs" style="left:0;bottom:-21px" width="${p.w || 1320}" height="22"><path d="${torn(p.w || 1320, 11)}" fill="${C.paper}"/></svg></div>
    ${p.tag ? `<div class="abs" style="left:${p.x ?? 300}px;top:${(p.y ?? 210) - 56}px"><span class="tag">${p.tag}</span></div>` : ''}`,
  // historic night: warm full photo, place and year in serif
  place: p => `<div class="bg" style="background-image:url(${img(p.photo)});background-position:${p.pos || 'center 30%'};filter:sepia(.22) saturate(1.05) contrast(1.05) brightness(.9)"></div><div class="vig"></div><div class="grain"></div>
    <div class="abs" style="left:0;right:0;bottom:0;height:460px;background:linear-gradient(to top,rgba(0,0,0,.78),transparent)"></div>
    <div class="abs" style="left:110px;bottom:130px"><div style="font:400 130px/1 Serif;letter-spacing:.02em">${p.place}<span style="color:${C.lime}"> — </span>${p.year}</div>
      <div class="mono" style="font-size:22px;color:#e8e2d0;margin-top:22px">${p.sub || ''}</div></div>`,

  // run of results: one row per match, rows appear with p.step, losses in red
  results: p => `<div class="bg" style="background-image:url(${img(p.photo)});background-position:${p.pos || 'center'};filter:grayscale(1) brightness(.26) blur(2px);transform:scale(1.04)"></div><div class="grain"></div>
    <div class="abs" style="left:150px;top:120px"><div class="cap" style="color:${C.lime}">${p.kicker || ''}</div><div style="font:400 92px/1 Anton;margin-top:14px">${p.title || ''}</div></div>
    <div class="abs" style="left:150px;right:150px;top:330px">${(p.rows || []).map(([d, h, s, a, res], i) => `<div style="display:flex;align-items:center;gap:40px;padding:16px 0;border-bottom:1px solid rgba(255,255,255,.18);opacity:${i < (p.step ?? 99) ? 1 : 0}">
      <span class="mono" style="width:150px;font-size:22px;color:#bbb">${d}</span><span style="flex:1;text-align:right;font:600 44px Inter">${h}</span>
      <span style="width:170px;text-align:center;font:400 64px/1 Anton;background:${res === 'L' ? C.red : '#2a2a2a'};padding:8px 0 4px">${s}</span><span style="flex:1;font:600 44px Inter">${a}</span></div>`).join('')}</div>
    ${p.note ? `<div class="abs mono" style="left:150px;bottom:70px;font-size:17px;color:#999">${p.note}</div>` : ''}`,
  // a big clock / minute marker
  clock: p => `<div class="bg" style="background-image:url(${img(p.photo)});background-position:${p.pos || 'center'};filter:brightness(.3) saturate(.6) blur(3px);transform:scale(1.05)"></div><div class="vig"></div><div class="grain"></div>
    <div class="abs" style="left:0;right:0;top:250px;text-align:center"><div class="cap" style="color:#ddd">${p.kicker || ''}</div>
      <div style="font:400 330px/1 Anton;color:${p.col || '#fff'};margin-top:20px">${p.big}</div><div style="font:600 40px Inter;margin-top:16px">${p.label || ''}</div></div>`,
  // two/three photos side by side (vertical photos in a 16:9 film)
  duo: p => panels(p, 2), trio: p => panels(p, 3),
  // a printed photo on a dark table (keeps small photos sharp)
  print: p => `<div class="abs" style="inset:0;background:#191816"></div><div class="grain"></div>
    <div class="abs" style="left:380px;top:110px;width:1160px;background:#f5f2ea;padding:24px 24px 90px;transform:rotate(${p.rot ?? -1.2}deg);box-shadow:0 40px 70px rgba(0,0,0,.65)">
      <div style="height:690px;background:url(${img(p.photo)}) ${p.pos || '50% 30%'}/cover;filter:${p.filter || 'contrast(1.06) saturate(.8)'}${p.bw ? ' grayscale(1)' : ''}"></div>
      ${p.caption ? `<div style="display:flex;justify-content:space-between;align-items:baseline;margin-top:26px;color:#222"><span style="font:italic 400 36px Serif">${p.caption}</span><span class="mono" style="font-size:18px;color:#6b6860">${p.meta || ''}</span></div>` : ''}</div>`,
  // editorial monitor: the interview video is composited by the assembler into the box (left 330, top 150, 1260x709)
  monitor: p => `<div class="abs" style="inset:0;background:linear-gradient(135deg,${C.bar},${C.barB} 60%,#020611)"></div><div class="grain"></div>
    <div class="abs" style="left:318px;top:138px;width:1284px;height:733px;background:#050505;box-shadow:0 40px 80px rgba(0,0,0,.6);outline:1.5px solid rgba(255,255,255,.35)"></div>
    <div class="abs cap" style="left:330px;top:96px;color:${C.gold};font-size:16px">${p.kicker || ''}</div>
    <div class="abs mono" style="right:330px;top:98px;color:#cfd6e6;font-size:15px">${p.meta || ''}</div>
    <div class="abs" style="left:330px;top:900px;font:800 40px Inter">${p.name || ''}</div><div class="abs cap" style="left:330px;top:956px;font-size:15px;color:#c9cfdd">${p.role || ''}</div>`,
  // discreet end card (no subscribe interruption)
  end: p => `<div class="abs" style="inset:0;background:#050505"></div><div class="grain"></div>
    <div class="abs" style="inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center">
      <div style="font:400 64px/1.1 Anton;letter-spacing:.03em">${p.title}</div><div style="width:60px;height:3px;background:${C.gold};margin:34px 0"></div>
      <div class="mono" style="font-size:16px;color:#8d8a83;line-height:2;max-width:1400px">${p.credits}</div></div>`,
};
function panels(p, k) {
  const g = 10, w = (1920 - g * (k - 1)) / k;
  return `<div class="abs" style="inset:0;background:#0b0b0b"></div>` + p.photos.slice(0, k).map((ph, i) => `<div class="abs" style="left:${i * (w + g)}px;top:0;width:${w}px;height:1080px;overflow:hidden">
      <div class="abs" style="inset:0;background:url(${img(ph.photo)}) ${ph.pos || 'center'}/cover;filter:contrast(1.07) saturate(.86) brightness(.96)${ph.bw ? ' grayscale(1)' : ''}"></div>
      <div class="abs" style="inset:0;background:radial-gradient(ellipse at 50% 42%,transparent 55%,rgba(0,0,0,.5))"></div>
      ${ph.cap ? `<div class="abs" style="left:28px;bottom:34px"><span class="tag" style="font-size:13px">${ph.cap}</span></div>` : ''}</div>`).join('') + `<div class="grain"></div>`;
}
const page = (body, kind) => `<!doctype html><html><head><meta charset="utf-8"><style>${CSS}</style></head><body class="${kind}">${body}</body></html>`;
module.exports = { K, C, CSS, OV, PL, page, img, mark };
