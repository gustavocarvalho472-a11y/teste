"""Peças só deste vídeo: a cabeça que sai da água, o olho âmbar, a água, a chuva, os homens em silhueta, a arca."""
from pecas import *
TUDO = skia.Rect.MakeWH(W, H)
def olho(c, x, y, r, t, a=1., k=1.):
    """o olho aceso: a marca do vídeo (abertura, 28, 34, 75, capa)"""
    if a <= 0: return
    v = (.88 + .12 * math.sin(t * 3.1)) * a; glow(c, x, y, r * 9 * k, '#FF7A14', .50 * v); glow(c, x, y, r * 3.4, '#FFC04A', .55 * v)
    p = skia.Path(); p.moveTo(x - r * 1.55, y + r * .12); p.quadTo(x, y - r * 1.25, x + r * 1.55, y + r * .05); p.quadTo(x, y + r * 1.05, x - r * 1.55, y + r * .12); p.close()
    c.drawPath(p, P('#FFB02E', v, shader=rad((x, y), r * 1.6, ['#FFF6D0', '#FFB02E', '#C4480E'], [0, .45, 1]))); c.drawCircle(x, y - r * .05, r * .30, P('#2A0A02', v))
def gig(c, x, base, h, t, ac=1., esc=0., corte=.78, a=1., sombra=.75):
    est(c, 'g_amon', x, base, h, a, escuro=esc, corte=corte, sombra=sombra); olho(c, x + .066 * h, base - .655 * h, h * .026, t, ac * a)
def crista(t, y, passo=30):
    return [(x, y + 9 * math.sin(x * .007 + t * 1.4) + 5 * math.sin(x * .019 - t * 2.1)) for x in range(-30, W + 60, passo)]
def agua(c, t, y, esc=.25, n='v_mar', z=1.12, a=1.):
    if y > H + 30: return
    q = crista(t, y); p = skia.Path(); p.moveTo(-30, H + 10); [p.lineTo(*v) for v in q]; p.lineTo(W + 30, H + 10); p.close(); l = skia.Path(); l.moveTo(*q[0]); [l.lineTo(*v) for v in q[1:]]
    c.save(); c.clipPath(p, True); video(c, n, t, z=z, a=a); c.drawRect(TUDO, P(INK, 1, shader=lin((0, y), (0, H), [(INK, esc * .3), (INK, min(1, esc + .5))]))); c.restore()
    c.drawPath(l, P('#6E8CFF', .40 * a, 16, 12)); c.drawPath(l, P('#D8E2FF', .65 * a, 3))
def chuva(c, t, a=.8): video(c, 'v_chuva', t, z=1.02, a=a, blend=skia.BlendMode.kScreen)
def homem(c, x, y, h, cor='#08040A', a=1., passo=None, lado=1, caj=True):
    s, sw = h, 0 if passo is None else math.sin(passo); X = lambda u: x + u * s * lado; pt = P(cor, a); p = skia.Path()
    p.addCircle(X(.012), y - .925 * s, .062 * s); p.moveTo(X(-.05), y - .88 * s); p.cubicTo(X(-.16), y - .85 * s, X(-.15), y - .6 * s, X(-.13), y - .4 * s); p.lineTo(X(-.155 - .03 * sw), y - .09 * s); p.lineTo(X(.12 + .03 * sw), y - .09 * s); p.lineTo(X(.11), y - .5 * s); p.cubicTo(X(.15), y - .75 * s, X(.12), y - .85 * s, X(.05), y - .88 * s); p.close(); c.drawPath(p, pt)
    for g, u in ((1, -.05), (-1, .05)): c.drawLine(X(u), y - .12 * s, X(u + .07 * sw * g), y, P(cor, a, .05 * s))
    if caj: c.drawLine(X(.19), y - .98 * s, X(.21 + .02 * sw), y, P(cor, a, max(1.5, .022 * s)))
def duna(c, y, cor, seed=0, amp=60, a=1.):
    p = skia.Path(); p.moveTo(-10, H + 10); [p.lineTo(x, y + amp * math.sin(x * .0021 + seed) + amp * .4 * math.sin(x * .0057 + seed * 2.3)) for x in range(-20, W + 40, 20)]; p.lineTo(W + 20, H + 10); p.close(); c.drawPath(p, P(cor, a))
