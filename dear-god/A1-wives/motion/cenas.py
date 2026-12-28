from motor import *
import motor
# (respiro depois da fala)
GAP = {0:.75,1:.8,2:.55,3:.35,4:.9,5:.75,6:2.0,7:.45,8:.85,9:.7,10:.7,11:.9,12:.55,13:.6,14:1.4}
T0 = .45; TI, a_ = {}, T0
for i in sorted(GAP): TI[i] = a_; a_ += VOZ[i]['dur'] + GAP[i]
FIM = a_; N = len(GAP)
def w(i, en, pt, n=0): return cue(i, en, pt, n)      # tempo relativo ao início da fala
INI = {i: (0 if i == 0 else TI[i] - .12) for i in TI}  # corte da imagem um pouco antes da voz
OFF = {i: TI[i] - INI[i] for i in TI}
def K(i, en, pt, n=0): return w(i, en, pt, n) + OFF[i]   # tempo relativo ao início da CENA
def ln(i, *rows):  # rows: listas de (texto_en, texto_pt, cue_en, cue_pt, n, chave)
    o = []
    for r in rows: o.append([(L(x[0], x[1]), K(i, x[2], x[3], x[4] if len(x) > 4 else 0), x[5] if len(x) > 5 else None) for x in r if L(x[0], x[1])])
    return o
def rolo(i, a, b, quebra=(), chave=(), cor=GOLD, fix={}):
    """palavras da própria narração a..b"""
    o = [[]]
    for j in range(a, min(b, len(VOZ[i]['words']))):
        if j in quebra: o.append([])
        x = VOZ[i]['words'][j]; o[-1].append((fix.get(j, x[2]), x[0] + OFF[i], cor if j in chave else None))
    return o

def c0(c, t, d):
    k = K(0, 'angels', 'anjos'); f = K(0, 'who', 'que')
    if t < k - .1:
        video(c, 'v_nuvem', t, z=1.05 + .05 * t); shade(c, 'b', .55); feixe(c, 1250, 24, 300, .35)
        fala(c, t, rolo(0, 0, 4, L((2,), (2,)), ()), 150, 430, 128)
    else:
        u = t - k + .1; fundo(c, 'brasa', t, 1.08); q = expo(pr(t, k - .1, .5)); cai = pr(t, f + .15, 1.3) ** 2.2
        s = L('ANGELS', 'ANJOS'); z = fit(s, 470, 900, -.045, 1780) * mix(1.35, 1, q) * (1 + .02 * u)
        c.save(); c.translate(960, 640 + 900 * cai); c.rotate(-13 * cai); text(c, s, 0, -85, z, 900, IVORY, 'c', -.045, sh=.7, mode='none'); c.restore()
        est(c, 'a_perfil', 1000 + 30 * u, 1330 + 190 * (1 - q) + 60 * cai, 960 * (1 + .025 * u), rot=5 * cai); poeira(c, t)
        text(c, L('Everyone talks about the', 'Todo mundo fala dos'), 120, 150, 46, 300, IVORY, a=1 - cai); 
        text(c, L('WHO FELL', 'QUE CAÍRAM'), 120, 985, 92, 900, IVORY, sh=.8, p=pr(t, f, .5)); rule(c, 120, 520, 1018, pr(t, f + .2, .6), IVORY, 5)
def c1(c, t, d):
    k = K(1, 'women', 'mulheres'); fundo(c, 'vinho', t, 1.1); on = cub(pr(t, k - .1, .55)); glow(c, 1400, 430, 760, '#F0702B', .55 * on)
    est(c, 'm_palmira', 1400, 1240, 1130 * (1 + .02 * t), escuro=.93 * (1 - on)); poeira(c, t, a=.4 * on)
    fala(c, t, rolo(1, 0, L(6, 4), L((3,), (2,)), ()), 130, 210, 104, some=k + .05)
    text(c, L('Almost no one asks about the', 'Quase ninguém pergunta das'), 134, 470, 44, 300, a=pr(t, k + .1, .4))
    q = back(pr(t, k - .05, .5)); s = L('WOMEN', 'MULHERES'); W_ = mix(200, 900, cl(cub(pr(t, k, .7)))); z = fit(s, 250, 900, -.04, 1010); text(c, s, 126, 690, z * mix(.6, 1, q), W_, IVORY, tr=-.04, a=cl(q), sh=.9, mode='none'); rule(c, 134, 420, 745, pr(t, k + .3, .7), VERM, 9)
