"""B1 · capítulo IV, o monte (cenas 50 a 66)"""
from cenas3 import *
def c50(c, t, d):
    a, e = ts(50, 2) - .1, ts(50, 3) - .15; b = kw(50, 'verbs', 'verbos'); T = [ts(50, 3), ts(50, 4), tk(50, 1), ts(50, 6)]
    if t < a: capa(c, t, 4, L('UP THE', 'SUBINDO O'), L('MOUNTAIN', 'MONTE'), L('Deuteronomy 32 and 34', 'Deuteronômio 32 e 34'), 'indigo', '#070A26', ('x_moises', 1690, 1300, 1130)); return
    fundo(c, 'vinho', t, 1.13); glow(c, 1500, 260, 800, '#C2410C', .4); H4 = ['עֲלֵה', 'רְאֵה', 'מֻת', 'הֵאָסֵף']; S4 = [(L('GO UP', 'SOBE')), L('LOOK', 'OLHA'), L('DIE', 'MORRE'), L('BE GATHERED', 'REÚNE-TE')]
    for j in range(4):
        q = back(pr(t, a + .2 + j * .16, .5)); x = 70 + j * 450; y = 890 - j * 150; h = H - y + 40; c.save(); c.translate(0, 260 * (1 - cl(q))); r = skia.Rect.MakeXYWH(x, y, 446, h); c.save(); c.clipRect(r); cover(c, img('f_pedra'), (x - 60 * j, y - 30, x + 700, y + h + 40), 1.1); on = cub(pr(t, T[j] - .1, .35)); c.drawRect(r, P(INK, 1, shader=lin((0, y), (0, y + 420), [('#2A0F08', .55 - .5 * on), ('#0E0304', .95)]))); c.restore(); c.drawRect(skia.Rect.MakeXYWH(x, y, 446, 7), P(FOIL, .35 + .6 * on))
        on and (heb(c, H4[j], x + 223, y - 34, 150, 700, foil=j != 2, cor=VERM, sh=1, a=on, brilho=.6 * on * (1 - pr(t, T[j] + .3, .8))), text(c, S4[j], x + 223, y + 106, fit(S4[j], 84, 900, -.01, 390), 900, VERM if j == 2 else '#2A0F08', 'c', a=on, mode='none')); c.restore()
    peq(c, L('four short verbs', 'quatro verbos curtos'), 80, 170, t, b - .3, 78, 400, fam='G', sh=1.3)
def c51(c, t, d):
    k, a, b, z = tk(51), ts(51, 1) - .1, ts(51, 2) - .1, tk(51, 1); r = kw(51, 'root', 'raiz') - .1
    if t < k - .15: cam = cam_mix((35.5, 31.9, 900), (35.72, 31.80, 1700), pr(t, 0, k + .4)); mapa(c, cam); shade(c, 'l', .7, k=.55); X, Y = proj(LUG['nebo'], cam); alfinete(c, X, Y, t, kw(51, 'nebo', 'nebo') - .15, 1.2); pal(c, 'NEBO', 110, 560, 330, 760, t, kw(51, 'nebo', 'nebo'), sh=1.3); peq(c, L('the mountain', 'o monte'), 120, 250, t, .1, 74, 300, sh=1.4); return
    fundo(c, 'oxido', t, 1.13); q = cub(pr(t, r, .6)); fr = '#FF8A4C'; o = heb(c, 'הָעֲבָרִים', 960, 560, 360, 720, cor=IVORY, sh=1.1, p=pr(t, k - .15, 1.), cores={j: mix_cor(IVORY, GOLD, q) for j in (1, 2, 3)}, alfas={j: 1 - .62 * q for j in (0, 4, 5)}, vaos={1: .10 * q, 4: .10 * q}); q and glow(c, (o[1][1] + o[3][0]) / 2, 460, 420, '#FFB347', .5 * q)
    pal(c, 'HA-AVARIM', 960, 210, 120, 1100, t, k, 'c', color=FOIL, sai=b); q and rotulo(c, o[3][0], o[1][1], 650, 'AVAR', t, r + .1, 74, FOIL, sai=b - .1); t > b and (s := serra(t, 1010, .42)) and (c.drawPath(trim(s, expo(pr(t, b, 1.4))), P(GOLD, .8, 4)), peq(c, L('the mountains of the', 'os montes do'), 960, 200, t, b, 74, 400, al='c', fam='G'), pal(c, L('OTHER SIDE', 'OUTRO LADO'), 960, 850, 230, 1500, t, z, 'c', foil=True, sh=1.3))
def encosta(c, cor='#080203', y0=1000, y1=380, x1=1500):
    p = skia.Path(); p.moveTo(-10, H + 10); p.lineTo(-10, y0); p.cubicTo(500, y0 - 40, 800, y1 + 200, x1, y1); p.cubicTo(x1 + 120, y1 - 20, x1 + 260, y1 + 60, W + 10, y1 + 130); p.lineTo(W + 10, H + 10); p.close(); c.drawPath(p, P(cor))
def yenc(u, y0=1000, y1=380, x1=1500):   # u 0-1 ao longo da subida
    m = 1 - u; return m ** 3 * -10 + 3 * m * m * u * 500 + 3 * m * u * u * 800 + u ** 3 * x1, m ** 3 * y0 + 3 * m * m * u * (y0 - 40) + 3 * m * u * u * (y1 + 200) + u ** 3 * y1
