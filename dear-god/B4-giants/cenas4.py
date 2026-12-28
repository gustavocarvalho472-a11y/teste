"""B4 · capítulos VII e VIII (cenas 68 a 85): Calebe, a resposta honesta e o gancho de Moisés"""
from cenas3 import *

def c68(c, t, d):
    a = ts(68, 1) - .15; k = tk(68)
    if t < a: capa(c, t, 7, L('THE', 'O'), L('MOUNTAIN', 'MONTE'), L('Joshua 14', 'Josué 14'), 'oxido', '#200A18', ('h_velho', 1690, 1420, 1240)); return
    fundo(c, 'vermelho', t, 1.15); rays(c, 960, 480, 420, 1400, 84, t, FOIL, .35 * expo(pr(t, a, .5))); calebe_(c, t, a, k); shade(c, 'b', .7, '#3A0608', .3)
PED = np.random.default_rng(12).random((26, 5))
def pedra_(c, x, y, r, rot, sd):
    q = np.random.default_rng(sd).random(9); p = skia.Path(); [(p.moveTo if i == 0 else p.lineTo)(r * (.72 + .4 * q[i]) * math.cos(i * math.tau / 9), r * (.62 + .4 * q[i]) * math.sin(i * math.tau / 9)) for i in range(9)]; p.close(); c.save(); c.translate(x, y); c.rotate(rot); c.drawPath(p, P(INK, .5, 0, 10)); c.drawPath(p, P(INK, 1, shader=lin((-r, -r), (r, r), ['#E8B074', '#8A421E', '#2A0F08']))); c.restore()
def c69(c, t, d):
    a, b, e = ts(69, 1) - .1, ts(69, 2) - .1, ts(69, 3) - .1; k, z = tk(69), tk(69, 1)
    if t < a: fundo(c, 'brasa', t, 1.12); est(c, 'h_busto', 1440, 1470, 1300, corte=.93); shade(c, 'l', .7, k=.6); n = kw(69, 'forty', 'quarenta') - .1; num(c, 40, 100, 640, 560, t, n, 'l'); peq(c, L('years old', 'anos'), 124, 760, t, n + .25, 84, 300); pal(c, L('“LET US GO UP”', '“VAMOS SUBIR”'), 112, 960, 150, 1000, t, kw(69, 'let', 'vamos'), color=FOIL); return
    if t < b:
        u = t - a; fundo(c, 'vermelho', t, 1.15); q = pr(t, a + .1, max(.8, k - a + .5)); glow(c, 1430, 640, 700, '#FFB347', .35); homem(c, 1430, 1000, 620, '#1A0405')
        for i, g in enumerate(PED): an = g[0] * math.tau; R0 = 1500; f = cub(cl(q * 1.25 - g[1] * .25)); dist = mix(R0, 330 + 170 * g[2], f); pedra_(c, 1430 + dist * math.cos(an), 690 + dist * .82 * math.sin(an), 34 + 62 * g[3], 260 * g[4] * f + 5 * u, i)
        shade(c, 'l', .55, '#3A0608', .55); peq(c, L('they wanted to', 'quiseram'), 124, 400, t, a + .1, 80, 300, sh=1); pal(c, L('STONE HIM', 'APEDREJAR'), 112, 640, 280, 1020, t, k, sh=1.2); return
    video(c, 'v_duna', t - b, z=1.08); shade(c, 'l', .55, k=.55); shade(c, 't', .6)
    if t < e: num(c, conta(1, 40, pr(t, b + .3, max(1., kw(69, 'forty', 'quarenta', 1) - b))), 100, 620, 520, t, b + .15, 'l'); peq(c, L('YEARS IN THE DESERT', 'ANOS NO DESERTO'), 124, 740, t, b + .4, 62, 800, sh=1, tr=.04)
    else: peq(c, L('with the people who', 'com as pessoas que'), 124, 420, t, e, 78, 400, sh=1.2); pal(c, L('SAID NO', 'DISSERAM NÃO'), 112, 680, 330, 1240, t, z - .1, sh=1.3)