def c2(c, t, d):
    ch = K(2, 'chosen', 'escolhida'); tk = K(2, 'each', 'cada', 1); e1 = K(2, 'each', 'cada')
    if t < e1 - .12:
        fundo(c, 'noite', t, 1.1); p = pr(t, OFF[2], 1.5); n = int(200 * cub(p)); 
        for i in range(200):
            x, y = 118 + (i % 25) * 70.2, 150 + (i // 25) * 112
            q = back(pr(t, OFF[2] + i * .0062, .3)); q > 0 and c.drawCircle(x, y, 9 * q, P(GOLD, .30 + .25 * math.sin(i * 3.1 + t * 2.4)))
        z = 620 * mix(.55, 1, back(pr(t, OFF[2] - .05, .6))) * (1 + .012 * t); text(c, str(max(1, n)), 960, 735, z, 900, IVORY, 'c', -.05, sh=1, foil=True, mode='none')
        s1 = K(2, 'if', 'se'); r = rolo(2, L(3, 1), L(14, 13), L((9,), (6,)), L((13,), (12,)), GOLD); shade(c, 'b', .92, k=.45); fala(c, t, r, 960, 745, 78, 'c', base=.74)
    elif t < tk - .1:
        u = t - e1; video(c, 'v_mulher', u, z=1.08 + .04 * u); shade(c, 'l', .8); s = L('CHOSEN', 'ESCOLHIDA'); text(c, L('Each one', 'Cada uma'), 140, 480, 78, 300, sh=.6, p=pr(t, e1, .4)); q = back(pr(t, ch - .06, .4)); text(c, s, 132, 690, fit(s, 250, 900, -.04, 1300) * mix(1.5, 1, cl(q)) if q else 1, 900, IVORY, tr=-.04, a=cl(q * 1.4), sh=1, mode='none')
    else:
        u = t - tk; k = K(2, 'taken', 'tomada'); wf = K(2, 'wife', 'esposa'); fundo(c, 'vermelho', t, 1.1); s = L('TAKEN', 'TOMADA'); q = back(pr(t, k - .06, .42)); z = fit(s, 560, 900, -.05, 1800)
        text(c, s, 960, 720, z * mix(.5, 1 + .02 * u, q), mix(300, 900, cl(q)), IVORY, 'c', -.05, a=cl(q * 2), sh=.5, mode='none')
        est(c, 'm_rosto', 960, 1480 - 60 * expo(pr(u, 0, .7)), 1500 * (1 + .03 * u)); text(c, L('Each one', 'Cada uma'), 120, 180, 60, 300, p=pr(t, tk, .4)); text(c, L('as a wife.', 'como esposa.'), 1800, 985, 88, 800, al='r', sh=.8, p=pr(t, wf - .25, .5)); shade(c, 'b', .4, '#4A0808', .3)
NX = (430, 960, 1490)
def nichos(c, t, gT=0., p3=0.):
    A = K(3, 'angels', 'anjos'); B = K(3, 'children', 'filhos')
    for j, (x, tt, n, h, yb) in enumerate(((NX[0], A, 'a_cabelo', 690, 905), (NX[1], B, 'g_colosso', 700, 985), (NX[2], 99, None, 0, 0))):
        q = cl((t - .05 - j * .12) / .7); pa = arch(x, 860, 400, 700); on = back(pr(t, tt - .08, .5)); c.save(); c.clipPath(pa, True); fill(c, '#160807'); 
        if on > 0: c.drawRect(skia.Rect.MakeWH(W, H), P(VERM, cl(on), shader=lin((x, 160), (x, 860), ['#F0812B', '#8E1A12']))); textura(c, 'grao1', .9, skia.BlendMode.kOverlay); est(c, n, x + 6, yb + 60 * (1 - on), h * (1 + .01 * min(t, 6)), escuro=1 - cl(on), corte=.84 if n == 'g_colosso' else 1)
        if j == 2: c.drawPath(pa, P('#F0812B', .10 + .5 * p3, shader=rad((x, 560), 480, [('#F0812B', .85), ('#8E1A12', 0)]))) if p3 else None
        c.restore(); c.drawPath(trim(pa, expo(q)), P(GOLD if j < 2 else IVORY, .95, 3.5)); 
def c3(c, t, d):
    fundo(c, 'noite', t, 1.1); nichos(c, t)
    for j, (x, tt, s) in enumerate(((NX[0], K(3, 'angels', 'anjos'), L('ANGELS', 'ANJOS')), (NX[1], K(3, 'children', 'filhos'), L('CHILDREN', 'FILHOS')))):
        q = back(pr(t, tt - .06, .4)); u = pr(t, tt + .5, .5); text(c, s, x, 975, 74 * mix(1.5, 1, cl(q)) * mix(1.12, 1, cub(u)), mix(900, 700, cub(u)), IVORY, 'c', -.02, a=cl(q * 2), sh=.9, mode='none')
        text(c, f'0{j+1}', x, 122, 34, 500, GOLD, 'c', .1, p=pr(t, .2 + j * .12, .5))
    text(c, '03', NX[2], 122, 34, 500, IVORY, 'c', .1, p=pr(t, .5, .5), a=.6)
def c4(c, t, d):
    k = K(4, 'wives', 'esposas'); li = K(4, 'line', 'linha'); z = 1 + .75 * cub(pr(t, .1, 2.6)); fundo(c, 'noite', t, 1.1); c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-mix(960, NX[2], cub(pr(t, .1, 2.6))), -540 - 30 * (z - 1)); nichos(c, t + 20, p3=pr(t, k, .9)); 
    c.restore(); fr = rolo(4, 0, L(6, 5), L((2,), (2,)), L((5,), (4,)), VERM); shade(c, 'l', .9, k=.7); fala(c, t, fr, 120, 250, 118, some=None)
    rule(c, 120, 900, L(660, 660), pr(t, li, 1.1), VERM, 6); q = back(pr(t, k - .06, .5)); s = L('THE WIVES', 'AS ESPOSAS'); text(c, L('what happened to', 'o que aconteceu com'), 124, 752, 50, 300, p=pr(t, K(4, 'what', 'o'), .5)); text(c, s, 118, 900, fit(s, 168, 900, -.04, 880) * mix(.6, 1, q), mix(200, 900, cl(q)), GOLD, tr=-.04, a=cl(q * 2), sh=.9, mode='none', foil=True)
