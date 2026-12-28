"""B4 · Short em laço (14 cenas), 1080×1920. O fim é fechado (inscreva-se + próximo vídeo) e a imagem se dissolve no MESMO fundo da primeira, com u = t − d: o recomeço não pula."""
import os, sys
sys.path.insert(1, os.path.join(os.environ['DGV'], '..'))
from b4 import *
X0 = 540; F0 = INI.get(N, 0)
TRES = (('g_barba', 'AHIMAN', 'AIMÃ'), ('g_herma', 'SHESHAI', 'SESAI'), ('g_rude', 'TALMAI', 'TALMAI'))
def hbg(c, u):  # contínuo na emenda (u negativo no fim)
    fundo(c, 'brasa', u + 3, 1.25); rays(c, 540, 1010, 420, 1500, 84, u, FOIL, .26); gig(c, 500, 2140 - 9 * u, 1560, u, 1.); agua(c, u + 20, 1500 - 5 * u, .12, 'v_mar', 1.9); shade(c, 't', .6, '#2A0604', .5); poeira(c, u + 40, 50, a=.55)
def s0(c, t, d):
    k, g = tk(0), tk(0, 1); hbg(c, t); peq(c, L('the flood', 'o dilúvio'), X0, 330, t, -.2, 104, 400, al='c', sh=1); pal(c, L('KILLED', 'MATOU'), X0, 590, 330, 970, t, k - .28, 'c', VERM if 0 else IVORY, 1.2); peq(c, L('the', 'os'), X0, 680, t, g - .3, 76, 400, al='c', sh=1); pal(c, L('GIANTS', 'GIGANTES'), X0, 900, 330, 930, t, g - .22, 'c', foil=True, sh=1.2)
def s1(c, t, d):
    k = tk(1); q = expo(pr(t, 0, .5)); fundo(c, 'noite', t, 1.25); z = 2050 * (1 + .03 * t); gig(c, 380, 2560 + 120 * (1 - q), z, t, pr(t, k - .1, .3), esc=.62 - .3 * pr(t, k, .4)); shade(c, 't', .85, k=.5); peq(c, L('so why are they', 'então por que eles'), X0, 360, t, 0, L(96, 88), 300, al='c', sh=1); pal(c, L('BACK?', 'VOLTARAM?'), X0, 640, 420, 980, t, k, 'c', sh=1.2)
def s2(c, t, d):
    e = ts(2, 1) - .08; k, z = tk(2), tk(2, 1)
    if t < e:
        fundo(c, 'areia', t, 1.2); shade(c, 'b', .55, '#3A1206', .5); q = back(pr(t, k - .05, .4)); pal(c, '8', X0, 760, 620, 800, t, k - .05, 'c', '#7E1210', .2)
        peq(c, L('people walked off the ark', 'pessoas saíram da arca'), X0, 880, t, k + .3, 68, 600, '#2A0F08', 'c', sh=0); arca(c, 540, 1300, .62, t)
        for i in range(8): q = back(pr(t, OFF[2] + .25 + i * .09, .35)); q > 0 and homem(c, 120 + i * 120, 1660, 230 * q, '#1A0704', caj=i == 0, lado=1 if i < 4 else -1)
        return
    fundo(c, 'vinho', t, 1.2); q = expo(pr(t, z - .1, .35)); text(c, '0', X0, 1010, 960 * mix(1.5, 1 + .015 * (t - z), q), 900, IVORY, 'c', sh=1, mode='none', foil=True, a=cl(q * 3)); pal(c, L('GIANTS', 'GIGANTES'), X0, 1280, 260, 960, t, kw(2, 'giants', 'gigante'), 'c', sh=1.2)
