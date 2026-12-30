"""B1 · peças deste vídeo: o mapa em relevo, o corpo em linho, a mão negra, a mão de luz, o cesto, as tendas, a cova, a lâmina de luz."""
from cenas_heb import *
# ── mapa
LON0, LAT1, KM = 32.8, 33.9, 1000.
LUG = {'nebo': (35.725, 31.768), 'peor': (35.71, 31.835), 'vale': (35.675, 31.80), 'jerico': (35.455, 31.86), 'jerusalem': (35.23, 31.78), 'santuario': (35.432, 31.787), 'tabor': (35.39, 32.687), 'hermom': (35.857, 33.416), 'gileade': (35.80, 32.30), 'da': (35.652, 33.248), 'efraim': (35.22, 32.12), 'juda': (35.06, 31.50), 'mar': (34.35, 32.35), 'moabe': (35.82, 31.45)}
JORDAO = [(35.555, 31.765), (35.545, 31.82), (35.56, 31.88), (35.545, 31.95), (35.565, 32.02), (35.55, 32.10), (35.57, 32.18), (35.555, 32.27), (35.575, 32.36), (35.56, 32.45), (35.58, 32.54), (35.565, 32.62), (35.585, 32.70)]
def proj(p, cam): return W / 2 + (p[0] - cam[0]) * .848 * cam[2], H / 2 - (p[1] - cam[1]) * cam[2]
def mapa(c, cam, a=1.):
    i = img('mapa'); s = cam[2] / KM; x, y = proj((LON0, LAT1), cam); p = skia.Paint(AntiAlias=True); p.setAlphaf(cl(a)); r_ = skia.Rect.MakeXYWH(x, y, i.width() * s, i.height() * s); x > 0 and (c.save(), c.translate(2 * x, 0), c.scale(-1, 1), c.drawImageRect(i, r_, SAMP, p), c.restore()); c.drawImageRect(i, r_, SAMP, p)
    q = skia.Path(); P_ = [proj(v, cam) for v in JORDAO]; q.moveTo(*P_[0])
    for m, (u, v) in enumerate(zip(P_[1:], P_[2:] + P_[-1:])): q.quadTo(*u, (u[0] + v[0]) / 2, (u[1] + v[1]) / 2)
    w = max(5, cam[2] * .008); c.drawPath(q, P('#0A1240', .6 * a, w * 2.0, w * .5)); c.drawPath(q, P('#2F58D6', a, w)); c.drawPath(q, P('#B9CEFF', .7 * a, w * .28)); return q
def cam_mix(a, b, p): e = cub(cl(p)); return mix(a[0], b[0], e), mix(a[1], b[1], e), math.exp(mix(math.log(a[2]), math.log(b[2]), e))
def ponto(c, x, y, t, t0, cor=VERM, r=13, pulsa=True):
    q = back(pr(t, t0, .4))
    if q <= 0: return
    if pulsa: u = ((t - t0) * .7) % 1; c.drawCircle(x, y, r * (1 + 3.4 * u), P(cor, .7 * (1 - u), 4))
    c.drawCircle(x, y + 4, r * 1.5 * q, P(INK, .5, 0, 8)); c.drawCircle(x, y, r * 1.35 * q, P(IVORY)); c.drawCircle(x, y, r * q, P(cor))
def alfinete(c, x, y, t, t0, s=1., cor=VERM, sai=None):
    q = pr(t, t0, .3); o = cub(pr(t, sai, .45)) if sai else 0
    if q <= 0 or o >= 1: return
    dy = -520 * (1 - q * q) - 300 * o; a = cl(q * 3) * (1 - o); c.drawOval(skia.Rect.MakeXYWH(x - 34 * s, y - 9 * s, 68 * s, 18 * s), P(INK, .55 * q * (1 - o), 0, 7)); c.save(); c.translate(x, y + dy); c.scale(s, s); g = skia.Path(); g.moveTo(0, 0); g.cubicTo(-14, -52, -56, -76, -56, -122); g.cubicTo(-56, -196, 56, -196, 56, -122); g.cubicTo(56, -76, 14, -52, 0, 0); g.close()
    c.drawPath(g, P(cor, a, shader=lin((-56, -180), (56, -40), [('#FF7A4A', a), (cor, a), ('#8E1A12', a)]))); c.drawCircle(0, -124, 24, P(IVORY, a)); c.restore()
