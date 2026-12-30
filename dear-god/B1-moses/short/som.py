"""B1 · som do Short: final fechado (FECHA): a música resolve em ré maior e se apaga antes do último quadro."""
from somlib import *
J = [I[i] for i in range(N_CENAS)] + [T]
def q(i, en_, pt_, n=0):   # instante de uma palavra dentro da cena i
    a = (en_ if lg == 'en' else pt_).lower(); return [TP.TI[i] + x[0] for x in TP.VOZ[i]['words'] if x[2].lower().strip('.,?:').startswith(a)][n]
agua = lambda a, b, k=.12: ad(ruido(max(1.5, b - a), 120, 1700, .16), a, k)
sino = lambda t, m=74, k=.13, d=3.4: (ad(bell(m, d), t, k), ad(bell(m - 12, d), t, k * .6))
# efeitos
hit(.03, .68); ad(boom(3, 80, 30), .03, .5); ad(lp(risco(.7), 1400), q(0, 'buried', 'enterrado') - .2, .14); hit(q(0, 'buried', 'enterrado'), .5); hit(K(0, 1), .82); ad(boom(4, 60, 24), K(0, 1), .5)
for i in range(1, N_CENAS): ad(corte() if i % 2 else papel(), J[i] - .2, .10, rg.uniform(-.4, .4))
ad(tique(900), J[1] + .42, .2); hit(q(1, 'nobody', 'ninguém'), .5); hit(K(1), .62); ad(whoosh(.7, False), K(1) + .05, .12)
ad(sobe(1.), K(2) - 1., .19); hit(K(2), .85); ad(boom(4, 58, 23), K(2), .5); ad(pedra(1.6), K(2) - .1, .16); hit(K(2, 1), .55)
ad(ruido(max(2, J[4] - K(3)), 250, 900, .45), K(3) - .3, .08); hit(K(3), .58); sino(K(4), 69, .15); hit(K(4), .42); sino(K(4, 1), 72, .15); hit(K(4, 1), .42)
ad(whoosh(1., True), q(5, 'beginning', 'começo') - .6, .14); hit(q(5, 'pharaoh', 'faraó'), .5); ad(pedra(1.2), q(5, 'pharaoh', 'faraó') - .3, .16); hit(K(5), .72)
agua(J[6], J[7], .15); hit(K(6), .4); sino(K(6), 74, .13); sino(q(6, 'find', 'achar'), 77, .10)
ad(sobe(1.2), K(7) - 1.2, .17); hit(K(7), .88); ad(boom(4, 62, 24), K(7), .5); hit(K(7, 1), .4)
hit(K(8), .52); ad(sobe(1.6), K(8, 1) - 1.6, .18); hit(K(8, 1), .92); ad(boom(4.5, 60, 24), K(8, 1), .5)
for k_ in (0, 1): carimbo(K(9, k_)); hit(K(9, k_), .42)
clique = TP.te(10, 0) + .28 + J[10]; hit(K(10), .5); ad(tique(900), K(10) - .05, .14); ad(tique(1900), clique, .22); [ad(bell(m, 2.6), clique + .05 + .1 * j, .13) for j, m in enumerate((86, 90))]
fala = TP.TI[10] + TP.VOZ[10]['dur'] - .10; hit(fala, .62); ad(boom(3.2, 64, 25), fala, .46)
musica()
def pad(a, b, pc, ql, k=.17, br=.4): x = pad_chord(pc, ql, b - a + .5, br); x = x * env_ar(len(x), .12, .7); add(nm(x), a, k)
def os_(a, b, pc, ql, k=1., vel=.85):
    st = T / round(T / .24); j = int(np.ceil(a / st - 1e-6))
    while j * st < b - .05: s = [0, 12, 7, 12, 15 if ql == 'm' else 16, 12, 7, 12][j % 8]; add(nm(bowed(36 + pc + 12 + s - (12 if pc > 7 else 0), st + .05, vel, .55, 0)), j * st, .075 * k * (1.3 if j % 4 == 0 else .8), (-.3, .3)[j % 2]); j += 1
def seg(a, b, seq, k=.17, br=.4, o=1.):
    for i, (pc, ql) in enumerate(seq): x0, x1 = a + (b - a) * i / len(seq), a + (b - a) * (i + 1) / len(seq); pad(x0, x1, pc, ql, k, br); o and os_(x0, x1, pc, ql, o)
seg(0, J[1], [(D, 'm'), (Bb, 'M')], .18, .5, 1.); add(nm(choir([50, 57, 62, 65], 2.8)), K(0, 1), .20); seg(J[1], K(2) - .1, [(G_, 'm'), (A2, 'M')], .16, .4, .85)
add(nm(strings([50, 57, 62, 65, 74], 2.6, .8)), K(2), .18); add(nm(choir([38, 45, 50, 57], 3.)), K(2), .22); seg(K(2) + .2, J[3], [(D, 'm'), (G_, 'm')], .15, .4, .9)
seg(J[3], J[5], [(Bb, 'M'), (G_, 'm'), (F_, 'M'), (A2, 'M')], .15, .4, .9); seg(J[5], J[6], [(D, 'm'), (G_, 'm'), (A2, 'M')], .17, .45, 1.1)
seg(J[6], J[7], [(F_, 'M'), (Bb, 'M')], .16, .4, .6); [add(nm(piano(m, 3, .6)), J[6] + .3 + j * .42, .09, .2 * (-1) ** j) for j, m in enumerate((69, 72, 77, 76, 72))]
pad(J[7], K(7) - .05, G_, 'M', .14, .35); add(nm(pad_chord(D, 'M', 3.4, .8)), K(7), .28); add(nm(choir([57, 62, 66, 69, 74], 3.2)), K(7), .24)
seg(J[8], K(8, 1) - .1, [(G_, 'M'), (E_, 'm'), (A2, 'M')], .18, .5, 1.2); add(nm(pad_chord(D, 'M', 3.8, .8)), K(8, 1), .32); add(nm(choir([62, 66, 69, 74, 78], 3.6)), K(8, 1), .28); add(nm(strings([50, 57, 62, 66, 69], 3.4, .7)), K(8, 1), .18)
seg(J[9], J[10], [(B, 'm'), (G_, 'M')], .14, .35, .8)
gr = fala; seg(J[10], gr - .05, [(G_, 'M'), (A2, 'M')], .16, .42, .9); pad(gr - .05, T - .5, D, 'M', .24, .6); add(nm(choir([62, 66, 69, 74], 2.6)), gr, .19); add(nm(strings([50, 57, 62, 66, 69], 2.6, .5)), gr, .15); add(nm(piano(38, 3, .8)), gr, .16); [add(nm(piano(m, 2.4, .5)), gr + .35 + .26 * n, .085, .2 * (-1) ** n) for n, m in enumerate((74, 78, 81, 86))]
mixa()