def s3(c, t, d):
    k = tk(3); a = kw(3, 'canaan', 'canaã'); cover(c, img('hebrom'), (0, 0, W, H), 1.15 + .04 * t, .5 + .03 * t, .4); shade(c, 't', .9, '#2A0A05', .55); shade(c, 'b', .85, k=.45); peq(c, L('centuries later', 'séculos depois'), X0, 330, t, 0, 86, 400, al='c', sh=1); pal(c, '12', X0, 720, 440, 900, t, k - .06, 'c', foil=True, sh=1.2); pal(c, L('SPIES', 'ESPIAS'), X0, 920, 220, 900, t, k + .22, 'c', sh=1.2)
    duna(c, 1560, '#0B0408', 2.2, 46)
    for i in range(12): homem(c, -40 + i * 92 + 46 * t, yduna(-40 + i * 92 + 46 * t, 1560, 2.2, 46) + 6, 210, '#0B0408', passo=t * 5.2 + i * 1.7, caj=i % 3 == 0)
def s4(c, t, d):
    k = tk(4); video(c, 'v_nuvem', t, z=1.15); escurece(c, .25, '#140408'); shade(c, 't', .85, k=.5); shade(c, 'b', .9, k=.4); tr = 5 * pr(t, .2, .4); pal(c, '10', X0, 660, 520, 900, t, k - .06, 'c', sh=1.2); peq(c, L('come back with', 'voltam com'), X0, 800, t, k + .35, 92, 400, al='c', sh=1); pal(c, L('ONE WORD', 'UMA PALAVRA'), X0, 1000, 240, 960, t, kw(4, 'one', 'uma'), 'c', foil=True, sh=1.2); duna(c, 1600, '#0B0408', 1.1, 40)
    for i in range(10): x = 90 + i * 100 - 26 * t; homem(c, x + math.sin(t * 47 + i * 2.1) * tr, yduna(x, 1600, 1.1, 40) + 6, 250 * (1 + .06 * math.sin(i * 5.3)), '#0B0408', passo=t * 5 + i, lado=-1, caj=i % 3 == 0)
def s5(c, t, d):
    k = tk(5); fundo(c, 'pedra', t, 1.2); q = cub(pr(t, -.1, .4)); im = pr(t, k - .02, .06) * (1 - pr(t, k + .08, .4)); x = X0 + 12 * math.sin(t * 80) * im
    for dx, dy, cor, al in ((0, 9, '#FFF4DA', .75), (-4, -6, '#2B1408', .9), (0, 0, '#5A2E16', 1)): antigo(c, 'נפלים', x + dx, 780 + dy, 400, 'hebraico', cor, al * q, w=900)
    nn = L('NEPHILIM', 'NEFILINS'); grava(c, nn, x, 1120, fit(nn, 230, 900, 0, 900), 900, cub(pr(t, k - .12, .3)), 'c', .0, luz=pr(t, k, 1.1)); c.drawRect(TUDO, P(INK, 1, shader=rad((540, 860), 1350, [('#1A0803', 0), ('#1A0803', .2), ('#0E0402', .85)], [0, .5, 1]))); fill(c, IVORY, .4 * im)
def s6(c, t, d):
    k = tk(6); fundo(c, 'papel', t, 1.2); papel(c, 'folha1', 540, 1230, 760, 900, -4 + 1.2 * t, pr(t, -.1, .45), 21, 1.1 + .05 * t, .5, .3); peq(c, L('in the whole Bible', 'na Bíblia inteira'), X0, 330, t, 0, 84, 500, '#2A0F08', 'c', sh=0); pal(c, '2', 300 if 0 else X0, 700, 420, 600, t, k - .06, 'c', VERM, .2); s = L('VERSES', 'VERSÍCULOS'); q = back(pr(t, k + .15, .4)); z = fit(s, 170, 900, -.02, 820); w = measure(s, z, 900, -.02) + 80; q > 0 and (c.save(), c.translate(X0, 850), c.rotate(-2.5), c.drawRect(skia.Rect.MakeXYWH(-w / 2 * cl(q), -z * .62, w * cl(q), z * 1.22), P(VERM)), text(c, s, 0, z * .34, z, 900, IVORY, 'c', -.02, a=cl(q), mode='none'), c.restore())