def nome(c, s, x, y, t, t0, size=44, al='l', cor=IVORY, w=800, sai=None): peq(c, s, x, y, t, t0, size, w, cor, al, tr=.04, sh=1.5, sai=sai)
# ── cenário
def rocha(c, x, y, w, h, sd=3, cor=('#A5652F', '#3A170C', '#0E0506')):
    """laje de pedra: x centro, y topo"""
    r = np.random.default_rng(sd); p = skia.Path(); n = 22; T = [(x - w / 2 + w * j / n, y + r.normal(0, h * .035) + (h * .16 if j in (0, n) else 0)) for j in range(n + 1)]; p.moveTo(x - w * .56, y + h); [p.lineTo(*v) for v in T]; p.lineTo(x + w * .56, y + h); p.close(); c.save(); c.clipPath(p, True); cover(c, img('f_pedra'), (x - w * .6, y - 40, x + w * .6, y + h + 40), 1.1); c.drawRect(TUDO, P(INK, 1, shader=lin((0, y), (0, y + h), [(cor[0], .55), (cor[1], .86), (cor[2], 1)]), blend=skia.BlendMode.kMultiply)); c.drawRect(TUDO, P(INK, 1, shader=lin((0, y + h * .1), (0, y + h), [(INK, 0), (INK, .9)])))
    for j in range(7): a, b = r.uniform(x - w / 2, x + w / 2), r.uniform(y + h * .1, y + h * .6); q = skia.Path(); q.moveTo(a, b); [q.lineTo(a + k * 26, b + r.normal(0, 16)) for k in range(1, 6)]; c.drawPath(q, P('#120504', .55, 4))
    c.restore(); q = skia.Path(); q.moveTo(*T[0]); [q.lineTo(*v) for v in T[1:]]; c.drawPath(q, P('#FFD79A', .5, 3))
def corpo(c, x, y, w, a=1., t=0., luz=.5, pedra=True):
    """o corpo em linho; x centro, y = onde ele encosta"""
    i = img('x_linho'); h = w * i.height() / i.width()
    if pedra: rocha(c, x + w * .02, y - h * .20, w * 1.18, h * 2.6)
    luz and glow(c, x - w * .1, y - h * .7, w * .62, '#FFC46B', .30 * luz); c.drawOval(skia.Rect.MakeXYWH(x - w * .46, y - h * .30, w * .95, h * .5), P(INK, .7 * a, 0, 22)); p = pa1(a); c.drawImageRect(i, skia.Rect.MakeWH(i.width(), i.height()), skia.Rect.MakeXYWH(x - w / 2, y - h, w, h), SAMP, p)
def pa1(a): p = skia.Paint(AntiAlias=True); p.setAlphaf(cl(a)); return p
def lamina(c, x, y0, y1, w=10, a=1., t=0.):
    """lâmina de luz vertical, de pé entre o corpo e a mão"""
    if a <= 0: return
    glow(c, x, (y0 + y1) / 2, (y1 - y0) * .55, '#FFD98A', .42 * a); c.drawLine(x, y0, x, y1, P('#FFB347', .7 * a, w * 6, w * 4)); c.drawLine(x, y0, x, y1, P('#FFE6A3', .9 * a, w * 2, w * .8)); q = skia.Path(); q.moveTo(x, y0 - 30); q.lineTo(x + w * .8, (y0 + y1) / 2); q.lineTo(x, y1 + 30); q.lineTo(x - w * .8, (y0 + y1) / 2); q.close(); c.drawPath(q, P('#FFFDF2', a))
