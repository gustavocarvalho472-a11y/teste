"""B4 · capítulos IV, V e VI (cenas 42 a 67): a palavra, as medidas, o outro lado do muro"""
from cenas2 import *

def c42(c, t, d):
    a, b = ts(42, 1) - .15, ts(42, 2) - .1; k = tk(42); z = tk(42, 1)
    if t < a: capa(c, t, 4, L('ONE', 'UMA'), L('WORD', 'PALAVRA'), L('spoken by ten men', 'na boca de dez homens'), 'pedra' if 0 else 'brasa', '#1A0708', ('h_gasto', 1700, 1290, 1020)); return
    u = t - a; fundo(c, 'pedra', t, 1.12); s = 'נפלים'; q = cub(pr(t, a + .1, .6))
    for dx, dy, cor, al in ((0, 9, '#FFF4DA', .75), (-4, -6, '#2B1408', .9), (0, 0, '#5A2E16', 1)): antigo(c, s, 960 + dx, 430 + dy, 380, 'hebraico', cor, al * q, w=900)
    grava(c, L('NEPHILIM', 'NEFILINS'), 960, 740, 230, 900, cub(pr(t, k - .1, .35)), 'c', .02, luz=pr(t, k, 1.3)); c.drawRect(TUDO, P(INK, 1, shader=rad((960, 500), 1250, [('#1A0803', 0), ('#1A0803', .2), ('#0E0402', .85)], [0, .55, 1])))
    if t > b:
        peq(c, L('in the whole Bible', 'na Bíblia inteira'), 540, 960, t, b + .1, 52, 500, '#2A0F08', 'c', 'G', sh=0); pal(c, L('2 VERSES', '2 VERSÍCULOS'), 1270, 975, 130, 900, t, z - .1, 'c', color=VERM, sh=.3)
def c43(c, t, d):
    a, b = ts(43, 1) - .1, ts(43, 2) - .1; k = tk(43); fundo(c, 'vinho', t, 1.12); y = 520; p = expo(pr(t, .05, 1.2)); c.drawLine(160, y, 160 + 1600 * p, y, P(IVORY, .6, 5)); [c.drawLine(160 + 40 * i, y - 9, 160 + 40 * i, y + 9, P(IVORY, .35 * cl(p * 41 - i), 3)) for i in range(41)]
    f = pr(t, kw(43, 'flood', 'dilúvio') - .2, .6); f > 0 and c.drawRect(skia.Rect.MakeXYWH(760, y - 80 * expo(f), 190, 160 * expo(f)), P('#2D4BD0', .85)); peq(c, L('THE FLOOD', 'O DILÚVIO'), 855, y + 130, t, kw(43, 'flood', 'dilúvio') - .1, 34, 800, '#AFC0FF', 'c', tr=.1)
    for x, tt, s, ref in ((400, OFF[43], L('GENESIS 6', 'GÊNESIS 6'), 'NEPHILIM'), (1460, a + .1, L('NUMBERS 13', 'NÚMEROS 13'), 'NEPHILIM')): q = back(pr(t, tt - .05, .45)); q > 0 and (glow(c, x, y, 260, '#FFB347', .5 * cl(q)), c.drawCircle(x, y, 30 * q, P(GOLD)), text(c, L(ref, 'NEFILINS'), x, y - 90, 76, 900, IVORY, 'c', sh=1, p=pr(t, tt, .45)), text(c, s, x, y + 130, 40, 700, FOIL, 'c', .1, p=pr(t, tt + .15, .45)))
    if t > b: [homem(c, 1100 + i * 80, 960, 190, '#C98A4A', cl(pr(t, b + i * .04, .3)), lado=1 if i < 5 else -1, caj=i % 3 == 0) for i in range(10)]; peq(c, L('in the mouths of ten', 'na boca de dez homens'), 124, 830, t, b + .05, 58, 300); pal(c, L('FRIGHTENED MEN', 'COM MEDO'), 116, 960, 130, 900, t, k, color='#FF6A45')
def c44(c, t, d):
    a, b, e = ts(44, 1) - .1, ts(44, 2) - .1, ts(44, 3) - .1; fundo(c, 'papel', t, 1.12)
    if t < a + .15: pal(c, L('EVERYBODY ELSE', 'TODOS OS OUTROS'), 960, 620, 230, 1600, t, kw(44, 'everybody', 'todos'), 'c', '#2A0F08', 0, sai=a - .1); return
    for j, (tt, q, ref, s, k) in enumerate(((a, L('THE NARRATOR', 'O NARRADOR'), L('NUM 13:22', 'NÚM 13:22'), L('the children of Anak', 'os filhos de Anaque'), tk(44) - .5), (b, L('MOSES', 'MOISÉS'), L('DEUT 9:2', 'DEUT 9:2'), L('the children of the Anakims', 'os filhos dos anaquins'), tk(44, 1) - .6), (e, L('CALEB', 'CALEBE'), L('JOSH 14:12', 'JOS 14:12'), L('the Anakims', 'os anaquins'), e + .5))):
        y = 270 + j * 270; p = expo(pr(t, tt, .5)); c.drawRect(skia.Rect.MakeXYWH(160, y - 100, 1600 * p, 214), P('#FFF9EA', .9)); c.drawRect(skia.Rect.MakeXYWH(160, y - 100, 14, 214 * p), P(VERM)); text(c, q, 220, y - 20, 66, 900, '#2A0F08', p=pr(t, tt + .1, .45)); text(c, ref, 1710, y - 28, 36, 700, '#8E5A20', 'r', .1, p=pr(t, tt + .15, .45)); text(c, s, 220, y + 68, 64, 560, VERM, fam='G', p=pr(t, k, .5))
def c45(c, t, d):
    a, b = ts(45, 1) - .1, ts(45, 2) - .1; k = tk(45); fundo(c, 'papel', t, 1.12); W1 = L(['“moreover we have seen', 'the', 'there.”'], ['“e também vimos ali', 'os', '.”']); q = expo(pr(t, .3, .8)); text(c, W1[0], 260, 330, 104, 560, '#2A0F08', fam='G', p=pr(t, .3, .8)); text(c, L('the sons of the Anakims there.”', 'os filhos dos anaquins”'), 260, 480, 104, 560, '#2A0F08', fam='G', p=pr(t, 1., .8)); fonte(c, t, L('DEUTERONOMY 1:28', 'DEUTERONÔMIO 1:28'), 'B', 260, 960)
    if t > a:
        w = 1120 * expo(pr(t, a, .5)); out = pr(t, k, .5); r = skia.Rect.MakeXYWH(260, 580, w, 200); c.drawRect(r, P(VERM, .10 + .0 * out)); c.drawRect(r, P(VERM, .95, 6)); s = L('NEPHILIM', 'NEFILINS'); c.save(); c.clipRect(skia.Rect.MakeXYWH(200, 540, 1700, 500)); text(c, s, 320, 742 + 420 * cub(out), 180, 900, VERM, a=(1 - out) * pr(t, a + .2, .3), mode='none'); c.restore(); pal(c, L('NOT THERE', 'ELE TIROU'), 320, 742, 170, 1000, t, k + .35, color='#2A0F08', sh=0)
