"""B1 · capítulo II, o menino que alguém escondeu (cenas 19 a 31)"""
from cenas1 import *
def fig(c, n, x, y, w, a=1., esp=False, rot=0.):   # imagem recortada pela largura; x centro, y base
    i = img(n); h = w * i.height() / i.width(); est(c, n, x, y, h, a, rot, .6, esp=esp)
def c19(c, t, d):
    a, k, z = ts(19, 1) - .12, tk(19), tk(19, 1); b = ts(19, 2) - .1
    if t < a: capa(c, t, 2, L('THE CHILD', 'O MENINO'), L('SOMEBODY HID', 'ESCONDIDO'), L('Exodus 1 and 2', 'Êxodo 1 e 2'), 'oxido', '#1A0708', ('farao', 1690, 1180, 1010)); return
    if t < b:
        u = t - a; pint(c, 'nilo_n', u, 1.25, .03, .5, .55); escurece(c, .25, '#060822'); est(c, 'farao', 1430, 1010 + 6 * u, 900, escuro=.55); agua(c, t, 800, .25, 'v_mar'); peq(c, L('every Hebrew boy', 'todo menino hebreu'), 120, 250, t, kw(19, 'every', 'todo') - .1, 78, 300, sh=1.4)
        cai = cub(pr(t, k + .15, 1.5)); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, 930)); c.translate(560, 560 + 360 * cai); c.rotate(5 * cai); pal(c, L('THE RIVER', 'O RIO'), 0, 0, 260, 960, t, k - .1, 'c', sh=1.3); c.restore(); peq(c, L('thrown into', 'jogado em'), 120, L(360, 330), t, kw(19, 'thrown', 'jogado') - .1, 78, 700, VERM, sh=1.4); agua(c, t, 905, .3, 'v_mar'); return
    u = t - b; fundo(c, 'brasa', t, 1.14); shade(c, 'l', .6, k=.6); est(c, 'm_velada', 1470, 1230 - 5 * u, 1080); feixe(c, 1250, 12, 380, .45); peq(c, L('a woman from the tribe of Levi', 'uma mulher da tribo de Levi'), 120, 420, t, kw(19, 'woman', 'mulher') - .1, 62, 300); peq(c, L('had a', 'teve um'), 120, 520, t, z - .4, 84, 300); pal(c, L('SON', 'FILHO'), 104, 850, L(440, 340), 980, t, z, foil=True)
def c20(c, t, d):
    k, e, z = tk(20), ts(20, 1) - .1, tk(20, 1); f = kw(20, 'first', 'primeira', 0); fundo(c, 'brasa', t, 1.14); shade(c, 'b', .75, k=.6); on = cub(pr(t, e, .8)); c.save(); s = 1 + .012 * t; c.translate(960, 760); c.scale(s, s); c.translate(-960, -760); glow(c, 960, 720, 800, '#FFC46B', .4); fig(c, 'bebe', 980, 965, 1120)
    q = cub(pr(t, k - .6, 1.1)); fig(c, 'mao_d', mix(-560, 560, q), mix(560, 760, q), 1060, rot=6); fig(c, 'alcanca', mix(2480, 1420, q), mix(640, 860, q), 960, rot=-8); c.restore(); escurece(c, .66 * on, '#1A0604')
    if t < e: dz(c, t, 20, 0, 120, 110, 104, 1500, sh=1.5)
    else: heb(c, 'צָפַן', 1230, 600, 500, 720, foil=True, sh=1.2, p=pr(t, e, 1.2), brilho=.4 * pr(t, z, .4)); pal(c, 'TSAFAN', 130, 460, 150, 480, t, z - .1, color=FOIL); peq(c, L('to hide', 'esconder'), 136, 550, t, z + .35, 78, 400, fam='G')
    fio(c, t, {3}, 0, f)
