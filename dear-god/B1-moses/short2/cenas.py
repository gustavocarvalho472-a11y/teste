"""B1 · Short 2, o túmulo que muda de lugar (11 cenas), 1080×1920. O que segura: um penhasco só, e a câmera que cai e sobe atrás de uma luz que foge. O fim dissolve no fundo da primeira cena (u = t − d)."""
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
def cartaz(c, x, y, w, t, t0, a=1.):   # o vídeo longo, com botão de play
    q = back(pr(t, t0, .45)); h = w * .5625
    if q <= 0: return
    c.save(); c.translate(x, y); c.scale(q, q); r = skia.Rect.MakeXYWH(-w / 2, -h / 2, w, h); c.drawRoundRect(r.makeOffset(0, 22), 28, 28, P(INK, .65, 0, 26)); c.save(); c.clipRRect(skia.RRect.MakeRectXY(r, 28, 28), True); s = w / 1920; c.scale(s, s); c.translate(-960, -540); c.save(); c.clipRect(skia.Rect.MakeXYWH(0, 0, 1920, 1080)); cover(c, img('f_vermelho'), (0, 0, 1920, 1080), 1.1); c.drawRect(skia.Rect.MakeXYWH(0, 0, 1920, 1080), P('#7E1210', .35)); glow(c, 1100, 420, 900, '#FFB347', .7); est(c, 'x_garra', 1190, 1130, 1130, rot=-5); corpo(c, 960, 985, 1240, 1, 0, .9, False); lamina(c, 760, 180, 800, 11, 1.); c.restore(); c.restore()
    c.drawRoundRect(r, 28, 28, P(IVORY, 1, 7)); u = 1 + .05 * math.sin(t * 5); c.drawCircle(0, 0, 74 * u, P(INK, .62)); c.drawCircle(0, 0, 74 * u, P(IVORY, 1, 6)); p = skia.Path(); p.moveTo(-22, -36); p.lineTo(40, 0); p.lineTo(-22, 36); p.close(); c.drawPath(p, P(IVORY)); c.restore()
def fim(c, t, d, i, fundo_, v0, apoio, tit):   # inscreva-se, o cartaz do vídeo longo e a volta para o primeiro quadro
    k, g = tk(i), tk(i, 1); cl_ = te(i, 0) + .28; sai = d - .95; v = 1 - cub(pr(t, sai, .45)); fundo(c, 'brasa', t, 1.25); escurece(c, .30, '#1A0405'); glow(c, 540, 1000, 800, '#FFB347', .4); poeira(c, t, 40, a=.5)
    if v > 0: c.saveLayerAlpha(None, int(255 * v)); botao(c, X0, 430, 900, t, k - .12, cl_); peq(c, apoio, X0, 660, t, v0, fit(apoio, 70, 500, 0, 940), 500, al='c', sh=1.2); cartaz(c, X0, 990, 860, t, g - .35); [text(c, s, X0, 1330 + 78 * j, fit(s, 64, 900, -.02, 900), 900, FOIL, 'c', -.02, p=pr(t, g + .1 + .12 * j, .4), sh=1.2) for j, s in enumerate(tit)]; c.restore()
    f = cub(pr(t, d - .85, .8)); f > 0 and (c.saveLayerAlpha(None, int(255 * f)), fundo_(c, t - d), c.restore())
CIMA, BAIXO, FUNDO_ = 1330, 3130, 1500   # y do alto do penhasco, y do vale, e quanto a câmera desce
def tumulo(c, x, y, a, t, s=1.):   # a luz que foge
    if a <= 0: return
    f = .92 + .08 * math.sin(t * 9); glow(c, x, y - 70 * s, 420 * s * f, '#FFB347', .85 * a); glow(c, x, y - 70 * s, 170 * s, '#FFFDF2', .6 * a); p = skia.Path(); w, h = 62 * s, 170 * s; p.moveTo(x - w, y); p.lineTo(x - w, y - h * .55); p.cubicTo(x - w, y - h * 1.05, x + w, y - h * 1.05, x + w, y - h * .55); p.lineTo(x + w, y); p.close(); c.drawPath(p, P(FOIL, a, shader=lin((0, y - h), (0, y), [('#FFFDF2', a), ('#FFC23D', a)])))
