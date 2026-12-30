"""B1 · Short (11 cenas), 1080×1920. O fim é fechado (inscreva-se + Eva) e a imagem se dissolve no MESMO fundo da primeira, com u = t − d."""
import os, sys
sys.path.insert(1, os.path.join(os.environ['DGV'], '..'))
from b1 import *
from cenas7 import *
X0 = 540
def luzmao(c, y, x=690, a=1.): fig(c, 'x_mao2', x, y, 1080, a)
def hbg(c, u):   # o corpo em linho e a mão de luz; contínuo na emenda (u negativo no fim)
    fundo(c, 'brasa', u + 3, 1.25); rays(c, 540, 1120, 260, 1500, 96, u, FOIL, .30); glow(c, 540, 1300, 760, '#FFC46B', .45); corpo(c, 540, 1690, 1000 * (1 + .006 * u), 1, u, .8); luzmao(c, 1420 + 10 * math.sin(u * .9)); shade(c, 't', .6, '#2A0604', .5); poeira(c, u + 40, 50, a=.6)
def s0(c, t, d):
    k, g = tk(0), tk(0, 1); hbg(c, t); peq(c, L('only one man was', 'só um homem foi'), X0, 330, t, -.2, 92, 400, al='c', sh=1); pal(c, L('BURIED', 'ENTERRADO'), X0, 570, 300, 970, t, k - .28, 'c', sh=1.2); peq(c, L('by', 'por'), X0, 672, t, g - .35, 84, 400, al='c', sh=1); pal(c, L('GOD', 'DEUS'), X0, 985, 390, 930, t, g - .14, 'c', foil=True, sh=1.3)
def s1(c, t, d):
    a = kw(1, 'nobody', 'ninguém') - .1; k = tk(1); q = pr(t, k + .1, .8); fundo(c, 'indigo', t, 1.25); ceu(c, t, 90, 1100); shade(c, 't', .7, '#070A26', .5); duna(c, 1330, '#0B1030', 1.2, 60); duna(c, 1480, '#080B22', 2.6, 50)
    glow(c, 540, 1500, 420, '#FFB347', .45 * (1 - q)); c.save(); (alfinete(c, 540, 1510, t, .15, 2.3, sai=k + .1)); c.restore(); duna(c, 1620, '#04050F', 3.8, 40); q > 0 and text(c, '?', 540, 1560, 520 * back(q), 900, IVORY, 'c', a=.9 * q, sh=1.3, mode='none')
    peq(c, L('to this day', 'até hoje'), X0, 330, t, 0, 86, 400, al='c', fam='G', sh=1.3); pal(c, L('NOBODY', 'NINGUÉM'), X0, 580, 270, 970, t, a, 'c', sh=1.3); peq(c, L('knows where the', 'sabe onde fica o'), X0, 690, t, kw(1, 'knows', 'sabe') - .05, 84, 400, al='c', sh=1.3); pal(c, L('GRAVE', 'TÚMULO'), X0, 960, 330, 970, t, k, 'c', VERM, 1.3); peq(c, L('is', ''), X0, 1060, t, k + .4, 84, 400, al='c', sh=1.3) if LANG == 'en' else None
def s2(c, t, d):
    k, z = tk(2), tk(2, 1); q = expo(pr(t, k - .5, 1.2)); fundo(c, 'vermelho', t, 1.25); glow(c, 540, 1150, 900, '#FF9A3C', .45); shade(c, 'b', .8, '#2A0405', .45); mao_(c, 560, 2050 - 110 * q - 12 * t, 1060 * mix(.9, 1, q), min(1, q * 2), rot=-4 + 2 * math.sin(t * 1.3)); corpo(c, 540, 1760, 980, 1, t, .5)
    peq(c, L('but the letter of Jude says', 'mas a carta de Judas diz'), X0, 310, t, 0, L(70, 76), 400, al='c', fam='G', sh=1.3); pal(c, L('THE DEVIL', 'O DIABO'), X0, 540, 250, 970, t, k - .1, 'c', sh=1.3); peq(c, L('came to fight for the', 'foi brigar pelo'), X0, 650, t, kw(2, 'came', 'foi'), 76, 400, al='c', sh=1.3); pal(c, L('BODY', 'CORPO'), X0, 920, 350, 960, t, z, 'c', foil=True, sh=1.4)
