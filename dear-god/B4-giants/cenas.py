"""Uma função por cena: cN(c, t, d) · c = tela, t = segundos desde o corte, d = duração.
Nada de segundo escrito à mão: ts(i, n) = início da frase n, tk(i, k) = palavra-chave k, kw(i, 'en', 'pt') = qualquer palavra."""
from pecas import *

def c0(c, t, d):   # imagem cheia + palavra que cresce
    k = tk(0); video(c, 'v_mar', t, z=1.1 + .03 * t) if t < k - .1 else pint(c, 'diluvio', t - k, 1.12, .03, .5, .4); shade(c, 'b', .85)
    peq(c, L('The', 'O'), 128, 555, t, OFF[0], 84); pal(c, L('FLOOD', 'DILÚVIO'), 120, 850, 330, 1500, t, k, sh=1.2)
    peq(c, L('should have ended them.', 'devia ter acabado com eles.'), 132, 955, t, kw(0, 'should', 'devia'), 72, 400, sh=1)
def c1(c, t, d):   # fala cinética, depois a palavra atrás da estátua
    k = tk(1); f = k - .15
    if t < f: fundo(c, 'noite', t, 1.1); est(c, 'g_barba', 1480, 1300, 1080, escuro=.5); shade(c, 'l', .7); dz(c, t, 1, 0, 130, 330, 118, 1050, ate=f); poeira(c, t); return
    u = t - f; fundo(c, 'vermelho', t, 1.15); s = L('GIANTS', 'GIGANTES'); rays(c, 960, 520, 380, 1250, 84, t, FOIL, .4 * expo(pr(u, 0, .5))); pal(c, s, 960, 430, 420, 1780, t, k, 'c', sh=.8); est(c, 'g_colosso', 960, 1560 + 220 * (1 - expo(pr(u, 0, .8))), 1130 * (1 + .015 * u), corte=.8); poeira(c, t, 60)
def c2(c, t, d): capa(c, t, 1, L('AFTER', 'DEPOIS'), L('THAT', 'DISSO'), L('Genesis 6:4, in four words', 'Gênesis 6:4, em quatro palavras'), 'brasa', '#1A0708', ('m_rosto', 1690, 1240, 980))
def c3(c, t, d):   # número: 12 pontos, 10 apagam
    b = ts(3, 1); k = tk(3); fundo(c, 'areia', t, 1.1); shade(c, 't', .6, '#2A0F08', .5)
    for i in range(12): q = back(pr(t, .1 + i * .05, .35)); off = cub(pr(t, b + .1 + i * .06, .4)) if i >= 2 else 0; q > 0 and c.drawCircle(300 + i * 120, 620, 38 * q, P(mix_cor(GOLD, '#5A2C10', off)))
    peq(c, L('Twelve spies', 'Doze espiões'), 960, 420, t, OFF[3], 120, 700, al='c', sh=1); pal(c, L('SHAKING', 'TREMENDO'), 960 + 5 * math.sin(t * 60) * (t > k), 900, 230, 1500, t, k, 'c', VERM, 1)
def c4(c, t, d):   # citação: as palavras acendem com a voz
    fundo(c, 'papel', t, 1.12); verso(c, t, 4, 0, len(VOZ[4]['words']), 330, 400, 128, 1300); fonte(c, t, L('NUMBERS 13:33', 'NÚMEROS 13:33'), 'B', 330, 930)
def c5(c, t, d):
    b = ts(5, 1) - .1; k = tk(5)
    if t < b: fundo(c, 'vinho', t, 1.1); est(c, 'g_colosso', 1530, 1380, 1100, corte=.8, escuro=.35); shade(c, 'l', .8); dz(c, t, 5, 0, 130, 380, 130, 900, ate=b); poeira(c, t); return
    tela_final(c, t - b, L('Who let the giants back in?', 'Quem deixou os gigantes voltarem?'), 'g_barba')
CENAS = [c0, c1, c2, c3, c4, c5]