def romano(c, x, y, h, lado=1, passo=None, alvo=None, ap=0., cor='#060818', lanca=True):   # soldado: elmo com crista vermelha, escudo, lança; alvo = para onde o braço aponta
    if lanca: u = x - .20 * h * lado; c.drawLine(u, y, u, y - 1.22 * h, P(cor, 1, .022 * h)); p = skia.Path(); p.moveTo(u, y - 1.34 * h); p.lineTo(u + .028 * h, y - 1.20 * h); p.lineTo(u - .028 * h, y - 1.20 * h); p.close(); c.drawPath(p, P('#C9D6FF'))
    homem(c, x, y, h, cor, passo=passo, lado=lado, caj=False); hx, hy = x + .012 * h * lado, y - .925 * h; r = skia.Rect.MakeXYWH(hx - .105 * h, hy - .115 * h, .21 * h, .21 * h); c.drawArc(r, 185 if lado > 0 else 235, 120, False, P(VERM, 1, .05 * h)); c.drawArc(skia.Rect.MakeXYWH(hx - .07 * h, hy - .07 * h, .14 * h, .14 * h), 180, 180, False, P('#C98A4A', 1, .022 * h))
    e = skia.Rect.MakeXYWH(x + (.02 if lado > 0 else -.17) * h, y - .66 * h, .15 * h, .34 * h)
    if ap > 0 and alvo: sx, sy = x + .05 * h * lado, y - .74 * h; dx, dy = alvo[0] - sx, alvo[1] - sy; m = math.hypot(dx, dy); k = .52 * h * back(ap); c.drawLine(sx, sy, sx + dx / m * k, sy + dy / m * k, P(cor, 1, .055 * h))
    else: c.drawRoundRect(e, .03 * h, .03 * h, P('#8E1A12')); c.drawRoundRect(e, .03 * h, .03 * h, P('#E0A050', .9, .010 * h)); c.drawCircle(e.centerX(), e.centerY(), .025 * h, P('#E0A050'))
def serra_(c, y, h, sd):   # morros do vale, na altura do mundo (a duna do motor só conhece a tela)
    p = skia.Path(); p.moveTo(-20, BAIXO + 60); [p.lineTo(x, y + 60 * math.sin(x * .004 + sd) + 26 * math.sin(x * .011 + sd * 2)) for x in range(-20, W + 40, 20)]; p.lineTo(W + 20, BAIXO + 60); p.close(); c.drawPath(p, P(h, 1, shader=lin((0, y - 60), (0, BAIXO), [h, '#0B1030'])))