def c21(c, t, d):
    e, k, z = ts(21, 1) - .1, tk(21), tk(21, 1)
    if t < e:
        fundo(c, 'papel', t, 1.12); shade(c, 'r', .3, '#8E5A20', .5); a = kw(21, 'thy', 'escondi') - .1; peq(c, L('the same verb, in a psalm', 'o mesmo verbo, num salmo'), 160, 190, t, .15, 58, 400, '#7E1210', sh=0, fam='G'); q = pr(t, .5, 1.1); heb(c, 'צָפַנְתִּי', 1700, 520, 330, 680, al='r', p=q, cores={0: VERM, 1: VERM, 2: VERM}); w0 = [w[2] for w in VOZ[21]['words']]; i0 = next(j for j, x in enumerate(w0) if x.lower().startswith(L('"thy', '"escondi').strip('"')) or x.lower().startswith(L('"thy', '"escondi'))); verso(c, t, 21, i0, SEG[21][0][1], 200, 740, 112, 1560); fonte(c, t, L('PSALM 119:11', 'SALMO 119:11'), 'B', 200, 985); return
    u = t - e; fundo(c, 'vinho', t, 1.12); f = cub(pr(t, z - .8, .9)); glow(c, 1250, 640, 760, '#FFB347', .55 + .15 * math.sin(t * 2)); fig(c, 'mao', 1260, 900, 1060 * mix(1.08, 1, f)); glow(c, 1290, 600, 300, '#FFE3A0', .55); shade(c, 'l', .6, k=.5); peq(c, L('the most precious thing', 'a coisa mais preciosa'), 116, 230, t, kw(21, 'precious', 'preciosa') - .2, 74, 400, FOIL); peq(c, L('where nobody can', 'onde ninguém possa'), 116, 830, t, kw(21, 'nobody', 'ninguém') - .1, 74, 300); pal(c, L('TAKE IT', 'TIRAR'), 104, 1010, 200, 900, t, z, sh=1.2)
def c22(c, t, d):
    e = ts(22, 2) - .1; k, z = tk(22), tk(22, 1); r = cub(pr(t, z - .7, 1.5)); video(c, 'v_nuvem2', t, z=1.2); shade(c, 't', .55); Y = 560; duna(c, Y - 60, '#1A0A12', 2.2, 22); juncos(c, t, Y + 30, 20, 60, 700, 380); juncos(c, t, Y + 30, 14, 1420, 1900, 420, sd=8); X = 1060 + 40 * math.sin(t * .35)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, Y, W, H)); video(c, 'v_mar', t, z=1.2); c.drawRect(TUDO, P('#071033', .35)); c.save(); c.translate(0, 2 * Y); c.scale(1, -1); r < 1 and (camada(c, 1 - r), cesto(c, X, Y - 40, .62, t, False), c.restore())
    if r > 0: camada(c, .92 * r); arca(c, X, Y - 128, mix(.62, 1.02, r), t); c.restore()
    c.restore(); [c.drawLine(X - 700 + 200 * math.sin(j * 2.1 + t), Y + 40 + j * 44, X + 700 + 200 * math.sin(j + t), Y + 40 + j * 44, P('#0A1240', .35, 5)) for j in range(11)]; c.restore(); c.drawLine(0, Y, W, Y, P('#D8E2FF', .35, 3)); cesto(c, X, Y - 40, .62, t); juncos(c, t * 1.1, H + 20, 9, -20, 420, 420, '#05030A', 5)
    if t < ts(22, 1) - .1: dz(c, t, 22, 0, 110, 90, 92, 1500, sh=1.6)
    elif t < e: heb(c, 'תֵּבָה', 330, 330, 250, 720, foil=True, sh=1.3, p=pr(t, k - .3, 1.)); pal(c, 'TEVAH', 560, 320, 150, 560, t, k, sh=1.4, color=FOIL); peq(c, L('in only one other story', 'em só mais uma história'), 1790, 160, t, kw(22, 'only', 'só') - .1, 60, 400, al='r', fam='G', sh=1.5)
    else: peq(c, L('the word for', 'a palavra da'), 110, 190, t, e, 74, 300, sh=1.5); pal(c, L('NOAH’S ARK', 'ARCA DE NOÉ'), 102, 360, 210, 840, t, z - .1, sh=1.5, foil=True)