def c46(c, t, d):
    a, b = ts(46, 1) - .1, ts(46, 2) - .1; k, z = tk(46), tk(46, 1)
    if t < a: fundo(c, 'vermelho', t, 1.15); peq(c, L('the best argument', 'o melhor argumento'), 124, 380, t, kw(46, 'best', 'melhor') - .1, 92, 300); pal(c, L('AGAINST ME', 'CONTRA MIM'), 112, 640, 320, 1680, t, k); return
    fundo(c, 'papel', t, 1.12); text(c, '“', 212, 330, 330, 900, VERM, mode='none'); text(c, L('the sons of Anak,', 'os filhos de Anaque,'), 250, 400, 128, 560, '#2A0F08', fam='G', p=pr(t, kw(46, 'sons', 'filhos') - .1, .5)); w = measure(L('which come of the giants”', 'descendentes dos gigantes”'), 128, 640, 0, 'G'); q = cub(pr(t, b, max(.6, z - b + .3))); c.drawRect(skia.Rect.MakeXYWH(236, 486, (w + 28) * q, 150), P(GOLD)); text(c, L('which come of the giants”', 'descendentes dos gigantes”'), 250, 595, 128, 640, '#2A0F08', a=.25 + .75 * pr(t, b, .2), fam='G', mode='none'); fonte(c, t - a, L('NUMBERS 13:33', 'NÚMEROS 13:33'), 'B', 250, 900)
def fio(c, t, p, racha=0., cor=GOLD):
    """o fio dourado de Gênesis 6 a Números 13, por cima da água"""
    q = skia.Path(); q.moveTo(300, 640); q.cubicTo(620, 180, 1300, 180, 1620, 640); v = trim(q, p); tr = 3 * math.sin(t * 38) * racha
    c.save(); c.translate(0, tr); pecas_ = [(v, 0, 0)]
    if racha > 0: m = skia.PathMeasure(q, False); l = m.getLength(); e_, d_ = skia.Path(), skia.Path(); m.getSegment(0, l * (.5 - .022 * racha), e_, True); m.getSegment(l * (.5 + .022 * racha), l, d_, True); pecas_ = [(e_, -10 * racha, 16 * racha), (d_, 12 * racha, 26 * racha)]
    for z, dx, dy in pecas_: c.save(); c.translate(dx, dy); c.drawPath(z, P('#FFB347', .5, 26, 16)); c.drawPath(z, P(cor, 1, 13)); c.drawPath(z, P('#FFF3CB', .8, 4)); c.restore()
    if racha > 0:
        for i, k in enumerate((-2.6, -2.0, -1.4, -.7, .4, 1.3, 2.2)): l = (90 + 60 * (i % 3)) * racha; z = skia.Path(); z.moveTo(960 + 26 * math.cos(k), 300 + 26 * math.sin(k)); z.lineTo(960 + .55 * l * math.cos(k + .16), 300 + .55 * l * math.sin(k + .16)); z.lineTo(960 + l * math.cos(k - .05), 300 + l * math.sin(k - .05)); c.drawPath(z, P('#FF6A45', .95, 5))
    c.restore()
def margens(c, t, a=1.):
    for x, s, tt in ((300, L('GENESIS 6', 'GÊNESIS 6'), 0), (1620, L('NUMBERS 13', 'NÚMEROS 13'), .15)): p = arch(x, 900, 290, 330); c.drawPath(p, P('#2A0F08', a)); c.drawPath(p, P(GOLD, a, 4)); text(c, s, x, 780, 36, 800, IVORY, 'c', .04, a=a); c.drawCircle(x, 640, 20, P(GOLD, a))
def c47(c, t, d):
    a = ts(47, 1) - .1; w = kw(47, 'wrong', 'errado'); k = tk(47); video(c, 'v_nuvem', t, z=1.15); shade(c, 't', .6); agua(c, t, 760, .1); margens(c, t); fio(c, t, cub(pr(t, a, max(1., k - a + .3)))); t < a and dz(c, t, 47, 0, 960, 70, 112, 1600, 'c'); w = kw(47, 'wrong', 'errado') - .85; peq(c, L('the blood crossed', 'o sangue atravessou'), 960, 130, t, a + .1, 70, 300, al='c', sai=w - .1)
    pal(c, L('I AM WRONG', 'EU ESTOU ERRADO'), 960, 590, 220, 880, t, w + .25, 'c', VERM, 1.4)
