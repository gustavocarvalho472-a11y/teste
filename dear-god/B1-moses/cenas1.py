"""B1 · abertura, título e capítulo I (cenas 0 a 18)"""
from b1 import *
def monte0(c, t, k=1.):   # o monte do começo, em contraluz; volta na cena 121
    s = serra(t, 640, k); g = skia.Path(s); g.lineTo(W + 20, H + 10); g.lineTo(-20, H + 10); g.close(); c.drawPath(g, P(INK, 1, shader=lin((0, 330), (0, 1000), ['#2A0C08', '#0A0304']))); c.drawPath(s, P('#FFB347', .55, 16, 10)); c.drawPath(s, P(FOIL, .9, 3.5))
def c0(c, t, d):
    a, b, k, e = kw(0, 'looks', 'olha') - .12, kw(0, 'dies', 'morre') - .15, tk(0), kw(0, 'alone', 'sozinho')
    if t < a:
        z = 1 + .035 * t; c.save(); c.translate(960, 420); c.scale(z, z); c.translate(-960, -420); video(c, 'v_nuvem', t, z=1.25); shade(c, 't', .5); monte0(c, t); u = cub(pr(t, .1, a + .6)); X = mix(700, 900, u); Y = 640 + mix(-20, -300, u) + 4; homem(c, X, Y, 74, '#0A0304', passo=t * 6); glow(c, X, Y - 40, 180, '#FFD98A', .35); c.restore()
        text(c, L('DEUTERONOMY 34', 'DEUTERONÔMIO 34'), 120, 150, 40, 700, FOIL, tr=.16, p=pr(t, .35, .6), sh=1); rule(c, 122, 330, 178, pr(t, .5, .8), GOLD, 4); pal(c, L('ALONE', 'SOZINHO'), 116, 420, 250, 700, t, e, sh=1.2); return
    if t < b:
        u = t - a; pint(c, 'hermom_o', u, 1.25, .035, .3, .4, .02); shade(c, 'b', .85, k=.75); shade(c, 'r', .55, k=.5); est(c, 'x_moises', 1560, 1330 - 6 * u, 1180, sombra=.9); poeira(c, t, 40)
        peq(c, L('the land he walked toward for', 'a terra que ele buscou por'), 124, 640, t, a + .15, 62, 300, sh=1.4); pal(c, L('FORTY YEARS', 'QUARENTA ANOS'), 112, 880, 280, 1150, t, k, sh=1.3, foil=True); return
    u = t - b; fundo(c, 'noite', t, 1.12); glow(c, 960, 860, 900, '#C2410C', .35); g = cub(cl(u / .9)); c.save(); c.translate(960, 830); c.drawOval(skia.Rect.MakeXYWH(-900, -16, 1800, 400), P('#0A0304')); c.rotate(78 * g ** 2); homem(c, 0, 6, 300, '#1A0705'); c.restore(); peq(c, L('and he dies', 'e morre'), 960, 250, t, b, 96, 300, al='c'); pal(c, L('RIGHT THERE', 'ALI MESMO'), 960, 480, 260, 1500, t, kw(0, 'right', 'ali'), 'c')
def c1(c, t, d):
    e, k = ts(1, 1) - .1, tk(1)
    if t < e:
        fundo(c, 'papel', t, 1.12); shade(c, 'r', .35, '#7E3A10', .5); papel(c, 'pagina', 1470, 560, 700, 960, 3 - .4 * t, pr(t, .02, .5), 5, 1.5, .5, .3); q = pr(t, kw(1, 'anywhere', 'nenhum') - .3, .7); risco(c, 1475, 560, 330, 92, q, 4, VERM, 11)
        dz(c, t, 1, 0, 110, 170, 128, 920, color='#2A0A08', key=VERM, sh=0); return
    u = t - e; cova(c, t, .82 + .06 * u); r = np.random.default_rng(3).random((70, 4)); f = pr(t, k - .1, 2.6)
    for q in r:   # terra caindo da borda
        y = 230 + 900 * cl(f * 1.7 - q[0] * .7) ** 2; f > q[0] * .4 and y < 1120 and c.drawCircle(640 + 640 * q[1] + 60 * (q[1] - .5) * f, y, 3 + 9 * q[2], P('#5A2A12', .9))
    peq(c, L('The one who buried him was', 'Quem fez o enterro foi'), 960, 350, t, e + .1, 84, 400, al='c', sh=1.6, sai=None); pal(c, L('GOD', 'DEUS'), 960, 800, 560, 1500, t, k, 'c', sh=1.5, foil=True)
