"""Motor de motion: tipografia com peso variável, sombra em camadas, arcos, halo, pontos, textura."""
import json, math, os, glob, functools
import numpy as np
import skia

S = '/tmp/claude-0/s/512832457736/scratchpad/'
W, H, FPS = (1080, 1920, 24) if os.environ.get('VIDEO_VERT') else (1920, 1080, 24)
INK, NIGHT, LAPIS, BLUE = '#0C0506', '#0E1338', '#1B2A8C', '#4F74E8'
OX, VERM, GOLD, FOIL, IVORY = '#4A0C16', '#EE4420', '#F5B53C', '#FFE6A3', '#FBF1DC'
LANG = os.environ.get('VIDEO_LANG', 'en')
def L(en, pt): return en if LANG == 'en' else pt

# ── tempo
def cl(x, a=0., b=1.): return max(a, min(b, x))
def pr(t, a, d): return cl((t - a) / d) if d > 0 else float(t >= a)
def expo(x): return 1 if x >= 1 else 1 - 2 ** (-10 * x)
def cub(x): return 4 * x ** 3 if x < .5 else 1 - (-2 * x + 2) ** 3 / 2
def back(x): s = 1.5; return 1 + (s + 1) * (x - 1) ** 3 + s * (x - 1) ** 2
def mix(a, b, p): return a + (b - a) * p

# ── cor / tinta
def col(h, a=1.):
    return skia.Color(int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), int(255 * cl(a)))
def P(h=IVORY, a=1., stroke=0, blur=0, shader=None, blend=None):
    p = skia.Paint(AntiAlias=True, Color=col(h, a))
    if stroke: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(stroke); p.setStrokeCap(skia.Paint.kRound_Cap)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if shader: p.setShader(shader)
    if blend: p.setBlendMode(blend)
    return p
def lin(p0, p1, cs, pos=None): return skia.GradientShader.MakeLinear([skia.Point(*p0), skia.Point(*p1)], [col(*c) if isinstance(c, tuple) else col(c) for c in cs], pos)
def rad(c, r, cs, pos=None): return skia.GradientShader.MakeRadial(skia.Point(*c), r, [col(*x) if isinstance(x, tuple) else col(x) for x in cs], pos)

# ── fonte: usa Gotham se os arquivos estiverem em font/Gotham*.otf|ttf; senão Montserrat variável
GOTHAM = sorted(glob.glob(S + 'font/Gotham*.[ot]tf'))
@functools.lru_cache(None)
def face(fam, w):
    if fam == 'M' and GOTHAM:
        alvo = min((('Thin', 100), ('XLight', 200), ('Light', 300), ('Book', 400), ('Medium', 500), ('Bold', 700), ('Black', 800), ('Ultra', 900)), key=lambda x: abs(x[1] - w))[0]
        f = [g for g in GOTHAM if alvo.lower() in g.lower() and 'ital' not in g.lower()]
        if f: return skia.Typeface.MakeFromFile(f[0])
    base = skia.Typeface.MakeFromFile(S + f'font/{fam}.ttf')
    if fam == 'GR': return base
    args = skia.FontArguments(); VP = skia.FontArguments.VariationPosition; co = VP.Coordinates([VP.Coordinate(int.from_bytes(b'wght', 'big'), float(w))])
    args.setVariationDesignPosition(VP(co)); return base.makeClone(args)
def font(size, w=700, fam='M'):
    f = skia.Font(face(fam, int(round(w / 20) * 20)), size); f.setSubpixel(True); f.setEdging(skia.Font.Edging.kAntiAlias); return f
def measure(s, size, w=700, tr=0., fam='M'):
    f = font(size, w, fam); return f.measureText(s) + tr * size * max(0, len(s) - 1)
def fit(s, size, w, tr, maxw, fam='M'):
    m = measure(s, size, w, tr, fam); return size * min(1, maxw / m)
def glyphs(s, x, size, w, tr, al, fam):
    f = font(size, w, fam); ad = f.getWidths(f.textToGlyphs(s)); tot = sum(ad) + tr * size * max(0, len(s) - 1)
    x0 = x - (tot / 2 if al == 'c' else tot if al == 'r' else 0); xs = []
    for a in ad: xs.append(x0); x0 += a + tr * size
    return f, xs, tot

