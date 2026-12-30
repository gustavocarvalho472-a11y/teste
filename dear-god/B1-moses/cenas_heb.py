"""B1 · cenas em que o hebraico se monta e se desmonta. Cada função recebe o número da cena (i), então serve no vídeo inteiro e na amostra."""
from b4 import *
from hebraico import *
VERSO = 'וַיִּקְבֹּר אֹתוֹ בַגַּיְ בְּאֶרֶץ מוֹאָב מוּל בֵּית פְּעוֹר וְלֹא יָדַע אִישׁ אֶת קְבֻרָתוֹ עַד הַיּוֹם הַזֶּה'
def h_verso(c, t, d, i):   # Deut 34:6 inteiro: hebraico em cima, tradução embaixo, acendendo juntos
    fundo(c, 'papel', t, 1.12); w = lambda en, pt, n=0, m=0.: kw(i, en, pt, n) + m
    T = [w('buried', 'sepultou'), w('him', 'sepultou') + L(0, .4), w('valley', 'vale'), w('land', 'terra'), w('moab', 'moabe'), w('against', 'frente'), w('beth', 'bete'), w('beth', 'bete') + .35, w('but', 'ninguém') - L(0, .2), w('knoweth', 'soube'), w('man', 'ninguém'), w('sepulchre', 'lugar') - L(.3, 0), w('sepulchre', 'sepultura'), w('unto', 'até'), w('day', 'hoje'), w('day', 'hoje') + .25]
    c.drawRect(skia.Rect.MakeXYWH(1786, 130, 5, 560 * expo(pr(t, .1, 1.))), P(VERM, .8)); hverso(c, t, VERSO, T, 1740, 268, 136, 1560, 1.46, quente={0, 12})
    verso(c, t, i, 0, len(VOZ[i]['words']), 190, 815, 57, 1560, aspas=False, lh=1.3); fonte(c, t, L('DEUTERONOMY 34:6', 'DEUTERONÔMIO 34:6'), 'B', 190, 1010)
def h_enterrou(c, t, d, i):   # vayyikbor aberto em três: e · ELE · enterrou
    v0 = kw(i, 'vayyikbor', 'vayyikbor') - .25; e, k, f = kw(i, 'and', 'e', L(0, 0)), tk(i), ts(i, 2) - .1; b = kw(i, 'built', 'dentro'); s = tk(i, 1); s = 'וַיִּקְבֹּר'
    fundo(c, 'vinho', t, 1.12); glow(c, 960, 520, 900, '#C2410C', .30 + .10 * math.sin(t)); poeira(c, t)
    c.save(); z = 1 + .010 * max(0, t - v0); dx = 170 * cub(pr(t, f, .8)); c.translate(960 + dx, 560); c.scale(z, z); c.translate(-960, -560); on = cub(pr(t, b - .1, .5)); v = {1: .15, 2: .15}; q = cub(pr(t, e - .15, .7)); v = {a: x * q for a, x in v.items()}
    o = heb(c, s, 960, 560, 430, 700, foil=True, sh=1, p=pr(t, v0, 1.5), vaos=v, alfas={l: 1 if l == 1 else 1 - .72 * on for l in range(5)}, cores={1: mix_cor('#FFD977', '#FF5A2C', on)} if on else None); yo = 960 + dx + ((o[1][0] + o[1][1]) / 2 - 960) * z
    peq(c, 'va · yikbor', 960, 180, t, v0 + .3, 66, 460, FOIL, 'c', 'G', sai=e + 1.2 if t < b - .5 else b - .4)
    for (a, z_), s_, tt, x in (((0, 0), L('AND', 'E'), e, GOLD), ((1, 1), L('HE', 'ELE'), e + .3, '#FF6A3C'), ((4, 2), L('BURIED', 'ENTERROU'), k, GOLD)): h = s_ in ('HE', 'ELE'); rotulo(c, o[a][0], o[z_][1], 720, s_, t, tt, 62 if not h else mix(62, 104, on), IVORY if not h else mix_cor(IVORY, '#FF8A5C', on), x, 900, sai=None if h else b - .1)
    c.restore()
    if on: glow(c, yo, 470, 330, '#FF5A2C', .5 * on)
    if t > f:
        S_ = tk(i, 1); X = 250; pal(c, L('ONE PERSON', 'UMA PESSOA SÓ'), yo, 1010, 84, 700, t, kw(i, 'singular', 'singular') + .5, 'c', color=IVORY); u = cub(pr(t, S_ - .5, .9))
        if u: p = skia.Path(); p.moveTo(X, 310); p.cubicTo(X + 40, 700, yo - 300, 760, yo - 40, 470); c.drawPath(trim(p, u), P('#FF6A3C', .9, 6)); c.drawPath(trim(p, u), P('#FF6A3C', .4, 22, 10))
        heb(c, 'יהוה', X, 265, 170, 700, foil=True, sh=1, p=pr(t, S_ - .9, .9)); peq(c, L('THE LORD · v. 5', 'O SENHOR · v. 5'), X, 112, t, S_ - .3, 36, 700, FOIL, 'c', tr=.08)