def s3(c, t, d):
    k = tk(3); fundo(c, 'oxido', t, 1.25); glow(c, 540, 1050, 900, '#FFB347', .4); est(c, 'chifres', 540, 1850, 1060 * (1 + .012 * t), escuro=.08); shade(c, 't', .85, k=.45); shade(c, 'b', .9, '#1A0405', .35); multidao(c, 1720, 9, t, 190, '#1A0405', 2); multidao(c, 1850, 7, t, 240, '#0A0203', 5)
    peq(c, L('most people say', 'quase todo mundo diz'), X0, 300, t, 0, 78, 400, al='c', fam='G', sh=1.3); peq(c, L('so nobody would', 'para ninguém'), X0, 410, t, kw(3, 'so', 'para') - .1, 80, 300, al='c', sh=1.3); pal(c, L('WORSHIP', 'ADORAR'), X0, 640, 270, 980, t, k, 'c', sh=1.4); peq(c, L('Moses', 'Moisés'), X0, 750, t, kw(3, 'moses', 'moisés'), 96, 600, FOIL, 'c', sh=1.4)
def s4(c, t, d):
    k, z = tk(4), tk(4, 1); fundo(c, 'noite', t, 1.25); c.drawRect(skia.Rect.MakeXYWH(0, 1560, W, 400), P('#120604')); peq(c, L('but He never hid', 'só que Ele não escondeu'), X0, 330, t, 0, L(92, 80), 300, al='c', sh=1.2)
    for x, s, t0 in ((290, L('ABRAHAM', 'ABRAÃO'), k), (790, L('DAVID', 'DAVI'), z)):
        q = back(pr(t, t0 - .1, .45)); q > 0 and (glow(c, x, 1300, 520 * cl(q), '#FFB347', .6 * cl(q)))
        if q > 0: c.save(); c.translate(x, 1560); c.scale(cl(q) + .0, q); p = skia.Path(); p.moveTo(-190, 0); p.lineTo(-190, -420); p.cubicTo(-190, -680, 190, -680, 190, -420); p.lineTo(190, 0); p.close(); c.drawPath(p, P('#6B3216')); i_ = skia.Path(); i_.moveTo(-130, 0); i_.lineTo(-130, -400); i_.cubicTo(-130, -590, 130, -590, 130, -400); i_.lineTo(130, 0); i_.close(); c.drawPath(i_, P(INK, 1, shader=rad((0, -140), 460, ['#FFF0C4', '#F5A53C', '#7E2E10']))); c.restore()
        pal(c, s, X0, 590 if x < 500 else 830, 230, 960, t, t0 - .05, 'c', sh=1.3)
    shade(c, 'b', .5, k=.2)
def s5(c, t, d):
    a, f, k = kw(5, 'beginning', 'começo'), kw(5, 'pharaoh', 'faraó') - .15, tk(5); fundo(c, 'indigo', t, 1.25); shade(c, 't', .75, '#070A26', .5); q = expo(pr(t, f - .25, .8)); q > 0 and (glow(c, 540, 1250, 900, '#E8641E', .5 * q), est(c, 'farao', 540, 1980 + 160 * (1 - q), 1330 * (1 + .012 * t), a=q, escuro=.08)); shade(c, 'b', .8, '#050718', .3)
    if t < f: peq(c, L('go back to', 'volta para'), X0, 480, t, 0, 96, 300, al='c', sh=1.2); pal(c, L('THE', 'O'), X0, 700, 210, 960, t, a - .15, 'c', sh=1.2); pal(c, L('BEGINNING', 'COMEÇO'), X0, 920, 260, 980, t, a, 'c', foil=True, sh=1.2); return
    pal(c, L('PHARAOH', 'O FARAÓ'), X0, 440, 240, 970, t, f, 'c', sh=1.4); peq(c, L('wanted this man', 'queria esse homem'), X0, 545, t, kw(5, 'wanted', 'queria') - .05, 78, 400, al='c', sh=1.4); pal(c, L('DEAD', 'MORTO'), X0, 835, 320, 960, t, k, 'c', VERM, 1.5)