def c5(c, t, d):
    m = K(5, 'manuscripts', 'manuscritos'); g = K(5, 'agree', 'concordam'); a = K(5, 'in', 'em'); te = K(5, 'terrible', 'terrível'); o = K(5, 'in', 'no', 1 if LANG == 'en' else 0); ex = K(5, 'exact', 'exatamente')
    if t < a - .12:
        fundo(c, 'papel', t, 1.08); arcos(c, 1420, 540, 470, t, '#8E1A12', .5); grade(c, 1610, 150, 7, 6, 34, pr(t, .4, 1.4), VERM); 
        papel(c, 'folha1', 1130, 600, 470, 660, -5 + .5 * t, pr(t, m - .25, .6), 3, 1.25, .5, .3); papel(c, 'folha2', 1540, 560, 470, 660, 6 - .4 * t, pr(t, m + .05, .6), 5, 1.25, .5, .5)
        risco(c, 1130, 620, 190, 62, pr(t, g - .35, .6), 2); risco(c, 1540, 560, 190, 62, pr(t, g - .1, .6), 4)
        fala(c, t, rolo(5, 0, L(8, 7), L((4, 5), (4, 6)), L((4,), (6,)), VERM), 110, 170, 108, color='#2A0A08', sh=.0); 
        s = L("DON'T AGREE", 'NÃO CONCORDAM'); q = back(pr(t, K(5, "don't", 'não') - .05, .4)); z = fit(s, 120, 900, -.03, 760); r_ = z * mix(1.4, 1, cl(q))
        if q > 0: c.save(); c.translate(110, 860); c.rotate(-3 * cl(q)); w_ = measure(s, z, 900, -.03); c.drawRect(skia.Rect.MakeXYWH(-24, -z * .95, w_ + 52, z * 1.25), P(VERM, cl(q * 2))); text(c, s, 0, 0, r_, 900, IVORY, tr=-.03, mode='none', a=cl(q * 2)); c.restore()
    else:
        b = cub(pr(t, o - .1, .5)); x = mix(1920, 960, b); c.save(); c.clipRect(skia.Rect.MakeWH(x, H)); fundo(c, 'vinho', t, 1.15); est(c, 'm_erodida', mix(1350, 500, b), 1170, 1080 * mix(1, .86, b), escuro=.35); shade(c, 'b', .85, k=.5)
        q = back(pr(t, te - .08, .45)); s = L('TERRIBLE', 'TERRÍVEL'); xx = mix(120, 70, b); zz = mix(fit(s, 210, 900, -.04, 1150), fit(s, 150, 900, -.04, 800), b)
        text(c, L('something', 'algo'), xx + 4, 960 - zz * .98 - 20, mix(70, 52, b), 300, p=pr(t, K(5, 'something', 'algo'), .4), sh=.6); text(c, s, xx, 960, zz * mix(1.5, 1, cl(q)), 900, VERM, tr=-.04, a=cl(q * 2), sh=1, mode='none'); fala(c, t, rolo(5, L(8, 7), L(12, 11), L((10,), (9,)), ()), 124, 160, 84, some=te - .1); c.restore()
        if b > 0: c.save(); c.clipRect(skia.Rect.MakeLTRB(x, 0, W, H)); c.translate(0, 0); fundo(c, 'areia', t, 1.15); est(c, 'm_retrato', 1470 + 200 * (1 - b), 1400, 1330); shade(c, 'b', .8, '#3A1A08', .5); q = pr(t, ex - .1, .5); s = L('THE EXACT', 'EXATAMENTE'); text(c, s, 1010, L(812, 830), 60, 300, p=q, sh=.7); s = L('OPPOSITE', 'O CONTRÁRIO'); q = back(pr(t, K(5, 'opposite', 'contrário') - .1, .45)); text(c, s, 1004, 960, fit(s, 160, 900, -.04, 850) * mix(1.4, 1, cl(q)), 900, FOIL, tr=-.04, a=cl(q * 2), sh=1, mode='none'); c.restore(); c.drawLine(x, 0, x, H, P(IVORY, .9, 4))