def c2(c, t, d):
    v, a, n, g = tk(2), kw(2, 'across', 'frente'), kw(2, 'nobody', 'ninguém') - .1, tk(2, 1); p = pr(t, 0, n + .3); cam = cam_mix((35.0, 32.0, 560), (35.56, 31.775, 2500), p); mapa(c, cam); shade(c, 'l', .75, k=.6); shade(c, 'b', .5); al = cub(pr(t, n, .6)); escurece(c, .45 * al, '#120504')
    X, Y = proj(LUG['moabe'], cam); m0 = kw(2, 'country', 'país'); text(c, L('MOAB', 'MOABE'), X + 40, min(Y, 940), 120 * cam[2] / 2500 + 40, 900, IVORY, 'c', .22, a=.85 * cub(pr(t, m0, .5)) * (1 - pr(t, a + .6, .8)), sh=1.2, mode='none')
    x, y = proj(LUG['vale'], cam); q = expo(pr(t, v, .8)); c.drawOval(skia.Rect.MakeXYWH(x - 210 * q, y - 100 * q, 420 * q, 200 * q), P('#FFE6A3', .16 * q)); c.drawOval(skia.Rect.MakeXYWH(x - 210 * q, y - 100 * q, 420 * q, 200 * q), P(FOIL, .9 * q * (1 - .4 * al), 5)); x1, y1 = proj(LUG['peor'], cam); ponto(c, x1 + 60, y1 - 60, t, a, GOLD, 12); t > a and nome(c, L('BETH-PEOR', 'BETE-PEOR'), x1 + 96, y1 - 46, t, a + .1, 46)
    alfinete(c, x, y, t, v + .5, 1.15, sai=n)
    for s, t0, y0 in ((L('THE COUNTRY', 'O PAÍS'), m0, 300), (L('THE VALLEY', 'O VALE'), v, 420), (L('WHAT WAS FACING IT', 'O QUE FICAVA EM FRENTE'), a, 520)): t < n + .3 and pal(c, s, 110, y0, 104 if y0 < 500 else 72, 830, t, t0, sai=n - .05)
    if t > n: peq(c, L('nobody knows', 'ninguém sabe'), 116, 430, t, n, 84, 300, sh=1.4); peq(c, L('where the', 'onde está o'), 116, 530, t, n + .35, 84, 300, sh=1.4); pal(c, L('GRAVE IS', 'TÚMULO'), 106, 790, 300, 1050, t, g, sh=1.3)
def abismo(c, t, sobe=1., lam=1., z=1., xc=1130, corpo_=True):
    """a imagem da capa: o corpo em linho sobre a rocha, a mão negra subindo do abismo, a lâmina de luz no meio"""
    fundo(c, 'brasa', t, 1.2); c.drawRect(TUDO, P(INK, 1, shader=rad((xc, 420), 1300, [('#120406', 0), ('#120406', .55), ('#060203', .97)], [0, .5, 1]))); glow(c, xc, 330, 700, '#E8641E', .45)
    corpo_ and corpo(c, xc - 60, 480, 1180, t=t, luz=.9); c.save(); c.drawRect(skia.Rect.MakeLTRB(0, 560, W, H), P(INK, 1, shader=lin((0, 560), (0, 760), [('#050202', 0), ('#050202', .96)]))); c.restore()
    h = 1000; y = 1080 + 560 - 560 * sobe + 260; glow(c, xc + 60, 900, 620, '#D9480F', .30 * sobe); mao_(c, xc + 90, y + 6 * math.sin(t * 1.3), h, rot=-4 + 1.5 * math.sin(t * .8)); lam > 0 and lamina(c, xc - 330, mix(480, 120, lam), mix(480, 1000, lam), 11, lam, t)