def c52(c, t, d):
    b, e, k, z = ts(52, 1) - .1, ts(52, 2) - .1, tk(52), tk(52, 1); A = kw(52, 'aaron', 'arão') - .1
    if entre(t, b, e): video(c, 'v_nuvem2', t, z=1.2); shade(c, 't', .4); encosta(c, '#0A0410'); u = cl((t - b) / (e - b)); glow(c, 1330, 420, 520, '#FF9A5C', .55); [homem(c, *yenc(.64 + .22 * u - dx), 230, '#04020A', passo=t * 5 + dx * 40, caj=dx == 0) for dx in (0, .10)]; glow(c, 1500, 330, 500, '#FFB347', .3); pal(c, L('WITH AARON', 'COM ARÃO'), 104, 330, 210, 1000, t, A, sh=1.4); peq(c, L('until the end', 'até o fim'), 112, 440, t, kw(52, 'end', 'fim') - .1, 78, 300, sh=1.4); return
    n = t > e; fundo(c, 'vermelho' if not n else 'noite', t, 1.13); encosta(c); u = cl(t / 9) if not n else .72 + .05 * (t - e); n and glow(c, 1420, 380, 620, '#FFB347', .55); homem(c, *yenc(min(.93, .55 * u + .18 if not n else u)), 230, '#080203', passo=t * 5); n or glow(c, 1500, 300, 700, '#FFD98A', .35)
    if not n: peq(c, L('he goes up', 'ele sobe'), 116, 260, t, .05, 84, 300, sh=1.2); pal(c, L('ALONE', 'SOZINHO'), 100, 520, 330, 1050, t, k, sh=1.2)
    else: peq(c, L('now that it’s his turn, the chapter doesn’t mention', 'agora que chegou a vez dele, o capítulo não cita'), 116, 230, t, e, 54, 400, sh=1.2); pal(c, L('ANYBODY', 'NINGUÉM'), 100, 480, 310, 1020, t, z, sh=1.2)
def galho(c, t, x, y, s, p, verde):
    def ramo(x0, y0, an, l, n, u):
        if n == 0 or u <= 0: return
        x1, y1 = x0 + math.cos(an) * l * min(1, u), y0 + math.sin(an) * l * min(1, u); c.drawLine(x0, y0, x1, y1, P('#2A0F08', 1, 3 + n * 7)); c.drawLine(x0 - 2, y0 - 2, x1 - 2, y1 - 2, P('#B4703A', .5, 1 + n * 2)); 
        for k, dv in enumerate((-.52, .38)): ramo(x1, y1, an + dv + .06 * math.sin(t + n), l * .76, n - 1, u - .55 - .1 * k)
        if n <= 2:
            for k in range(3):
                q = back(cl(verde * 2.4 - (n * .2 + k * .25))); a = an + (-.9, .8, .1)[k]
                if q > 0: c.save(); c.translate(mix(x0, x1, .4 + .3 * k), mix(y0, y1, .4 + .3 * k)); c.rotate(math.degrees(a)); f = skia.Path(); L_ = 62 * q; f.moveTo(0, 0); f.quadTo(L_ * .5, -L_ * .36, L_, 0); f.quadTo(L_ * .5, L_ * .36, 0, 0); c.drawPath(f, P('#7FA03A', 1, shader=lin((0, 0), (L_, 0), ['#4E6B1E', '#C6D86A']))); c.drawLine(0, 0, L_ * .9, 0, P('#2E4210', .6, 2)); c.restore()
    c.save(); c.translate(x, y); c.scale(s, s); ramo(0, 0, -math.pi / 2 - .12, 250, 5, p * 4); c.restore()
def c53(c, t, d):
    a, e, k, z = ts(53, 1) - .1, ts(53, 2) - .1, tk(53), tk(53, 1)
    if t < a: fundo(c, 'brasa', t, 1.13); q = pr(t, .1, max(.8, k + .5)); text(c, str(conta(0, 120, q)), 960, 770, 760 * (1 + .01 * t), 900, IVORY, 'c', -.05, sh=1.1, foil=True, mode='none'); peq(c, L('years old, and not worn out', 'anos, e nada acabado'), 960, 940, t, kw(53, 'worn', 'acabado') - .7, 80, 500, al='c', sh=1.4); return
    if t < e: u = t - a; fundo(c, 'noite', t, 1.13); est(c, 'h_velho', 1450, 1800, 1700, corte=.7); shade(c, 'l', .8, k=.65); s = SEG[53][1]; verso(c, t, 53, s[0], s[1], 150, 330, 92, 860, IVORY, lh=1.3); fonte(c, u, L('DEUTERONOMY 34:7', 'DEUTERONÔMIO 34:7'), 'B', 150, 975, IVORY); return
    fundo(c, 'areia', t, 1.14); g = kw(53, 'green', 'verde') - .1; galho(c, t, 1440, 1100, 1.05, 1, pr(t, g, 1.8)); heb(c, 'לֵחַ', 480, 520, 380, 720, cor='#4E6B1E', p=pr(t, e + .2, 1.)); pal(c, "LE'ACH", 480, 690, 110, 700, t, kw(53, 'related', 'parente') - .2, 'c', '#2A0A08', sh=0); peq(c, L('still has', 'ainda com'), 480, 810, t, z - .5, 70, 400, '#2A0A08', 'c', 'G', sh=0); pal(c, L('SAP', 'SEIVA'), 480, 1000, 200, 760, t, z, 'c', '#4E6B1E', sh=0)