def c6(c, t, d):  # título entalhado na pedra
    c.save(); z = 1.10 - .035 * expo(pr(t, 0, 4)); c.translate(960, 540); c.scale(z, z); c.rotate(-1.2 + .5 * t / d); c.translate(-960, -540); cover(c, img('f_pedra'), (-120, -80, W + 120, H + 80), 1.05); q = cub(pr(t, .1, .8)); lz = pr(t, K(6, 'wives', 'esposas') - .2, 2.2)
    grava(c, L('WHAT HAPPENED TO', 'O QUE ACONTECEU COM'), 960, 350, 70, 500, q, tr=.10); s = L('THE WIVES', 'AS ESPOSAS'); grava(c, s, 960, 600, fit(s, 262, 900, -.02, 1560), 900, cub(pr(t, .35, .8)), tr=-.02, luz=lz); grava(c, L('OF THE FALLEN ANGELS?', 'DOS ANJOS CAÍDOS?'), 960, 735, L(86, 92), 700, cub(pr(t, .7, .8)), tr=.05, luz=pr(t, K(6, 'fallen', 'anjos') - .1, 1.8))
    rule(c, 700, 1220, 812, pr(t, .8, 1), '#6B3A1C', 4); star(c, 960, 860, 24, '#6B3A1C', q); c.restore()
    c.drawRect(skia.Rect.MakeWH(W, H), P(INK, 1, shader=rad((mix(500, 1350, t / d), 380), 1250, [('#1A0803', 0), ('#1A0803', .28), ('#0E0402', .93)], [0, .45, 1]))); poeira(c, t, 60, a=.7)