def s6(c, t, d):
    k = tk(6); fundo(c, 'indigo', t + 6, 1.25); glow(c, 540, 1200, 700, '#FFC46B', .35); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 1380, W, H)); video(c, 'v_mar', t, z=1.9); c.drawRect(TUDO, P('#071033', .4)); c.restore(); juncos(c, t, 1420, 18, -20, W + 20, 620, '#080A22'); cesto(c, 540, 1420, 1.15, t); juncos(c, t * 1.1, H + 20, 7, -20, 260, 560, '#05030A', 5); juncos(c, t * 1.1, H + 20, 7, 820, 1100, 520, '#05030A', 8); shade(c, 't', .7, '#070A26', .5)
    peq(c, L('and his mother', 'e a mãe dele'), X0, 330, t, 0, 88, 400, al='c', sh=1.2); pal(c, L('HID HIM', 'ESCONDEU'), X0, 590, 270, 980, t, k - .05, 'c', foil=True, sh=1.3); peq(c, L('where nobody could', 'onde ninguém pudesse'), X0, 710, t, kw(6, 'nobody', 'ninguém') - .1, 76, 300, al='c', sh=1.3); pal(c, L('FIND HIM', 'ACHAR'), X0, 900, 190, 900, t, kw(6, 'find', 'achar') - .05, 'c', sh=1.3)
def s7(c, t, d):
    k, z = tk(7), tk(7, 1); q = cub(pr(t, k - .5, 1.3)); fundo(c, 'oxido', t, 1.3); escurece(c, .5 * (1 - q)); rays(c, 540, 1000, 200, 1700, 100, t, '#FFFDF2', .45 * q); glow(c, 540, 1250, 900, '#FFE3A0', .55 * q); corpo(c, 540, 1720, 980, 1, t, .3 + .6 * q); luzmao(c, mix(1240, 1420, q), mix(1700, 690, q), min(1, q * 2)); shade(c, 't', .75, '#1A0604', .5)
    peq(c, L('what if that valley is', 'e se aquele vale for'), X0, 330, t, 0, L(82, 84), 400, al='c', sh=1.2); pal(c, L('GOD', 'DEUS'), X0, 660, 420, 960, t, k, 'c', foil=True, sh=1.4); peq(c, L('doing the', 'fazendo a'), X0, 780, t, kw(7, 'doing', 'fazendo') - .05, 82, 400, al='c', sh=1.3); pal(c, L('SAME THING?', 'MESMA COISA?'), X0, 950, 180, 980, t, kw(7, 'same', 'mesma') - .05, 'c', sh=1.3)
def s8(c, t, d):
    k, z = tk(8), tk(8, 1); m = kw(8, 'standing', 'cima') - .3; f = cub(pr(t, m, 1.)); fundo(c, 'indigo', t, 1.25); f > 0 and (c.saveLayerAlpha(None, int(255 * f)), fundo(c, 'brasa', t, 1.25), c.restore()); glow(c, 560, 1250, 500 + 600 * f, '#FFD28A', .3 + .3 * f); rays(c, 690, 1240, 80, 1700, 110, t, '#FFFDF2', .7 * f)
    p = skia.Path(); p.moveTo(-20, H + 20); p.lineTo(-20, 1840); p.cubicTo(160, 1760, 240, 1550, 420, 1500); p.lineTo(740, 1495); p.cubicTo(880, 1550, 940, 1740, 1100, 1800); p.lineTo(1100, H + 20); p.close(); c.drawPath(p, P(mix_cor('#04050F', '#2A0C08', f))); q = expo(pr(t, k - .3, .8)); homem(c, 420, 1520, 470, mix_cor('#04050F', '#1A0705', f), q); g = cub(pr(t, z - .6, .9)); g > 0 and (glow(c, 690, 1300, 420, '#FFF0C4', .35 * g), deluz_(c, 690, 1500, 490, g)); shade(c, 't', .7 * (1 - .5 * f), '#1A0604', .5)
    peq(c, L('the next time anybody sees', 'na próxima vez que alguém vê'), X0, 310, t, 0, L(72, 66), 400, al='c', sh=1.3); pal(c, L('MOSES', 'MOISÉS'), X0, 560, 290, 970, t, k, 'c', sh=1.4); peq(c, L('he’s standing next to', 'ele está do lado de'), X0, 670, t, kw(8, 'standing', 'está') - .05, 76, 400, al='c', sh=1.3); pal(c, 'JESUS', X0, 930, 330, 970, t, z, 'c', foil=True, sh=1.5)
