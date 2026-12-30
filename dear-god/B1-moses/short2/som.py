"""B1 · som do Short 2 (o túmulo que muda de lugar): a câmera cai com um assobio que desce e sobe com um que sobe; a luz tem um sino, que some quando ela some. FECHA: resolve em ré maior e se apaga."""
from somlib import *
J = [I[i] for i in range(N_CENAS)] + [T]
w = lambda i, en_, pt_, n=0: W(i, en_, pt_, n)
sino = lambda t, m=74, k=.13, d=3.4: (ad(bell(m, d), t, k), ad(bell(m - 12, d), t, k * .6))
def desliza(d, f0, f1): t = tt(d); f = f0 * (f1 / f0) ** (t / d); return (np.sin(2 * np.pi * np.cumsum(f) / SR) * .5 + hp(lp(N_(d), 2600), 500) * .5) * np.sin(np.pi * np.clip(t / d, 0, 1)) ** .8   # a câmera caindo ou subindo
def passos(a, b, p=.23, k=.12):
    j = 0
    while a < b: ad(lp(N_(.13), 900) * np.exp(-tt(.13) * 32), a, k * (1.2 if j % 2 else .85), (-.25, .25)[j % 2]); ad(tique(2300 + 300 * (j % 3)), a + .02, k * .16); a += p; j += 1
vento = lambda a, b, k=.07: ad(ruido(max(1.6, b - a), 200, 1300, .2), a, k)
hit(.03, .72); ad(boom(3.4, 74, 28), .03, .5); vento(0, J[1], .08); hit(K(0, 1) - .1, .55); e0 = S(0, 1); ad(sobe(1.), K(0, 2) - 1.15, .16); hit(K(0, 2) - .15, .80); ad(boom(4, 60, 24), K(0, 2) - .15, .45)
for i in range(1, N_CENAS): ad(corte() if i % 2 else papel(), J[i] - .2, .10, rg.uniform(-.4, .4))
hit(J[1] + .05, .45); sino(J[1] + .1, 69, .10); hit(K(1) - .2, .4); [ad(tique(900 + 90 * j), K(1, 1) - .35 + .09 * j, .12) for j in range(6)]; hit(K(1, 1), .72)
passos(J[2] + .1, w(2, 'climbed', 'subiram') + .5); vento(J[2], K(2), .08); q = S(2, 1) + .15 - K(2); ad(desliza(max(.7, q), 900, 190), K(2) - .05, .16); hit(K(2), .5); hit(S(2, 1) + .05, .7); ad(boom(3.6, 60, 24), S(2, 1) + .05, .45); sino(S(2, 1) + .05, 74, .15); sino(K(2, 1) - .3, 78, .10)
passos(J[3], J[3] + 1.05, .19, .14); b = S(3, 2) - .1; ad(whoosh(.5, False), K(3) - .15, .20); ad(lp(N_(.9), 500) * np.exp(-tt(.9) * 4), K(3) - .08, .14); hit(K(3), .60); ad(desliza(max(.7, K(3, 1) - b), 190, 1000), b, .16); hit(K(3, 1), .85); ad(boom(4, 62, 25), K(3, 1), .5); sino(K(3, 1) - .4, 74, .15); sino(K(3, 1), 81, .10)
ad(whoosh(.7, True), J[4], .16, -.5); ad(whoosh(.7, True), J[4] + .08, .16, .5); passos(J[4] + .05, J[4] + .85, .2, .10); carimbo(K(4) - .2); hit(K(4) - .2, .45); carimbo(K(4, 1) - .45); hit(K(4, 1) - .45, .5); [ad(tique(1500), K(4, 1) - .2 + .16 * j, .10, (-.5, .5)[j % 2]) for j in range(4)]
carimbo(K(5)); hit(K(5), .5); ad(desliza(.6, 700, 260), K(5) + .1, .08, -.5); ad(desliza(.6, 260, 700), K(5) + .1, .08, .5); sino(K(5), 74, .09); sino(K(5) + .12, 80, .09); carimbo(K(5, 1) - .2); hit(K(5, 1) - .2, .78)
carimbo(K(6)); hit(K(6), .5); ad(papel(), J[6] + .1, .16); e6 = S(6, 1); ad(papel(), e6, .18); hit(K(6, 1), .62); sino(K(6, 1), 74, .10)
hit(J[7] + .05, .55); ad(pedra(2.2), J[7] + .1, .16); ad(ruido(2.2, 60, 320, .5), J[7] + .2, .15); hit(K(7), .55); ad(sobe(1.), K(7, 1) - 1., .16); hit(w(7, 'not', 'não'), .55); hit(K(7, 1), .92); ad(boom(4.6, 54, 21), K(7, 1), .6)
hit(K(8), .72); ad(boom(4, 60, 24), K(8), .4); sino(K(8, 1), 69, .10); hit(K(8, 1), .5); hit(K(9) - .3, .42); ad(tique(1100), J[9] + .15, .14)
clique = TP.te(10, 0) + .28 + J[10]; hit(K(10), .5); ad(tique(900), K(10) - .05, .14); ad(tique(1900), clique, .22); [ad(bell(m, 2.6), clique + .05 + .1 * j, .13) for j, m in enumerate((86, 90))]; ad(papel(), K(10, 1) - .35, .16)
fala = TP.TI[10] + TP.VOZ[10]['dur'] - .10; hit(fala, .62); ad(boom(3.2, 64, 25), fala, .46)
musica()
def pad(a, b, pc, ql, k=.17, br=.4): x = pad_chord(pc, ql, b - a + .5, br); x = x * env_ar(len(x), .12, .7); add(nm(x), a, k)
def os_(a, b, pc, ql, k=1., vel=.85):
    st = T / round(T / .24); j = int(np.ceil(a / st - 1e-6))
    while j * st < b - .05: s = [0, 12, 7, 12, 15 if ql == 'm' else 16, 12, 7, 12][j % 8]; add(nm(bowed(36 + pc + 12 + s - (12 if pc > 7 else 0), st + .05, vel, .55, 0)), j * st, .075 * k * (1.3 if j % 4 == 0 else .8), (-.3, .3)[j % 2]); j += 1