def cova(c, t, ab=1., terra=0.):
    """de dentro da cova, olhando para cima"""
    c.drawRect(TUDO, P('#0A0304')); r = np.random.default_rng(11); L_, R_, T_, B_ = [mix(960, v, ab) if j < 2 else mix(520, v, ab) for j, v in enumerate((560, 1360, 210, 800))]; p = skia.Path(); pts = []
    for (x0, y0, x1, y1) in ((L_, T_, R_, T_), (R_, T_, R_, B_), (R_, B_, L_, B_), (L_, B_, L_, T_)): pts += [(mix(x0, x1, k / 9) + r.normal(0, 10) * ab, mix(y0, y1, k / 9) + r.normal(0, 10) * ab) for k in range(9)]
    p.moveTo(*pts[0]); [p.lineTo(*v) for v in pts[1:]]; p.close()
    for k in range(26):   # paredes de terra
        q = skia.Path(); s = 1 + k * .085; q.moveTo(*[960 + (pts[0][0] - 960) * s, 510 + (pts[0][1] - 510) * s]); rr = np.random.default_rng(k); [q.lineTo(960 + (x - 960) * (s + rr.normal(0, .012)), 510 + (y - 510) * (s + rr.normal(0, .014))) for x, y in pts[1:]]; q.close(); v = max(0, 1 - k / 20); c.drawPath(q, P(mix_cor('#160706', '#B4622C', v ** 1.6), .9, 30 + k))
    c.save(); c.clipPath(p, True); video(c, 'v_nuvem', t, z=1.15); c.drawRect(TUDO, P('#FFD98A', .25)); c.restore(); glow(c, 960, 505, 900, '#FFB766', .5 * ab); c.save(); c.translate(960, 505)
    for k in range(9): an = -40 + k * 10; c.save(); c.rotate(an * .9 + 2 * math.sin(t * .4 + k)); c.drawRect(skia.Rect.MakeXYWH(-30, 60, 60, 900), P('#FFD9A0', 1, 0, 26, lin((0, 60), (0, 760), [('#FFD9A0', .13 * ab), ('#FFD9A0', 0)]), skia.BlendMode.kScreen)); c.restore()
    c.restore()
def tenda(c, x, y, s, luz=.8, cor='#0B0408', seed=0):
    p = skia.Path(); p.moveTo(x - .62 * s, y); p.quadTo(x - .34 * s, y - .34 * s, x - .02 * s, y - .62 * s); p.quadTo(x + .30 * s, y - .34 * s, x + .62 * s, y); p.close(); c.drawPath(p, P(cor)); luz and glow(c, x, y - .16 * s, s * 1.0, '#FF9A2E', .34 * luz); q = skia.Path(); q.moveTo(x - .14 * s, y); q.lineTo(x - .02 * s, y - .42 * s); q.lineTo(x + .12 * s, y); q.close(); luz and c.drawPath(q, P('#FFB347', luz, shader=lin((0, y - .42 * s), (0, y), [('#FFB347', luz * .8), ('#FFE9B8', luz)]))); c.drawLine(x - .02 * s, y - .62 * s, x - .02 * s, y - .72 * s, P(cor, 1, max(2, s * .02)))
def acampamento(c, t, y0, y1, n=26, sd=5, p=1., luz=1., s0=54, s1=170, cor='#0B0408'):
    r = np.random.default_rng(sd).random((n, 3)); T = sorted([(y0 + (y1 - y0) * q[0] ** 1.3, q[1], q[2], i) for i, q in enumerate(r)])
    for j, (y, u, v, i) in enumerate(T):
        o = back(cl(p * (n + 4) / 4 - j / 4)); k = (y - y0) / max(1, y1 - y0); o > 0 and tenda(c, -40 + u * 2000, y, mix(s0, s1, k) * o, luz * (.72 + .28 * math.sin(t * 2.3 + i * 1.9)), cor)