def serra(t, y=640, k=1.):   # contorno de um monte
    p = skia.Path(); P_ = [(-20, 250), (180, 170), (330, 190), (520, 30), (640, 60), (860, -270), (960, -330), (1050, -260), (1240, -40), (1340, -70), (1560, 130), (1700, 110), (1940, 240)]; p.moveTo(P_[0][0], y + P_[0][1] * k); [p.lineTo(a, y + b * k) for a, b in P_[1:]]; return p
def rio(c, t, x0, x1, y, a=1.):   # faixa de água entre as duas margens
    r = skia.Rect.MakeLTRB(x0, y, x1, H + 10); c.save(); c.clipRect(r); c.drawRect(r, P('#10246E', a, shader=lin((0, y), (0, H), [('#2E55C8', a), ('#071033', a)])))
    for j in range(7):
        p = skia.Path(); yy = y + 16 + j * 34; p.moveTo(x0, yy); [p.lineTo(x, yy + 6 * math.sin(x * .02 + t * 1.6 + j * 1.7)) for x in range(int(x0), int(x1) + 20, 20)]; c.drawPath(p, P('#BBD0FF', a * (.5 - .055 * j), 3))
    c.restore()
def margens(c, t, y, x0, x1, cor='#1A0705'): [c.drawPath(m, P(cor)) for m in (_terra(-20, x0, y, 1), _terra(x1, W + 20, y, -1))]
def _terra(a, b, y, l):
    p = skia.Path(); p.moveTo(a, H + 20); p.lineTo(a, y); p.lineTo(b, y); p.lineTo(b + 26 * l, H + 20) if l > 0 else (p.lineTo(b, H + 20)); p.close(); return p
