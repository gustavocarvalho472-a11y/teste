"""B4 · capítulos II e III (cenas 15 a 41): as quatro teorias e os doze homens"""
from cenas1 import *

def num(c, n, x, y, z, t, t0, al='c', foil=True, a=1., cor=IVORY, sh=1.1):
    q = back(pr(t, t0 - .07, .45)); q > 0 and text(c, str(n), x, y, z * mix(1.7, 1 + .012 * max(0, t - t0), cl(q)), 900, cor, al, -.05, a=cl(q * 2) * a, sh=sh, mode='none', foil=foil)
def teoria(c, j, x, y, s, t, p=1., on=1.):
    """ícone de cada teoria: 1 o gigante na arca · 2 a gota de sangue · 3 de novo · 4 o olho · 5 o gafanhoto"""
    if p <= 0: return
    q = back(cl(p)); c.saveLayerAlpha(None, int(255 * cl(on))); c.translate(x, y); c.scale(s * q, s * q)
    if j == 1: est(c, 'x_goya', 6, -44, 104, esp=True, sombra=0); arca(c, 0, 26, .165, t)
    elif j == 2: g = skia.Path(); g.moveTo(0, -96); g.cubicTo(18, -46, 62, -10, 62, 32); g.cubicTo(62, 92, -62, 92, -62, 32); g.cubicTo(-62, -10, -18, -46, 0, -96); c.drawPath(g, P(VERM, 1, shader=lin((-60, -80), (60, 80), ['#FF8A5C', '#A3150F']))); c.drawArc(skia.Rect.MakeLTRB(-40, -4, 40, 66), 110, 70, False, P('#FFD3BE', .8, 6))
    elif j == 3:
        for k in (0, 180): c.save(); c.rotate(k + t * 14); c.drawArc(skia.Rect.MakeLTRB(-76, -76, 76, 76), 12, 138, False, P(GOLD, 1, 15)); g = skia.Path(); g.moveTo(48, 8); g.lineTo(104, 8); g.lineTo(76, -34); g.close(); c.drawPath(g, P(GOLD)); c.restore()
    elif j == 4: olho(c, 0, 0, 50, t, 1, .35)
    else: est(c, 'x_gafa', 0, 62, 124, sombra=.4)
    c.restore()
def c15(c, t, d):
    e = ts(15, 1) - .12; f = ts(15, 2) - .1
    if t < e: capa(c, t, 2, L('FOUR WAYS', 'QUATRO'), L('ACROSS', 'TRAVESSIAS'), L('the water', 'pela água'), 'indigo', '#0B0A2A', ('g_herma', 1680, 1240, 960)); return
    u = t - e; video(c, 'v_mar2', u + 1, z=1.1); shade(c, 't', .6)
    for j in range(4): num(c, j + 1, 330 + j * 420, 660 - 10 * math.sin(t * 1.3 + j), 460, t, e + .1 + j * .16)
    agua(c, t, 640, .1, a=.95); t < f + .1 and pal(c, L('KEEP COUNT', 'VÁ CONTANDO'), 960, 960, 170, 1500, t, ts(15, 1), 'c', sai=f - .1); peq(c, L('at the end, I want', 'no final, eu quero'), 960, 830, t, f, 62, 400, al='c', fam='G'); pal(c, L('YOUR NUMBER', 'O SEU NÚMERO'), 960, 990, 170, 1500, t, tk(15, 1) - .15, 'c', foil=True)
def c16(c, t, d):
    k = tk(16); video(c, 'v_nuvem2', t, z=1.2); escurece(c, .3); q = expo(pr(t, k - .5, 1.3)); est(c, 'x_gigante', 1400, 1720 - 345 * q, 1080, corte=.6, sombra=.5); agua(c, t, 880 - 14 * q, .15); chuva(c, t, .85); shade(c, 'l', .8, k=.6); num(c, 1, 330, 640, 700, t, OFF[16]); peq(c, L('Somebody', 'Alguém'), 120, 800, t, ts(16, 1), 76, 300); pal(c, L('SURVIVED', 'SOBREVIVEU'), 112, 970, 200, 1000, t, k)
def cena_arca(c, t, x, y, z, u, furo=0., goya=True):
    c.save(); c.translate(960, 540); c.scale(z, z); c.translate(-x, -y); goya and est(c, 'x_goya', 1190, 550, 560, esp=True, sombra=0); arca(c, 1150, 900, .92, t, bal=.7, furo=furo); c.restore()
def c17(c, t, d):
    e = ts(17, 1) - .12; k = tk(17); o = kw(17, 'og', 'ogue')
    if t < o - .5: fundo(c, 'papel', t, 1.12); papel(c, 'folha1', 1440, 560, 660, 920, 4 - .6 * t, pr(t, 0, .5), 4, 1.1, .5, .3); dz(c, t, 17, 0, 120, 260, 118, 900, color='#2A0A08', key=VERM, sh=0, ate=o - .5); selo(c, 'T', 124, 900, pr(t, .4, .5))
    elif t < e: u = t - o + .5; fundo(c, 'vermelho', t, 1.15); q = expo(pr(u, 0, .7)); est(c, 'x_goya', 1420, 1200 + 180 * (1 - q), 1180 * (1 + .015 * u)); shade(c, 'l', .5, '#4A0808', .6); pal(c, L('OG', 'OGUE'), 110, 620, 620, 1000, t, o, sh=1); peq(c, L('giant king of Bashan', 'rei gigante de Basã'), 126, 760, t, kw(17, 'giant', 'rei'), 78, 500, FOIL, fam='G'); selo(c, 'T', 126, 850, 1)
    else:
        u = t - e; video(c, 'v_nuvem2', u, z=1.2); escurece(c, .35, '#0A0620'); s = kw(17, 'swore', 'jurou') - .15; cena_arca(c, t, 1010 + 8 * u, 425, 1.22 + .02 * u, u); chuva(c, t, .9); shade(c, 'l', .85, k=.6)
        if t < s: peq(c, L('on a beam, under the', 'numa viga, debaixo da'), 116, 300, t, ts(17, 1) + .2, 60, 300); pal(c, L('GUTTER', 'CALHA'), 110, 500, 210, 800, t, k); peq(c, L('of the ark', 'da arca'), 116, 600, t, kw(17, 'ark', 'arca') - .2, 78, 500, FOIL, fam='G')
        else: peq(c, L('and swore to serve Noah', 'e jurou servir Noé'), 116, 340, t, s, 60, 300); pal(c, L('FOREVER', 'PARA SEMPRE'), 110, 540, 200, 830, t, kw(17, 'forever', 'sempre'), foil=True)
