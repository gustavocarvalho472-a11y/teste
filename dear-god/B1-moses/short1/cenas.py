"""B1 · Short 1, o diabo no tribunal (11 cenas), 1080×1920. O que segura: três acusações lacradas sempre à vista e tarjas que só saem na palavra falada. O fim dissolve no fundo da primeira cena (u = t − d)."""
import os, sys
sys.path.insert(1, os.path.join(os.environ['DGV'], '..'))
from b1 import *
from cenas2 import fig
from cenas3 import folha
X0 = 540
# ── peças
def tarja(c, x, y, w, h, p, cor='#160404'):
    """tarja preta que esconde uma palavra; p 0-1 = quanto já saiu, da esquerda para a direita"""
    if p >= 1: return
    q = w * cub(p); c.drawRoundRect(skia.Rect.MakeXYWH(x + q, y, w - q, h), 10, 10, P(cor))
CH = [L('MINE', 'MEU'), L('MURDERER', 'ASSASSINO'), L('LIAR', 'MENTIROSO')]
def carta_(c, x, y, w, h, n, ab, treme=0., t=0.):
    """uma acusação: fechada com lacre e '?', aberta com a palavra"""
    s = abs(math.cos(math.pi * ab)); c.save(); c.translate(x + treme * math.sin(t * 70), y); c.rotate(treme * .25 * math.sin(t * 53)); c.scale(max(.02, s), 1 + .10 * math.sin(math.pi * ab)); r = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h); c.drawRoundRect(r.makeOffset(0, 14), 20, 20, P(INK, .6, 0, 18))
    if ab < .5:
        c.drawRoundRect(r, 20, 20, P('#4A0C10', 1, shader=lin((0, -h / 2), (0, h / 2), ['#7E1A16', '#35070B']))); c.drawRoundRect(r.makeInset(8, 8), 14, 14, P(FOIL, .35, 3)); k = min(w, h) * .31; c.drawCircle(0, 4, k, P(INK, .5, 0, 8)); c.drawCircle(0, 0, k, P('#E1261C', 1, shader=rad((-k * .3, -k * .4), k * 1.7, ['#FF6A4A', '#D2231A', '#7E0D0C']))); c.drawCircle(0, 0, k * .78, P('#8E120E', .8, 4)); text(c, '?', 0, k * .52, k * 1.5, 900, IVORY, 'c', mode='none')
    else:
        c.drawRoundRect(r, 20, 20, P(IVORY)); z = fit(CH[n], h * .36, 900, -.03, w * .86); text(c, str(n + 1), 0, -h * .13, h * .24, 800, '#C98A4A', 'c', mode='none'); text(c, CH[n], 0, h * .26, z, 900, '#A5160F', 'c', -.03, mode='none')
    c.restore()
def fila(c, t, n, t0, treme=0.):   # as três no alto da tela: o que já abriu e o que falta
    for j in range(3): carta_(c, 200 + 340 * j, 330, 300, 170, j, 1. if j < n else cub(pr(t, t0, .4)) if j == n else 0., treme if j == n and t < t0 + .1 else 0, t)
def cartaz(c, x, y, w, t, t0, a=1.):   # o vídeo longo, com botão de play
    q = back(pr(t, t0, .45)); h = w * .5625
    if q <= 0: return
    c.save(); c.translate(x, y); c.scale(q, q); r = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h); c.drawRoundRect(r.makeOffset(0, 22), 28, 28, P(INK, .65, 0, 26)); c.save(); c.clipRRect(skia.RRect.MakeRectXY(r, 28, 28), True); s = w / 1920; c.scale(s, s); c.translate(-960, -540); c.save(); c.clipRect(skia.Rect.MakeXYWH(0, 0, 1920, 1080)); cover(c, img('f_vermelho'), (0, 0, 1920, 1080), 1.1); c.drawRect(skia.Rect.MakeXYWH(0, 0, 1920, 1080), P('#7E1210', .35)); glow(c, 1100, 420, 900, '#FFB347', .7); est(c, 'x_garra', 1190, 1130, 1130, rot=-5); corpo(c, 960, 985, 1240, 1, 0, .9, False); lamina(c, 760, 180, 800, 11, 1.); c.restore(); c.restore()
    c.drawRoundRect(r, 28, 28, P(IVORY, 1, 7)); u = 1 + .05 * math.sin(t * 5); c.drawCircle(0, 0, 74 * u, P(INK, .62)); c.drawCircle(0, 0, 74 * u, P(IVORY, 1, 6)); p = skia.Path(); p.moveTo(-22, -36); p.lineTo(40, 0); p.lineTo(-22, 36); p.close(); c.drawPath(p, P(IVORY)); c.restore()