def h_atravessar(c, t, d, i):   # o pedido: a frase vira o verbo, e o verbo vira ponte
    a, b, e = ts(i, 1) - .1, ts(i, 2) - .1, tk(i, 1) - .15; k = tk(i)
    fundo(c, 'brasa', t, 1.12); s = serra(t); c.save(); q = expo(pr(t, .1, 1.4)); f = 1 - .75 * cub(pr(t, b, .6)); g = skia.Path(s); g.lineTo(W + 20, H); g.lineTo(-20, H); g.close(); c.drawPath(g, P(INK, .55 * q, shader=lin((0, 300), (0, 960), [('#2A0A06', .9 * q), ('#120304', .2 * q)]))); c.drawPath(trim(s, q), P('#FFB347', .45 * f, 20, 12)); c.drawPath(trim(s, q), P(FOIL, f, 5)); c.restore()
    if t < a + .3:
        peq(c, L('that goodly', 'essa boa'), 960, 170, t, kw(i, 'goodly', 'boa') - .1, 84, 300, al='c', sai=a); pal(c, L('MOUNTAIN', 'MONTANHA'), 960, 880, 230, 1500, t, k, 'c', sai=a); return
    u = expo(pr(t, a, .8)); y = 800 + 300 * (1 - u); rio(c, t, 560, 1360, y + 22, u); margens(c, t, y, 560, 1360); homem(c, mix(120, 470, cub(pr(t, a, 2.2))), y + 4, 190, '#0B0304', passo=t * 7 if t < a + 2.2 else None)
    if t < e + .5: s1 = 'אֶעְבְּרָה נָּא'; o = heb(c, s1, 960, 400, 270, 660, cor=IVORY, sh=1, p=pr(t, b - .05, 1.), alfas={l: 1 - cub(pr(t, e, .4)) for l in (0, 4, 5, 6)}, cores={l: mix_cor(IVORY, '#FF6A3C', pr(t, e - .6, .4)) for l in (1, 2, 3)}, a=1 if t < e + .1 else 1 - pr(t, e + .1, .4)); peq(c, L('let me cross, please', 'deixa eu atravessar, por favor'), 960, 560, t, kw(i, 'let', 'deixa') - .05, 74, 460, FOIL, 'c', 'G', sai=e)
    q = back(pr(t, e + .1, .55))
    if q > 0:   # ע ב ר fica de pé sobre o rio, ligando as margens
        c.save(); c.translate(960, y - 6); c.scale(mix(.6, 1, q), mix(.6, 1, q)); w = larg('עבר', 560, 800); heb(c, 'עבר', 0, 0, 560, 800, foil=True, sh=1, a=cl(q * 2), brilho=.5); c.restore(); c.drawLine(mix(960, 540, expo(q)), y + 6, mix(960, 1380, expo(q)), y + 6, P(GOLD, 1, 14)); pal(c, 'AVAR', 90, 250, 150, 500, t, tk(i, 1), color=FOIL); peq(c, L('to cross', 'atravessar'), 96, 335, t, kw(i, 'cross', 'atravessar') - .1, 74, 460, IVORY, fam='G')
    if t > (m := kw(i, 'third', 'terceira')) - .6: c.drawRect(skia.Rect.MakeXYWH(0, 868, W, 220), P(INK, 1, shader=lin((0, 868), (0, 960), [(INK, 0), (INK, .85)]))); fio4(c, t, 3, m, y=1012)
def h_eco(c, t, d, i):   # as três letras saem de um verbo e formam o outro
    k0, k1, b = tk(i) - .3, tk(i, 1) - .2, ts(i, 1) - .1; fundo(c, 'oxido', t, 1.14); shade(c, 'b', .6); shade(c, 'r', .8, '#2A0A06', .6); A, B = 'אֶעְבְּרָה', 'וַיִּתְעַבֵּר'; q = pr(t, k1 - .1, .9); fr = '#FF6A3C'; H_ = pr(t, k1 - .9, .5)
    ya, yb, z = 370, 790, 310; o = heb(c, A, 1190, ya, z, 680, cor=IVORY, sh=.9, p=pr(t, k0, 1.), cores={l: mix_cor(IVORY, fr, H_) for l in (1, 2, 3)}); oo = [(0, 0)] * 6
    if q > 0: oo = heb(c, B, 1190, yb, z, 680, cor=IVORY, sh=.9, p=pr(t, k1 + .15, 1.), cores={3: fr, 4: fr, 5: fr}, alfas={l: 1 if l < 3 else cub(pr(t, k1 + .55, .3)) for l in range(6)})
    if 0 < q < 1:   # letras viajando
        for j in range(3): e = cub(cl(q * 1.35 - j * .15)); x = mix(sum(o[1 + j]) / 2, sum(oo[3 + j]) / 2, e); heb(c, 'עבר'[j], x + 70 * math.sin(e * math.pi), mix(ya, yb, e), z, 680, cor=fr, brilho=.8, a=cl(q * 8) * (1 - cl((q - .85) / .15)))
    peq(c, "e'brah", 130, 270, t, k0 + .1, 84, 460, FOIL, fam='G'); pal(c, L('LET ME CROSS', 'ME DEIXA PASSAR'), 126, 370, 84, 560, t, kw(i, 'cross', 'atravessar'))
    peq(c, "vayyit'abber", 130, 690, t, k1 + .2, 84, 460, FOIL, fam='G'); pal(c, L('HE WAS ANGRY', 'ELE SE IROU'), 126, 790, 84, 560, t, kw(i, 'angry', 'irou'), color='#FF8A5C')
    c.drawLine(130, 520, 130 + 1660 * expo(pr(t, k0 + .4, .9)), 520, P(IVORY, .25, 2.5))
    if t > b:
        m = kw(i, 'echo', 'eco') - .1; peq(c, L('two roots in the dictionary', 'duas raízes no dicionário'), 960, 1010, t, b + .1, 54, 460, IVORY, 'c', 'G', sai=m - .3); pal(c, L('ONE ECHO IN THE EAR', 'UM ECO NO OUVIDO'), 960, 1020, 84, 1500, t, m, 'c', color=GOLD)
        for y in (ya, yb):
            for j in range(4): r = (t - m + .15) * 420 - j * 120; X = sum(o[2]) / 2 if y == ya else sum(oo[4]) / 2; 0 < r < 1000 and c.drawCircle(X, y - 95, r, P(GOLD, .5 * (1 - r / 1000), 4))
