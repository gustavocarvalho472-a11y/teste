"""B4 · abertura, título e capítulo I (cenas 0 a 14)"""
from b4 import *

def c0(c, t, d):
    k = tk(0)
    if t < k - .12: video(c, 'v_mar2', t + 1, z=1.08 + .05 * t); chuva(c, t); shade(c, 'l', .55); dz(c, t, 0, 0, 130, 300, 158, 1500, ate=k - .2, sh=1.1); return
    u = t - k; pint(c, 'diluvio', u, 1.15, .05, .5, .5, dfy=.02); chuva(c, t, .7); cai = cub(pr(t, k + .8, 2.6)); s = L('DIED', 'MORREU'); c.save(); c.translate(960, 690 + 330 * cai); c.rotate(4 * cai); pal(c, s, 0, 0, 560, 1700, t, k, 'c', sh=1.1); c.restore(); agua(c, t, 900 - 150 * expo(pr(u, .2, 2.4)), .2, 'v_mar2')
def c1(c, t, d):
    e1, e2, e3 = ts(1, 1) - .1, ts(1, 2) - .1, ts(1, 3) - .12; k = tk(1)
    if t < e3:
        j = 0 if t < e1 else 1 if t < e2 else 2; t0 = (0, e1, e2)[j]; u = t - t0
        if j == 0: video(c, 'v_nuvem2', u + 1, z=1.1 + .06 * u)
        else: pint(c, ('', 'arca', 'diluvio2')[j], u, (1, 1.9, 2.1)[j], .09, (0, .58, .3)[j], (0, .55, .62)[j], .03)
        chuva(c, t, .5); shade(c, 'b', .9, k=.65); s = (L('THE BIRDS', 'AS AVES'), L('THE CATTLE', 'O GADO'), L('THE PEOPLE', 'AS PESSOAS'))[j]; pal(c, s, 120, 930, 290, 1680, t, ts(1, j), sh=1.2, de=1.3); return
    u = t - e3; fundo(c, 'brasa', t, 1.12); shade(c, 't', .55, '#3A0A06', .5); sobe = expo(pr(u, .05, 1.9)); rays(c, 960, 700, 520, 1500, 96, t, FOIL, .32 * sobe)
    pal(c, L('GIANTS', 'GIGANTES'), 960, 425, 440, 1800, t, k, 'c', sh=.7); gig(c, 960, 2330 - 725 * sobe - 7 * u, 1330, t, pr(t, k + .3, .45)); agua(c, t, 905, .15); chuva(c, t, .35)
    c.drawOval(skia.Rect.MakeXYWH(640, 918, 420, 260), P('#07040A')); homem(c, 850, 930, 165); poeira(c, t, 40)
def dez(c, t, y, seed, amp, x0, v, h, trem=0., cor='#08040A', n=10, gap=92, a=1.):
    for i in range(n):
        x = x0 + i * gap + v * t; r = math.sin(t * 47 + i * 2.1) * trem; homem(c, x + r, yduna(x, y, seed, amp) + 6, h * (1 + .06 * math.sin(i * 5.3)), cor, a, t * 5.2 + i * 1.7, 1 if v >= 0 else -1, i % 3 == 0)
def c2(c, t, d):
    k = tk(2); e = ts(2, 1) - .1; g = tk(2, 1); video(c, 'v_nuvem', t, z=1.12 + .02 * t); sob = cub(pr(t, e - .6, 1.8)); sob > 0 and gig(c, 1390, 2050 - 560 * sob, 1300, t, pr(t, g, .5), esc=.86, corte=.9, sombra=0)
    duna(c, 850, '#1A0A12', 1.2, 46); dez(c, t, 850, 1.2, 46, 300 if t < 99 else 0, 34, 176, 3.2 * pr(t, k - .3, .5)); duna(c, 985, '#0B0408', 3.4, 40); shade(c, 'l', .55, k=.6); poeira(c, t, 40)
    if t < e: dz(c, t, 2, 0, 110, 70, 112, 1500, ate=k - .25); q = math.sin(t * 53) * 5 * (1 - pr(t, k + .7, .5)); pal(c, L('SHAKING', 'TREMENDO'), 116 + q, 330, 270, 1500, t, k, sai=e - .3)
    else: peq(c, L('we saw the', 'nós vimos os'), 122, 200, t, ts(2, 1) + .2, 74, 300, fam='G'); pal(c, L('GIANTS', 'GIGANTES'), 112, 420, 270, 1000, t, g, foil=True)