def c7(c, t, d):
    e = K(7, 'the', 'a', 1 if LANG == 'en' else 1); ge = K(7, 'genesis', 'genesis')
    if t < e - .12:
        fundo(c, 'brasa', t, 1.1); arcos(c, 1290, 540, 400, t, IVORY, .55, p=expo(pr(t, .1, 1))); c.save(); c.clipRect(skia.Rect.MakeLTRB(1290, 0, W, H)); c.drawCircle(1290, 540, 400 * expo(pr(t, .1, .9)), P('#1A0708')); textura(c, 'grao2', .8, skia.BlendMode.kOverlay); c.restore()
        s = 'I'; text(c, s, 1290, 775, 720 * mix(1.3, 1, expo(pr(t, 0, .8))), 780, IVORY, 'c', sh=.9, fam='G', mode='none', a=pr(t, 0, .2)); grade(c, 1600, 800, 7, 5, 34, pr(t, .5, 1.2))
        text(c, L('CHAPTER ONE', 'CAPÍTULO UM'), 130, 330, 34, 600, tr=.22, p=pr(t, .15, .5)); text(c, L('THE', 'A'), 126, 480, 150, 200, p=pr(t, .2, .6), tr=-.02); s = L('CHOICE', 'ESCOLHA'); text(c, s, 122, 660, fit(s, 212, 900, -.04, 850), mix(300, 900, cub(pr(t, .3, .8))), IVORY, p=pr(t, .3, .6), sh=.9, tr=-.04)
        text(c, L('Genesis 6', 'Gênesis 6'), 128, 790, 76, 500, FOIL, fam='G', p=pr(t, ge, .5)); rule(c, 130, 430, 825, pr(t, ge + .1, .7), IVORY, 4)
    else:
        u = t - e; cover(c, img('noe'), (0, 0, W, H), 1.12 + .035 * u, .3 + .06 * u, .5); shade(c, 'b', .85, k=.6); feixe(c, 900, 14, 320, .25); fala(c, t, rolo(7, 8, 20, (11, 15), (9, 14), GOLD), 130, 560, 104); poeira(c, t)
VERS = L((['The sons of God saw', 'the daughters of men', 'that they were fair;', 'and they took them wives', 'of all which they chose.'], 'GENESIS 6:2 · KJV'), (['Viram os filhos de Deus', 'que as filhas dos homens eram', 'formosas; e tomaram para si', 'mulheres de todas as que', 'escolheram.'], 'GÊNESIS 6:2'))
def c8(c, t, d):
    fundo(c, 'papel', t, 1.08); c.drawRect(skia.Rect.MakeWH(W, H), P('#8E3A12', 1, shader=lin((W, 0), (900, 0), [('#C8401A', .55), ('#C8401A', 0)]))); est(c, 'm_velada', 1560 + 8 * t, 1330, 1240, sombra=.6, corte=.87)
    j = 0; Y = 330; ws = VOZ[8]['words']; hot = L(('took', 'chose.'), ('tomaram', 'escolheram.')); q = expo(pr(t, 0, .6)); text(c, '“', 92, 300, 260, 900, VERM, a=q, mode='none')
    for l in VERS[0]:
        X = 130
        for x in l.split():
            tt = ws[min(j, len(ws) - 1)][0] + OFF[8]; j += 1; on = cub(pr(t, tt - .05, .25)); at = on * (1 - pr(t, tt + .35, .5)); h = x in hot; z = 82; sz = z * (1 + .05 * at); ww = measure(x, z, 640, 0, 'G')
            if h and on: c.drawRect(skia.Rect.MakeXYWH(X - 10, Y - 64, (ww + 20) * on, 86), P(VERM))
            text(c, x, X, Y, sz, 460 + 260 * on, IVORY if h and on > .5 else '#2A0F08', a=.22 + .78 * on, fam='G', mode='none'); X += ww + 24
        Y += 112
    rule(c, 130, 330, 950, pr(t, .3, .8), VERM, 6); text(c, VERS[1], 130, 1005, 34, 700, '#2A0F08', tr=.14, p=pr(t, .4, .6)); selo(c, 'B', 130 + measure(VERS[1], 34, 700, .14) + 36, 967, pr(t, .5, .6)); 
