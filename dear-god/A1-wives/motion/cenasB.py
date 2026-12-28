from base2 import *
from cenasA import fill_r, PA
import base2
# ═════════ IV · THE BLAME
def c40(c, t, d):
    capa(c, t, 4, L('THE', 'A'), L('BLAME', 'CULPA'), L('So whose fault was it?', 'Então, de quem foi?'), 'vinho', '#0D0405', ('m_severa', 1680, 1240, 980))
def c41(c, t, d):
    a, b = ts(41, 1) - .1, ts(41, 2) - .1; k = tk(41); fundo(c, 'papel', t, 1.1); est(c, 'm_retrato', 1540, 1420, 1300, sombra=.6)
    if t < a: dz(c, t, 41, 0, 130, 300, 140, 940, color='#2A0A08', sh=0); return
    s = L('TESTAMENT OF REUBEN', 'TESTAMENTO DE RÚBEN'); q = expo(pr(t, a, .6)); c.drawRect(skia.Rect.MakeXYWH(0, 130, 1130 * q, 130), P('#2A0A08')); text(c, s, 130, 218, fit(s, 74, 800, .03, 950), 800, IVORY, tr=.03, p=pr(t, a + .15, .5)); peq(c, L('ch. 5 · later than Enoch', 'cap. 5 · posterior a Enoque'), 134, 330, t, a + .4, 50, 500, '#2A0A08', fam='G', sh=0)
    if t > b: peq(c, L('the women', 'as mulheres'), 130, 560, t, b + .1, 84, 300, '#2A0A08', sh=0); q = back(pr(t, k - .05, .4)); s = L('SEDUCED', 'SEDUZIRAM'); z = fit(s, 220, 900, -.04, 1020); q > 0 and c.drawRect(skia.Rect.MakeXYWH(104, 772 - z * .82, (measure(s, z, 900, -.04) + 56) * cl(q), z * 1.0), P(VERM)); pal(c, s, 130, 772, 220, 1020, t, k, sh=0); peq(c, L('the Watchers', 'os Vigilantes'), 130, 890, t, k + .5, 84, 300, '#2A0A08', sh=0)
def c42(c, t, d):
    T3 = [ts(42, 1), ts(42, 2), ts(42, 3)]; e = ts(42, 4) - .15
    if t < T3[0] - .15: fundo(c, 'noite', t, 1.1); dz(c, t, 42, 0, 960, 400, 170, 1600, 'c'); return
    if t < e:
        fundo(c, 'oxido', t, 1.12); fill(c, INK, .35); X = (330, 960, 1590); N_ = L([('MOUNTAIN', '200 angels meet'), ('SIN', 'they admit it'), ('OATH', 'they swear anyway')], [('MONTE', '200 anjos se reúnem'), ('PECADO', 'eles admitem'), ('JURAMENTO', 'juram mesmo assim')]); g = sum(pr(t, T3[j], .7) for j in (1, 2)) / 2; c.drawLine(330, 480, 330 + 1260 * g, 480, P(GOLD, .9, 6))
        for j, (s, u) in enumerate(N_):
            q = back(pr(t, T3[j] - .05, .45)); at = cl(q) * (1 - (cub(pr(t, T3[j + 1] - .1, .4)) if j < 2 else 0)); r = 96 * q * (1 + .18 * at)
            if q <= 0: continue
            c.drawCircle(X[j], 480, r, P(VERM if at > .3 else INK)); c.drawCircle(X[j], 480, r, P(GOLD, 1, 5)); text(c, str(j + 1), X[j], 522, 118 * cl(q), 900, IVORY, 'c', mode='none'); text(c, s, X[j], 740, fit(s, 118, 900, -.03, 540), mix(400, 900, at), IVORY, 'c', -.03, a=cl(q * 2) * mix(.6, 1, at), sh=1, mode='none'); text(c, u, X[j], 815, 46, 400, FOIL, 'c', a=cl(q * 2) * mix(.6, 1, at), fam='G', mode='none')
        return
    u = t - e; k = tk(42); f = ts(42, 5); fundo(c, 'vermelho', t, 1.12); z = 1 + .12 * cub(pr(t, f - .1, .6)); est(c, 'm_rosto', 1330, 1700 * mix(1, 1.05, z - 1), 1700 * z); shade(c, 'l', .6, '#5A0A08', .7); dz(c, t, 42, 4, 130, 220, 104, 900, sh=1); pal(c, L('LOOKED', 'APARÊNCIA'), 118, 860, 290, 1000, t, k, sh=1.1); peq(c, L('how the women', 'a'), 128, 620, t, f, 80, 300, sh=1); risco(c, 1330, 640, 400, 440, pr(t, k, .8), 3, IVORY, 10)
def c43(c, t, d):
    e = ts(43, 1); k = tk(43); fundo(c, 'indigo', t, 1.12); shade(c, 'l', .85, k=.9); 
    if t < e - .15: est(c, 'g_barba', 1470, 1300, 1080); dz(c, t, 43, 0, 130, 160, 100, 1000); selo(c, 'E', 136, 960, pr(t, .4, .5), s=1.2); return
    s = L('SHE TEMPTED YOU', 'ELA TENTOU VOCÊ'); z = fit(s, 230, 900, -.04, 1640); p = pr(t, te(43, 1) - .28, .35); text(c, s, 960, 620, z, mix(300, 900, cub(pr(t, e, .8))), IVORY, 'c', -.04, a=(1 - .55 * cub(p)) * pr(t, e - .1, .2), sh=.8, mode='none'); w = measure(s, z, 900, -.04); corta(c, 960 - w / 2 - 40, 960 + w / 2 + 40, 560, p, w=26); peq(c, L('he never says', 'ele nunca diz'), 960, 330, t, e - .1, 70, al='c')
def c44(c, t, d):
    k = tk(44); pint(c, 'expulsa', t, 1.15, .02, .5, .22, 0, .01); fill(c, INK, .45); shade(c, 'l', .7, k=.8); q = L('ye', 'vocês'); a, b = SEG[44][1]; pal(c, L('YE', 'VOCÊS'), 1810, 860, L(520, 330), 640, t, k, 'r', VERM, .9, a=.92); verso(c, t, 44, a, b, 130, 330, 104, 1000, IVORY, hot=set()); fonte(c, t, L('1 ENOCH 15:3', '1 ENOQUE 15:3'), 'E', 130, 960, IVORY)