def text(c, s, x, y, size, w=700, color=IVORY, al='l', tr=None, a=1., sh=0., shc=INK, foil=False, fam='M', stroke=0, p=1., mode='rise', stag=.035, blur=0):
    """p = progresso da entrada (0-1). mode: rise (letra sobe atrás de máscara), fade, none. sh = força da sombra em camadas."""
    if a <= 0 or p <= 0 or not s: return 0
    if tr is None: tr = -.03 if size > 90 and w >= 600 else -.01 if size > 60 else 0
    f, xs, tot = glyphs(s, x, size, w, tr, al, fam)
    c.save()
    if mode == 'rise' and p < 1: c.clipRect(skia.Rect.MakeLTRB(xs[0] - size * .3, y - size * 1.12, xs[0] + tot + size * .4, y + size * .30), skia.ClipOp.kIntersect, True)
    n = len(s); span = min(.55, stag * n); pos = []; al_ = []
    for i in range(n):
        q = expo(cl((p - span * i / max(1, n)) / (1 - span))) if p < 1 else 1
        pos.append(skia.Point(xs[i], y + (1 - q) * size * 1.15 if mode == 'rise' else y)); al_.append(q if mode == 'fade' else 1)
    if mode == 'fade' and p < 1:
        for i, ch in enumerate(s):
            if al_[i] > .01 and ch != ' ': c.drawString(ch, pos[i].x(), y, f, P(color, a * al_[i], stroke))
        c.restore(); return tot
    b = skia.TextBlob.MakeFromPosText(s, pos, f)
    if b is None: c.restore(); return tot
    if sh > 0:  # ambiente larga + projeção média + contato curta
        for dx, dy, bl, k in ((0, .16, .22, .55), (.012, .05, .05, .55), (.004, .014, .008, .75)):
            c.drawTextBlob(b, dx * size, dy * size, P(shc, a * sh * k, 0, max(.6, bl * size)))
    pt = P(color, a, stroke, blur)
    if foil: pt.setShader(lin((0, y - size * .78), (0, y + size * .05), ['#FFF3CB', '#F7C04B', '#D98A1C', '#FFDf8A'], [0, .42, .66, 1])); pt.setAlphaf(a)
    c.drawTextBlob(b, 0, 0, pt); c.restore(); return tot

def para(s, size, w, maxw, fam='M', tr=0.):
    o, l = [], ''
    for x in s.split():
        if l and measure(l + ' ' + x, size, w, tr, fam) > maxw: o.append(l); l = x
        else: l = (l + ' ' + x).strip()
    return o + [l]

# ── imagem
@functools.lru_cache(40)
def img(n): return skia.Image.open(S + f'cache/{n}.png')
@functools.lru_cache(4)
def quadro(n, k): return skia.Image.open(S + f'cache/{n}/{k:04d}.jpg')
SAMP = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)
def cover(c, i, r, z=1., fx=.5, fy=.5, a=1., dx=0, dy=0, blend=None, clip=True):
    x0, y0, x1, y1 = r; rw, rh = x1 - x0, y1 - y0; s = max(rw / i.width(), rh / i.height()) * z; w, h = i.width() * s, i.height() * s
    X, Y = x0 - (w - rw) * fx + dx, y0 - (h - rh) * fy + dy; c.save()
    if clip: c.clipRect(skia.Rect.MakeLTRB(*r))
    p = skia.Paint(AntiAlias=True); p.setAlphaf(cl(a)); blend and p.setBlendMode(blend)
    c.drawImageRect(i, skia.Rect.MakeXYWH(X, Y, w, h), SAMP, p); c.restore()
def video(c, n, t, r=(0, 0, W, H), z=1., **k):
    m = len(os.listdir(S + f'cache/{n}')); q = int(t * FPS) % (2 * m - 2); q = q if q < m else 2 * m - 2 - q; cover(c, quadro(n, q), r, z, **k)

# ── elementos gráficos
def fill(c, h, a=1.): c.drawRect(skia.Rect.MakeWH(W, H), P(h, a))
def glow(c, x, y, r, h, a): c.drawCircle(x, y, r, P(h, 1, shader=rad((x, y), r, [(h, a), (h, a * .35), (h, 0)], [0, .45, 1]), blend=skia.BlendMode.kScreen))
def shade(c, side='b', a=.9, h=INK, k=.6):
    g = {'b': ((0, H), (0, H * (1 - k))), 't': ((0, 0), (0, H * k)), 'l': ((0, 0), (W * k, 0)), 'r': ((W, 0), (W * (1 - k), 0))}[side]
    c.drawRect(skia.Rect.MakeWH(W, H), P(h, 1, shader=lin(*g, [(h, a), (h, 0)])))
