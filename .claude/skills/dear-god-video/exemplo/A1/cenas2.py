"""A1 · capítulos II e III (cenas 15 a 39)"""
from pecas import *
rng = np.random.default_rng(11)
# ═════════ II · THE HOUSE
def contorno(cx, cy, r, k, n=90):
    p = skia.Path()
    for i in range(n):
        a = i / n * math.tau; f = 1 + .16 * math.sin(a * 3 + 1.1 + k * .12) + .10 * math.sin(a * 5 + 2.3 - k * .2) + .05 * math.sin(a * 9 + k * .5); x, y = cx + math.cos(a) * r * 1.35 * f, cy + math.sin(a) * r * .82 * f; (p.lineTo if i else p.moveTo)(x, y)
    p.close(); return p
def c15(c, t, d):
    e = ts(15, 1) - .15
    if t < e: capa(c, t, 2, L('THE', 'A'), L('HOUSE', 'CASA'), L('1 Enoch 6–8', '1 Enoque 6–8'), 'indigo', '#0B0D26', ('a_manto', 1650, 1180, 1010)); return
    u = t - e; fundo(c, 'oxido', t, 1.15); z = 1 + .035 * u; c.save(); c.translate(1300, 520); c.scale(z, z); c.rotate(-4 + .6 * u)
    for k in range(15): q = expo(pr(u, .05 * k, 1.1)); pp = contorno(0, 0, 34 + k * 62, k); c.drawPath(trim(pp, q), P(FOIL if k % 4 == 0 else IVORY, .85 if k % 4 == 0 else .32, 4 if k % 4 == 0 else 2))
    c.restore(); shade(c, 'l', .8, k=.7); q = back(pr(t, tk(15) - .05, .45)); glow(c, 1300, 520, 260, '#FF9A3C', .6 * cl(q)); star(c, 1300, 520, 54 * q, GOLD, 1, u * .3); c.drawCircle(1300, 520, 90 + 40 * (u * .8 % 1), P(GOLD, .7 * (1 - u * .8 % 1), 3))
    peq(c, L('MOUNT', 'MONTE'), 130, 420, t, ts(15, 1), 96, 250); pal(c, L('HERMON', 'HERMOM'), 124, 620, 230, 900, t, tk(15), foil=True); rule(c, 130, 460, 670, pr(t, tk(15) + .2, .7), VERM, 8); peq(c, L('northern edge of Israel', 'ponta norte de Israel'), 130, 750, t, kw(15, 'northern', 'ponta') - .1, 60, 500, fam='G')
def serra(x): return 760 - 330 * math.exp(-((x - 1180) / 430) ** 2) - 110 * math.exp(-((x - 480) / 260) ** 2) + 18 * math.sin(x * .02) + 9 * math.sin(x * .051)
def c16(c, t, d):
    e = ts(16, 1) - .12
    if t < e:
        video(c, 'v_nuvem', t + 2, z=1.1 + .03 * t); p = skia.Path(); p.moveTo(0, H)
        for x in range(0, W + 20, 20): p.lineTo(x, serra(x))
        p.lineTo(W, H); p.close(); c.drawPath(p, P('#07040A')); n = int(200 * cub(pr(t, .1, 1.7)))
        for i in range(n): x = 250 + i * 7.4; y = serra(x) + 2; h = 34 + 10 * math.sin(i * 7.7); c.drawLine(x, y, x, y - h, P('#07040A', 1, 5)); c.drawCircle(x, y - h - 5, 4.6, P('#07040A')); c.drawCircle(x, y - h - 12, 7, P(GOLD, .5 + .4 * math.sin(i + t * 3), 1.4))
        dz(c, t, 16, 0, 960, 770, 110, 1700, 'c')
    else:
        u = t - e; fundo(c, 'vinho', t, 1.12); est(c, 'a_perfil', 1500 - 20 * u, 1500, 1500 * (1 + .03 * u), sombra=.6); shade(c, 'l', .8, k=.75); peq(c, L('their leader', 'o líder deles'), 130, 330, t, ts(16, 1), 62, 300); pal(c, L('SEMJAZA', 'SEMIAZA'), 126, 470, 130, 900, t, kw(16, 'semjaza', 'semiaza'), w1=700, sh=.7); k = tk(16); pal(c, L('AFRAID', 'COM MEDO'), 120, 830, 260, 1150, t, k, color='#FF6A45', de=.4, w0=900, w1=500, tr=-.03); 
def c17(c, t, d):
    e = ts(17, 1) - .15
    if t < e: fundo(c, 'noite', t, 1.12); est(c, 'g_barba', 1480, 1300, 1080, escuro=.35 + .1 * math.sin(t)); shade(c, 'l', .7); dz(c, t, 17, 0, 130, 200, 112, 1050); return
    fundo(c, 'brasa', t, 1.12); k = tk(17); f = cub(pr(t, e, ts(17, 3) - e)); R_ = 430
    for i in range(200):
        a = -math.pi / 2 + i / 200 * math.tau; s = rng_o[i]; r = mix(R_ * (1.6 + s), R_, cub(cl(f * 1.6 - s * .5))); c.drawCircle(960 + math.cos(a + (1 - f) * (s - .5)) * r, 540 + math.sin(a + (1 - f) * (s - .5)) * r, 9, P(IVORY, .4 + .6 * f))
    x = pr(t, ts(17, 3) - .05, .5); x > 0 and c.drawCircle(960, 540, R_ + 120 * expo(x), P(IVORY, 1 - x, 6)); c.drawCircle(960, 540, R_ - 34, P(IVORY, .4 * f, 2)); pal(c, L('OATH', 'JURAMENTO'), 960, 610, 230, 690, t, k, 'c'); peq(c, L('they swear an', 'fazem um'), 960, 400, t, ts(17, 1), 56, al='c'); peq(c, L('ALL OF THEM', 'TODOS'), 960, 720, t, ts(17, 2), 54, 800, al='c'); peq(c, L('TOGETHER', 'JUNTOS'), 960, 800, t, ts(17, 3), 54, 800, FOIL, 'c')
