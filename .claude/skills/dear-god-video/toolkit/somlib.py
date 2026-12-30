"""SOM: efeitos, música e mixagem sintetizados aqui, então não existe risco de Content ID.
Ordem num som.py: from somlib import * → efeitos presos às palavras → musica() → camas/ostinatos → mixa()"""
import os, subprocess, numpy as np, soundfile as sf, synth as Y
from synth import *
from scipy.signal import oaconvolve as fftconvolve   # por blocos: mesmo resultado e pouca memória, que um vídeo de 30 min não cabe na FFT inteira
import tempo as TP
# no laço (LACO) sobram 6 s para as caudas do som, que voltam para o começo
SR = 44100; T = TP.FIM; LACO = TP.LACO; TT = T + 6 if LACO else T; Y.setup(TT); lg = TP.LANG; I = TP.INI; SEG = TP.SEG; N_CENAS = TP.N
# instantes no vídeo inteiro: K(cena, nº da palavra-chave) · S(cena, nº da frase) · W(cena, en, pt, ocorrência)
K = lambda i, k=0: I[i] + TP.tk(i, k)
S = lambda i, n: I[i] + TP.ts(i, n)
W = lambda i, en, pt, n=0: I[i] + TP.kw(i, en, pt, n)
rg = np.random.default_rng(5); N_ = lambda d: rg.normal(0, 1, int(d * SR)); tt = lambda d: np.arange(int(d * SR)) / SR
def nm(x, k=1.): return x / (np.abs(x).max() + 1e-9) * k
def ad(x, t, k, pan=0.): add(nm(x), t + T if LACO and t < 0 else t, k, pan)
# ── efeitos
def boom(d=2.6, f0=88, f1=34): t = tt(d); f = f1 + (f0 - f1) * np.exp(-t * 9); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.1) + lp(N_(d), 220) * np.exp(-t * 16) * 1.1
def soco(): return nm(boom(1.5, 120, 42)) + .55 * nm(hp(lp(N_(1.5), 5200), 300) * np.exp(-tt(1.5) * 34))
def papel(): t = tt(.55); return hp(lp(N_(.55), 7600), 900) * (np.exp(-((t - .09) / .05) ** 2) + .7 * np.exp(-((t - .25) / .09) ** 2)) * (1 + .8 * np.sin(t * 190) * rg.random(len(t)))
def risco(d=.6): t = tt(d); return hp(lp(N_(d), 4300), 1300) * np.sin(np.pi * t / d) ** .7 * (1 + .5 * np.sin(2 * np.pi * 23 * t))
def pedra(d=1.5): t = tt(d); return lp(hp(N_(d), 110), 900) * np.sin(np.pi * t / d) * (1 + .9 * lp(N_(d), 26) * 30)
def tique(f=2600): t = tt(.05); return np.sin(2 * np.pi * f * t) * np.exp(-t * 130)
def sobe(d=1.6): t = tt(d); x = N_(d); return (lp(x, 900) + hp(x, 1800) * .4 * (t / d) ** 2) * (t / d) ** 2.6
def corte(): return whoosh(.55, True)
def forja(): t = tt(1.6); return sum(np.sin(2 * np.pi * f * t) * np.exp(-t * d_) * a for f, d_, a in ((1180, 5, 1), (1893, 7, .6), (2741, 9, .5), (4120, 14, .3))) + .8 * hp(N_(1.6), 2500) * np.exp(-t * 60)
def corrente():
    x = np.zeros(int(1.1 * SR)); t = np.arange(2200) / SR
    for k in rg.integers(0, int(1. * SR), 22): x[k:k + 2200] += np.sin(2 * np.pi * rg.uniform(2400, 5200) * t) * np.exp(-t * 70) * rg.uniform(.4, 1)
    return x
def ruido(d, lo, hi, onda=.12): t = tt(d); return hp(lp(N_(d), hi), lo) * (.6 + .4 * np.sin(2 * np.pi * onda * t + 1)) * np.clip(np.minimum(t / .8, (d - t) / 1.2), 0, 1)   # vento, mar, fogo: (200,1400) · (120,1700) · (900,6500)
def hit(t, k=.5): ad(soco(), t - .02 if t > .02 else t, k)
def carimbo(t): ad(boom(.6, 150, 60), t + .02, .34); ad(hp(lp(N_(.12), 5000), 500) * np.exp(-tt(.12) * 45), t + .02, .20)
def riscado(t, d=.35, k=.11): ad(risco(d), t, k)
def capitulo(i): ad(sobe(1.4), I[i] - 1.4, .13); ad(boom(3.2, 74, 30), I[i] + .03, .50); ad(pedra(1.1), I[i] + .05, .07); ad(papel(), I[i] + .25, .10)
def tiques(t, n, passo=.05, f=1500, k=.04): [ad(tique(f + 40 * j), t + j * passo, k, (j % 5 - 2) * .2) for j in range(n)]
def cortes(mudas=()):   # transição discreta em todo corte, menos nas cenas mudas
    for i in range(1, N_CENAS):
        if i not in mudas: ad(corte() if i % 3 else papel(), I[i] - .28, .075, rg.uniform(-.5, .5))
# ── música. acorde = (classe da nota, 'm' ou 'M')
D, Bb, C_, E_, F_, G_, A2, m_, M_ = 2, 10, 0, 4, 5, 7, 9, 'm', 'M'
_fx = None
def musica():
    """fecha a pista de efeitos e abre a de música"""
    global _fx
    _fx = (Y.L.copy(), Y.R.copy()); Y.setup(TT)