def c9(c, t, d):
    A = [K(9, 'saw', 'viram'), K(9, 'took', 'tomaram'), K(9, 'chose', 'escolheram')]; B = [K(9, 'they', 'eles', n) for n in range(3)]; S_ = L(('SAW', 'TOOK', 'CHOSE'), ('VIRAM', 'TOMARAM', 'ESCOLHERAM')); j = sum(t >= b - .1 for b in B) - 1
    if j < 0: fundo(c, 'noite', t); fala(c, t, rolo(9, 0, L(4, 3), (), (L(3, 2),), GOLD), 960, 440, 150, 'c'); return
    fundo(c, ('areia', 'brasa', 'vermelho')[j], t, 1.12); u = t - B[j]; n, cx, cy, h = (('a_cabelo', 960, 1810, 2300), ('a_perfil', 1130, 1560, 1700), ('g_barba', 960, 1950, 2300))[j]; est(c, n, cx, cy, h * (1 + .05 * u), sombra=.5); shade(c, 'b', .85, '#2A0806', .55)
    q = back(pr(t, A[j] - .07, .35)); z = min((230, 300, 380)[j], fit(S_[j], 400, 900, -.045, 1720)); text(c, L('They', 'Eles'), 960, 900 - z * .78 - 46, 78, 400, IVORY, 'c', p=pr(t, B[j], .3), sh=1); text(c, S_[j], 960, 900, z * mix(1.7, 1 + .03 * u, cl(q)), (340, 640, 900)[j], IVORY, 'c', -.045, a=cl(q * 2), sh=1, mode='none')
def c10(c, t, d):
    k = K(10, 'the', 'as', 1 if LANG == 'en' else 0); b = expo(pr(t, 0, .6)); fundo(c, 'vermelho', t, 1.12); est(c, 'a_manto', 720, 1240, 1180); vs = L(('SAW', 'TOOK', 'CHOSE'), ('VIRAM', 'TOMARAM', 'ESCOLHERAM')); text(c, L('SONS OF GOD', 'FILHOS DE DEUS'), 90, 200, 40, 700, tr=.12, p=pr(t, .2, .5))
    for i, v in enumerate(vs): q = pr(t, .35 + i * .28, .5); text(c, v, 84, 420 + i * 175, L(150, 96), 900, IVORY, p=q, sh=.9, tr=-.04)
    x = mix(1920, 960, cub(pr(t, k - .15, .5))); c.save(); c.clipRect(skia.Rect.MakeLTRB(x, 0, W, H)); fundo(c, 'noite', t, 1.12); est(c, 'm_palmira2', 1610, 1190, 900, escuro=.55); shade(c, 'l', .3); text(c, L('DAUGHTERS OF MEN', 'FILHAS DOS HOMENS'), 1040, 200, 40, 700, tr=.12, p=pr(t, k + .1, .5))
    for i in range(3): rule(c, 1040, 1420, 420 + i * 175, pr(t, k + .4 + i * .25, .5), IVORY, 5, .8)
    v = K(10, 'verb', 'verbo'); text(c, L('not a single verb', 'nenhum verbo'), 1040, 960, 62, 300, FOIL, p=pr(t, K(10, 'single', 'nenhum') - .1, .5), sh=.8); c.restore(); x < W and c.drawLine(x, 0, x, H, P(IVORY, .9, 4))