def penhasco(c, t, cy, luz=(0, 0), cima=(), baixo=(), dentro=None):
    """o mundo inteiro numa coluna: céu, soldados na beirada, parede de pedra, vale. cy 0 = alto, FUNDO_ = vale. luz = (alto, vale)"""
    fundo(c, 'indigo', t, 1.25); shade(c, 't', .6, '#050718', .5); c.save(); c.translate(0, -cy * .25); ceu(c, t, 120, 1500, .9); c.restore(); c.save(); c.translate(0, -cy)
    glow(c, 800, BAIXO - 300, 900, '#3F6BE8', .5); [serra_(c, BAIXO - 330 + 130 * j, h, 1.3 + 2.1 * j) for j, h in enumerate(('#22348E', '#18246A'))]
    p = skia.Path(); p.moveTo(-20, CIMA); p.lineTo(505, CIMA - 6); r = np.random.default_rng(8); x = 505
    for j in range(1, 24): y = CIMA + j * 78; x = 500 + 46 * math.sin(j * .9) - 4.2 * j + r.normal(0, 16); p.lineTo(x, y)
    p.lineTo(470, BAIXO + 20); p.lineTo(-20, BAIXO + 20); p.close(); c.save(); c.clipPath(p, True); cover(c, img('f_pedra'), (-20, CIMA - 20, 620, BAIXO + 40), 1.05); c.drawRect(skia.Rect.MakeLTRB(-20, CIMA - 20, 620, BAIXO + 40), P(INK, 1, shader=lin((0, 0), (560, 0), [('#070A26', .94), ('#1B2A70', .72)]), blend=skia.BlendMode.kMultiply)); c.drawRect(skia.Rect.MakeLTRB(-20, CIMA - 20, 620, BAIXO + 40), P('#0A0F38', .45)); [c.drawLine(40 + 60 * (j % 5), CIMA + 90 + j * 74, 300 + 40 * (j % 4), CIMA + 130 + j * 74, P('#03040F', .5, 5)) for j in range(22)]; c.restore(); c.drawPath(p, P('#8FA8FF', .35, 4))
    p = skia.Path(); p.moveTo(-20, H + 4000); p.lineTo(-20, BAIXO); [p.lineTo(x, BAIXO + 10 * math.sin(x * .011)) for x in range(-20, W + 40, 30)]; p.lineTo(W + 20, H + 4000); p.close(); c.drawPath(p, P('#070A22'))
    tumulo(c, 120, CIMA, luz[0], t); tumulo(c, 860, BAIXO + 4, luz[1], t); [romano(c, *a[:3], **a[3]) for a in cima]; [romano(c, *a[:3], **a[3]) for a in baixo]; dentro and dentro(); c.restore()
TOPO = [(130, CIMA, 330), (285, CIMA, 350), (425, CIMA, 335)]; VALE = [(590, BAIXO + 6, 330), (745, BAIXO + 6, 350), (905, BAIXO + 6, 335)]
gr = lambda L_, **k: [(x, y, h, {**dict(lado=1), **k}) for x, y, h in L_]
# ── cenas
def hbg(c, u): penhasco(c, u + 9, 0, (0, 0), gr(TOPO)); glow(c, 300, 1080, 420, '#FFB347', .22); shade(c, 'b', .8, '#04050F', .22); poeira(c, u + 40, 40, a=.4)
def s0(c, t, d):
    e, k, g, z = ts(0, 1) - .1, tk(0), tk(0, 1), tk(0, 2); hbg(c, t)
    if t < e: pal(c, L('ROME', 'ROMA'), X0, 440, 300, 960, t, -.1, 'c', VERM, 1.3); peq(c, L('sent soldiers to find', 'mandou soldados procurar'), X0, 550, t, kw(0, 'sent', 'mandou') - .1, L(80, 70), 500, al='c', sh=1.3); pal(c, L('THE GRAVE', 'O TÚMULO'), X0, L(770, 790), 240, 960, t, g - .1, 'c', foil=True, sh=1.3); peq(c, L('of Moses', 'de Moisés'), X0, L(870, 890), t, kw(0, 'moses', 'moisés') - .1, 90, 600, al='c', sh=1.3); return
    peq(c, L('and what they saw', 'e o que eles viram'), X0, 430, t, e, 84, 500, al='c', sh=1.3); peq(c, L('makes', 'não faz'), X0, 530, t, z - .5, 84, 300, al='c', sh=1.3); pal(c, L('NO SENSE', 'SENTIDO'), X0, 790, 300, 960, t, z - .2, 'c', VERM, 1.3)