def s7(c, t, d):
    b = kw(7, 'mouths', 'boca') - L(.45, .35); k, z = tk(7), tk(7, 1); y = mix(1920, 930, cub(pr(t, b - .1, .35)))
    c.save(); c.clipRect(skia.Rect.MakeWH(W, y)); fundo(c, 'noite', t, 1.25); r1 = mix(1180, 640, cub(pr(t, b - .1, .35))); agua(c, t, r1, .1, 'v_mar2', 1.9); chuva(c, t, .7); shade(c, 't', .7, k=.4); peq(c, L('before the', 'antes do'), X0, 330, t, 0, 92, 300, al='c', sh=1); pal(c, L('FLOOD', 'DILÚVIO'), X0, 580, 300, 960, t, k, 'c', sh=1.2); peq(c, L('GENESIS 6', 'GÊNESIS 6'), X0, 730, t, .15, 58, 800, FOIL, 'c', tr=.12, sh=1); c.restore()
    if y < H:
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0, y, W, H)); fundo(c, 'oxido', t + 9, 1.25); peq(c, L('in the mouths of ten', 'na boca de dez homens'), X0, y + 150, t, b, 74, 400, al='c', sh=1); pal(c, L('FRIGHTENED', 'COM'), X0, y + 330, L(178, 210), 860, t, z, 'c', '#FFB08A', 1.1); pal(c, L('MEN', 'MEDO'), X0, y + 530, 230, 960, t, z + L(.4, .2), 'c', sh=1.1); 
        for i in range(10): x = 80 + i * 102; homem(c, x + math.sin(t * 47 + i * 2.1) * 4, 1760, 300, '#12050A', lado=1 if i < 5 else -1, caj=i % 3 == 0)
        c.restore(); c.drawLine(0, y, W, y, P(IVORY, .95, 8)); q = pr(t, b + .3, .35); peq(c, L('NUMBERS 13', 'NÚMEROS 13'), X0, y - 40, t, b + .35, 58, 800, FOIL, 'c', tr=.12, sh=1)
def s8(c, t, d):
    a = kw(8, 'moses', 'moisés'); h = kw(8, 'leaves', 'tira') - .1; k = tk(8); fundo(c, 'papel', t, 1.2); shade(c, 'b', .4, '#5A2408', .4); peq(c, L('when', 'quando'), X0, 262, t, 0, 76, 400, '#2A0F08', 'c', sh=0); pal(c, L('MOSES', 'MOISÉS'), X0, 500, 260, 940, t, a, 'c', '#2A0F08', 0); peq(c, L('retells the story', 'reconta a história'), X0, 600, t, kw(8, 'retells', 'reconta'), 80, 400, '#2A0F08', 'c', sh=0)
    s = L('NEPHILIM', 'NEFILINS'); out = pr(t, k - .05, .55); r = skia.Rect.MakeXYWH(90, 820, 900 * expo(pr(t, a + .2, .5)), 230); c.drawRect(r, P(VERM, .10)); c.drawRect(r, P(VERM, .95, 7)); c.save(); f = cub(out); c.translate(540, 990 + 900 * f); c.rotate(18 * f); text(c, s, 0, 0, fit(s, 190, 900, -.02, 820), 900, VERM, 'c', -.02, a=pr(t, a + .35, .3), mode='none'); c.restore(); pal(c, L('LEFT OUT', 'ELE TIROU'), X0, 1000, 190, 760, t, k + .22, 'c', '#2A0F08', 0)
def s9(c, t, d):
    k = tk(9); g = kw(9, 'three', 'três') - .1; q = back(pr(t, k - .1, .45)); fundo(c, 'vermelho', t, 1.25); rays(c, 540, 900, 420, 1500, 84, t, FOIL, .35 * cl(q)); s = L('CALEB', 'CALEBE'); z = fit(s, 420, 900, -.045, 1010) * mix(1.5, 1 + .012 * max(0, t - k), cl(q)); q > 0 and text(c, s, X0, 560, z, 900, IVORY, 'c', -.045, a=cl(q * 2), sh=.9, mode='none'); est(c, 'h_busto', 540, 1960, 1560 * (1 + .012 * t), corte=.93); q > 0 and text(c, s, X0, 560, z, 900, IVORY, 'c', -.045, a=.85 * cl(q * 2), stroke=5, mode='none')
    if t > g: shade(c, 'b', .95, '#1A0405', .55); [est(c, TRES[j][0], 200 + j * 340, 1560 + 90 * (1 - expo(pr(t, g + j * .1, .5))), 460, a=pr(t, g + j * .1, .2), escuro=.12) for j in range(3)]
    peq(c, L('saw the same three', 'viu os mesmos três'), X0, 1660, t, g - .1, 80, 600, FOIL, 'c', sh=1.2)