HEB = 'ושם ראינו את־הנפילים בני ענק מן־הנפלים'
def c48(c, t, d):
    a, b, e = ts(48, 1) - .1, ts(48, 2) - .1, ts(48, 3) - .05; k = tk(48)
    if t < a: fundo(c, 'oxido', t, 1.12); shade(c, 'l', .7); dz(c, t, 48, 0, 120, 170, 104, 1300, ate=k - .2); pal(c, L('GREEK', 'GREGO'), 112, 860, 460, 1500, t, k, foil=True); antigo(c, 'ἀκρίδες', 1500, 400 + 6 * math.sin(t), 190, cor='#F5B53C', a=.55 * pr(t, k + .2, .5)); return
    fundo(c, 'papel', t, 1.12); some = cub(pr(t, e, .6))
    for j, (x, s) in enumerate(((520, L('HEBREW', 'HEBRAICO')), (1400, L('GREEK', 'GREGO')))):
        q = expo(pr(t, a + j * .15, .5)); c.save(); c.translate(0, 90 * (1 - q)); c.drawRect(skia.Rect.MakeXYWH(x - 380, 120, 760, 720), P(INK, .35 * q, 0, 26)); c.drawRect(skia.Rect.MakeXYWH(x - 380, 110, 760, 720), P('#FFF9EA', q)); text(c, s, x, 200, 48, 900, VERM, 'c', .14, a=q)
        T_ = ((L('…we saw the giants,', '…vimos os gigantes,'), 0), (L('the sons of Anak, which', 'os filhos de Anaque,'), 1), (L('come of the giants:', 'descendentes dos gigantes:'), 1), (L('and we were in our own', 'e éramos aos nossos'), 0), (L('sight as grasshoppers', 'olhos como gafanhotos'), 0)); on = pr(t, b, .3)
        for m, (l, h) in enumerate(T_):
            y = 320 + m * 100
            if h and j == 1: c.drawRect(skia.Rect.MakeXYWH(x - 330, y - 62, 660, 84), P('#1A0708', some)); 
            if h and on > 0: c.drawRect(skia.Rect.MakeXYWH(x - 330, y - 62, 660, 84), P(GOLD, on * (1 if j == 0 else 1 - some)))
            text(c, l, x - 310, y, 56, 560, '#2A0F08', a=(q if not (h and j == 1) else q * (1 - some)), fam='G', mode='none')
        c.restore()
    fonte(c, t - a, L('NUMBERS 13:33', 'NÚMEROS 13:33'), 'B', 150, 1000) if t < e else None; pal(c, L('NOT THERE', 'NÃO ESTÁ LÁ'), 960, L(1010, 1030), L(190, 160), 1500, t, tk(48, 1), 'c', VERM, .25)
def c49(c, t, d):
    k = tk(49); q = cub(pr(t, ts(49, 1) - .2, max(.5, k - ts(49, 1) + .1))); fundo(c, 'noite', t, 1.12); glow(c, 960, 500, 700, '#FF7A30', .4 * pr(t, k, .3)); dx = mix(190, 0, q); m1 = antigo(c, 'γίγαντας', 950 - dx, 560, 230, cor=IVORY, a=pr(t, .1, .4), al='r', sh=1); antigo(c, 'ἀκρίδες', 990 + dx, 560, 230, a=pr(t, ts(49, 1) - .2, .4), al='l', sh=1, brilho=True); c.drawLine(970, 330, 970, 650, P(VERM, pr(t, k, .2), 6))
    peq(c, L('giants', 'gigantes'), 560 - dx * .6, 740, t, kw(49, 'giants', 'gigantes') - .1, 82, 300, al='c'); pal(c, L('GRASSHOPPERS', 'GAFANHOTOS'), 1370 + dx * .3, 750, 110, 800, t, k, 'c', foil=True); est(c, 'x_gafa', 1370, 960, 130, a=pr(t, k + .1, .4), sombra=.3)
def c50(c, t, d):
    a, b, e = ts(50, 1) - .1, ts(50, 2) - .1, ts(50, 3) - .1; k = tk(50, 1)
    if t < a: fundo(c, 'papel', t, 1.12); peq(c, L('maybe a tired eye', 'talvez um olho cansado'), 130, 190, t, OFF[50], 76, 400, '#2A0F08', fam='G', sh=0); barras(c, 130, 330, 1660, 4, 150, '#2A0F08', 9, 40, .18); g = L('GIANTS', 'GIGANTES'); j_ = kw(50, 'jumped', 'pulado'); 
    if t < a:
        for x, y in ((330, 385), (1180, 685)): text(c, g, x, y, 104, 900, VERM, 'l', mode='none', a=pr(t, .5, .4))
        p = skia.Path(); p.moveTo(600, 290); p.cubicTo(860, 150, 1500, 260, 1450, 580); c.drawPath(trim(p, expo(pr(t, j_, .9))), P(VERM, 1, 9)); return
    if t < b: fundo(c, 'papel', t, 1.12); barras(c, 130, 200, 1100, 7, 110, '#2A0F08', 9, 40, .18); c.save(); c.translate(1420, 520); c.rotate(-4); c.drawRect(skia.Rect.MakeXYWH(-330, -230, 660, 460), P(INK, .4, 0, 24)); c.drawRect(skia.Rect.MakeXYWH(-330, -240, 660, 460), P(GOLD, pr(t, a, .2))); text(c, L('maybe a note,', 'talvez uma nota,'), -270, -90, 80, 560, '#2A0F08', fam='G', p=pr(t, a + .1, .5)); c.restore(); c.save(); c.translate(1420, 520); c.rotate(-4); pal(c, L('TO EXPLAIN', 'PARA EXPLICAR'), 0, 90, 130, 560, t, tk(50) - .1, 'c', '#2A0F08', 0); c.restore(); return
    if t < e: fundo(c, 'vinho', t, 1.12); est(c, 'h_severo', 1480, 1330, 1130, escuro=.15); shade(c, 'l', .8, k=.7); dz(c, t, 50, 2, 120, 230, 118, 1000); return
    video(c, 'v_nuvem', t, z=1.15); shade(c, 't', .5); agua(c, t, 760, .1); margens(c, t); fio(c, t, 1, expo(pr(t, k + .15, .5))); peq(c, L('but the bridge has a', 'mas a ponte tem uma'), 960, 470, t, e + .1, 60, 500, al='c', sh=1.2); pal(c, L('CRACK', 'RACHADURA'), 960, 670, 210, 900, t, kw(50, 'crack', 'rachadura') - .05, 'c', VERM, 1.3)
def c51(c, t, d):
    a = ts(51, 1) - .1
    if t < a: capa(c, t, 5, L('MADE UP?', 'INVENÇÃO?'), L('THE BED', 'A CAMA'), L('Deuteronomy 3:11', 'Deuteronômio 3:11'), 'oxido', '#200A18', ('g_zeus', 1690, 1230, 940)); return
    fundo(c, 'vermelho', t, 1.15); pal(c, L('NO.', 'NÃO.'), 960, 800, 760, 1700, t, tk(51, 1), 'c', sh=1)
def cama(c, x, y, w, h, p):
    if p <= 0: return
    q = expo(p); f = lambda *k: c.drawRect(skia.Rect.MakeXYWH(*k), P(INK, 1, shader=lin((x, y), (x + w, y + h), ['#8E8A90', '#3A3440', '#6E6872']))); c.save(); c.clipRect(skia.Rect.MakeXYWH(x - 40, y - 60, (w + 80) * q, h + 120)); c.drawRect(skia.Rect.MakeXYWH(x, y + 14, w, h), P(INK, .55, 0, 24)); c.drawRect(skia.Rect.MakeXYWH(x, y, w, h), P('#1C1216')); [f(x + 12 + i * (w - 24) / 14, y + 10, 9, h - 20) for i in range(15)]; [f(x + 6, y + 8 + i * (h - 24) / 4, w - 12, 8) for i in range(5)]; f(x - 14, y - 40, 30, h + 80); f(x + w - 16, y - 24, 30, h + 48); f(x, y - 6, w, 14); f(x, y + h - 8, w, 14); c.restore()
