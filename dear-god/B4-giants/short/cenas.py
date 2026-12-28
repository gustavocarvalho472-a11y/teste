"""Short vertical 1080×1920, 30 fps. A última cena desenha o MESMO fundo da primeira com u = t − d (relógio negativo): é isso que esconde a emenda."""
from pecas import *
X = 540
def base(c, u): fundo(c, 'vermelho', u + 3, 1.25); glow(c, X, 1180, 760, '#FF9A3C', .5); est(c, 'g_colosso', X, 2180, 1560 * (1 + .012 * u), corte=.8); shade(c, 't', .55, '#2A0604', .55); poeira(c, u + 40, 50, a=.55)
def s0(c, t, d):   # a tese inteira escrita em 1,5 s
    base(c, t); pal(c, L('GIANTS', 'GIGANTES'), X, 470, 330, 980, t, -.1, 'c', sh=1.1); peq(c, L('came back after the', 'voltaram depois do'), X, 590, t, kw(0, 'came', 'voltaram'), 78, 400, al='c', sh=1); pal(c, L('FLOOD', 'DILÚVIO'), X, 810, 260, 960, t, tk(0, 1), 'c', foil=True, sh=1.2)
def s1(c, t, d): fundo(c, 'papel', t, 1.15); verso(c, t, 1, 0, len(VOZ[1]['words']), 130, 700, 190, 840); selo(c, 'B', 130, 1330, pr(t, .3, .4), s=1.5)
def s2(c, t, d):
    k = tk(2); fundo(c, 'noite', t, 1.2); est(c, 'm_rosto', X, 2150, 1450 * (1 + .02 * t), escuro=.45); shade(c, 't', .8, k=.5); pal(c, '4', X, 620, 560, 900, t, OFF[2], 'c', foil=True, sh=1.2, sai=ts(2, 1) - .1); peq(c, L('words', 'palavras'), X, 760, t, OFF[2] + .2, 110, 400, al='c', sh=1, sai=ts(2, 1) - .1)
    peq(c, L('nobody', 'ninguém'), X, 430, t, ts(2, 1), 110, 400, al='c', sh=1); pal(c, L('EXPLAINS', 'EXPLICA'), X, 640, 260, 980, t, k, 'c', VERM, 1.2)
def s3(c, t, d):
    k = tk(3); r = tk(3, 1); base(c, t - d); fill(c, '#0A0203', .78 * (1 - cub(pr(t, r - .05, d - r)))); peq(c, L('open', 'abra'), X, 420, t, 0, 92, 300, al='c', sh=1, sai=r - .2); pal(c, L('NUMBERS', 'NÚMEROS'), X, 680, 230, 960, t, k, 'c', sh=1.1, sai=r - .2); pal(c, '13', X, 1090, 480, 700, t, k + .35, 'c', foil=True, sh=1.2, sai=r - .2)
    pal(c, L('READ IT:', 'LEIA:'), X, 640, 260, 960, t, r, 'c', sh=1.1, sai=d - .16)
CENAS = [s0, s1, s2, s3]