def s10(c, t, d):
    k = tk(10); u = pr(t, k - .15, 1.3); v = cub(u); fundo(c, 'vinho', t, 1.25); glow(c, 540, 1300, 800, '#C8501E', .5); est(c, 'h_busto', 540, 2060, 1500, 1 - v, corte=.93, escuro=.1); v > 0 and est(c, 'h_velho', 560, 2300, 1700, v, corte=.80, escuro=.1); shade(c, 't', .85, k=.5); peq(c, L('he waited', 'ele esperou'), X0, 262, t, 0, 92, 300, al='c', sh=1); q = back(pr(t, k - .12, .4)); text(c, str(conta(0, 45, u * 1.15)), X0, 720, 560 * mix(1.4, 1 + .015 * t, cl(q)), 900, IVORY, 'c', -.05, a=cl(q * 2), sh=1.1, foil=True, mode='none'); pal(c, L('YEARS', 'ANOS'), X0, 920, 210, 900, t, kw(10, 'years', 'anos'), 'c', sh=1.2)
def s11(c, t, d):
    v0 = kw(11, 'drove', 'expulsou') - .05; z = v0 + .05; u = pr(t, z - .1, .8); luz = expo(pr(t, z - .05, .7)); fundo(c, 'noite', t, 1.25)
    if luz > 0: c.saveLayerAlpha(None, int(255 * luz)); fundo(c, 'areia', t, 1.25); rays(c, 540, 1400, 200, 1900, 110, t, IVORY, .6); glow(c, 540, 1250, 1000, '#FFF0C0', .7); c.restore()
    for j, x in enumerate((180, 540, 900)): q = cl(u * 1.25 - (0, .12, .06)[j]); f = q * q; dx, rt = ((-1, -38), (.35, 24), (1, 42))[j]; est(c, TRES[(1, 0, 2)[j]][0], x + dx * 260 * f, 1360 + 1300 * f, 640, escuro=.2 + .35 * (1 - luz), rot=rt * f)
    homem(c, 540, 1690, 330 + 60 * luz, '#1A0803' if luz > .4 else '#F6D6A4'); luz < .3 and shade(c, 't', .8, k=.4); peq(c, L('at', 'com'), X0, 250, t, 0, 80, 300, al='c', sai=v0 - .28); pal(c, '85', X0, 600, 400, 800, t, kw(11, 'eighty-five', 'oitenta') - .05, 'c', foil=True, sh=1.2, sai=v0 - .28); s = L(('DROVE', 'THEM OUT'), ('EXPULSOU', 'TODOS')); pal(c, s[0], X0, 520, 260, 960, t, v0, 'c', '#2A0F08', .15); pal(c, s[1], X0, 760, 260, 960, t, kw(11, 'them', 'todos') - .05, 'c', '#7E1210', .15)
def s12(c, t, d):
    b1 = kw(12, 'blood', 'sangue'); b2 = kw(12, 'fear', 'medo'); fundo(c, 'brasa', t, 1.25); gig(c, 520, 2730 - 14 * t, 1330, t, pr(t, b2, .4), esc=.12); agua(c, t, 1790, .1, 'v_mar', 1.9); peq(c, L('so what brought', 'então o que trouxe'), X0, 340, t, 0, 78, 300, al='c', sh=1); peq(c, L('the giants back?', 'os gigantes de volta?'), X0, 450, t, kw(12, 'giants', 'gigantes') - .1, L(88, 80), 700, al='c', sh=1)
    for y, s, co, ti, t0 in ((760, L('BLOOD', 'SANGUE'), '#7E1210', '#FBF1DC', b1), (1150, L('FEAR', 'MEDO'), IVORY, '#7E1210', b2)):
        q = back(pr(t, t0 - .08, .4))
        if q > 0: c.save(); c.translate(X0, y); c.rotate(-2 if y < 900 else 2); c.scale(q, q); r_ = skia.Rect.MakeXYWH(-440, -150, 880, 300); c.save(); c.translate(0, 22); c.drawRoundRect(r_, 44, 44, P('#2A0806', .55, 0, 26)); c.restore(); c.drawRoundRect(r_, 44, 44, P(co)); text(c, s, 0, 70, fit(s, 210, 900, -.03, 780), 900, ti, 'c', -.03, mode='none'); c.restore()
    text(c, L('or', 'ou'), X0, 978, 84, 600, IVORY, 'c', fam='G', p=pr(t, b2 - .35, .3)); peq(c, L('comment one word', 'comente uma palavra'), X0, 1385, t, b2 + .15, 66, 700, IVORY, 'c', sh=1.3)