def c70(c, t, d):
    a, b = ts(70, 1) - .1, ts(70, 2) - .1; k, z = tk(70), tk(70, 1)
    if t < a: fundo(c, 'noite', t, 1.12); dz(c, t, 70, 0, 960, 480, 150, 1500, 'c'); return
    if t < b: fundo(c, 'noite', t, 1.12); peq(c, L('being', 'estar'), 960, 340, t, a, 100, 300, al='c'); pal(c, L('RIGHT', 'CERTO'), 960, 740, 520, 1700, t, k, 'c', foil=True); return
    fundo(c, 'pedra', t, 1.12); escurece(c, .30, '#1A0803'); n = 40 * cl((t - b) / max(1., z - b + .15))
    for i in range(40):
        q = expo(cl(n - i)); 
        if q <= 0: break
        g, m = divmod(i, 5); X = 230 + (g % 4) * 400; Y = 190 + (g // 4) * 330; h = np.random.default_rng(i).random(3)
        p = skia.Path(); x = X + m * 58 + 8 * h[0]
        if m < 4: p.moveTo(x, Y + 10 * h[1]); p.lineTo(x + 10 * (h[2] - .5), Y + 10 * h[1] + 220 * q)
        else: p.moveTo(X - 34, Y + 170); p.lineTo(X - 34 + 262 * q, Y + 170 - 120 * q)
        c.save(); c.translate(3, 5); c.drawPath(p, P('#FFF1D2', .5, 15)); c.restore(); c.drawPath(p, P('#1E0A05', .95, 15))
    peq(c, L('year after year after', 'ano após ano após'), 960, 900, t, kw(70, 'year', 'ano') - .1, 66, 500, al='c', sh=1.2); pal(c, L('YEAR', 'ANO'), 960, 1040, 170, 900, t, z, 'c', VERM, 1.3)
def c71(c, t, d):
    a, b, e = ts(71, 1) - .1, ts(71, 2) - .1, ts(71, 3) - .1; k = tk(71)
    if t < a:
        fundo(c, 'papel', t, 1.12); papel(c, 'hebrom_n', 1350, 540, 940, 760, 2 - .25 * t, pr(t, .05, .5), 9, 1.1, .5, .5); f = pr(t, kw(71, 'divided', 'dividida') - .35, .6)
        for i, (x0, y0, x1, y1) in enumerate(((1120, 170, 1210, 910), (1560, 170, 1480, 910), (890, 560, 1810, 500))): q = expo(cl(f * 1.6 - i * .3)); q > 0 and c.drawLine(x0, y0, mix(x0, x1, q), mix(y0, y1, q), P(IVORY, 1, 13)); q > 0 and c.drawLine(x0, y0, mix(x0, x1, q), mix(y0, y1, q), P(VERM, 1, 7))
        dz(c, t, 71, 0, 110, 230, 100, 720, color='#2A0A08', key=VERM, sh=0); return
    if t < b: fundo(c, 'brasa', t, 1.12); est(c, 'h_velho', 1440, 1660, 1500 * (1 + .01 * (t - a)), corte=.9); shade(c, 'l', .75, k=.6); num(c, conta(40, 85, pr(t, a + .05, max(.7, k - a))), 100, 740, 640, t, a + .1, 'l'); peq(c, L('years old', 'anos'), 124, 870, t, k + .15, 90, 300); return
    pint(c, 'hebrom', t - b, 1.35, .03, .25, .9); shade(c, 'l', .9, '#2A0E04', .7); escurece(c, .18, '#2A0E04')
    if t < e: peq(c, L('he could ask for a', 'podia pedir um'), 124, 420, t, b + .05, 78, 300, sh=1.2); pal(c, L('VALLEY', 'VALE'), 112, 720, 380, 1200, t, kw(71, 'valley', 'vale') - .05, sh=1.2)
    else: dz(c, t, 71, 3, 124, 520, 150, 1100, sh=1.2)
def c72(c, t, d):
    fundo(c, 'papel', t, 1.12); papel(c, 'hebrom', 1590, 560, 520, 900, 3 - .2 * t, pr(t, .05, .5), 11, 1.25, .62, .5); verso(c, t, 72, 0, len(VOZ[72]['words']), 230, 260, 94, 1010); fonte(c, t, L('JOSHUA 14:12', 'JOSUÉ 14:12'), 'B', 230, 980)
def monte(c, cor='#0B0408', y=760):
    p = skia.Path(); p.moveTo(-10, H + 10); p.lineTo(-10, y + 190); p.cubicTo(420, y + 170, 620, y, 1160, y); p.cubicTo(1500, y, 1720, y + 60, W + 10, y + 110); p.lineTo(W + 10, H + 10); p.close(); c.drawPath(p, P(cor))
MORRO = ((760, 880), (1170, 830), (1580, 860))
def c73(c, t, d):
    a, b = ts(73, 1) - .1, ts(73, 2) - .1; k, z = tk(73), tk(73, 1); video(c, 'v_nuvem2', t, z=1.2); c.drawRect(TUDO, P('#FF7A40', .5, blend=skia.BlendMode.kMultiply)); s = cub(pr(t, a, max(.9, b - a))); v = expo(pr(t, z - .1, .5)); glow(c, 1170, 640, 900, '#FF8A3C', .25 + .4 * v)
    for j, (x, y) in enumerate(MORRO): s > 0 and est(c, TRES[j][0], x, y + 520 * (1 - cl(s * 1.3 - j * .15)), 540, escuro=.88 - .7 * v, sombra=.5)
    monte(c); r = np.random.default_rng(8).random((64, 3)); [c.drawRect(skia.Rect.MakeXYWH(600 + 1120 * q[0], 800 + 60 * q[1] + 90 * abs(q[0] - .5), 5 + 5 * q[2], 7 + 7 * q[2]), P('#FFC46A', .4 + .5 * q[2])) for q in r]; homem(c, 300, 965, 130, '#F2C48A'); shade(c, 't', .7, k=.4)
    if t < a: peq(c, L('he asks for', 'ele pede'), 124, 190, t, OFF[73], 74, 300, sh=1); pal(c, L('HEBRON', 'HEBROM'), 112, 400, 260, 1200, t, k, sh=1.2)
    else: peq(c, L('the same hill where the giants', 'o mesmo monte onde os gigantes'), 124, 130, t, a + .05, L(66, 62), 300, sh=1.1); pal(c, L('STILL LIVE', 'AINDA MORAM'), 960, 1040, 150, 1500, t, z - .15, 'c', VERM, 1.3)
def c74(c, t, d):
    T_ = [ts(74, j) - .1 for j in (1, 2, 3)]
    if t < T_[0]: fundo(c, 'papel', t, 1.12); pagina(c, 1430, 560, 640, 900, 3 - .3 * t, t); dz(c, t, 74, 0, 120, 250, 116, 900, color='#2A0A08', key=VERM, sh=0); fonte(c, t, L('JOSHUA 15:14', 'JOSUÉ 15:14'), 'B', 124, 930); return
    j = max(i for i in range(3) if t >= T_[i]); o = (1, 0, 2)[j]; irmao(c, t, t - T_[j], o, T_[j] + .08, ('vermelho', 'oxido', 'brasa')[o])
def c75(c, t, d):
    a, b, e = ts(75, 1) - .1, ts(75, 2) - .1, ts(75, 3) - .1; k, z = tk(75), tk(75, 1); u = pr(t, z - .12, 1.); luz = expo(pr(t, z, .8)); fundo(c, 'noite', t, 1.12)
    if luz > 0: c.saveLayerAlpha(None, int(255 * luz)); fundo(c, 'areia', t, 1.15); rays(c, 960, 900, 200, 1700, 110, t, IVORY, .6); glow(c, 960, 760, 1100, '#FFF0C0', .7); c.restore()
    for j, x in enumerate((420, 960, 1500)):
        q = cl(u * 1.25 - (0, .12, .06)[j]); f = q * q; dx, rt = ((-1, -38), (.35, 24), (1, 42))[j]; est(c, TRES[(1, 0, 2)[j]][0], x + dx * 260 * f, 720 + 1300 * f, 560, escuro=.12 + .45 * expo(pr(t, b, .5)) * (1 - luz), rot=rt * f)
    if t >= b: glow(c, 960, 930, 420, '#FFB347', .55 * expo(pr(t, b, .5)) * (1 - luz)); homem(c, 960, 1010, 250 + 60 * luz, '#1A0803' if luz > .4 else '#F6D6A4')
    if t < a: pal(c, L('THE SAME THREE', 'OS MESMOS TRÊS'), 960, 960, 200, 1640, t, k, 'c', sh=1.2)
    elif t < b: num(c, 45, 700, 1000, 260, t, a + .1); peq(c, L('years later', 'anos depois'), 900, 985, t, a + .3, 96, 300)
    elif t < z - .1: peq(c, L('and the old man', 'e o velho'), 960, 850 if 0 else 130, t, b, 80, 300, al='c', sh=1)
    else: pal(c, L('DROVE THEM OUT', 'EXPULSOU TODOS'), 960, 420, 330, 1720, t, z, 'c', '#2A0F08', .15)
def c76(c, t, d):
    a, b = ts(76, 1) - .1, ts(76, 2) - .1; k, z = tk(76), tk(76, 1)
    if t < a: fundo(c, 'noite', t, 1.12); est(c, 'g_amon', 1440, 1500, 1420, escuro=.35); homem(c, 780, 1010, 110, '#F6D6A4'); shade(c, 'l', .6); peq(c, L('he never said they were', 'ele nunca disse que eram'), 124, 380, t, OFF[76], L(68, 64), 300); s = pal(c, L('SMALL', 'PEQUENOS'), 112, 620, 300, 960, t, kw(76, 'small', 'pequenos')); return
    if t < b: fundo(c, 'vinho', t, 1.12); est(c, 'h_velho', 1440, 1660, 1500, corte=.9, escuro=.3); shade(c, 'l', .75, k=.6); peq(c, L('he never said he was', 'nunca disse que ele'), 124, 380, t, a, L(70, 74), 300); pal(c, L('STRONG', 'DAVA'), 112, 620, 290, 920, t, k); pal(c, L('ENOUGH', 'CONTA'), 112, 850, 290, 920, t, k + .25, color=FOIL); return
    f = cub(pr(t, b, 1.4)); fundo(c, 'areia', t, 1.12); shade(c, 'b', .75, '#2A0E04', .5); feixe(c, 960, 0, 1000, .55 * f); [feixe(c, 960 + s_ * 420, -s_ * 15, 300, .35 * f) for s_ in (-1, 1)]; homem(c, 960, 1000, 210, '#2A0F08'); c.drawRect(TUDO, P(INK, .28 * (1 - f)))
    w = L('“…if so be the Lord will be', '“Porventura o Senhor será'); text(c, w, 960, 330, 104, 560, '#2A0F08', 'c', fam='G', p=pr(t, kw(76, 'if', 'porventura') - .1, 1.)); pal(c, L('WITH ME.”', 'COMIGO.”'), 960, 640, 360, 1600, t, z, 'c', '#8E1F12', .15); fonte(c, t - b, L('JOSHUA 14:12', 'JOSUÉ 14:12'), 'B', 110, 990, IVORY)
def c77(c, t, d):
    a, b = ts(77, 1) - .1, ts(77, 2) - .1; k, z = tk(77), tk(77, 1)
    if t < a:
        fundo(c, 'oxido', t, 1.12); shade(c, 'b', .6); homem(c, 1480, 1000, 860, '#0E0406', .95); [homem(c, 180 + i * 92, 1000, 170, '#F6D6A4', cl(pr(t, i * .05, .3)), caj=False) for i in range(10)]; cota(c, 1230, 1000, 1230, 140, '', pr(t, .5, .8)); cota(c, 1110, 1000, 1110, 830, '', pr(t, .7, .6)); peq(c, L('ten men measured the giants', 'dez homens mediram os gigantes'), 124, 260, t, OFF[77] + .1, L(66, 58), 300, sh=1); peq(c, L('against', 'comparando com'), 124, 380, t, kw(77, 'against', 'comparando') - .1, 66, 300, sh=1); pal(c, L('THEMSELVES', 'ELES MESMOS'), 112, 570, 190, 1020, t, k, color=VERM, sh=1.1); return
    f = cub(pr(t, b - .15, 1.1)); fundo(c, 'noite', t, 1.12); f > 0 and (c.saveLayerAlpha(None, int(255 * f)), fundo(c, 'areia', t, 1.15), rays(c, 960, 330, 60, 1900, 140, t, IVORY, .7), glow(c, 960, 330, 1500, '#FFF6D8', .9), c.restore()); y = 1000; homem(c, 1240, y, mix(620, 250, f), mix_cor('#6B3216', '#1A0803', f), .95); [homem(c, 700 + i * 90, y, mix(170, 110, f), '#F6D6A4' if f < .5 else '#7A1420', caj=i == 0) for i in range(2)]
    if t < b: peq(c, L('two men measured them', 'dois mediram'), 124, 260, t, a, 80, 300)
    else: peq(c, L('against', 'comparando com'), 960, 200, t, b, 84, 400, '#2A0F08', al='c', sh=0); pal(c, L('GOD', 'DEUS'), 960, 640, 560, 1700, t, z, 'c', '#8E1F12', .1)
def c78(c, t, d):
    a = ts(78, 1) - .1; k = tk(78)
    if t < a: titulo_(c, t, 0, k); peq(c, L('SO, WHY DID THE GIANTS', 'ENTÃO, POR QUE OS GIGANTES'), 960, 200, t, OFF[78], 74, 500, al='c', tr=.06); pal(c, L('COME BACK?', 'VOLTARAM?'), 960, 450, 360, 1760, t, k, 'c', sh=1.2); return
    fundo(c, 'papel', t, 1.12); peq(c, L('the honest answer is', 'a resposta honesta é'), 960, 420, t, a, 88, 400, '#2A0F08', al='c', fam='G', sh=0); pal(c, L('SHORT', 'CURTA'), 960, 760, 420, 1500, t, kw(78, 'short', 'curta') - .05, 'c', VERM, .15)
def c79(c, t, d):
    a, b, e, g = (ts(79, j) - .1 for j in (1, 2, 3, 4)); fundo(c, 'papel', t, 1.12); k = tk(79, 1)
    for j, (tt, s, sub, cor) in enumerate(((kw(79, 'tall', 'alta') - .15, L('REAL PEOPLE', 'GENTE DE VERDADE'), L('tall and terrifying, in Canaan', 'alta e assustadora, em Canaã'), '#2A0F08'), (b + .3, L('THE LINK: NOT EXPLAINED', 'A LIGAÇÃO: NÃO EXPLICADA'), L('to the giants before the flood', 'com os de antes do dilúvio'), '#2A0F08'), (e + .1, L('THE REST: THEORY', 'O RESTO: TEORIA'), L('mine too', 'a minha também'), VERM))):
        y = 260 + j * 290; p = expo(pr(t, tt, .5)); c.drawRect(skia.Rect.MakeXYWH(140, y - 130, 1640 * p, 240), P('#FFF9EA', .9)); text(c, f'0{j + 1}', 190, y + 40, 150, 900, GOLD if j < 2 else VERM, p=pr(t, tt, .45), tr=-.05, sh=.1); text(c, s, 460, y - 6, fit(s, 104, 900, -.03, 1190), 900, cor, p=pr(t, tt + .12, .5)); text(c, sub, 464, y + 72, 58, 560, '#7A4A1C', fam='G', p=pr(t, {0: tt + .5, 1: tt + 1.2, 2: g}[j], .5))
_pó = {}
def po(c, s, x, y, size, w, p, cor=IVORY, seed=2, t=0.):
    """a palavra se desfaz em pó, da esquerda para a direita"""
    k = (s, size, w)
    if k not in _pó:
        sf = skia.Surface(W, H); cc = sf.getCanvas(); cc.clear(0); text(cc, s, x, y, size, w, IVORY, 'c', -.04, mode='none'); A = sf.toarray()[:, :, 3]; Y, X = np.nonzero(A > 128); r = np.random.default_rng(seed); i = r.choice(len(X), min(2600, len(X)), False); _pó[k] = (X.min(), X.max(), X[i], Y[i], r.random((len(i), 4)))
    x0, x1, X, Y, R_ = _pó[k]; f = mix(x0 - 60, x1 + 160, p); c.save(); c.clipRect(skia.Rect.MakeLTRB(f, 0, W, H)); text(c, s, x, y, size, w, cor, 'c', -.04, sh=.8, mode='none'); c.restore()
    for u_, v_, q in zip(X, Y, R_):
        z = (f - u_ + 40 * (q[0] - .5)) / 700
        if 0 < z < 1: c.drawCircle(u_ + z * 420 * (.4 + q[1]) + 20 * math.sin(6 * z + q[2] * 9), v_ - z * 260 * (q[2] - .25) + 40 * z * math.sin(q[3] * 20 + t), 2 + 5 * q[3] * (1 - z), P(cor, (1 - z) ** 1.4))
def c80(c, t, d):
    a, b = ts(80, 1) - .1, ts(80, 2) - .1; k, z = tk(80), tk(80, 1); s = L('NEPHILIM', 'NEFILINS'); fundo(c, 'vinho', t, 1.12); glow(c, 960, 560, 1000, '#FF5A2A', .22)
    if t < a: pal(c, s, 960, 520, 300, 1700, t, kw(80, 'nephilim', 'nefilins'), 'c', sh=1.1); peq(c, L('was', 'era'), 620, 860, t, k - .4, 90, 300, al='r'); pal(c, L('FEAR', 'O MEDO'), 670, 880, 300, 1100, t, k - .1, color=VERM, sh=1.2); peq(c, L('talking', 'falando'), L(1510, 960), L(860, 1000), t, k + .45, 80, 300, al=L('l', 'c')); return
    if t < b: est(c, 'h_profeta', 1500, 1290, 1090, escuro=.2); shade(c, 'l', .8, k=.7); w = kw(80, 'repeat', 'repetir'); peq(c, L('Moses had his chance to', 'Moisés teve a chance de'), 124, 380, t, a + .1, 72, 300); pal(c, L('REPEAT IT', 'REPETIR'), 112, 620, 250, 1000, t, w, foil=True); return
    po(c, s, 960, 620, fit(s, 300, 900, -.04, 1700), 900, cub(pr(t, b + .15, max(1.4, d - b - .5))), t=t); pal(c, L('HE DIDN’T', 'ELE NÃO REPETIU'), 960, 950, 170, 1500, t, z - .15, 'c', VERM, 1.1)
RESP = (('noite', L('SOMEBODY', 'ALGUÉM'), L('SURVIVED', 'SOBREVIVEU')), ('papel', L('THE BLOOD', 'O SANGUE'), L('ON THE ARK', 'NA ARCA')), ('oxido', L('IT HAPPENED', 'ACONTECEU'), L('AGAIN', 'DE NOVO')), ('indigo', L('THE SPIRITS', 'OS ESPÍRITOS'), L('STAYED', 'FICARAM')), ('vermelho', L('TEN MEN', 'DEZ HOMENS'), L('WERE AFRAID', 'TIVERAM MEDO')))
def c81(c, t, d):
    T_ = [ts(81, j) - .1 for j in range(1, 6)]; k = tk(81); g = te(81, 5) + .1
    if t < T_[0]: fundo(c, 'brasa', t, 1.12); peq(c, L('so give me your', 'então me diga o seu'), 960, L(330, 285), t, OFF[81], 92, 300, al='c'); pal(c, L('NUMBER', 'NÚMERO'), 960, 700, 420, 1720, t, k, 'c', foil=True); return
    if t < g:
        j = max(i for i in range(5) if t >= T_[i]); u = t - T_[j]; bg, s1, s2 = RESP[j]; fundo(c, bg, t, 1.15); pp = bg == 'papel'; num(c, j + 1, 420, 860, 860, t, T_[j] + .08, foil=not pp and j != 4, cor='#2A0F08' if pp else IVORY, sh=0 if pp else 1.1); teoria(c, j + 1, 1290, 330, 1.9, t, pr(u, .12, .45)); peq(c, s1, 830, 680, t, T_[j] + .35, 104, 400, '#2A0F08' if pp else IVORY, sh=0 if pp else .8); pal(c, s2, 822, 850, 170, 980, t, T_[j] + .55, color=VERM if pp else IVORY, sh=.1 if pp else 1); return
    fundo(c, 'noite', t, 1.12); [(teoria(c, j + 1, 280 + j * 340, 380, 1.15, t, pr(t, g + j * .05, .3)), num(c, j + 1, 280 + j * 340, 720, 230, t, g + .05 + j * .05)) for j in range(5)]; pal(c, L('COMMENT YOUR NUMBER', 'COMENTE O SEU NÚMERO'), 960, 950, 130, 1600, t, g + .25, 'c', sh=1)
def c82(c, t, d):
    a = ts(82, 1) - .1; k = tk(82); q1, q2 = expo(pr(t, kw(82, 'numbers', 'números') - .3, .6)), expo(pr(t, kw(82, 'joshua', 'josué') - .3, .6)); m = cub(pr(t, a, .8)); fundo(c, 'noite', t, 1.12)
    for x0, x1, n, q, s in ((0, 960, 'hebrom_n', q1, -1), (960, W, 'hebrom', q2, 1)):
        if q <= 0: continue
        c.save(); c.clipRect(skia.Rect.MakeLTRB(x0, 0, x1, H)); c.translate(0, 1080 * (1 - q) * s); cover(c, img(n), (0, 0, W, H), 1.06 + .006 * t, .5, .35); c.drawRect(TUDO, P(INK, 1, shader=lin((0, 0), (0, H), [(INK, .55), (INK, .05), (INK, .75)]))); c.restore()
    text(c, L('NUMBERS 13', 'NÚMEROS 13'), 480, 190, L(120, 112), 900, IVORY, 'c', sh=1.2, p=pr(t, kw(82, 'numbers', 'números') - .1, .5)); text(c, L('JOSHUA 14', 'JOSUÉ 14'), 1440, 190, L(120, 112), 900, IVORY, 'c', sh=1.2, p=pr(t, kw(82, 'joshua', 'josué') - .1, .5))
    text(c, L('ten men turned back', 'dez homens voltaram'), 480, 270, 58, 500, FOIL, 'c', fam='G', sh=1, p=pr(t, kw(82, 'numbers', 'números') + .5, .5)); text(c, L('one old man went up', 'um velho subiu'), 1440, 270, 58, 500, FOIL, 'c', fam='G', sh=1, p=pr(t, kw(82, 'joshua', 'josué') + .5, .5)); c.drawLine(960, 540 - 540 * (1 - m), 960, 540 + 540 * (1 - m), P(IVORY, (1 - m) * q2, 8)); pal(c, L('THE SAME MOUNTAIN', 'O MESMO MONTE'), 960, 980, 190, 1720, t, k - .2, 'c', sh=1.4)
def c83(c, t, d):
    a, b, e = ts(83, 1) - .1, ts(83, 2) - .1, ts(83, 3) - .1; k = tk(83)
    if t < a: fundo(c, 'noite', t, 1.12); glow(c, 1450, 480, 640, '#FF8A3C', .5); est(c, 'x_moises', 1450, 1500, 1420, escuro=.96, sombra=0); shade(c, 'l', .6); dz(c, t, 83, 0, 120, 320, 138, 1000); return
    if t < b: fundo(c, 'vermelho', t, 1.15); q = cub(pr(t, a + .2, .9)); est(c, 'g_amon', 1420 - 60 * q, 1150 + 190 * q, 900, rot=36 * q, escuro=.2); est(c, 'x_moises', 930, 1140, 900); shade(c, 'l', .6, '#3A0608', .5); peq(c, L('he beat', 'ele venceu'), 124, 380, t, a + .05, 84, 300, sh=1); pal(c, L('OG', 'OGUE'), 112, 690, 400, 620, t, kw(83, 'og', 'ogue') - .05, sh=1.1); peq(c, L('the giant king', 'o rei gigante'), 124, 800, t, kw(83, 'giant', 'gigante') - .15, 66, 500, FOIL, fam='G'); return
    pint(c, 'hebrom', t - b, 1.12, .02, .5, .1); escurece(c, .12, '#3A1206'); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 700, W, 960)); video(c, 'v_mar2', t, (0, 700, W, 1080), 1.3); c.drawRect(TUDO, P('#2036B8', .35)); c.restore(); c.drawRect(skia.Rect.MakeLTRB(0, 694, W, 702), P(FOIL, .5)); f = cub(pr(t, e, 1.6)); duna(c, 950, '#140608', .9, 18); u = cl((t - b) / 1.6)
    for i in range(12): x = 560 + i * 96 - 240 * (1 - cub(u)); y = mix(yduna(x, 950, .9, 18) + 6, 706, f); homem(c, x + 60 * f, y, mix(190, 92, f), '#140608', 1, t * 5 + i if u < 1 or 0 < f < 1 else None, caj=i % 3 == 0)
    est(c, 'x_moises', 260, 1040, 640, escuro=.35 * (1 - f)); shade(c, 't', .75, k=.45)
    if t < e: peq(c, L('he brought Israel to the', 'levou Israel até o'), 480, 150, t, b + .1, 68, 300, sh=1.1); pal(c, L('RIVER', 'RIO'), 470, 380, 270, 1200, t, kw(83, 'river', 'rio'), sh=1.2)
    else: peq(c, L('and he never', 'e ele nunca'), 480, 150, t, e, 80, 300, sh=1.1); pal(c, L('CROSSED', 'ATRAVESSOU'), 470, 390, 290, 1380, t, k, color=IVORY, sh=1.3)