def c23(c, t, d):
    a, e, k, z = ts(23, 1) - .1, ts(23, 2) - .1, tk(23), tk(23, 1); m = kw(23, 'mosheh', 'mosheh')
    if t < a: pint(c, 'nilo', t, 1.2, .03, .5, .5); escurece(c, .2, '#2A0608'); est(c, 'achado_e', 1400, 1085 + 40 * (1 - expo(pr(t, 0, 1.))), 960); agua(c, t, 985, .2, 'v_mar'); shade(c, 'l', .6, k=.55); dz(c, t, 23, 0, 110, 200, 106, 830, sh=1.4); return
    if t < e:
        indigo(c, t); agua(c, t, 760, .2, 'v_mar'); q = pr(t, m - .3, 1.4); o = molda('מֹשֶׁה', 720); X = [0] * 3
        for j in range(3): u = back(pr(t, m - .2 + j * .28, .6)); heb(c, 'מֹשֶׁה', 960, 640 + 320 * (1 - u), 480, 720, foil=True, sh=1.1, so={j}, a=cl(u * 1.5))
        agua(c, t, 800, .35, 'v_mar2'); pal(c, 'MOSHEH', 960, 990, 170, 1200, t, m, 'c', color=IVORY, sh=1.4); peq(c, L('and she explains why', 'e explica por quê'), 960, 150, t, kw(23, 'explains', 'explica') - .1, 66, 400, al='c', fam='G'); return
    indigo(c, t); shade(c, 'b', .7); q = cub(pr(t, e, .6)); heb(c, 'מֹשֶׁה', 1500, 330, 260, 720, cor=IVORY, cores={0: GOLD, 1: GOLD}, sh=1); o = heb(c, 'מְשִׁיתִהוּ', 1330, 690, 300, 720, cor=IVORY, cores={0: GOLD, 1: GOLD}, sh=1, p=pr(t, e + .1, 1.)); u = expo(pr(t, z - .1, .7)); [c.drawLine(x, 400, x2, mix(400, 470, u), P(GOLD, .9 * u, 5)) for x, x2 in ((1560, 1640), (1450, 1530))]
    text(c, L('MOSES', 'MOISÉS'), 130, 320, 74, 800, FOIL, tr=.08, p=q); text(c, 'Mosheh', 130, 385, 44, 400, IVORY, fam='G', p=q); text(c, L('I DREW HIM OUT', 'EU O TIREI'), 130, 640, L(62, 74), 800, FOIL, tr=.04, p=pr(t, e + .4, .5)); text(c, 'meshitihu', 130, 705, 44, 400, IVORY, fam='G', p=pr(t, e + .6, .5)); s = SEG[23][2]; verso(c, t, 23, s[0], s[1], 190, 940, 96, 1560, IVORY, aspas=False); fonte(c, t - e, L('EXODUS 2:10', 'ÊXODO 2:10'), 'B', 1240, 1030, IVORY)
def c24(c, t, d):
    e, k, z = ts(24, 1) - .12, tk(24), tk(24, 1)
    if t < e: fundo(c, 'vermelho', t, 1.14); est(c, 'davi', 1440, 1290 - 5 * t, 1260, corte=.86); shade(c, 'l', .75, '#4A0608', .65); q = pr(t, .1, .8); [c.drawLine(200 + j * 62, 1080, 200 + j * 62 + 3 * math.sin(t * 30 + j) * (1 - pr(t, .3 + j * .09, .8)) * (t > .3 + j * .09), 700 - j * 34 * expo(q), P('#FFD98A', .5, 4)) for j in range(12)]; dz(c, t, 24, 0, 110, 170, 116, 940, key=IVORY, sh=1.3); return
    u = t - e; video(c, 'v_mar2', u, z=1.15 + .02 * u); shade(c, 't', .5); shade(c, 'b', .6); heb(c, 'יַמְשֵׁנִי', 960, 430, 330, 720, foil=True, sh=1.3, p=pr(t, e, 1.), cores=None); s = SEG[24][1]; verso(c, t, 24, s[0], s[1], 300, 720, 130, 1400, IVORY, lh=1.2); fonte(c, u, L('PSALM 18:16', 'SALMO 18:16'), 'B', 300, 1000, IVORY)
