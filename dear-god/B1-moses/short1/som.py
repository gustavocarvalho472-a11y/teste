"""B1 · som do Short 1 (o diabo no tribunal): cada lacre que abre é um golpe de martelo; o silêncio vem antes de TRUE e da pergunta. FECHA: resolve em ré maior e se apaga."""
from somlib import *
J = [I[i] for i in range(N_CENAS)] + [T]
w = lambda i, en_, pt_, n=0: W(i, en_, pt_, n)
sino = lambda t, m=74, k=.13, d=3.4: (ad(bell(m, d), t, k), ad(bell(m - 12, d), t, k * .6))
def martelo(t, k=.7): ad(soco(), t, k); ad(hp(lp(N_(.10), 3800), 700) * np.exp(-tt(.10) * 60), t, .30); ad(boom(1.2, 130, 52), t + .01, k * .5)   # o juiz bate
def lacre(t, k=.7): ad(papel(), t - .10, .20); martelo(t + .10, k); ad(tique(1700), t + .12, .10)
hit(.03, .72); ad(boom(3.4, 74, 28), .03, .55); ad(forja(), w(0, 'fought', 'brigou') - .05, .10); hit(K(0, 1) - .1, .80); ad(boom(4, 60, 24), K(0, 1) - .1, .5)
for i in range(1, N_CENAS): ad(corte() if i % 2 else papel(), J[i] - .2, .10, rg.uniform(-.4, .4))
hit(w(1, 'one', 'uma'), .5); riscado(w(1, 'nobody', 'ninguém'), .35, .10); ad(sobe(1.), K(1) - 1., .18); ad(papel(), K(1) - .08, .2); hit(K(1), .82); ad(boom(4, 62, 25), K(1), .5)
[riscado(K(2) - .35 + .07 * j, .16, .09) for j in range(8)]; hit(K(2), .5); f = w(2, 'three', 'três') - .15; [ad(soco(), f + .16 + .13 * j, .45) for j in range(3)]; hit(K(2, 1) - .2, .6)
lacre(J[3] + .1, .8); hit(K(3), .5); ad(ruido(2.4, 90, 500, .5), K(3) - .2, .13); hit(K(3, 1), .85); ad(boom(3.5, 58, 23), K(3, 1), .5)
lacre(J[4] + .1, .8); ad(ruido(2.2, 300, 1500), J[4], .07); carimbo(K(4)); hit(K(4), .62); hit(K(4, 1), .88); sino(K(4, 1), 74, .13); ad(boom(4, 56, 22), K(4, 1), .5)
hit(K(5), .52); ad(sobe(.9), K(5, 1) - .95, .22); lacre(K(5, 1) - .05, .9); ad(boom(4.5, 54, 21), K(5, 1), .6); [ad(ruido(1.5, 60, 300, 3.), K(5, 1), .16)]
ad(whoosh(1.1, True), J[6] + .1, .12); ad(bell(81, 3), J[6] + .2, .06); hit(K(6) - .2, .55); tiques(K(6) + .15, 4, .12, 1300, .10)
ad(forja(), J[7], .16); [hit(t_, k_) for t_, k_ in ((S(7, 0), .55), (w(7, 'rebuke', 'te'), .6), (w(7, 'thee', 'repreenda'), .85))]; ad(boom(4, 64, 26), w(7, 'thee', 'repreenda'), .5)
hit(K(8), .85); ad(boom(4, 56, 22), K(8), .5); hit(K(8, 1) - .25, .5)
hit(K(9) - .25, .45); ad(tique(1100), J[9] + .35, .14); e = S(9, 1); ad(hp(lp(N_(1.6), 9000), 3200) * np.sin(np.pi * tt(1.6) / 1.6) ** 2 * (1 + .6 * np.sin(2 * np.pi * 31 * tt(1.6))), K(9, 1) - 1.1, .10); ad(papel(), K(9, 1) - .05, .18); hit(K(9, 1), .80); ad(boom(3.6, 58, 23), K(9, 1), .5)
clique = TP.te(10, 0) + .28 + J[10]; hit(K(10), .5); ad(tique(900), K(10) - .05, .14); ad(tique(1900), clique, .22); [ad(bell(m, 2.6), clique + .05 + .1 * j, .13) for j, m in enumerate((86, 90))]; ad(papel(), K(10, 1) - .35, .16)
fala = TP.TI[10] + TP.VOZ[10]['dur'] - .10; hit(fala, .62); ad(boom(3.2, 64, 25), fala, .46)
musica()
def pad(a, b, pc, ql, k=.17, br=.4): x = pad_chord(pc, ql, b - a + .5, br); x = x * env_ar(len(x), .12, .7); add(nm(x), a, k)
def os_(a, b, pc, ql, k=1., vel=.85):
    st = T / round(T / .24); j = int(np.ceil(a / st - 1e-6))
    while j * st < b - .05: s = [0, 12, 7, 12, 15 if ql == 'm' else 16, 12, 7, 12][j % 8]; add(nm(bowed(36 + pc + 12 + s - (12 if pc > 7 else 0), st + .05, vel, .55, 0)), j * st, .075 * k * (1.3 if j % 4 == 0 else .8), (-.3, .3)[j % 2]); j += 1