def cobra_(c, t, hx, y, luz):   # serpente que rasteja: o corpo passa sempre pela mesma curva, a cabeça puxa
    f = lambda x: y + 105 * math.sin(x * .0088) + 24 * math.sin(x * .021 + 1); P_ = [(hx + s * 1150, f(hx + s * 1150), (30 + 34 * min(1, s * 7)) * (1 - s ** 2.6)) for s in np.linspace(0, 1, 230)]
    for x, v, w in P_[::-1]: c.drawCircle(x, v + 26, w, P(INK, .10, 0, 10))
    for x, v, w in P_[::-1]: c.drawCircle(x, v - 4, w + 3, P('#FFB45C', .25 + .75 * luz))
    for x, v, w in P_[::-1]: c.drawCircle(x, v, w, P(mix_cor('#0C0403', '#8A4A18', luz)))
    for j, (x, v, w) in enumerate(P_[:-14]):
        if j % 9 == 4: c.save(); c.translate(x, v); c.rotate(math.degrees(math.atan2(f(x + 6) - f(x - 6), 12))); p = skia.Path(); p.moveTo(-15, 0); p.lineTo(0, -w * .62); p.lineTo(15, 0); p.lineTo(0, w * .62); p.close(); c.drawPath(p, P(mix_cor('#1A0805', '#F0B85A', luz))); c.restore()
    c.save(); c.translate(hx, f(hx)); c.rotate(math.degrees(math.atan2(f(hx + 20) - f(hx), 20))); g = max(0, math.sin(t * 7)); g > .3 and [c.drawLine(-86, 0, -86 - 58 * g, k * 13 * g, P('#E1261C', 1, 6)) for k in (-1, 1)]
    p = skia.Path(); p.moveTo(30, -34); p.cubicTo(-10, -60, -62, -50, -92, -14); p.quadTo(-100, 0, -92, 14); p.cubicTo(-62, 50, -10, 60, 30, 34); p.close(); c.save(); c.translate(0, -4); c.drawPath(p, P('#FFB45C', .25 + .75 * luz, 7)); c.restore(); c.drawPath(p, P(mix_cor('#0C0403', '#A05A20', luz))); [(c.drawCircle(-46, k * 27, 11, P('#FFD23D')), c.drawOval(skia.Rect.MakeXYWH(-49, k * 27 - 9, 6, 18), P(INK))) for k in (-1, 1)]; c.restore()
def fim(c, t, d, i, fundo_, v0, apoio, tit):   # inscreva-se, o cartaz do vídeo longo e a volta para o primeiro quadro
    k, g = tk(i), tk(i, 1); cl_ = te(i, 0) + .28; sai = d - .95; v = 1 - cub(pr(t, sai, .45)); fundo(c, 'brasa', t, 1.25); escurece(c, .30, '#1A0405'); glow(c, 540, 1000, 800, '#FFB347', .4); poeira(c, t, 40, a=.5)
    if v > 0: c.saveLayerAlpha(None, int(255 * v)); botao(c, X0, 430, 900, t, k - .12, cl_); peq(c, apoio, X0, 660, t, v0, fit(apoio, 70, 500, 0, 940), 500, al='c', sh=1.2); cartaz(c, X0, 990, 860, t, g - .35); [text(c, s, X0, 1330 + 78 * j, fit(s, 64, 900, -.02, 900), 900, FOIL, 'c', -.02, p=pr(t, g + .1 + .12 * j, .4), sh=1.2) for j, s in enumerate(tit)]; c.restore()
    f = cub(pr(t, d - .85, .8)); f > 0 and (c.saveLayerAlpha(None, int(255 * f)), fundo_(c, t - d), c.restore())