def cota(c, x0, y0, x1, y1, s, p, cor=GOLD):
    q = expo(p)
    if q <= 0: return
    c.drawLine(x0, y0, mix(x0, x1, q), mix(y0, y1, q), P(cor, 1, 5)); v = x0 == x1; [c.drawLine(X - (18 if v else 0), Y - (0 if v else 18), X + (18 if v else 0), Y + (0 if v else 18), P(cor, 1, 5)) for X, Y in ((x0, y0), (x1, y1))]
def deitado(c, x, y, s, cor='#C98A4A'): c.save(); c.translate(x, y); c.rotate(90); homem(c, 0, 0, s, cor, caj=False); c.restore()
def c52(c, t, d):
    a, b = ts(52, 1) - .1, ts(52, 2) - .1; k, z = tk(52), tk(52, 1)
    if t < a: fundo(c, 'areia', t, 1.12); shade(c, 'l', .5, '#3A1206', .7); [c.drawLine(1500, 120 + i * 42, 1500 + (90 if i % 5 == 0 else 48), 120 + i * 42, P('#2A0F08', cl(pr(t, .05, 1) * 22 - i), 6)) for i in range(21)]; est(c, 'g_herma', 1240, 1010, 860); peq(c, L('the Bible keeps', 'a Bíblia vive'), 124, 420, t, OFF[52] + .2, 74, 300); pal(c, L('MEASURING', 'MEDINDO'), 112, 640, 230, 800, t, k); return
    fundo(c, 'noite', t, 1.12); X0, Y0, w, h = 270, 380, 1380, 610 * .62; cama(c, X0, Y0, w, h, pr(t, a, .8)); m = pr(t, kw(52, 'bed', 'cama') + .3, .5); m > 0 and deitado(c, X0 + 40, Y0 + h * .5, 1380 * 5.5 / 13.5 * expo(m)); cota(c, X0, Y0 - 90, X0 + w, Y0 - 90, '', pr(t, z - .3, .7)); s = L('13 FT 6 IN', '4 METROS'); pal(c, s, 960, 255, 190, 1200, t, z, 'c', foil=True); peq(c, L('OG’S IRON BED', 'A CAMA DE FERRO DE OGUE'), 270, 860, t, a + .2, 46, 800, tr=.06); peq(c, L('average man', 'homem comum'), X0 + 60, Y0 + h * .5 + 130, t, kw(52, 'bed', 'cama') + .5, 36, 600, IVORY, fam='G')
    if t > b: tag(c, L('“IS IT NOT IN RABBATH?”', '“NÃO ESTÁ EM RABÁ?”'), 270, 960, t, b + .1, size=44)
    fonte(c, t - a, L('DEUTERONOMY 3:11', 'DEUTERONÔMIO 3:11'), 'B', 1130, 960, IVORY)
def c53(c, t, d):
    a, b = ts(53, 1) - .1, ts(53, 2) - .1; fundo(c, 'areia', t, 1.12); shade(c, 'b', .5, '#3A1206', .4); y0, ft = 930, 82; g = 930 - 9.75 * ft
    for i in range(11): y = y0 - i * ft; q = cl(pr(t, 0, .8) * 12 - i); c.drawLine(140, y, 140 + 1640 * q, y, P('#2A0F08', .16, 2)); text(c, L(f'{i} ft', f'{i * .305:.1f} m'.replace('.', ',')) if i else '', 120, y + 10, 26, 700, '#2A0F08', 'r', a=.7 * q)
    def pessoa(x, alt, tt, n, s, sub, cor):
        q = expo(pr(t, tt, .7)); 
        if q <= 0: return
        h = alt * ft; est(c, n, x, y0 - h * .72, h * .30, a=cl(q * 2)) if 0 else None; homem(c, x, y0, h * q, cor, caj=False); text(c, s, x + 24 + h * .17, y0 - h + 60, 92, 900, '#2A0F08', sh=0, p=pr(t, tt + .15, .4), a=1); text(c, sub, x + 26 + h * .17, y0 - h + 112, 36, 560, '#2A0F08', fam='G', p=pr(t, tt + .25, .4))
    pessoa(420, 9.75, OFF[53] + .15, '', L('9′9″', '2,97 m'), L('Hebrew text', 'texto hebraico'), '#8E1F12'); pessoa(1010, 6.75, a + .2, '', L('6′9″', '2,06 m'), L('Dead Sea Scrolls, Greek', 'Mar Morto e grego'), '#C2481C'); t > b and pessoa(1500, 5.5, kw(53, 'most', 'quase') - .1, '', L('5′5″', '1,65 m'), L('most men', 'quase todo mundo'), '#2A0F08')
    text(c, L('GOLIATH', 'GOLIAS'), 1780, 150, 110, 900, '#2A0F08', 'r', p=pr(t, .05, .5)); z = tk(53, 1); t > z - .1 and faixa(c, L('STILL A GIANT', 'AINDA É GIGANTE'), 1040, 790, L(80, 72), t, z, -5)
FOLHA = np.random.default_rng(44).random((46, 5))
def mato(c, t, ab=0., cor=('#0B1206', '#1A2408', '#2E2A0A')):
    for i, q in enumerate(FOLHA):
        x, l = q[0] * 2100 - 90, 380 + 420 * q[1]; an = -90 + (q[2] - .5) * 70 + 4 * math.sin(t * (1 + q[3]) + i); dx = (x - 1000) * .35 * ab; p = skia.Path(); p.moveTo(0, 0); p.quadTo(l * .5, -l * .13, l, 0); p.quadTo(l * .5, l * .13, 0, 0); c.save(); c.translate(x + dx, 1130 + 120 * ab); c.rotate(an); c.drawPath(p, P(cor[i % 3], 1)); c.drawLine(10, 0, l - 20, 0, P('#5E5A1C', .35, 3)); c.restore()