def pao(c, x, y, s, r=0.):
    c.save(); c.translate(x, y); c.rotate(r); c.scale(s, s); c.drawOval(skia.Rect.MakeLTRB(-96, -40, 96, 52), P(INK, .5, 0, 14)); c.drawOval(skia.Rect.MakeLTRB(-96, -52, 96, 44), P(INK, 1, shader=lin((-80, -50), (80, 50), ['#F0B96A', '#8A4A18']))); [c.drawLine(k * 40 - 16, -30, k * 40 + 14, 8, P('#5E2C0C', .8, 8)) for k in (-1, 0, 1)]; c.restore()
def c18(c, t, d):
    e = ts(18, 1) - .1; k = tk(18); fr = cub(pr(t, kw(18, 'hole', 'buraco') - .1, .5)); video(c, 'v_nuvem2', t + 3, z=1.2); escurece(c, .4, '#0A0620'); c.save(); c.translate(760, 600); c.scale(2.5, 2.5); c.translate(-250, 60); arca(c, 0, 0, 1, 0, bal=0, furo=fr * 1.15); c.restore(); est(c, 'x_goya', 1590 + 60 * (1 - expo(pr(t, .1, 1))), 1240, 980, esp=True, sombra=.4); chuva(c, t, .7)
    for j, q in enumerate((e + .15, k + .1, k + .75)): f = pr(t, q, .75); 0 < f < 1 and pao(c, mix(770, 1390, cub(f)), 600 - 170 * math.sin(f * math.pi), .95, 70 * f)
    shade(c, 'b', .92, k=.45); t < e and dz(c, t, 18, 0, 110, 790, 104, 1700, ate=e - .1); peq(c, L('and passed him his', 'e passava a'), 116, 860, t, e + .05, 60, 300); pal(c, L('DINNER, EVERY DAY', 'COMIDA, TODO DIA'), 110, 1010, 150, 1560, t, k)
def c19(c, t, d):
    a, b = ts(19, 1) - .1, ts(19, 2) - .1; k = tk(19)
    if t < b:
        fundo(c, 'papel', t, 1.12); r = skia.Rect.MakeXYWH(980, 170, 800, 700); c.save(); c.translate(1380, 520); c.rotate(3 - .4 * t); c.translate(-1380, -520); c.save(); c.translate(14, 24); c.drawRect(skia.Rect.MakeXYWH(955, 145, 850, 750), P(INK, .55, 0, 24)); c.restore(); c.drawRect(skia.Rect.MakeXYWH(955, 145, 850, 750), P('#F4E9D2')); c.clipRect(r); c.save(); c.translate(980, 170); c.scale(.72, .72); video(c, 'v_nuvem2', t, z=1.2); c.translate(-560, 60); est(c, 'x_goya', 1190, 550, 560, esp=True, sombra=0); arca(c, 1150, 900, .92, t); c.restore(); c.restore(); carimbo(c, L('LEGEND', 'LENDA'), 1400, 830, 130, t, kw(19, 'written', 'escrita'), -7)
        dz(c, t, 19, 0, 120, 280, 130, 800, color='#2A0A08', sh=0)
        if t > a: p = expo(pr(t, a + .2, 1.8)); rule(c, 130, 860, 560, pr(t, a + .2, 1.8), VERM, 7); peq(c, L('MOSES', 'MOISÉS'), 130, 510, t, a + .1, 44, 800, '#2A0F08', sh=0, tr=.06); peq(c, L('THIS STORY', 'ESTA LENDA'), 860, 510, t, a + 1.1, 44, 800, VERM, 'r', sh=0, tr=.06); [c.drawLine(130 + 73 * i, 548, 130 + 73 * i, 572, P(VERM, cl(p * 11 - i), 4)) for i in range(11)]; peq(c, L('many centuries', 'muitos séculos'), 130, 690, t, kw(19, 'many', 'muitos'), 78, 400, '#2A0F08', fam='G', sh=0)
    else: fundo(c, 'noite', t, 1.12); pint(c, 'entrada', t - b, 1.35, .03, .85, .35, a=.8); shade(c, 'l', .9, k=.85); dz(c, t, 19, 2, 120, 200, 92, 1100, ate=k - .2); pal(c, L('INSIDE', 'DENTRO'), 112, 700, 400, 1500, t, k, foil=True, sh=1.1); fonte(c, t - b, L('GENESIS 7:23', 'GÊNESIS 7:23'), 'B', 124, 930, IVORY)