def arch(x, y, w, h):  # arco: x centro, y base
    p = skia.Path(); r = w / 2; top = y - h + r * 1.15
    p.moveTo(x - r, y); p.lineTo(x - r, top); p.cubicTo(x - r, top - r * .75, x - r * .35, top - r * 1.05, x, top - r * 1.15); p.cubicTo(x + r * .35, top - r * 1.05, x + r, top - r * .75, x + r, top); p.lineTo(x + r, y); p.close(); return p
def trim(path, p):  # desenha só uma parte do traço
    if p >= 1: return path
    m = skia.PathMeasure(path, False); o = skia.Path(); m.getSegment(0, m.getLength() * cl(p), o, True); return o
def halo(c, x, y, r, t, h=GOLD, a=1., n=72, p=1.):
    c.drawArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), -90, 360 * p, False, P(h, a, 2))
    for i in range(int(n * p)):
        an = i / n * math.tau + t * .05; l = r * (.075 if i % 6 == 0 else .03); q = r * 1.045
        c.drawLine(x + math.cos(an) * q, y + math.sin(an) * q, x + math.cos(an) * (q + l), y + math.sin(an) * (q + l), P(h, a, 3 if i % 6 == 0 else 1.6))
def star(c, x, y, r, h=GOLD, a=1., rot=0.):
    p = skia.Path()
    for i in range(16):
        an = i / 16 * math.tau + rot; q = r * (1 if i % 4 == 0 else .52 if i % 4 == 2 else .2); (p.lineTo if i else p.moveTo)(x + math.cos(an) * q, y + math.sin(an) * q)
    p.close(); c.drawPath(p, P(h, a))
def rays(c, x, y, r0, r1, n, t, h=GOLD, a=.5):
    for i in range(n):
        an = i / n * math.tau + t * .02; k = .7 + .3 * math.sin(i * 7.3 + t * 1.2); c.drawLine(x + math.cos(an) * r0, y + math.sin(an) * r0, x + math.cos(an) * r1 * k, y + math.sin(an) * r1 * k, P(h, a * k, 1.6))
def rule(c, x0, x1, y, p, h=GOLD, w=3, a=1.):
    if p > 0: c.drawLine(x0, y, mix(x0, x1, expo(p)), y, P(h, a, w))
def moldura(c, t, h=GOLD, a=.55, m=46):  # cantoneiras finas
    p = expo(pr(t, .1, .9)); k = 70 * p
    for sx, sy, x, y in ((1, 1, m, m), (-1, 1, W - m, m), (1, -1, m, H - m), (-1, -1, W - m, H - m)):
        c.drawLine(x, y, x + sx * k, y, P(h, a, 2.5)); c.drawLine(x, y, x, y + sy * k, P(h, a, 2.5))
def selo(c, tipo, x, y, p=1., al='l', s=1.):
    if p <= 0: return
    bib = tipo == 'B'; tx = L('BIBLE', 'BÍBLIA') if bib else L('ENOCH', 'ENOQUE'); bg, fg = (GOLD, INK) if bib else (VERM, IVORY)
    sz = 25 * s; w = measure(tx, sz, 800, .14) + 84 * s; h = 52 * s; x0 = x if al == 'l' else x - w / 2; q = expo(p); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y, w * q, h), h / 2, h / 2)
    c.save(); c.translate(0, 5 * s); c.drawRRect(r, P(INK, .5, 0, 12 * s)); c.restore(); c.drawRRect(r, P(bg)); c.save(); c.clipRRect(r, True)
    star(c, x0 + 31 * s, y + h / 2, 13 * s, fg) if bib else c.drawCircle(x0 + 31 * s, y + h / 2, 8.5 * s, P(fg, 1, 4 * s)); text(c, tx, x0 + 54 * s, y + h * .5 + sz * .36, sz, 800, fg, tr=.14); c.restore()