# ── cenas
def hbg(c, u):   # o anjo, o corpo e a mão; contínuo na emenda
    fundo(c, 'vermelho', u + 3, 1.25); glow(c, 560, 1250, 820, '#FF9A3C', .55); rays(c, 560, 1200, 200, 1500, 84, u, FOIL, .22); mao_(c, 800, 1690 + 8 * math.sin(u * 1.1), 860, rot=-4 + 1.5 * math.sin(u * .8)); est(c, 'miguel_e', 280, 1660, 760 * (1 + .004 * u)); lamina(c, 560, 1010, 1560, 9, 1., u); shade(c, 'b', .85, '#1A0405', .3); corpo(c, 540, 1790, 1010, 1, u, .6, False); shade(c, 't', .75, '#2A0604', .5); poeira(c, u + 40, 50, a=.6)
def s0(c, t, d):
    k, g = tk(0), tk(0, 1); z = 1 + .10 * (1 - expo(pr(t, 0, .7))); c.save(); c.translate(540, 1300); c.scale(z, z); c.translate(-540, -1300); hbg(c, t); c.restore()
    pal(c, L('THE DEVIL', 'O DIABO'), X0, 440, 240, 970, t, -.1, 'c', sh=1.3); peq(c, L('once fought an angel', 'já brigou com um anjo'), X0, 550, t, kw(0, 'once', 'já') - .1, 76, 500, al='c', sh=1.3); peq(c, L('over a', 'por um'), X0, 640, t, kw(0, 'over', 'por') - .1, 76, 500, al='c', sh=1.3); pal(c, L('DEAD BODY', 'CORPO MORTO'), X0, 850, 240, 970, t, g - .25, 'c', foil=True, sh=1.4)
def s1(c, t, d):
    e, k = ts(1, 1) - .1, tk(1); q = cub(pr(t, e - .1, .8)); fundo(c, 'oxido', t, 1.25); escurece(c, .25 + .35 * q, '#140304'); g = pr(t, k, .5); glow(c, 540, 1700, 700, '#FFB347', .5 * g); est(c, 'moises1', 540, 2330, 1080, escuro=1 - .95 * cub(g)); shade(c, 't', .6, k=.4)
    pal(c, L('ONE LINE', 'UMA LINHA'), X0, 370, 230, 960, t, kw(1, 'one', 'uma') - .05, 'c', sh=1.3, sai=e); peq(c, L('and nobody explains it', 'e ninguém explica'), X0, 480, t, kw(1, 'nobody', 'ninguém') - .1, 72, 400, al='c', fam='G', sh=1.3, sai=e); peq(c, L('the body was', 'o corpo era de'), X0, 400, t, e + .1, 96, 500, al='c', sh=1.3)
    c.save(); z = mix(1, 1.10, q); c.translate(540, 860); c.scale(z, z); c.translate(-540, -860)
    if folha(c, 540, 860, 940, 620, -1.5, 1.):
        text(c, L('JUDE 9', 'JUDAS 9'), 70, 95, 40, 800, VERM, tr=.14); ls = L(('Michael the archangel,', 'contending with the devil,', 'disputed about the body of'), ('o arcanjo Miguel, quando', 'contendia com o diabo,', 'disputava sobre o corpo de'))
        for j, s in enumerate(ls): text(c, s, 70, 180 + 82 * j, fit(s, 74, 500, 0, 800, 'G'), 500, '#2A0A08', fam='G', a=1 - .55 * q, mode='none')
        n = L('MOSES', 'MOISÉS'); z_ = fit(n, 190, 900, -.04, 780); o = pr(t, k - .06, .3); text(c, n, 70, 540, z_, 900, '#B4160F', tr=-.04, a=1 if o > 0 else 0, mode='none'); tarja(c, 60, 390, 800, 172, o)
        c.restore()
    c.restore()