def ceu(c, t, n=110, y=620, a=1., sd=4): r = np.random.default_rng(sd); [c.drawCircle(x, q, z, P('#FFE9C8', a * (.25 + .5 * abs(math.sin(t * .9 + x))))) for x, q, z in zip(r.uniform(0, W, n), r.uniform(0, y, n), r.uniform(1, 2.9, n))]
def cesto(c, x, y, s, t, bebe=True, tampa=0., bal=1.6):
    """o cesto (tevah): x centro, y linha d'água"""
    c.save(); c.translate(x, y); c.rotate(bal * math.sin(t * 1.1)); c.scale(s, s)
    if bebe and tampa < .95: i = img('bebe'); w = 520; h = w * i.height() / i.width(); c.save(); c.clipRect(skia.Rect.MakeLTRB(-260, -330, 260, -40)); c.drawImageRect(i, skia.Rect.MakeXYWH(-w / 2 + 6, -h - 34, w, h), SAMP, skia.Paint(AntiAlias=True)); c.restore()
    k = skia.Path(); k.moveTo(-330, -110); k.cubicTo(-310, 20, -230, 92, -120, 98); k.lineTo(120, 98); k.cubicTo(230, 92, 310, 20, 330, -110); k.quadTo(0, -52, -330, -110); k.close(); c.drawPath(k, P('#0A0304', .6, 0, 18)); c.save(); c.clipPath(k, True); c.drawRect(skia.Rect.MakeLTRB(-340, -120, 340, 110), P(INK, 1, shader=lin((-330, 0), (330, 0), ['#D99A4E', '#A5652F', '#4A2210'])))
    for j in range(9):
        for m in range(26): X = -338 + m * 27 + (13 if j % 2 else 0); Y = -118 + j * 26 + 26 * (1 - (X / 330) ** 2); c.drawRoundRect(skia.Rect.MakeXYWH(X, Y, 23, 17), 7, 7, P('#F4C27A', .30 if (j + m) % 2 else .10)); c.drawRoundRect(skia.Rect.MakeXYWH(X, Y, 23, 17), 7, 7, P('#2A0F08', .55, 2.4))
    c.drawRect(skia.Rect.MakeLTRB(-340, -10, 340, 110), P(INK, 1, shader=lin((0, -10), (0, 100), [(INK, 0), (INK, .72)]))); c.restore(); b = skia.Path(); b.moveTo(-334, -112); b.quadTo(0, -52, 334, -112); c.drawPath(b, P('#5A2A12', 1, 22)); c.drawPath(b, P('#F0B878', .8, 8)); c.restore()
def juncos(c, t, y, n=26, x0=0, x1=W, h=420, cor='#0A0610', sd=2, a=1.):
    for i, q in enumerate(np.random.default_rng(sd).random((n, 3))):
        x = x0 + (x1 - x0) * q[0]; g = h * (.6 + .5 * q[1]); v = (18 + 20 * q[2]) * math.sin(t * .9 + i); p = skia.Path(); p.moveTo(x, y); p.quadTo(x + v * .3, y - g * .6, x + v + 30 * (q[2] - .5), y - g); c.drawPath(p, P(cor, a, 5 + 6 * q[1])); c.save(); c.translate(x + v + 30 * (q[2] - .5), y - g); c.rotate(v * .5); c.drawOval(skia.Rect.MakeXYWH(-7, -60, 14, 66), P(cor, a)); c.restore()
def mao_(c, x, y, h, a=1., rot=0., n='x_garra', esp=False): est(c, n, x, y, h, a, rot, 0, esp=esp)
def guarda(c, t, n, t0, y=1008): c.drawRect(skia.Rect.MakeXYWH(0, y - 150, W, 260), P(INK, 1, shader=lin((0, y - 150), (0, y - 40), [(INK, 0), (INK, .85)]))); fio4(c, t, n, t0, y=y)
def sino_(c, x, y, s, rot, cor):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); p = skia.Path(); p.moveTo(-34, 26); p.cubicTo(-22, 12, -26, -8, -24, -18); p.cubicTo(-20, -44, 20, -44, 24, -18); p.cubicTo(26, -8, 22, 12, 34, 26); p.close(); c.drawPath(p, P(cor)); c.drawCircle(0, -42, 7, P(cor)); c.drawArc(skia.Rect.MakeXYWH(-12, 20, 24, 24), 0, 180, True, P(cor)); c.restore()
def botao(c, x, y, w, t, t0, clica):
    q = back(pr(t, t0, .42)); ap = math.sin(math.pi * pr(t, clica - .06, .24)); s = L('SUBSCRIBE', 'INSCREVA-SE')
    if q <= 0: return
    h = w * .258; c.save(); c.translate(x, y); o = pr(t, clica, .6); o > 0 and c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 - 70 * o, -h / 2 - 70 * o, w + 140 * o, h + 140 * o), h / 2 + 70 * o, h / 2 + 70 * o, P(FOIL, .8 * (1 - o), 9)); e = q * (1 - .07 * ap); c.scale(e, e); r = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h); c.drawRoundRect(r.makeOffset(0, 22), h / 2, h / 2, P(INK, .6, 0, 26)); c.drawRoundRect(r, h / 2, h / 2, P('#E1261C', 1, shader=lin((0, -h / 2), (0, h / 2), ['#F2422F', '#C4160F'])))
    z = fit(s, h * .53, 900, -.01, w * .69); text(c, s, -w * .403, z * .36, z, 900, IVORY, tr=-.01, mode='none'); sino_(c, w * .392, 8, w / 690, 20 * math.sin((t - clica) * 26) * (1 - pr(t, clica, 1.1)) if t > clica else 0, IVORY); c.restore()