def c11(c, t, d):
    a = K(11, 'augustine', 'agostinho'); b = K(11, 'but', 'mas'); s = K(11, 'something', 'algo'); g = VOZ[11]['words'][-1][0] + OFF[11] if LANG == 'en' else K(11, 'disseram', 'disseram', 1) + 1.15
    if t < a - .12:
        fundo(c, 'oxido', t, 1.1); fala(c, t, rolo(11, 0, L(12, 12), L((3, 6, 9), (3, 5, 8)), L((2, 10), (2, 11)), GOLD), 130, 150, 116)
    elif t < b - .12:
        u = t - a; fundo(c, 'areia', t, 1.12); est(c, 'g_barba', 1370, 1330 - 40 * expo(pr(u, 0, .7)), 1200); s_ = L('MEN', 'HOMENS'); text(c, L('Augustine said', 'Agostinho disse'), 130, 330, 60, 600, '#3A1408', fam='G', p=pr(t, a, .5)); k = K(11, 'men', 'homens'); q = back(pr(t, k - .06, .4)); text(c, s_, 120, 580, fit(s_, 300, 900, -.045, 900) * mix(.5, 1, q), mix(300, 900, cl(q)), '#7E1210', tr=-.045, a=cl(q * 2), mode='none', sh=.35, shc='#5A2C10')
        text(c, L('the godly line of Seth', 'a linhagem fiel de Sete'), 130, 690, 58, 400, IVORY, sh=.8, p=pr(t, K(11, 'godly', 'linhagem') - .1, .6)); rule(c, 130, 380, 740, pr(t, k + .3, .7), VERM, 8)
    elif t < g - .16:
        u = t - b; video(c, 'v_nuvem2', u, z=1.1 + .03 * u); shade(c, 'l', .7, '#0A0912'); arcos(c, 1450, 540, 420, t, IVORY, .5, p=expo(pr(u, 0, 1))); fala(c, t, rolo(11, 22, L(31, 34), L((25, 28, 30), (24, 27, 30, 32)), L((30,), (33,)), GOLD), 130, 190, L(118, 104))
        
    else:
        u = t - g; fundo(c, 'brasa', t, 1.1); s_ = L('ANGELS', 'ANJOS'); q = back(pr(u, -.1, .45)); rays(c, 960, 470, 380, 1250, 84, t, FOIL, .5 * cl(q)); text(c, s_, 960, 470, fit(s_, 420, 900, -.045, 1700) * mix(1.6, 1 + .015 * u, cl(q)), 900, IVORY, 'c', -.045, a=cl(q * 2), sh=.7, mode='none'); est(c, 'a_asas', 960, 1290 - 60 * expo(pr(u, 0, .8)), 900 * (1 + .015 * u)); poeira(c, t, 60)
def c12(c, t, d):
    k = K(12, 'enoch', 'enoch'); fundo(c, 'vermelho', t, 1.12); papel(c, 'enoque', 1390, 490, 740, 850, 2.5 - .5 * t, pr(t, .0, .6), 8, 1.72 + .03 * t, .51, .62); r = rolo(12, 0, L(7, 9), L((3, 5), (3, 6)), L((6,), (6, 7)), IVORY); fala(c, t, r, 100, 120, 92, some=k - .2)
    s = L('ENOCH', 'ENOQUE'); q = back(pr(t, k - .1, .45)); text(c, L('THE BOOK OF', 'O LIVRO DE'), 110, 700, 76, 200, p=pr(t, k - .35, .4), sh=.8); text(c, s, 96, 950, fit(s, 330, 900, -.045, 1450) * mix(1.5, 1, cl(q)), mix(400, 900, cl(q)), IVORY, tr=-.045, a=cl(q * 2), sh=1, mode='none'); selo(c, 'E', 1560, 960, pr(t, k + .3, .5))