def sino_(c, x, y, s, rot, cor):   # ícone de sininho
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); p = skia.Path(); p.moveTo(-34, 26); p.cubicTo(-22, 12, -26, -8, -24, -18); p.cubicTo(-20, -44, 20, -44, 24, -18); p.cubicTo(26, -8, 22, 12, 34, 26); p.close(); c.drawPath(p, P(cor)); c.drawCircle(0, -42, 7, P(cor)); c.drawArc(skia.Rect.MakeXYWH(-12, 20, 24, 24), 0, 180, True, P(cor)); c.restore()
def s13(c, t, d):
    k, g, h = tk(13), tk(13, 1), tk(13, 2); cl_ = te(13, 0) + .28; sai = d - .95; v = 1 - cub(pr(t, sai, .45)); z = 1.04 + .025 * t
    cover(c, img('moises'), (0, 0, W, H), z, .5, .12); fill(c, '#0A0416', .18); shade(c, 'b', .95, '#0A0416', .72); poeira(c, t, 40, a=.5)
    q = back(pr(t, k - .12, .42)); ap = math.sin(math.pi * pr(t, cl_ - .06, .24)); s = L('SUBSCRIBE', 'INSCREVA-SE')
    if q > 0 and v > 0:
        c.saveLayerAlpha(None, int(255 * v)); c.save(); c.translate(X0, 715); w = 930; o = pr(t, cl_, .6); o > 0 and c.drawRoundRect(skia.Rect.MakeXYWH(-w / 2 - 70 * o, -120 - 70 * o, w + 140 * o, 240 + 140 * o), 120 + 70 * o, 120 + 70 * o, P(FOIL, .8 * (1 - o), 9)); e = q * (1 - .07 * ap); c.scale(e, e); r = skia.Rect.MakeXYWH(-w / 2, -120, w, 240)
        c.drawRoundRect(r.makeOffset(0, 22), 120, 120, P(INK, .6, 0, 26)); c.drawRoundRect(r, 120, 120, P('#E1261C', 1, shader=lin((0, -120), (0, 120), ['#F2422F', '#C4160F']))); zz = fit(s, 128, 900, -.01, 640); text(c, s, -375, zz * .36, zz, 900, IVORY, tr=-.01, mode='none'); sino_(c, 365, 8, 1.35, 20 * math.sin((t - cl_) * 26) * (1 - pr(t, cl_, 1.1)) if t > cl_ else 0, IVORY); c.restore(); c.restore()
    n = kw(13, 'next', 'próximo'); peq(c, L('the next video:', 'o próximo vídeo:'), X0, 945, t, n - .1, 72, 500, al='c', sh=1.2, sai=sai); pal(c, L('THE GRAVE', 'O TÚMULO'), X0, 1115, 190, 900, t, g - .12, 'c', foil=True, sh=1.3, sai=sai); s2 = L('GOD HID', 'QUE DEUS ESCONDEU'); pal(c, s2, X0, L(1310, 1255), 220, 900, t, kw(13, 'god', 'deus') - .05, 'c', sh=1.3, sai=sai)
    f = cub(pr(t, d - .85, .8)); f > 0 and (c.saveLayerAlpha(None, int(255 * f)), hbg(c, t - d), c.restore())   # volta ao fundo do primeiro quadro
CENAS = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13]
