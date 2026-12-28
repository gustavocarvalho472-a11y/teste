"""ferramentas dos capítulos II-VII: segmentos e palavras-chave vêm marcados no roteiro, iguais nas duas línguas"""
import sys, re; sys.path.insert(0, '/tmp/claude-0/s/512832457736/scratchpad')
from motor import *
import cenas as C1
from roteiro import R
SEG, KEY = {}, {}
for i in range(15, 75):
    raw = R[i][1 if LANG == 'en' else 2].replace('||', '|').strip(' |').split(); T, cut, ks, on = [], [], [], None
    for x in raw:
        if x == '|': cut.append(len(T)); continue
        v = x.replace('*', ''); st = x.count('*')
        if T and not re.sub(r'[^\w]', '', v): T[-1] += ' ' + v; continue
        if st and on is None: on = len(T)
        T.append(v)
        if (st == 2) or (st == 1 and on != len(T) - 1): ks.append((on, len(T))); on = None
        if re.search(r'[.?!:]"?$', v): cut.append(len(T))
    if LANG == 'en' and i == 21: cut = [k for k in cut if k != 2]
    if LANG == 'en' and i in (44, 49): cut.append(next(k for k, v in enumerate(T) if v == 'says,') + 1)
    cut = sorted(set([0] + [k for k in cut if 0 < k < len(T)] + [len(T)])); SEG[i] = list(zip(cut, cut[1:])); KEY[i] = ks
    assert len(T) == len(VOZ[i]['words']), i
G2 = {i: .55 for i in range(15, 75)}
for i in range(15, 75):
    if R[i][1].rstrip().endswith('||'): G2[i] = 1.05
G2.update({18: 1.5, 28: 2.2, 29: .8, 34: 1.6, 35: 1.5, 36: 1.2, 39: 1.0, 40: 1.3, 44: 1.3, 45: 1.1, 46: 1.4, 50: 1.7, 51: 2.6, 58: 1.6, 59: 1.1, 60: 1.1, 62: 2.6, 66: 1.7, 67: .8, 70: 2.4, 71: 2.2, 73: 1.4, 74: 13.})
TI, INI, OFF = dict(C1.TI), dict(C1.INI), dict(C1.OFF); a_ = C1.FIM
for i in range(15, 75): TI[i] = a_; INI[i] = a_ - .12; OFF[i] = .12; a_ += VOZ[i]['dur'] + G2[i]
FIM = a_
def ts(i, n): return VOZ[i]['words'][SEG[i][n][0]][0] + OFF[i]
def te(i, n): return VOZ[i]['words'][SEG[i][n][1] - 1][1] + OFF[i]
def tk(i, k=0): return VOZ[i]['words'][KEY[i][k][0]][0] + OFF[i]
def kw(i, en, pt, n=0): return cue(i, en, pt, n) + OFF[i]
def linhas(i, a, b, size, maxw, cor):
    ws = VOZ[i]['words']; ks = {j for x in KEY[i] for j in range(*x)}; o, X, big = [[]], 0, 0
    for j in range(a, b):
        k = j in ks; z = measure(ws[j][2].upper(), size * (1.26 if k else .66), 900 if k else 420, -.03) + size * .2; g = 0 if k else z * .55
        if o[-1] and X + z + max(big, g) > maxw: o.append([]); X = big = 0
        o[-1].append((ws[j][2], ws[j][0] + OFF[i], cor if k else None)); X += z; big = max(big, g)
    return o
def dz(c, t, i, n, x, y, size, maxw=1000, al='l', color=IVORY, key=GOLD, ate='prox', m=None, **k):
    """fala cinética do segmento n (até o segmento m); some quando o próximo começa"""
    m = n if m is None else m; a, b = SEG[i][n][0], SEG[i][m][1]
    fim = (ts(i, m + 1) - .16 if m + 1 < len(SEG[i]) else None) if ate == 'prox' else ate
    if t < ts(i, n) - .15 or (fim is not None and t > fim + .3): return
    ks = {j for z in KEY[i] for j in range(*z)}; big = max(measure(VOZ[i]['words'][j][2].upper(), size * (1.30 if j in ks else 1), 900 if j in ks else 760, -.03) for j in range(a, b)); size *= min(1, maxw / big)
    fala(c, t, linhas(i, a, b, size, maxw, key), x, y, size, al, color, key, some=fim, **k)
def pal(c, s, x, y, size, maxw, t, t0, al='l', color=IVORY, sh=.9, de=1.55, w0=250, foil=False, w1=900, vivo=.012, tr=-.045, a=1., sai=None):
    if "'" in s: tr = -.015; s = s.replace("'", '’')
    q = back(pr(t, t0 - .07, .42))
    if q <= 0: return 0
    o = cub(pr(t, sai, .3)) if sai else 0; z = fit(s, size, w1, tr, maxw); text(c, s, x, y, z * mix(de, 1 + vivo * max(0, t - t0), cl(q) if de > 1 else q) * (1 - .2 * o), mix(w0, w1, cl(q)), color, al, tr, a=cl(q * 2) * (1 - o) * a, sh=sh, mode='none', foil=foil); return z
