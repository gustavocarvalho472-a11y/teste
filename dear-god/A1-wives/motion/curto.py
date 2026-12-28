"""Short em laço: a última frase ('...remember:') completa a primeira. VIDEO_VERT=1"""
import os, sys, json, subprocess; os.environ['VIDEO_VERT'] = '1'
from base2 import *
from cenasB import cauda, onda
D_ = json.load(open(S + f'voz/curto/{LANG}_ok.json')); T, PAL_ = D_['T'], D_['w']; N = round(T * 30); X0 = 540
def q_(en, pt, n=0):
    a = L(en, pt).lower(); r = [w[0] for w in PAL_ if w[2].lower().strip('.,?:').startswith(a) and (len(a) > 3 or w[2].lower().strip('.,?:') == a)]; return r[n]
FR = [0] + [i + 1 for i, w in enumerate(PAL_) if w[2][-1] in '.?!:' and i + 1 < len(PAL_)]; assert len(FR) == 17, FR
SC = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 14, 16]; INI_ = [0.] + [PAL_[FR[k]][0] - .10 for k in SC[1:]]
M_ = dict(cit=PAL_[FR[5]][0], sir=q_('sirens', 'sereias'))
def hbg(c, u):  # u contínuo na emenda (negativo no fim do vídeo)
    fundo(c, 'vermelho', u + 3, 1.25); glow(c, 540, 1180, 760, '#FF9A3C', .5); est(c, 'a_asas', 540, 1700 + 4 * u, 1000 * (1 + .012 * u), escuro=.62, sombra=.4); est(c, 'm_rosto', 540, 2230, 1330 * (1 + .012 * u)); shade(c, 't', .55, '#2A0604', .55); poeira(c, u + 40, 50, a=.55)
def elo(c, x0, y0, x1, y1, p, s=1.):
    n = int(math.hypot(x1 - x0, y1 - y0) / (62 * s)); an = math.degrees(math.atan2(y1 - y0, x1 - x0))
    for i in range(int(n * cl(p))):
        u = i / n; c.save(); c.translate(mix(x0, x1, u), mix(y0, y1, u)); c.rotate(an); r = skia.Rect.MakeLTRB(-46 * s, -24 * s, 46 * s, 24 * s) if i % 2 == 0 else skia.Rect.MakeLTRB(-46 * s, -7 * s, 46 * s, 7 * s); rr = skia.RRect.MakeRectXY(r, 24 * s, 24 * s)
        c.drawRRect(rr, P('#050203', .7, 20 * s, 6)); c.drawRRect(rr, P('#8C5A30', 1, 13 * s)); c.drawRRect(rr, P('#F0C584', .75, 3.5 * s)); c.restore()
def s0(c, t, d):
    hbg(c, t); w1, w2, w3 = q_('women', 'mulheres'), q_('married', 'se'), q_('fallen', 'anjos'); pal(c, '200', X0, 560, 520, 960, t, -.17, 'c', sh=1.1); pal(c, L('WOMEN', 'MULHERES'), X0, 740, 215, 900, t, w1 - .12, 'c', sh=1); peq(c, L('married', 'se casaram com'), X0, 850, t, w2 - .05, 92, 400, al='c', sh=1); s = L('FALLEN ANGELS', 'ANJOS CAÍDOS'); pal(c, s, X0, 1010, 230, 960, t, w3, 'c', foil=True, sh=1.2); selo(c, 'E', X0, 1060, pr(t, w3 + .35, .4), 'c', 1.25)
def s1(c, t, d):
    k = q_('chained', 'acorrentados') - INI_[1]; cover(c, img('cadeia'), (0, 0, W, H), 1.12 + .03 * t, .45, .5); fill(c, '#3A0606', .25); shade(c, 't', .9, k=.6); [elo(c, *z, pr(t, k - .12 + .07 * i, .5), 1.25) for i, z in enumerate(((-60, 900, 1140, 1240), (1140, 860, -60, 1330)))]; peq(c, L('the angels were', 'os anjos foram'), X0, 420, t, 0, 86, 300, al='c', sh=1); pal(c, L('CHAINED', 'ACORRENTADOS'), X0, 650, 300, 970, t, k, 'c', sh=1.2)