def c3(c, t, d):
    e = ts(3, 1) - .12; k = tk(3)
    if t < e:
        fundo(c, 'vinho', t, 1.12); arcos(c, 960, 540, 470, t, GOLD, .4, p=expo(pr(t, .1, 1))); n = conta(0, 2000, pr(t, .1, max(1.2, kw(3, 'thousand', 'mil') - .2))); text(c, mil(n), 960, 690, 500 * (1 + .012 * t), 900, IVORY, 'c', -.05, sh=1, foil=True, mode='none')
        peq(c, L('more than', 'mais de'), 960, 270, t, OFF[3], 66, 300, al='c'); peq(c, L('YEARS OF ANSWERS', 'ANOS DE RESPOSTAS'), 960, 880, t, kw(3, 'two', 'dois'), 66, 800, al='c', tr=.06); return
    u = t - e; video(c, 'v_nuvem2', u, z=1.15); escurece(c, .35, '#0A0620'); z = 1 + .035 * u; c.save(); c.translate(960, 700); c.scale(z, z); c.translate(-960, -700); q = expo(pr(u, .1, 1.1)); B = 5 * math.sin(t * .9)
    est(c, 'x_goya', 1190 + B, 548 + 180 * (1 - q) + B, 560, esp=True, sombra=0); arca(c, 1150, 900, .92, t); c.restore(); agua(c, t, 955, .1); chuva(c, t, .8); shade(c, 'l', .75, k=.55); dz(c, t, 3, 1, 110, 90, 92, 800, ate=k - .2); peq(c, L('riding on the', 'montado no'), 122, 330, t, k - .25, 66, 300); pal(c, L('ROOF', 'TETO'), 112, 560, 270, 610, t, k + .1); peq(c, L('of the ark', 'da arca'), 122, 660, t, kw(3, 'ark', 'arca') - .15, 84, 500, FOIL, fam='G')
def pagina(c, x, y, w, h, rot, t, falta=0., n=11, seed=7, luz=VERM):
    c.save(); c.translate(x, y); c.rotate(rot); c.translate(-w / 2, -h / 2); b = torn(w, h, seed, 7); c.save(); c.translate(18, 28); c.drawPath(b, P('#0A0304', .6, 0, 24)); c.restore(); c.save(); c.clipPath(b, True); cover(c, img('f_papel'), (-10, -10, w + 10, h + 10)); c.drawRect(skia.Rect.MakeWH(w, h), P('#8E5A20', 1, shader=rad((w / 2, h / 2), w * .75, [('#8E5A20', 0), ('#8E5A20', .32)])))
    g = (h - 150) / n; m = n // 2; barras(c, 76, 84, w - 150, n, g, '#2A0F08', seed, g * .34, .82, () if falta <= 0 else (m,))
    if falta > 0: yy = 84 + m * g - g * .30; f = torn(w - 110, g * .98, 21, 5); c.save(); c.translate(52, yy); c.clipPath(f, True); cover(c, img('f_vermelho'), (-60, -200, w, 400)); c.drawPath(f, P(INK, .75, 18, 9)); c.restore()
    c.restore()
    if 0 < falta < 1: q = cub(falta); c.save(); c.translate(52 + 160 * q, 84 + m * g - g * .30 + 700 * q); c.rotate(24 * q); f = torn(w - 110, g * .98, 21, 5); c.save(); c.clipPath(f, True); cover(c, img('f_papel'), (0, 0, w - 110, g)); c.restore(); barras(c, 24, g * .3, w - 150, 1, g, '#2A0F08', 31, g * .34, .82); c.restore()
    c.restore()
def c4(c, t, d):
    e = ts(4, 1) - .1; k = tk(4); fundo(c, 'oxido', t, 1.1); shade(c, 'l', .7); pagina(c, 1370, 560, 800, 1000, 4 - .5 * t, t, pr(t, k, 1.3)); 
    if t < e: dz(c, t, 4, 0, 110, 150, 112, 860, ate=k - .2); pal(c, L('MISSING', 'FALTA'), 110, 640, 230, 740, t, k, color=VERM, sai=e - .25); peq(c, L('a line', 'uma linha'), 120, 760, t, k + .35, 84, 300, sai=e - .25)
    else:
        a, b = kw(4, 'new', 'novos'), kw(4, 'old', 'antigos'); q = expo(pr(t, a + .3, max(.5, b - a))); c.drawLine(160, 470, 160, 470 + 270 * q, P(GOLD, .95, 7)); peq(c, L('NEW GIANTS', 'GIGANTES NOVOS'), 120, 420, t, a - .2, L(82, 70), 900); peq(c, L('OLD GIANTS', 'GIGANTES ANTIGOS'), 120, 840, t, b - .2, L(82, 70), 900, GOLD); peq(c, L('the line that ties them', 'a linha que liga os dois'), 210, 620, t, a + .1, 52, 400, fam='G')