def c25(c, t, d):
    a, k, w1, w2, z = ts(25, 1) - .1, tk(25), kw(25, 'this', 'lado') - .1, kw(25, 'that', 'outro') - .1, tk(25, 1); s = kw(25, 'sees', 'vê', 0) - .15
    if t < s:
        video(c, 'v_andar', t, z=1.12); shade(c, 'l', .7, '#3A0608', .6); n = conta(0, 40, pr(t, .1, 1.1)); text(c, str(n), 104, 640, 560, 900, IVORY, tr=-.05, sh=1.2, foil=True, mode='none'); peq(c, L('years go by', 'anos se passam'), 116, 760, t, .5, 78, 300, sh=1.4); pal(c, L('A GROWN MAN', 'UM HOMEM FEITO'), 108, 940, 130, 1300, t, kw(25, 'grown', 'homem') - .1, sh=1.4); return
    if t < w1: u = t - s; fundo(c, 'vermelho', t, 1.14); est(c, 'egipcio', 1420, 1200 - 8 * u, 1130, corte=.86); shade(c, 'l', .6, '#4A0608', .6); peq(c, L('he sees an Egyptian', 'ele vê um egípcio'), 116, 380, t, s + .05, 78, 300, sh=1.2); pal(c, L('BEATING', 'BATENDO'), 104, 640, 270, 1000, t, k, sh=1.2); peq(c, L('one of his people', 'em alguém do povo dele'), 116, 760, t, k + .5, 70, 300, sh=1.2); return
    v = cub(pr(t, w1, .5)) - 2 * cub(pr(t, w2, .6)) + cub(pr(t, z - .5, .6)); fundo(c, 'areia', t, 1.2); X = 960 + 260 * v; c.save(); c.translate(260 * v, 0); duna(c, 700, '#D98A44', 1.4, 60); duna(c, 830, '#9A4A20', 3.1, 50); homem(c, 960 - 130 * v, 862, 470, '#1A0705', lado=1 if v < 0 else -1); duna(c, 940, '#3A130A', 5., 34); c.restore()
    peq(c, L('this way', 'para um lado'), 110, 300, t, w1, 84, 500, '#2A0A08', sh=0, sai=w2); peq(c, L('that way', 'para o outro'), 1810, 300, t, w2, 84, 500, '#2A0A08', 'r', sh=0, sai=z - .5); pal(c, L('NOBODY', 'NINGUÉM'), 960, 400, 330, 1700, t, z - .05, 'c', color='#7E1210', sh=0)
def c26(c, t, d):
    k = tk(26); g = kw(26, 'strikes', 'mata'); fundo(c, 'vermelho', t, 1.15); tr = max(0, 1 - (t - g) * 2.4) * (t > g); c.save(); c.translate(12 * tr * math.sin(t * 73), 9 * tr * math.cos(t * 61)); s = cub(pr(t, k - .3, max(1.6, d - k))); glow(c, 1180, 560, 700, '#FFB347', .35); est(c, 'garra', 1220 + 10 * s, 1360 + 620 * s, 900, rot=6 + 5 * s); duna(c, 800, '#5A1408', 1.8, 40); r = np.random.default_rng(5).random((90, 3))
    for q in r: y = 790 + ((q[1] * 300 + t * 90) % 300); x = 1220 + (q[0] - .5) * 760; c.drawCircle(x, y, 1.5 + 4 * q[2], P('#FFB37A', .6 * (1 - (y - 790) / 300) * pr(t, k - .3, .5)))
    duna(c, 930, '#2A0806', 4.1, 26); c.restore(); pal(c, L('STRIKES HIM DOWN', 'MATA O EGÍPCIO'), 108, 260, 130, 1100, t, g - .05, sh=1.3, sai=k - .35); pal(c, L('HIDES HIM', 'ESCONDE'), 100, 340, 260, 1150, t, k, sh=1.3); peq(c, L('in the sand', 'na areia'), 112, 450, t, k + .5, 84, 300, sh=1.4)
def c27(c, t, d):
    k, z = tk(27), tk(27, 1); a = kw(27, 'keep', 'guarde') - .1; tr = max(0, 1 - (t - k) * 2.2) * (t > k); fundo(c, 'pedra', t, 1.14); escurece(c, .32, '#2A0F08'); c.save(); c.translate(16 * tr * math.sin(t * 79), 12 * tr * math.cos(t * 67)); q = pr(t, k - .12, .16); z_ = mix(2.6, 1, q ** 2)
    if q > 0:
        r = np.random.default_rng(12)
        for j in range(11):   # rachaduras
            an = j / 11 * math.tau + .2; p = skia.Path(); x, y = 960, 480; p.moveTo(x, y)
            for m in range(9): an += r.normal(0, .28); x += math.cos(an) * 90; y += math.sin(an) * 66; p.lineTo(x, y)
            u = expo(pr(t, k + .02, .5)); c.drawPath(trim(p, u), P('#FFE7BE', .35, 9)); c.drawPath(trim(p, u), P('#1C0803', .95, 7 - j % 3))
        c.save(); c.translate(960, 480); c.scale(z_, z_); heb(c, 'וַיַּךְ', 0, 130, 520, 760, cor=VERM, sh=1.2, a=cl(q * 2)); c.restore()
    c.restore(); peq(c, L('the word for “struck”', 'a palavra para “bateu”'), 960, 130, t, .1, 62, 500, al='c', fam='G', sh=1.4); pal(c, 'VAYYAK', 960, 850, 170, 1200, t, k + .1, 'c', sh=1.4, sai=a); pal(c, L('KEEP THIS ONE', 'GUARDE ESSA'), 960, 850, 170, 1500, t, a, 'c', FOIL, sh=1.4); peq(c, L('at the worst possible moment', 'no pior momento possível'), 960, 970, t, kw(27, 'worst', 'pior') - .1, 72, 600, al='c', sh=1.5)