def s2(c, t, d):
    k = q_('killed', 'mataram') - INI_[2]; q = cub(pr(t, 0, .45)); im = pr(t, k - .03, .08) * (1 - pr(t, k + .06, .4)); fundo(c, 'brasa', t, 1.2); est(c, 'g_colosso', mix(-500, 250, q) + 20 * im, 1800, 1250, corte=.84, escuro=.1); est(c, 'g_barba', mix(1600, 860, q) - 20 * im, 1830, 1250, escuro=.1); shade(c, 't', .8, k=.55); shade(c, 'b', .7, k=.3); fill(c, IVORY, .55 * im); peq(c, L('their sons', 'os filhos'), X0, 400, t, 0, 86, 300, al='c', sh=1); pal(c, L('KILLED', 'MATARAM'), X0, 640, 330, 970, t, k, 'c', VERM, 1.2); peq(c, L('each other', 'uns aos outros'), X0, 760, t, k + .3, 92, 500, al='c', sh=1)
def s3(c, t, d):
    k = q_('wives', 'esposas') - INI_[3]; fill(c, '#050203'); est(c, 'm_rosto', 540, 2150, 1500 * (1 + .03 * t), escuro=.72 - .45 * pr(t, k, .5)); glow(c, 540, 1300, 700, '#C8641E', .22 * pr(t, k, .6)); shade(c, 't', .9, k=.5); peq(c, L('and the', 'e as'), X0, 420, t, 0, 92, 300, al='c'); pal(c, L('WIVES?', 'ESPOSAS?'), X0, 660, 330, 970, t, k, 'c', sh=1.1)
def s4(c, t, d):
    e = q_('enoch', 'enoque') - INI_[4]; k = q_('one', 'uma') - INI_[4]; fundo(c, 'papel', t, 1.15); papel(c, 'folha1', 540, 900, 640, 860, -3 + 1.2 * t, pr(t, -.1, .45), 21, 1.1 + .05 * t, .5, .3); peq(c, L('the Book of', 'o Livro de'), X0, 262, t, 0, 76, 300, '#2A0A08', 'c', sh=0); pal(c, L('ENOCH', 'ENOQUE'), X0, 450, 200, 900, t, e, 'c', '#2A0A08', sh=.15); corta(c, 270, 810, 1010, pr(t, k, .4), w=16); q = back(pr(t, k - .05, .4)); s = L('ONE LINE', 'UMA LINHA'); z = fit(s, 210, 900, -.04, 880); w = measure(s, z, 900, -.04) + 70; q > 0 and c.drawRect(skia.Rect.MakeXYWH(X0 - w / 2 * cl(q), 1330 - z * .86, w * cl(q), z * 1.1), P(VERM)); pal(c, s, X0, 1330, 210, 880, t, k, 'c', sh=0)
def s5(c, t, d):
    f = M_['sir'] - INI_[5] - .08
    if t < f:
        fundo(c, 'papel', t, 1.15); ws = [w for w in PAL_ if M_['cit'] - .01 <= w[0] < M_['sir'] - .01]; text(c, '“', 90, 560, 420, 900, VERM, mode='none', a=pr(t, 0, .15))
        for j, w in enumerate(ws): on = cub(pr(t, w[0] - INI_[5] - .05, .25)); text(c, w[2], 110, 640 + j * 185, 168, 460 + 260 * on, '#2A0F08', fam='G', mode='none', a=.2 + .8 * on)
        selo(c, 'E', 110, 1390, pr(t, .1, .4), s=1.5); return
    u = t - f; fundo(c, 'vermelho', t, 1.2); q = expo(pr(u, 0, .5)); rays(c, 540, 700, 420, 1500, 84, t, FOIL, .4 * q); s = L('SIRENS', 'SEREIAS'); text(c, s, X0, 640, fit(s, 600, 900, -.05, 1010) * mix(1.6, 1 + .02 * u, q), 900, IVORY, 'c', -.05, sh=.9, mode='none', a=cl(q * 3)); est(c, 's_espelho', 540, 1900 + 160 * (1 - q), 1330 * (1 + .02 * u)); poeira(c, t, 60)