def peq(c, s, x, y, t, t0, size=50, w_=300, color=IVORY, al='l', fam='M', tr=0., sai=None, sh=.6):
    text(c, s, x, y, size, w_, color, al, tr, a=1 - (cub(pr(t, sai, .3)) if sai else 0), sh=sh, fam=fam, p=pr(t, t0, .5))
ROM = {2: ('II', 'CHAPTER TWO', 'CAPÍTULO DOIS'), 3: ('III', 'CHAPTER THREE', 'CAPÍTULO TRÊS'), 4: ('IV', 'CHAPTER FOUR', 'CAPÍTULO QUATRO'), 5: ('V', 'CHAPTER FIVE', 'CAPÍTULO CINCO'), 6: ('VI', 'CHAPTER SIX', 'CAPÍTULO SEIS')}
def capa(c, t, n, art, tit, sub, bg='brasa', esc='#1A0708', nome=None):
    """cartela de capítulo: numeral serifado sobre meio círculo, estátua dentro"""
    fundo(c, bg, t, 1.1); arcos(c, 1290, 540, 420, t, IVORY, .55, p=expo(pr(t, .05, .9))); q = expo(pr(t, .05, .9)); c.save(); c.clipRect(skia.Rect.MakeLTRB(1290, 0, W, H)); c.drawCircle(1290, 540, 420 * q, P(esc)); c.restore()
    shade(c, 'l', .6, k=.6); nome and est(c, nome[0], nome[1] + 40 * (1 - q), nome[2], nome[3] * (1 + .012 * t), a=q)
    r = ROM[n]; text(c, r[0], 1290, 775 if len(r[0]) < 3 else 740, (720 if len(r[0]) == 1 else 560 if len(r[0]) == 2 else 480) * mix(1.3, 1, expo(pr(t, 0, .8))), 780, IVORY, 'c', sh=1, fam='G', mode='none', a=pr(t, 0, .2)); None
    text(c, L(r[1], r[2]), 130, 330, 34, 600, tr=.22, p=pr(t, .1, .5)); text(c, art, 126, 480, 150, 200, p=pr(t, .15, .6), tr=-.02); text(c, tit, 122, 660, fit(tit, 212, 900, -.04, 850), mix(300, 900, cub(pr(t, .25, .8))), IVORY, p=pr(t, .25, .6), sh=.9, tr=-.04)
    text(c, sub, 128, 780, 64, 500, FOIL, fam='G', p=pr(t, .6, .5)); rule(c, 130, 430, 825, pr(t, .7, .7), IVORY, 4)
def pontos(c, t, xs, h, a=.5, r=9, p=None):
    for i, (x, y) in enumerate(xs):
        q = 1 if p is None else back(cl(p * 200 - i)); q > 0 and c.drawCircle(x, y, r * q, P(h, cl(a + .25 * math.sin(i * 3.1 + t * 2.4))))
def corta(c, x0, x1, y, p, h=VERM, w=16):  # risco de pincel
    if p <= 0: return
    e = expo(p); q = skia.Path(); q.moveTo(x0, y + 8)
    for k in range(1, 25): u = k / 24; q.lineTo(mix(x0, x1, u), y + 8 - 18 * u + 5 * math.sin(k * 2.1))
    c.drawPath(trim(q, e), P(h, 1, w)); c.drawPath(trim(q, e), P('#FFB08A', .35, w * .25))
def carimbo(c, s, x, y, size, t, t0, rot=-6, h=VERM):
    q = pr(t, t0, .22)
    if q <= 0: return
    e = mix(2.2, 1, expo(q)); w = measure(s, size, 900, .04); c.save(); c.translate(x, y); c.rotate(rot); c.scale(e, e); r = skia.Rect.MakeLTRB(-w / 2 - 28, -size * .82, w / 2 + 28, size * .38); c.drawRoundRect(r, 10, 10, P(h, cl(q * 2), 8)); text(c, s, 0, size * .13, size, 900, h, 'c', .04, a=cl(q * 2), mode='none'); c.restore()