def pano(c, t, inc=0., dz_=0.):
    """a terra vista do alto do Nebo, olhando para o oeste: devolve a função que leva um lugar para a tela"""
    cam = (35.02, 32.32, 760); m = skia.Matrix(); src = [skia.Point(0, 0), skia.Point(W, 0), skia.Point(W, H), skia.Point(0, H)]; z = dz_; dst = [skia.Point(330 - 40 * z, 300 - 10 * z), skia.Point(1590 + 40 * z, 300 - 10 * z), skia.Point(3300 + 200 * z, 1290 + 40 * z), skia.Point(-1380 - 200 * z, 1290 + 40 * z)]; m.setPolyToPoly(src, dst)
    r = skia.Matrix(); r.setRotate(90, W / 2, H / 2); r.postTranslate(0, 40); T = skia.Matrix.Concat(m, r); video(c, 'v_nuvem2', t, z=1.15); c.drawRect(TUDO, P('#FFB347', .18)); glow(c, 960, 280, 800, '#FFE3A0', .75); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 292, W, H)); c.concat(T); mapa(c, cam); c.restore()
    c.drawRect(skia.Rect.MakeLTRB(0, 250, W, 420), P(INK, 1, shader=lin((0, 280), (0, 420), [('#FFC98A', .85), ('#FFC98A', 0)]))) if True else None; shade(c, 'b', .45, k=.4)
    def f(p): q = T.mapXY(*proj(p, cam)); return q.x(), q.y()
    return f
def c54(c, t, d):
    k = tk(54); a = kw(54, 'gilead', 'gileade') - .3; f = pano(c, t, 0, .10 * t); s = skia.Path(); s.moveTo(-10, H + 10); s.lineTo(-10, 960); s.cubicTo(500, 900, 700, 985, 960, 1000); s.cubicTo(1200, 1010, 1500, 930, W + 10, 985); s.lineTo(W + 10, H + 10); s.close(); c.drawPath(s, P('#0A0304')); est(c, 'x_moises', 960, 1130, 330, escuro=.94, sombra=0)
    if t < a: shade(c, 't', .75, k=.5); peq(c, L('God shows him', 'Deus mostra a ele'), 960, 170, t, kw(54, 'shows', 'mostra') - .1, 74, 300, al='c', sh=1.5); pal(c, L('THE LAND', 'A TERRA'), 960, 420, 270, 1400, t, k, 'c', sh=1.4); return
    for en, pt, p, al, dx, dy in (('gilead', 'gileade', 'gileade', 'c', 0, -34), ('dan', 'dã', 'da', 'c', 0, -34), ('ephraim', 'efraim', 'efraim', 'c', 0, -34), ('judah', 'judá', 'juda', 'c', 0, -34), ('jericho', 'jericó', 'jerico', 'c', 0, -34)):
        x, y = f(LUG[p]); t0 = kw(54, en, pt) - .05; x = max(170, min(1700, x)); y = min(y, 905); ponto(c, x, y, t, t0, GOLD, 12); pal(c, L(en, pt).upper(), x + dx, y + dy, 66, 500, t, t0, al, sh=1.6)
    z = tk(54, 1); x, y = f((34.55, 32.3)); q = expo(pr(t, z - .3, 1.)); c.drawLine(960 - 640 * q, 322, 960 + 640 * q, 322, P('#FFFDF2', .9 * q, 7)); glow(c, 960, 322, 700, '#FFE3A0', .6 * q); pal(c, L('THE SEA', 'O MAR'), 960, 250, 200, 1000, t, z, 'c', foil=True, sh=1.5)
def perfil():
    P_ = [(-20, 860), (170, 850), (330, 800), (480, 690), (600, 520), (690, 470), (780, 500), (880, 640), (1000, 800), (1110, 868), (1190, 872), (1270, 850), (1400, 660), (1520, 440), (1600, 380), (1680, 400), (1800, 470), (1940, 500)]; p = skia.Path(); p.moveTo(*P_[0])
    for u, v in zip(P_[1:], P_[2:] + P_[-1:]): p.quadTo(*u, (u[0] + v[0]) / 2, (u[1] + v[1]) / 2)
    return p
