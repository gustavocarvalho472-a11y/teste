"""Miniaturas 1280×720 em out/. 2 ou 3 palavras GIGANTES, um rosto, contraste forte. Faça 2 ou 3 versões para o teste A/B e olhe cada uma reduzida a 160 px."""
import os
from motor import *
from PIL import Image
os.makedirs(S + 'out', exist_ok=True)
def salva(sf, nome): im = Image.fromarray(sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]); im.resize((1280, 720), Image.LANCZOS).save(f'{S}out/{nome}.png'); print(nome)
for lg, (a, b) in {'en': ('THEY', 'RETURNED'), 'pt': ('ELES', 'VOLTARAM')}.items():
    sf = skia.Surface(1920, 1080); c = sf.getCanvas(); fundo(c, 'vermelho', 0, 1.1); c.drawRect(skia.Rect.MakeWH(W, H), P(INK, 1, shader=lin((0, 0), (1250, 0), [('#1A0406', .93), ('#1A0406', 0)]))); glow(c, 1420, 380, 720, '#FF9A3C', .55)
    est(c, 'g_colosso', 1450, 1330, 1250, corte=.84); shade(c, 'b', .55, '#1A0406', .3)
    text(c, a, 70, 430, 250, 900, IVORY, tr=-.045, sh=1, mode='none'); z = fit(b, 400, 900, -.045, 1120); text(c, b, 62, 430 + z * .95, z, 900, '#FFC23D', tr=-.045, sh=1.1, mode='none')
    textura(c, 'grao1', .4, skia.BlendMode.kOverlay); salva(sf, f'capa1_{lg}')