@functools.lru_cache(None)
def gray(n):
    a = np.asarray(__import__('PIL.Image', fromlist=['x']).open(S + f'cache/{n}.png').convert('L')); return skia.Image.fromarray(np.dstack([a, a, a, np.full_like(a, 255)]).copy(), colorType=skia.kRGBA_8888_ColorType)
def textura(c, n, a, blend):
    p = skia.Paint(); p.setAlphaf(a); p.setBlendMode(blend); c.save(); H > W and (c.translate(W, 0), c.rotate(90)); c.drawImage(gray(n), 0, 0, SAMP, p); c.restore()
def acabamento(c, t, k):
    textura(c, 'fibra', .30, skia.BlendMode.kSoftLight); textura(c, f'grao{(k // 2) % 6}', .55, skia.BlendMode.kOverlay)
    x = W * (.5 + .55 * math.sin(t * .21)); c.drawRect(skia.Rect.MakeWH(W, H), P(VERM, 1, shader=rad((x, -120), 900, [('#FF7A30', .10), ('#FF7A30', 0)]), blend=skia.BlendMode.kScreen))
    c.drawRect(skia.Rect.MakeWH(W, H), P(INK, 1, shader=rad((W / 2, H / 2), 1220, [(INK, 0), (INK, 0), (INK, .55)], [0, .58, 1])))

# ── linha do tempo da voz
VOZ = {int(k): v for k, v in json.load(open(S + f'voz/{LANG}/words.json')).items()}
def cue(i, en, pt, n=0):
    alvo = L(en, pt).lower(); ac = [w[0] for w in VOZ[i]['words'] for z in [w[2].lower().strip('".,¿?:;-')] if (z == alvo if len(alvo) <= 3 else z.startswith(alvo))]
    assert len(ac) > n, (LANG, i, alvo, [w[2] for w in VOZ[i]['words']]); return ac[n]

# ══ segunda camada (referências do Gustavo) ══
def fundo(c, n, t, z=1.06, dx=1., dy=.4):  # textura com deriva lenta
    i = img('f_' + n); k = math.sin(t * .16); cover(c, i, (0, 0, W, H), z + .012 * t, .5 + .3 * k * dx, .5 + .3 * math.cos(t * .13) * dy)
def est(c, n, x, y, h, a=1., rot=0., sombra=.75, escuro=0., esp=False, corte=1.):
    """estátua: x centro, y base. escuro 0-1 = apagada (silhueta)"""
    i = img(n); s = h / i.height(); w = i.width() * s; c.save(); c.translate(x, y); c.rotate(rot); esp and c.scale(-1, 1)
    r = skia.Rect.MakeXYWH(-w / 2, -h, w, h); src = skia.Rect.MakeWH(i.width(), i.height() * corte); r = skia.Rect.MakeXYWH(-w / 2, -h, w, h * corte)
    if sombra: # sombra projetada barata: versão reduzida e desfocada em cache
        o = sombra_de(n); g = 60 / 300 * w; c.drawImageRect(o, skia.Rect.MakeXYWH(-w / 2 - g + 34, -h - g + 26, w + 2 * g, h * 1.0 + 2 * g), SAMP, _pa(a * sombra))
    p = _pa(a)
    if escuro: k = 1 - escuro; p.setColorFilter(skia.ColorFilters.Matrix([k, 0, 0, 0, .03 * escuro, 0, k, 0, 0, .012 * escuro, 0, 0, k, 0, .012 * escuro, 0, 0, 0, 1, 0]))
    c.drawImageRect(i, src, r, SAMP, p); c.restore()
def _pa(a): p = skia.Paint(AntiAlias=True); p.setAlphaf(cl(a)); return p
@functools.lru_cache(None)
def sombra_de(n):
    from PIL import Image as I, ImageFilter as F
    a = I.open(S + f'cache/{n}.png').split()[3]; h = int(300 * a.height / a.width); a = a.resize((300, h)); o = I.new('L', (420, h + 120), 0); o.paste(a, (60, 60)); o = np.asarray(o.filter(F.GaussianBlur(17)))
    b = np.zeros(o.shape + (4,), np.uint8); b[..., 3] = o; return skia.Image.fromarray(b.copy(), colorType=skia.kRGBA_8888_ColorType)