def c3(c, t, d):
    a, b, m, k, e = kw(3, 'near', 'quase') - .1, tk(3) - .75, kw(3, 'michael', 'miguel') - .2, tk(3, 1), ts(3, 2) - .1
    if t < a: fundo(c, 'noite', t, 1.12); peq(c, L('And it gets', 'E fica'), 960, 380, t, OFF[3], 104, 300, al='c'); pal(c, L('STRANGER', 'MAIS ESTRANHO'), 960, 680, 330, 1700, t, kw(3, 'stranger', 'mais'), 'c', color=VERM); return
    if t < b:
        u = t - a; fundo(c, 'oxido', t, 1.12); shade(c, 'l', .8, k=.7); q = pr(t, a, .6)   # a Bíblia inteira e, no fim, uma folha só
        for j in range(66): x = 860 + j * 14.6; o = expo(cl(q * 3 - j / 33)); on = j == 64; h = 640 if not on else 700; on_ = cub(pr(t, kw(3, 'letter', 'carta') - .1, .5)) if on else 0; c.drawRect(skia.Rect.MakeXYWH(x, 860 - h * o, 11, h * o), P(mix_cor('#F1D9A8' if j % 5 else '#D9A45C', VERM, on_), .9 if not on else 1)); on_ and glow(c, x + 5, 520, 420, '#FF6A3C', .55 * on_)
        text(c, L('66 BOOKS', '66 LIVROS'), 864, 920, 34, 700, IVORY, tr=.14, p=pr(t, a + .3, .5)); dz(c, t, 3, 1, 110, 200, 112, 700, ate=b); return
    if t < e:
        u = t - b; abismo(c, t, expo(pr(t, b + .15, 1.7)), expo(pr(t, m, .7)), xc=1350); shade(c, 'l', .75, k=.45); pal(c, L('THE DEVIL', 'O DIABO'), 104, 300, 170, 640, t, tk(3), color='#FF6A3C', sh=1.3); peq(c, L('against', 'contra'), 110, 400, t, m - .25, 58, 300, fam='G', sh=1.3); pal(c, L('MICHAEL', 'MIGUEL'), 104, 560, 170, 640, t, m + .2, color=FOIL, sh=1.3); peq(c, L('over that', 'por aquele'), 110, 700, t, k - .45, 58, 300, fam='G', sh=1.4); pal(c, L('BODY', 'CORPO'), 100, 930, 260, 640, t, k, sh=1.5); return
    fundo(c, 'noite', t, 1.12); peq(c, L('He never explains', 'E não explica'), 960, 300, t, e + .1, 92, 300, al='c'); pal(c, L('WHY', 'POR QUÊ'), 960, 820, 560, 1650, t, kw(3, 'why', 'por'), 'c')
def c4(c, t, d):
    e, k, g = ts(4, 1) - .12, tk(4), tk(4, 1); m = cub(pr(t, e, .8)); X = mix(1920, 960, m)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, X, H)); fundo(c, 'vermelho', t, 1.15); s = mix(1380, 470, m); glow(c, s, 700, 760, '#FFB347', .35); mao_(c, s, 1480 - 40 * expo(pr(t, 0, 1.5)) - 8 * t, 1330, rot=-3); m < 1 and shade(c, 'l', .55 * (1 - m), '#4A0608', .6)
    if t < e + .4: dz(c, t, 4, 0, 110, 200, 150, 880, key=IVORY, ate=e)
    else: pal(c, L('THE HAND', 'A MÃO'), 480, 210, 130, 760, t, e + .4, 'c', color=IVORY)
    c.restore()
    if m > 0:
        c.save(); c.clipRect(skia.Rect.MakeLTRB(X, 0, W, H)); fundo(c, 'noite', t, 1.12); feixe(c, X + 480, 4, 420, .5); rocha(c, X + 480, 690, 820, 330, 6); c.drawOval(skia.Rect.MakeXYWH(X + 150, 684, 660, 60), P('#FFD98A', .22)); pal(c, L('NO GRAVE', 'NENHUM TÚMULO'), X + 480, 500, 170, 820, t, g - .2, 'c', foil=True); peq(c, L('and nothing to hide?', 'e nada a esconder?'), X + 480, 210, t, e + .5, 58, 300, al='c', fam='G'); c.restore(); c.drawLine(X, 0, X, H, P(IVORY, .9, 5))
def c5(c, t, d):
    e, k, s = ts(5, 1) - .1, tk(5), tk(5, 1); G4 = [h for h, *_ in RT.HEB[5]]
    if t < e:
        fundo(c, 'papel', t, 1.12)   # o texto hebraico passa como um rolo
        for j in range(5): v = VERSO.split()[j * 3:j * 3 + 4]; heb(c, ' '.join(v) if v else 'הַזֶּה', 1880 - 26 * t * (1 if j % 2 else -1) - 40, 170 + j * 235, 215, 560, a=.11 + .06 * math.sin(t + j), al='r')
        dz(c, t, 5, 0, 960, 330, 138, 1500, 'c', color='#2A0A08', key=VERM, sh=0); return
    fundo(c, 'oxido', t, 1.14); escurece(c, .35, '#1A0604'); out = cub(pr(t, s - .1, .9)); n0 = kw(5, 'four', 'quatro') - .1; f = kw(5, 'follow', 'acompanham') - .1; ln = expo(pr(t, f, 1.8)); X = [1660, 1190, 730, 270]
    c.drawLine(1810, 760, mix(1810, 110, ln), 760, P(GOLD, .8 * (1 - out), 5)) if ln > 0 else None; ln > .05 and text(c, L('THE BASKET', 'O CESTO'), 1810, 830, 38, 700, IVORY, 'r', .1, p=pr(t, kw(5, 'basket', 'cesto') - .1, .5), a=1 - out); text(c, L('THE GRAVE', 'O TÚMULO'), 110, 830, 38, 700, IVORY, 'l', .1, p=pr(t, kw(5, 'grave', 'túmulo') - .1, .5), a=1 - out)
    for j, h in enumerate(G4):
        t0 = n0 + j * .32; q = pr(t, t0, .8); r = np.random.default_rng(j); o = cl(out * 1.5 - j * .12); heb(c, h, X[j], 560 + 40 * o, 260 if j != 1 else 250, 720, foil=True, sh=1, p=q, a=1 - o, brilho=.5 * (1 - pr(t, t0 + .5, .8)))
        if 0 < o < 1: [c.drawCircle(X[j] + 190 * (v[0] - .5) * 2, 540 - 130 * (v[1] - .3) * 2 + 220 * o * v[2] + 40, 2 + 6 * v[3] * (1 - o), P(GOLD, .9 * (1 - o))) for v in r.random((60, 4))]
    peq(c, L('four Hebrew words', 'quatro palavras em hebraico'), 960, 230, t, n0, 72, 400, al='c', fam='G', sai=s - .2); pal(c, L('LOST IN TRANSLATION', 'SOMEM NA TRADUÇÃO'), 960, 620, 200, 1650, t, s, 'c')
