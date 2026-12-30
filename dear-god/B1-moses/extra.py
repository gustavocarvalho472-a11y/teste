"""peças de imagem que o vídeo fabrica a partir das obras: a mão negra, a mão de luz, o corpo em linho e o mapa em relevo. Rode depois de `dg . arte prepara`."""
import numpy as np, sys
from PIL import Image, ImageFilter as F
C = 'cache/'
def abre(n): return Image.open(C + n + '.png').convert('RGBA')
def negra(n, sai, luz=(-1, -.6), cor=((255, 92, 30), (255, 190, 90))):
    """silhueta quase preta com a borda em brasa do lado da luz"""
    im = abre(n); a = np.asarray(im, float); A = a[..., 3] / 255; y = (a[..., :3] @ [.299, .587, .114]) / 255; h = im.height; d = h * .012
    m = Image.fromarray((A * 255).astype(np.uint8)); bl = np.asarray(m.filter(F.GaussianBlur(h * .010)), float) / 255; sh = np.roll(np.roll(bl, int(-luz[0] * d), 1), int(-luz[1] * d), 0)
    rim = np.clip((A - sh) * 2.1, 0, 1) ** 1.2; base = np.stack([14 + 74 * y ** 1.7, 6 + 22 * y ** 1.9, 7 + 12 * y ** 1.9], -1); c0, c1 = map(np.array, cor); q = rim[..., None]; o = base * (1 - q) + (c0 * (1 - q) + c1 * q) * q
    Image.fromarray(np.dstack([np.clip(o, 0, 255), A * 255]).astype(np.uint8)).save(C + sai + '.png', compress_level=1)
def deluz(n, sai):
    """mão feita de luz: dourado claro, sombras quentes"""
    im = abre(n); a = np.asarray(im, float); y = np.clip((a[..., :3] @ [.299, .587, .114]) / 235, 0, 1) ** .62; s = np.array([[150, 74, 20], [236, 150, 50], [255, 222, 140], [255, 250, 232]], float); x = [0, .4, .75, 1]
    Image.fromarray(np.dstack([np.stack([np.interp(y, x, s[:, k]) for k in range(3)], -1), a[..., 3]]).astype(np.uint8)).save(C + sai + '.png', compress_level=1)
def extremos(o): b = o.split()[3].point(lambda v: 255 * (v > 90)).getbbox(); return b[0], b[1], b[2] - b[0]
def linho():
    im = abre('linho'); w, h = im.size; im = im.crop((0, 0, w, int(h * .70))); a = np.asarray(im, float); A = np.clip((a[..., 3] / 255 - .72) / .2, 0, 1); y = (a[..., :3] @ [.299, .587, .114]) / 255; lo, hi = np.percentile(y[A > .8], [2, 98]); y = np.clip((y - lo) / (hi - lo), 0, 1) ** .85
    s = np.array([[22, 9, 8], [112, 62, 36], [222, 178, 122], [255, 244, 220]], float); o = np.dstack([np.stack([np.interp(y, [0, .35, .7, 1], s[:, k]) for k in range(3)], -1), A * 255]).astype(np.uint8); o = Image.fromarray(o); q = o.width / 900 * .9
    from PIL import ImageDraw; m = Image.new('L', o.size, 0); L_ = [(150, 80), (165, 87), (212, 100), (220, 130), (232, 165), (262, 200), (330, 217), (450, 222), (560, 214), (640, 196), (700, 184), (800, 178), (868, 190), (900, 160), (900, 0), (140, 0)]; O = extremos(o); ImageDraw.Draw(m).polygon([(O[0] + x * O[2] / 900, O[1] + y * O[2] / 900) for x, y in L_], fill=255); m = m.filter(F.GaussianBlur(2.5)); A2 = np.minimum(np.asarray(o.split()[3], float), np.asarray(m, float)); o.putalpha(Image.fromarray(A2.astype(np.uint8)))
    o.crop(o.split()[3].point(lambda v: 255 * (v > 90)).getbbox()).save(C + 'x_linho.png', compress_level=1)
# mapa: lon 34.0 a 36.4, lat 30.9 a 33.7
LON, LAT, K = (32.8, 37.6), (30.7, 33.9), 1000; KX = K * .848
COSTA = [(33.1, 30.7), (33.75, 31.05), (34.22, 31.3), (34.45, 31.52), (34.56, 31.7), (34.66, 31.86), (34.76, 32.08), (34.86, 32.38), (34.91, 32.62), (34.95, 32.83), (35.04, 32.845), (35.08, 32.93), (35.11, 33.1), (35.21, 33.29), (35.38, 33.56), (35.48, 33.8), (35.5, 33.9)]
MORTO = [(35.55, 31.77), (35.525, 31.755), (35.50, 31.725), (35.48, 31.67), (35.45, 31.60), (35.425, 31.52), (35.40, 31.45), (35.38, 31.38), (35.365, 31.30), (35.36, 31.20), (35.37, 31.10), (35.395, 31.03), (35.43, 31.02), (35.465, 31.08), (35.47, 31.17), (35.49, 31.22), (35.53, 31.25), (35.525, 31.33), (35.545, 31.42), (35.565, 31.50), (35.58, 31.58), (35.59, 31.66), (35.58, 31.73)]
def fbm(h, w, oit, sem, base=3, g=.55):
    r = np.random.default_rng(sem); z = np.zeros((h, w)); a = 1
    for o in range(oit):
        n = base * 2 ** o; im = Image.fromarray(r.random((n + 2, max(3, int(n * w / h)) + 2)).astype(np.float32)); z += a * np.asarray(im.resize((w, h), Image.BICUBIC)); a *= g
    return (z - z.min()) / (z.max() - z.min())