def s2(c, t, d):
    k, g = tk(2), tk(2, 1); f = kw(2, 'three', 'três') - .15
    if t < f:
        q = cub(pr(t, 0, f)); z = 1.5 + .9 * q; cover(c, img('grego_f'), (0, 0, W, H), z, .02, .93); c.drawRect(TUDO, P('#E3A35C', 1, blend=skia.BlendMode.kMultiply)); r = np.random.default_rng(4)
        for j in range(8):   # as anotações vermelhas nascendo na margem
            p = pr(t, k - .35 + .07 * j, .3); y = 1010 + 46 * j; w = 210 + 120 * r.random(); p > 0 and c.drawRoundRect(skia.Rect.MakeXYWH(70, y, w * expo(p), 17), 7, 7, P('#D2231A'))
        shade(c, 't', .92, '#1A0405', .5); shade(c, 'b', .9, '#1A0405', .3); peq(c, L('old notes in the', 'anotações antigas nas'), X0, 340, t, .1, 82, 400, al='c', sh=1.4); pal(c, L('MARGINS', 'MARGENS'), X0, 580, 260, 970, t, k, 'c', VERM, 1.4); peq(c, L('the devil came like a prosecutor', 'o diabo chegou como promotor'), X0, 730, t, kw(2, 'prosecutor', 'promotor') - .5, 60, 500, al='c', fam='G', sh=1.5); return
    u = t - f; fundo(c, 'vinho', t, 1.25); glow(c, 540, 900, 900, '#C2410C', .5); pal(c, L('3 CHARGES', '3 ACUSAÇÕES'), X0, 520, 220, 960, t, g - .25, 'c', sh=1.3)
    for j in range(3): p = back(pr(u, .06 + .13 * j, .4)); p > 0 and (c.save(), c.translate(0, -900 * (1 - p)), carta_(c, 200 + 340 * j, 900, 300, 440, j, 0, 0, t), c.restore())
def s3(c, t, d):
    k, g = tk(3), tk(3, 1); q = cub(pr(t, k - .4, 1.6)); fundo(c, 'oxido', t, 1.25); glow(c, 540, 1500, 800, '#E8641E', .5); corpo(c, 540, 1760, 990, 1, t, .4); fig(c, 'x_alcanca', mix(1500, 700, q), mix(1220, 1480, q), 1300, rot=mix(10, -3, q)); shade(c, 't', .6, k=.35); fila(c, t, 0, .05)
    b = kw(3, 'because', 'porque') - .15; peq(c, L('this', 'este'), X0, 560, t, kw(3, 'this', 'este') - .1, 84, 500, al='c', sh=1.3, sai=b); pal(c, L('BODY', 'CORPO'), X0, 850, 340, 960, t, k, 'c', sh=1.4, sai=b)
    peq(c, L('everything made of matter', 'tudo que é feito de matéria'), X0, 580, t, b + .1, L(66, 64), 500, al='c', sh=1.4); peq(c, L('is', 'é'), X0, 670, t, g - .3, 84, 500, al='c', sh=1.3); pal(c, L('MINE', 'MEU'), X0, 980, 400, 960, t, g, 'c', VERM, 1.5)
def s4(c, t, d):
    e, k, g = ts(4, 2) - .12, tk(4), tk(4, 1)
    if t < e:
        q = cub(pr(t, k - .5, 1.2)); fundo(c, 'areia', t, 1.25); escurece(c, .14, '#7E1210'); glow(c, 540, 1100, 700, '#FFD98A', .4); est(c, 'braco', 560, 1980 - 120 * q, 760, rot=-7, sombra=.6); duna(c, 1610, '#8E2F16', 1.2, 26); duna(c, 1730, '#5A1408', 3.2, 24); shade(c, 't', .55, '#4A0C10', .35); fila(c, t, 1, .05); peq(c, L('this man is a', 'este homem é um'), X0, 580, t, kw(4, 'this', 'este') - .1, 84, 600, '#2A0A08', 'c', sh=0); carimbo(c, L('MURDERER', 'ASSASSINO'), X0, 850, L(150, 140), t, k - .08, -7, '#A5160F'); return
    fundo(c, 'noite', t, 1.25); escurece(c, .72 - .2 * pr(t, g, .3), '#050102'); glow(c, 540, 900, 760, '#FFB347', .5 * pr(t, g, .25)); peq(c, L('and that one was', 'e essa era'), X0, 640, t, e + .1, 88, 300, al='c'); pal(c, L('TRUE', 'VERDADE'), X0, 1000, 400, 970, t, g, 'c', foil=True, sh=1.4)