def c6(c, t, d):
    k = tk(6); f = expo(pr(t, 0, 1.6)); v = expo(pr(t, k - .9, 1.3)); fundo(c, 'noite', t, 1.12); ceu(c, t, 120, 560); s = serra(t, 760, .92); X, Y = 960, 460; glow(c, X, Y, 900, '#FFB347', .30 + .5 * v); v > 0 and rays(c, X, Y, 60, 900, 84, t, FOIL, .55 * v)
    g = skia.Path(s); g.lineTo(W, H); g.lineTo(0, H); g.close(); c.drawPath(g, P('#060203')); c.drawPath(s, P(GOLD, .35 + .6 * v, 4))
    for j in range(4): p = skia.Path(); y = 1090; x = 300 + j * 440; p.moveTo(x, y); p.cubicTo(x + 60, 820, X + (x - X) * .3, 720, X, Y + 6); c.drawPath(trim(p, f * .55 + .45 * v), P(GOLD, .9, 5)); c.drawPath(trim(p, f * .55 + .45 * v), P('#FFB347', .5, 18, 10))
    c.drawCircle(X, Y, 16 * v, P('#FFFDF2')); glow(c, X, Y, 300, '#FFF3CB', v); peq(c, L('a place where Moses was', 'um lugar onde Moisés'), 960, 170, t, kw(6, 'place', 'lugar') - .1, 74, 300, al='c', sh=1.4); pal(c, L('NEVER SUPPOSED TO BE', 'NÃO DEVERIA ESTAR'), 960, 320, 150, 1500, t, kw(6, 'never', 'não') - .05, 'c', sh=1.4, foil=True)
def titulo_(c, t, k0, k1, k2, d=99):
    """cartela do título; volta na cena 127"""
    fundo(c, 'brasa', t, 1.14); shade(c, 'b', .85, k=.55); shade(c, 't', .55, '#3A0A06', .5); corpo(c, 960, 985 - 3 * t, 1240, t=t, luz=1.1); q = expo(pr(t, k1 - .1, 1.)); lamina(c, 1500, mix(560, 60, q), mix(560, 1020, q), 9, q); poeira(c, t, 50)
    peq(c, L('WHY DID GOD', 'POR QUE DEUS'), 960, 170, t, k0, 86, 500, al='c', tr=.1, sh=1.4); pal(c, L('HIDE', 'ESCONDEU'), 960, 525, L(440, 340), 1500, t, k1, 'c', sh=1.4, foil=True); peq(c, L('THE BODY OF', 'O CORPO DE'), 960, 612, t, kw(7, 'body', 'corpo') if k2 is None else k0 + .5, 62, 500, al='c', tr=.12, sh=1.6)