def c20(c, t, d):
    a, b = ts(20, 1), ts(20, 2) - .12; k = tk(20)
    if t < b: fundo(c, 'papel', t, 1.12); num(c, 2, 1420, 850, 900, t, OFF[20], foil=False, cor='#2A0F08', sh=0); peq(c, L('the blood came', 'o sangue veio'), 122, 380, t, a, 84, 300, '#2A0F08', sh=0); pal(c, L('ON BOARD', 'A BORDO'), 112, 600, 260, 900, t, k, color=VERM, sh=.1); teoria(c, 2, 250, 800, 1.25, t, pr(t, k + .1, .4)); return
    u = t - b; fundo(c, 'noite', t, 1.12); w = kw(20, 'carried', 'trazia') - .1; f = cub(pr(t, w, 1.5))
    for i in range(8):
        x = 290 + i * 191; q = back(pr(u, .05 + i * .06, .4)); m = i in (1, 3, 5, 7); sel = i == 5; q > 0 and homem(c, x, 720, (330 if not m else 296) * q, mix_cor('#C98A4A' if m else '#7A4A26', VERM, f) if sel else '#C98A4A' if m else '#7A4A26', 1, caj=False)
    if f > 0:
        for g in range(1, 4):
            for j in range(2 ** g): x0 = 1245 + ((j // 2) - (2 ** (g - 1) - 1) / 2) * 640 / 2 ** (g - 1); x1 = 1245 + (j - (2 ** g - 1) / 2) * 640 / 2 ** g; q = cl(f * 3 - g + 1); q > 0 and (c.drawLine(x0, 660 + g * 88, mix(x0, x1, q), mix(660 + g * 88, 748 + g * 88, q), P(VERM, .9, 5)), q >= 1 and c.drawCircle(x1, 748 + g * 88, 11, P(VERM)))
    dz(c, t, 20, 2, 120, 90, 92, 1650, ate=w - .1); peq(c, L('the giants, in her', 'os gigantes, na'), 122, 190, t, w, 70, 300); pal(c, L('FAMILY LINE', 'FAMÍLIA DELA'), 116, 330, 170, 1000, t, kw(20, 'family', 'família'), color='#FF6A45')
def c21(c, t, d):
    a, b = ts(21, 1) - .1, ts(21, 2) - .1; k = tk(21)
    if t < a: fundo(c, 'vinho', t, 1.12); est(c, 'm_ouro', 1460, 1330, 1180, escuro=.25); shade(c, 'l', .8, k=.7); dz(c, t, 21, 0, 120, 280, 124, 1000); poeira(c, t); return
    if t < b: fundo(c, 'papel', t, 1.12); peq(c, L('But the Bible', 'Mas a Bíblia'), 960, 330, t, a, 80, 400, '#2A0F08', 'c', 'G', sh=0); carimbo(c, L('NEVER SAYS IT', 'NUNCA DIZ ISSO'), 960, 650, fit(L('NEVER SAYS IT', 'NUNCA DIZ ISSO'), 230, 900, .04, 1500), t, kw(21, 'never', 'nunca'), -4); return
    u = t - b; fundo(c, 'noite', t, 1.12); est(c, 'm_velada', 1600, 1420, 1250, escuro=.72); shade(c, 'l', .5)
    for j, s in enumerate((L('Shem’s wife', 'mulher de Sem'), L('Ham’s wife', 'mulher de Cam'), L('Japheth’s wife', 'mulher de Jafé'))): y = 300 + j * 215; peq(c, s, 130, y, t, b + .1 + j * .22, 58, 400, FOIL, fam='G'); w = 860 * expo(pr(u, .2 + j * .22, .6)); c.drawRect(skia.Rect.MakeXYWH(130, y + 24, w, 88), P(IVORY, .94)); (u * 1.7 + j * .3) % 1 < .5 and c.drawLine(152, y + 42, 152, y + 94, P(INK, .9, 5))
    pal(c, L('NO NAME', 'SEM NOME'), 1420, 1000, 190, 860, t, k + .1, 'c', VERM, 1.2)
def c22(c, t, d):
    a, b = ts(22, 1) - .1, ts(22, 2) - .1; k = tk(22)
    if t < a:
        m = kw(22, 'you', 'já', 1 if LANG == 'en' else 0) - .1; fundo(c, 'vinho', t, 1.12); est(c, 'a_asas', 1410, 1330, 850, escuro=.5); est(c, 'm_velada', 1450, 1330, 1000, escuro=.1); shade(c, 'l', .85, k=.7); peq(c, L('the wives of the', 'as esposas dos'), 124, 330, t, kw(22, 'wives', 'esposas') - .1, 66, 300, sai=m); pal(c, L('FALLEN ANGELS', 'ANJOS CAÍDOS'), 116, 490, 180, 1000, t, kw(22, 'fallen', 'anjos'), sai=m); peq(c, L('you have seen', 'você já viu'), 124, 400, t, m + .1, 78, 300); pal(c, L('THIS MOVE', 'ESSE TRUQUE'), 116, 600, 210, 1000, t, kw(22, 'move', 'truque') - .1, foil=True); return
    u = t - a; fundo(c, 'papel', t, 1.12); barras(c, 90, 120, 1760, 9, 100, '#2A0F08', 12, 30, .13); R0 = 400 * expo(pr(t, a + .15, .8)); f = torn(max(20, int(2 * R0)), max(20, int(2.2 * R0)), 9, 16 if R0 > 100 else 2); c.save(); c.translate(1340 - R0, 540 - 1.1 * R0); c.clipPath(f, True); cover(c, img('f_noite'), (-100, -100, 1000, 1000)); c.restore()
    q = back(pr(t, k - .35, .5)); 
    if q > 0: c.save(); c.translate(1340 - R0, 540 - 1.1 * R0); c.clipPath(f, True); c.translate(-(1340 - R0), -(540 - 1.1 * R0)); est(c, 'm_ouro', 1340 + 700 * (1 - q), 1090, 1060); c.restore()
    c.save(); c.translate(1340 - R0, 540 - 1.1 * R0); c.drawPath(f, P(INK, .7, 14, 8)); c.restore()
    if t < b: dz(c, t, 22, 1, 120, 330, 120, 760, color='#2A0A08', key=VERM, sh=0)
    else: peq(c, L('somebody fills it with a', 'alguém põe ali uma'), 124, 420, t, b + .05, 58, 400, '#2A0F08', sh=0); pal(c, L('WOMAN', 'MULHER'), 112, 650, 260, 800, t, k, color=VERM, sh=.2)
def c23(c, t, d):
    a, b = ts(23, 1), ts(23, 2) - .12; k = tk(23)
    if t < b: fundo(c, 'oxido', t, 1.12); num(c, 3, 1400, 850, 900, t, OFF[23]); shade(c, 'l', .6, k=.6); peq(c, L('it happened', 'aconteceu'), 122, 400, t, a, 84, 300); pal(c, L('AGAIN', 'DE NOVO'), 112, 640, 300, 900, t, k, color=IVORY); return
    u = t - b; w = kw(23, 'whole', 'tudo') - .15; g = expo(pr(t, w, .7)); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, mix(W, W / 2, g), H)); pint(c, 'queda', u, 1.1, .03, .5, .18); c.restore()
    if g > 0: c.save(); c.translate(W, 0); c.scale(-1, 1); c.clipRect(skia.Rect.MakeLTRB(0, 0, W / 2 * g, H)); pint(c, 'queda', u, 1.1, .03, .5, .18); c.restore(); c.drawLine(W - W / 2 * g, 0, W - W / 2 * g, H, P(IVORY, .9, 5))
    shade(c, 'b', .92, k=.6); t < w and dz(c, t, 23, 2, 120, 690, 104, 1650, ate=w - .15); pal(c, L('STARTED OVER', 'TUDO DE NOVO'), 960, 960, 220, 1740, t, w + .1, 'c', sh=1.2)