def c45(c, t, d):
    j = sum(t >= ts(45, n) - .1 for n in range(3)) - 1; j = max(0, j); u = t - ts(45, j); fundo(c, ('vinho', 'brasa', 'vermelho')[j], t + j * 5, 1.12); s = L('YOU', 'VOCÊS'); est(c, ('a_perfil', 'a_cabelo', 'g_barba')[j], (1420, 520, 960)[j], (1300, 1560, 1950)[j], (1150, 1500, 2050)[j] * (1 + .03 * u), sombra=.5, esp=j == 1); shade(c, 'b', .8, '#2A0806', .5); z = (L(420, 270), L(560, 360), L(760, 470))[j]; X = (110, 1810, 960)[j]; pal(c, s, X, (700, 720, 800)[j], z, 1760, t, ts(45, j), 'lrc'[j], sh=1)
    peq(c, L(('left', 'lay down with them', 'did this'), ('deixaram', 'se deitaram com elas', 'fizeram isso'))[j], (128, 1800, 960)[j], (850, 870, 960)[j], t, ts(45, j) + .35, 100, 300, al='lrc'[j], sh=1)
def c46(c, t, d):
    a, b = ts(46, 1) - .15, ts(46, 2)
    if t < a: fundo(c, 'brasa', t, 1.12); k = tk(46); est(c, 'g_colosso', 1420, 1700, 1650, corte=.84, escuro=.2); shade(c, 'l', .7, k=.7); dz(c, t, 46, 0, 130, 180, 92, 900, key=IVORY, ate=k - .1); pal(c, L('POWER', 'PODER'), 118, 760, 380, 1300, t, k, sh=1); peq(c, L('the ones who had the', 'quem tinha o'), 130, 440, t, k - .05, 70, 300, sh=1)
    else: u = t - a; fundo(c, 'noite', t, 1.12); glow(c, 1450, 300, 900, '#FFB766', .14 + .16 * pr(t, b, 1.2)); papel(c, 'chora', 1470, 540, 660, 900, 3 - .3 * u, pr(t, a + .05, .6), 51, 1.04 + .01 * u, .5, .4); poeira(c, t, 40, a=.5); dz(c, t, 46, 1, 130, 190, 96, 980); dz(c, t, 46, 2, 130, 330, 116, 1000, ate=99)
# ═════════ V · ONE LINE
def c47(c, t, d):
    capa(c, t, 5, L('ONE', 'UMA'), L('LINE', 'LINHA'), L('1 Enoch 19:2', '1 Enoque 19:2'), 'oxido', '#0B0608', None); papel(c, 'folha1', 1700, 580, 340, 480, 5 - .5 * t, pr(t, .3, .6), 21, 1.2, .5, .3); q = pr(t, .8, 1.2); c.save(); c.translate(1700, 620); c.rotate(5 - .5 * t); rule(c, -130, 130, 0, q, VERM, 9); c.restore()
