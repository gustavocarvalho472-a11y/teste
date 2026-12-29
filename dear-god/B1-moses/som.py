"""O som segue o roteiro: K(cena, k) = palavra-chave, S(cena, n) = frase, I[cena] = corte. Efeitos primeiro, música depois."""
from somlib import *
# ── efeitos: o impacto cai NA palavra
cortes(mudas={2, 4}); hit(K(0), .5); ad(boom(4, 66, 28), K(0), .4); ad(ruido(4, 120, 1700, .16), .1, .10)
ad(sobe(1.5), K(1) - 1.5, .16); hit(K(1), .75); capitulo(2)
tiques(I[3] + .1, 12); [ad(tique(900 - 40 * j), S(3, 1) + .2 + j * .06, .05) for j in range(10)]; hit(K(3), .5)
ad(papel(), I[4], .14); hit(K(4), .34); hit(K(5), .5); ad(sobe(1.2), S(5, 1) - 1.2, .16); hit(S(5, 1), .7)
musica()
# ── música: tensão em menor → pulso no capítulo → coração na citação → abre no fim
cama(0, I[2], [(D, m_), (Bb, M_), (G_, m_)], 4, .25, .85); ost(I[1], K(1) - .3, [(D, m_)], .8)
add(nm(pad_chord(D, m_, 5, .6)), I[2], .26); add(nm(choir([50, 57, 62, 65], 4.6)), I[2], .14)
cama(I[3], I[4], [(D, m_), (Bb, M_)], 4, .4); ost(I[3], I[4] - .4, [(D, m_), (Bb, M_)]); cor(I[4], I[5], .16); cama(I[4], I[5], [(G_, m_)], 5, .2, .7)
f = S(5, 1); cama(f, T - 1.8, [(D, m_), (Bb, M_), (F_, M_), (C_, M_)], 4, .45, 1.15); ost(f, T - 2, [(D, m_), (Bb, M_), (F_, M_), (C_, M_)], 1.2); marcha(f, T - 2.2, 38, .16)
mixa()