def c24(c, t, d):
    a, b = ts(24, 1) - .1, ts(24, 2) - .1; k, z = tk(24), tk(24, 1)
    if t < b:
        fundo(c, 'noite', t, 1.12); ab = mix(.10, .42, cub(pr(t, k - .5, 1.2))); X0, X1, Y0 = 1130, 1660, 110; c.drawRect(skia.Rect.MakeLTRB(X0, Y0, X1, H), P('#FFD98A', 1, shader=lin((0, Y0), (0, H), ['#FFF3CB', '#F08A2C']))); glow(c, 1390, 560, 900, '#FF9A3C', .5 * ab / .42)
        dx = (X1 - X0) * (1 - ab); D = skia.Path(); D.moveTo(X0, Y0); D.lineTo(X0 + dx, Y0 + 60 * ab * 2); D.lineTo(X0 + dx, H); D.lineTo(X0, H); D.close(); c.drawPath(D, P(INK, 1, shader=lin((X0, 0), (X0 + dx, 0), ['#1A0905', '#6B3416']))); 
        for j in range(1, 5): xx = X0 + dx * j / 5; c.drawLine(xx, Y0 + 60 * ab * 2 * j / 5, xx, H, P('#120502', .7, 4))
        c.drawCircle(X0 + dx - 44, 640, 15, P(GOLD)); L_ = skia.Path(); L_.moveTo(X0 + dx, H); L_.lineTo(X1, H); L_.lineTo(X1 + 420 * ab, H + 200); L_.lineTo(X0 + dx - 300, H + 200); L_.close(); c.drawRect(skia.Rect.MakeLTRB(X0 - 30, Y0 - 30, X1 + 30, H + 40), P('#2A1008', 1, 34)); poeira(c, t)
        if t > a: elo(c, 1020, 330, 1800, 800, expo(pr(t, z - .35, .8)), 1.25); elo(c, 1020, 830, 1800, 420, expo(pr(t, z - .1, .8)), 1.25)
        if t < a: dz(c, t, 24, 0, 110, 170, 96, 900, ate=k - .2); pal(c, L('DOOR OPEN', 'PORTA ABERTA'), 106, 760, 180, 900, t, k - .1, foil=True)
        else: dz(c, t, 24, 1, 110, 130, 96, 860, ate=z - .2); pal(c, L('CHAINS', 'CADEIAS'), 106, 690, 230, 880, t, z, color=VERM); fonte(c, t - a, L('JUDE 6', 'JUDAS 6'), 'B', 114, 900, IVORY)
        return
    u = t - b; fundo(c, 'papel', t, 1.12)
    for j, (s, tt) in enumerate(((L('GENESIS', 'GÊNESIS'), kw(24, 'genesis', 'gênesis')), (L('ENOCH', 'ENOQUE'), kw(24, 'enoch', 'enoque')))): x = 560 + j * 800; q = pr(u, .05 + j * .15, .5); c.save(); c.translate(0, 80 * (1 - expo(q))); c.drawRect(skia.Rect.MakeXYWH(x - 300, 190, 600, 640), P(INK, .35 * q, 0, 26)); c.drawRect(skia.Rect.MakeXYWH(x - 300, 180, 600, 640), P('#FFF9EA', q)); peq(c, s, x, 290, t, tt - .1, 60, 900, '#2A0F08', 'c', sh=0, tr=.08); [c.drawLine(x - 230, 380 + 62 * r, x + 230, 380 + 62 * r, P('#B9A27C', .6 * q, 3)) for r in range(7)]; corta(c, x - 220, x + 220, 590, pr(t, tt + .15, .35)); c.restore()
    pal(c, L('NO SECOND TIME', 'NENHUMA SEGUNDA VEZ'), 960, 990, 170, 1700, t, kw(24, 'second', 'segunda') - .1, 'c', VERM, .2)
def fumaca(c, x, y, t, p, h='#FF9A4A', n=48, seed=3, alt=700, larg=260):
    r = np.random.default_rng(seed).random((n, 4))
    for q in r: u = (q[0] + t * (.10 + .10 * q[1])) % 1; X = x + (q[2] - .5) * larg * (.3 + u) + 60 * math.sin(u * 5 + q[3] * 6 + t); Y = y - alt * u; R_ = (70 + 230 * u) * min(1, .45 + larg / 500); c.drawCircle(X, Y, R_, P(h, 1, shader=rad((X, Y), R_, [(h, .10 * p * math.sin(math.pi * u)), (h, 0)]), blend=skia.BlendMode.kScreen))
def c25(c, t, d):
    a, b, e = ts(25, 1) - .1, ts(25, 2) - .1, ts(25, 3); k, z = tk(25), tk(25, 1)
    if t < a: fundo(c, 'indigo', t, 1.12); num(c, 4, 1400, 850, 900, t, OFF[25]); peq(c, L('the', 'a'), 122, 400, t, kw(25, 'the', 'a') if LANG == 'en' else ts(25, 0) + .6, 84, 300); pal(c, L('STRANGE', 'ESTRANHA'), 112, 620, 260, 940, t, k); peq(c, L('one', ''), 122, 740, t, kw(25, 'one', 'a') if LANG == 'en' else 99, 84, 300); return
    fundo(c, 'noite', t, 1.12); f = cub(pr(t, b, 1.6)); glow(c, 1390, 560, 620, '#FF7A30', .28 * f); est(c, 'g_fenda', 1390, 1180, 1060, escuro=.25 + .5 * f); fumaca(c, 1390, 640, t, 1.6 * f); poeira(c, t, 40); olho(c, 1524, 482, 26, t, pr(t, z, .4)); shade(c, 'l', .6, k=.6)
    if t < b: dz(c, t, 25, 1, 120, 330, 130, 800)
    else: peq(c, L('but something in them', 'mas algo dentro deles'), 124, L(420, 340), t, b + .05, 66, 400, fam='G'); pal(c, L('DIDN’T', 'NÃO'), 112, 720, 330, 900, t, z, foil=True)
def c26(c, t, d):
    video(c, 'v_vulcao', t, z=1.15); escurece(c, .35); fumaca(c, 1500, 1100, t, 1.3, alt=1100, larg=700); verso(c, t, 26, 0, len(VOZ[26]['words']), 250, 300, 104, 1440, tinta='#F7DFC0', corhot='#A3150F'); fonte(c, t, L('1 ENOCH 15:8, ABRIDGED', '1 ENOQUE 15:8, RESUMIDO'), 'E', 250, 940, IVORY)
def brasas(c, t, apaga, uma=0.):
    for i in range(10):
        x = 285 + i * 150; off = cub(pr(t, apaga + i * .13, .3)) if i != 6 else 0; k = (1 - off) * (.85 + .15 * math.sin(t * 5 + i * 2)); r = 44; glow(c, x, 560, 190, '#FF7A1E', .5 * k); c.drawCircle(x, 560, r, P('#3A1A10')); c.drawCircle(x, 560, r, P(GOLD, k, shader=rad((x, 560), r, ['#FFF3C4', '#FFA62E', '#B23A0E'], [0, .5, 1]))); off > .5 and fumaca(c, x, 540, t + i, .8 * off * (1 - pr(t, apaga + 1.6 + i * .13, 1)), '#B8A89A', 6, i, 260, 80)
def c27(c, t, d):
    a = ts(27, 1) - .1; k = tk(27)
    if t < a: fundo(c, 'papel', t, 1.12); papel(c, 'folha2', 1440, 570, 640, 900, 4 - .5 * t, pr(t, .05, .5), 6, 1.15, .5, .4); dz(c, t, 27, 0, 120, 190, 112, 960, color='#2A0A08', key=VERM, sh=0, ate=a - .2); fonte(c, t, L('JUBILEES 10', 'JUBILEUS 10'), 'T', 124, 930); return
    n9 = kw(27, 'nine', 'nove'); fundo(c, 'noite', t, 1.12); brasas(c, t, n9 - .1); peq(c, L('God locked up', 'Deus prendeu'), 960, 250, t, a + .05, 72, 300, al='c', fam='G'); pal(c, L('9 OUT OF 10', '9 EM CADA 10'), 960, 930, 260, 1600, t, n9, 'c')