def yduna(x, y, seed=0, amp=60): return y + amp * math.sin(x * .0021 + seed) + amp * .4 * math.sin(x * .0057 + seed * 2.3)
def arca(c, x, y, s, t, rot=0., bal=1.4, cor=('#7A4320', '#1E0B05'), furo=0.):
    c.save(); c.translate(x, y); c.rotate(rot + bal * math.sin(t * .9)); c.scale(s, s); K = skia.Path(); K.moveTo(-640, -160); K.quadTo(-610, 90, -430, 140); K.lineTo(430, 140); K.quadTo(610, 90, 640, -160); K.close()
    for R_ in (skia.Rect.MakeLTRB(-440, -340, 440, -150),): c.drawRect(R_, P(INK, 1, shader=lin((-440, 0), (440, 0), ['#A9672F', '#2A1008'])))
    T = skia.Path(); T.moveTo(-510, -335); T.lineTo(-400, -440); T.lineTo(400, -440); T.lineTo(510, -335); T.close(); c.drawPath(T, P(INK, 1, shader=lin((0, -440), (0, -335), ['#D08A45', '#4A2210'])))
    c.drawPath(K, P(INK, 1, shader=lin((-600, -160), (600, 140), list(cor)))); c.save(); c.clipPath(K, True); r = np.random.default_rng(5)
    for j in range(8): yy = -150 + j * 38; q = skia.Path(); q.moveTo(-660, yy); q.quadTo(0, yy + 34, 660, yy); c.drawPath(q, P('#120502', .75, 4)); c.drawPath(q, P('#F0B878', .16, 2)); [c.drawLine(u, yy + 14, u, yy + 50, P('#120502', .6, 3)) for u in r.integers(-600, 600, 6)]
    c.restore()
    for u in range(-400, 401, 80): c.drawLine(u, -338, u, -152, P('#120502', .55, 3))
    for u in range(-380, 381, 95): c.drawRect(skia.Rect.MakeXYWH(u - 16, -300, 32, 42), P('#FFB347', .85)); 
    if furo > 0: c.drawRoundRect(skia.Rect.MakeXYWH(250 - 62 * furo, -60 - 48 * furo, 124 * furo, 96 * furo), 8, 8, P('#120502')); c.drawRoundRect(skia.Rect.MakeXYWH(250 - 54 * furo, -60 - 40 * furo, 108 * furo, 80 * furo), 6, 6, P('#FFB347', .95))
    c.restore()
def barras(c, x, y, w, n, gap, cor, seed=3, alt=16, a=1., pula=(), p=1.):
    """linhas de um manuscrito em abstrato; pula = linhas que não se desenham"""
    r = np.random.default_rng(seed)
    for j in range(n):
        u = 0; ws = r.integers(50, 170, 40)
        for k in ws:
            if u + k > w: break
            if j not in pula and p * n > j: c.drawRoundRect(skia.Rect.MakeXYWH(x + u, y + j * gap, k * cl(p * n - j), alt), 4, 4, P(cor, a))
            u += k + 22
def tag(c, s, x, y, t, t0, cor=VERM, fg=IVORY, size=34, al='l'):
    q = pr(t, t0, .45)
    if q <= 0: return
    w = measure(s, size, 800, .08) + 48; x = x - w / 2 if al == 'c' else x - w if al == 'r' else x; c.drawRect(skia.Rect.MakeXYWH(x, y - size * 1.12, w * expo(q), size * 1.62), P(cor)); text(c, s, x + 24, y, size, 800, fg, tr=.08, p=q)
def conta(a, b, p): return int(round(mix(a, b, cub(cl(p)))))
def mil(n): return f'{n:,}'.replace(',', L(',', '.'))
def escurece(c, a, h=INK): a > 0 and c.drawRect(TUDO, P(h, a))
_tf = {}
def antigo(c, s, x, y, size, fam='grego', cor='#2A0F08', a=1., al='c', w=700, sh=0., brilho=False):
    """grego com acentos e hebraico (que se desenha de trás para a frente)"""
    if a <= 0: return 0
    k = (fam, w)
    if k not in _tf:
        b = skia.Typeface.MakeFromFile(S + f'font/{fam}.ttf'); ar = skia.FontArguments(); VP = skia.FontArguments.VariationPosition; ar.setVariationDesignPosition(VP(VP.Coordinates([VP.Coordinate(int.from_bytes(b'wght', 'big'), float(w))]))); _tf[k] = b.makeClone(ar)
    f = skia.Font(_tf[k], size); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); s = s[::-1] if fam == 'hebraico' else s; m = f.measureText(s); x0 = x - (m / 2 if al == 'c' else m if al == 'r' else 0)
    if sh: c.drawString(s, x0, y + size * .05, f, P(INK, .7 * sh * a, 0, size * .06))
    c.drawString(s, x0, y, f, P(cor, a, shader=lin((0, y - size * .7), (0, y), ['#FFF3CB', '#D98A1C']) if brilho else None)); return m