def c54(c, t, d):
    w = kw(54, 'warns', 'avisa') - .2; a, b = ts(54, 1) - .1, ts(54, 2) - .1; k = tk(54)
    if t < w: fundo(c, 'papel', t, 1.12); papel(c, 'papiro', 1400, 560, 640, 940, 4 - .4 * t, pr(t, .05, .5), 6, 1.05, .5, .3); s2 = kw(54, 'days', 'tempo') - .3; peq(c, L('an Egyptian', 'um escriba'), 124, 330, t, OFF[54] + .2, 78, 400, '#2A0F08', fam='G', sh=0); pal(c, L('SCRIBE', 'EGÍPCIO'), 112, 540, 260, 860, t, kw(54, 'scribe', 'egípcio'), color='#2A0F08', sh=0); peq(c, L('time of the Ramesses kings', 'tempo dos faraós Ramsés'), 124, 660, t, s2, 58, 500, VERM, sh=0); fonte(c, t, L('PAPYRUS ANASTASI I', 'PAPIRO ANASTASI I'), 'H', 124, 930); return
    video(c, 'v_nuvem2', t, z=1.2); escurece(c, .45); q = cub(pr(t, w, 1.2)); ab = expo(pr(t, a, 1.)); est(c, 'g_rude', 1330, 1250 - 60 * ab, 1040, escuro=.72 - .5 * expo(pr(t, k, .4))); 
    for ex in (1194, 1420): olho(c, ex + 22, 705 - 60 * ab, 15, t, q * .95, .5)
    mato(c, t, .25 + .9 * ab); shade(c, 'l', .8, k=.6)
    if t < a: dz_s = None; peq(c, L('fighters', 'guerreiros'), 124, 360, t, kw(54, 'fighters', 'guerreiros') - .05, 82, 300); pal(c, L('IN THE BUSHES', 'NO MATO'), 112, 540, 200, 980, t, kw(54, 'hiding', 'escondidos'))
    elif t < b: pal(c, L('4–5 CUBITS', '4–5 CÔVADOS'), 112, 420, 220, 980, t, kw(54, 'four', 'quatro'), foil=True); peq(c, L('about 7 to 8½ feet', 'de 2,1 a 2,6 metros'), 124, 520, t, kw(54, 'cubits', 'côvados'), 66, 500, fam='G')
    else: pal(c, L('FIERCE', 'CARA'), 112, 460, 300, 900, t, k); pal(c, L('OF FACE', 'FEROZ'), 112, 700, 260, 900, t, kw(54, 'face', 'feroz'), color=VERM)
def c55(c, t, d):
    a, b = ts(55, 1) - .1, ts(55, 2) - .1; k = tk(55)
    if t < a: fundo(c, 'papel', t, 1.12); papel(c, 'papiro', 1430, 560, 600, 900, 6, 1, 6, 1.05, .5, .3); dz(c, t, 55, 0, 120, 330, 130, 960, color='#2A0A08', key=VERM, sh=0); return
    fundo(c, 'brasa', t, 1.12); est(c, 'cativo', 1290, 1050, 960 * (1 + .01 * (t - a)), escuro=.05); est(c, 'cativo2', 1640, 1050, 720 * (1 + .01 * (t - a)), escuro=.05); shade(c, 'l', .75, k=.6); peq(c, L('captives from that land,', 'cativos daquela terra,'), 1760, 80, t, a + .3, 32, 500, al='r', fam='G'); peq(c, L('carved in Egypt', 'esculpidos no Egito'), 1760, 120, t, a + .4, 32, 500, al='r', fam='G')
    if t < b: dz(c, t, 55, 1, 120, 250, L(118, 100), 960)
    else: peq(c, L('not only in Israel’s', 'não só na'), 124, 430, t, b + .05, 72, 300); pal(c, L('HEAD', 'CABEÇA'), 112, 700, 330, 880, t, k); peq(c, L('', 'de Israel'), 124, 800, t, k + .4, 72, 300)
def c56(c, t, d):
    a = ts(56, 1) - .1; k = tk(56)
    if t < a: fundo(c, 'noite', t, 1.12); est(c, 'h_profeta', 1450, 1290, 1090, escuro=.35); shade(c, 'l', .7); dz(c, t, 56, 0, 120, 310, 128, 960); poeira(c, t, 80); return
    q = expo(pr(t, a, .7)); fundo(c, 'papel', t, 1.12); poeira(c, t, 90, '#8E5A20', .6); pal(c, L('DEUTERONOMY', 'DEUTERONÔMIO'), 960, 500, 230, 1680, t, a + .1, 'c', '#2A0F08', 0); num(c, 2, 960, 930, 440, t, kw(56, 'two', 'dois'), cor=VERM, foil=False, sh=0)
def terra(c, cx, cy, w, h, seed):
    p = torn(w, h, seed, 10); return p, cx - w / 2, cy - h / 2
def c57(c, t, d):
    T_ = [OFF[57], ts(57, 1) - .1, ts(57, 2) - .1, ts(57, 3) - .1]; k, z = tk(57), tk(57, 1); fundo(c, 'papel', t, 1.12); c.save(); s = 1.02 + .006 * t; c.translate(960, 540); c.scale(s, s); c.translate(-960, -540)
    rio = skia.Path(); rio.moveTo(740, -20); rio.cubicTo(700, 120, 790, 200, 740, 330); c.drawPath(rio, P('#2D4BD0', .8, 20)); m = torn(175, 560, 14, 9); c.save(); c.translate(655, 330); c.drawPath(m, P('#2D4BD0', .9)); c.restore(); rio2 = skia.Path(); rio2.moveTo(810, 560); rio2.cubicTo(1000, 520, 1200, 580, 1480, 540); c.drawPath(rio2, P('#2D4BD0', .5, 10))
    for j, (cy, h, sd, n1, n2, g, tg, tn) in enumerate(((800, 420, 31, L('MOAB', 'MOABE'), L('MOABITES', 'MOABITAS'), L('EMIMS', 'EMINS'), T_[0], k if LANG == 'en' else T_[1]), (285, 420, 32, L('AMMON', 'AMOM'), L('AMMONITES', 'AMONITAS'), L('ZAMZUMMIMS', 'ZANZUMINS'), T_[2], z))):
        p, x, y = terra(c, 1260, cy, 800, h, sd); on = pr(t, tg, .5); v = cub(pr(t, tn - .1, .5)); c.save(); c.translate(x, y); c.drawPath(p, P('#D9C39A', .9)); c.save(); c.clipPath(p, True); on > 0 and c.drawRect(skia.Rect.MakeLTRB(-60, -60, 900, 520), P(mix_cor('#8E1F12', '#B8701C', v), expo(on))); on > 0 and est(c, ('g_rude', 'g_herma')[j], 650, 500 + 420 * v, 440, a=cl(on) * (1 - v * .6), sombra=.4); c.restore(); c.drawPath(p, P('#2A0F08', .8, 6)); c.restore()
        text(c, n1, x + 60, y + 120, 96, 900, IVORY if on > .3 else '#2A0F08', a=1, p=pr(t, .05 + j * .15, .4), sh=.4 * cl(on)); v < 1 and text(c, L('GIANTS: ', 'GIGANTES: ') + g, x + 62, y + 180, 32, 800, FOIL, p=pr(t, tg + .3, .4), a=1 - v, tr=.04); text(c, n2, x + 60, y + 330, fit(n2, 110, 900, -.02, 480), 900, IVORY, p=pr(t, tn, .4), sh=.6)
    c.restore(); shade(c, 'l', .0); peq(c, L('DEAD', 'MAR'), 742, 610, t, .3, 30, 800, IVORY, 'c', tr=.1); peq(c, L('SEA', 'MORTO'), 742, 650, t, .4, 30, 800, IVORY, 'c', tr=.1); fonte(c, t, L('DEUTERONOMY 2:10–21', 'DEUTERONÔMIO 2:10–21'), 'B', 70, 1000); t > T_[3] and tag(c, L('GOD CLEARED THEM OUT', 'DEUS TIROU TODOS'), 70, 200, t, T_[3] + .1, size=30)