def c55(c, t, d):
    k, e, z, j, b = kw(55, 'nebo', 'nebo'), ts(55, 1) - .1, tk(55), kw(55, 'jericho', 'jericó'), kw(55, 'block', 'tapam', 0) - .1; fundo(c, 'papel', t, 1.12); s = perfil(); g = skia.Path(s); g.lineTo(W, H); g.lineTo(-20, H); g.close(); q = expo(pr(t, 0, 1.)); c.save(); c.clipRect(skia.Rect.MakeLTRB(W * (1 - q), 0, W, H)); c.save(); c.clipPath(g, True); cover(c, img('f_pedra'), (0, 330, W, H + 200), 1.05); c.drawRect(TUDO, P(INK, 1, shader=lin((0, 380), (0, 1080), ['#D98A44', '#5A2410']), blend=skia.BlendMode.kMultiply)); [(c.save(), c.translate(0, 46 * n), c.drawPath(s, P('#2A0F08', .22, 3)), c.restore()) for n in range(1, 12)]; c.restore(); c.drawPath(s, P('#2A0F08', 1, 6)); c.restore()
    c.drawRect(skia.Rect.MakeXYWH(-10, 835, 200, 260), P('#1B3AA0', q)); c.drawLine(-10, 836, 190, 836, P('#8FB0FF', q, 5)); homem(c, 1605, 388, 130, '#2A0A08')
    T = '#2A0A08'; [text(c, s_, x, y, z_, 800, T if y < 900 else IVORY, 'c', .06, p=pr(t, t0, .4)) for s_, x, y, z_, t0 in (('NEBO', 1610, 210, 54, k - .1), (L('JERICHO', 'JERICÓ'), 1080, 925, 40, j - .05), (L('JERUSALEM', 'JERUSALÉM'), 690, 410, 40, kw(55, 'jerusalem', 'jerusalém') - .05))]; text(c, L('THE GREAT SEA', 'O GRANDE MAR'), 40, 745, 34, 800, '#1B3AA0', tr=.04, p=pr(t, kw(55, 'great', 'grande') - .1, .4))
    v = expo(pr(t, b - .5, .8)); c.drawLine(1590, 270, mix(1590, 745, v), mix(270, 478, v), P(VERM, 1, 8)) if v > 0 else None; t > b and carimbo(c, 'X', 742, 478, 90, t, b, 0) if False else (c.drawCircle(742, 478, 26 * back(pr(t, b, .3)), P(VERM)) if t > b else None)
    if t > e: u = expo(pr(t, z - .5, 1.2)); p = skia.Path(); p.moveTo(1590, 262); p.cubicTo(1300, 60, 500, 40, 110, 800); c.drawPath(trim(p, u), P(GOLD, .5, 26, 10)); c.drawPath(trim(p, u), P('#D98A1C', 1, 9)); pal(c, L('MORE THAN EYES CAN REACH', 'MAIS DO QUE OS OLHOS ALCANÇAM'), 960, 1050, 112, 1760, t, z - .15, 'c', sh=1.3)
def c56(c, t, d):
    e, k, z = ts(56, 1) - .1, tk(56), tk(56, 1); pint(c, 'hebrom', t, 1.12, .02, .5, .5); shade(c, 'b', .9, '#2A0E04', .72); shade(c, 't', .75, '#2A0E04', .5)
    if t < e: peq(c, L('and then he hears that word', 'e aí ele ouve aquela palavra'), 960, 420, t, .1, 72, 400, al='c', sh=1.5); pal(c, L('ONE MORE TIME', 'MAIS UMA VEZ'), 960, 660, 230, 1600, t, kw(56, 'one', 'uma') - .05, 'c', sh=1.4); return
    g = kw(56, 'thither', 'passarás') - .2 if LANG == 'en' else z - .2; v = cub(pr(t, e + .4, max(1.2, z - e - .5))); X = mix(-420, 500, v); st = t > z - .05; tr = 10 * max(0, 1 - (t - z) * 3) * (t > z); heb(c, 'תַעֲבֹר', X + 260 + tr * math.sin(t * 80), 400, 330, 720, foil=not st, cor=VERM, sh=1.3, a=cl(v * 5)); c.drawLine(1160, 110, 1160, 480, P(VERM, .95 * expo(pr(t, z - .1, .3)), 16)); st and (heb(c, 'לֹא', 1380, 400, 330, 720, cor=VERM, sh=1.3, a=pr(t, z, .15)), peq(c, "lo ta'avor", 1840, 330, t, z + .15, 66, 400, al='r', fam='G', sh=1.5)); s = SEG[56][1]; verso(c, t, 56, s[0], SEG[56][-1][1], 190, 710, 88, 1560, IVORY, lh=1.24); fonte(c, t - e, L('DEUTERONOMY 34:4', 'DEUTERONÔMIO 34:4'), 'B', 190, 1015, IVORY)
def c57(c, t, d):
    a, k, z = ts(57, 1) - .1, tk(57), tk(57, 1); e = ts(57, 2) - .1
    if t < a: fundo(c, 'noite', t, 1.13); feixe(c, 960, 0, 520, .5 * (1 - .4 * pr(t, k, 1.))); peq(c, L('and that’s where Moses', 'e é ali que Moisés'), 960, 420, t, .1, 74, 300, al='c'); pal(c, L('DIES', 'MORRE'), 960, 800, 460, 1500, t, k, 'c'); return
    fundo(c, 'pedra', t, 1.13); escurece(c, .12, '#3A1A0C'); v = pr(t, z - .4, 3.2); y = 470; q = pr(t, z - .3, .8); grava(c, L('SERVANT', 'SERVO'), 960, 450, 300, 900, q, tr=-.01, luz=v); grava(c, L('OF THE LORD', 'DO SENHOR'), 960, 650, 170, 900, pr(t, z + .1, .8), tr=.02, luz=v); hq = pr(t, z + .4, 1.); heb(c, 'עֶבֶד־יהוה', 960, 875, 180, 700, cor='#5A1408', p=hq); peq(c, L('the first verse in the Bible to use this title', 'o primeiro versículo da Bíblia a usar este título'), 960, 150, t, a + .1, 54, 500, '#2A0A08', 'c', 'G', sh=0); t > e and peq(c, L('on the last day of his life', 'no último dia da vida'), 960, 1030, t, kw(57, 'last', 'último') - .1, 62, 800, '#7E1210', 'c', sh=0)