def verso(c, t, i, a, b, x, y, z, maxw, tinta='#2A0F08', hot=None, aspas=True, lh=1.36, corhot=VERM):
    """citação serifada: acende palavra por palavra; palavras-chave do roteiro ganham tarja"""
    ks = {j for k in KEY[i] for j in range(*k)} if hot is None else hot; X, Y = x, y; aspas and text(c, '“', x - 38, y - 30, z * 3.1, 900, VERM, a=expo(pr(t, 0, .6)), mode='none')
    for j in range(a, b):
        w0, _, s = VOZ[i]['words'][j]; s = s.replace('"', ''); on = cub(pr(t, w0 + OFF[i] - .05, .25)); at = on * (1 - pr(t, w0 + OFF[i] + .35, .5)); ww = measure(s, z, 640, 0, 'G')
        if X > x and X + ww > x + maxw: X = x; Y += z * lh
        if j in ks and on: c.drawRect(skia.Rect.MakeXYWH(X - 10, Y - z * .78, (ww + 20) * on, z * 1.05), P(corhot))
        text(c, s, X, Y, z * (1 + .05 * at), 460 + 260 * on, IVORY if j in ks and on > .5 else tinta, a=.22 + .78 * on, fam='G', mode='none'); X += ww + z * .29
    return Y
def fonte(c, t, s, tipo, x, y, tinta='#2A0F08', d=.3):
    rule(c, x, x + 200, y - 55, pr(t, d, .8), VERM, 6); text(c, s, x, y, 34, 700, tinta, tr=.14, p=pr(t, d + .1, .6)); tipo and selo(c, tipo, x + measure(s, 34, 700, .14) + 36, y - 38, pr(t, d + .2, .6))
def pint(c, n, t, z=1.08, dz_=.03, fx=.5, fy=.5, dfx=.0, dfy=0., a=1.): cover(c, img(n), (0, 0, W, H), z + dz_ * t, cl(fx + dfx * t), cl(fy + dfy * t), a)
def janela(c, x0, x1, f):  # recorte vertical
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, 0, x1, H)); f(); c.restore()
# ícones de traço
def icone(c, n, x, y, s, p, h=GOLD, w=6):
    if p <= 0: return
    P_ = skia.Path(); m = lambda a, b: P_.moveTo(a, b); l = lambda *q: [P_.lineTo(*v) for v in q]
    if n == 'raiz':
        m(0, -90); l((0, -10)); m(0, -50); P_.quadTo(-50, -70, -70, -100); m(0, -40); P_.quadTo(50, -60, 66, -92); 
        for a, b in ((-70, 70), (-34, 96), (0, 105), (38, 92), (72, 64)): m(0, -10); P_.cubicTo(a * .1, 30, a * .9, 20, a, b)
    elif n == 'espada': m(0, -110); l((14, -84), (14, 40), (-14, 40), (-14, -84), (0, -110)); m(-48, 44); l((48, 44)); m(0, 44); l((0, 92)); P_.addCircle(0, 102, 10)
    elif n == 'escudo': m(-76, -84); P_.quadTo(0, -112, 76, -84); P_.cubicTo(80, 20, 50, 70, 0, 106); P_.cubicTo(-50, 70, -80, 20, -76, -84); P_.addCircle(0, -10, 26)
    elif n == 'bracelete':
        P_.addOval(skia.Rect.MakeLTRB(-92, -46, 92, 46)); P_.addOval(skia.Rect.MakeLTRB(-74, -30, 74, 34))
        for k in range(7): an = math.pi * (.12 + .76 * k / 6); P_.addCircle(math.cos(an) * 83, math.sin(an) * 40 + 1, 7)
    elif n == 'pedra': m(-60, -70); l((60, -70), (96, -20), (0, 96), (-96, -20), (-60, -70)); m(-96, -20); l((96, -20)); m(-30, -20); l((0, 96), (30, -20), (0, -70), (-30, -20))
    elif n == 'olho': m(-104, 0); P_.quadTo(0, -92, 104, 0); P_.quadTo(0, 70, -104, 0); P_.addCircle(0, -8, 30); P_.addCircle(0, -8, 9); m(-104, -34); P_.quadTo(0, -130, 112, -40); m(20, 40); P_.quadTo(30, 84, 74, 92); m(-28, 40); l((-34, 96))
    c.save(); c.translate(x, y); c.scale(s, s); c.save(); c.translate(0, 7); c.drawPath(trim(P_, 1) if p >= 1 else P_, P(INK, .5 * cl(p), w + 2, 7)); c.restore()
    pm = skia.PathMeasure(P_, False)
    while True:
        o = skia.Path(); pm.getSegment(0, pm.getLength() * expo(p), o, True); c.drawPath(o, P(h, 1, w))
        if not pm.nextContour(): break
    c.restore()
def cartela(c, x, y, w, h, cor, p, rot=0):
    q = back(p); c.save(); c.translate(x + w / 2, y + h / 2 + 60 * (1 - q)); c.rotate(rot); c.scale(mix(.8, 1, q), mix(.8, 1, q)); r = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h); c.save(); c.translate(0, 18); c.drawRoundRect(r, 18, 18, P('#0A0304', .55 * cl(p * 2), 0, 22)); c.restore(); c.drawRoundRect(r, 18, 18, P(cor, cl(p * 2))); c.translate(-x - w / 2, -y - h / 2)