def c58(c, t, d):
    a = ts(58, 1) - .1; k = tk(58)
    if t < a: video(c, 'v_nuvem', t, z=1.2, fy=0.); escurece(c, .5, '#0A0620'); duna(c, 545, '#0F0812', 1.1, 26); acamp(c, t); shade(c, 't', .7, k=.4); dz(c, t, 58, 0, 120, 90, 128, 1600); return
    fundo(c, 'areia', t, 1.12); shade(c, 'b', .4, '#3A1206', .5)
    for j, (x, s) in enumerate(((1050, L('MOAB', 'MOABE')), (1560, L('AMMON', 'AMOM')))): q = expo(pr(t, a + .1 + j * .15, .6)); pa = arch(x, 900, 400, 620 * max(.3, q)); c.drawPath(pa, P('#B8701C', q)); c.drawPath(pa, P('#2A0F08', q, 5)); est(c, ('g_rude', 'g_herma')[j], x, 900, 330, a=q * .28, sombra=0); [homem(c, x - 90 + i * 90, 900, 250, '#2A0F08', q, caj=i == 0) for i in range(3)]; carimbo(c, L('DONE', 'JÁ FOI'), x, 520, 90, t, k + .15 + j * .25, -8, IVORY); text(c, s, x, 980, 54, 900, IVORY, 'c', .06, a=q)
    peq(c, L('the', 'os'), 124, 360, t, a + .1, 80, 400, '#2A0F08', sh=0); pal(c, L('NEIGHBORS', 'VIZINHOS'), 112, 520, 150, 680, t, k, color='#2A0F08', sh=0); peq(c, L('had been through it', 'já tinham passado por isso'), 124, 610, t, kw(58, 'lived', 'passado') - .4, L(62, 50), 600, '#2A0F08', fam='G', sh=0)
def c59(c, t, d):
    a = ts(59, 1) - .12; k = tk(59)
    if t < a: capa(c, t, 6, L('THE OTHER', 'DO OUTRO'), L('SIDE', 'LADO'), L('of the wall', 'do muro'), 'brasa', '#1A0708', ('m_retrato', 1690, 1270, 980)); return
    fundo(c, 'noite', t, 1.12); w = kw(59, 'never', 'nunca')
    for j in range(4): off = cub(pr(t, w + .15 + j * .28, .25)); teoria(c, j + 1, 330 + j * 420, 430, 1.4, t, 1, 1 - .88 * off); num(c, j + 1, 330 + j * 420, 760, 190, t, -9, a=1 - .85 * off); corta(c, 330 + j * 420 - 150, 330 + j * 420 + 150, 440, off, w=20)
    pal(c, L('NEVER “HOW”', 'NUNCA FOI “COMO”'), 960, 980, 170, 1500, t, kw(59, 'how', 'como') - .05, 'c', sh=1)
def c60(c, t, d):
    a = tk(60) - .15; k = tk(60); video(c, 'v_nuvem', t, z=1.15); q = cub(pr(t, .2, max(1.8, d - .6))); gig(c, 1330, 2360 - 640 * q, 1330, t, pr(t, k + .2, .4)); agua(c, t, 900, .15); yb = lambda x: 830 + 170 * (max(0, x) / 960) ** 2.2; dn = skia.Path(); dn.moveTo(-10, H + 10); [dn.lineTo(x, yb(x)) for x in range(-10, 1111, 20)]; dn.lineTo(1160, H + 10); dn.close(); c.drawPath(dn, P('#0B0408'))
    for i in range(10): x = 90 + i * 74 - 34 * q; y = yb(x) + 5; c.save(); c.translate(x, y); c.rotate(-12 - 4 * math.sin(t * 3 + i)); homem(c, 0, 0, 170, '#08040A', passo=t * 3 + i, lado=-1, caj=False); c.restore()
    ro = skia.Path(); ro.moveTo(50, 745); ro.quadTo(560, 790 + 8 * math.sin(t * 6), 1050, 850); c.drawPath(ro, P('#08040A', 1, 9)); shade(c, 't', .75, k=.5); shade(c, 'l', .5, k=.5)
    if t < a: dz(c, t, 60, 0, 120, 130, 130, 1200, ate=a - .1)
    else: pal(c, L('BROUGHT', 'TROUXERAM'), 112, 330, 290, 1050, t, k, sh=1.1); pal(c, L('THEM BACK', 'DE VOLTA'), 112, 560, 240, 900, t, kw(60, 'them', 'volta') - .05, foil=True, sh=1.1)