def s1(c, t, d):
    k, g = tk(1), tk(1, 1); b = kw(1, 'nobody', 'ninguém') - .1; q = cub(pr(t, 0, 1.4)); fundo(c, 'brasa', t, 1.25); glow(c, 540, 1350, 860, '#FFC46B', .5); rays(c, 540, 1200, 240, 1500, 96, t, FOIL, .3); corpo(c, 540, 1760, 980, 1, t, .8); fig(c, 'x_mao2', mix(1500, 700, q), mix(1180, 1430, q), 1080, rot=mix(8, -3, q)); shade(c, 't', .6, '#2A0604', .5)
    if t < b: pal(c, L('GOD', 'DEUS'), X0, 480, 360, 960, t, -.05, 'c', foil=True, sh=1.3); peq(c, L('buried him Himself', 'mesmo tinha enterrado ele'), X0, 600, t, kw(1, 'buried', 'enterrado') - .2, L(82, 68), 500, al='c', sh=1.3); pal(c, L('IN A VALLEY', 'NUM VALE'), X0, 800, 200, 940, t, k - .2, 'c', sh=1.3); return
    u = pr(t, b, .3); escurece(c, .5 * u, '#1A0405'); peq(c, L('and nobody ever knew', 'e ninguém nunca soube'), X0, 460, t, b, 80, 500, al='c', sh=1.3); pal(c, L('WHERE', 'ONDE'), X0, 760, 340, 960, t, g, 'c', VERM, 1.4)
    for j, (x, y) in enumerate(((170, 1080), (880, 1190), (430, 1290), (690, 1000), (900, 1500), (200, 1500))): p = back(pr(t, g - .35 + .09 * j, .35)); p > 0 and text(c, '?', x, y, (150, 190, 120, 130, 160, 170)[j] * p, 900, FOIL, 'c', a=.85, sh=1.2, mode='none')
def s2(c, t, d):
    k, e, g = tk(2), ts(2, 1) - .1, tk(2, 1); q = cub(pr(t, k - .05, max(.7, e + .25 - k))); a = pr(t, kw(2, 'climbed', 'subiram') - .5, 1.); cy = FUNDO_ * q; penhasco(c, t, cy, (0, pr(t, e - .3, .5)), [(mix(x - 420, x, expo(a)), y, h, dict(lado=1, passo=t * 7 if a < 1 else None)) for x, y, h in TOPO])
    if t < k + .15: shade(c, 't', .4, k=.4); peq(c, L('they climbed the mountain', 'eles subiram no monte'), X0, 420, t, .1, L(70, 78), 500, al='c', sh=1.3); peq(c, L('and looked', 'e olharam para'), X0, 530, t, k - .5, 84, 300, al='c', sh=1.3)
    y = 800 + (320 * pr(t, k + .1, .5)) ; t < e + .1 and pal(c, L('DOWN', 'BAIXO'), X0, y, 340, 960, t, k, 'c', sh=1.4, a=1 - pr(t, e - .2, .3))
    t >= e and (peq(c, L('there it was', 'lá estava ele'), X0, 420, t, e, 96, 500, al='c', sh=1.4), pal(c, L('AT THE BOTTOM', 'NO FUNDO'), X0, 660, 260, 960, t, g - .3, 'c', foil=True, sh=1.4))
def s3(c, t, d):
    a, b, k, g = ts(3, 1) - .1, ts(3, 2) - .1, tk(3), tk(3, 1); m = expo(pr(t, 0, 1.1)); f = 1 - pr(t, k - .1, .18); q = cub(pr(t, b + .05, max(.7, g - b))); lz = pr(t, g - .45, .4)
    penhasco(c, t, FUNDO_ * (1 - q), (lz, f), (), [(mix(x - 700, x - 40, m), y, h, dict(lado=1 if t < b else -1, passo=t * 8 if t < 1. else None, lanca=t < b, alvo=(120, CIMA - 60), ap=pr(t, g - .2, .3))) for x, y, h in VALE])
    if k - .1 < t < k + .9: u = pr(t, k - .1, .9); [c.drawCircle(860 + 150 * u * math.cos(j * .8), 1560 - 260 * u * (.4 + .6 * ((j * 37) % 10) / 10), 26 + 40 * u, P('#C9B48A', .20 * (1 - u), 0, 14)) for j in range(14)]
    if t < b: peq(c, L('they went down', 'eles desceram'), X0, 420, t, 0, 92, 500, al='c', sh=1.4); peq(c, L('and it was', 'e tinha'), X0, 530, t, a + .05, 84, 300, al='c', sh=1.4); pal(c, L('GONE', 'SUMIDO'), X0, 820, 380, 960, t, k, 'c', VERM, 1.4); return
    peq(c, L('now it was up at the', 'agora estava lá em'), X0, 460, t, b + .05, 82, 500, al='c', sh=1.4); pal(c, L('TOP', 'CIMA'), X0, 790, 420, 960, t, g, 'c', foil=True, sh=1.4)