def s6(c, t, d):
    k = q_('mermaids', 'peixe') - INI_[6]; f = d - .62; fundo(c, 'indigo', t, 1.2); shade(c, 't', .8, k=.5); cauda(c, 540, 1050, 1.12, pr(t, -.35, .9), FOIL); peq(c, L('not', 'não é a moça com'), X0, 400, t, 0, L(110, 80), 300, al='c'); s = L('MERMAIDS', 'CAUDA DE PEIXE'); pal(c, s, X0, 590, 260, 970, t, k - L(0, .5), 'c', sh=1); corta(c, 130, 950, 1010, pr(t, f, .22), w=36); q = pr(t, f + .13, .22); q > 0 and (c.save(), c.translate(540, 1010), c.rotate(66), c.translate(-540, -1010), corta(c, 90, 990, 1010, q, w=36), c.restore())
def s7(c, t, d):
    a, b = q_('woman', 'mulher') - INI_[7], q_('bird', 'pássaro') - INI_[7]; fundo(c, 'areia', t, 1.2); z = 900 * (1 + .015 * t); est(c, 's_sereia', 490, 1390, z); peq(c, L('ANCIENT GREECE', 'GRÉCIA ANTIGA'), X0, 290, t, .1, 66, 800, '#5A1408', 'c', tr=.12, sh=0)
    for t0, s, x, y, x2, y2, al, tx, ty in ((a, L('WOMAN', 'MULHER'), 490 + z * .441, 1390 - z * .855, 890, 505, 'c', 620, 490), (b, L('BIRD', 'PÁSSARO'), 490 - z * .30, 1390 - z * .22, 300, 1430, 'c', 420, 1570)):
        q = expo(pr(t, t0 - .05, .4)); q > 0 and (c.drawCircle(x, y, 15 * q, P(VERM)), c.drawLine(x, y, mix(x, x2, q), mix(y, y2, q), P(VERM, 1, 7))); peq(c, L('half', 'metade'), tx - L(300, 380) if s in ('WOMAN', 'MULHER') else tx - L(330, 0), ty if s in ('WOMAN', 'MULHER', 'BIRD') else ty - 190, t, t0 - .3, 70, 400, '#5A1408' if y < 900 else IVORY, 'c', sh=0 if y < 900 else 1); pal(c, s, tx + (L(90, 120) if s in ('WOMAN', 'MULHER') else 30), ty, L(190, 160), L(600, 460), t, t0, 'c', '#7E1210' if y < 900 else IVORY, sh=.15 if y < 900 else 1)
def s8(c, t, d):
    k = q_('monster', 'monstro') - INI_[8]; fundo(c, 'vinho', t, 1.2); glow(c, 540, 1100, 700, '#EE4420', .4); x = 10 * math.sin(t * 70) * (1 - pr(t, k, .5)) if t > k else 0; est(c, 's_ave', 540 + x, 2190, 1530 * (1 + .05 * pr(t, k, .5)), escuro=.15); shade(c, 't', .7, k=.5); pal(c, L('MONSTER', 'MONSTRO'), X0 + x, 540, 330, 990, t, k, 'c', VERM, 1.3); peq(c, L('a', 'um'), X0, 290, t, 0, 100, 300, al='c')
def s9(c, t, d):
    e = q_('ethiopia', 'etiópia') - INI_[9]; m = q_('same', 'mesma') - INI_[9]; f = q_('different', 'outra') - INI_[9]; cover(c, img('evangelho'), (0, 0, W, H), 1.05 + .03 * t, .5, .15); g = cub(pr(t, m - .3, .5)); fill(c, INK, mix(.25, .72, g)); shade(c, 't', .9, k=.6)
    if t < m - .25: peq(c, L('the only complete copies', 'as únicas cópias completas'), X0, 420, t, .1, L(76, 70), 400, al='c', sh=1, sai=m - .5); pal(c, L('ETHIOPIA', 'ETIÓPIA'), X0, 620, 280, 960, t, e, 'c', foil=True, sh=1.2, sai=m - .5)
    peq(c, L('same line', 'mesma linha'), X0, 560, t, m - .1, 110, 300, al='c', sh=1); t > m and rule(c, 190, 890, 610, pr(t, m, .5), VERM, 10); s = L(('DIFFERENT', 'WORD'), ('OUTRA', 'PALAVRA')); pal(c, s[0], X0, 850, 240, 960, t, f, 'c', sh=1.1); pal(c, s[1], X0, 1090, 330, 960, t, q_('word', 'palavra') - INI_[9], 'c', foil=True, sh=1.1)