def c7(c, t, d): titulo_(c, t, OFF[7], tk(7), None); pal(c, L('MOSES?', 'MOISÉS?'), 960, 1015, 420, 1700, t, tk(7, 1), 'c', sh=1.8)
def c8(c, t, d):
    a, e, k = tk(8) - .5, ts(8, 1) - .1, kw(8, 'apart', 'desmonta')
    if t < a: capa(c, t, 1, L('SIXTEEN', 'DEZESSEIS'), L('HEBREW WORDS', 'PALAVRAS'), L('Deuteronomy 34:6', 'Deuteronômio 34:6'), 'brasa', '#1A0708', ('moises1', 1680, 1420, 1330)); return
    fundo(c, 'papel', t, 1.12); sep = cub(pr(t, k - .15, .8)); r = np.random.default_rng(9); ws = VERSO.split(); X, Y = 1770, 330
    for j, w_ in enumerate(ws):
        z = 122; m = larg(w_, z, 560)
        if X - m < 150: X = 1770; Y += 205
        q = pr(t, a + .1 + j * .085, .35); dx, dy = (r.random(2) - .5) * (150, 120) * sep; ro = (r.random() - .5) * 26 * sep; c.save(); c.translate(X - m / 2 + dx, Y + dy); c.rotate(ro); q > 0 and c.drawRoundRect(skia.Rect.MakeXYWH(-m / 2 - 10, -96, (m + 20) * expo(q), 138), 12, 12, P('#7E1210' if j == 0 else '#C98A4A', .16 + .14 * (j == 0))); heb(c, w_, 0, 0, z, 560, p=q, a=.9); q > 0 and text(c, str(j + 1), 0, 74, 26, 800, VERM, 'c', a=q); c.restore(); X -= m + 34
    c.drawRect(skia.Rect.MakeXYWH(0, 880, W, 200), P('#F3E4C6', .0)); peq(c, L('sixteen words', 'dezesseis palavras'), 150, 990, t, tk(8), 84, 700, '#7E1210', sh=0, sai=e); peq(c, L('First, all of it.', 'Primeiro, inteiro.'), 150, 990, t, e + .1, 78, 400, '#2A0A08', sh=0, fam='G'); peq(c, L('Then we take it apart.', 'Depois a gente desmonta.'), 1770, 990, t, kw(8, 'then', 'depois') - .1, 78, 700, VERM, 'r', sh=0, fam='G')
def c11(c, t, d):
    a, b = ts(11, 1) - .1, ts(11, 2) - .1; k, z = tk(11), tk(11, 1); fundo(c, 'vinho', t, 1.12); shade(c, 'l', .5)
    if t < a: est(c, 'h_severo', 1440, 1430, 1300, escuro=.1); shade(c, 'l', .8, k=.7); dz(c, t, 11, 0, 110, 230, 128, 960); return
    B = [(770, 'וַיִּקְבֹּר', L('HE', 'ELE'), L('the Hebrew', 'o hebraico'), 0, 'B'), (450, 'ἔθαψαν', L('THEY', 'ELES'), L('the old Greek translation', 'a antiga tradução grega'), a, 'H'), (130, None, L('HIMSELF', 'A SI MESMO'), L('Rabbi Ishmael', 'rabino Ismael'), b, 'T')]
    for y, h, s, q_, t0, tp in B:
        q = expo(pr(t, t0 or a - .2, .6)); 
        if q <= 0: continue
        on = y == 770; c.drawRect(skia.Rect.MakeXYWH(0, y - 10, W * q, 292), P('#F3E4C6' if on else '#2A0A10', 1 if on else .82)); c.drawRect(skia.Rect.MakeXYWH(0, y - 10, W * q, 6), P(GOLD if on else VERM, .9)); ti = '#2A0A08' if on else IVORY
        text(c, q_, 120, y + 70, 42, 500, ti, fam='G', p=q); selo(c, tp, 120, y + 96, q); pal(c, s, 960, y + 208, 210, 860, t, (k if y == 450 else z if y == 130 else a), 'c', color=ti if not on else '#7E1210', sh=.6 * (not on))
        if h: heb(c, h, 1800, y + 192, 170, 640, cor=ti, al='r', p=q) if on else antigo(c, h, 1800, y + 180, 150, 'grego', IVORY, q, 'r')
def c12(c, t, d):
    e, k, w_ = ts(12, 1) - .1, tk(12), tk(12, 1)
    if t < e: fundo(c, 'brasa', t, 1.14); q = expo(pr(t, 0, 1.)); rays(c, 960, 470, 300, 1300, 96, t, FOIL, .30 * q); glow(c, 960, 470, 800, '#FFB347', .5 * pr(t, k - .3, .8)); heb(c, 'וַיִּקְבֹּר', 960, 590, 460, 700, foil=True, sh=1.1, p=1, a=q, brilho=.5 * pr(t, k - .2, .5)); peq(c, L('the plainest reading:', 'a leitura mais direta:'), 960, 180, t, .3, 70, 400, al='c', fam='G'); pal(c, L('GOD DID IT', 'FOI DEUS'), 960, 960, 250, 1500, t, k, 'c', sh=1.2); return
    fundo(c, 'areia', t, 1.12); pal(c, L('WHO', 'QUEM'), 960, L(800, 760), L(700, 560), 1750, t, w_, 'c', color='#7E1210', sh=0); peq(c, L('this whole story depends on', 'a história inteira depende de'), 960, 210, t, kw(12, 'depends', 'depende') - .4, 80, 400, '#2A0A08', 'c', 'G', sh=0); peq(c, L('did the burying', 'fez o enterro'), 960, L(960, 985), t, kw(12, 'did', 'fez') - .05, 92, 700, L('#2A0A08', '#FBF1DC'), 'c', sh=L(0, 1.4))