def lista(c, t, itens, x, y, dy, size, w=700, cor=IVORY, maxw=1200):
    for j, (s, t0) in enumerate(itens): pal(c, s, x, y + j * dy, size, maxw, t, t0, color=cor)
def camada(c, a): c.saveLayerAlpha(None, int(255 * cl(a)))
def entre(t, a, b): return a <= t < b
def hd(c, t, i, n, x, y, size, t0, **k):   # n-ésima palavra hebraica da cena
    return heb(c, RT.HEB[i][n][0], x, y, size, k.pop('w', 700), p=pr(t, t0, k.pop('dur', 1.)), **k)
def fio(c, t, acesas, nova, t0, y=1008):
    """as quatro palavras no rodapé: acesas = índices já conquistados; nova = a que acende agora (0 HIDE, 1 MOUTH, 2 CROSS, 3 KNOW)"""
    f = pr(t, t0 - .6, .5)
    if f <= 0: return
    c.drawRect(skia.Rect.MakeXYWH(0, y - 170, W, 280), P(INK, 1, shader=lin((0, y - 170), (0, y - 50), [(INK, 0), (INK, .88 * f)]))); q = expo(f); x, passo = 960, 400; c.drawLine(x - passo * 1.5 * q, y - 62, x + passo * 1.5 * q, y - 62, P(GOLD, .55, 2.5))
    for j, (h, en, pt) in enumerate(GUIA):
        X = x + (1.5 - j) * passo; on = cub(pr(t, t0, .4)) if j == nova else 1. if j in acesas else 0.; e = cl(back(pr(t, t0, .5))) if j == nova else 1; s = L(en, pt); a_, b_ = larg(h, 54, 700), measure(s, 27, 700, .1); T0 = X - (a_ + b_ + 20) / 2
        c.drawCircle(X, y - 62, 9 + 5 * on, P(mix_cor('#6B3A1E', GOLD, on), q))
        if on: glow(c, X, y - 62, 90 + 160 * (1 - pr(t, t0, .8)) * (j == nova), '#FFB347', .5 * on); heb(c, h, T0 + b_ + 20 + a_ / 2, y + 6, 54 * mix(1.6, 1, e), 700, a=on, foil=True); text(c, s, T0, y, 27, 700, IVORY, 'l', .1, a=.9 * on)
def indigo(c, t): fundo(c, 'indigo', t, 1.13); shade(c, 'l', .75, '#070A26', .75); shade(c, 't', .6, '#070A26', .6)
def marca(c, s, x, y, z, q, cor, tinta, ap=.3):   # palavra com tarja do tamanho dela
    w = measure(s, z, 700, 0, 'G'); q > 0 and c.drawRect(skia.Rect.MakeXYWH(x - 14, y - z * .86, (w + 28) * expo(q), z * 1.14), P(cor)); text(c, s, x, y, z, 700, tinta if q > .4 else '#2A0A08', fam='G', a=ap + (1 - ap) * q)
