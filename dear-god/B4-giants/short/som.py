"""B4 · som do Short em laço: final fechado (FECHA): a música resolve em ré maior e se apaga antes do último quadro."""
from somlib import *
w = [[TP.TI[i] + a, TP.TI[i] + b, x] for i in range(N_CENAS) for a, b, x in TP.VOZ[i]['words']]; J = [I[i] for i in range(N_CENAS)] + [T]
def q(i, en_, pt_, n=0):   # instante de uma palavra dentro da cena i
    a = (en_ if lg == 'en' else pt_).lower(); return [TP.TI[i] + x[0] for x in TP.VOZ[i]['words'] if x[2].lower().strip('.,?:').startswith(a)][n]
agua = lambda a, b, k=.12: ad(ruido(max(1.5, b - a), 120, 1700, .16), a, k)
ex = q(11, 'drove', 'expulsou')   # a virada: os três caem
# efeitos
hit(.03, .72); ad(boom(3, 80, 30), .03, .5); hit(q(0, 'killed', 'matou'), .5); hit(q(0, 'giants', 'gigantes'), .62); agua(0, J[1], .13);
for i in range(1, N_CENAS): ad(corte() if i % 2 else papel(), J[i] - .2, .10, rg.uniform(-.4, .4))
hit(K(1), .66); ad(boom(3, 64, 26), K(1), .42); [ad(tique(420), TP.TI[2] + .25 + j * .09, .10) for j in range(8)]; hit(K(2), .45); ad(sobe(.7), K(2, 1) - .72, .13); hit(K(2, 1), .72)
[ad(nm(lp(papel(), 1500)), J[3] + .2 + j * .32, .10, (-.3, .3)[j % 2]) for j in range(9)]; hit(K(3), .46); hit(q(4, 'ten', 'dez'), .5); hit(q(4, 'one', 'uma'), .36); ad(sobe(1.1), K(5) - 1.15, .2); hit(K(5), .92); ad(pedra(2.), K(5) - .2, .2); ad(boom(4, 58, 23), K(5), .55)
carimbo(K(6) + .15); hit(K(6), .4); agua(J[7], q(7, 'mouths', 'boca') - .2, .15); hit(K(7), .5); ad(whoosh(.6, True), q(7, 'mouths', 'boca') - .8, .13); hit(K(7, 1), .5)
hit(q(8, 'moses', 'moisés'), .4); ad(risco(.4), K(8) - .05, .13); hit(K(8), .5); ad(whoosh(.7, False), K(8), .12)
hit(K(9), .72); [ad(pedra(.8), q(9, 'three', 'três') - .1 + j * .1, .13) for j in range(3)]; tiques(J[10] + .1, 22, .055, 1400, .05); hit(K(10), .5)
hit(q(11, 'eighty-five', 'oitenta'), .42); ad(sobe(1.3), ex - 1.3, .2); hit(ex, .92); ad(boom(4.5, 64, 23), ex, .55); [ad(pedra(1.1), ex + .35 + j * .2, .2) for j in range(3)]
for s_, p_ in (('blood', 'sangue'), ('fear', 'medo')): carimbo(q(12, s_, p_)); hit(q(12, s_, p_), .4)
clique = TP.te(13, 0) + .28 + J[13]; gr = q(13, 'hid', 'escondeu'); hit(K(13), .5); ad(tique(900), K(13) - .05, .14); ad(tique(1900), clique, .22); [ad(bell(m, 2.6), clique + .05 + .1 * j, .13) for j, m in enumerate((86, 90))]
hit(q(13, 'grave', 'túmulo'), .5); ad(pedra(1.4), q(13, 'god', 'deus') - .1, .17); fala = TP.TI[13] + TP.VOZ[13]['dur'] - .10; hit(fala, .62); ad(boom(3.2, 64, 25), fala, .46)   # o impacto entra depois da última palavra, para não cobrir o "d" de hid; agua(T - 1.6, T + .5, .08)
musica()
D0 = 2
def pad(a, b, pc, ql, k=.17, br=.4): x = pad_chord(pc, ql, b - a + .5, br); x = x * env_ar(len(x), .12, .7); add(nm(x), a, k)
def os_(a, b, pc, ql, k=1., vel=.85):
    st = T / round(T / .24); j = int(np.ceil(a / st - 1e-6))
    while j * st < b - .05: s = [0, 12, 7, 12, 15 if ql == 'm' else 16, 12, 7, 12][j % 8]; add(nm(bowed(36 + pc + 12 + s - (12 if pc > 7 else 0), st + .05, vel, .55, 0)), j * st, .075 * k * (1.3 if j % 4 == 0 else .8), (-.3, .3)[j % 2]); j += 1
def seg(a, b, seq, k=.17, br=.4, o=1.):
    for i, (pc, ql) in enumerate(seq): x0, x1 = a + (b - a) * i / len(seq), a + (b - a) * (i + 1) / len(seq); pad(x0, x1, pc, ql, k, br); o and os_(x0, x1, pc, ql, o)
seg(0, J[2], [(D0, 'm'), (Bb, 'M')], .18, .5, 1.15); add(nm(choir([50, 57, 62, 65], 2.8)), .03, .15)
seg(J[2], K(2, 1) - .1, [(G_, 'm')], .15, .35, .7); seg(J[3], K(5) - .12, [(G_, 'm'), (Bb, 'M'), (A2, 'M')], .17, .45, 1.1); [add(nm(timpani(mtof(38), .9, .9)), J[3] + .1 + .48 * i, .11) for i in range(int((K(5) - .5 - J[3]) / .48))]
add(nm(strings([50, 57, 62, 65, 74], 2.4, .8)), K(5), .22); add(nm(choir([50, 57, 62, 65, 69], 2.8)), K(5), .22)
seg(J[6] + .1, J[8], [(D0, 'm'), (Bb, 'M'), (A2, 'M')], .15, .4, .85); pad(J[8], K(8) - .1, G_, 'm', .13, .3); add(nm(bowed(50, 2.6, .6, .3)), J[8], .08)
add(nm(choir([57, 62, 66, 69], 2.6)), K(9), .2); seg(J[9] + .1, J[11], [(D0, 'M'), (Bb, 'M')], .17, .45, 1.); seg(J[11], ex - .1, [(G_, 'm'), (A2, 'M')], .18, .5, 1.25)
add(nm(pad_chord(D0, 'M', 3.4, .8)), ex, .30); add(nm(choir([62, 66, 69, 74, 78], 3.2)), ex, .26); add(nm(strings([50, 57, 62, 66, 69], 3., .7)), ex, .18)
seg(J[12], J[13], [(11, 'm'), (G_, 'M')], .14, .35, .8)
# final fechado: sol, lá e o ré maior que resolve e se apaga antes do último quadro
gr = fala; seg(J[13], gr - .05, [(G_, 'M'), (A2, 'M')], .16, .42, .9); pad(gr - .05, T - .5, D0, 'M', .24, .6); add(nm(choir([62, 66, 69, 74], 2.6)), gr, .19); add(nm(strings([50, 57, 62, 66, 69], 2.6, .5)), gr, .15); add(nm(piano(38, 3, .8)), gr, .16); [add(nm(piano(m, 2.4, .5)), gr + .35 + .26 * n, .085, .2 * (-1) ** n) for n, m in enumerate((74, 78, 81, 86))]
mixa()