def bloco(c, x, y, w, h, l, a=1., s=0):   # pedra do muro, com uma letra gravada
    r = skia.Rect.MakeXYWH(x - w / 2 + 4, y - h / 2 + 4, w - 8, h - 8); rn = np.random.default_rng(s); v = rn.uniform(.82, 1.08); g = lambda h_: '#' + ''.join(f'{int(min(255, int(h_[j:j + 2], 16) * v)):02X}' for j in (1, 3, 5))
    c.drawRoundRect(skia.Rect.MakeXYWH(x - w / 2 + 10, y - h / 2 + 14, w - 8, h - 8), 8, 8, P('#120403', .6 * a, 0, 10)); c.drawRoundRect(r, 8, 8, P(INK, a, shader=lin((x, y - h / 2), (x, y + h / 2), [(g('#B98050'), a), (g('#6E3E22'), a)]))); c.drawLine(x - w / 2 + 12, y - h / 2 + 8, x + w / 2 - 12, y - h / 2 + 8, P('#FFE0B0', .35 * a, 3))
    for dx, dy, cor, al in ((0, 4, '#FFE7BE', .5), (-2, -3, '#1C0803', .85), (0, 0, '#3A1A0C', 1)): heb(c, l, x + dx, y + h * .27 + dy, h * .84, 860, cor=cor, a=al * a)
def h_muro(c, t, d, i):   # pediu para atravessar e bateu num muro feito das mesmas letras
    r, k, b = kw(i, 'ran', 'deu'), tk(i), ts(i, 1) - .15; K2 = tk(i, 1); fundo(c, 'vermelho', t, 1.14); shade(c, 'b', .8); tr = max(0, 1 - (t - k) * 2.2) * (t > k); c.save(); c.translate(9 * tr * math.sin(t * 71), 7 * tr * math.cos(t * 63)); n = 0; w, h = 274, 210
    for j in range(5):
        for m in range(8):
            x = 960 + (m - 3.5) * w + (w / 2 if j % 2 else 0) - 60; y = 1010 - j * h; tt = r - .35 + (k + .1 - r) * (j * 8 + m) / 40 + .1; q = pr(t, tt, .26); n += 1
            if q > 0: bloco(c, x, y - 700 * (1 - q * q), w, h, 'עבר'[(m + j) % 3], cl(q * 3), n)
    c.restore(); homem(c, mix(-60, 300, cub(pr(t, .1, max(.6, r - .2)))), 1060, 250, '#0B0304', passo=t * 7 if t < r - .1 else None)
    if t < b: peq(c, L('He asked to cross', 'Ele pediu para atravessar'), 960, 200, t, OFF[i], 96, 460, al='c', fam='G', sai=r); pal(c, L('A WALL', 'UM MURO'), 960, 640, 380, 1500, t, k, 'c', sh=1.3); return
    e = expo(pr(t, b, .7)); c.drawRect(TUDO, P(INK, .72 * e)); homem(c, 300, 1060, 250, '#0B0304'); c.drawRect(skia.Rect.MakeXYWH(0, 250, W * e, 520), P('#F3E4C6')); c.drawRect(skia.Rect.MakeXYWH(0, 250, W * e, 10), P(VERM)); a_ = SEG[i][1][0]; verso(c, t, i, a_, len(VOZ[i]['words']), 230, 430, 108, 1500, lh=1.35); fonte(c, t - b, L('DEUTERONOMY 3:26', 'DEUTERONÔMIO 3:26'), 'B', 230, 720)