def c13(c, t, d):
    a, k, e, n = kw(13, 'valley', 'vale') - .15, tk(13), ts(13, 2) - .1, tk(13, 1); m = kw(13, 'moab', 'moabe')
    fundo(c, 'vinho', t, 1.12); glow(c, 960, 500, 900, '#C2410C', .35); q = back(pr(t, 0, .5)); sm = cub(pr(t, e, .7)); X, Y, S_ = mix(960, 560, sm), mix(520, 520, sm), mix(1, .66, sm)   # o endereço no envelope
    for j in range(3):   # os outros dois endereços
        if j and (g := back(pr(t, n + (j - 1) * .45 - .1, .45))) > 0: c.save(); c.translate(1180 + (j - 1) * 330, 360 + (j - 1) * 330); c.rotate((-5, 6)[j - 1]); c.scale(g * .5, g * .5); env(c, t, 0, j); c.restore()
    c.save(); c.translate(X, Y); c.rotate(-1.5 + .4 * math.sin(t)); c.scale(S_ * q, S_ * q); env(c, t, 1, 0, (a, m - .1, k)); c.restore()
    if t > e: pal(c, L('2 MORE TIMES', 'MAIS 2 VEZES'), 116, 985, 150, 1500, t, n, sh=1.2, foil=True)
def env(c, t, cheio, j, T=(0, 0, 0)):
    r = skia.Rect.MakeXYWH(-720, -350, 1440, 700); c.save(); c.translate(0, 24); c.drawRoundRect(r, 14, 14, P(INK, .6, 0, 26)); c.restore(); c.save(); c.clipRect(r); cover(c, img('f_papel'), (-740, -370, 740, 370)); 
    for i in range(30): x = -720 + i * 50; p = skia.Path(); p.moveTo(x, -350); p.lineTo(x + 25, -350); p.lineTo(x + 11, -326); p.lineTo(x - 14, -326); p.close(); c.drawPath(p, P(VERM if i % 2 else LAPIS, .85)); c.save(); c.translate(0, 676); c.drawPath(p, P(VERM if i % 2 else LAPIS, .85)); c.restore()
    c.restore(); s = skia.Rect.MakeXYWH(470, -290, 190, 230); c.drawRect(s, P(('#7E1210', '#1B2A8C', '#B8591E')[j])); [c.drawCircle(470 + 19 * i, y, 6, P('#F3E4C6')) for i in range(11) for y in (-290, -60)]; heb(c, 'מֹשֶׁה', 565, -145, 74, 700, cor=IVORY)
    if cheio:
        for i, (en, pt, h) in enumerate((('In the valley', 'No vale', 'בַגַּיְ'), ('in the land of Moab', 'na terra de Moabe', 'בְּאֶרֶץ מוֹאָב'), ('facing Beth-peor', 'em frente de Bete-Peor', 'מוּל בֵּית פְּעוֹר'))):
            q = pr(t, T[i], .6); y = 22 + i * 122; c.drawLine(-640, y + 26, -640 + 1280 * expo(pr(t, .2 + i * .1, .7)), y + 26, P('#2A0F08', .25, 3)); text(c, L(en, pt), -640, y, 76, 640, '#2A0A08' if i < 2 else VERM, fam='G', p=q); heb(c, h, 640, y - 2, 70, 600, cor='#7E1210', a=q, al='r')
    else: [c.drawRoundRect(skia.Rect.MakeXYWH(-640, -90 + i * 130, (900, 1050, 780)[i], 34), 8, 8, P('#2A0F08', .55 if i < 2 else 1)) for i in range(3)]
def c14(c, t, d):
    e, k, z = ts(14, 2) - .12 if len(SEG[14]) > 2 else ts(14, 1) - .1, tk(14), tk(14, 1)
    if t < e:
        fundo(c, 'papel', t, 1.12); a1 = ts(14, 1) - .1; q = pr(t, .1, .8); A = 'בַּגַּיְא מוּל בֵּית פְּעוֹר'; B = 'בַגַּיְ … מוּל בֵּית פְּעוֹר'; q2 = pr(t, a1 - .6, .9)
        for y, h, ref, qq in ((250, B, L('DEUTERONOMY 34:6', 'DEUTERONÔMIO 34:6'), q), (510, A, L('DEUTERONOMY 3:29', 'DEUTERONÔMIO 3:29'), q2)): heb(c, h, 1780, y, 150, 600, p=qq, al='r', cor='#2A0F08'); text(c, ref, 140, y - 20, 38, 700, '#7E1210', tr=.12, p=qq); c.drawLine(1780, y + 58, 1780 - 1030 * expo(pr(t, a1 - .1, .8)), y + 58, P(VERM, 1, 9)) if t > a1 - .1 else None
        verso(c, t, 14, SEG[14][1][0], SEG[14][1][1], 190, 760, 100, 1560, lh=1.3, aspas=False); t > a1 and fonte(c, t - a1, L('MOSES SAYS IT', 'É MOISÉS QUEM DIZ'), 'B', 190, 1010); return
    u = t - e; fundo(c, 'noite', t, 1.12); ceu(c, t); glow(c, 960, 640, 1100, '#7A2A10', .5); s = serra(t, 560, .6); g = skia.Path(s); g.lineTo(W, H); g.lineTo(0, H); g.close(); c.drawPath(g, P('#150706')); duna(c, 700, '#0F0505', 1.2, 26); acampamento(c, t, 730, 1050, 30, p=pr(t, e + .1, 1.6)); pal(c, L('THE TENTS', 'AS TENDAS'), 960, 330, 250, 1500, t, z - .1, 'c', sh=1.4)