def c61(c, t, d):
    a, b = ts(61, 3) - .12, ts(61, 4) - .1; k, z = tk(61), tk(61, 1)
    if t < a:
        folha_ = fundo(c, 'papel', t, 1.12); tag(c, L('FACTS', 'FATOS'), 250, 270, t, OFF[61], '#2A0F08', size=60)
        for j, (s, tt) in enumerate(((L('TALL MEN', 'HOMENS ALTOS'), ts(61, 1)), (L('HIGH WALLS', 'MUROS ALTOS'), ts(61, 2)))): pal(c, s, 240, 540 + j * 260, 210, 1440, t, tt, color='#2A0F08', sh=0)
        return
    u = t - a; fundo(c, 'indigo', t, 1.12); video(c, 'v_mar', t, z=1.2, a=.8); s = L('NEPHILIM', 'NEFILINS'); q = cub(pr(t, a + .3, max(1.2, kw(61, 'knew', 'conheciam') - a))); gig(c, 960, 2050 - 260 * q, 1400, t, pr(t, z - .1, .5) * .9, esc=.62); y = mix(1300, 560, q); pal(c, s, 960, y, 340, 1800, t, a + .2, 'c', IVORY, 1.1); agua(c, t, 760, .2, a=.92); shade(c, 't', .6, k=.35)
    if t < b: peq(c, L('the worst word they knew', 'a pior palavra que conheciam'), 960, 170, t, a + .15, 66, 400, al='c', fam='G')
    else: peq(c, L('the monsters God had already', 'os monstros que Deus já tinha'), 960, 170, t, b + .05, 60, 400, al='c', fam='G'); pal(c, L('DROWNED', 'AFOGADO'), 960, 985, 210, 1500, t, z, 'c', foil=True, sh=1.2)
PEG = np.random.default_rng(23).random((240, 4))
def c62(c, t, d):
    a, b = ts(62, 1) - .1, ts(62, 2) - .1; k, z = tk(62), tk(62, 1)
    if t < a: fundo(c, 'vermelho', t, 1.15); peq(c, L('and it', 'e'), 960, 330, t, OFF[62], 100, 300, al='c'); pal(c, L('WORKED', 'FUNCIONOU'), 960, 700, 480, 1740, t, k, 'c'); return
    if t < b:
        fundo(c, 'areia', t, 1.12); shade(c, 't', .6, '#3A1206', .5); f = pr(t, kw(62, 'and', 'e', 0) - .1, max(1.2, b - kw(62, 'and', 'e', 0)))
        for i, q in enumerate(PEG): x = 80 + q[0] * 1760 - 60 * (t - a) * (1 - f); y = 430 + 570 * q[1]; v = 1 - cub(cl(f * 2.4 - q[2] * 1.4)); homem(c, x, y, 40 + 80 * q[1], '#2A0F08', v, t * 6 + q[3] * 9, -1, i % 5 == 0) if v > .02 else None; v < .98 and c.drawOval(skia.Rect.MakeXYWH(x - 26, y - 9, 52, 18), P('#7A4A1C', .55 * (1 - v)))
        dz(c, t, 62, 1, 120, 60, 112, 1700); return
    fundo(c, 'noite', t, 1.12); est(c, 'g_amon', 1430, 1560, 1450, escuro=.8); shade(c, 'l', .7); peq(c, L('giants touched', 'os gigantes encostaram em'), 124, 380, t, b + .4, L(80, 62), 300); num(c, 0, 420, 850, 620, t, z, foil=True); peq(c, L('of them', 'deles'), 700, 850, t, z + .2, 80, 300)
def muro(c, t, x, w=110, luz=1.):
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x - w / 2, 0, x + w / 2, H)); cover(c, img('f_pedra'), (x - w / 2 - 40, 0, x + w / 2 + 40, H)); 
    for j in range(16): y = j * 72; c.drawLine(x - w / 2, y, x + w / 2, y, P('#2B1408', .7, 5)); xx = x + (-.18 if j % 2 else .2) * w; c.drawLine(xx, y, xx, y + 72, P('#2B1408', .6, 5))
    c.drawRect(skia.Rect.MakeLTRB(x - w / 2, 0, x + w / 2, H), P(INK, 1, shader=lin((x - w / 2, 0), (x + w / 2, 0), [(INK, .75), (INK, .1), (INK, .6)]))); c.restore()
def c63(c, t, d):
    a, b, e = ts(63, 1) - .1, ts(63, 2) - .1, ts(63, 3) - .1; k, z = tk(63), tk(63, 1)
    if t < a: fundo(c, 'vinho', t, 1.12); dz(c, t, 63, 0, 960, 380, 150, 1500, 'c'); poeira(c, t, 60); return
    if t < b:
        r_ = kw(63, 'house', 'casa') - .25
        if t < r_: pint(c, 'jerico', t - a, 1.12, .03, .5, .45); shade(c, 'b', .9, k=.55); peq(c, L('two new spies hide in', 'dois novos espias se escondem em'), 124, 800, t, kw(63, 'two', 'dois') - .1, 62, 300); pal(c, L('JERICHO', 'JERICÓ'), 112, 985, 230, 1300, t, kw(63, 'jericho', 'jericó'))
        else: cover(c, img('f_pedra'), (0, 0, W, H), 1.15); [c.drawLine(0, j * 135, W, j * 135, P('#2B1408', .55, 7)) for j in range(9)]; [c.drawLine((i * 320 + (160 if j % 2 else 0)), j * 135, (i * 320 + (160 if j % 2 else 0)), j * 135 + 135, P('#2B1408', .5, 7)) for i in range(7) for j in range(8)]; escurece(c, .62, '#0E0402'); u = t - r_; pa = arch(1390, 960, 620, 860); glow(c, 1390, 560, 900, '#FF9A3C', .5); c.save(); c.clipPath(pa, True); fundo(c, 'brasa', t, 1.15); est(c, 'm_retrato', 1390, 1130 + 60 * (1 - expo(pr(u, 0, .7))), 930); c.restore(); c.drawPath(pa, P('#2B1408', 1, 26)); c.drawPath(pa, P(GOLD, .8, 4)); peq(c, L('a woman named', 'uma mulher chamada'), 124, 420, t, r_ + .2, 66, 300); pal(c, L('RAHAB', 'RAABE'), 112, 660, 320, 860, t, k, foil=True, sh=1.1)
        return
    f = expo(pr(t, e, .9)); video(c, 'v_nuvem', t, z=1.2); shade(c, 'l', .75, k=.6); duna(c, 930, '#0B0408', 1.4, 24); [homem(c, 150 + i * 105, yduna(150 + i * 105, 930, 1.4, 24) + 5, 170, caj=i % 2 == 0) for i in range(5)]; x = mix(2000, 960, f)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(x, 0, W, H)); fundo(c, 'brasa', t, 1.15); est(c, 'm_retrato', 1530, 1200, 1000); c.restore(); muro(c, t, x, 130); t < e and dz(c, t, 63, 2, 120, 120, 120, 1300); peq(c, L('from the', 'do'), 124, 170, t, e + .05, 74, 300); pal(c, L('OTHER SIDE', 'OUTRO LADO'), 112, 340, 190, 760, t, z, sh=1.1)