def mapa():
    h, w = int((LAT[1] - LAT[0]) * K), int((LON[1] - LON[0]) * KX); X, Y = np.meshgrid(np.linspace(*LON, w), np.linspace(LAT[1], LAT[0], h)); costa = np.interp(Y, [p[1] for p in COSTA], [p[0] for p in COSTA]); rift = np.interp(Y, [30.9, 31.4, 31.8, 32.2, 32.8, 33.3, 33.7], [35.40, 35.48, 35.55, 35.56, 35.60, 35.63, 35.75])
    n1, n2 = fbm(h, w, 7, 3, 5), fbm(h, w, 7, 9, 9, .6); cr = 1 - abs(2 * n2 - 1); g = lambda x, m, s: np.exp(-((x - m) / s) ** 2); d = X - costa; serra = np.interp(Y, [30.9, 31.5, 32.2, 32.5, 32.6, 32.75, 33.1, 33.7], [34.95, 35.12, 35.25, 35.25, 35.2, 35.32, 35.42, 35.68]); fE = np.clip((X - rift) / .16, 0, 1)
    alt = .16 * np.clip(d / .35, 0, 1) + .62 * g(X, serra, .17) * (1 - .75 * g(Y, 32.62, .07)) + .82 * fE ** 1.2 * (1 - .22 * np.clip((X - 35.95) / .4, 0, 1)) + .9 * g(X, 35.86, .15) * g(Y, 33.42, .15); alt *= (1 - .97 * g(X, rift, .062)); v_ = 1 - np.abs(2 * fbm(h, w, 5, 33, 7, .5) - 1); alt = alt * (.62 + .5 * n1) - .34 * np.clip((v_ - .80) / .2, 0, 1) * np.clip(alt * 1.6, 0, 1); alt += (cr * .34 + n1 * .26) * np.clip(alt * 1.5, .06, 1); alt[d < 0] = 0
    L_ = alt.copy()
    for _ in range(3): L_ = (L_ + np.roll(L_, 1, 0) + np.roll(L_, -1, 0) + np.roll(L_, 1, 1) + np.roll(L_, -1, 1)) / 5
    dy, dx = np.gradient(L_ * 95); s = np.clip((.62 * dx + .62 * dy + .62) / np.sqrt(1 + dx ** 2 + dy ** 2), 0, 1); s = np.clip(.18 + 1.02 * s, 0, 1)
    cores = np.array([[104, 44, 24], [142, 66, 32], [176, 92, 44], [204, 126, 66], [226, 160, 96]], float); q = np.clip(alt / 1.45, 0, 1); o = np.stack([np.interp(q, [0, .2, .45, .75, 1], cores[:, k]) for k in range(3)], -1) * (.10 + 1.12 * s[..., None] ** 1.6)
    from PIL import ImageDraw; m = Image.new('L', (w, h), 0); D = ImageDraw.Draw(m); px = lambda p: ((p[0] - LON[0]) * KX, (LAT[1] - p[1]) * K); D.polygon([px(p) for p in MORTO], fill=255); D.ellipse([px((35.525, 32.905)), px((35.65, 32.705))], fill=255); ondas = np.asarray(m.filter(F.GaussianBlur(3)), float) / 255; mar = np.clip(-d * 120, 0, 1); M = np.maximum(ondas, mar); n = fbm(h, w, 5, 21, 12)
    ag = np.stack([12 + 22 * n, 24 + 40 * n, 78 + 90 * n], -1); beira = np.exp(-np.abs(d) * 90) * (d < 0); ag += beira[..., None] * np.array([90, 120, 170]); o = o * (1 - M[..., None]) + ag * M[..., None]; Image.fromarray(np.clip(o, 0, 255).astype(np.uint8)).save(C + 'mapa.png', compress_level=1)
F_ = dict(garra=lambda: negra('garra', 'x_garra'), alc=lambda: negra('alcanca', 'x_alcanca', (.2, -1)), luz=lambda: deluz('mao_d', 'x_mao'), luz2=lambda: deluz('alcanca', 'x_mao2'), linho=linho, mapa=mapa)
for n in sys.argv[1:] or F_: F_[n]()