rng_o = rng.random(200)
def c18(c, t, d):
    e = ts(18, 1)
    if t < e - .15: fundo(c, 'vinho', t, 1.12); dz(c, t, 18, 0, 960, 360, 150, 1500, 'c'); return
    u = t - e; fundo(c, 'vermelho', t, 1.12); s = L('BEFORE', 'ANTES'); est(c, 'a_asas', 960, 1500 + 230 * cub(pr(t, e + .5, 2.2)), 1000, escuro=.7, sombra=.3); pal(c, s, 960, 640, 520, 1760, t, e, 'c', sh=1); peq(c, L('they came down', 'de descer'), 960, 800, t, kw(18, 'they', 'de', 1 if LANG == 'en' else 0), 92, 300, al='c', sh=1)
def pts2(x0, x1, y0, y1, n, seed):
    r = np.random.default_rng(seed); k = int(math.sqrt(n * (x1 - x0) / (y1 - y0))) + 1; o = []
    for i in range(n): o.append((x0 + (i % k + .5) * (x1 - x0) / k + r.normal(0, 5), y0 + (i // k + .5) * (y1 - y0) / (n / k) + r.normal(0, 5)))
    return o
PA, PB = pts2(90, 640, 170, 910, 200, 1), pts2(1280, 1830, 170, 910, 200, 2)
def c19(c, t, d):
    fundo(c, 'noite', t, 1.12); k = tk(19); pontos(c, t, PA, GOLD, .7, 8, pr(t, 0, .8)); pontos(c, t, PB, VERM, .7, 8, pr(t, .5, .8)); f = pr(t, k, 2.4)
    for i in range(200):
        q = expo(cl(f * 3 - i / 100)); 
        if q > 0: (x0, y0), (x1, y1) = PA[i], PB[(i * 37) % 200]; c.drawLine(x0, y0, mix(x0, x1, q), mix(y0, y1, q), P(FOIL, .22, 1.6))
    peq(c, L('200 WATCHERS', '200 VIGILANTES'), 365, 110, t, .2, 34, 700, GOLD, 'c', tr=.12); peq(c, L('200 WOMEN', '200 MULHERES'), 1555, 110, t, .7, 34, 700, '#FF7A5C', 'c', tr=.12); peq(c, L('each one', 'cada um'), 960, 440, t, kw(19, 'each', 'cada'), 60, al='c'); pal(c, L('CHOSE', 'ESCOLHEU'), 960, 620, 210, 660, t, k, 'c'); peq(c, L('one woman', 'uma mulher'), 960, 720, t, kw(19, 'one', 'uma', 1 if LANG == 'en' else 0), 60, al='c')
def c20(c, t, d):
    e = ts(20, 3) - .15
    if t < e:
        fundo(c, 'papel', t, 1.1); t > ts(20, 1) - .2 and papel(c, 'folha2', 960, 590, 760, 940, -3 + t, pr(t, ts(20, 1) - .2, .5), 12, 1.1, .5, .5, .55); dz(c, t, 20, 0, 960, 400, 140, 1600, 'c', color='#2A0A08', key=VERM, sh=0) if t < ts(20, 1) + .2 else None
        for j, s in enumerate((L('NO NAMES', 'NENHUM NOME'), L('NO WEDDINGS', 'NENHUM CASAMENTO'))): carimbo(c, s, (620, 1240)[j], (420, 730)[j], fit(s, 150, 900, .04, 980), t, ts(20, 1 + j), (-7, 4)[j], ('#A3150F', '#2A0A08')[j])
        return
    u = t - e; fundo(c, 'noite', t, 1.12); k = tk(20)
    for j, n in enumerate(('m_palmira', 'm_severa', 'm_retrato', 'm_ouro', 'm_palmira2')):
        x = 230 + j * 365; q = expo(pr(u, j * .14, .7)); est(c, n, x, 800 + 80 * (1 - q), 540 + 8 * u, a=q, escuro=.25 + .6 * cub(pr(t, k - .3, .6)), sombra=.5); w = 250; c.drawRect(skia.Rect.MakeXYWH(x - w / 2, 850, w * expo(pr(u, .5 + j * .14, .6)), 46), P(IVORY, .92)); b = (u * 1.6 + j * .3) % 1 < .5; b and c.drawLine(x - w / 2 + 14, 858, x - w / 2 + 14, 888, P(INK, .9, 3))
    shade(c, 't', .75, k=.3); dz(c, t, 20, 3, 120, 40, 74, 1700, key=VERM) if t < k + .02 else pal(c, L('NOT ONE NAME', 'NENHUM NOME'), 960, 560, 260, 1720, t, k, 'c', VERM, 1.1)
def c21(c, t, d):
    u = t; c.save(); z = 1.12 - .02 * t; c.translate(960, 540); c.scale(z, z); c.translate(-960, -540 - 14 * t); cover(c, img('f_pedra'), (-120, -80, W + 120, H + 160), 1.12); N_ = L(['SEMJAZA', 'RAMIEL', 'KOKABIEL', 'BARAKIEL', 'AZAZEL'], ['SEMIAZA', 'RAMIEL', 'KOKABIEL', 'BARAQUIEL', 'AZAZEL'])
    for j, s in enumerate(N_): t0 = ts(21, j + 1); grava(c, s, 200, 310 + j * 160, 138, 900, cub(pr(t, t0 - .08, .3)), 'l', .0, luz=pr(t, t0, 1.1)); text(c, f'0{j+1}', 110, 300 + j * 160, 36, 600, '#5A2E16', a=pr(t, t0, .3), mode='none')
    c.restore(); est(c, 'a_cabelo', 1500, 1230, 1050 * (1 + .01 * t), escuro=.15); c.drawRect(skia.Rect.MakeWH(W, H), P(INK, 1, shader=rad((700 + 60 * t, 480), 1250, [('#1A0803', 0), ('#1A0803', .25), ('#0E0402', .9)], [0, .5, 1])))
    if t < ts(21, 1): fala(c, t, linhas(21, *SEG[21][0], 130, 1500, GOLD), 130, 300, 130, some=ts(21, 1) - .15, sh=1.)
def c22(c, t, d):
    video(c, 'v_fogo', t, z=1.06 + .03 * t); c.drawRect(skia.Rect.MakeWH(W, H), P('#FFA54A', .75, blend=skia.BlendMode.kMultiply)); shade(c, 'l', .85, k=.8); k = tk(22); dz(c, t, 22, 0, 130, 280, 118, 1000); peq(c, L('They brought', 'Trouxeram'), 130, 560, t, ts(22, 1), 70, 400); pal(c, L('SECRETS', 'SEGREDOS'), 122, 800, 300, 1500, t, k, foil=True, sh=1.1)
def c23(c, t, d):
    fundo(c, 'oxido' if t < ts(23, 1) - .1 else 'vinho' if t < ts(23, 3) - .1 else 'noite', t, 1.12)
    I_ = [('raiz', kw(23, 'charms', 'encantamentos'), L('CHARMS & ROOTS', 'ENCANTOS E RAÍZES')), ('espada', kw(23, 'swords', 'espadas'), L('SWORDS', 'ESPADAS')), ('escudo', kw(23, 'shields', 'escudos'), L('SHIELDS', 'ESCUDOS')), ('bracelete', kw(23, 'bracelets', 'braceletes'), 'BRACELETS' if LANG == 'en' else 'BRACELETES'), ('pedra', ts(23, 4), L('PRECIOUS STONES', 'PEDRAS PRECIOSAS')), ('olho', ts(23, 5), L('PAINT FOR THE EYES', 'PINTURA PROS OLHOS'))]
    a = max([j for j, x in enumerate(I_) if t >= x[1] - .1], default=-1)
    for j, (n, t0, s) in enumerate(I_):
        q = pr(t, .05 + j * .09, .5); at = cub(pr(t, t0 - .1, .35)) * (1 - (cub(pr(t, I_[j + 1][1] - .1, .4)) if j < 5 else 0)); on = pr(t, t0 - .1, .5); x, y = 370 + (j % 3) * 590, 330 + (j // 3) * 430; w = 520 + 40 * at; h = 370 + 34 * at; r = skia.Rect.MakeXYWH(x - w / 2, y - h / 2 + 30 * (1 - expo(q)), w, h)
        c.drawRect(r, P(VERM if at > 0 else INK, mix(.30, .95, at) * expo(q))); c.drawRect(r, P(GOLD, (.35 + .6 * at) * expo(q), 2.5)); icone(c, n, x, y - 34, 1.05 + .22 * at, on, IVORY if at > .3 else GOLD, 6); text(c, s, x, r.bottom() - 34, fit(s, 40, 800, .06, w - 50), mix(500, 900, at), IVORY, 'c', .06, a=cl(on * 2), sh=.4, mode='none')
def c24(c, t, d):
    video(c, 'v_lamp', t, z=1.12 + .02 * t, fx=.35); shade(c, 'l', .55, k=.6); dz(c, t, 24, 0, 120, 700, 84, 1200); dz(c, t, 24, 1, 120, 660, 104, 1100, key=FOIL); dz(c, t, 24, 2, 120, 640, 84, 1200, ate=99)
def c25(c, t, d):
    e = ts(25, 1); f = 1 - cub(pr(t, e - .7, .6)); fill(c, '#050203'); video(c, 'v_lamp', t + 3, z=1.2, fx=.35, a=f); f < 1 and glow(c, 1290 - 20 * t, 330 - 60 * (t - e), 200, '#8A7A70', .10 * (1 - pr(t, e, 2.2))); dz(c, t, 25, 0, 120, 700, 92, 1200)
    peq(c, L('But what comes next,', 'Mas o que vem a seguir,'), 960, 440, t, e, 64, al='c'); k = ts(25, 2); pal(c, L('ENOCH DESCRIBES', 'ENOQUE DESCREVE'), 960, 620, 200, 1600, t, k, 'c', sh=.3); selo(c, 'E', 960, 700, pr(t, k + .3, .5), 'c', 1.2)
def c26(c, t, d):
    fundo(c, 'brasa', t, 1.1); g = tk(26); q = cub(pr(t, g - .1, .4)); cresce = 1 + 4.4 * pr(t, ts(26, 1), d - ts(26, 1) + .1) ** 1.7; hy = 260 * cresce
    for i in range(24): y = 1000 - i * 60; c.drawLine(1010, y, 1010 + (70 if i % 5 == 0 else 34), y, P(IVORY, .55, 3)); i % 5 == 0 and text(c, str(i // 5 * 5), 990, y + 10, 30, 600, IVORY, 'r', a=.7, mode='none')
    c.drawLine(1010, 0, 1010, 1000, P(IVORY, .55, 3)); est(c, 'g_colosso', 1440, 1000 + 10 * cresce ** 2.2, hy * 1.12 / .84, a=q, corte=.84); fill(c, INK, 0); pal(c, L('BORN', 'NASCEM'), 120, 420, 220, 800, t, g, sai=ts(26, 1)); dz(c, t, 26, 1, 120, 330, 130, 800, ate=99, sh=1)
def c27(c, t, d):
    T3 = [ts(27, 0), ts(27, 1), ts(27, 3)]; j = sum(t >= x - .12 for x in T3) - 1; fundo(c, 'vermelho', t, 1.1); cover(c, img('gigante'), (900, 0, W, H), 1.05 + .02 * t, .5, .25, .9); c.drawRect(skia.Rect.MakeWH(W, H), P(INK, 1, shader=lin((900, 0), (1350, 0), [('#5A0E10', 1), ('#5A0E10', 0)]))) ; N_ = L(['EVERYTHING GROWN', 'THE PEOPLE', 'EACH OTHER'], ['TUDO QUE PLANTAM', 'AS PESSOAS', 'UNS AOS OUTROS'])
    for i, s in enumerate(N_):
        q = expo(pr(t, T3[i] - .1, .7)); at = q * (1 - (cub(pr(t, T3[i + 1] - .1, .5)) if i < 2 else 0)); y = 180 + i * 290; w = (680, 900, 1240)[i] * q; q and c.drawRect(skia.Rect.MakeXYWH(0, y, w, 200), P(INK if i < 2 else IVORY, .55 + .4 * at)); text(c, f'0{i+1}', w - 40, y + 60, 34, 600, GOLD if i < 2 else VERM, 'r', a=q, tr=.06, mode='none'); text(c, s, 108, y + 158, fit(s, (84, 104, 150)[i], 900, -.03, w - 160) if w > 300 else 1, mix(500, 900, at), IVORY if i < 2 else '#7E1210', tr=-.03, a=q * (.6 + .4 * at), mode='none')
def c28(c, t, d):
    e, m, f = ts(28, 3) - .12, ts(28, 4) - .12, ts(28, 5) - .1
    if t < e:
        fundo(c, 'areia', t, 1.12); est(c, 'g_colosso', 1380, 1600, 1500 * (1 + .012 * t), corte=.84); shade(c, 'l', .5, '#5A2408', .7); k = tk(28); pal(c, L('GIANTS', 'GIGANTES'), 110, 460, 290, 1180, t, k, sh=.8); peq(c, L('MIGHTY MEN', 'VALENTES'), 118, 620, t, ts(28, 1), 92, 300, sh=1); peq(c, L('MEN OF RENOWN', 'HOMENS DE FAMA'), 118, 740, t, ts(28, 2), 92, 700, FOIL, sh=1); selo(c, 'B', 118, 840, pr(t, .4, .5), s=1.2)
    elif t < m: fundo(c, 'vermelho', t, 1.15); s = L('CATASTROPHE', 'CATÁSTROFE'); est(c, 'g_colosso', 960, 1640, 1500, escuro=.86, corte=.84); pal(c, s, 960, 640, 340, 1780, t, kw(28, 'catastrophe', 'catástrofe'), 'c', sh=1); selo(c, 'E', 960, 740, pr(t, e + .3, .5), 'c', 1.2); peq(c, L('Enoch calls them a', 'Enoque os chama de'), 960, 320, t, e + .1, 64, al='c')
    else:
        fill(c, '#070304'); glow(c, 960, 560, 620, '#C8641E', .16 * pr(t, f, 1.6)); dz(c, t, 28, 4, 960, 400, 76, 1300, 'c'); s = L('my son.', 'meu filho.'); q = cub(pr(t, f, .9)); text(c, s, 960, 575, 120 + 3 * (t - f), 500, FOIL, 'c', a=q, fam='G', mode='none')
def c29(c, t, d):
    e = ts(29, 1) - .12; k = kw(29, 'subscribe', 'inscreva')
    if t < e:
        fundo(c, 'papel', t, 1.1); est(c, 'm_ouro', 1480, 1230, 1050, sombra=.6); arcos(c, 1480, 540, 460, t, '#8E1A12', .45); dz(c, t, 29, 0, 130, 130, 92, 960, color='#2A0A08', key=VERM, sh=0, ate=k - .15); q = back(pr(t, k - .25, .45)); cl_ = pr(t, k + .55, .18); 
        if q > 0:
            s = L('SUBSCRIBED', 'INSCRITO') if cl_ >= 1 else L('SUBSCRIBE', 'INSCREVA-SE'); z = (.6 + .4 * q) * (1 - .08 * math.sin(math.pi * cl_)); c.save(); c.translate(560, 560); c.scale(z, z); r = skia.Rect.MakeXYWH(-370, -85, 740, 170); c.save(); c.translate(0, 16); c.drawRoundRect(r, 85, 85, P('#4A0A06', .5, 0, 20)); c.restore(); c.drawRoundRect(r, 85, 85, P('#3A2A26' if cl_ >= 1 else VERM)); text(c, s, 0, 27, 76, 900, IVORY, 'c', .02, mode='none'); c.restore()
            m = expo(pr(t, k - .1, .6)); X, Y = mix(1100, 760, m), mix(1000, 600, m); p = skia.Path(); [(p.lineTo if i else p.moveTo)(X + a * 1.5, Y + b * 1.5) for i, (a, b) in enumerate(((0, 0), (0, 58), (14, 46), (24, 68), (34, 63), (25, 42), (43, 42)))]; p.close(); c.drawPath(p, P(INK)); c.drawPath(p, P(IVORY, 1, 5))
    else: fill(c, '#070304'); fundo(c, 'pedra', t, 1.2); fill(c, INK, .35); peq(c, L('Now,', 'Agora,'), 960, 380, t, ts(29, 1), 90, 300, al='c'); s = L('THE SENTENCE', 'A SENTENÇA'); q = cub(pr(t, tk(29) - .15, .3)); grava(c, s, 960, 640, fit(s, 280, 900, -.02, 1660), 900, q, tr=-.02, luz=pr(t, tk(29), 1.4))
# ═════════ III · THE VERDICT
ANJ = [('a_cabelo', L('URIEL', 'URIEL'), L('to Noah', 'a Noé'), 'areia'), ('a_manto', L('RAPHAEL', 'RAFAEL'), L('to Azazel', 'a Azazel'), 'indigo'), ('a_perfil', L('GABRIEL', 'GABRIEL'), L('to the giants', 'aos gigantes'), 'oxido'), ('a_miguel', L('MICHAEL', 'MIGUEL'), L('to Semjaza', 'a Semiaza'), 'brasa')]
def colunas(c, t, ws, on, nomes=True, falta=0.):
    """ws = larguras relativas das 4 colunas; on = brilho 0-1 de cada"""
    tot = sum(ws); x = 0.
    for j, (n, s, sub, bg) in enumerate(ANJ):
        w = ws[j] / tot * W
        if w < 2: x += w; continue
        def f(j=j, n=n, x=x, w=w, bg=bg, s=s):
            fundo(c, bg, t + j * 7, 1.15); h = {'a_cabelo': 980, 'a_manto': 1180, 'a_perfil': 960, 'a_miguel': 1300}[n]; est(c, n, x + w / 2, {'a_miguel': 1420}.get(n, 1230), h * mix(.9, 1.0, on[j]), escuro=.72 * (1 - on[j])); 
            c.drawRect(skia.Rect.MakeWH(W, H), P(INK, 1, shader=lin((0, H), (0, 520), [(INK, .85), (INK, 0)])))
            if nomes: z = fit(s, 120, 900, -.03, max(60, w - 60)); text(c, s, x + w / 2, 960, z, mix(300, 900, on[j]), IVORY, 'c', -.03, sh=.9, mode='none', a=mix(.55, 1, on[j])); w > 300 and text(c, ANJ[j][2], x + w / 2, 1020, 38, 500, FOIL, 'c', a=on[j], fam='G', mode='none')
        janela(c, x, x + w, f); x += w; j < 3 and c.drawLine(x, 0, x, H, P(INK, 1, 8))
def c30(c, t, d):
    e = ts(30, 1) - .12
    if t < e: capa(c, t, 3, L('THE', 'A'), L('VERDICT', 'SENTENÇA'), L('1 Enoch 10', '1 Enoque 10'), 'vermelho', '#1E0506', ('a_perfil', 1690, 1150, 760)); return
    q = [back(pr(t, e + .1 + j * .16, .6)) for j in range(4)]; fill(c, INK); k = tk(30); on = [cub(pr(t, k + j * .12, .5)) for j in range(4)]; colunas(c, t, [1] * 4, on, True)
    for j in range(4): c.drawRect(skia.Rect.MakeXYWH(j * 480, 0, 480, H * (1 - cl(q[j]))), P(INK))
    shade(c, 't', .7, k=.35); s = L('FOUR ANGELS. FOUR ORDERS.', 'QUATRO ANJOS. QUATRO ORDENS.'); text(c, s, 960, 170, fit(s, 104, 900, -.03, 1650), 900, IVORY, 'c', -.03, p=pr(t, k - .1, .6), sh=1)
def abre(c, t, j, sair=None):
    p = cub(pr(t, 0, .55)); ws = [mix(1, .16 if i != j else 3.4, p) for i in range(4)]; colunas(c, t, ws, [mix(.0, 1, p) if i == j else 0 for i in range(4)], nomes=False); x = sum(ws[:j]) / sum(ws) * W; w = ws[j] / sum(ws) * W; return x, w, p
def rotulo(c, t, i, j, x, al_x=60):
    s = ANJ[j][1]; q = expo(pr(t, .1, .5)); c.drawRect(skia.Rect.MakeXYWH(x + al_x - 26, 98, (measure(s, 62, 800, .08) + 60) * q, 104), P(INK, .92)); text(c, s, x + al_x, 170, 62, 800, GOLD, tr=.08, p=pr(t, .15, .5), sh=.8); 
def c31(c, t, d):
    x, w, p = abre(c, t, 0); shade(c, 'b', .7, k=.5); rotulo(c, t, 31, 0, x); k = tk(31); peq(c, L('goes to', 'vai a'), x + 64, 622, t, k - .35, 56, sai=ts(31, 1) - .1); pal(c, L('NOAH', 'NOÉ'), x + 56, 800, 200, 700, t, k, sai=ts(31, 1) - .1); s = L('A FLOOD IS COMING', 'VEM UM DILÚVIO'); pal(c, s, x + 56, 800, 190, w - 130, t, ts(31, 1), foil=True); pal(c, L('HIDE.', 'ESCONDA-SE.'), x + 56, 985, 170, w - 130, t, ts(31, 2), color=VERM, sh=1)
def pedras(c, p, seed=5):
    r = np.random.default_rng(seed)
    for i in range(70):
        q = cl(p * 1.5 - i / 140); 
        if q <= 0: continue
        x, y, s = r.random() * 1500 + 180, 1040 - i * 13 + r.normal(0, 30), 95 + r.random() * 90; yy = mix(-200, y, q ** 2.2); c.save(); c.translate(x, yy); c.rotate(r.random() * 360 * (1 if q < 1 else 1)); n = 7; pp = skia.Path(); rr = np.random.default_rng(i)
        for k in range(n): a = k / n * math.tau; z = s * (.75 + .4 * rr.random()); (pp.lineTo if k else pp.moveTo)(math.cos(a) * z, math.sin(a) * z * .8)
        pp.close(); c.save(); c.clipPath(pp, True); g = img('f_pedra'); u_, v_ = rr.random() * 900, rr.random() * 500; c.drawImageRect(g, skia.Rect.MakeXYWH(u_, v_, 500, 500), skia.Rect.MakeXYWH(-s * 1.2, -s * 1.2, s * 2.4, s * 2.4), SAMP, None); c.drawRect(skia.Rect.MakeLTRB(-s * 2, -s * 2, s * 2, s * 2), P(INK, 1, shader=lin((-s, -s), (s * .7, s), [('#2A1408', .55), ('#0A0304', .97)]))); c.restore(); c.drawPath(pp, P('#050203', .7, 5, 3)); c.restore()
def c32(c, t, d):
    x, w, p = abre(c, t, 1); k = tk(32); b, dk, fc = ts(32, 1), ts(32, 2), ts(32, 3); shade(c, 'b', .7, k=.5)
    if t >= dk: fill(c, '#020103', .55 * cub(pr(t, dk, .7)))
    if t >= fc: pedras(c, pr(t, fc, 2.6)); shade(c, 't', .75, k=.65)
    rotulo(c, t, 32, 1, x); peq(c, L('goes to', 'vai a'), x + 64, 622, t, k - .35, 56, sai=b - .1); pal(c, 'AZAZEL', x + 56, 830, 230, 1000, t, k, sai=b - .1)
    if t < fc: 
        s = L('BIND HIM', 'AMARRE'); pal(c, s, x + 56, 800, 220, 1100, t, b, sai=dk - .1); peq(c, L('hand and foot', 'mãos e pés'), x + 62, 910, t, b + .6, 72, sai=dk - .1); 
        for i in range(2): corta(c, x, x + w, 430 + i * 90, pr(t, b + .1 + i * .25, .4), '#D9B98A', 20) if t < dk else None
        pal(c, L('INTO THE DARKNESS', 'NA ESCURIDÃO'), x + 56, 800, 220, 1330, t, dk + .2, w0=900, w1=200)
    s = L('NEVER SEES LIGHT', 'NUNCA VEJA A LUZ'); peq(c, L('Cover his face, so that he', 'Cubra o rosto dele, para que'), 960, 330, t, fc, 70, al='c', sh=1); pal(c, s, 960, 520, 220, 1600, t, kw(32, 'never', 'nunca'), 'c', sh=1.2)
def c33(c, t, d):
    x, w, p = abre(c, t, 2); e = ts(33, 1); shade(c, 'b', .75, k=.55); rotulo(c, t, 33, 2, x); peq(c, L('goes to the', 'vai aos'), x + 64, 622, t, .5, 56, sai=e - .1); pal(c, L('GIANTS', 'GIGANTES'), x + 56, 850, 270, 1150, t, tk(33), sai=e - .1)
    if t > e - .1:
        q = cub(pr(t, e, .7)); f = kw(33, 'none', 'nenhum'); g = 1 - cub(pr(t, f, .7)); fundo(c, 'vermelho', t, 1.12); im = pr(t, e + .7, .12) * (1 - pr(t, e + .82, .5)); est(c, 'g_colosso', mix(-300, 520, q) - 50 * im, 1260, 960, a=1, corte=.84, escuro=1 - g); est(c, 'g_barba', mix(2220, 1400, q) + 50 * im, 1260, 960, escuro=1 - g); fill(c, IVORY, .5 * im); shade(c, 'b', .8, k=.5); pal(c, L('AGAINST EACH OTHER', 'UNS CONTRA OS OUTROS'), 960, 850, 190, 1700, t, kw(33, 'against', 'contra'), 'c', sai=f - .1); pal(c, L('UNTIL NONE ARE LEFT', 'NÃO SOBRAR NENHUM'), 960, 850, 190, 1700, t, f, 'c', w0=900, w1=300, sh=1)
def c34(c, t, d):
    e, m, f = ts(34, 1) - .1, ts(34, 2) - .1, ts(34, 3); n = kw(34, 'seventy', 'setenta')
    if t < e: x, w, p = abre(c, t, 3); shade(c, 'b', .75, k=.55); rotulo(c, t, 34, 3, x); peq(c, L('goes to', 'vai a'), x + 64, 530, t, .5, 56); pal(c, L('SEMJAZA', 'SEMIAZA'), x + 56, 730, 230, 1150, t, tk(34)); peq(c, L('and all the angels who took wives', 'e a todos os anjos que tomaram esposas'), x + 62, 850, t, kw(34, 'and', 'e', 1), L(66, 60), 400, sh=1)
    elif t < m:
        fundo(c, 'pedra', t, 1.15); fill(c, INK, .25); v = min(70, int(70 * cub(pr(t, e, max(.5, n - e + .1))))); 
        for i in range(70): q = cl(v - i); X = 190 + (i % 35) * 45; Y = 820 + (i // 35) * 110; q and c.drawLine(X, Y, X + 4 * math.sin(i), Y + 80, P('#2B1408', .85, 9))
        grava(c, str(max(v, 1)), 960, 650, 640, 900, 1, tr=-.05, luz=pr(t, n, 1.6)); peq(c, L('BOUND UNDER THE EARTH', 'PRESOS DEBAIXO DA TERRA'), 960, 130, t, e + .1, 48, 700, '#2B1408', 'c', tr=.12, sh=0); peq(c, L('GENERATIONS', 'GERAÇÕES'), 960, 765, t, n + .4, 66, 800, '#2B1408', 'c', tr=.2, sh=0)
    else: fill(c, '#070304'); g = cub(pr(t, f - .2, 1.2)); est(c, 'g_barba', 960, 1560, 1600 * (1 + .015 * (t - m)), a=g, escuro=.25); shade(c, 'b', .95, k=.65); peq(c, L('But first,', 'Mas antes,'), 960, 520, t, m + .1, 90, al='c', sai=f - .1); pal(c, L('WATCH THEIR SONS DIE', 'VER OS FILHOS MORREREM'), 960, 940, 210, 1720, t, f + .2, 'c', VERM, 1.2, vivo=.008)
def c35(c, t, d):
    e = ts(35, 2) - .1; q = cub(pr(t, e, .8)); k = tk(35); fill(c, INK); W5 = mix(0, 384, q); c.save(); c.scale((W - W5) / W, 1); colunas(c, t, [1] * 4, [mix(1, .25, q) if t > ts(35, 1) or j < 99 else 0 for j in range(4)], q < .3); c.restore(); x = W - W5
    if q > 0: fill_r(c, x, '#050203'); pa = arch(x + W5 / 2, 860, 270 * q + 1, 620); on = back(pr(t, k, .5)); c.drawPath(pa, P(GOLD, .10 + .06 * math.sin(t * 3))); c.drawPath(trim(pa, pr(t, e + .2, 1.1)), P(GOLD, 1, 5)); text(c, '?', x + W5 / 2, 660, 330 * mix(.5, 1, on), 900, GOLD, 'c', a=cl(on * 2), mode='none')
    for j in range(4): text(c, str(j + 1), (j + .5) * (W - W5) / 4, 170, 110, 900, IVORY, 'c', sh=1, p=pr(t, (ts(35, 1) + j * .12), .4))
    if t > e: shade(c, 'b', .8, k=.4); pal(c, L('WHO IS MISSING?', 'QUEM ESTÁ FALTANDO?'), 90, 960, 190, 1330, t, kw(35, 'who', 'quem'), sh=1.1)
def fill_r(c, x, h): c.drawRect(skia.Rect.MakeLTRB(x, 0, W, H), P(h))
def c36(c, t, d):
    fundo(c, 'papel', t, 1.1); N_ = L(['THE LEADERS', 'THE HUSBANDS', 'THE CHILDREN', 'THE WIVES'], ['OS LÍDERES', 'OS MARIDOS', 'OS FILHOS', 'AS ESPOSAS']); f = ts(36, 4); dk = cub(pr(t, ts(36, 3) - .1, .6))
    for j, s in enumerate(N_):
        t0 = ts(36, j); q = pr(t, t0 - .05, .5); y = 260 + j * 215; a = 1 if j == 3 else 1 - .72 * dk; text(c, s, 130, y, 128, 900 if j < 3 else 900, '#2A0A08' if j < 3 else VERM, tr=-.03, p=q, a=a, sh=0); rule(c, 130, 1790, y + 62, q, '#2A0A08', 2, .3)
        if j < 3: c.save(); w_ = kw(36, 'judged', 'julgados', j); q2 = pr(t, w_, .2); q2 and carimbo(c, L('JUDGED', 'JULGADOS'), 1500, y - 20, 92, t, w_, (-5, 4, -3)[j], '#A3150F'); c.restore()
    if t > f - .1: r = skia.Rect.MakeXYWH(1230, 805, 560, 140); q = pr(t, f, .5); pe = P('#2A0A08', .8 * q, 5); pe.setPathEffect(skia.DashPathEffect.Make([22, 16], t * 30)); c.drawRoundRect(r, 10, 10, pe); s = L('not mentioned', 'nem citadas'); text(c, s, 1510, 897, 62, 500, '#2A0A08', 'c', a=q, fam='G', mode='none')
def c37(c, t, d):
    a, b = ts(37, 1) - .1, ts(37, 2) - .1
    if t < a: fundo(c, 'noite', t, 1.1); cover(c, img('folha1'), (980, 0, W, H), 1.1 + .03 * t, .5, .3, .55); shade(c, 'l', .6, k=.8); dz(c, t, 37, 0, 130, 230, 124, 1050); selo(c, 'B', 136, 900, pr(t, .3, .5), s=1.3)
    elif t < b: u = t - a; pint(c, 'cadeia', u, 1.12, .03, .5, .75, 0, .02); shade(c, 'l', .85, k=.8); fonte(c, t, L('JUDE 6', 'JUDAS 6'), 'B', 130, 990, IVORY, a); dz(c, t, 37, 1, 130, 200, 112, 900, sh=1); k = tk(37); 
    else: fill(c, '#070304'); fundo(c, 'noite', t, 1.15); est(c, 'm_velada', 1450, 1300, 1200, corte=.87, escuro=.9 - .2 * math.sin((t - b) * .8)); dz(c, t, 37, 2, 130, 260, 130, 1000, key=VERM, ate=99)
def c38(c, t, d):
    a, b, m = ts(38, 1) - .1, ts(38, 2) - .1, ts(38, 3) - .15
    if t < m:
        fundo(c, 'indigo' if t < a else 'vinho' if t < b else 'oxido', t, 1.12); est(c, 'm_chora', 1450, 1420 - 8 * t, 1500, escuro=.0 if t < a else .15); shade(c, 'l', .75, k=.75); dz(c, t, 38, 0, 130, 200, 112, 1000); 
        s = L('HUSBANDS', 'MARIDOS')
        if a < t < b: c.drawRect(skia.Rect.MakeWH(W, H), P(INK, 1, shader=lin((0, H), (0, H - 1300 * cub(pr(t, a + .2, 2)) - 1), [('#050203', 1), ('#050203', .8), ('#050203', 0)], [0, .6, 1])))
        pal(c, s, 120, 520, 210, 1000, t, ts(38, 1), sai=b - .1); peq(c, L('buried alive', 'enterrados vivos'), 128, 640, t, kw(38, 'buried', 'enterrados'), 86, sai=b - .1); pal(c, L('SONS', 'FILHOS'), 120, 520, 260, 1000, t, ts(38, 2)); peq(c, L('who killed one another', 'que mataram uns aos outros'), 128, 640, t, ts(38, 2) + .5, L(80, 70))
    else: u = t - m; video(c, 'v_mar2', u, z=1.1 + .04 * u); k = tk(38); shade(c, 'l', .5, k=.7); peq(c, L('And the', 'E a'), 960, 330, t, m + .1, 80, al='c', sh=1); pal(c, L('WATER', 'ÁGUA'), 960, 690, 460, 1700, t, k, 'c', sh=1); peq(c, L('was still coming', 'ainda estava por vir'), 960, 830, t, k + .5, 84, al='c', sh=1)
def c39(c, t, d):
    b = ts(39, 1) - .1; e = ts(39, 3) - .1; ids = [i for i in range(8)]; pint(c, 'diluvio' if t < e else 'arca', t if t < e else t - e, 1.08, .02, .4, .5, .02); fill(c, INK, .35 if t < e else .55); shade(c, 'b', .75, k=.6)
    if t < e:
        for i in range(8):
            q = back(pr(t, kw(39, 'eight', 'oito') + i * .09, .4)); on = i < 4; f = cub(pr(t, b + .1 + i * .12, .4)); X = 330 + i * 180; c.drawCircle(X, 520, 58 * q, P(IVORY, 1 if t < b else (1 if on else mix(1, .22, f)))); on and f and (glow(c, X, 520, 170 * f, '#FF9A3C', .8 * f), c.drawCircle(X, 520, 58 * f, P(GOLD)))
        dz(c, t, 39, 0, 960, 120, 104, 1600, 'c', sh=1); dz(c, t, 39, 1, 960, 120, 130, 1600, 'c', sh=1); dz(c, t, 39, 2, 960, 690, 96, 1500, 'c', sh=1)
    else: pal(c, '4', 480, 860, 880, 800, t, tk(39), 'c', foil=True, sh=1, w0=200); dz(c, t, 39, 4, 860, 330, 96, 950, ate=99, sh=1)
CA = [c15, c16, c17, c18, c19, c20, c21, c22, c23, c24, c25, c26, c27, c28, c29, c30, c31, c32, c33, c34, c35, c36, c37, c38, c39]