def c84(c, t, d):
    a, b = ts(84, 1) - .1, ts(84, 2) - .1; k, z = tk(84), tk(84, 1)
    if t < a: pint(c, 'moises2', t, 1.05, .035, .25, .3, .02); shade(c, 'b', .95, k=.55); pal(c, L('THE WHOLE LAND', 'A TERRA INTEIRA'), 112, 960, 210, 1680, t, kw(84, 'whole', 'inteira') - .1, sh=1.2); peq(c, L('God showed him', 'Deus mostrou a ele'), 124, 740, t, OFF[84] + .1, 78, 300, sh=1.1); return
    if t < b: pint(c, 'moises2', t - a, 1.9, .05, .08, .02); c.drawRect(TUDO, P('#FFB060', .5, blend=skia.BlendMode.kSoftLight)); shade(c, 'b', .9, k=.6); peq(c, L('buried him', 'sepultou'), 960, 560, t, a, 88, 300, al='c', sh=1.1); pal(c, L('HIMSELF', 'ELE MESMO'), 960, 860, 340, 1720, t, k, 'c', foil=True, sh=1.3); return
    q = pr(t, b + .1, max(1., z - b + .25)); f = q ** 2.2; fundo(c, 'brasa', t, 1.15); glow(c, 960, 540, 1000, '#FFE2A0', .9); g = mix(560, 0, f); homem(c, 960, 960, 300, '#1A0803', 1 - .2 * f, caj=False) if 0 else None
    for s_ in (-1, 1):
        x = 960 + s_ * g; c.save(); p = skia.Path(); r = np.random.default_rng(40).random(14); pts = [(x + 26 * (r[i] - .5), -20 + i * 86) for i in range(14)]; p.moveTo(*pts[0]); [p.lineTo(*o) for o in pts[1:]]; X = -20 if s_ < 0 else W + 20; p.lineTo(X, H + 20); p.lineTo(X, -20); p.close(); c.drawPath(p, P(INK, .8, 0, 40)); c.clipPath(p, True); cover(c, img('f_pedra'), (0, 0, W, H), 1.2, .5 + .3 * s_, .5); c.drawRect(TUDO, P('#2A1206', .55 + .25 * f)); c.drawPath(p, P('#FFD38A', .8 * (1 - f), 8)); c.restore()
    peq(c, L('and hid the', 'e escondeu o'), 960, 330, t, b, 84, 300, al='c', sh=1.2); pal(c, L('GRAVE', 'TÚMULO'), 960, 760, 460, 1700, t, z, 'c', sh=1.4)
def c85(c, t, d):
    a = ts(85, 1) - .1
    if t < a: fundo(c, 'vermelho', t, 1.15); pal(c, L('WHY?', 'POR QUÊ?'), 960, 760, 620, 1720, t, tk(85), 'c', sh=1); return
    tela_final(c, t - a, L('Why Did God Hide the Body of Moses?', 'Por que Deus escondeu o corpo de Moisés?'), None, 'noite'); est(c, 'h_profeta', 1500, 1300, 610, a=pr(t, a + .3, .6), escuro=.15)
CENAS4 = [globals()[f'c{i}'] for i in range(68, 86)]
