"""Recortes extras do B4: figuras tiradas de dentro das gravuras (o gigante de La Farge, o de Goya, Moisés, o gafanhoto)."""
import os, sys, numpy as np
from PIL import Image, ImageFilter
from rembg import new_session, remove
S = os.path.dirname(os.path.abspath(__file__)) + '/cache/'
def corta(s, orig, nome, caixa, lim=40):
    im = Image.open(S + orig + '.png').convert('RGB'); w, h = im.size; im = im.crop((int(caixa[0] * w), int(caixa[1] * h), int(caixa[2] * w), int(caixa[3] * h))); im.thumbnail((1700, 1700))
    m = remove(im, session=s, only_mask=True).filter(ImageFilter.GaussianBlur(1.2)); o = np.dstack([np.asarray(im), np.asarray(m)]); o = Image.fromarray(o.astype(np.uint8)); o.crop(m.point(lambda v: 255 * (v > lim)).getbbox()).save(S + nome + '.png', compress_level=1); print(nome, o.size)
if __name__ == '__main__':
    s = new_session('isnet-general-use', providers=['CPUExecutionProvider'])
    for a in (('viajantes', 'x_gigante', (.12, .10, .92, .62)), ('gigante', 'x_goya', (.05, .02, .95, .80)), ('moises_o', 'x_moises', (0, 0, 1, 1)), ('gafanhoto', 'x_gafa', (0, 0, 1, 1)), ('viajantes', 'x_homens', (.18, .52, .62, .97))): corta(s, *a)
    # o gafanhoto é cinza na gravura: recolore em cobre
    f = S + 'x_gafa.png'; a = np.asarray(Image.open(f).convert('RGBA'), float); y = (a[..., :3] @ [.299, .587, .114]) / 255; lo, hi = np.percentile(y[a[..., 3] > 128], [1, 99]); y = np.clip((y - lo) / (hi - lo), 0, 1); st = np.array([[26, 8, 4], [122, 58, 18], [224, 150, 60], [255, 232, 176]], float)
    Image.fromarray(np.dstack([np.stack([np.interp(y, [0, .4, .75, 1], st[:, k]) for k in range(3)], -1), a[..., 3]]).astype(np.uint8)).save(f, compress_level=1)