def seg(a, b, seq, k=.17, br=.4, o=1.):
    for i, (pc, ql) in enumerate(seq): x0, x1 = a + (b - a) * i / len(seq), a + (b - a) * (i + 1) / len(seq); pad(x0, x1, pc, ql, k, br); o and os_(x0, x1, pc, ql, o)
seg(0, e0, [(D, 'm'), (Bb, 'M')], .17, .5, 1.1); seg(e0, J[1], [(G_, 'm'), (A2, 'M')], .16, .45, 1.); add(nm(choir([38, 45, 50, 57], 2.8)), K(0, 2) - .15, .18)
seg(J[1], J[2], [(F_, 'M'), (Bb, 'M'), (A2, 'M')], .15, .42, .7); seg(J[2], K(2), [(D, 'm'), (G_, 'm')], .15, .42, 1.); add(nm(strings([62, 65, 69, 74], 2.6, .8)), S(2, 1) + .05, .16); seg(S(2, 1) + .1, J[3], [(Bb, 'M')], .15, .45, .8)
seg(J[3], K(3) - .15, [(G_, 'm')], .15, .4, 1.1); pad(K(3) + .15, b, D, 'm', .08, .2); seg(b, K(3, 1), [(A2, 'M')], .15, .4, 1.2); add(nm(strings([57, 62, 65, 69, 74], 2.4, .8)), K(3, 1), .17); seg(K(3, 1) + .1, J[4], [(Bb, 'M')], .14, .45, .8)
seg(J[4], J[5], [(D, 'm'), (G_, 'm'), (E_, 'm'), (A2, 'M')], .15, .4, 1.2); seg(J[5], J[6], [(Bb, 'M'), (A2, 'M')], .16, .45, 1.2); [add(nm(piano(m, 1.6, .6)), K(5, 1) + .1 + .16 * j, .09, .2 * (-1) ** j) for j, m in enumerate((74, 73, 70, 69))]
seg(J[6], e6 - .1, [(F_, 'M'), (G_, 'm')], .13, .35, .5); pad(e6, J[7], A2, 'M', .13, .35); seg(J[7], S(7, 1) - .1, [(D, 'm'), (Bb, 'M')], .17, .45, 1.1); cor(S(7, 1), K(7, 1) + 1.2, .14, .8); add(nm(choir([38, 45, 50, 53], 3.)), K(7, 1), .26); add(nm(strings([50, 53, 57, 62], 2.6, .8)), K(7, 1), .15)
seg(J[8], J[9], [(G_, 'm'), (E_, 'm')], .15, .4, .7); add(nm(choir([57, 62, 65, 69], 2.6)), K(8), .15); seg(J[9], J[10], [(A2, 'M')], .13, .35, .8)
g = fala; seg(J[10], g - .05, [(G_, 'M'), (A2, 'M')], .16, .42, .9); pad(g - .05, T - .5, D, 'M', .24, .6); add(nm(choir([62, 66, 69, 74], 2.6)), g, .19); add(nm(strings([50, 57, 62, 66, 69], 2.6, .5)), g, .15); add(nm(piano(38, 3, .8)), g, .16); [add(nm(piano(m, 2.4, .5)), g + .35 + .26 * n, .085, .2 * (-1) ** n) for n, m in enumerate((74, 78, 81, 86))]
mixa(.76, .72, .56)   # a voz da Cartesia tem mais pausa e pico; cama 2 dB mais baixa
