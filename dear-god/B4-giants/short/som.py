"""No laço, som que passa do fim cai no começo (mixa cuida disso). Deixe um crescendo morrer exatamente em T: ele explode no primeiro quadro."""
from somlib import *
hit(.03, .7); hit(K(0, 1), .55); ad(sobe(1.5), T - 1.5, .22); ad(cymbal_swell(1.8), T - 1.75, .09); cortes(); hit(K(1), .5); hit(S(2, 0), .45); hit(K(2), .6); hit(K(3), .5); ad(papel(), K(3) + .35, .14); hit(K(3, 1), .45)
musica()
P_ = [(D, m_), (Bb, M_), (G_, m_), (A2, M_)]; cama(0, T, P_, T / 4, .45); ost(0, T - .1, P_, 1.1, T / round(T / .24), T / 4); add(nm(choir([50, 57, 62, 65], 2.6)), .03, .14)
mixa()