def c48(c, t, d):
    e = ts(48, 1) - .15; f = ts(48, 5) - .1; video(c, 'v_vulcao', t, z=1.2 + .03 * t, fx=.5, fy=.7); 
    if t < e: shade(c, 'b', .6); dz(c, t, 48, 0, 960, 330, 124, 1500, 'c', sh=1)
    elif t < f:
        N_ = L(['SKY', 'GROUND', 'WATER', 'BIRDS'], ['CÉU', 'CHÃO', 'ÁGUA', 'PÁSSAROS'])
        for j, s in enumerate(N_):
            t0 = ts(48, 1 + j); X = 150 + (j % 2) * 860; Y = 420 + (j // 2) * 330; z = fit(s, 190, 900, -.04, 760); p = pr(t, t0 + .12, .35); q = pr(t, e + j * .06, .3); text(c, s, X, Y, z, mix(900, 200, cub(p)), IVORY, tr=-.04, a=q * mix(1, .30, cub(p)), sh=.9, mode='none'); corta(c, X - 20, X + measure(s, z, 900, -.04) + 20, Y - z * .30, p, w=14)
    else: fill(c, '#000000', .5); pal(c, L('PRISON', 'PRISÃO'), 960, 690, 420, 1720, t, tk(48), 'c', sh=1); q = expo(pr(t, tk(48) + .1, .8)); [c.drawLine(120 + i * 240, H * (1 - q), 120 + i * 240, H, P(IVORY, .20, 16)) for i in range(8)]
def c49(c, t, d):
    k = tk(49); fundo(c, 'noite', t, 1.12); papel(c, 'miguel', 1430, 540, 700, 960, 3 - .4 * t, pr(t, .02, .6), 31, 1.05 + .012 * t, .5, .2); peq(c, L('the angel', 'o anjo'), 130, 250, t, .1, 60, 300, sai=ts(49, 1) - .1); pal(c, 'URIEL', 122, 460, 250, 900, t, kw(49, 'uriel', 'uriel'), sai=ts(49, 1) - .1); dz(c, t, 49, 1, 110, 130, 104, 900, ate=99); selo(c, 'E', 116, 975, pr(t, .5, .5), s=1.2)
def c50(c, t, d):
    fill(c, '#060304'); glow(c, 960, 600, 700, '#C8641E', .10); peq(c, L('And then he adds', 'E então acrescenta'), 960, 440, t, .1, 76, 300, al='c'); pal(c, L('ONE SENTENCE', 'UMA FRASE'), 960, 640, 230, 1500, t, kw(50, 'one', 'uma'), 'c', w0=900, w1=200, sh=0, tr=-.02); b = (t * 1.7) % 1 < .55; b and t > d - 1.7 and rule(c, 940, 980, 760, 1, GOLD, 8)
def c51(c, t, d):
    f = ts(51, 1) - .08
    if t < f: fundo(c, 'papel', t, 1.1); a, b = SEG[51][0]; verso(c, t, 51, a, b, 190, 370, 120, 1500, hot=set()); fonte(c, t, L('1 ENOCH 19:2 · GREEK TEXT', '1 ENOQUE 19:2 · TEXTO GREGO'), 'E', 190, 960); return
    u = t - f; fundo(c, 'vermelho', t, 1.12); q = expo(pr(u, 0, .6)); s = L('SIRENS', 'SEREIAS'); z = fit(s, 600, 900, -.05, 1800) * mix(1.5, 1 + .012 * u, q); rays(c, 960, 480, 420, 1300, 84, t, FOIL, .35 * q); text(c, s, 960, 520, z, 900, IVORY, 'c', -.05, sh=.7, mode='none', a=cl(q * 3)); est(c, 's_espelho', 960, 1440 + 160 * (1 - q), 1130 * (1 + .015 * u)); poeira(c, t, 60)
def cauda(c, x, y, s, p, h):
    q = skia.Path(); q.moveTo(-150, 330); q.cubicTo(-120, 90, 60, 120, 40, -90); q.cubicTo(-40, -170, -150, -190, -230, -160); q.cubicTo(-180, -260, -40, -260, 50, -170); q.cubicTo(120, -270, 260, -290, 320, -200); q.cubicTo(230, -210, 140, -170, 100, -90); q.cubicTo(150, 160, 120, 160, 130, 330)
    c.save(); c.translate(x, y); c.scale(s, s); c.drawPath(trim(q, expo(p)), P(h, 1, 11)); 
    for r_ in range(5):
        for k in range(3): X, Y = -40 + k * 62 - r_ * 4 + 20 * (r_ % 2), -10 + r_ * 66; a = pr(p, .4 + .06 * r_, .3); a and c.drawArc(skia.Rect.MakeXYWH(X - 28, Y - 28, 56, 56), 10, 160 * a, False, P(h, .7, 6))
    for k in range(3):
        w = skia.Path(); w.moveTo(-430, 330 + k * 46)
        for i in range(1, 60): w.lineTo(-430 + i * 15, 330 + k * 46 + 14 * math.sin(i * .55 + k * 1.3))
        c.drawPath(trim(w, pr(p, k * .1, .7)), P(h, .9 - .25 * k, 8))
    c.restore()
def c52(c, t, d):
    e, f = ts(52, 1) - .12, ts(52, 2) - .05
    if t < e: fundo(c, 'noite', t, 1.12); pal(c, L('SIRENS', 'SEREIAS'), 960, 650, 380, 1700, t, tk(52), 'c'); return
    fundo(c, 'indigo', t, 1.12); shade(c, 'l', .8, k=.8); x = 14 * math.sin(t * 60) * (1 - pr(t, f, .4)) if t > f else 0; c.save(); c.translate(x, 0); cauda(c, 1390, 470, 1.25, pr(t, e + .2, 1.5), FOIL); dz(c, t, 52, 1, 130, 230, 116, 860, ate=f - .1); q = pr(t, f, .25); corta(c, 1010, 1790, 640, q, w=34); q > .5 and (c.save(), c.translate(1400, 500), c.rotate(74), c.translate(-1400, -500), corta(c, 1010, 1790, 500, pr(t, f + .16, .25), w=34), c.restore()); pal(c, L("DON'T.", 'ESQUEÇA.'), 118, 660, 330, 880, t, f, color=VERM, sh=1); c.restore()
def c53(c, t, d):
    e = ts(53, 1) - .12; k, h = tk(53, 0), tk(53, 1)
    if t < e:
        fundo(c, 'areia', t, 1.12); est(c, 's_sereia', 1010, 900, 760 * (1 + .012 * t)); w_ = kw(53, 'woman', 'mulher'); peq(c, L('ANCIENT GREECE', 'GRÉCIA ANTIGA'), 110, 150, t, .2, 44, 800, '#5A1408', tr=.14, sh=0)
        for t0, s, x, y, X, Y, al in ((w_, L('WOMAN', 'MULHER'), 1345, 250, 1450, 250, 'l'), (k, L('BIRD', 'PÁSSARO'), 760, 700, 540, 560, 'r')):
            q = expo(pr(t, t0 - .05, .5)); q > 0 and (c.drawCircle(x, y, 13 * q, P(VERM)), c.drawLine(x, y, mix(x, X, q), mix(y, Y, q), P(VERM, 1, 5))); pal(c, s, X + (24 if al == 'l' else -24), Y + 45, 130, 340 if al == 'l' else 420, t, t0, al, '#7E1210', sh=.15)
    else: u = t - e; video(c, 'v_mar', u, z=1.1 + .02 * u); shade(c, 'b', .7, k=.6); est(c, 's_ave', 1500, 1180, 900 * (1 + .01 * u), escuro=.35); dz(c, t, 53, 1, 130, 200, 108, 1050, ate=h - .5, sh=1); peq(c, L('they never go', 'nunca voltam para'), 130, 470, t, h - .4, 80, 300, sh=1); pal(c, L('HOME', 'CASA'), 120, 780, 370, 1150, t, h, w0=900, w1=250, tr=-.02)
def c54(c, t, d):
    a, b = ts(54, 1) - .1, ts(54, 2) - .12; k = tk(54)
    if t < a: fundo(c, 'vinho', t, 1.12); est(c, 's_ave', 960, 1560, 1500 * (1 + .02 * t), escuro=.25); shade(c, 'b', .8, k=.6); dz(c, t, 54, 0, 960, 90, 88, 1500, 'c', ate=k - .1, sh=1); pal(c, L('MONSTERS', 'MONSTROS'), 960, 800, 360, 1780, t, k, 'c', VERM, 1.2)
    elif t < b: video(c, 'v_mar', t, z=1.3); fill(c, '#1A0408', .45); est(c, 's_ave', 1480, 1300, 1150, escuro=.6); dz(c, t, 54, 1, 130, 260, 132, 1000, sh=1)
    else: u = t - b; cover(c, quadro('v_mar', 60), (0, 0, W, H), 1.3); c.drawRect(skia.Rect.MakeWH(W, H), P('#808080', 1, blend=skia.BlendMode.kSaturation)); fill(c, INK, .35); k2 = tk(54, 1); [c.drawRoundRect(skia.Rect.MakeXYWH(890 + i * 90, 250, 50, 180), 8, 8, P(IVORY, cl(pr(t, k2 - .1, .2)))) for i in (0, 1)]; dz(c, t, 54, 2, 960, 470, 130, 1500, 'c', ate=99, sh=1)
def c55(c, t, d):
    a, b = ts(55, 1) - .12, ts(55, 2) - .12
    if t < a: fundo(c, 'brasa', t, 1.12); dz(c, t, 55, 0, 960, 380, 140, 1500, 'c'); return
    fundo(c, 'papel', t, 1.1); u = t - a; h, g = L('HEBREW', 'HEBRAICO'), L('GREEK', 'GREGO'); x = mix(420, 960, cub(pr(t, kw(55, 'greek', 'grego') - .2, .7)))
    c.save(); c.clipRect(skia.Rect.MakeWH(W, 760)); text(c, 'בְּנוֹת יַעֲנָה' if 0 else 'ΣΕΙΡΗΝΕΣ', 960, 560, 300 * (1 + .01 * u), 700, '#7E1210', 'c', .02, fam='GR', p=pr(t, kw(55, 'greek', 'grego') + .1, .8), sh=0); c.restore()
    rule(c, 300, 1620, 640, pr(t, a + .3, 1.2), VERM, 6); peq(c, L('HEBREW BIBLE  >  GREEK', 'BÍBLIA HEBRAICA  >  GREGO'), 960, 190, t, a + .3, 56, 800, '#2A0A08', 'c', tr=.12, sh=0); q = pr(t, tk(55), .5); peq(c, L('“sirens”', '“sereias”'), 960, 790, t, tk(55), 120, 600, '#2A0A08', 'c', fam='G', sh=0)
    if t > b: peq(c, L('not a woman on a rock', 'não uma mulher numa pedra'), 960, 940, t, b + .1, 66, 300, '#2A0A08', 'c', sh=0)
def c56(c, t, d):
    e = ts(56, 1) - .15
    if t < e: u = t; pint(c, 'ruinas', u, 1.1, .025, .2, .6, .02); shade(c, 'r', .85, k=.75); k = tk(56); peq(c, L('ISAIAH 13:21', 'ISAÍAS 13:21'), 1810, 150, t, .2, 46, 800, GOLD, 'r', tr=.1); dz(c, t, 56, 0, 1810, 200, 100, 1050, 'r', sh=1)
    else: fundo(c, 'vinho', t, 1.12); est(c, 'm_pranto', 1400, 1230, 1150 * (1 + .012 * (t - e))); shade(c, 'l', .75, k=.7); peq(c, L('MICAH 1:8', 'MIQUEIAS 1:8'), 130, 150, t, e + .2, 46, 800, GOLD, tr=.1); k = tk(56, 1); peq(c, L('the prophet will', 'o profeta vai'), 130, 400, t, e + .3, 76); pal(c, L('MOURN', 'CHORAR'), 118, 640, 270, 980, t, k, sh=1); peq(c, L('like the daughters of sirens', 'como as filhas das sereias'), 130, 780, t, ts(56, 2), 66, 500, FOIL, fam='G', sh=1)
def c57(c, t, d):
    a, b = SEG[57][1]; fundo(c, 'papel', t, 1.1); est(c, 'm_erodida', 1500, 1240, 1120, sombra=.6); 
    if t < ts(57, 1) - .15: dz(c, t, 57, 0, 130, 300, 124, 1000, color='#2A0A08', sh=0)
    else: verso(c, t, 57, a, b, 150, 400, 106, 880); fonte(c, t, L('1 ENOCH 96:2', '1 ENOQUE 96:2'), 'E', 150, 960, d=ts(57, 1) + .1)
def c58(c, t, d):
    k = tk(58); fundo(c, 'noite', t, 1.12); fill(c, INK, .3); s = L('SINGING', 'CANTANDO'); t0 = kw(58, 'singing', 'cantando'); z = fit(s, 230, 900, -.04, 1300); p = pr(t, t0 + .3, .35); text(c, s, 960, 380, z, mix(900, 500, p), IVORY, 'c', -.04, a=pr(t, .1, .2) * mix(1, .35, p), mode='none', sh=.8); w = measure(s, z, 700, -.04); corta(c, 960 - w / 2 - 40, 960 + w / 2 + 40, 320, p, w=20); s = L('WEEPING', 'CHORANDO'); q = cub(pr(t, k, .8)); text(c, s, 960, 800, fit(s, 330, 200, .02, 1680), 160, FOIL, 'c', .02, a=q, mode='none', sh=.6)
    for i in range(3): u = ((t - k) * .35 + i * .33) % 1; t > k + .4 and c.drawLine(560 + i * 400, 830 + u * 230, 560 + i * 400, 850 + u * 250, P(FOIL, .5 * (1 - u), 3))
def onda(c, t, y, amp, h, a, w=4):
    p = skia.Path()
    for i in range(0, 193): x = i * 10; e = math.exp(-((x - 960) / 520) ** 2); v = y + amp * e * (math.sin(x * .021 - t * 4) * .6 + math.sin(x * .047 + t * 2.7) * .4); (p.lineTo if i else p.moveTo)(x, v)
    c.drawPath(p, P(h, a, w))
def c59(c, t, d):
    e = ts(59, 1) - .12; f = ts(59, 2) - .12; k = tk(59)
    if t < e: fundo(c, 'vinho', t, 1.12); est(c, 's_ave', 1480, 1300, 1150, escuro=.5 + .4 * pr(t, 1.2, 1.5)); dz(c, t, 59, 0, 130, 280, 124, 1000); return
    if t < f: fundo(c, 'indigo', t, 1.12); shade(c, 'l', .85, k=.8); papel(c, 'chora', 1470, 540, 660, 900, -3 + .3 * (t - e), pr(t, e + .02, .6), 53, 1.04 + .01 * (t - e), .5, .4); dz(c, t, 59, 1, 130, 180, 96, 960, sh=1); return
    u = t - f; pint(c, 'ruinas2', u, 1.1, .02, .5, .5); fill(c, INK, .35); q = pr(t, k - .2, .8); [onda(c, t + i * .5, 690, (170 - i * 40) * q, (FOIL, GOLD, VERM)[i], (.95, .5, .5)[i], 5 - i) for i in range(3)]; pal(c, L('THE SOUND', 'O SOM'), 960, 430, 270, 1500, t, k, 'c', sh=1); peq(c, L('of that grief', 'dessa dor'), 960, 545, t, k + .5, 76, 300, al='c', sh=1); peq(c, L('in an empty place', 'num lugar vazio'), 960, 950, t, kw(59, 'in', 'num'), 76, 500, FOIL, 'c', fam='G', sh=1)
def c60(c, t, d):
    a, b = ts(60, 1) - .12, ts(60, 2) - .12
    if t < a: fundo(c, 'noite', t, 1.12); dz(c, t, 60, 0, 960, 380, 150, 1500, 'c'); return
    if t < b: fundo(c, 'oxido', t, 1.12); dz(c, t, 60, 1, 960, 380, 150, 1500, 'c', sh=1); return
    k = tk(60); fundo(c, 'vermelho', t, 1.12); peq(c, L('not every copy says', 'nem toda cópia diz'), 960, 280, t, b + .1, 80, 300, al='c', sh=1); s = L('SIRENS', 'SEREIAS'); z = fit(s, 480, 900, -.03, 1700); fo, xs, tot = glyphs(s, 960, z, 900, -.03, 'c', 'M'); q = pr(t, k - .05, .15); g = max(0, t - k - .45)
    for i, ch in enumerate(s): v = max(0, g - (i * .37 % 1) * .7); c.save(); c.translate(xs[i] + 3 * math.sin(t * 50 + i), 690 + 900 * v * v); c.rotate((-1) ** i * 38 * v); text(c, ch, 0, 0, z, 900, IVORY, sh=.8, a=q, mode='none'); c.restore()
# ═════════ VI · TWO ENDINGS
def c61(c, t, d):
    e = ts(61, 1) - .15; k = tk(61)
    if t < 1.9 and 0: pass
    x = mix(1920, 960, cub(pr(t, e, .6)))
    def g(): fundo(c, 'indigo', t, 1.15); fill(c, INK, .2); X = mix(1330, 480, cub(pr(t, e, .6))); est(c, 's_sereia2', X, 860, 520); shade(c, 'b', .85, k=.5); text(c, 'ΣΕΙΡΗΝΕΣ', X, 300, 130, 700, FOIL, 'c', fam='GR', p=pr(t, k, .6), sh=.6); text(c, L('GREEK', 'GREGO'), X, 1000, 120, 900, IVORY, 'c', p=pr(t, kw(61, 'greek', 'grego') - .1, .5), sh=1)
    janela(c, 0, x, g); t < e and capa_mini(c, t, L('TWO ENDINGS', 'DOIS FINAIS'), L('CHAPTER SIX', 'CAPÍTULO SEIS'))
    if x < W: janela(c, x, W, lambda: (cover(c, img('evangelho'), (960, 0, W, H), 1.15 + .012 * (t - e), .5, .15), shade(c, 'b', .9, k=.5), text(c, L('ETHIOPIC', 'ETÍOPE'), 1440, 1000, 120, 900, IVORY, 'c', p=pr(t, kw(61, "ge'ez", "ge'ez") - .1, .5), sh=1), peq(c, L('the only complete copies', 'as únicas cópias completas'), 1440, 860, t, kw(61, 'only', 'únicas'), 56, 500, FOIL, 'c', fam='G', sh=1))); c.drawLine(x, 0, x, H, P(IVORY, .95, 5))
def capa_mini(c, t, s, n): shade(c, 'l', .8, k=.6); text(c, n, 130, 330, 34, 600, tr=.22, p=pr(t, .1, .5)); a, b = s.split(' '); text(c, a, 126, 480, 150, 200, p=pr(t, .15, .6), tr=-.02); text(c, b, 122, 660, fit(b, 212, 900, -.04, 780), 900, p=pr(t, .25, .6), sh=.9, tr=-.04); rule(c, 130, 430, 740, pr(t, .6, .7), IVORY, 4)
def c62(c, t, d):
    a, f = ts(62, 1) - .12, ts(62, 2) - .05
    if t < a: cover(c, img('evangelho'), (0, 0, W, H), 1.25 + .02 * t, .5, .12); fill(c, INK, .55); dz(c, t, 62, 0, 960, 350, 124, 1500, 'c', sh=1); return
    if t < f: fundo(c, 'papel', t, 1.1); i, j = SEG[62][1]; verso(c, t, 62, i, j, 190, 430, 130, 1500, hot=set()); fonte(c, t, L('1 ENOCH 19:2 · ETHIOPIC TEXT', '1 ENOQUE 19:2 · TEXTO ETÍOPE'), 'E', 190, 960, d=a + .1); return
    u = t - f; fundo(c, 'areia', t, 1.12); q = cub(pr(u, 0, .75)); glow(c, 960, 300, 1100, '#FFE3A8', .5 * q); rays(c, 960, 480, 420, 1300, 84, t, IVORY, .5 * q); s = L('PEACEFUL', 'PACÍFICAS'); text(c, s, 960, 560, fit(s, 420, 900, -.04, 1780) * mix(.94, 1.0 + .008 * u, q), mix(200, 900, q), '#7E1210', 'c', -.04, a=q, sh=.2, shc='#7A3A10', mode='none'); est(c, 'm_ouro', 960, 1460 + 80 * (1 - q), 1020, a=q); poeira(c, t, 70, '#FFF3CB', .7)
def c63(c, t, d):
    a, b = tk(63, 0), tk(63, 1); u = ts(63, 4); fim = cub(pr(t, ts(63, 2) - .1, .6)); q = cub(pr(t, b - .1, .4)); x = mix(1920, 960, q)
    janela(c, 0, x, lambda: (fundo(c, 'vermelho', t, 1.12), est(c, 'm_rosto', x / 2, 1400, 1300, escuro=.35), shade(c, 'b', .8, '#2A0806', .5), pal(c, L('SIRENS', 'SEREIAS'), x / 2, 860, 300, x - 140, t, a, 'c', sh=1)))
    x < W and (janela(c, x, W, lambda: (fundo(c, 'areia', t + 9, 1.12), est(c, 'm_rosto', (x + W) / 2, 1400, 1300, esp=True), shade(c, 'b', .7, '#5A2408', .45), pal(c, L('PEACEFUL', 'PACÍFICAS'), (x + W) / 2, 860, 300, 820, t, b, 'c', FOIL, 1))), c.drawLine(x, 0, x, H, P(IVORY, .95, 5)))
    for n, (s, y) in enumerate(((L('SAME LINE', 'MESMA LINHA'), 130), (L('SAME WOMEN', 'MESMAS MULHERES'), 250), (L('TWO ENDINGS', 'DOIS FINAIS'), 1000))):
        q = back(pr(t, ts(63, 2 + n) - .05, .4))
        if q > 0: z = 64; w = measure(s, z, 800, .06) + 80; c.save(); c.translate(960, y); c.scale(q, q); c.drawRect(skia.Rect.MakeXYWH(-w / 2, -62, w, 88), P(INK)); text(c, s, 0, 0, z, 800, GOLD if n == 2 else IVORY, 'c', .06, mode='none'); c.restore()
def c64(c, t, d):
    a, b = ts(64, 1) - .1, ts(64, 2) - .1; e = ts(64, 4) - .1
    fundo(c, 'papel', t, 1.1)
    if t < a: dz(c, t, 64, 0, 960, 380, 150, 1500, 'c', color='#2A0A08', key=VERM, sh=0); return
    S1, S2 = 'ΣΕΙΡΗΝΑΣ', 'ΕΙΡΗΝΑΙΑΙ'; g = 150; j = cub(pr(t, ts(64, 3) + .5, .8)); x1 = 960 - 3.5 * g; x2 = mix(960 - 4 * g, 960 - 2.5 * g, j)
    for S_, x, y, t0, sx, m in ((S1, x1, 420, a + .3, 1, tk(64, 0)), (S2, x2, 730, a + .7, 0, tk(64, 1))):
        for i, ch in enumerate(S_):
            ig = (1 <= i <= 6) if sx else i <= 5; q = back(pr(t, t0 + i * .06, .4)); on = cub(pr(t, m - .1, .3)); X = x + i * g
            if q <= 0: continue
            if ig and j > 0: c.drawRect(skia.Rect.MakeXYWH(X - g / 2 + 5, y - 170, g - 10, 215), P(GOLD, .75 * j))
            text(c, ch, X, y, 190 * cl(q), 700, ('#2A0A08' if ig else VERM) if j > .4 else '#2A0A08', 'c', fam='GR', mode='none', a=mix(.45, 1, on)); 
    q = pr(t, tk(64, 0), .4); peq(c, L('sirens', 'sereias'), 960, 210, t, tk(64, 0) + .3, 64, 800, VERM, 'c', sh=0); peq(c, L('peaceful', 'pacíficas'), 960, 860, t, tk(64, 1) + .3, 64, 800, '#A35A10', 'c', sh=0)
    if t > e: s = L('A SLIP OF A FEW LETTERS', 'UM DESLIZE DE POUCAS LETRAS'); q = expo(pr(t, e, .5)); c.drawRect(skia.Rect.MakeXYWH(0, 910, W * q, 170), P('#7E1210')); text(c, s, 960, 1022, fit(s, 96, 900, -.01, 1600), 900, IVORY, 'c', -.01, p=pr(t, e + .15, .5))
def c65(c, t, d):
    fundo(c, 'oxido', t, 1.12); fill(c, INK, .45); k = tk(65, 0); m = kw(65, 'translator', 'tradutor'); f = ts(65, 1); X = (480, 1440); c.drawLine(X[0], 470, mix(X[0], X[1], expo(pr(t, m - .2, .9))), 470, P(GOLD, .9, 6)); 
    for j, (t0, s, u, n, co) in enumerate(((k, L('SIRENS', 'SEREIAS'), L('older reading · Greek', 'leitura mais antiga · grego'), 'm_erodida', VERM), (m + .5, L('PEACEFUL', 'PACÍFICAS'), L('translator’s slip · Ethiopic', 'deslize do tradutor · etíope'), 'm_ouro', '#C9862A'))):
        q = back(pr(t, t0 - .05, .5)); 
        if q <= 0: continue
        c.save(); p = skia.Path(); p.addCircle(X[j], 440, 230 * q); c.clipPath(p, True); fill(c, co); est(c, n, X[j], 760, 640); c.restore(); c.drawCircle(X[j], 440, 230 * q, P(GOLD, 1, 5)); pal(c, s, X[j], 830, 150, 760, t, t0, 'c', sh=1); peq(c, u, X[j], 905, t, t0 + .3, 50, 500, FOIL, 'c', fam='G')
    q = pr(t, f, .5); 
    if t > f: carimbo(c, L('LIKELY', 'PROVÁVEL'), 960, 330, L(100, 78), t, tk(65, 1), -8, GOLD)
def c66(c, t, d):
    b = ts(66, 1) - .1; f = tk(66) - .3; cover(c, img('evangelho'), (0, 0, W, H), 1.15 + .012 * t, .5, .1 + .012 * t); g = cub(pr(t, b, .8)); fill(c, INK, mix(.45, .8, g)); shade(c, 'l', .7, k=.8); dz(c, t, 66, 0, 130, 160, 96, 1100, sh=1)
    if t > b: r = np.random.default_rng(6).random((200, 2)); [c.drawCircle(60 + p[0] * 1800, 60 + p[1] * 960, 8, P(GOLD, .9 * cl(pr(t, b, 2.6) * 1.4 - i / 500) * (.6 + .4 * math.sin(t * 2 + i)))) for i, p in enumerate(r)]; q = pr(t, b + 1.2, 2); glow(c, 960, 540, 900, '#FFB766', .35 * q)
    dz(c, t, 66, 1, 960, 430, 116, 1500, 'c', sh=1); q = cub(pr(t, tk(66) - .1, .55)); t > f and (peq(c, L('found', 'encontraram'), 960, 380, t, f, 80, 300, al='c', sh=1), text(c, L('PEACE', 'PAZ'), 960, 760, 460, mix(250, 800, q), IVORY, 'c', -.02, a=q, sh=1, mode='none'))
# ═════════ WHAT REMAINS
def c67(c, t, d):
    c.save(); z = 1.16 - .02 * t; c.translate(960, 540); c.scale(z, z); c.rotate(1 - .3 * t); c.translate(-960, -540); cover(c, img('f_pedra'), (-120, -80, W + 120, H + 80), 1.05); s = L('THE WIVES', 'AS ESPOSAS'); lz = pr(t, kw(67, 'wives', 'esposas') - .2, 2); grava(c, L('WHAT HAPPENED TO', 'O QUE ACONTECEU COM'), 960, 350, 70, 500, 1, tr=.10); grava(c, s, 960, 600, fit(s, 262, 900, -.02, 1560), 900, 1, tr=-.02, luz=lz); grava(c, L('OF THE FALLEN ANGELS?', 'DOS ANJOS CAÍDOS?'), 960, 735, L(86, 92), 700, 1, tr=.05, luz=pr(t, tk(67), 1.6)); rule(c, 700, 1220, 812, 1, '#6B3A1C', 4); star(c, 960, 860, 24, '#6B3A1C', 1); c.restore(); c.drawRect(skia.Rect.MakeWH(W, H), P(INK, 1, shader=rad((mix(1350, 700, t / d), 420), 1250, [('#1A0803', 0), ('#1A0803', .28), ('#0E0402', .93)], [0, .45, 1]))); poeira(c, t, 60, a=.7)
def c68(c, t, d):
    e = ts(68, 2) - .12; T3 = [tk(68, 0), ts(68, 1) + .2, tk(68, 1)]
    fundo(c, 'papel' if t < e else 'noite', t, 1.1)
    if t > e: dz(c, t, 68, 2, 960, 360, 140, 1500, 'c', ate=99, key=GOLD); return
    for j, (h, s, co) in enumerate(((L('BIBLE', 'BÍBLIA'), L('doesn’t say', 'não diz'), '#2A0A08'), (L('ENOCH, GREEK', 'ENOQUE, GREGO'), L('sirens', 'sereias'), VERM), (L('ENOCH, ETHIOPIC', 'ENOQUE, ETÍOPE'), L('peaceful', 'pacíficas'), '#B06A12'))):
        t0 = (0.1, T3[1], T3[2] - .1)[j]; q = pr(t, t0, .5); y = 290 + j * 290; text(c, f'0{j+1}', 130, y - 100, 38, 700, VERM, p=q, tr=.06); text(c, h, 130, y, fit(h, 104, 900, -.02, 860), 900, '#2A0A08', p=q, tr=-.02); q2 = back(pr(t, (T3[0], T3[1] + .9, T3[2] + .5)[j], .4)); w = 640; X = 1450
        if q2 > 0: c.save(); c.translate(X, y - 36); c.scale(q2, q2); c.drawRect(skia.Rect.MakeXYWH(-w / 2, -86, w, 158), P(co)); text(c, s, 0, 32, fit(s, 104, 800, -.02, w - 70), 800, IVORY, 'c', -.02, mode='none'); c.restore()
        rule(c, 130, 1790, y + 76, q, '#2A0A08', 2, .3)
def c69(c, t, d):
    a, b, e, f = ts(69, 1) - .1, ts(69, 2) - .1, ts(69, 3) - .1, ts(69, 4) - .12
    if t < f:
        z = mix(1.08, 1.75, cub(pr(t, b - .2, 1.6))); cover(c, img('agar1'), (0, 0, W, H), z + .012 * t, mix(.35, .66, cub(pr(t, b - .2, 1.6))), mix(.4, .92, cub(pr(t, b - .2, 1.6)))); fill(c, INK, .22); shade(c, 'l', .8, k=.75); shade(c, 'b', .5, k=.4); dz(c, t, 69, 0, 130, 160, 104, 900, sh=1); dz(c, t, 69, 1, 130, 260, 124, 900, sh=1); pal(c, L('HAGAR', 'AGAR'), 118, 420, 300, 1000, t, ts(69, 2), foil=True, sh=1); peq(c, L('a servant', 'uma serva'), 130, 560, t, ts(69, 3), 76, 400, sh=1); peq(c, L('used', 'usada'), 130, 660, t, kw(69, 'used', 'usada'), 76, 800, VERM, sh=1); peq(c, L('until she ran into the desert', 'até fugir para o deserto'), 130, 760, t, kw(69, 'until', 'até'), 66, 400, sh=1); selo(c, 'B', 136, 900, pr(t, ts(69, 0) + .6, .5), s=1.2)
    else: fundo(c, 'vinho', t, 1.12); est(c, 'm_palmira2', 1420, 1200, 1050, escuro=.35); dz(c, t, 69, 4, 130, 230, 140, 1000, key=VERM, ate=99)
def c70(c, t, d):
    a, b, f = ts(70, 1) - .1, ts(70, 2) - .1, ts(70, 3) - .15; k = tk(70)
    if t < f:
        cover(c, img('agar2'), (0, 0, W, H), 1.1 + .02 * t, .5, .15 + .01 * t); shade(c, 'b', .95, k=.65); g = 'c'; dz(c, t, 70, 0, 960, 760, 110, 1600, 'c', sh=1)
        if t < b: peq(c, L('He calls her by', 'Ele a chama pelo'), 960, 760, t, a + .1, 64, 300, al='c', sh=1); pal(c, L('NAME', 'NOME'), 960, 990, 280, 1200, t, k, 'c', foil=True, sh=1.1)
        dz(c, t, 70, 2, 960, 660, 88, 1600, 'c', sh=1)
    else: u = t - f; q = cub(pr(t, tk(70, 1) - .1, 1.2)); fundo(c, 'areia', t, 1.15); fill(c, INK, .55 * (1 - q)); glow(c, 960, 480, 1000, '#FFE3A8', .5 * q); rays(c, 960, 520, 520, 1400, 96, t, IVORY, .45 * q); peq(c, L('“Thou God', '“O Deus'), 960, 380, t, ts(70, 3), 130, 500, IVORY if q < .5 else '#7E1210', 'c', fam='G', sh=.2); s = L('SEEST ME”', 'QUE ME VÊ”'); text(c, s, 960, 690, fit(s, 330, 900, -.04, 1640) * mix(.92, 1 + .006 * u, q), mix(200, 900, q), '#7E1210', 'c', -.04, a=q, sh=.2, shc='#7A3A10', mode='none'); s = L('GENESIS 16:13', 'GÊNESIS 16:13'); w = measure(s, 34, 700, .14) + 36 + 150; fonte(c, t, s, 'B', 960 - w / 2, 930, '#2A0F08', f + .8)
def c71(c, t, d):
    e = ts(71, 1) - .1; k = tk(71); fundo(c, 'noite', t, 1.12); f = cub(pr(t, ts(71, 1) - .1, 1.5)); r = np.random.default_rng(8)
    for i in range(200):
        x, y = 118 + (i % 25) * 70.2, 130 + (i // 25) * 118; a_ = .3 + .2 * math.sin(i * 3.1 + t * 2); g = cl(f * 2 - i / 200)
        a_ = a_ * (1 - .75 * pr(t, .2, 2.2)) if not g else a_
        if g > 0: p = skia.Path(); p.moveTo(x - 26, y + 6); rr = np.random.default_rng(i); [p.quadTo(x - 26 + 13 * k_ - 7, y - 16 * rr.random() - 4, x - 26 + 13 * k_, y + 7 * rr.random()) for k_ in range(1, 5)]; c.drawPath(trim(p, g), P(GOLD, .75, 3.4))
        else: c.drawCircle(x, y, 8, P(GOLD, max(0, a_)))
    c.drawRect(skia.Rect.MakeWH(W, H), P(INK, 1, shader=rad((960, 540), 950, [(INK, .72), (INK, .5), (INK, 0)], [0, .5, 1]))); dz(c, t, 71, 0, 960, 400, 124, 1500, 'c'); s = L("GOD DOESN'T", 'DEUS NÃO ESQUECE'); pal(c, s, 960, 630, 260, 1640, t, ts(71, 1), 'c', foil=True, de=.8, sh=1)
def c72(c, t, d):
    e, f = ts(72, 1) - .12, ts(72, 2) - .1; fundo(c, 'brasa', t, 1.12); g = pr(t, e, .4)
    if t < e:
        dz(c, t, 72, 0, 960, 50, 66, 1800, 'c')
        for j, (n, im_, t0) in enumerate((('6', 'noe', kw(72, 'six', 'seis')), ('16', 'agar1', kw(72, 'sixteen', 'dezesseis')))): x = 540 + j * 840; papel(c, im_, x, 650, 720, 640, (-3, 3)[j] + .3 * t, pr(t, t0 - .4, .6), 41 + j, 1.15, .4, .6); q = back(pr(t, t0 - .05, .4)); q > 0 and (text(c, L('GENESIS', 'GÊNESIS'), x, 520, 60, 800, IVORY, 'c', .1, sh=1.2, a=cl(q)), text(c, n, x, 860, 380 * q, 900, IVORY, 'c', sh=1.2, mode='none'))
        return
    peq(c, L('Tell me in the comments', 'Me conte nos comentários'), 960, 260, t, e + .1, 90, 300, al='c', sh=1)
    for j, (s, co, ti_) in enumerate(((L('SIRENS', 'SEREIAS'), '#7E1210', '#FBF1DC'), (L('PEACEFUL', 'PACÍFICAS'), IVORY, '#7E1210'))):
        q = back(pr(t, tk(72, j) - .1, .45)); 
        if q > 0: x = 490 + j * 940; c.save(); c.translate(x, 600); c.scale(q, q); r = skia.Rect.MakeXYWH(-385, -140, 770, 280); c.save(); c.translate(0, 20); c.drawRoundRect(r, 40, 40, P('#2A0806', .5, 0, 24)); c.restore(); c.drawRoundRect(r, 40, 40, P(co)); text(c, s, 0, 55, fit(s, 160, 900, -.03, 700), 900, ti_, 'c', -.03, mode='none'); c.restore()
    q = back(pr(t, tk(72, 1) - .5, .4)); q > 0 and text(c, L('or', 'ou'), 960, 620, 70 * q, 600, IVORY, 'c', mode='none', fam='G')
def c73(c, t, d):
    e = ts(73, 1) - .12; f = ts(73, 2) - .1; k = tk(73)
    if t < e: fundo(c, 'papel', t, 1.1); est(c, 'g_colosso', 1470, 1500, 1350, corte=.84, sombra=.6); dz(c, t, 73, 0, 130, 260, 124, 950, color='#2A0A08', sh=0)
    elif t < f: fundo(c, 'papel', t, 1.1); est(c, 'g_colosso', 1470, 1500, 1350 * (1 + .02 * (t - e)), corte=.84, sombra=.6, escuro=.3); dz(c, t, 73, 1, 150, 200, 124, 900, color='#2A0A08', sh=0); fonte(c, t, L('GENESIS 6:4', 'GÊNESIS 6:4'), 'B', 150, 960, d=e + .2)
    else: u = t - f; fundo(c, 'vermelho', t, 1.12); est(c, 'g_colosso', 960, 1700 - 40 * u, 1500, escuro=.8, corte=.84); peq(c, L('and also', 'e também'), 960, 360, t, f + .1, 100, 300, al='c', sh=1); pal(c, L('AFTER THAT', 'DEPOIS'), 960, 700, 420, 1760, t, k, 'c', sh=1.1)
def c74(c, t, d):
    a, b = ts(74, 1) - .1, ts(74, 2) - .1
    if t < a: pint(c, 'diluvio', t, 1.1, .03, .4, .6); shade(c, 'b', .6); dz(c, t, 74, 0, 960, 330, 140, 1600, 'c', sh=1); return
    if t < b: fundo(c, 'vermelho', t, 1.12); est(c, 'g_colosso', 960, 1650, 1550 * (1 + .03 * (t - a)), corte=.84); shade(c, 'b', .7, '#2A0806', .6); pal(c, L("IT DIDN'T", 'NÃO ACABOU'), 960, 900, 380, 1760, t, ts(74, 1), 'c', sh=1.2); return
    u = t - b; fundo(c, 'brasa', t, 1.12); shade(c, 'b', .5); est(c, 'g_colosso', 1650, 1450, 1150, corte=.84, escuro=.45); grade(c, 1180, 90, 7, 4, 34, pr(u, .5, 1.2)); text(c, L('NEXT', 'PRÓXIMO'), 120, 190, 120, 900, IVORY, p=pr(u, .1, .5), sh=.8); s = L('Why did the giants come back?', 'Por que os gigantes voltaram?'); text(c, s, 124, 265, 58, 400, FOIL, fam='G', p=pr(u, .4, .5)); q = expo(pr(u, .3, .7)); r = skia.Rect.MakeXYWH(120, 330, 1040 * q, 585); c.drawRect(r, P(INK, .55)); c.drawRect(r, P(IVORY, .9, 5)); c.drawCircle(1500, 500, 150 * back(pr(u, .6, .5)), P(INK, .55)); c.drawCircle(1500, 500, 150 * back(pr(u, .6, .5)), P(IVORY, .9, 5)); poeira(c, t, 60)
    if u > .5: p = skia.Path(); x, y = 640, 622; z = 70 * (1 + .06 * math.sin(u * 3)); p.moveTo(x - z * .6, y - z); p.lineTo(x + z, y); p.lineTo(x - z * .6, y + z); p.close(); c.drawPath(p, P(IVORY, .9 * pr(u, .8, .5)))
CB = [c40, c41, c42, c43, c44, c45, c46, c47, c48, c49, c50, c51, c52, c53, c54, c55, c56, c57, c58, c59, c60, c61, c62, c63, c64, c65, c66, c67, c68, c69, c70, c71, c72, c73, c74]
