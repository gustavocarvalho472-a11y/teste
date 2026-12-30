"""Miniaturas 1280×720 em out/: três ideias para o teste A/B. 1 = a mão negra e o corpo; 2 = a mão de luz sobre o corpo; 3 = o rosto e o túmulo que não existe."""
import os
from b1 import *
from cenas7 import *
from PIL import Image
os.makedirs(S + 'out', exist_ok=True); FO = '#FFC23D'; ims = []
def salva(sf, nome): im = Image.fromarray(sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]).resize((1280, 720), Image.LANCZOS); im.save(f'{S}out/{nome}.png'); ims.append(im); print(nome)
def duas(c, a, b, x, y, za, zb, mb, ca=IVORY, cb=FO, gap=.80):
    z = fit(b, zb, 900, -.045, mb); text(c, a, x + 6, y, fit(a, za, 900, -.045, mb), 900, ca, tr=-.045, sh=1.1, mode='none'); text(c, b, x, y + z * gap + 34, z, 900, cb, tr=-.045, sh=1.2, mode='none')
for lg, a in {'en': (('SATAN', 'WANTED IT'), ('GOD', 'HID HIM'), ('NO', 'GRAVE')), 'pt': (('SATANÁS', 'QUERIA'), ('DEUS', 'ESCONDEU'), ('SEM', 'TÚMULO'))}.items():
    # 1 · a mão negra sobe atrás do corpo; uma lâmina de luz no meio
    sf = skia.Surface(W, H); c = sf.getCanvas(); fundo(c, 'vermelho', 0, 1.12); glow(c, 1400, 480, 900, '#FFB347', .75); rays(c, 1400, 470, 300, 1500, 84, 0, FOIL, .3); mao_(c, 1410, 1210, 1230, rot=-5); shade(c, 'b', .7, '#1A0406', .3); rocha(c, 1420, 900, 1500, 420, 5); corpo(c, 1330, 985, 1120, 1, 0, .9, False); lamina(c, 1085, 250, 800, 11, 1.)
    c.drawRect(TUDO, P(INK, 1, shader=lin((0, 0), (1000, 0), [('#1A0406', .88), ('#1A0406', 0)]))); duas(c, *a[0], 64, 330, 330, 330, 950, cb=FO, gap=.86); textura(c, 'grao1', .35, skia.BlendMode.kOverlay); salva(sf, f'capa1_{lg}')
    # 2 · a mão de luz desce sobre o corpo
    sf = skia.Surface(W, H); c = sf.getCanvas(); fundo(c, 'indigo', 0, 1.12); glow(c, 1300, 520, 900, '#E8641E', .75); rays(c, 1350, 420, 240, 1500, 84, 0, FOIL, .4); rocha(c, 1420, 930, 1560, 420, 5); corpo(c, 1320, 1010, 1120, 1, 0, 1., False); fig(c, 'x_mao2', 1590, 730, 1120, rot=-6)
    c.drawRect(TUDO, P(INK, 1, shader=lin((0, 0), (1000, 0), [('#070A26', .85), ('#070A26', 0)]))); duas(c, *a[1], 64, 330, 330, 330, 900, gap=.84); textura(c, 'grao1', .35, skia.BlendMode.kOverlay); salva(sf, f'capa2_{lg}')
    # 3 · o rosto de Moisés e a cova tracejada
    sf = skia.Surface(W, H); c = sf.getCanvas(); fundo(c, 'brasa', 0, 1.12); glow(c, 1420, 480, 900, '#FFB347', .5); rays(c, 1420, 500, 420, 1500, 84, 0, FOIL, .3); est(c, 'chifres', 1440, 1990, 1960, sombra=.9); shade(c, 'b', .7, '#1A0406', .3)
    c.drawRect(TUDO, P(INK, 1, shader=lin((0, 0), (1150, 0), [('#1A0406', .92), ('#1A0406', 0)]))); duas(c, *a[2], 64, 330, 330, 400, 900, cb='#FF5A33', gap=.82)
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(90, 820, 760, 190), 26, 26); q = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=11, Color=col(IVORY)); q.setPathEffect(skia.DashPathEffect.Make([40, 26], 0)); c.drawPath(p, q); text(c, '?', 470, 972, 170, 900, IVORY, 'c', mode='none')
    textura(c, 'grao1', .35, skia.BlendMode.kOverlay); salva(sf, f'capa3_{lg}')
f = Image.new('RGB', (1280 * 3 // 2, 720 + 200), '#111')
for i, im in enumerate(ims): f.paste(im.resize((640, 360), Image.LANCZOS), (640 * (i % 3), 360 * (i // 3))); f.paste(im.resize((168, 94), Image.LANCZOS), (20 + 190 * i, 760))
f.save(S + 'conferir/capas.png')