def s5(c, t, d):
    k, g = tk(5), tk(5, 1); o = pr(t, g - .06, .25); r = pr(t, g, .5); fundo(c, 'vermelho', t, 1.25); cover(c, img('queda_g'), (0, 0, W, H), 1.12 + .02 * t, .5, .5, a=.5); escurece(c, .42 * (1 - .4 * r), '#1A0204'); f = max(0, 1 - (t - g) * 4) if t > g else 0; shade(c, 't', .8, '#1A0204', .45); c.save(); c.translate(12 * f * math.sin(t * 90), 0); fila(c, t, 2, g, 5 * pr(t, .2, .6))
    peq(c, L('he called', 'ele chamou'), X0, 570, t, kw(5, 'he', 'ele') - .1, 84, 500, al='c', sh=1.4); pal(c, L('GOD', 'DEUS'), X0, 870, 340, 960, t, k, 'c', foil=True, sh=1.4); peq(c, L('a', 'de'), X0, 965, t, g - .35, 84, 500, al='c', sh=1.4)
    if o > 0: text(c, CH[2], X0, 1230, fit(CH[2], 330, 900, -.045, 940), 900, IVORY, 'c', -.045, sh=1.4, mode='none')
    q = pr(t, k + .1, .25); q > 0 and tarja(c, 80, 1000, 920, 260, o); c.restore(); escurece(c, .5 * f, '#FFF3CB')
def s6(c, t, d):
    k = tk(6); fundo(c, 'brasa', t, 1.25); glow(c, 540, 1300, 900, '#FFE3A0', .5); rays(c, 540, 1250, 300, 1500, 96, t, '#FFFDF2', .35); est(c, 'miguel_e', 560, 1990, 1080 * (1 + .012 * t)); shade(c, 't', .85, '#1A0405', .5); a = kw(6, 'answered', 'respondeu') - .15; peq(c, L('the angel didn’t defend him', 'o anjo não defendeu Moisés'), X0, 340, t, .05, L(66, 64), 500, al='c', sh=1.4); peq(c, L('he answered with', 'respondeu com'), X0, 440, t, a, 78, 300, al='c', sh=1.4); pal(c, L('4 WORDS', '4 PALAVRAS'), X0, 690, 250, 960, t, k - .25, 'c', sh=1.4)
    for j in range(4): p = expo(pr(t, k + .15 + .12 * j, .3)); p > 0 and c.drawRoundRect(skia.Rect.MakeXYWH(120 + 215 * j, 800, 185 * p, 16), 8, 8, P(FOIL, .55 + .45 * abs(math.sin(t * 5 + j))))
def s7(c, t, d):
    k = tk(7); T = [ts(7, 0), kw(7, 'rebuke', 'te'), kw(7, 'thee', 'repreenda')]; f = max(0, 1 - t * 3); fundo(c, 'areia', t, 1.25); glow(c, 540, 700, 1000, '#FFFDF2', .7); rays(c, 540, 760, 60, 1700, 110, t, '#FFFDF2', .7); est(c, 'miguel_e', 560, 2010, 800, escuro=.25); S_ = L((('THE LORD', 560, 250), ('REBUKE', 850, 300), ('THEE', 1130, 330)), (('O SENHOR', 560, 250), ('TE', 810, 280), ('REPREENDA', 1050, 260)))
    for (s, y, z), t0 in zip(S_, T): pal(c, s, X0, y, z, 960, t, t0 - .05, 'c', '#7E1210', 0)
    escurece(c, .8 * f, '#FFFDF2')