def c28(c, t, d):
    k = tk(28); fundo(c, 'noite', t, 1.18); q = cub(pr(t, 0, .9)); olho(c, mix(1185, 960, q), mix(560, 400, q), mix(26, 104, q) * (1 + .02 * t), t, 1, .9); pal(c, L('ONE', 'UM'), 960, 850, 340, 1500, t, k, 'c', foil=True, sh=1.1); peq(c, L('in ten stayed', 'em cada dez ficou'), 960, 970, t, kw(28, 'in', 'em'), 84, 300, al='c')
def c29(c, t, d):
    a, b, e = ts(29, 1) - .1, ts(29, 2) - .1, ts(29, 3) - .1; k = tk(29)
    if t < a: fundo(c, 'papel', t, 1.12); papel(c, 'folha1', 1240, 580, 500, 740, -5 + .4 * t, pr(t, 0, .5), 4, 1.1, .5, .3); papel(c, 'folha2', 1610, 540, 500, 740, 5 - .4 * t, pr(t, .15, .5), 6, 1.1, .5, .4); faixa(c, L('NOT IN MOST BIBLES', 'FORA DA MAIORIA DAS BÍBLIAS'), 1400, 700, L(74, 54), t, kw(29, 'most', 'maioria'), -6); dz(c, t, 29, 0, 110, 170, 100, 840, color='#2A0A08', key=VERM, sh=0); return
    if t < b: fundo(c, 'vermelho', t, 1.15); rays(c, 960, 540, 300, 1500, 96, t, FOIL, .35 * expo(pr(t, a, .6))); pal(c, L('HOLD ON TO THIS', 'GUARDE A IDEIA'), 960, 620, 270, 1700, t, a + .1, 'c'); return
    u = t - b; fundo(c, 'indigo', t, 1.12); f = cub(pr(t, e, 1.8)); est(c, 'g_fenda', 1420, 1200, 1080, a=1 - .82 * f, escuro=.3); fumaca(c, 1420, 1000, t, .5 + 1.4 * f, alt=900, larg=500); f > 0 and olho(c, 1557, 488, 26, t, f); shade(c, 'l', .55)
    if t < e: dz(c, t, 29, 2, 120, 360, 122, 900)
    else: dz(c, t, 29, 3, 120, 160, 92, 960, ate=k - .55); pal(c, L('NOT A BODY', 'NÃO UM CORPO'), 112, 700, 250, 1080, t, k - .35, foil=True)
def c30(c, t, d):
    a, b = ts(30, 1) - .1, ts(30, 2) - .1; k, z = tk(30), tk(30, 1)
    if t < b:
        fundo(c, 'vinho' if t < a else 'papel', t, 1.12)
        if t < a: [teoria(c, j + 1, 330 + j * 420, 500, 1.35, t, pr(t, .02 + j * .1, .35)) for j in range(4)]; [num(c, j + 1, 330 + j * 420, 860, 210, t, .1 + j * .1) for j in range(4)]; return
        papel(c, 'folha1', 1330, 560, 480, 700, -6 + .5 * (t - a), pr(t, a, .5), 4, 1.1, .5, .3); papel(c, 'evangelho', 1650, 590, 460, 680, 6 - .4 * (t - a), pr(t, a + .2, .5), 8, 1.1, .5, .3); s = k - .45; t < s and dz(c, t, 30, 1, 110, 170, 96, 900, color='#2A0A08', key=VERM, sh=0, ate=s - .15)
        if t > s:
            q = back(pr(t, s, .45)); w = 860; on = pr(t, k + .35, .12); pr_ = 1 - .06 * math.sin(math.pi * pr(t, k + .25, .3)); c.save(); c.translate(540, 560); c.scale(q * pr_, q * pr_); r = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(-w / 2, -100, w, 200), 100, 100); c.save(); c.translate(0, 16); c.drawRRect(r, P(INK, .5, 0, 24)); c.restore(); c.drawRRect(r, P('#2A0F08' if on >= 1 else VERM)); s_ = L('SUBSCRIBED', 'INSCRITO') if on >= 1 else L('SUBSCRIBE', 'INSCREVA-SE'); text(c, s_, 0, 34, fit(s_, 104, 900, .02, w - 120), 900, IVORY, 'c', .02, mode='none'); c.restore(); mx, my = mix(900, 700, expo(pr(t, s + .1, .5))), mix(900, 640, expo(pr(t, s + .1, .5))); m = skia.Path(); m.moveTo(0, 0); [m.lineTo(*v) for v in ((0, 62), (15, 49), (26, 74), (38, 68), (27, 44), (46, 42))]; m.close(); c.save(); c.translate(mx, my); c.scale(1.5, 1.5); c.drawPath(m, P(INK)); c.drawPath(m, P(IVORY, 1, 3)); c.restore()
        return
    u = t - b; fundo(c, 'brasa', t, 1.12)
    for j, n in enumerate(('h_gasto', 'h_severo', 'g_barba', 'h_profeta')): q = expo(pr(u, j * .1, .6)); est(c, n, 260 + j * 467, 1010 + 90 * (1 - q), 720 + 8 * u, a=q, escuro=.55 * (1 - pr(t, z - .1, .4)))
    shade(c, 'b', .95, k=.55); peq(c, L('we need to hear the', 'a gente precisa ouvir as'), 960, 820, t, b + .15, 62, 300, al='c'); pal(c, L('WITNESSES', 'TESTEMUNHAS'), 960, 1010, 200, 1600, t, z, 'c', sh=1.1)
def c31(c, t, d):
    a = ts(31, 1) - .12; b = ts(31, 2)
    if t < a: capa(c, t, 3, L('TWELVE', 'DOZE'), L('MEN', 'HOMENS'), L('Numbers 13', 'Números 13'), 'oxido', '#200A18', ('h_severo', 1700, 1290, 1050)); return
    fundo(c, 'areia', t, 1.12); shade(c, 't', .75, '#3A1206', .5)
    for i in range(12):
        x = 157 + i * 146; q = expo(pr(t, a + .05 + i * .045, .6)); on = pr(t, b + i * .05, .3); pa = arch(x, 900, 118, 560 * max(.25, q)); c.drawPath(pa, P('#2A0F08', .95 * q)); c.save(); c.clipPath(pa, True); on > 0 and c.drawRect(TUDO, P(INK, cl(on), shader=lin((0, 340), (0, 900), ['#F0A43B', '#7A1E0E']))); homem(c, x, 905, 330, '#C98A4A' if on <= 0 else '#1A0805', q, caj=i % 3 == 0); c.restore()
    dz(c, t, 31, 1, 960, 130, 96, 1600, 'c'); pal(c, L('ALL LEADERS', 'TODOS LÍDERES'), 960, 270, 170, 1500, t, b, 'c', foil=True)