def seg(a, b, seq, k=.17, br=.4, o=1.):
    for i, (pc, ql) in enumerate(seq): x0, x1 = a + (b - a) * i / len(seq), a + (b - a) * (i + 1) / len(seq); pad(x0, x1, pc, ql, k, br); o and os_(x0, x1, pc, ql, o)
seg(0, J[1], [(D, 'm'), (Bb, 'M')], .18, .5, 1.1); add(nm(choir([38, 45, 50, 57], 3.)), K(0, 1) - .1, .20)
seg(J[1], K(1) - .25, [(G_, 'm'), (A2, 'M')], .14, .35, .7); add(nm(strings([50, 57, 62, 65, 74], 2.6, .8)), K(1), .18); seg(K(1) + .1, J[2], [(D, 'm')], .14, .4, 0)
seg(J[2], J[3], [(D, 'm'), (G_, 'm'), (E_, 'm'), (A2, 'M')], .15, .4, 1.); seg(J[3], J[4], [(D, 'm'), (Bb, 'M'), (G_, 'm')], .16, .4, 1.05)
s4 = S(4, 2) - .12; seg(J[4], s4, [(E_, 'm'), (G_, 'm')], .16, .4, 1.05); add(nm(choir([38, 45, 50, 53], 2.6)), K(4, 1), .24); add(nm(strings([50, 53, 57, 62], 2.4, .8)), K(4, 1), .16)
seg(J[5], K(5, 1) - .05, [(Bb, 'M'), (A2, 'M')], .18, .5, 1.3); add(nm(choir([37, 44, 49, 56], 2.6)), K(5, 1), .24)
seg(J[6], J[7], [(G_, 'M'), (E_, 'm'), (A2, 'M')], .15, .45, .9); add(nm(pad_chord(D, 'M', J[8] - J[7] + .4, .8)), J[7], .30); add(nm(choir([57, 62, 66, 69, 74], J[8] - J[7] + .4)), J[7], .24)
pad(J[8] + .1, K(8) - .1, D, 'm', .10, .25); cor(J[8] + .1, J[9], .13, .9); seg(K(8), J[9], [(Bb, 'M'), (A2, 'M')], .13, .35, .5)
seg(J[9], e, [(G_, 'm'), (A2, 'M')], .14, .35, .8); pad(e, K(9, 1) - .05, E_, 'm', .11, .25); add(nm(choir([38, 45, 50, 53], 2.4)), K(9, 1), .18); seg(K(9, 1) + .1, J[10], [(D, 'm')], .13, .35, .7)
g = fala; seg(J[10], g - .05, [(G_, 'M'), (A2, 'M')], .16, .42, .9); pad(g - .05, T - .5, D, 'M', .24, .6); add(nm(choir([62, 66, 69, 74], 2.6)), g, .19); add(nm(strings([50, 57, 62, 66, 69], 2.6, .5)), g, .15); add(nm(piano(38, 3, .8)), g, .16); [add(nm(piano(m, 2.4, .5)), g + .35 + .26 * n, .085, .2 * (-1) ** n) for n, m in enumerate((74, 78, 81, 86))]
mixa(.76, .72, .56)   # a voz da Cartesia tem mais pausa e pico; cama 2 dB mais baixa