def c58(c, t, d):
    a, b, k, z = ts(58, 1) - .1, ts(58, 2) - .1, tk(58), tk(58, 1); indigo(c, t); shade(c, 'b', .5); f = cub(pr(t, a, .5))
    if t < b:
        peq(c, L('he died according to the', 'ele morreu conforme a'), 960, 330, t, kw(58, 'died', 'morreu') - .1, 78, 300, al='c'); pal(c, L('WORD', 'PALAVRA'), 960, 680, 430, 1600, t, k, 'c', a=1 - .6 * f); peq(c, L('of the Lord', 'do Senhor'), 960, 800, t, k + .5, 78, 300, al='c'); t > a and (corta(c, 330, 1590, 560, pr(t, a + .2, .6), GOLD, 22), peq(c, L('now you can read it yourself', 'agora você já lê sozinho'), 960, 980, t, kw(58, 'read', 'ler') - .1, 72, 600, FOIL, 'c')); return
    h0 = kw(58, 'al', 'al') - .1; o = heb(c, 'עַל־פִּי יהוה', 960, 560, 360, 720, cor=IVORY, sh=1.1, p=pr(t, h0 - .2, 1.1), cores={2: GOLD, 3: GOLD}); zz = pr(t, z - .1, .5); glow(c, (o[2][1] + o[3][0]) / 2, 460, 420, '#FFB347', .7 * zz); rotulo(c, o[3][0], o[2][1], 660, L('MOUTH', 'BOCA'), t, z, 78, FOIL); rotulo(c, o[7][0] if len(o) > 7 else o[-1][0], o[4][1], 660, L('THE LORD', 'O SENHOR'), t, z + .4, 60); rotulo(c, o[1][0], o[0][1], 660, L('BY', 'PELA'), t, h0 + .3, 60); peq(c, 'al pi Adonai', 960, 200, t, h0, 84, 400, al='c', fam='G')
def c59(c, t, d):
    a, e, k, z = ts(59, 1) - .1, ts(59, 2) - .1, tk(59), tk(59, 1)
    if t < a: fundo(c, 'areia', t, 1.13); peq(c, L('to be fair,', 'para ser justo,'), 160, 260, t, .1, 66, 400, '#7E1210', sh=0, fam='G'); pal(c, L('A COMMON EXPRESSION', 'UMA EXPRESSÃO COMUM'), 150, 450, 150, 1620, t, kw(59, 'common', 'comum') - .15, color='#2A0A08', sh=0); peq(c, L('it usually just means “by His order”', 'quase sempre quer dizer “por ordem dele”'), 160, 610, t, kw(59, 'usually', 'quase') - .1, 72, 500, '#2A0A08', sh=0); c.drawLine(160, 660, 160 + 1200 * expo(pr(t, kw(59, 'order', 'ordem') - .1, .6)), 660, P(VERM, 1, 8)); return
    k0 = 1 - .97 * cub(pr(t, z - .1, .5)) * (t > e); video(c, 'v_lamp', t, z=1.25, a=.25 + .75 * k0); t > z - .1 and (camada(c, pr(t, z - .1, .7)), fundo(c, 'brasa', t, 1.13), c.restore()); t < e and shade(c, 'l', .85, k=.7)
    if t < e: peq(c, L('but the old rabbis took it', 'mas os antigos rabinos leram'), 116, 420, t, a + .05, 66, 300, sh=1.4); pal(c, L('WORD FOR WORD', 'AO PÉ DA LETRA'), 104, 620, 180, 1200, t, k, sh=1.3); selo(c, 'T', 116, 690, pr(t, a + .5, .5)); return
    r = np.random.default_rng(3); [c.drawCircle(1300 + 130 * math.sin(j * 1.7 + t) * (1 + (t - z)), 480 - 210 * (t - z) * (.5 + v) , 24 + 60 * (t - z) * v, P('#F3E4C6', max(0, .10 - .03 * (t - z)), 0, 18)) for j, v in enumerate(r.random(16))] if t > z else None
    glow(c, 960, 460, 900, '#FFE3A0', .5 * math.exp(-((t - z - .3) * 1.4) ** 2)); peq(c, L('God took Moses with a', 'Deus levou Moisés com um'), 960, 330, t, e + .1, 78, 300, al='c', sh=1.4); pal(c, L('KISS', 'BEIJO'), 960, 740, 460, 1500, t, z, 'c', foil=True, sh=1.2); selo(c, 'T', 960, 840, pr(t, e + .4, .5), 'c')