def c28(c, t, d):
    a, b, e, k, z = ts(28, 1) - .1, ts(28, 2) - .1, ts(28, 3) - .1, tk(28), tk(28, 1); fundo(c, 'areia', t, 1.14); f = expo(pr(t, 0, .8)); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, 960, H)); fundo(c, 'brasa', t, 1.14); l = pr(t, b, .8) - .7 * pr(t, e, .6); glow(c, 480, 480, 560, '#FFE3A0', .35 + .4 * l); heb(c, 'צָפַן', 480, 560, 360, 720, foil=True, sh=1, brilho=.5 * l, a=.55 + .45 * max(l, 1 - pr(t, a, .5))); c.restore()
    c.save(); c.clipRect(skia.Rect.MakeLTRB(960, 0, W, H)); q = pr(t, a - .1, .9); heb(c, 'טָמַן', 1440, 560, 360, 720, cor='#3A130A', p=q); s = cub(pr(t, kw(28, 'bury', 'enterra') - .3, 2.2)); duna(c, 800 - 270 * s, '#C67A3C', 2.4, 34); duna(c, 880 - 200 * s, '#8E441C', 4.2, 28); s > 0 and heb(c, 'טָמַן', 1440, 560, 360, 720, cor='#5A2410', a=.55 * s); c.restore(); c.drawLine(960, 0, 960, H * f, P(IVORY, .9, 6))
    pal(c, 'TSAFAN', 480, 772, 110, 780, t, OFF[28] + .5, 'c', sh=1); pal(c, 'TAMAN', 1440, 260, 110, 780, t, k, 'c', '#7E1210', sh=0); c.drawLine(300, 210, 300 + 360 * expo(pr(t, .6, .6)), 210, P(VERM, 1, 9)) if t < b else None
    pal(c, L('LOVE', 'AMOR'), 480, 1000, 230, 800, t, kw(28, 'love', 'amor'), 'c', FOIL, sh=1.2); pal(c, L('FEAR', 'MEDO'), 1440, 1000, 230, 800, t, z, 'c', sh=1.2)
def c29(c, t, d):
    a, k, h, e, z = ts(29, 1) - .1, tk(29), ts(29, 2) - .1, ts(29, 4) - .1, tk(29, 1)
    if t < a: video(c, 'v_nuvem', t, z=1.2); duna(c, 760, '#1A0A12', .4, 60); homem(c, 380 + 60 * t, yduna(380 + 60 * t, 760, .4, 60) + 6, 210, '#07030A', passo=t * 6); duna(c, 960, '#0A0408', 3.4, 34); dz(c, t, 29, 0, 110, 130, 120, 1500, sh=1.4); return
    if t < h: u = t - a; video(c, 'v_fogo', u, z=1.15); escurece(c, .28, '#2A0604'); juncos(c, t * 2, 1100, 40, 300, 1650, 640, '#140503', 9); video(c, 'v_fogo', u + 2, z=1.4, a=.55, blend=skia.BlendMode.kScreen); shade(c, 'l', .92, '#1A0503', .72); dz(c, t, 29, 1, 110, 170, 118, 1000, sh=1.6); return
    if t < e: pint(c, 'sarca', t - h, 1.2, .05, .5, .72); shade(c, 'l', .7, '#2A0E04', .65); shade(c, 'b', .5); peq(c, L('And what does Moses do?', 'E o que Moisés faz?'), 116, 430, t, h, 74, 400, sh=1.5); pal(c, L('HE HIDES', 'SE ESCONDE'), 104, 690, 260, 1150, t, kw(29, 'hides', 'esconde') - .05, sh=1.4); peq(c, L('again', 'de novo'), 116, 810, t, kw(29, 'again', 'novo'), 96, 700, FOIL, sh=1.5); return
    u = t - e; fundo(c, 'vinho', t, 1.12); glow(c, 380, 300, 900, '#FF9A2E', .6); est(c, 'h_profeta', 1390, 1330 - 5 * u, 1240); q = cub(pr(t, z - .3, 1.)); c.save(); c.clipRect(skia.Rect.MakeLTRB(mix(2000, 960, q), 0, W, H)); est(c, 'h_profeta', 1390, 1330 - 5 * u, 1240, escuro=.93); c.restore(); fig(c, 'mao_d', mix(2700, 1500, q), 640, 1150, esp=True, rot=-10); peq(c, L('this time it’s his own', 'dessa vez é o próprio'), 116, 420, t, e + .1, 72, 300, sh=1.4); pal(c, L('FACE', 'ROSTO'), 100, 720, 340, 860, t, z, sh=1.4)