def fala(c, t, linhas, x, y, size, al='l', color=IVORY, key=GOLD, lh=1.08, sh=.8, up=True, some=None, shc='#140406', base=.62, tr=None):
    """TIPOGRAFIA CINÉTICA. linhas=[[(palavra, tempo, chave?)...]...]. Cada palavra nasce fina, cresce e engrossa ao ser dita,
    depois encolhe e afina; a palavra-chave fica grande. A linha se rearranja o tempo todo."""
    seq = [w for l in linhas for w in l]; prox = {id(w): (seq[i + 1][1] if i + 1 < len(seq) else w[1] + .5) for i, w in enumerate(seq)}
    out = pr(t, some, .28) if some is not None else 0
    if out >= 1: return
    Y = y
    for l in linhas:
        it = []; m = base
        for w in l:
            k = len(w) > 2 and w[2]; q = pr(t, w[1] - .07, .26)
            if q <= 0: continue
            e = back(q) * (1 - cub(pr(t, max(prox[id(w)], w[1] + .22), .45))); st = 1.12 if k else base
            sc = (mix(st, 1.32 if k else 1., e) if q >= 1 else mix(.25, 1.32 if k else 1., back(q))); wt = mix(860 if k else 380, 900 if k else 760, cl(e)); tx = w[0].upper() if up else w[0]
            z = size * sc * (1 - .25 * cub(out)); T = (-.03 if tr is None else tr); f = font(z, wt); it.append((tx, z, wt, T, measure(tx, z, wt, T), k, cl(q * 2) * (1 - out) * (1 if k else mix(.86, 1, cl(e))))); m = max(m, sc)
        if not it: continue
        Y += size * m * lh * .98; esp = size * .20; tot = sum(i[4] for i in it) + esp * (len(it) - 1); X = x - (tot / 2 if al == 'c' else tot if al == 'r' else 0)
        for tx, z, wt, T, w_, k, a in it:
            text(c, tx, X, Y, z, wt, k if isinstance(k, str) else key if k else color, tr=T, a=a, sh=sh, shc=shc); X += w_ + esp
def F(i, *linhas):
    """monta linhas com tempos: F(2,[('Two hundred','200','200')...]) (texto, en_cue, pt_cue, ocorrência, chave)"""
    return [[(w[0], TI[i] + cue(i, w[1], w[2], w[3] if len(w) > 3 else 0), w[4] if len(w) > 4 else None) for w in l] for l in linhas]
def auto(i, a=0, b=99, chaves=(), cortes=()):
    """palavras reais da narração, do índice a ao b; cortes = índices onde a linha quebra"""
    o = [[]]
    for j, w in enumerate(VOZ[i]['words'][a:b], a):
        if j in cortes: o.append([])
        tx = CORR.get((LANG, i, j), w[2]); o[-1].append((tx, w[0], (KEYC.get(j) if isinstance(KEYC, dict) and 0 else True) if j in chaves else None))
    return o
CORR = {}; KEYC = None
def meta(c, t, a, b=None, h=IVORY, d=.3):  # textos miúdos serifados nos cantos (como na referência)
    q = expo(pr(t, d, .8)); 
    for k, s in enumerate(a): text(c, s, 74, 96 + k * 34, 27, 500, h, a=.78 * q, fam='G')
    for k, s in enumerate(b or []): text(c, s, W - 74, 96 + k * 34, 27, 500, h, al='r', a=.78 * q, fam='G')
def grade(c, x, y, n, m, g, p, h=IVORY, r=3.4, a=.9):  # grade de pontos
    for i in range(n):
        for j in range(m):
            q = cl(p * (n + m) - i - j); q and c.drawCircle(x + i * g, y + j * g, r * back(cl(q)), P(h, a))
def arcos(c, x, y, r, t, h=IVORY, a=.5, w=2.2, p=1.):  # linhas finas geométricas
    c.save(); c.translate(x, y); c.rotate(-90 + 12 * math.sin(t * .2)); c.drawArc(skia.Rect.MakeLTRB(-r, -r, r, r), 0, 180 * p, False, P(h, a, w)); c.drawLine(0, -r * 0, 0, 0, P(h, 0)); c.restore()
    c.drawLine(x, y - r * p, x, y + r * p, P(h, a, w))