def _duplo(c, t, q, luz, ap):   # tela partida: em cima o alto do penhasco, embaixo o vale
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 0, W, 955)); c.translate(-(1 - q) * W, -400); penhasco(c, t, 0, (luz[0], 0), [(x, CIMA, h, dict(lado=1, lanca=ap <= 0, alvo=(1500, 2300), ap=ap)) for x, h in ((225, 330), (345, 350), (460, 335))]); c.restore()
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 965, W, H)); c.translate((1 - q) * W, 60); penhasco(c, t, FUNDO_, (0, luz[1]), (), [(x, y, h, dict(lado=-1, lanca=ap <= 0, alvo=(100, 1500), ap=ap)) for x, y, h in ((575, BAIXO + 6, 330), (705, BAIXO + 6, 350), (1010, BAIXO + 6, 335))]); c.restore(); c.drawRect(skia.Rect.MakeLTRB(0, 952, W, 968), P(IVORY, q))
def seta(c, a, b, p, h):   # tracejado que anda até a ponta
    if p <= 0: return
    x, y = mix(a[0], b[0], p), mix(a[1], b[1], p); an = math.atan2(b[1] - a[1], b[0] - a[0]); q = skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=13, Color=col(h), StrokeCap=skia.Paint.kRound_Cap); q.setPathEffect(skia.DashPathEffect.Make([34, 30], 0)); c.drawLine(*a, x, y, q); g = skia.Path(); g.moveTo(x + 40 * math.cos(an), y + 40 * math.sin(an)); [g.lineTo(x + 34 * math.cos(an + s), y + 34 * math.sin(an + s)) for s in (2.2, -2.2)]; g.close(); c.drawPath(g, P(h))
def tarj(c, s, y, t, t0, cor, tinta, z=120, rot=0.):   # palavra numa tarja, para ler em cima de tudo
    q = back(pr(t, t0 - .06, .32))
    if q > 0: z = fit(s, z, 900, -.03, 880); w = measure(s, z, 900, -.03) + 70; c.save(); c.translate(X0, y); c.rotate(rot); c.scale(q, q); r = skia.Rect.MakeXYWH(-w / 2, -z * .62, w, z * 1.24); c.drawRoundRect(r.makeOffset(0, 14), 18, 18, P(INK, .6, 0, 18)); c.drawRoundRect(r, 18, 18, P(cor)); text(c, s, 0, z * .36, z, 900, tinta, 'c', -.03, mode='none'); c.restore()
def s4(c, t, d):
    k, g = tk(4), tk(4, 1); q = expo(pr(t, .05, .7)); _duplo(c, t, q, (0, 0), 0); shade(c, 't', .5, k=.25); peq(c, L('so they split into', 'aí se dividiram em'), X0, 300, t, .1, 80, 500, al='c', sh=1.4); tarj(c, L('2 GROUPS', '2 GRUPOS'), 410, t, k - .2, IVORY, '#7E1210', 135); tarj(c, L('AT THE SAME TIME', 'AO MESMO TEMPO'), 960, t, g - .45, VERM, IVORY, 110)