def s10(c, t, d):
    fundo(c, 'areia', t, 1.2); q = cub(pr(t, .02, .5)); glow(c, 540, 600, 1000, '#FFE3A8', .55 * q); rays(c, 540, 760, 460, 1500, 96, t, IVORY, .55 * q); s = L('PEACEFUL', 'PACÍFICAS'); text(c, s, X0, 680, fit(s, 420, 900, -.04, 1000) * mix(.9, 1 + .02 * t, q), mix(200, 900, q), '#7E1210', 'c', -.04, a=cl(q * 1.6), sh=.2, shc='#7A3A10', mode='none'); est(c, 'm_ouro', 540, 2130 + 60 * (1 - q), 1380); poeira(c, t, 80, '#FFF3CB', .7)
def s11(c, t, d):
    fundo(c, 'papel', t, 1.15); g = 98; x0 = 540 - 4.5 * g; peq(c, L('in Greek', 'em grego'), X0, 330, t, 0, 86, 300, '#2A0A08', 'c', sh=0); j = cub(pr(t, L(.75, 1.0), .5))
    for S_, k0, y, sx in (('ΣΕΙΡΗΝΑΣ', 0, 640, 1), ('ΕΙΡΗΝΑΙΑΙ', 1, 960, 0)):
        for i, ch in enumerate(S_):
            ig = (1 <= i <= 6) if sx else i <= 5; q = back(pr(t, .05 + i * .035 + .12 * (1 - sx), .3)); X = x0 + (i + k0) * g
            if q <= 0: continue
            ig and j > 0 and c.drawRect(skia.Rect.MakeXYWH(X - g / 2 + 4, y - 150, g - 8, 190), P(GOLD, .8 * j)); text(c, ch, X, y, 148 * cl(q), 700, VERM if j > .4 and not ig else '#2A0A08', 'c', fam='GR', mode='none')
    peq(c, L('sirens', 'sereias'), X0, 455, t, .3, 64, 800, VERM, 'c', sh=0); peq(c, L('peaceful', 'pacíficas'), X0, 1070, t, .45, 64, 800, '#A35A10', 'c', sh=0); k = q_('few', 'poucas') - INI_[11]; q = expo(pr(t, k - .1, .4)); c.drawRect(skia.Rect.MakeXYWH(0, 1190, W * q, 210), P('#7E1210')); s = L('A FEW LETTERS', 'POUCAS LETRAS'); text(c, s, X0, 1335, fit(s, 140, 900, -.02, 960), 900, IVORY, 'c', -.02, p=pr(t, k, .4))
def s12(c, t, d):
    b = PAL_[FR[13]][0] - INI_[12]; y = mix(1920, 960, cub(pr(t, b - .1, .35))); k = q_('monsters', 'monstros') - INI_[12]; r = q_('rest', 'descansem') - INI_[12]
    c.save(); c.clipRect(skia.Rect.MakeWH(W, y)); fundo(c, 'vermelho', t, 1.2); est(c, 's_espelho', 540, mix(1750, 1180, cub(pr(t, b - .1, .35))), 1050, escuro=.35); shade(c, 't', .8, '#2A0604', .42); peq(c, L('one word', 'uma palavra'), X0, 330, t, 0, 86, 300, al='c', sh=1); pal(c, L('MONSTERS', 'MONSTROS'), X0, 560, 280, 970, t, k, 'c', sh=1.2); c.restore()
    if y < H: c.save(); c.clipRect(skia.Rect.MakeLTRB(0, y, W, H)); fundo(c, 'areia', t + 9, 1.2); est(c, 'm_ouro', 540, y + 1230, 760); shade(c, 'b', .4, '#5A2408', .3); peq(c, L('the other', 'a outra'), X0, y + 130, t, b, 80, 400, IVORY, 'c', sh=1); pal(c, L('REST', 'DESCANSO'), X0, y + 370, 300, 940, t, r, 'c', IVORY, 1.1); c.restore(); c.drawLine(0, y, W, y, P(IVORY, .95, 8))
