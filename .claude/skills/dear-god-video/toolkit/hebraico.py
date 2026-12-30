"""HEBRAICO: escreve, acende e desmonta palavras hebraicas com as vogais no lugar certo (HarfBuzz + Frank Ruhl Libre, em font/HE.ttf).
Letra 0 = a primeira da palavra, a da DIREITA. Vogal e ponto andam junto com a letra deles.
heb(...)      desenha a palavra; cores/alfas/vaos por letra; p = 0-1 a palavra se escreve, contorno e depois tinta. Devolve a caixa [x0, x1] de cada letra.
desmonta(...) abre a palavra em pedaços e põe o significado embaixo de cada um.
hverso(...)   versículo inteiro, da direita para a esquerda, cada palavra acende no seu tempo.
fio4(...)     as palavras-guia do vídeo no rodapé, acesas até onde a história já chegou."""
import uharfbuzz as hb
from pecas import *
HEF = FONT + 'HE.ttf'; TINTA = '#2A0F08'
@functools.lru_cache(None)
def _hb(w): f = hb.Font(hb.Face(hb.Blob.from_file_path(HEF))); f.set_variations({'wght': float(w)}); return f
@functools.lru_cache(None)
def molda(s, w):
    b = hb.Buffer(); b.add_str(s); b.direction, b.script, b.language = 'rtl', 'Hebr', 'he'; hb.shape(_hb(w), b); f = skia.Font(face('HE', w), 1000); lt, n = [], -1
    for ch in s: n += '\u05d0' <= ch <= '\u05ea'; lt.append(max(n, 0))
    X, cx, tr = 0, {}, {}
    for i, q in zip(b.glyph_infos, b.glyph_positions):
        l = lt[i.cluster]; g = f.getPath(i.codepoint)
        if s[i.cluster] != ' ' and g is not None:
            tr.setdefault(l, skia.Path()).addPath(g, X + q.x_offset, -q.y_offset)
            if q.x_advance and s[i.cluster] != '־': z = cx.get(l, (9e9, 0)); cx[l] = (min(z[0], X), max(z[1], X + q.x_advance))
        X += q.x_advance
    return [tr[l] for l in range(n + 1)], X, [cx[l] for l in range(n + 1)]
def larg(s, size, w=600): return molda(s, w)[1] * size / 1000
def heb(c, s, x, y, size, w=600, cor=TINTA, a=1., al='c', sh=0., foil=False, p=1., cores=None, alfas=None, vaos=None, brilho=0., so=None):
    tr, tot, cx = molda(s, int(round(w / 20) * 20)); k = size / 1000; n = len(tr); v = vaos or {}; V = sum(v.values()) * size; x0 = x - tot * k * {'c': .5, 'r': 1, 'l': 0}[al] + (V / 2 if al == 'c' else V if al == 'l' else 0); o, g = [], 0
    for l in range(n):
        g += v.get(l, 0) * size; X = x0 - g; o.append((X + cx[l][0] * k, X + cx[l][1] * k)); q = 1 if p >= 1 else cl((p * (n + 1.5) - l) / 2.5); al_ = a * (alfas or {}).get(l, 1)
        if q <= 0 or al_ <= 0 or (so is not None and l not in so): continue
        h = (cores or {}).get(l, cor); ouro = foil and l not in (cores or {}); c.save(); c.translate(X, y); c.scale(k, k); t_ = cub(cl((q - .45) / .55))
        if sh:
            for dx, dy, bl, z in ((0, .10, .16, .5), (.008, .03, .035, .6)): c.save(); c.translate(dx * 1000, dy * 1000); c.drawPath(tr[l], P(INK, al_ * sh * z * t_, 0, bl * 1000 * k if bl * 1000 * k > 1 else 1)); c.restore()
        if brilho: c.drawPath(tr[l], P(h if not ouro else GOLD, .75 * brilho * al_ * t_, 0, 46 * k + 6))
        if q < 1: b = P(GOLD if foil else h, al_ * (1 - .6 * t_), 9); b.setPathEffect(skia.TrimPathEffect.Make(0, min(.998, max(.002, q / .7)))); c.drawPath(tr[l], b)
        pt = P(h, al_ * t_)
        if ouro: pt.setShader(lin((0, -760), (0, 120), ['#FFF3CB', '#F7C04B', '#D98A1C', '#FFDF8A'], [0, .42, .72, 1])); pt.setAlphaf(cl(al_ * t_))
        c.drawPath(tr[l], pt); c.restore()
    return o