def s5(c, t, d):
    k, g = tk(5), tk(5, 1); ap = pr(t, k - .15, .35); l = pr(t, k - .3, .4); _duplo(c, t, 1, (l, l), ap); shade(c, 't', .5, k=.25); o = cub(pr(t, k + .1, .6)); seta(c, (560, 740), (860, 1430), o, FOIL); seta(c, (520, 1330), (150, 800), o, '#FF7A4A'); z = 7 * max(0, 1 - (t - g) * 3) * (t > g) * math.sin(t * 80); c.save(); c.translate(z, 0); tarj(c, L('POINTING', 'APONTANDO'), 330, t, k, IVORY, '#7E1210', 150, -2); tarj(c, L('AT EACH OTHER', 'UNS PARA OS OUTROS'), 960, t, g - .2, VERM, IVORY, 130, 2); c.restore()
def s6(c, t, d):
    e, k, g = ts(6, 1) - .1, tk(6), tk(6, 1)
    if t < e:
        fundo(c, 'areia', t, 1.25); escurece(c, .1, '#7E1210'); peq(c, L('that’s an old', 'isso é uma'), X0, 380, t, 0, 88, 500, '#2A0A08', 'c', sh=0); carimbo(c, L('LEGEND', 'LENDA'), X0, 620, 200, t, k - .08, -6, '#A5160F')
        if folha(c, 540, 1190, 860, 640, 2, pr(t, .1, .45)):   # as duas palavras da lenda, no lugar trocado: em cima se lê 'embaixo'
            barras(c, 60, 60, 200, 11, 48, '#B99A72', 5, 12, .7); barras(c, 610, 60, 190, 11, 48, '#B99A72', 9, 12, .7); [(heb(c, h, 435, y, 150, 720, cor='#7E1210', p=pr(t, .35 + .25 * j, .7)), text(c, s, 435, y + 66, 44, 700, '#2A0A08', 'c', p=pr(t, .7 + .25 * j, .4))) for j, (h, s, y) in enumerate((('למטה', L('below', 'embaixo'), 210), ('למעלה', L('above', 'em cima'), 470)))]; c.restore()
        peq(c, L('from the Talmud', 'antiga, do Talmude'), X0, 800, t, kw(6, 'talmud', 'talmude') - .3, 76, 600, '#2A0A08', 'c', sh=0); return
    u = t - e; fundo(c, 'noite', t, 1.25); glow(c, 540, 1000, 800, '#E8641E', .4); peq(c, L('but this next part is in the', 'mas o que vem agora está na'), X0, 360, t, e + .05, L(66, 66), 500, al='c', sh=1.3); pal(c, L('BIBLE', 'BÍBLIA'), X0, L(610, 635), L(280, 250), 960, t, g, 'c', foil=True, sh=1.3)
    if folha(c, 540, 1010, 940, 600, 1.5, pr(t, e + .1, .45)):
        text(c, L('JUDE 9', 'JUDAS 9'), 70, 100, 40, 800, VERM, tr=.14); [text(c, s, 70, y, fit(s, 78, 500, 0, 800, 'G'), 500, '#2A0A08', fam='G', mode='none') for s, y in zip(L(('contending with', 'he disputed about', 'the body of Moses'), ('contendia com', 'e disputava', 'o corpo de Moisés')), (200, 400, 500))]; tarja(c, 70, 238, 620, 92, 0.); c.restore()