def uvas(c, x, y, s, t, p):
    r = np.random.default_rng(6); k = 0; c.drawPath(_folha(x, y, s), P('#5E4A1C', cl(p * 3)))
    for l, n in enumerate((3, 5, 6, 6, 5, 4, 3, 2, 1)):
        for i in range(n):
            q = back(cl(p * 40 - k)); k += 1; X, Y, R_ = x + (i - (n - 1) / 2) * 40 * s + r.normal(0, 3) * s, y + 44 * s + l * 37 * s + r.normal(0, 3) * s, 26 * s * q
            if q > 0: c.drawCircle(X, Y, R_, P(INK, 1, shader=rad((X - 8 * s, Y - 9 * s), 34 * s, ['#F2B08A', '#8E1F2A', '#2A0710'], [0, .4, 1])))
def _folha(x, y, s):
    p = skia.Path(); p.moveTo(x, y + 30 * s); p.cubicTo(x + 60 * s, y - 40 * s, x + 130 * s, y - 20 * s, x + 120 * s, y + 40 * s); p.cubicTo(x + 90 * s, y + 80 * s, x + 30 * s, y + 70 * s, x, y + 30 * s); p.cubicTo(x - 60 * s, y - 30 * s, x - 120 * s, y - 10 * s, x - 116 * s, y + 46 * s); p.cubicTo(x - 80 * s, y + 80 * s, x - 30 * s, y + 70 * s, x, y + 30 * s); p.close(); return p
def c32(c, t, d):
    a, b = ts(32, 1) - .12, ts(32, 2); k = tk(32)
    if t < a: video(c, 'v_andar', t, z=1.35, fx=.85, fy=.45); shade(c, 'l', .8, k=.7); n = conta(1, 40, pr(t, .2, max(1., a - .7))); text(c, str(n), 104, 700, 560, 900, IVORY, tr=-.05, sh=1.1, foil=True, mode='none'); peq(c, L('DAYS ON FOOT', 'DIAS A PÉ'), 124, 830, t, kw(32, 'days', 'dias') - .1, 84, 800, tr=.04); return
    u = t - a; video(c, 'v_nuvem', u + 1, z=1.15); duna(c, 900, '#0F060C', 2.2, 24); q = pr(t, b, .7); y = 905; pes = 1 - .06 * cub(pr(t, kw(32, 'heavy', 'pesado'), .4)); x0 = 960 + 26 * (u - 1)
    if q > 0: homem(c, x0 - 330, y, 470 * expo(q) * pes, passo=t * 4.6, caj=False); homem(c, x0 + 330, y, 470 * expo(q) * pes, passo=t * 4.6 + 1.6, caj=False)
    yv = y - 375 * pes; c.drawLine(x0 - 430, yv, x0 + 430, yv, P('#0F060C', q, 16)); uvas(c, x0 + 6 * math.sin(t * 4.6), yv - (40 if q > 0 else 40), 1.0 + .12 * (1 - q), t, pr(t, a + .2, 1.1)); shade(c, 't', .7, k=.4); 
    dz(c, t, 32, 1, 960, 70, 100, 1700, 'c', ate=b - .1); peq(c, L('two men, one', 'dois homens, uma'), 960, 150, t, b, 66, 300, al='c'); pal(c, L('POLE', 'VARA'), 960, 330, 210, 1000, t, k, 'c')
TRES = (('g_barba', 'AHIMAN', 'AIMÃ'), ('g_herma', 'SHESHAI', 'SESAI'), ('g_rude', 'TALMAI', 'TALMAI'))
def faixa(c, s, x, y, size, t, t0, rot=-6, cor=VERM):
    """tarja cheia que carimba por cima da imagem e continua legível"""
    q = pr(t, t0, .22)
    if q <= 0: return
    w = measure(s, size, 900, .03); z = mix(1.7, 1, expo(q)); c.save(); c.translate(x, y); c.rotate(rot); c.scale(z, z); r = skia.Rect.MakeXYWH(-w / 2 - 34, -size * .78, w + 68, size * 1.5); c.drawRect(r.makeOffset(0, 14), P(INK, .5 * q, 0, 16)); c.drawRect(r, P(cor, cl(q * 2))); text(c, s, 0, size * .34, size, 900, IVORY, 'c', .03, a=cl(q * 2), mode='none'); c.restore()
def calebe_(c, t, a, k):
    """nome atrás do busto; as letras que a cabeça cobre voltam em contorno"""
    s = L('CALEB', 'CALEBE'); q = back(pr(t, k - .07, .45)); z = fit(s, 560, 900, -.045, 1800) * mix(1.5, 1 + .012 * max(0, t - k), cl(q)); q > 0 and text(c, s, 960, 440, z, 900, IVORY, 'c', -.045, a=cl(q * 2), sh=.9, mode='none'); est(c, 'h_busto', 960, 1650, 1340 * (1 + .012 * (t - a)), corte=.93); q > 0 and text(c, s, 960, 440, z, 900, IVORY, 'c', -.045, a=.85 * cl(q * 2), stroke=5, mode='none')
def irmao(c, t, u, j, tt, bg):
    """um irmão por corte: mesma posição, mesmo tamanho na 33 e na 74"""
    n, en, pt = TRES[j]; fundo(c, bg, t, 1.15); q = expo(pr(u, 0, .5)); rays(c, 960, 470, 440, 1400, 72, t, FOIL, .3 * q); est(c, n, 960, 1190 + 120 * (1 - q), 1130 * (1 + .015 * u)); shade(c, 'b', .92, '#1A0405', .5); pal(c, L(en, pt), 960, 1000, 330, 1700, t, tt, 'c', sh=1.2); poeira(c, t, 30)
