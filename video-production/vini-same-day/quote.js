// quote.js : the thumbnail's visual language as reusable pieces (split slash, big quotes, red brush)
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), ease = x => 1 - Math.pow(1 - clamp(x), 3), rise = (t, a, d) => ease((t - a) / d), smooth = x => { x = clamp(x); return x * x * (3 - 2 * x); };
const rnd = s => { let x = Math.sin(s * 127.1) * 43758.5453; return x - Math.floor(x); };
function brush(seed = 1) { // rough red paint stroke with a blue-violet tail, stretched to its box
  let p = `<path d="M16 ${9+rnd(seed)*3}L988 ${5+rnd(seed+1)*3}L${978+rnd(seed+2)*12} ${92+rnd(seed+3)*3}L12 ${95+rnd(seed+4)*3}Z" fill="#DE1129"/>`; for (let i = 0; i < 26; i++) { const y = 6 + i * 3.4, e = Math.min(i, 25 - i) / 12, a = 3 + (1 - e) * 26 * rnd(seed + i) + 6 * rnd(seed * 3 + i), b = 997 - (1 - e) * 30 * rnd(seed * 5 + i) - 8 * rnd(seed * 7 + i); p += `<path d="M${a} ${y + 3}L${b} ${y - 3}" stroke="${rnd(seed * 11 + i) > .8 ? '#D40F23' : '#E3132A'}" stroke-width="${4.6 + rnd(seed * 13 + i) * 1.6}" stroke-linecap="round"/>`; }
  return `<svg viewBox="0 0 1000 100" preserveAspectRatio="none" style="position:absolute;left:-4%;top:-6%;width:108%;height:118%;overflow:visible"><defs><linearGradient id="bv${seed}"><stop offset="0" stop-color="#2F6BFF"/><stop offset="1" stop-color="#8B2BFF" stop-opacity="0"/></linearGradient></defs><path d="M90 101L520 92L120 108Z" fill="url(#bv${seed})"/>${p}</svg>`; }
// lines: [text, brush?] ; k(t) in 0..1 per line comes from `at` (seconds)
function quote(t, { x, y, lines, at, out = 1e9, size = 96, w = 800, marks = true, seed = 1, align = 'left' }) {
  const o = 1 - rise(t, out, .18); if (t < at[0] - .02 || o <= 0) return '';
  let h = '';
  lines.forEach((l, i) => { const a = at[Math.min(i, at.length - 1)], r = rise(t, a, .26), b = l[1] ? rise(t, a, .32) : 0, sz = l[2] || size;
    h += l[1] ? `<div style="position:relative;display:inline-block;margin:${.10 * sz}px 0 ${.04 * sz}px ${.18 * sz}px;padding:0 ${.24 * sz}px"><div style="position:absolute;inset:0;visibility:${b > .03 ? 'visible' : 'hidden'};clip-path:inset(-20% ${100 - 112 * b}% -30% -10%)">${brush(seed + i)}</div><div style="position:relative;font:italic 800 ${sz * 1.06}px/1.08 Barlow;letter-spacing:.002em;opacity:${rise(t, a + .1, .2)}">${l[0]}</div></div><br>`
      : `<div style="font:700 ${sz}px/1.04 Barlow;opacity:${r};transform:translateY(${(1 - r) * 26}px)">${l[0]}</div>`; });
  const m = marks ? rise(t, at[0], .25) : 0, last = at[at.length - 1];
  return `<div style="position:absolute;left:${x}px;bottom:${1080 - y}px;width:${w}px;color:#fff;text-transform:uppercase;text-align:${align};white-space:nowrap;opacity:${o};text-shadow:0 4px 22px rgba(0,0,0,.75)">${marks ? `<div style="position:absolute;left:${-.46 * size}px;top:${-.36 * size}px;font:900 ${size * 1.7}px/1 Barlow;opacity:${m};transform:scale(${1.5 - .5 * m})">“</div>` : ''}${h}</div>`; }
const TOP = 1046, BOT = 873; // the slash of the thumbnail
const clipL = d => `polygon(0 0,${TOP + d}px 0,${BOT + d}px 1080px,0 1080px)`, clipR = d => `polygon(${TOP + d}px 0,1920px 0,1920px 1080px,${BOT + d}px 1080px)`;
function slash(k, d = 0, glow = 1) { // k: how much of it is drawn, from the bottom up
  const L = Math.hypot(TOP - BOT, 1080), ang = Math.atan2(TOP - BOT, 1080) * 180 / Math.PI;
  return `<div style="position:absolute;left:${(TOP + BOT) / 2 + d - 5}px;top:${540 - L / 2 - 20}px;width:10px;height:${L + 40}px;transform:rotate(${ang}deg);clip-path:inset(${(1 - k) * 100}% -200px 0 -200px)"><div style="position:absolute;inset:0;background:linear-gradient(#EAF2FF,#FFE9B8 30%,#FFC45A 55%,#FFF3D6 75%,#DDE6FF);box-shadow:0 0 18px 4px rgba(255,176,64,${.75 * glow}),0 0 70px 14px rgba(255,140,40,${.38 * glow})"></div></div>`; }