def s7(c, t, d):
    e, k, g = ts(7, 1) - .1, tk(7), tk(7, 1)
    if t < e:
        q = cub(pr(t, .1, max(1.2, d - .2))); fundo(c, 'vermelho', t, 1.25); escurece(c, .25, '#2A0405'); glow(c, 540, 1300, 900, '#FF9A3C', .5); mao_(c, 560, 2380 - 360 * q, 1080, rot=-4 + 2 * math.sin(t * 1.3)); duna(c, 1640, '#3A0A08', 1.2, 26); tumulo(c, 540, 1660, 1, t, 1.1); duna(c, 1655, '#1A0405', 2.6, 14); shade(c, 't', .6, '#2A0405', .5); pal(c, L('SOMEBODY ELSE', 'OUTRO ALGUÉM'), X0, 440, 230, 970, t, -.05, 'c', sh=1.4); peq(c, L('came for that', 'veio buscar aquele'), X0, 550, t, kw(7, 'came', 'veio') - .1, 84, 500, al='c', sh=1.4); pal(c, L('BODY', 'CORPO'), X0, 840, 360, 960, t, k, 'c', foil=True, sh=1.4); return
    fundo(c, 'noite', t, 1.25); escurece(c, .70, '#050102'); a = pr(t, g, .5); glow(c, 560, 1500, 700, '#E1261C', .55 * a); fig(c, 'x_alcanca', 700, 1640 - 60 * expo(pr(t, e, 1.4)), 1250, .25 + .75 * a, rot=-6); peq(c, L('and he was', 'e ele'), X0, 480, t, e + .05, 92, 300, al='c'); pal(c, L('NOT', 'NÃO ERA'), X0, 730, 280, 900, t, kw(7, 'not', 'não') - .05, 'c', sh=1.3); pal(c, L('HUMAN', 'HUMANO'), X0, 1010, 300, 970, t, g, 'c', VERM, 1.4)
def s8(c, t, d):
    k, g = tk(8), tk(8, 1); q = cub(pr(t, .1, 1.5)); fundo(c, 'noite', t, 1.25); escurece(c, .35, '#050102'); glow(c, 540, 1500, 760, '#FFB347', .6 * (1 - .35 * q)); tumulo(c, 500, 1740, 1, t, 1.5); duna(c, 1735, '#0E0405', 2.2, 12); fig(c, 'x_mao2', mix(1700, 640, q), mix(1300, 1690, q), 1180, rot=mix(8, -2, q)); shade(c, 't', .6, '#050102', .5); peq(c, L('so who was God', 'então de quem Deus'), X0, 380, t, 0, 84, 500, al='c', sh=1.3); L(0, 1) and peq(c, 'estava', X0, 480, t, kw(8, '', 'estava') - .05, 84, 500, al='c', sh=1.3); pal(c, L('HIDING', 'ESCONDENDO'), X0, L(660, 680), 290, 900, t, k, 'c', foil=True, sh=1.4); pal(c, L('MOSES', 'MOISÉS?'), X0, 940, 270, 960, t, g, 'c', sh=1.4); LANG == 'en' and peq(c, 'from?', X0, 1060, t, g + .3, 100, 600, al='c', sh=1.3)
def s9(c, t, d):
    k = tk(9); fundo(c, 'oxido', t + 4, 1.25); escurece(c, .3, '#1A0405'); glow(c, 540, 900, 760, '#FFB347', .4); peq(c, L('tell me in', 'me fala em'), X0, 480, t, 0, 86, 500, al='c', sh=1.3); pal(c, L('ONE WORD', 'UMA PALAVRA'), X0, 730, 240, 960, t, k - .3, 'c', foil=True, sh=1.3); q = back(pr(t, .1, .4))
    if q > 0: c.save(); c.translate(X0, 960); c.scale(q, q); r = skia.Rect.MakeXYWH(-440, -90, 880, 180); c.drawRoundRect(r.makeOffset(0, 18), 90, 90, P(INK, .55, 0, 22)); c.drawRoundRect(r, 90, 90, P(IVORY)); int(t * 2.6) % 2 == 0 and c.drawRoundRect(skia.Rect.MakeXYWH(-360, -48, 12, 96), 6, 6, P('#7E1210')); text(c, L('comment…', 'comente…'), -330, 22, 66, 500, '#B08A6A', mode='none'); c.restore()
def s10(c, t, d): fim(c, t, d, 10, hbg, kw(10, 'find', 'descubra') - .15, L('the answer is in the full video', 'a resposta está no vídeo inteiro'), L(('WHY DID GOD HIDE', 'THE BODY OF MOSES?'), ('POR QUE DEUS ESCONDEU', 'O CORPO DE MOISÉS?')))
CENAS = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10]