def c30(c, t, d):
    b, e, k, z = ts(30, 2) - .12, ts(30, 3) - .1, tk(30), tk(30, 1); h = kw(30, 'physical', 'físico')
    if t < e:
        fundo(c, 'oxido', t, 1.14); q = cub(pr(t, b - .5, .9)); c.save(); s = mix(1, 1.9, q); c.translate(1330, 700); c.scale(s, s); c.translate(-1330, -700); est(c, 'h_profeta', 1330, 1210, 1140); c.restore(); shade(c, 'l', .85, k=.62)
        if t < b: dz(c, t, 30, 0, 110, 210, 116, 860, sh=1.3); dz(c, t, 30, 1, 110, 260, 116, 860, sh=1.3); return
        dy = 26 * pr(t, k, .25); heb(c, 'כְבַד פֶּה', 500, 480 + dy, 270, 720, cor=IVORY, sh=1.2, p=pr(t, b, .9), cores={3: GOLD, 4: GOLD}); pal(c, L('HEAVY OF MOUTH', 'PESADO DE BOCA'), 100, 740 + dy, 150, L(1050, 760), t, k, sh=1.4); return
    u = t - e; fundo(c, 'papel', t, 1.12); peq(c, L('and God answers', 'e Deus responde'), 1740, 200, t, e, 66, 400, '#7E1210', 'r', sh=0, fam='G'); s = SEG[30][3]; a_ = s[1] - L(5, 5); s2 = SEG[30][-1]; verso(c, t, 30, s2[0], s2[1], 230, 520, 170, 1500, lh=1.24); fonte(c, u, L('EXODUS 4:11', 'ÊXODO 4:11'), 'B', 230, 960)
def c31(c, t, d):
    a, k, z = ts(31, 1) - .1, tk(31), tk(31, 1); fundo(c, 'noite', t, 1.12); glow(c, 960, 480, 900, '#C2410C', .4); s = mix(1, .62, cub(pr(t, kw(31, 'tiny', 'minúscula') - .2, .7))) + .008 * t; c.save(); c.translate(mix(1230, 960, cub(pr(t, kw(31, 'tiny', 'minúscula') - .2, .7))), 520); c.scale(s, s); heb(c, 'פֶּה', 0, 150, 760, 740, foil=True, sh=1.2, p=pr(t, .1, 1.2), brilho=.35 + .25 * math.sin(t * 2)); c.restore()
    pal(c, 'PEH', 130, 480, 230, 460, t, k, color=FOIL); peq(c, L('mouth', 'boca'), 140, 580, t, kw(31, 'mouth', 'boca'), 88, 400, fam='G'); f = kw(31, 'again', 'novo') - .1; peq(c, L('on the day he', 'no dia em que ele'), 1790, 440, t, f + .2, 60, 300, al='r'); pal(c, L('DIES', 'MORRE'), 1800, 620, 210, 560, t, z, 'r', VERM); fio(c, t, {3, 0}, 1, kw(31, 'second', 'segunda') + .3)
C2 = {19: c19, 20: c20, 21: c21, 22: c22, 23: c23, 24: c24, 25: c25, 26: c26, 27: c27, 28: c28, 29: c29, 30: c30, 31: c31}