def c15(c, t, d):
    e, f = ts(15, 1) - .1, ts(15, 2) - .1; k, z = tk(15), tk(15, 1); tr = kw(15, 'thirty', 'trinta'); fundo(c, 'noite', t, 1.12); cy = 200 * cub(pr(t, f, 1.4)); c.save(); c.translate(0, -cy); ceu(c, t); s = serra(t, 470, .5); g = skia.Path(s); g.lineTo(W, H + 300); g.lineTo(0, H + 300); g.close(); c.drawPath(g, P('#150706')); acampamento(c, t, 560, 720, 26, 8, 1., 1., 60, 120)
    c.drawRect(skia.Rect.MakeLTRB(0, 728, W, 1500), P(INK, 1, shader=lin((0, 728), (0, 1290), ['#3A170C', '#120504']))); r = np.random.default_rng(6); [c.drawOval(skia.Rect.MakeXYWH(x, y, 14 + 40 * s_, 8 + 20 * s_), P('#6B3218', .35)) for x, y, s_ in r.random((90, 3)) * (1920, 560, 1) + (0, 740, 0)]
    on = expo(pr(t, f + .1, 1.2)); X, Y = 1330, 1080; on > 0 and (glow(c, X, Y, 620 * on, '#FFB347', .75), c.save(), c.translate(X - 210, Y - 66), c.drawImageRect(img('x_linho'), skia.Rect.MakeXYWH(0, 0, 420, 124), SAMP, pa1(on)), c.restore()); c.restore()
    if t < e: dz(c, t, 15, 0, 110, 130, 104, 1300, sh=1.3)
    elif t < f: dz(c, t, 15, 1, 110, 170, 112, 1500, sh=1.3)
    else:
        n = conta(1, 30, pr(t, f + .1, max(.8, tr - f + .2)))
        if t < f or True: a_ = 1 - cub(pr(t, z - .5, .3)); a_ > 0 and (camada(c, a_), text(c, str(n), 110, 330, 300, 900, IVORY, tr=-.05, sh=1.3, foil=True, mode='none'), text(c, L('DAYS OF MOURNING', 'DIAS DE CHORO'), 118, 420, 56, 800, IVORY, tr=.06, sh=1.4), c.restore()); pal(c, L('RIGHT THERE', 'LOGO ALI'), 110, 330, 250, 1500, t, z - .1, sh=1.4)
def c16(c, t, d):
    k, z, l = tk(16), tk(16, 1), kw(16, 'last', 'última'); indigo(c, t); shade(c, 'b', .7); c.save(); q = cub(pr(t, l - .1, 1.)); c.translate(960, 560); s = 1 + .01 * t; c.scale(s, s); c.translate(-960, -560)
    if t < z - .5: peq(c, L('and no man', 'e ninguém'), 960, 330, t, kw(16, 'and', 'e', 1) - .05, 92, 300, al='c', sai=z - .7); pal(c, L('KNEW', 'SOUBE'), 960, 720, 440, 1600, t, k, 'c', sai=z - .7)
    else: heb(c, 'יָדַע', 1230, 620, 500, 720, foil=True, sh=1.1, p=pr(t, z - .45, 1.2), brilho=.4 * pr(t, l, .5)); pal(c, 'YADA', 120, 470, 190, 560, t, z, color=FOIL); peq(c, L('to know', 'saber'), 126, 570, t, kw(16, 'know', 'saber') - .05, 78, 400, fam='G'); LANG == 'pt' and peq(c, 'conhecer', 126, 660, t, kw(16, 'know', 'conhecer') - .05, 78, 400, fam='G')
    c.restore(); fio(c, t, set(), 3, l)