def c64(c, t, d):
    fundo(c, 'papel', t, 1.12); est(c, 'm_retrato', 1660, 1220, 860, escuro=.0, a=.95); verso(c, t, 64, 0, len(VOZ[64]['words']), 230, 260, 98, 1130); fonte(c, t, L('JOSHUA 2:11', 'JOSUÉ 2:11'), 'B', 230, 980)
def c65(c, t, d):
    a, b = ts(65, 1) - .1, ts(65, 2) - .1; k, z = tk(65), tk(65, 1)
    if t < a: fundo(c, 'noite', t, 1.12); dz(c, t, 65, 0, 960, 420, 190, 1500, 'c'); return
    if t < b: pint(c, 'marvermelho', t - a, 1.15, .04, .5, .62, .0, .02); shade(c, 'l', .92, k=.75); peq(c, L('they had heard about the', 'eles tinham ouvido falar do'), 124, 420, t, kw(65, 'heard', 'ouvido') - .1, L(66, 60), 600, sh=1.3); pal(c, L('RED SEA', 'MAR VERMELHO'), 112, 690, 330, 1300, t, k, sh=1.2); return
    fundo(c, 'vinho', t, 1.12); X = (380, 960, 1540); y = 560; c.drawLine(X[0], y, X[2], y, P(IVORY, .4, 5)); v = cub(pr(t, kw(65, 'before', 'antes') - .1, .9)); xx = mix(X[2], X[0], v)
    c.drawLine(X[2], y, xx, y, P(GOLD, 1, 9)); glow(c, xx, y, 260, '#FFB347', .6)
    for j, (s, sub) in enumerate(((L('RED SEA', 'MAR VERMELHO'), L('they heard', 'eles ouviram')), (L('12 SPIES', '12 ESPIAS'), L('“giants”', '“gigantes”')), (L('RAHAB', 'RAABE'), L('40 years later', '40 anos depois')))): on = cl((X[2] - xx) / (X[2] - X[0]) * 2 - (2 - j) + 1.02); q = pr(t, b + .1 * j, .4); c.drawCircle(X[j], y, 26 * back(q), P(GOLD if on >= 1 else '#6B2A12')); c.drawCircle(X[j], y, 26 * back(q), P(IVORY, 1, 5)); text(c, s, X[j], y - 90, L(78, 60), 900, IVORY if on >= 1 or j == 2 else '#B98A70', 'c', sh=1, p=q); text(c, sub, X[j], y + 110, 50, 500, FOIL, 'c', fam='G', p=q)
    pal(c, L('BEFORE THEY LEFT', 'ANTES DE SAÍREM'), 960, 900, 170, 1500, t, z, 'c')
def c66(c, t, d):
    a, b = ts(66, 1) - .1, ts(66, 2) - .1; k, z = tk(66), tk(66, 1); q = expo(pr(t, a, .7)); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, mix(W + 80, 960, q), H)); fundo(c, 'oxido', t, 1.15); shade(c, 'b', .6); est(c, 'x_gafa', 480, 900, 210, escuro=.65 * 0, sombra=.6); peq(c, L('Israel saw', 'Israel via'), 100, 240, t, OFF[66] + .3, 78, 300, sh=1); pal(c, L('GRASSHOPPERS', 'GAFANHOTOS'), 92, 400, 150, 720, t, k, sh=1); c.restore()
    if q > 0:
        x = mix(W + 80, 960, q); c.save(); c.clipRect(skia.Rect.MakeLTRB(x, 0, W, H)); fundo(c, 'vermelho', t, 1.15); f = cub(pr(t, b - .1, 1.2)); c.save(); c.translate(1440, 1080); homem(c, 0, 0, 900 * (.75 + .25 * f), '#1A0405', .92); c.restore(); [homem(c, 1130 + i * 105, 1010, 120, '#F6D6A4', caj=False, lado=-1) for i in range(7)]; peq(c, L('they saw', 'eles viam'), 1100, 215, t, a + .4, 78, 300, sh=1); pal(c, L('GIANTS', 'GIGANTES'), 1092, 400, 190, 780, t, z - .1, sh=1.1, foil=True); c.restore(); muro(c, t, x, 120)
def c67(c, t, d):
    a, b, e = ts(67, 1) - .1, ts(67, 2) - .1, ts(67, 3) - .1; k = tk(67)
    if t < a: fundo(c, 'papel', t, 1.12); papel(c, 'evangelho', 1440, 560, 620, 920, 4 - .4 * t, pr(t, .05, .5), 8, 1.1, .5, .3); dz(c, t, 67, 0, 120, 250, 112, 940, color='#2A0A08', key=VERM, sh=0); fonte(c, t, 'BAMIDBAR RABBAH 16:11', 'T', 124, 930); return
    u = t - a; f = cub(pr(t, e, 1.)); fundo(c, 'areia', t, 1.12); shade(c, 'b', .6, '#3A1206', .5); c.drawRect(TUDO, P('#FFF3CB', .35 * f, blend=skia.BlendMode.kSoftLight)); feixe(c, 960, 0, 900, .5 * f); [feixe(c, 960 + s_ * 380, -s_ * 14, 260, .35 * f) for s_ in (-1, 1)]
    f > 0 and est(c, 'a_asas', 960, 980 + 60 * (1 - f), 860, a=f, escuro=.12, sombra=.4); homem(c, 960, 990, 190, '#2A0F08', 1); f > 0 and halo(c, 960, 300, 330, t, IVORY, .5 * f, p=f)
    if t < b: dz(c, t, 67, 1, 960, 110, 118, 1600, 'c', color='#2A0F08', key=VERM, sh=0)
    elif t < e: dz(c, t, 67, 2, 960, 110, 118, 1600, 'c', color='#2A0F08', key=VERM, sh=0)
    else: peq(c, L('LIKE', 'COMO'), 960, 120, t, e, 70, 800, al='c', tr=.2, sh=1); pal(c, L('ANGELS', 'ANJOS'), 960, 1030, 330, 1500, t, k, 'c', sh=1.2, foil=True)
CENAS3 = [globals()[f'c{i}'] for i in range(42, 68)]