def c5(c, t, d):
    a, b, e = tk(5), ts(5, 3), ts(5, 4) - .1; k = tk(5, 1); fundo(c, 'vinho', t, 1.12); v = cub(pr(t, kw(5, 'forty-five', 'quarenta', 1 if LANG == 'pt' else 0), 1.6)); glow(c, 1400, 480, 720, '#C8501E', .5)
    x = 1400 - 12 * t; est(c, 'h_busto', x, 1420, 1330, 1 - v, corte=.93); v > 0 and est(c, 'h_velho', x + 20, 1680, 1560, v, corte=.80); shade(c, 'l', .85, k=.65); poeira(c, t)
    if t < a - .15: dz(c, t, 5, 0, 120, 190, 118, 900); dz(c, t, 5, 1, 120, 300, 118, 900)
    elif t < e:
        n = conta(40, 85, pr(t, kw(5, 'forty-five', 'quarenta', 1 if LANG == 'pt' else 0), 1.5)); q = back(pr(t, a - .07, .42)); text(c, str(n), 100, 720, 640 * mix(1.5, 1, cl(q)), 900, IVORY, tr=-.05, a=cl(q * 2), sh=1, foil=n > 40, mode='none'); peq(c, L('he was', 'ele tinha'), 128, 230, t, ts(5, 2), 66, 300, sai=b); peq(c, L('he waited 45 years', 'esperou 45 anos'), 128, 230, t, b + .1, 66, 400)
    else: peq(c, L('to go', 'para'), 128, 420, t, ts(5, 4), 96, 300); pal(c, L('BACK', 'VOLTAR'), 112, 700, 360, 900, t, k, foil=True); peq(c, L('for them', 'lá'), 128, 830, t, kw(5, 'for', 'lá'), 110, 700)
def titulo_(c, t, t0, k, solo=False):
    """cartela do título; volta na cena 78"""
    fundo(c, 'brasa', t, 1.12); shade(c, 't', .5, '#3A0A06', .6); gig(c, 960, 1900 - 10 * t, 1500, t, pr(t, k + .1, .5), esc=.18, corte=.8); agua(c, t, 945, .3); escurece(c, .22)
def c6(c, t, d):
    e = ts(6, 1) - .12; k = tk(6)
    if t < e:
        video(c, 'v_mar2', t + 2, z=1.1); chuva(c, t, .6); shade(c, 'b', .4); pal(c, L('THE FLOOD', 'O DILÚVIO'), 960, 470, 330, 1700, t, kw(6, 'flood', 'dilúvio'), 'c', sh=1.1); peq(c, L('KILLED THE', 'MATOU OS'), 960, 610, t, kw(6, 'killed', 'matou'), 84, 300, al='c', tr=.1); pal(c, L('GIANTS', 'GIGANTES'), 960, 870, 330, 1700, t, kw(6, 'giants', 'gigantes'), 'c', sh=1.1, foil=True); return
    titulo_(c, t - e, 0, k - e); peq(c, L('SO WHY DID THEY', 'ENTÃO POR QUE ELES'), 960, 200, t, ts(6, 1), 74, 500, al='c', tr=.08); pal(c, L('COME BACK?', 'VOLTARAM?'), 960, 450, 360, 1760, t, k, 'c', sh=1.2)
def c7(c, t, d):
    e = tk(7) - .55
    if t < e: capa(c, t, 1, L('AFTER', 'E TAMBÉM'), L('THAT', 'DEPOIS'), L('Genesis 6:4', 'Gênesis 6:4'), 'brasa', '#1A0708', ('h_profeta', 1700, 1290, 1000)); return
    u = t - e; fundo(c, 'noite', t, 1.12); y = mix(-80, 760, cl(u / .8) ** 2); f = pr(t, e + .8, 1.4); s = skia.Path(); s.moveTo(1360, y - 70); s.cubicTo(1372, y - 20, 1396, y, 1396, y + 26); s.cubicTo(1396, y + 74, 1324, y + 74, 1324, y + 26); s.cubicTo(1324, y, 1348, y - 20, 1360, y - 70)
    if f <= 0: c.drawPath(s, P('#7FA0FF', 1, shader=lin((1320, y - 70), (1400, y + 70), ['#D8E2FF', '#2D4BD0'])))
    for j in range(4): q = cl(f * 1.6 - j * .2); q > 0 and c.drawOval(skia.Rect.MakeLTRB(1360 - 460 * expo(q), 830 - 110 * expo(q), 1360 + 460 * expo(q), 830 + 110 * expo(q)), P('#7FA0FF', .8 * (1 - q), 4))
    chuva(c, t, .9 * pr(t, e + 1.3, .8)); pal(c, L('BEFORE', 'ANTES'), 120, 560, 270, 1000, t, tk(7)); peq(c, L('the first drop of rain', 'da primeira gota de chuva'), 130, 680, t, kw(7, 'first', 'primeira') - .2, 72, 400, FOIL, fam='G')