def c17(c, t, d):
    e, f, k, z = ts(17, 1) - .1, ts(17, 2) - .1, tk(17), tk(17, 1); ws = VERSO.split()
    if t < f:
        fundo(c, 'papel', t, 1.12); X, Y = 1790, 250; v = pr(t, .2, max(1.5, k + .6)); esc = .5 * cub(pr(t, k - .1, .5)); lx = mix(-.05, 1.1, (v * 3) % 1) if v < 1 else 9
        for j, w_ in enumerate(ws):
            m = larg(w_, 132, 560)
            if X - m < 130: X = 1790; Y += 215
            u = (1790 - X) / 1660; lin_ = int((Y - 250) / 215); at = math.exp(-((v * 3 - lin_ - u) * 5) ** 2); heb(c, w_, X, Y, 132, 560, cor=mix_cor('#2A0F08', '#C2410C', at), a=(.35 + .65 * at) * (1 - esc), al='r'); X -= m + 36
        t < k - .2 and peq(c, L('what the verse doesn’t say', 'o que o versículo não diz'), 150, 985, t, .5, 76, 400, '#2A0A08', sh=0, fam='G', sai=k - .4)
        if t > k - .2: pal(c, L('HIDE', 'ESCONDER'), 960, 640, 420, 1500, t, k, 'c', color='#7E1210', sh=0); corta(c, L(480, 260), L(1440, 1660), 520, pr(t, k + .45, .5), VERM, 34); peq(c, L('never appears', 'nunca aparece'), 960, 880, t, k + .7, 84, 500, '#2A0A08', 'c', sh=0)
        return
    u = t - f; fundo(c, 'oxido', t, 1.12); shade(c, 'l', .8, k=.7); est(c, 'x_moises', 1500, 1230, 1120); glow(c, 1500, 300, 500, '#FFB347', .3); peq(c, L('it belongs to', 'ela pertence'), 116, 330, t, f + .1, 78, 300); pal(c, L('THE REST OF HIS LIFE', 'AO RESTO DA VIDA DELE'), 108, 470, 130, 1050, t, kw(17, 'rest', 'resto') - .05); peq(c, L('from the very first', 'desde a primeira'), 116, 700, t, kw(17, 'first', 'primeira') - .3, 78, 300); pal(c, L('PAGE', 'PÁGINA'), 104, 950, 280, 1000, t, z, foil=True)
def c18(c, t, d):
    e, k, n = ts(18, 1) - .12, tk(18), tk(18, 1); h = kw(18, 'hundred', 'cento')
    if t < e:
        fundo(c, 'brasa', t, 1.12); shade(c, 'b', .6)
        if t < k - .3: dz(c, t, 18, 0, 960, 190, 126, 1600, 'c', ate=k - .6)
        botao(c, 960, 560, 1180, t, k - .15, te(18, 0) - .1 if te(18, 0) - .1 > k + .5 else k + .6); peq(c, L('and come along', 'e vem junto'), 960, 850, t, kw(18, 'come', 'vem'), 76, 300, al='c', fam='G'); return
    if t < h + 2.0:
        fundo(c, 'noite', t, 1.12); q = pr(t, h - .1, 1.6); v = conta(0, 120, q); text(c, f'−{v}', 960, 720, 640 * (1 + .015 * (t - e)), 900, IVORY, 'c', -.05, a=pr(t, h - .2, .25), sh=1, foil=True, mode='none'); arcos(c, 960, 540, 470, t, GOLD, .35, p=expo(pr(t, e, 1.))); peq(c, L('let’s go back', 'vamos voltar'), 960, 210, t, e + .2, 78, 300, al='c'); peq(c, L('YEARS', 'ANOS'), 960, 900, t, h + .5, 84, 800, al='c', tr=.14); return
    video(c, 'v_lamp', t, z=1.1); shade(c, 'l', .9, k=.75); u = t - h - 2; i = img('bebe'); w = 1250; hh = w * i.height() / i.width(); glow(c, 760, 760, 700, '#FF9A2E', .35); c.drawImageRect(i, skia.Rect.MakeXYWH(60, 1060 - hh, w, hh), SAMP, skia.Paint(AntiAlias=True)); c.drawRect(TUDO, P(INK, 1, shader=lin((0, 800), (0, 1080), [(INK, 0), (INK, .75)]))); peq(c, L('a mother trying to keep a baby', 'uma mãe tentando deixar um bebê'), 110, 190, t, kw(18, 'mother', 'mãe') - .15, 66, 300, sh=1.4); pal(c, L('QUIET', 'QUIETO'), 102, 420, 250, 900, t, n - .1, sh=1.4)
C1 = {0: c0, 1: c1, 2: c2, 3: c3, 4: c4, 5: c5, 6: c6, 7: c7, 8: c8, 9: (h_verso, 9), 10: (h_enterrou, 10), 11: c11, 12: c12, 13: c13, 14: c14, 15: c15, 16: c16, 17: c17, 18: c18}