def c60(c, t, d):
    T = [tk(60), kw(60, 'mouth', 'boca', 1) - .1, kw(60, 'falls', 'cai') - .1, tk(60, 1)]; e = ts(60, len(SEG[60]) - 1) - .1; fundo(c, 'vinho', t, 1.13); g = pr(t, .1, max(3, T[3])); X = [300, 750, 1200, 1640]; Y = [640, 420, 700, 330]; p = skia.Path(); p.moveTo(-20, 760); p.lineTo(X[0], Y[0]); [p.cubicTo((a + b) / 2, u, (a + b) / 2, v, b, v) for a, b, u, v in zip(X, X[1:], Y, Y[1:])]; p.lineTo(1960, 240); c.drawPath(p, P(IVORY, .16, 6)); m = skia.PathMeasure(p, False)
    lim = [(-1, 0), (T[0], .13), (T[1], .40), (T[2], .67), (T[3], .93), (T[3] + 1, 1.)]; u = 0
    for (a, x), (b, y) in zip(lim, lim[1:]): u = mix(x, y, cub(pr(t, a, b - a))) if a <= t else u
    q = trim(p, max(.001, u)); c.drawPath(q, P('#FFB347', .5, 24, 12)); c.drawPath(q, P(GOLD, 1, 8)); S4 = [(L('heavy of mouth', 'pesado de boca'), L('EXODUS 4', 'ÊXODO 4')), (L('mouth to mouth', 'boca a boca'), L('NUMBERS 12', 'NÚMEROS 12')), (L('he falls by his mouth', 'cai por causa da boca'), L('NUMBERS 20', 'NÚMEROS 20')), (L('the mouth of God', 'a boca de Deus'), L('DEUT 34', 'DEUT 34'))]
    for j in range(4):
        on = back(pr(t, T[j] - .1, .5))
        if on <= 0: continue
        gd = j == 3; glow(c, X[j], Y[j], 260 if not gd else 460, '#FFB347', .5); c.drawCircle(X[j], Y[j], 92 * on * (1.25 if gd else 1), P('#1A0405')); c.drawCircle(X[j], Y[j], 92 * on * (1.25 if gd else 1), P(VERM if j == 2 else GOLD, 1, 6)); heb(c, 'פֶּה', X[j], Y[j] + 36, 118 * cl(on) * (1.25 if gd else 1), 720, foil=j != 2, cor=VERM); dy = 176 if not gd else 206; z = fit(S4[j][0], 50 if not gd else 62, 700, 0, 440); text(c, S4[j][0], min(X[j], 1650), Y[j] + dy, z, 700, IVORY if not gd else FOIL, 'c', p=pr(t, T[j], .4), sh=1); text(c, S4[j][1], min(X[j], 1650), Y[j] + dy + 48, 28, 600, IVORY, 'c', .14, a=.7, p=pr(t, T[j] + .15, .4))
    peq(c, L('the road that little word traveled', 'o caminho dessa palavrinha'), 110, 160, t, .15, 64, 400, fam='G')
def c61(c, t, d):
    a, b, k, z = ts(61, 1) - .1, ts(61, 2) - .1, tk(61), tk(61, 1)
    if t < a: fundo(c, 'oxido', t, 1.13); est(c, 'moises1', 1440, 1330 - 6 * t, 1240); shade(c, 'l', .8, k=.65); dz(c, t, 61, 0, 110, 190, 116, 900, sh=1.3); return
    if t < b: fundo(c, 'brasa', t, 1.13); est(c, 'josue', 1430, 1290, 1130, corte=.92); shade(c, 'l', .75, k=.6); peq(c, L('some rabbis said', 'alguns rabinos diziam'), 116, 430, t, a, 68, 300); pal(c, L('JOSHUA', 'JOSUÉ'), 104, 700, 300, 960, t, kw(61, 'joshua', 'josué'), sh=1.2); selo(c, 'T', 116, 770, pr(t, a + .3, .5)); return
    fundo(c, 'papel', t, 1.13); w = pr(t, b + .3, max(2.2, z - b)); s1 = 'וַיָּמָת שָׁם מֹשֶׁה'; heb(c, s1, 1740, 520, 270, 600, p=w * .98, al='r', cor='#1A0906'); peq(c, L('“and Moses died there”', '“e morreu ali Moisés”'), 180, 680, t, b + 1.2, 66, 400, '#7E1210', sh=0, fam='G'); X = mix(1740, 520, w); c.save(); c.translate(X, 470 + 20 * math.sin(t * 9) * (w < 1)); c.rotate(28); p = skia.Path(); p.moveTo(0, 0); p.quadTo(34, -190, 130, -390); p.quadTo(60, -340, 22, -240); p.quadTo(-10, -120, 0, 0); c.drawPath(p, P('#7E1210')); c.drawLine(0, 0, 110, -370, P('#F3E4C6', .8, 4)); c.restore()
    g = pr(t, z - .5, .5); gx, gy = 700, 560
    if t > z - .5:
        if g < 1: c.drawCircle(gx, mix(-40, gy, g ** 2), 16, P('#4F74E8', .8)); c.drawCircle(gx - 4, mix(-40, gy, g ** 2) - 5, 5, P(IVORY))
        else: u = expo(pr(t, z, 1.6)); [c.drawCircle(gx + dx * u, gy - 40 + dy * u, (110 - 14 * j) * u, P('#1A0906', .14, 0, 16)) for j, (dx, dy) in enumerate(((0, 0), (60, 30), (-70, 20), (30, 80), (-20, 60)))]; c.drawCircle(gx, gy - 40, 150 * u, P('#4F74E8', .16, 6))
    pal(c, L('IN TEARS', 'CHORANDO'), 170, 960, 230, 1300, t, z, color='#1B2A8C', sh=0); selo(c, 'T', 1560, 900, pr(t, b + .3, .5))
def c62(c, t, d):
    a, e, k, z = ts(62, 1) - .1, ts(62, 2) - .1, tk(62), tk(62, 1)
    if t < a: fundo(c, 'noite', t, 1.13); est(c, 'josue', 1420, 1270, 1100, corte=.92, escuro=.2); shade(c, 'l', .8, k=.65); dz(c, t, 62, 0, 110, 230, 112, 900, sh=1.3); return
    if t < e: u = t - a; fundo(c, 'papel', t, 1.13); s = SEG[62][1]; verso(c, t, 62, s[0], s[1], 200, 330, 112, 1520, lh=1.3); fonte(c, u, L('JOSHUA 1:2', 'JOSUÉ 1:2'), 'B', 200, 985); return
    fundo(c, 'brasa', t, 1.14); y = 790; margens(c, t, y, 620, 1300); rio(c, t, 620, 1300, y + 22); v = cub(pr(t, z - 1.4, 1.5)); r = [(1480, 330), (1580, 250), (1660, 270), (1750, 240), (1840, 265)]; homem(c, 300, y + 4, 330, '#0B0304', .35, caj=False); homem(c, 1440, y + 4, 280, '#0B0304'); [homem(c, x, y + 4, h * .8, '#0B0304', caj=False) for x, h in r[1:]]; X = mix(330, 1440, v); heb(c, 'קוּם עֲבֹר', X * .55 + 400, 420 - 60 * math.sin(math.pi * v), 240, 720, foil=True, sh=1.2, p=pr(t, e + .1, .9)); peq(c, L('arise, cross', 'levanta, atravessa'), 960, 150, t, e + .3, 72, 400, al='c', fam='G'); peq(c, L('the first order goes to', 'a primeira ordem é para'), 110, 960, t, z - .9, 60, 300, sh=1.4); pal(c, L('JOSHUA', 'JOSUÉ'), 1810, 1010, 170, 800, t, z, 'r', sh=1.4)