@functools.lru_cache(None)
def torn(w, h, seed, j=9):
    r = np.random.default_rng(seed); p = skia.Path(); pts = []
    for (x0, y0, x1, y1) in ((0, 0, w, 0), (w, 0, w, h), (w, h, 0, h), (0, h, 0, 0)):
        n = max(8, int(math.hypot(x1 - x0, y1 - y0) / 13)); k = 0
        for i in range(n): k = k * .72 + r.normal(0, j * .6); u = i / n; nx, ny = (y1 - y0) / math.hypot(x1 - x0, y1 - y0), -(x1 - x0) / math.hypot(x1 - x0, y1 - y0); pts.append((x0 + (x1 - x0) * u + nx * k, y0 + (y1 - y0) * u + ny * k))
    p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]; p.close(); return p
def papel(c, n, x, y, w, h, rot=0., p=1., seed=1, z=1., fx=.5, fy=.5, a=1.):  # colagem de papel rasgado; x,y = centro
    if p <= 0: return
    q = back(p); c.save(); c.translate(x, y + (1 - q) * 160); c.rotate(rot + (1 - q) * 9); s = mix(.82, 1, q); c.scale(s, s); c.translate(-w / 2, -h / 2)
    b, i = torn(w, h, seed, 7), torn(w - 16, h - 16, seed + 50, 5); c.save(); c.translate(16, 26); c.drawPath(b, P('#0A0304', .62 * cl(p * 2), 0, 22)); c.restore(); c.drawPath(b, P('#F4E9D2', cl(p * 3)))
    c.translate(8, 8); c.clipPath(i, True); cover(c, img(n), (0, 0, w - 16, h - 16), z, fx, fy, a * cl(p * 3)); c.restore()
def risco(c, x, y, rx, ry, p, seed=1, h=VERM, w=8):  # círculo à mão
    if p <= 0: return
    r = np.random.default_rng(seed); q = skia.Path(); n = 60
    for i in range(n + 9): an = -2.3 + i / n * math.tau; k = 1 + .035 * math.sin(an * 2 + seed) + .0016 * i; X, Y = x + math.cos(an) * rx * k, y + math.sin(an) * ry * k; q.lineTo(X, Y) if i else q.moveTo(X, Y)
    c.drawPath(trim(q, cub(p)), P(h, 1, w)); c.drawPath(trim(q, cub(p)), P('#FFB08A', .35, w * .3))
def grava(c, s, x, y, size, w, p=1., al='c', tr=.02, fam='M', luz=0.):  # texto entalhado na pedra
    s_ = s; text(c, s_, x + 0, y + size * .022, size, w, '#FFF4DA', al, tr, a=.75 * p, mode='none', fam=fam); text(c, s_, x - size * .010, y - size * .016, size, w, '#2B1408', al, tr, a=.9 * p, mode='none', fam=fam)
    f, xs, tot = glyphs(s_, x, size, w, tr, al, fam); b = skia.TextBlob.MakeFromPosText(s_, [skia.Point(q, y) for q in xs], f)
    c.drawTextBlob(b, 0, 0, P('#5A2E16', p, shader=lin((0, y - size * .75), (0, y), ['#3A1A0C', '#8A5228'])))
    if luz: X = mix(xs[0] - 400, xs[0] + tot + 400, luz); c.drawTextBlob(b, 0, 0, P(GOLD, 1, shader=rad((X, y - size * .3), 380, [('#FFB347', .95), ('#FF7A30', .35), ('#FF7A30', 0)], [0, .5, 1])))
def poeira(c, t, n=46, h='#FFC98A', a=.5, seed=4):
    r = np.random.default_rng(seed).random((n, 5))
    for q in r: X = (q[0] * W + t * (14 + 40 * q[2]) * (1 if q[4] > .4 else -1)) % W; Y = (q[1] * H - t * (10 + 34 * q[3])) % H; z = 1 + 3.2 * q[2] ** 3; c.drawCircle(X, Y, z, P(h, a * (.3 + .7 * abs(math.sin(t * (.6 + q[3]) + q[0] * 9))), 0, z * .5))
def feixe(c, x, ang, w, a, h='#FFB766'):
    c.save(); c.translate(x, -140); c.rotate(ang); c.drawRect(skia.Rect.MakeXYWH(-w / 2, 0, w, 1700), P(h, 1, 0, 40, lin((0, 0), (0, 1500), [(h, a), (h, 0)]), skia.BlendMode.kScreen)); c.restore()