def c33(c, t, d):
    T_ = [ts(33, j) - .08 for j in range(1, 5)]; m = kw(33, 'three', 'três') - .15
    if t < T_[0]:
        pint(c, 'hebrom', t, 1.12, .035, .5, .35); shade(c, 'l', .85, '#3A1206', .7); t < m and (peq(c, L('and in', 'e, em'), 124, 380, t, OFF[33], 72, 300), pal(c, L('HEBRON', 'HEBROM'), 112, 590, 280, 1100, t, kw(33, 'hebron', 'hebrom'), sai=m - .2)); 
        if t > m: [est(c, TRES[j][0], 1060 + j * 330, 760 + 60 * (1 - expo(pr(t, m + j * .1, .6))), 420, a=pr(t, m + j * .1, .3), escuro=.75) for j in range(3)]; pal(c, L('3 BROTHERS', '3 IRMÃOS'), 112, 480, 200, 790, t, m + .15); peq(c, L('the sons of Anak', 'os filhos de Anaque'), 124, 590, t, kw(33, 'sons', 'filhos') - .1, 66, 500, FOIL, fam='G')
        return
    j = max(i for i in range(4) if t >= T_[i])
    if j < 3: irmao(c, t, t - T_[j], j, T_[j] + .08, ('vermelho', 'oxido', 'brasa')[j]); return
    fundo(c, 'noite', t, 1.12)
    for i in range(3): x = 370 + i * 590; est(c, TRES[i][0], x, 700, 560, escuro=.25); text(c, L(TRES[i][1], TRES[i][2]), x, 810, 74, 900, IVORY, 'c', sh=.8, p=pr(t, T_[3] + i * .06, .4))
    peq(c, L('remember those', 'guarde esses'), 960, 900, t, T_[3] + .1, 52, 300, al='c'); pal(c, L('NAMES', 'NOMES'), 960, 1030, 140, 900, t, tk(33), 'c', foil=True)
REL = ((L('THE LAND IS GOOD', 'A TERRA É BOA'), 1), (L('HERE’S THE FRUIT', 'AQUI ESTÁ O FRUTO'), 2), (L('STRONG PEOPLE, WALLED CITIES', 'POVO FORTE, CIDADES COM MUROS'), 3), (L('THE CHILDREN OF ANAK', 'OS FILHOS DE ANAQUE'), 4))
def relato(c, t, tt, z=1., tremor=0., cor='#2A0F08'):
    for j, (s, _) in enumerate(REL):
        y = 430 + j * 142; r = math.sin(t * 41 + j * 2) * tremor; k = 1 + (z - 1) * (.5 + .5 * j / 3); text(c, s, 330 + r, y, fit(s, 76, 800, -.01, 1240) * k, mix(700, 900, cl((z - 1) * 4)), cor, p=pr(t, tt[j] - .1, .45)); q = pr(t, tt[j] - .1, .3); q > 0 and c.drawCircle(262, y - 26, 15 * back(q) * k, P(VERM))
def folha_relato(c, t, tit, ref, cor=VERM):
    fundo(c, 'papel', t, 1.12); tag(c, tit, 250, 250, t, .1, cor, size=48); peq(c, ref, 1670, 246, t, .3, 36, 700, '#2A0F08', 'r', sh=0, tr=.1); rule(c, 250, 1670, 300, pr(t, .2, .8), '#2A0F08', 4)
def c34(c, t, d):
    a = ts(34, 1) - .15
    if t < a: fundo(c, 'areia', t, 1.12); shade(c, 'l', .6, '#3A1206', .7); [homem(c, 1000 + i * 130, 900, 420, '#2A0F08', caj=i % 2 == 0) for i in range(6)]; peq(c, L('their first report is', 'o primeiro relato é'), 124, 368, t, OFF[34], 74, 300); pal(c, L('FAIR', 'JUSTO'), 112, 640, 320, 860, t, tk(34)); return
    folha_relato(c, t - a, L('REPORT 1', 'RELATO 1'), L('NUMBERS 13:27–28', 'NÚMEROS 13:27–28')); relato(c, t, (ts(34, 1), ts(34, 2), ts(34, 3), kw(34, 'children', 'filhos')))
def c35(c, t, d):
    a = ts(35, 1) - .15; b = ts(35, 2) - .1; k = tk(35)
    if t < a: fundo(c, 'vinho', t, 1.12); est(c, 'h_busto', 1380, 1430, 1330, escuro=.92, corte=.93); shade(c, 'l', .6); dz(c, t, 35, 0, 120, 330, 130, 1000); return
    fundo(c, 'vermelho', t, 1.15); rays(c, 960, 480, 420, 1400, 84, t, FOIL, .35 * expo(pr(t, a, .5))); calebe_(c, t, a, k); shade(c, 'b', .85, '#3A0608', .4)
    if t > b: peq(c, L('“LET US GO UP', '“VAMOS SUBIR'), 960, 930, t, b + .05, 96, 900, al='c', sh=1.1); peq(c, L('AT ONCE”', 'AGORA MESMO”'), 960, 1030, t, kw(35, 'at', 'agora') - .05, 96, 900, FOIL, al='c', sh=1.1)
def c36(c, t, d):
    k = tk(36); f = cub(pr(t, k - .2, max(.8, d - k))); folha_relato(c, t + 2, L('REPORT 1', 'RELATO 1'), L('NUMBERS 13:27–28', 'NÚMEROS 13:27–28')); c.drawRect(TUDO, P('#FF5A2A', .5 * f, blend=skia.BlendMode.kMultiply)); c.save(); z = 1 + .16 * f; c.translate(960, 640); c.scale(z, z); c.translate(-960, -640); relato(c, t, (-9,) * 4, 1 + .32 * f, 5 * f, mix_cor('#2A0F08', '#8E1208', f)); c.restore(); peq(c, L('and right there', 'e, nesse momento'), 960, 1010, t, OFF[36], 60, 400, '#2A0F08', 'c', 'G', sai=k - .3, sh=0)
def c37(c, t, d):
    T_ = [0] + [ts(37, j) - .1 for j in (1, 2, 3)]; j = max(i for i in range(4) if t >= T_[i]); u = t - T_[j]
    if j == 0: pint(c, 'mortos', u, 1.5, .05, .3, .7); shade(c, 'b', .9, '#3A0608', .7); peq(c, L('now the land', 'agora a terra'), 124, 690, t, OFF[37], 72, 300); pal(c, L('EATS ITS PEOPLE', 'DEVORA QUEM MORA NELA'), 112, 930, 260, 1700, t, kw(37, 'eats', 'devora'), sh=1.1); tag(c, L('REPORT 2', 'RELATO 2'), 124, 150, t, .1, size=48); peq(c, L('NUMBERS 13:32–33', 'NÚMEROS 13:32–33'), 1800, 146, t, .2, 36, 700, IVORY, 'r', tr=.1)
    elif j == 1: fundo(c, 'vermelho', t, 1.15); [est(c, ('g_barba', 'g_rude', 'g_zeus', 'g_herma')[i], 220 + i * 494, 1140 + 60 * (1 - expo(pr(u, i * .07, .5))), 760) for i in range(4)]; shade(c, 'b', .7, '#3A0608', .4); pal(c, L('EVERYONE', 'TODO MUNDO'), 960, 290, 330, 1780, t, tk(37), 'c', sh=1); peq(c, L('there is huge', 'lá é enorme'), 960, 1000, t, kw(37, 'huge', 'enorme') - .3, 120, 800, al='c', sh=1.1)
    elif j == 2: fundo(c, 'papel', t, 1.12); s = L('THE CHILDREN OF ANAK', 'OS FILHOS DE ANAQUE'); peq(c, L('it isn’t', 'já não são'), 960, 380, t, T_[2] + .1, 80, 400, '#2A0F08', 'c', 'G', sh=0); z = pal(c, s, 960, 620, 190, 1640, t, kw(37, 'children', 'filhos') - .1, 'c', '#2A0F08', 0); corta(c, 110, 1840, 560, pr(t, kw(37, 'anymore', 'anaque') + .1, .35), w=30)
    else: video(c, 'v_nuvem2', u, z=1.2); c.drawRect(TUDO, P('#FF3A10', .55, blend=skia.BlendMode.kMultiply)); s = L('GIANTS', 'GIGANTES'); k = tk(37, 1); gig(c, 960, 1610 - 30 * u, 1500, t, pr(t, k + .1, .3), esc=.1); shade(c, 'b', .9, '#2A0406', .5); q = back(pr(t, k - .08, .4)); text(c, s, 960, 1010, fit(s, 620, 900, -.05, 1760) * mix(.5, 1 + .03 * max(0, t - k), q), 900, VERM, 'c', -.05, a=cl(q * 2), sh=1.3, mode='none'); peq(c, L('it’s the', 'são os'), 124, 160, t, T_[3] + .1, 80, 300)