def monteR(c, t, cor='#0A0304'):
    p = skia.Path(); p.moveTo(-10, 1010); p.lineTo(260, 1000); p.cubicTo(560, 960, 740, 420, 960, 330); p.cubicTo(1180, 420, 1360, 960, 1660, 1000); p.lineTo(W + 10, 1010); p.lineTo(W + 10, H + 10); p.lineTo(-10, H + 10); p.close(); c.drawPath(p, P(cor)); return p
def ymR(x): u = abs(x - 960) / 700; return 330 + 670 * (cub(cl(u)) * .92 + .08 * cl(u))
def c63(c, t, d):
    a, e, k, z = ts(63, 1) - .1, ts(63, 2) - .1, tk(63), tk(63, 1); s = kw(63, 'down', 'desciam', 1 if LANG == 'en' else 0) - .3
    if t < a: fundo(c, 'areia', t, 1.13); dz(c, t, 63, 0, 960, 330, 150, 1500, 'c', color='#2A0A08', key=VERM, sh=0); return
    if t < e: u = t - a; fundo(c, 'vermelho', t, 1.14); est(c, 'h_severo', 1440, 1370, 1240); shade(c, 'l', .75, '#4A0608', .62); peq(c, L('the Talmud says', 'o Talmude diz que'), 116, 350, t, a, 64, 400, fam='G'); pal(c, L('ROME SENT MEN', 'ROMA MANDOU GENTE'), 104, 530, 150, 1000, t, kw(63, 'rome', 'roma') - .05, sh=1.2); peq(c, L('to find the grave', 'para achar o túmulo'), 116, 650, t, kw(63, 'find', 'achar') - .1, 72, 300); selo(c, 'T', 116, 720, pr(t, a + .4, .5)); return
    indigo(c, t); monteR(c, t); dn = cub(pr(t, s, 1.6)); v = (t > s + .3); r = 5
    for j in range(r): x = mix(960 - 60 + j * 34, 1540 + j * 62, dn) if True else 0; homem(c, x, ymR(x) + 6 if x < 1660 else 1004, 120, '#04050F' if dn < .3 else '#1A2050', passo=t * 6 if 0 < dn < 1 else None, caj=j % 2 == 0)
    A, B = (330, 1000), (960, 330); gx, gy = A if t < s + 1.1 else B; g = pr(t, kw(63, 'see', 'viam') - .1, .5) if t < s + 1.1 else pr(t, z - .3, .4); f = 1 - pr(t, s + .4, .5) if t < s + 1.1 else 1; g and f and (glow(c, gx, gy - 40, 260, '#FFB347', .8 * f), c.drawRoundRect(skia.Rect.MakeXYWH(gx - 42, gy - 100 * expo(g), 84, 100 * expo(g)), 40, 40, P(GOLD, f)))
    t < s + .6 and pal(c, L('DOWN BELOW', 'LÁ EMBAIXO'), 110, 760, 130, 760, t, kw(63, 'below', 'embaixo') - .05, sh=1.3, sai=s + .3); pal(c, L('UP ABOVE', 'LÁ EM CIMA'), 1810, 330, 170, 740, t, z, 'r', VERM, sh=1.3)
def c64(c, t, d):
    e, k, z = ts(64, 1) - .1, tk(64), tk(64, 1); fundo(c, 'areia' if t < e else 'brasa', t, 1.13)
    if t < e:
        a = kw(64, 'pointing', 'apontando') - .15; v = cub(pr(t, .3, 1.6)); duna(c, 910, '#5A2410', 1.2, 14); duna(c, 985, '#2A0A08', 3.4, 14); w_ = expo(pr(t, a, .5))
        for l in (-1, 1):
            for j in range(5): x = 960 + l * (mix(120, 330, v) + j * 118); h = 330 + 26 * ((j * 7) % 3); homem(c, x, 960, h, '#1A0405', lado=-l, caj=False, passo=t * 6 if v < 1 else None); w_ and c.drawLine(x - l * 10, 960 - .74 * h, x - l * (10 + .46 * h * w_), 960 - .80 * h, P('#1A0405', 1, 17))
        peq(c, L('they ended up pointing at', 'acabaram apontando'), 960, 230, t, a, 70, 400, '#2A0A08', 'c', sh=0); pal(c, L('EACH OTHER', 'UNS PARA OS OUTROS'), 960, 440, 230, 1650, t, k, 'c', '#7E1210', sh=0); return
    peq(c, L('it’s a legend, with a sense of', 'é uma lenda, com senso de'), 960, 380, t, e, 76, 400, al='c', fam='G'); c.save(); c.translate(960, 760); c.rotate(-4 * back(pr(t, z + .1, .5))); pal(c, 'HUMOR', 0, 0, 430, 1500, t, z, 'c', sh=1.2, foil=True); c.restore(); selo(c, 'T', 960, 890, pr(t, e + .2, .5), 'c')