def s8(c, t, d):
    k, g = tk(8), tk(8, 1); fundo(c, 'noite', t, 1.25); escurece(c, .45, '#050102'); q = cub(pr(t, 0, d)); c.save(); z = 1 + .14 * q; c.translate(540, 1640); c.scale(z, z); c.translate(-540, -1640); glow(c, 540, 1560, 620, '#FFB347', .42); corpo(c, 540, 1720, 940, 1, t, .5); fig(c, 'x_alcanca', mix(1500, 900, q), 1510, 900, rot=-14); c.restore(); shade(c, 'r', .5, '#050102', .4)
    peq(c, L('but what does the devil', 'mas o que o diabo'), X0, 400, t, 0, 78, 500, al='c', sh=1.3); pal(c, L('WANT', 'QUER'), X0, 730, 340, 860, t, k, 'c', VERM, 1.4); peq(c, L('with a', 'com um'), X0, 840, t, g - .45, 84, 500, al='c', sh=1.3); pal(c, L('DEAD MAN?', 'HOMEM MORTO?'), X0, 1050, 230, 970, t, L(g - .3, kw(8, 'dead', 'homem') - .05), 'c', sh=1.4)
def s9(c, t, d):
    e, k, g = ts(9, 1) - .12, tk(9), tk(9, 1)
    if t < e:
        fundo(c, 'oxido', t, 1.25); escurece(c, .2, '#1A0405'); glow(c, 540, 900, 760, '#FFB347', .4); peq(c, L('give me your guess', 'me dá o seu palpite'), X0, 480, t, .05, 82, 500, al='c', sh=1.3); pal(c, L('ONE WORD', 'UMA PALAVRA'), X0, 730, 240, 960, t, k - .25, 'c', foil=True, sh=1.3); q = back(pr(t, .3, .4))
        if q > 0: c.save(); c.translate(X0, 960); c.scale(q, q); r = skia.Rect.MakeXYWH(-440, -90, 880, 180); c.drawRoundRect(r.makeOffset(0, 18), 90, 90, P(INK, .55, 0, 22)); c.drawRoundRect(r, 90, 90, P(IVORY)); int(t * 2.6) % 2 == 0 and c.drawRoundRect(skia.Rect.MakeXYWH(-360, -48, 12, 96), 6, 6, P('#7E1210')); text(c, L('comment…', 'comente…'), -330, 22, 66, 500, '#B08A6A', mode='none'); c.restore()
        return
    q = expo(pr(t, g - .9, 1.5)); fundo(c, 'noite', t, 1.25); escurece(c, .35, '#050102'); glow(c, 540, 1250, 760, '#E8641E', .55 * q); cobra_(c, t, mix(1090, 250, cub(pr(t, e, max(1.2, d - e)))), 1240, .10 + .90 * pr(t, g, .5)); shade(c, 't', .6, '#050102', .4); peq(c, L('here’s a hint', 'uma dica'), X0, 380, t, e + .05, 84, 400, al='c', fam='G', sh=1.3); s = L('SNAKE', 'COBRA'); z = fit(s, 300, 900, -.02, 940); o = pr(t, g - .05, .3); x = X0 - measure(s, z, 900, -.02) / 2
    if o > 0: text(c, s, X0, 680, z, 900, FOIL, 'c', -.02, sh=1.4, mode='none')
    p = pr(t, e + .2, .25); p > 0 and (tarja(c, x - 14, 450, measure(s, z, 900, -.02) + 28, 260, o, '#E1261C'), o <= 0 and text(c, '?', X0, 660, 200, 900, IVORY, 'c', mode='none'))
def s10(c, t, d): fim(c, t, d, 10, hbg, kw(10, 'watch', 'ver') - .2, L('the full story is here', 'a história inteira está aqui'), L(('WHY DID GOD HIDE', 'THE BODY OF MOSES?'), ('POR QUE DEUS ESCONDEU', 'O CORPO DE MOISÉS?')))
CENAS = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