def s9(c, t, d):
    a, b = tk(9), tk(9, 1); hbg(c, t + 4); escurece(c, .45, '#1A0405'); peq(c, L('so was that grave a', 'então aquele túmulo foi'), X0, 360, t, 0, L(84, 76), 400, al='c', sh=1.2)
    for y, s, co, ti, t0 in ((620, L('PUNISHMENT', 'CASTIGO'), '#7E1210', '#FBF1DC', a), (1020, L('PROTECTION', 'PROTEÇÃO'), IVORY, '#7E1210', b)):
        q = back(pr(t, t0 - .08, .4))
        if q > 0: c.save(); c.translate(X0, y); c.rotate(-2 if y < 900 else 2); c.scale(q, q); r_ = skia.Rect.MakeXYWH(-470, -150, 940, 300); c.save(); c.translate(0, 22); c.drawRoundRect(r_, 44, 44, P('#2A0806', .55, 0, 26)); c.restore(); c.drawRoundRect(r_, 44, 44, P(co)); z_ = fit(s, 200, 900, -.03, 840); text(c, s, 0, z_ * .36, z_, 900, ti, 'c', -.03, mode='none'); c.restore()
    text(c, L('or', 'ou'), X0, 846, 84, 600, IVORY, 'c', fam='G', p=pr(t, b - .35, .3)); peq(c, L('comment one word', 'comente uma palavra'), X0, 1270, t, b + .15, 66, 700, IVORY, 'c', sh=1.3)
def s10(c, t, d):
    k, g = tk(10), tk(10, 1); cl_ = te(10, 0) + .28; sai = d - .95; v = 1 - cub(pr(t, sai, .45)); f0 = cub(pr(t, g + .4, 1.6)); fundo(c, 'brasa', t, 1.25); escurece(c, .25, '#1A0405'); glow(c, 540, 1500, 700, '#FFB347', .45); homem(c, 370, 1850, 560, '#120304', caj=False); (camada(c, 1 - .82 * f0), mulher(c, 690, 1850, 540, '#120304'), c.restore()); shade(c, 't', .7, k=.5); poeira(c, t, 40, a=.5)
    q = back(pr(t, k - .12, .42)); ap = math.sin(math.pi * pr(t, cl_ - .06, .24)); s = L('SUBSCRIBE', 'INSCREVA-SE')
    if q > 0 and v > 0:
        c.saveLayerAlpha(None, int(255 * v)); c.save(); c.translate(X0, 560); w = 930; o = pr(t, cl_, .6); o > 0 and c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 - 70 * o, -120 - 70 * o, w + 140 * o, 240 + 140 * o), 120 + 70 * o, 120 + 70 * o, P(FOIL, .8 * (1 - o), 9)); e = q * (1 - .07 * ap); c.scale(e, e); r = skia.Rect.MakeXYWH(-w / 2, -120, w, 240)
        c.drawRoundRect(r.makeOffset(0, 22), 120, 120, P(INK, .6, 0, 26)); c.drawRoundRect(r, 120, 120, P('#E1261C', 1, shader=lin((0, -120), (0, 120), ['#F2422F', '#C4160F']))); zz = fit(s, 128, 900, -.01, 640); text(c, s, -375, zz * .36, zz, 900, IVORY, tr=-.01, mode='none'); sino_(c, 365, 8, 1.35, 20 * math.sin((t - cl_) * 26) * (1 - pr(t, cl_, 1.1)) if t > cl_ else 0, IVORY); c.restore(); c.restore()
    peq(c, L('next: what happened to', 'próximo: o que aconteceu com'), X0, 800, t, kw(10, 'next', 'próximo') - .1, L(74, 64), 500, al='c', sh=1.2, sai=sai); pal(c, L('EVE?', 'EVA?'), X0, 1090, 380, 900, t, g - .1, 'c', foil=True, sh=1.4, sai=sai)
    f = cub(pr(t, d - .85, .8)); f > 0 and (c.saveLayerAlpha(None, int(255 * f)), hbg(c, t - d), c.restore())   # volta ao fundo do primeiro quadro
CENAS = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