def h_conheceu(c, t, d, i):   # o mesmo verbo no v. 6 e no v. 10
    k, b, e, f = tk(i), ts(i, 1) - .1, ts(i, 2) - .1, tk(i, 1); fundo(c, 'indigo', t, 1.12); shade(c, 'l', .8, '#070A26', .75); shade(c, 't', .5, '#070A26', .6); shade(c, 'b', .5); q0, q1 = pr(t, kw(i, 'yada', 'yada') - .2, 1.), pr(t, f - 1., 1.); fr = GOLD; ap = 1 - .45 * cub(pr(t, e, .5)) * (1 - pr(t, f, .4))
    c.drawLine(110, 540, 110 + 1700 * expo(pr(t, .1, 1.)), 540, P('#AFC0FF', .35, 2.5)); R3 = {0: fr, 1: fr, 2: fr}
    text(c, L('VERSE 6', 'VERSÍCULO 6'), 120, 210, 40, 700, '#AFC0FF', tr=.12, p=pr(t, .2, .5)); heb(c, 'לֹא יָדַע אִישׁ', 1810, 390, 226, 660, cor='#DDE4FF', al='r', sh=.9, p=q0, cores={2: fr, 3: fr, 4: fr}, a=ap); pal(c, L('NO MAN KNEW', 'NINGUÉM SOUBE'), 116, 390, 118, 590, t, k - .25, color=IVORY)
    if t > b:
        p = expo(pr(t, b, .6)); text(c, L('VERSE 10', 'VERSÍCULO 10'), 120, 640, 40, 700, '#AFC0FF', tr=.12, p=p)
        n = cl((t - b - .1) / max(.3, kw(i, 'comes', 'volta') - b)); [c.drawCircle(560 + j * 60, 627, 12 * back(cl(n * 4 - j)), P('#AFC0FF' if j < 3 else GOLD)) for j in range(4) if n * 4 > j]
        dz(c, t, i, 2, 120, 800, 78, 800, ate=f - .5)
        glow(c, 1300, 800, 620, '#FFB347', .42 * cub(pr(t, f - .3, .6))); heb(c, 'יְדָעוֹ יהוה', 1810, 880, 256, 700, foil=True, al='r', sh=1, p=q1, brilho=.4); pal(c, L('THE LORD', 'O SENHOR'), 116, 775, 118, 660, t, f - .45, color=FOIL); pal(c, L('KNEW HIM', 'O CONHECEU'), 116, 895, 118, 660, t, f, color=GOLD)
def h_luz(c, t, d, i):   # o vale escuro com uma única luz
    b, k = ts(i, 1) - .1, tk(i); fundo(c, 'noite', t, 1.12); r = np.random.default_rng(4); [c.drawCircle(x, y, z, P('#DDE4FF', .25 + .5 * abs(math.sin(t * .9 + x)))) for x, y, z in zip(r.uniform(0, W, 90), r.uniform(0, 520, 90), r.uniform(1, 2.8, 90))]
    q = cub(pr(t, k - .5, 1.4)); X, Y = 1400, 905; heb(c, 'ידע', 1400, 560, 600, 860, cor='#7C93F0', a=.13 + .12 * q); duna(c, 640, '#0B0D2C', 1.2, 70); duna(c, 770, '#070719', 3.1, 50); glow(c, X, Y, 700, '#FF9A2E', .16 + .62 * q); glow(c, X, Y, 210, '#FFE3A0', .35 + .6 * q); duna(c, 940, '#030208', 5.2, 34)
    if t < b: pal(c, L('THE SAME VERB', 'O MESMO VERBO'), 120, 360, 170, 1500, t, kw(i, 'same', 'mesmo') - .1, sai=b - .05); return
    peq(c, L('Nobody knows where he is,', 'Ninguém sabe onde ele está,'), 124, 250, t, b + .05, 84, 300); peq(c, L('except the One who', 'a não ser quem'), 124, 370, t, kw(i, 'except', 'não') - .1, 84, 300); pal(c, L('KNEW HIM', 'CONHECIA ELE'), 116, 560, 210, 1000, t, k, color=GOLD)