def c8(c, t, d):
    fundo(c, 'papel', t, 1.12); arcos(c, 1560, 540, 430, t, '#8E1A12', .35); verso(c, t, 8, 0, len(VOZ[8]['words']), 250, 340, 122, 1380); fonte(c, t, L('GENESIS 6:4', 'GÊNESIS 6:4'), 'B', 250, 950)
def c9(c, t, d):
    k = tk(9); fundo(c, 'noite', t, 1.15); peq(c, L('After', 'Depois do'), 960, L(330, 215), t, OFF[9], 110, 300, al='c'); pal(c, L('WHAT?', 'QUÊ?'), 960, 760, 560, 1700, t, k, 'c', sh=1); poeira(c, t, 30)
def c10(c, t, d):
    a, b = ts(10, 1), ts(10, 2); fundo(c, 'vinho', t, 1.12); shade(c, 'l', .75, k=.6); y0, g = 118, 65; desce = cub(pr(t, b, max(.9, tk(10) - b))); at = desce * 13
    for v in range(14):
        y = y0 + v * g; q = expo(pr(t, .1 + v * .04, .5)); on = v <= at + .02 and (t > b or v == 0); fl = v == 13 and desce > .98; r = skia.Rect.MakeXYWH(1010, y - 40, 780 * q, 52); c.drawRect(r, P(GOLD if fl else VERM if v == 0 else IVORY, 1 if fl or v == 0 else .28 if on else .10)); text(c, f'6:{v + 4}', 985, y, 34, 800 if on else 500, GOLD if on else IVORY, 'r', a=q * (1 if on else .5))
        s = L('AND ALSO AFTER THAT', 'E TAMBÉM DEPOIS') if v == 0 else L('A FLOOD OF WATERS', 'UM DILÚVIO DE ÁGUAS') if v == 13 else ''
        if s and (v == 0 or fl): text(c, s, 1034, y - 3, 34, 900, IVORY if v == 0 else INK, tr=.04, p=1 if v == 0 else pr(t, tk(10) - .1, .4))
    if t > b: yy = y0 + at * g - 14; glow(c, 1400, yy, 460, '#FFB347', .4); c.drawCircle(860, yy, 13, P(GOLD)); c.drawLine(860, y0 - 14, 860, yy, P(GOLD, .8, 4))
    dz(c, t, 10, 0, 110, 330, 110, 720); dz(c, t, 10, 1, 110, 300, 104, 720); t > b - .1 and (text(c, str(max(1, conta(0, 13, desce)) if desce < 1 else 13), 100, 640, 420, 900, IVORY, tr=-.05, sh=1, foil=True, mode='none', a=pr(t, b, .2)), peq(c, L('verses later', 'versículos adiante'), 116, 760, t, tk(10) - .4, 72, 400, fam='G'))
def c11(c, t, d):
    e = ts(11, 1) - .12; k, z = tk(11), tk(11, 1); m = 960 - 960 * 0; ab = expo(pr(t, 0, .8)); on = cub(pr(t, e, .7)); fundo(c, 'areia', t, 1.12); c.drawRect(skia.Rect.MakeWH(960, H), P('#3A1206', .55 * on + .12)); r = np.random.default_rng(8).random((90, 3)); f = pr(t, k - .6, 2.2)
    for i, q in enumerate(r):
        o = back(cl(f * 3 - i / 45)); o > 0 and homem(c, 60 + q[0] * 840, 700 + q[1] * 330, (62 + 60 * q[1]) * o, '#2A0F08', .95, caj=i % 4 == 0)
    peq(c, L('maybe', 'talvez'), 90, 190, t, OFF[11], 58, 400, '#2A0F08' if on < .5 else IVORY, sh=0, fam='G'); pal(c, L('MORE WERE BORN', 'NASCERAM MAIS'), 84, 330, 130, 800, t, k, color='#2A0F08' if on < .5 else IVORY, sh=0)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(1920 - 960 * ab, 0, W, H)); video(c, 'v_nuvem', t, z=1.2); gig(c, 1440, 1960 - 420 * cub(pr(t, e, 2.2)), 1120, t, pr(t, z - .1, .5), esc=.6 - .3 * on); agua(c, t, 860, .25); shade(c, 't', .8, k=.38); escurece(c, .72 * (1 - on)); c.restore(); c.drawLine(1920 - 960 * ab, 0, 1920 - 960 * ab, H, P(IVORY, .9, 5))
    peq(c, L('or maybe', 'ou talvez'), 1010, 190, t, e + .12, 58, 400, fam='G'); pal(c, L('NOT OVER', 'NÃO ACABOU'), 1004, 330, 170, 830, t, z, foil=True)