def s13(c, t, d):
    a, b = q_('sirens', 'sereias', 1) - INI_[13], q_('peaceful', 'pacíficas', 1) - INI_[13]; fundo(c, 'brasa', t, 1.2); peq(c, L('So tell me:', 'Então me diz:'), X0, 440, t, 0, 100, 300, al='c', sh=1)
    for y, s, co, ti, t0 in ((700, L('SIRENS', 'SEREIAS'), '#7E1210', '#FBF1DC', a), (1100, L('PEACEFUL', 'PACÍFICAS'), IVORY, '#7E1210', b)):
        q = back(pr(t, t0 - .08, .4))
        if q > 0: c.save(); c.translate(X0, y); c.rotate(-2 if y < 900 else 2); c.scale(q, q); r_ = skia.Rect.MakeXYWH(-440, -145, 880, 290); c.save(); c.translate(0, 22); c.drawRoundRect(r_, 44, 44, P('#2A0806', .55, 0, 26)); c.restore(); c.drawRoundRect(r_, 44, 44, P(co)); text(c, s, 0, 62, fit(s, 190, 900, -.03, 780), 900, ti, 'c', -.03, mode='none'); c.restore()
    text(c, L('or', 'ou'), X0, 925, 84, 600, IVORY, 'c', fam='G', p=pr(t, b - .35, .3)); peq(c, L('comment one word', 'comente uma palavra'), X0, 1350, t, b + .15, 64, 600, FOIL, 'c', sh=1)
def s14(c, t, d):
    u = t - d; g = q_('genesis', 'gênesis') - INI_[14]; r = q_('remember', 'lembra') - INI_[14]; hbg(c, u); fill(c, '#0A0203', .80 * (1 - cub(pr(t, r - .05, d - r)))); q = cub(pr(t, r - .22, .35)); q < 1 and papel(c, 'noe', X0 - 900 * q, 960, 780, 900, -3 - 14 * q + .6 * t, pr(t, -.05, .4), 41, 1.1, .4, .6)
    if q < .9: peq(c, L('the next time you open', 'na próxima vez que você abrir'), X0, 400, t, 0, L(76, 64), 400, al='c', sh=1, sai=r - .25); pal(c, L('GENESIS', 'GÊNESIS'), X0, 900, 210, 760, t, g, 'c', sh=1.2, sai=r - .25); pal(c, '6', X0, 1290, 480, 700, t, q_('six', 'seis') - INI_[14], 'c', foil=True, sh=1.2, sai=r - .25)
    pal(c, L('REMEMBER:', 'LEMBRA:'), X0, 640, 230, 960, t, r, 'c', sh=1.1, sai=d - .16)
C_ = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14]
def frame(k, sf=None):
    t = k / 30; sf = sf or skia.Surface(W, H); c = sf.getCanvas(); c.clear(col(INK)); i = max(x for x in range(len(INI_)) if INI_[x] <= t + 1e-6); nx = INI_[i + 1] if i + 1 < len(INI_) else T
    f = C_[i]; f(c, t - INI_[i], nx - INI_[i]); acabamento(c, 2 * math.pi * t / T / .21, k); u = t - INI_[i]; i and u < .08 and fill(c, '#FFD9A0', .28 * (1 - u / .08)); return sf
if __name__ == '__main__':
    if sys.argv[1] == 's':
        from PIL import Image; ks = [int(float(x) * 30) for x in sys.argv[3:]] or [int(x) for x in np.linspace(0, N - 1, 32)]; n = 8; G = Image.new('RGB', (n * 270, -(-len(ks) // n) * 480))
        for m, k in enumerate(ks): a = frame(k).makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]; G.paste(Image.fromarray(a).resize((270, 480), Image.LANCZOS), (m % n * 270, m // n * 480))
        G.save(sys.argv[2]); print(T, N, [round(x, 2) for x in INI_])
    else:
        a, b, o = int(sys.argv[1]), min(N, int(sys.argv[2])), sys.argv[3]; p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', '1080x1920', '-r', '30', '-i', '-', '-c:v', 'libx264', '-preset', 'fast', '-crf', '17', '-pix_fmt', 'yuv420p', '-threads', '2', o], stdin=subprocess.PIPE); sf = skia.Surface(W, H)
        for k in range(a, b): p.stdin.write(frame(k, sf).makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
        p.stdin.close(); p.wait()