def rotulo(c, x0, x1, y, s, t, t0, size=58, cor=IVORY, linha=GOLD, w=800, sai=None, sub=None):
    """traço embaixo de um pedaço da palavra + o que ele quer dizer"""
    q = expo(pr(t, t0, .45)); o = 1 - (cub(pr(t, sai, .3)) if sai else 0)
    if q <= 0 or o <= 0: return
    m = (x0 + x1) / 2; z = (x1 - x0) / 2 - 8; c.drawLine(m - z * q, y, m + z * q, y, P(linha, o, 5)); c.drawLine(m, y, m, y + 26 * q, P(linha, o, 5)); text(c, s, m, y + 34 + size, size, w, cor, 'c', .02, a=o, sh=.6, p=pr(t, t0 + .06, .45)); sub and text(c, sub, m, y + 34 + size * 1.9, size * .62, 460, cor, 'c', 0, a=.85 * o, fam='G', p=pr(t, t0 + .2, .45))
def desmonta(c, t, s, x, y, size, partes, t0, vao=.16, yl=None, w=640, rot=58, **k):
    """partes = [(quantas letras, 'en', 'pt', quando acende, cor)], da direita para a esquerda"""
    v, cores, n, q = {}, {}, 0, cub(pr(t, t0, .7)); lim = []
    for j, z in enumerate(partes): lim.append((n, n + z[0])); v.update({n: vao * q} if j else {}); n += z[0]
    for (a, b), z in zip(lim, partes):
        if t >= z[3]: cores.update({l: z[4] for l in range(a, b)})
    o = heb(c, s, x, y, size, w, vaos=v, cores=cores, **k)
    for (a, b), z in zip(lim, partes): rotulo(c, o[b - 1][0], o[a][1], yl or y + size * .34, L(z[1], z[2]), t, z[3], rot, linha=z[4])
    return o
def hverso(c, t, s, T, xr, y, size, maxw, lh=1.42, cor=TINTA, quente=(), w=560, corq=VERM, apag=.2, junto=()):
    """T = quando cada palavra acende; quente = índices que ficam em cor; devolve a última linha"""
    X, esp = xr, size * .27
    for j, (z, u) in enumerate(zip(s.split(), T)):
        m = larg(z, size, w); on = cub(pr(t, u - .05, .28)); at = on * (1 - pr(t, u + .35, .5))
        if X < xr and X - m < xr - maxw: X = xr; y += size * lh
        heb(c, z, X, y - size * .03 * at, size, w, mix_cor(cor, corq, on if j in quente else .55 * at), apag + (1 - apag) * on, 'r', brilho=.35 * at); X -= m + esp
    return y
GUIA = [('צפן', 'HIDE', 'ESCONDER'), ('פה', 'MOUTH', 'BOCA'), ('עבר', 'CROSS', 'ATRAVESSAR'), ('ידע', 'KNOW', 'CONHECER')]
def fio4(c, t, n, t0, y=1000, x=960, passo=330, novo=True):
    """n = quantas já apareceram; a última acende em t0"""
    q = expo(pr(t, t0 - .5, .6)); c.drawLine(x - passo * 1.5 * q, y - 62, x + passo * 1.5 * q, y - 62, P(GOLD, .55, 2.5))
    for j, (h, en, pt) in enumerate(GUIA):
        X = x + (1.5 - j) * passo * 1.; on = 1. if j < n - novo else cub(pr(t, t0, .4)) if j < n else 0.; e = back(pr(t, t0, .5)) if novo and j == n - 1 else 1
        c.drawCircle(X, y - 62, 9 + 5 * on, P(mix_cor('#6B3A1E', GOLD, on), q)); on and glow(c, X, y - 62, 90, '#FFB347', .45 * on); on and heb(c, h, X - 8 - measure(L(en, pt), 26, 700, .1) / 2, y + 4, 52 * mix(1.5, 1, cl(e)), 700, a=on, foil=True); on and text(c, L(en, pt), X + larg(h, 52, 700) / 2 + 8, y, 26, 700, IVORY, 'c', .1, a=.9 * on)