def c12(c, t, d):
    e = ts(12, 1) - .12; k = tk(12)
    if t < e: pint(c, 'noe', t, 1.2, .05, .5, .45); chuva(c, t, .8); shade(c, 'b', .9, k=.6); dz(c, t, 12, 0, 120, 120, 120, 1500, ate=k - .2); pal(c, L('NO ROOM', 'SEM BRECHA'), 116, 900, 300, 1680, t, k, sh=1.2); return
    u = t - e; fundo(c, 'papel', t, 1.12); a, b = SEG[12][1]; verso(c, u + e, 12, a, b, 250, 300, 104, 1420, hot={a + j for j in range(b - a) if VOZ[12]['words'][a + j][2].lower().strip('",.') in ('noah', 'alive', 'noé', 'somente')}); fonte(c, u, L('GENESIS 7:23', 'GÊNESIS 7:23'), 'B', 250, 760); agua(c, t, 1100 - 300 * cub(pr(u, .2, max(2., d - e))), .1)
def c13(c, t, d):
    e = ts(13, 1) - .1; k = tk(13)
    if t < e:
        fundo(c, 'areia', t, 1.12); shade(c, 'b', .5, '#3A1206', .5)
        for i in range(8): q = back(pr(t, OFF[13] + i * .07, .35)); q > 0 and homem(c, 330 + i * 180, 800, 330 * q, '#2A0F08', caj=i == 0, lado=1 if i < 4 else -1)
        pal(c, L('8 PEOPLE', '8 PESSOAS'), 960, 330, 230, 1500, t, OFF[13] + .05, 'c', '#2A0F08', sh=0); peq(c, L('came out', 'saíram'), 960, 940, t, kw(13, 'came', 'saíram'), 84, 400, IVORY, 'c', 'G'); return
    fundo(c, 'noite', t, 1.12); z = 960 * mix(1.5, 1, expo(pr(t, k - .05, .35))) * (1 + .015 * (t - k)); t > k - .07 and text(c, '0', 960, 860, z, 900, IVORY, 'c', sh=1, mode='none', foil=True); pal(c, L('GIANTS', 'GIGANTES'), 960, 600, 210, 1240, t, kw(13, 'giants', 'gigantes'), 'c', sh=1.6)
def c14(c, t, d):
    e = ts(14, 1) - .15; k = tk(14)
    if t < e: fundo(c, 'papel', t, 1.12); x = 960; q = cub(pr(t, .1, 1.1)); peq(c, L('And then you turn to', 'E aí você abre'), 960, 330, t, OFF[14], 70, 400, '#2A0F08', 'c', 'G', sh=0); pal(c, L('NUMBERS', 'NÚMEROS'), 960, 590, 290, 1500, t, kw(14, 'numbers', 'números'), 'c', '#2A0F08', sh=0); pal(c, '13', 960, 940, 380, 900, t, kw(14, 'thirteen', 'treze'), 'c', VERM, sh=0); return
    u = t - e; fundo(c, 'vermelho', t, 1.15); q = expo(pr(u, 0, .7)); z = 1 + .03 * u; rays(c, 960, 520, 500, 1500, 96, t, FOIL, .35 * q); gig(c, 960, 1990 + 300 * (1 - q), 1900 * z, t, pr(t, k, .35), corte=.95); shade(c, 'b', .95, '#2A0406', .62); peq(c, L('and there', 'e lá'), 960, 800, t, ts(14, 1), 72, 300, al='c'); pal(c, L('THEY ARE', 'ESTÃO ELES'), 960, 1000, 220, 1600, t, k - .1, 'c', sh=1.2)
CENAS1 = [c0, c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14]