def c13(c, t, d):
    e = K(13, 'the', 'a', 0) if LANG == 'en' else K(13, 'a', 'a', 0); j_ = K(13, 'but', 'mas'); s = K(13, 'and', 'e'); n = K(13, 'not', 'não')
    fundo(c, 'noite' if t < e - .1 else 'oxido', t, 1.12)
    if t < e - .1: cover(c, img('evangelho'), (0, 0, W, H), 1.1 + .03 * t, .5, .2, .45); shade(c, 'l', .85, k=.9); fala(c, t, rolo(13, 0, L(7, 8), L((3, 4), (3, 4)), L((2,), (1,)), VERM), 130, 270, 130); return
    P_ = [(e, 'folha2', L('ETHIOPIA', 'ETIÓPIA'), L('The Church there keeps it', 'A Igreja de lá o conserva'), 3), (j_, 'quatro', L('JUDE 14', 'JUDAS 14'), L('A New Testament letter quotes it', 'Uma carta do Novo Testamento o cita'), 6), (s, 'v_mar', L('DEAD SEA', 'MAR MORTO'), L('Fragments found among the Scrolls', 'Pedaços achados entre os Manuscritos'), 9)]
    for i, (tt, im_, h, sub, sd) in enumerate(P_):
        q = pr(t, tt - .1, .55); at = cub(q) * (1 - (cub(pr(t, P_[i + 1][0] - .1, .5)) if i < 2 else 0)); y = 300 + i * 250; k = cub(q)
        if not k: continue
        text(c, f'0{i+1}', 120, y, 40, 600, GOLD, a=k, tr=.05); text(c, h, 220, y + 14, 92 + (fit(h, 148, 900, -.03, 830) - 92) * at, 420 + 480 * at, IVORY, p=q, a=.6 + .4 * at, sh=.9, tr=-.03); text(c, sub, 224, y + 76, 38, 400, IVORY, a=k * (.55 + .4 * at)); rule(c, 120, 1010, y + 122, q, IVORY, 2, .35)
        if im_ != 'v_mar': papel(c, im_, 1450, 540, 620, 830, (-4, 5)[i] + .4 * (t - tt), pr(t, tt - .1, .6), sd, 1.12, .5, .5)
        else: motor.IMG_V = 1; papel_v(c, 1450, 540, 760, 700, -3 + .3 * (t - tt), pr(t, tt - .1, .6), sd, t - tt)
def papel_v(c, x, y, w_, h, rot, p, sd, u):
    q = back(p); c.save(); c.translate(x, y + (1 - q) * 160); c.rotate(rot + (1 - q) * 9); c.translate(-w_ / 2, -h / 2); b = torn(w_, h, sd, 7); c.save(); c.translate(16, 26); c.drawPath(b, P('#0A0304', .6, 0, 22)); c.restore(); c.drawPath(b, P('#F4E9D2')); c.clipPath(torn(w_ - 16, h - 16, sd + 50, 5), True); video(c, 'v_mar', max(0, u), (0, 0, w_, h)); c.restore()
def c14(c, t, d):
    h = K(14, 'when', 'quando')
    if t < h - .12: fundo(c, 'vinho', t, 1.1); fala(c, t, rolo(14, 0, L(5, 6), L((3,), (3,)), L((4,), (5,)), GOLD), 960, 330, 150, 'c'); return
    e = K(14, 'when', 'quando', 1); b = cub(pr(t, e - .1, .5)); fim = cub(pr(t, d - 1.5, .5)); x = 960 + (380 * cub(pr(t, h - .1, .5)) * (1 - b) - 380 * b) * (1 - fim)
    for lado in (0, 1):
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0 if not lado else x, 0, x if not lado else W, H)); fundo(c, ('areia', 'vermelho')[lado], t, 1.12); at = (1 - b if not lado else b) * (1 - fim) + .5 * fim; cx = x / 2 if not lado else (x + W) / 2
        est(c, ('m_ouro', 'a_perfil')[lado], cx, 1240, 1060 * mix(.86, 1.05, at), escuro=.55 * (1 - at)); shade(c, 'b', .8, '#2A0806', .5); s = (L('BIBLE', 'BÍBLIA'), L('ENOCH', 'ENOQUE'))[lado]; text(c, s, cx, 930, mix(L(92, 84), L(270, 235), at), mix(300, 900, at), IVORY, 'c', -.04, sh=1, mode='none'); selo(c, 'BE'[lado], cx, 975, pr(t, h + lado * .2, .5), 'c', 1.1); c.restore()
    c.drawLine(x, 0, x, H, P(IVORY, .95, 5))
CENAS = [c0, c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13, c14]