def c38(c, t, d):
    fundo(c, 'papel', t, 1.12); k = tk(38); q = pr(t, k - .2, .6); q > 0 and est(c, 'x_gafa', mix(1960, 1500, expo(q)) - 5 * t, 985 + 4 * math.sin(t * 9), 300, escuro=.55, sombra=.35); verso(c, t, 38, 0, len(VOZ[38]['words']), 250, 270, 104, 1440); fonte(c, t, L('NUMBERS 13:33', 'NÚMEROS 13:33'), 'B', 250, 970)
def c39(c, t, d):
    a = ts(39, 1) - .1; k = tk(39); fundo(c, 'vermelho', t, 1.15); peq(c, L('in our', 'aos'), 960, 195, t, OFF[39], 92, 300, al='c'); pal(c, L('OWN', 'NOSSOS'), 960, 690, 620, 1760, t, k, 'c', sh=.9); peq(c, L('sight', 'olhos'), 960, 810, t, kw(39, 'sight', 'olhos'), 92, 300, al='c'); est(c, 'x_gafa', 960, 930, 62, escuro=.8, sombra=0); peq(c, L('that part comes first', 'essa parte vem primeiro'), 960, 1010, t, a + .1, 58, 500, FOIL, 'c', 'G')
def c40(c, t, d):
    a, b = ts(40, 1) - .1, ts(40, 2) - .1; k, z = tk(40), tk(40, 1); fundo(c, 'noite', t, 1.12); e = .35 + .4 * cub(pr(t, a, .5)); est(c, 'g_amon', 1230 + 4 * t, 1940, 1950, escuro=e); shade(c, 'l', .85, k=.7); shade(c, 'b', .95, k=.3)
    c.drawOval(skia.Rect.MakeXYWH(120, 985, 700, 160), P('#050203')); [homem(c, 300 + i * 90, 1008, 74, '#C98A4A' if t < a else mix_cor('#C98A4A', '#1A0905', pr(t, z - .4, .6))) for i in range(4)]
    if t < a: dz(c, t, 40, 0, 120, 130, 104, 900, ate=k - .2); peq(c, L('HOW WOULD', 'COMO ELES'), 118, 440, t, k - .35, 130, 800); pal(c, L('THEY KNOW?', 'SABIAM?'), 112, 650, 230, 1000, t, k, foil=True)
    elif t < b: pal(c, L('SPIES', 'ESPIÕES'), 112, 620, 380, 1100, t, kw(40, 'spies', 'espiões'))
    else: peq(c, L('the whole job was to', 'o trabalho era'), 124, 400, t, b + .05, 66, 300); pal(c, L('NOT BE SEEN', 'NÃO SER VISTO'), 112, 620, 210, 1150, t, kw(40, 'not', 'não') - .05, foil=True)
FOG = np.random.default_rng(12).random((170, 4))
def acamp(c, t, vira=0., a=1., y0=560, y1=1010):
    for q in FOG:
        y = mix(y0, y1, q[1] ** 1.4); s = mix(.35, 1.5, q[1] ** 1.4); x = (q[0] * 2100 - 90) - 260 * vira * (.5 + q[2]) * s; v = .75 + .25 * math.sin(t * (5 + 4 * q[2]) + q[3] * 9); c.drawCircle(x, y, 26 * s, P('#FF8A2A', 1, shader=rad((x, y), 26 * s, [('#FF8A2A', .5 * v * a), ('#FF8A2A', 0)]), blend=skia.BlendMode.kScreen)); c.drawCircle(x, y, 3.6 * s, P('#FFE6A3', v * a)); T = skia.Path(); T.moveTo(x + 12 * s, y + 5 * s); T.lineTo(x + 30 * s, y - 20 * s); T.lineTo(x + 48 * s, y + 5 * s); T.close(); c.drawPath(T, P('#2A130C', a)); vira > .3 and homem(c, x - 16 * s, y + 6 * s, 30 * s, '#000000', a * cl(vira * 2), t * 6 + q[0] * 9, -1, False)
def c41(c, t, d):
    a, b = ts(41, 1) - .1, ts(41, 2) - .1; k = tk(41)
    if t < a: video(c, 'v_fogueira', t, z=1.1); shade(c, 'l', .85, k=.8); dz(c, t, 41, 0, 120, 330, 150, 1100); return
    video(c, 'v_nuvem', t - a, z=1.2, fy=0.); escurece(c, .55, '#0A0620'); duna(c, 545, '#0F0812', 1.1, 26); v = cub(pr(t, b, max(1.6, d - b))); acamp(c, t, v); shade(c, 't', .7, k=.4)
    if t < b: dz(c, t, 41, 1, 120, 80, 120, 1650)
    else: peq(c, L('and made plans to go back to', 'e fez planos de voltar para o'), 124, 150, t, b + .05, 60, 400, fam='G'); pal(c, L('EGYPT', 'EGITO'), 112, 390, 290, 1100, t, k); q = expo(pr(t, k, .8)); rule(c, 124 + 700, 124 + 700 - 700 * q, 450, 1 if q > 0 else 0, VERM, 8); q > 0 and c.drawPath(skia.Path().addPoly([skia.Point(824 - 700 * q - 34, 450), skia.Point(824 - 700 * q + 10, 424), skia.Point(824 - 700 * q + 10, 476)], True), P(VERM))
CENAS2 = [globals()[f'c{i}'] for i in range(15, 42)]