def cupula(c, x, y, s, p, cor=IVORY):
    q = back(p)
    if q <= 0: return
    c.save(); c.translate(x, y); c.scale(s * q, s * q); g = skia.Path(); g.moveTo(-90, 0); g.lineTo(-90, -52); g.lineTo(90, -52); g.lineTo(90, 0); g.close()
    for a, r in ((-52, 26), (0, 40), (52, 26)): g.addPath(_dom(a, -52, r))
    c.drawPath(g, P(INK, .6, 0, 10)); c.drawPath(g, P(cor)); c.drawRect(skia.Rect.MakeXYWH(-14, -34, 28, 34), P('#5A1408')); c.restore()
def _dom(x, y, r): p = skia.Path(); p.moveTo(x - r, y); p.cubicTo(x - r * 1.1, y - r * .9, x - r * .2, y - r * 1.2, x, y - r * 1.7); p.cubicTo(x + r * .2, y - r * 1.2, x + r * 1.1, y - r * .9, x + r, y); p.close(); return p
def c65(c, t, d):
    e, k, z = ts(65, 1) - .1, tk(65), tk(65, 1); g = kw(65, 'jericho', 'jericó'); cam = cam_mix((35.30, 31.83, 1500), (35.355, 31.79, 2150), pr(t, 0, 9)); mapa(c, cam); shade(c, 'l', .8, k=.55); X, Y = proj(LUG['santuario'], cam); xj, yj = proj(LUG['jerico'], cam); xn, yn = proj(LUG['nebo'], cam)
    glow(c, X, Y, 300, '#FFE3A0', .5 * pr(t, k - .2, .5)); cupula(c, X, Y + 10, 1.15, pr(t, k - .2, .5)); ponto(c, xj, yj, t, g - .1, GOLD, 10); nome(c, L('JERICHO', 'JERICÓ'), xj + 26, yj - 16, t, g, 42)
    if t > e: ponto(c, min(xn, 1840), yn, t, e, VERM, 14); q = pr(t, z - .3, .5); xr, _ = proj((35.56, 31.8), cam); c.drawRect(skia.Rect.MakeLTRB(xr, 0, W, H), P('#0A0304', .45 * q)); nome(c, 'NEBO', min(xn, 1840) - 30, yn - 26, t, e + .1, 46, 'r')
    if t < e: peq(c, L('today you can even', 'hoje dá até para'), 110, 330, t, .1, 62, 300, sh=1.4); pal(c, L('VISIT ONE', 'VISITAR'), 98, 530, 190, 800, t, k, sh=1.3); peq(c, L('built by a sultan in 1269', 'feito por um sultão em 1269'), 110, 640, t, kw(65, 'built', 'construiu') - .1, 52, 500, sh=1.5); selo(c, 'H', 110, 700, pr(t, k + .3, .5))
    else: peq(c, L('on the side', 'do lado'), 110, 400, t, e + .1, 70, 300, sh=1.4); pal(c, L('HE NEVER', 'EM QUE ELE'), 98, 580, 170, 760, t, z - .3, sh=1.3); pal(c, L('REACHED', 'NÃO PISOU'), 98, 770, 190, 800, t, z, color=VERM, sh=1.4)
def c66(c, t, d):
    e, k = ts(66, 1) - .1, tk(66); fundo(c, 'oxido', t, 1.13); duna(c, 930, '#0E0408', 1.2, 14); g = tk(66) - .2; r = np.random.default_rng(6); n = 0; T0 = .3; T1 = max(T0 + 1.5, g + .3)
    for l in range(5):
        for j in range(6 - l):
            tt = mix(T0, T1, n / 20); q = pr(t, tt, .3); x = 1420 + (j - (5 - l) / 2) * 128; y = 925 - l * 92; h = r.random(2); n += 1; q > 0 and (c.save(), c.translate(x, y - 420 * (1 - q) ** 2), c.rotate(-6 + 12 * h[0]), c.drawRoundRect(skia.Rect.MakeXYWH(-60, -86, 122, 88), 26, 26, P(INK, 1, shader=lin((-50, -86), (60, 0), ['#E0A060', '#7A3A1C', '#1E0A06']))), c.drawRoundRect(skia.Rect.MakeXYWH(-60, -86, 122, 88), 26, 26, P('#FFE0A8', .3, 3)), c.restore())
    shade(c, 'l', .6, k=.6)
    if t < e: dz(c, t, 66, 0, 110, 330, 104, 860, sh=1.3)
    else: peq(c, L('wherever a grave is missing,', 'onde falta um túmulo,'), 116, 360, t, e, 64, 300, sh=1.4); peq(c, L('somebody will', 'alguém'), 116, 460, t, k - .5, 84, 500, sh=1.4); pal(c, L('BUILD ONE', 'CONSTRÓI UM'), 100, 690, 250, 950, t, k, sh=1.3)
C4 = {50: c50, 51: c51, 52: c52, 53: c53, 54: c54, 55: c55, 56: c56, 57: c57, 58: c58, 59: c59, 60: c60, 61: c61, 62: c62, 63: c63, 64: c64, 65: c65, 66: c66}