def cama(t0, t1, seq, p, br=.35, k=1.):   # acordes longos; p = segundos por acorde; br = brilho
    n = max(1, round((t1 - t0) / p)); p = (t1 - t0) / n
    for j in range(n): pc, q = seq[j % len(seq)]; x = pad_chord(pc, q, p + 1.6, br); add(nm(x * env_ar(len(x), 1.2, 1.6)), t0 + j * p, .17 * k)
def ost(a, b, seq, k=1., st=.25, comp=4, vel=.8, oit=12):   # ostinato de cordas: tensão que anda
    j = 0; t_ = a
    while t_ < b - .3:
        pc, ql = seq[int((t_ - a) // comp) % len(seq)]; s_ = [0, 12, 7, 12, 15 if ql == 'm' else 16, 12, 7, 12][j % 8]; add(nm(bowed(36 + pc % 12 + oit + s_ - (12 if pc % 12 > 7 else 0), st + .05, vel, .5, 0)), t_, .068 * k * (1.25 if j % 8 == 0 else .8), (-.3, .3)[j % 2]); t_ += st; j += 1
def cor(a, b, k=.13, p=1.25):   # coração
    while a < b - 1: add(nm(heartbeat(1.)), a, k); a += p
def pia(a, b, ns, k=.09, vel=.55, d=4.):   # melodia de piano (notas MIDI) espalhada entre a e b
    for j, (m, t_) in enumerate(zip(ns, np.linspace(a, b, len(ns), endpoint=False))): add(nm(piano(m, d, vel)), t_, k, .22 * (-1) ** j)
def marcha(a, b, m=38, k=.17, p=2.):   # tímpano + cordas graves
    while a < b - 1: add(nm(timpani(mtof(m), 1.8, .9)), a, k); add(nm(bowed(m, 1.7, .8, .35)), a, .10); a += p
def coro(t, notas, d=4.6, k=.2): add(nm(choir(list(notas), d)), t, k)
def luz(t, pc=2, d=6., k=.3): add(nm(pad_chord(pc, 'M', d, .7)), t, k); add(nm(choir([60 + pc, 64 + pc, 67 + pc, 72 + pc, 76 + pc], d - .4)), t, k * .8)   # a virada para o maior
# ── mixagem
EQ = 'highpass=f=70,equalizer=f=190:t=q:w=1:g=1.5,equalizer=f=3400:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.6:attack=8:release=140:makeup=1'
r_ = lambda x: 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)
def voz_eq(f, alvo=.135):
    a = np.frombuffer(subprocess.check_output(['ffmpeg', '-nostdin', '-v', 'error', '-i', f, '-ac', '1', '-ar', str(SR), '-af', EQ, '-f', 'f32le', '-']), np.float32).astype(float); return a / (np.sqrt(np.mean(a[np.abs(a) > .01] ** 2)) + 1e-9) * alvo
def salas(): 
    ir = N_(1.1) * np.exp(-tt(1.1) * 7); ir = hp(lp(ir, 5000), 250); ir /= np.sqrt((ir ** 2).sum()); IR = []
    for _ in (0, 1): x = nm(lp(N_(3.), 5200)) * np.exp(-tt(3.) * 2.1); IR.append(x / np.sqrt((x ** 2).sum()))
    return ir, IR
FECHA = bool(getattr(TP.RT, 'FECHA', False))   # Short que termina de verdade: o som se apaga no fim em vez de dar a volta
def mixa(baixa=None, mus=1.05):
    """junta voz + música + efeitos; a música abaixa sozinha sob a voz. Alvo impresso: cama 8 a 10 dB abaixo da voz."""
    baixa = (.62 if LACO else .55) if baixa is None else baixa; mu = (Y.L.copy(), Y.R.copy()); m_ = int(round(T * SR)); n = int(TT * SR); vz = np.zeros(n + SR)
    for i in range(N_CENAS): a = voz_eq(f'{TP.S}voz/{lg}2/{i:03d}.flac'); k = int(TP.TI[i] * SR); vz[k:k + len(a)] += a[:len(vz) - k]
    vz = vz[:n]; volta = lambda x: x[:m_] + np.pad(x[m_:], (0, max(0, 2 * m_ - n)))[:m_] if LACO and not FECHA else x[:m_] if LACO else x   # o que passa do fim cai no começo
    base = np.tile(vz[:m_], 2)[:n] if LACO else vz; sp = lp(np.clip(np.sqrt(lp(base ** 2, 5).clip(0)) / .05, 0, 1), 3).clip(0, 1)[:m_ if LACO else n]; ir, IR = salas(); out = []
    for c in (0, 1):
        m, f = mu[c][:n], _fx[c][:n]; out.append(volta(vz + fftconvolve(vz, ir)[:n] * .06) + volta(m * .8 + fftconvolve(m, IR[c])[:n] * .5) * (1 - baixa * sp) * mus + volta(f * .95 + fftconvolve(f, IR[c])[:n] * .28) * (1 - .25 * sp))
    o = np.stack(out, 1); fo = int(1.2 * SR)
    if FECHA: fo = int(1.1 * SR)
    if not LACO or FECHA: o[-fo:] *= np.linspace(1, 0, fo)[:, None]
    o = np.tanh(o * 1.1) / 1.1; os.makedirs(TP.S + 'seg', exist_ok=True); sf.write(f'{TP.S}seg/mix_{lg}.wav', o, SR); s = sp > .6; vz = vz[:len(o)]; e = o[:, 0] - vz
    print(lg, 'voz', round(r_(vz[s]), 1), 'cama sob a voz', round(r_(e[s]), 1), 'pico', round(np.abs(o).max(), 2), 'dur', round(T, 1)); print('cama por cena (dB):', ' '.join(f"{i}:{r_(e[int(I[i] * SR):int(I.get(i + 1, T) * SR)]):.0f}" for i in range(N_CENAS)))
