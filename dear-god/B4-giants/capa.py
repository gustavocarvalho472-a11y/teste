"""Miniaturas 1280×720 em out/: três ideias diferentes para o teste A/B. 1 = a cabeça na água; 2 = o rosto e a linha que falta; 3 = os três contra um."""
import os
from b4 import *
from PIL import Image
os.makedirs(S + 'out', exist_ok=True); FO = '#FFC23D'; ims = []
def salva(sf, nome): im = Image.fromarray(sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]).resize((1280, 720), Image.LANCZOS); im.save(f'{S}out/{nome}.png'); ims.append(im); print(nome)
def duas(c, a, b, x, y, za, zb, mb, ca=IVORY, cb=FO, gap=.80):
    z = fit(b, zb, 900, -.045, mb); text(c, a, x + 6, y, za, 900, ca, tr=-.045, sh=1.1, mode='none'); text(c, b, x, y + z * gap + 34, z, 900, cb, tr=-.045, sh=1.2, mode='none')
for lg, a in {'en': (('STILL', 'HERE'), ('ONE LINE', 'MISSING'), ('WHO', 'LIED?')), 'pt': (('AINDA', 'AQUI'), ('FALTA', 'UMA LINHA'), ('QUEM', 'MENTIU?'))}.items():
    sf = skia.Surface(W, H); c = sf.getCanvas(); fundo(c, 'brasa', 0, 1.12); c.drawRect(TUDO, P(INK, 1, shader=lin((0, 0), (1150, 0), [('#1A0406', .90), ('#1A0406', 0)]))); rays(c, 1420, 520, 480, 1500, 84, 0, FOIL, .3); glow(c, 1420, 380, 760, '#FF9A3C', .55)
    est(c, 'g_amon', 1385, 1490, 1500, corte=.9, sombra=.9); olho(c, 1385 + .066 * 1500, 1490 - .655 * 1500, 1500 * .026, .5, 1.); agua(c, 3, 868, .05); c.drawOval(skia.Rect.MakeXYWH(230, 955, 700, 300), P('#07040A')); glow(c, 580, 870, 300, '#FFB347', .75); homem(c, 580, 972, 250, '#FFE2AE'); duas(c, *a[0], 70, 330, 300, 430, 900); textura(c, 'grao1', .35, skia.BlendMode.kOverlay); salva(sf, f'capa1_{lg}')
    sf = skia.Surface(W, H); c = sf.getCanvas(); fundo(c, 'vermelho', 0, 1.1); c.drawRect(TUDO, P(INK, 1, shader=lin((0, 0), (1300, 0), [('#1A0406', .93), ('#1A0406', 0)]))); glow(c, 1450, 480, 800, '#FF9A3C', .5); h = 2050; est(c, 'g_amon', 1480, 1830, h, corte=1., sombra=.8); olho(c, 1480 + .066 * h, 1830 - .655 * h, h * .026, .5, 1.); shade(c, 'b', .6, '#1A0406', .3)
    c.save(); c.translate(560, 800); c.rotate(-3); r = skia.Rect.MakeXYWH(-500, -130, 1000, 270); c.drawRect(r.makeOffset(0, 18), P(INK, .6, 0, 24)); c.drawRect(r, P('#F3E6C8')); barras(c, -460, -100, 930, 1, 60, '#2A0F08', 3, 34, .8); c.drawRect(skia.Rect.MakeXYWH(-470, -34, 940, 78), P('#D5281B')); barras(c, -460, 80, 930, 1, 60, '#2A0F08', 8, 34, .8); c.restore()
    duas(c, *a[1], 70, 290, 210, 330, 1000, gap=.78); textura(c, 'grao1', .35, skia.BlendMode.kOverlay); salva(sf, f'capa2_{lg}')
    sf = skia.Surface(W, H); c = sf.getCanvas(); fundo(c, 'noite', 0, 1.1); glow(c, 1350, 420, 900, '#C8501E', .6); [est(c, n, x, y, z, escuro=e, sombra=.8) for n, x, y, z, e in (('g_barba', 1000, 850, 800, .32), ('g_rude', 1720, 850, 800, .32), ('g_herma', 1360, 960, 1000, .05))]
    shade(c, 'b', .9, '#0A0408', .35); glow(c, 1360, 960, 340, '#FFB347', .7); homem(c, 1360, 1050, 230, '#FFE2AE'); c.drawRect(TUDO, P(INK, 1, shader=lin((0, 0), (900, 0), [('#0A0408', .85), ('#0A0408', 0)]))); duas(c, *a[2], 70, 390, 330, 480, 900, gap=.80 if lg == 'en' else .98); textura(c, 'grao1', .35, skia.BlendMode.kOverlay); salva(sf, f'capa3_{lg}')
f = Image.new('RGB', (1280 * 3 // 2, 720 + 200), '#111')
for i, im in enumerate(ims): f.paste(im.resize((640, 360), Image.LANCZOS), (640 * (i % 3), 360 * (i // 3))); f.paste(im.resize((168, 94), Image.LANCZOS), (20 + 190 * i, 760)); f.paste(im.resize((168, 94), Image.LANCZOS).convert('L').convert('RGB'), (1200 + 110 * i, 760)) if 0 else None
f.save(S + 'conferir/capas.png')
