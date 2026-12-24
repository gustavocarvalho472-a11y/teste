"""Trilha + sound design + mixagem de "The Birthday That Split Time".
  python3 music.py [music|sfx|mix]   → /root/xm/music.wav, sfx.wav, mix.wav
Tudo é tocado pelo sintetizador do toolkit (synth.py); as melodias são hinos em domínio público, e cada um tem um papel:
  VENI    "Veni Emmanuel" (séc. XV)        a promessa: Isaías, Maria, o monge
  SILENT  "Stille Nacht" (Gruber, 1818)    o berço. Volta quebrado, em caixinha de música, quando a mão do bebê vira a mão do prego
  CHORAL  "O Sacred Head" (Hassler, 1601)  a cruz. No "berço no centro do tempo", SILENT e CHORAL tocam juntos
  GLORIA  "Angels We Have Heard" (trad.)   o céu que se abre
  KINGS   "We Three Kings" (Hopkins, 1857) os magos e a mirra
  JOY     "Joy to the World" (Mason, 1839) guardado até "The stone is gone"
"""
import json, os, sys, wave
import numpy as np

sys.path.insert(0, os.environ.get("TOOLKIT", "/root/video-ilustracao"))
import synth
from scipy.signal import oaconvolve
from synth import add, pad_chord, choir, piano, bowed, timpani, whoosh, cymbal_swell, bell, heartbeat, lp, hp, SR

WORK = "/root/xm"
tl = json.load(open(os.path.join(WORK, "timeline.json")))
BEATS = tl["beats"]
TOTAL = tl["total"]
C, Cs, D, Eb, E, F, G, A, Bb, B = 0, 1, 2, 3, 4, 5, 7, 9, 10, 11


def st(i):
    return BEATS[i]["start"]


def idx(s):
    """índice do beat cujo texto contém s (o roteiro muda; os números não)."""
    for bt in BEATS:
        if s in bt["text"]:
            return bt["i"]
    raise KeyError(s)


# fronteiras de seção = início dos capítulos
CH = [b["i"] for b in BEATS if b["ch"]]
bounds = [0.0] + [st(i) for i in CH] + [TOTAL]


def pads(t0, t1, prog, clen, bright=0.4, gain=1.0, low=True, choir_g=0.0, breath=0.0):
    t, k = t0, 0
    while t < t1 - 0.5:
        pc, q = prog[k % len(prog)]
        d = min(clen, t1 - t) + 1.6
        add(pad_chord(pc, q, d, bright=bright, gain=gain, low=low), t, 0.5)
        if choir_g:
            b = 48 + pc
            add(choir([b + 12, b + 12 + (3 if q == "m" else 4), b + 19], d, breathy=breath), t, choir_g, pan=0.1)
        t += clen
        k += 1


def piano_line(t0, t1, prog, clen, step, vel=0.45, pan=-0.2, gain=0.7):
    t, k = t0, 0
    while t < t1 - 1:
        pc, q = prog[k % len(prog)]
        synth.arpeggio(pc, q, t, min(clen, t1 - t) - 0.2, step, vel, pan=pan, pattern=[0, 2, 1, 3, 2, 4, 3, 1], gain=gain)
        t += clen
        k += 1


def sparse_piano(t0, t1, notes, every, vel=0.4, gain=0.8):
    t, k = t0, 0
    while t < t1 - 1:
        add(piano(notes[k % len(notes)], 4.0, vel), t, gain, pan=0.2 * ((k % 3) - 1))
        t += every
        k += 1


def tick(t0, t1, every=1.0, gain=0.25):
    n = int(0.05 * SR)
    clk = hp(synth.rng.standard_normal(n), 1800) * np.exp(-np.arange(n) / (0.006 * SR))
    t, k = t0, 0
    while t < t1:
        add(clk * (1.0 if k % 2 == 0 else 0.7), t, gain, pan=0.3 if k % 2 else -0.3)
        t += every
        k += 1


def pulse(t0, t1, every, f0=55, gain=0.35):
    t = t0
    while t < t1:
        add(timpani(f0, 2.0, 0.5), t, gain)
        t += every


def dip(t0, t1, floor=0.06, fade=0.25):
    """silêncio dramático na música (DUCK)."""
    i0, i1 = int(t0 * SR), int(t1 * SR)
    f = int(fade * SR)
    synth.DUCK[i0:i1] = np.minimum(synth.DUCK[i0:i1], floor)
    synth.DUCK[max(0, i0 - f):i0] = np.minimum(synth.DUCK[max(0, i0 - f):i0], np.linspace(1, floor, i0 - max(0, i0 - f)))
    synth.DUCK[i1:i1 + 3 * f] = np.minimum(synth.DUCK[i1:i1 + 3 * f], np.linspace(floor, 1, len(synth.DUCK[i1:i1 + 3 * f])))


DM = [(D, "m"), (Bb, "M"), (G, "m"), (A, "M")]
DARK = [(D, "m"), (C, "M"), (Bb, "M"), (A, "M")]
MYST = [(D, "m"), (Bb, "M"), (C, "M"), (A, "m")]
GRACE = [(F, "M"), (C, "M"), (D, "m"), (Bb, "M")]
HOPE = [(Bb, "M"), (F, "M"), (G, "m"), (Eb, "M"), (Bb, "M"), (F, "M"), (C, "M"), (F, "M")]
EAST = [(D, "m"), (C, "M"), (D, "m"), (G, "m")]
INV = [(D, "m"), (Bb, "M"), (F, "M"), (C, "M")]

# ── hinos (duração em tempos, nota MIDI; None = pausa). Ré menor / Fá maior ──
VENI1 = [(1, 62), (1, 65), (1, 69), (1, 69), (1, 69), (.5, 67), (.5, 70), (.5, 69), (.5, 67), (2, 65)]          # O come, O come, Emmanuel
VENI2 = [(1, 67), (1, 69), (1, 65), (1, 62), (.5, 65), (.5, 67), (1, 64), (.5, 62), (.5, 60), (2, 62)]          # and ransom captive Israel
VENI3 = [(1, 67), (1, 67), (1, 62), (1, 62), (.5, 64), (.5, 65), (1, 64), (.5, 62), (.5, 60), (2, 62)]
REJOICE = [(1, 72), (2, 72), (1, 69), (2, 69), (1, 69), (.5, 67), (.5, 70), (.5, 69), (.5, 67), (2, 65)] + VENI2
VENI = VENI1 + VENI2
SIL_A = [(1.5, 72), (.5, 74), (1, 72), (3, 69)]
SIL_B = [(2, 79), (1, 79), (3, 76), (2, 77), (1, 77), (3, 72)]
SIL_C = [(2, 74), (1, 74), (1.5, 77), (.5, 76), (1, 74)] + SIL_A
SIL_D = [(2, 79), (1, 79), (1.5, 82), (.5, 79), (1, 76), (3, 77), (3, 81), (1.5, 77), (.5, 72), (1, 69), (1.5, 72), (.5, 70), (1, 67), (4, 65)]
SILENT = SIL_A + SIL_A + SIL_B + SIL_C + SIL_C + SIL_D
CHORAL1 = [(1, 69), (1, 74), (1, 72), (1, 70), (1, 69), (2, 67), (2, 69)]
CHORAL2 = [(1, 76), (1, 77), (1, 77), (1, 76), (1, 76), (3, 74)]
CHORAL = CHORAL1 + CHORAL2
GLORIA = [(1.5, 72), (.5, 74), (.5, 72), (.5, 70), (1, 69), (.5, 70), (.5, 72), (.5, 70), (.5, 69), (1, 67), (.5, 69), (.5, 70), (.5, 69), (.5, 67), (1, 65), (1.5, 67), (3, 60),
          (1, 65), (1, 67), (1, 69), (1, 70), (2, 69), (1, 67), (3, 65)]
KINGS = [(2, 69), (1, 67), (2, 65), (1, 62), (1, 64), (1, 65), (1, 64), (3, 62)] * 2
JOY1 = [(2, 77), (1.5, 76), (.5, 74), (3, 72), (1, 70), (2, 69), (2, 67), (3, 65)]
JOY2 = [(1, 72), (3, 74), (1, 74), (3, 76), (1, 76), (4, 77)]
JOY = JOY1 + JOY2


def dur_of(notes):
    return sum(d for d, _ in notes)


def tune(notes, t0, beat, inst="piano", up=0, vel=0.40, gain=0.8, pan=-0.1, until=None, rit=0.0):
    """toca um hino. inst: piano | box (caixinha) | cello | choir | bells. until = para antes desse tempo; rit = desacelera"""
    t = t0
    n = len(notes)
    for k, (d, m) in enumerate(notes):
        bt = beat * (1 + rit * k / n)
        if until is not None and t > until - 0.7:
            break
        if m is not None:
            if inst == "piano":
                add(piano(m + up, max(2.6, d * bt + 1.6), vel), t, gain, pan=pan)
            elif inst == "box":
                add(bell(m + up + 12, 2.8) * vel, t, gain * 0.62, pan=pan)
                add(piano(m + up + 12, 1.6, vel * 0.55), t, gain * 0.5, pan=pan)
            elif inst == "bells":
                add(bell(m + up, 4.0) * vel, t, gain, pan=pan)
            elif inst == "cello":
                add(bowed(m + up - 12, d * bt + 0.35, vel, 0.32, 0.8), t, gain, pan=pan)
            elif inst == "choir":
                add(choir([m + up], d * bt + 0.7), t, gain, pan=pan)
        t += d * bt
    return t


def fit(notes, t0, t1, lo=0.38, hi=1.1):
    """tamanho do tempo para a melodia caber entre t0 e t1"""
    return min(hi, max(lo, (t1 - t0) / dur_of(notes)))


def heaven(t, dur=6.0, g=0.36):
    """quando Deus fala: acorde aberto + coro"""
    add(pad_chord(F, "M", dur, bright=0.62, gain=1.2), t, 0.52)
    add(choir([65, 69, 72, 77], dur), t, g)


def drone(t0, t1, m=26, gain=0.55):
    t = t0
    while t < t1 - 1:
        d = min(24.0, t1 - t)
        add(bowed(m, d + 0.8, 0.9, 0.2, 0.5), t, gain)
        t += d


def tl_(i):
    return BEATS[i]["end"]


def build_music():
    synth.setup(TOTAL)
    s_ = st
    # ── abertura: o relógio (o tempo) · "since what?" no vazio · o monge · a caixinha do berço · título
    tick(0.2, s_(3) - 0.5, 0.5, 0.16)
    drone(0.0, s_(3) - 0.2, 26, 0.55)
    pads(0.0, s_(3), [(D, "m"), (Bb, "M")], 4.5, bright=0.26, gain=0.70)
    pads(s_(4), s_(5) - 0.2, DARK, 4.4, bright=0.24, gain=0.85, choir_g=0.12, breath=0.6)
    pulse(s_(4) + 0.2, s_(5) - 0.8, 2.2, 42, 0.36)
    pads(s_(5) + 0.6, s_(6), [(D, "m"), (Bb, "M")], 4.0, bright=0.28, gain=0.42)
    tune(VENI1, s_(5) + 0.8, 0.62, "cello", vel=0.5, gain=0.50, until=s_(6))
    tune(SIL_A + SIL_A, s_(6) + 0.2, 0.52, "box", vel=0.5, gain=0.62, until=s_(7) + 1.0)
    pads(s_(7), s_(9), MYST, 5.0, bright=0.30, gain=0.60)
    tick(s_(8), s_(9) - 0.6, 1.0, 0.12)
    pads(s_(9), s_(11), [(D, "m"), (C, "M"), (Bb, "M"), (F, "M")], 3.6, bright=0.36, gain=0.62, choir_g=0.10)
    tune(VENI1, s_(9) + 0.3, 0.60, "choir", gain=0.24, until=s_(10))
    pads(s_(11), s_(12) - 0.3, [(Bb, "M"), (F, "M")], 4.5, bright=0.34, gain=0.48)
    sparse_piano(s_(11) + 0.4, s_(12) - 1, [70, 74, 77, 72], 2.2, 0.28)
    add(pad_chord(D, "m", 7.0, bright=0.6, gain=1.35), s_(12), 0.55)
    tune(REJOICE[:4], s_(12) + 0.1, 0.62, "choir", gain=0.34)
    add(timpani(37, 3.0, 0.9), s_(12), 0.5)
    # ── I · a promessa
    drone(s_(13), s_(17) - 0.2, 26, 0.36)
    pads(s_(13), s_(15), DM, 5.0, bright=0.26, gain=0.62)
    pads(s_(15), s_(17), DARK, 4.6, bright=0.22, gain=0.80, choir_g=0.12, breath=0.6)
    pulse(s_(15) + 0.3, s_(16) - 0.4, 2.2, 40, 0.34)
    heaven(s_(17) - 0.1, 6.5, 0.26)
    tune(VENI, s_(19), 0.66, "piano", vel=0.34, gain=0.80, until=s_(20) + 7)
    pads(s_(18) + 1.5, s_(20), [(D, "m"), (Bb, "M")], 5.0, bright=0.28, gain=0.50)
    pads(s_(20), s_(22), GRACE, 4.8, bright=0.38, gain=0.56, choir_g=0.06)
    pads(s_(22), s_(23) - 0.2, EAST, 5.0, bright=0.26, gain=0.62)
    sparse_piano(s_(22) + 0.6, s_(23) - 1, [74, 69, 65, 67], 2.1, 0.28)
    heaven(s_(23) + 0.2, 5.0, 0.24)
    pads(s_(24), s_(25), DARK, 5.0, bright=0.22, gain=0.78, choir_g=0.10, breath=0.6)
    pulse(s_(24) + 0.3, s_(25) - 0.3, 1.6, 40, 0.34)
    pads(s_(26), s_(27), [(F, "M"), (Bb, "M"), (C, "M")], 4.0, bright=0.44, gain=0.60, choir_g=0.10)
    pads(s_(27), s_(28), [(F, "M"), (Bb, "M")], 5.0, bright=0.34, gain=0.42)
    tune([(1, 69), (1, 69), (1, 69), (1, 68), (1, 69), (1, 72), (1, 70), (1, 74), (3, 72)], s_(27) + 0.4, 0.62, "piano", vel=0.34, gain=0.85, until=s_(28))
    pads(s_(28), s_(30), MYST, 5.0, bright=0.30, gain=0.66)
    tune(VENI, s_(28) + 0.4, 0.72, "cello", vel=0.5, gain=0.46, until=s_(30))
    pads(s_(30), bounds[2], [(D, "m"), (A, "M")], 3.0, bright=0.40, gain=0.70, choir_g=0.12)
    # ── II · Isaías: Veni Emmanuel é a voz dele
    pads(s_(31), s_(32), INV, 5.0, bright=0.32, gain=0.55)
    tune(VENI1, s_(31) + 0.6, 0.66, "piano", vel=0.34, gain=0.8, until=s_(32))
    heaven(s_(32) - 0.1, 6.0, 0.30)
    pads(s_(32) + 6.0, s_(33), [(D, "m")], 5.0, bright=0.26, gain=0.56)
    pads(s_(33), s_(36), GRACE, 4.8, bright=0.36, gain=0.54, choir_g=0.06)
    pads(s_(36), s_(37), DM, 4.6, bright=0.26, gain=0.76)
    pulse(s_(36) + 0.2, s_(37) - 0.3, 1.5, 46, 0.32)
    pads(s_(37), s_(39) - 0.5, MYST, 5.0, bright=0.28, gain=0.58)
    heaven(s_(39) - 0.1, 6.5, 0.30)
    tune(REJOICE, s_(40), 0.60, "choir", gain=0.24, until=s_(41) + 1)
    tune(REJOICE, s_(40), 0.60, "piano", vel=0.36, gain=0.7, until=s_(41) + 1)
    pads(s_(40), s_(41), [(F, "M"), (Bb, "M")], 3.6, bright=0.42, gain=0.55)
    pads(s_(41), s_(43), INV, 5.4, bright=0.30, gain=0.52)
    piano_line(s_(41) + 0.8, s_(43) - 0.8, INV, 5.4, 0.46, 0.26, gain=0.48)
    pads(s_(43), s_(44), [(D, "m"), (A, "M")], 4.6, bright=0.22, gain=0.66)
    pads(s_(44), s_(47), HOPE, 4.4, bright=0.46, gain=0.64, choir_g=0.14)
    tune(REJOICE, s_(45), fit(REJOICE, s_(45), s_(47), 0.5, 0.8), "piano", vel=0.40, gain=0.8, until=s_(47))
    pads(s_(47), s_(48), MYST, 5.0, bright=0.30, gain=0.52)
    drone(s_(48), s_(50) - 0.2, 26, 0.34)
    pads(s_(48), s_(50) - 0.2, DARK, 5.0, bright=0.22, gain=0.66)
    tune(CHORAL, s_(48) + 0.5, 0.74, "cello", vel=0.55, gain=0.55, until=s_(50))
    pads(s_(51), s_(53), [(D, "m"), (G, "m"), (Bb, "M"), (A, "M")], 4.6, bright=0.24, gain=0.62)
    sparse_piano(s_(51) + 0.4, s_(53) - 1, [69, 74, 72, 70, 69, 67], 1.9, 0.30)
    pads(s_(53), s_(55), GRACE, 4.8, bright=0.32, gain=0.54)
    tune(CHORAL, s_(53) + 0.4, 0.72, "piano", vel=0.34, gain=0.75, until=s_(55))
    pads(s_(55), s_(57), INV, 5.0, bright=0.28, gain=0.56)
    tick(s_(55) + 0.4, s_(57) - 0.4, 1.0, 0.12)
    piano_line(s_(56), s_(57) - 0.6, INV, 5.0, 0.42, 0.26, gain=0.45)
    pads(s_(57), bounds[3], MYST, 5.0, bright=0.36, gain=0.66, choir_g=0.12)
    tune(VENI, s_(57) + 0.6, 0.62, "choir", gain=0.22, until=bounds[3])
    # ── III · silêncio de 400 anos → Roma
    drone(s_(59) + 1.5, s_(61) - 0.4, 38, 0.18)
    sparse_piano(s_(59) + 1.6, s_(61) - 1.0, [62, 69, 65, 60, 57], 3.4, 0.24)
    tick(s_(60), s_(61) - 0.4, 1.0, 0.14)
    MARCH = [(D, "m"), (C, "M"), (Bb, "M"), (C, "M")]
    pads(s_(61), s_(63) - 0.2, MARCH, 4.4, bright=0.34, gain=0.76, choir_g=0.10)
    pulse(s_(61) + 0.1, s_(63) - 0.4, 1.1, 50, 0.26)
    pads(s_(64), s_(66), DM, 5.0, bright=0.28, gain=0.62)
    tick(s_(64), s_(66) - 0.4, 0.5, 0.10)
    pads(s_(66), s_(68) - 0.4, [(D, "M"), (G, "M"), (A, "M"), (D, "M")], 3.4, bright=0.50, gain=0.66, choir_g=0.12)
    pads(s_(69), s_(71), MARCH, 4.6, bright=0.26, gain=0.60)
    pulse(s_(69) + 0.2, s_(71) - 0.4, 1.5, 46, 0.22)
    pads(s_(71), s_(72), [(Bb, "M")], 5.0, bright=0.32, gain=0.46)
    heaven(s_(72) - 0.1, 7.0, 0.30)
    tune(VENI1, s_(72) + 0.5, 0.70, "piano", vel=0.36, gain=0.75, until=bounds[4])
    # ── IV · Maria e José
    pads(s_(73) + 1, s_(75), GRACE, 5.2, bright=0.34, gain=0.48)
    sparse_piano(s_(73) + 1.4, s_(75) - 0.8, [69, 72, 77, 76, 74, 72], 1.7, 0.30)
    heaven(s_(75) - 0.1, 5.5, 0.24)
    pads(s_(76) + 1, s_(80) - 0.3, HOPE, 4.8, bright=0.40, gain=0.54, choir_g=0.08)
    tune(VENI, s_(79), 0.62, "piano", vel=0.34, gain=0.78, until=s_(80))
    pads(s_(80), s_(82), DM, 5.0, bright=0.24, gain=0.62)
    sparse_piano(s_(80) + 1, s_(82) - 1, [74, 72, 69, 65, 64], 2.2, 0.28)
    pads(s_(82), s_(83) - 0.2, [(Bb, "M"), (C, "M")], 4.0, bright=0.34, gain=0.50)
    add(bowed(62, tl_(83) - s_(83) - 0.2, 0.35, 0.3, 0.4), s_(83), 0.20)               # o céu prende a respiração: uma nota só
    heaven(s_(84) + 0.1, 6.5, 0.32)
    tune(SIL_A + SIL_A, s_(84) + 0.8, 0.55, "piano", vel=0.38, gain=0.8, until=s_(85))
    pads(s_(85), s_(85) + 5, [(D, "m")], 5.0, bright=0.22, gain=0.66)
    pads(s_(85) + 5, s_(86), [(F, "M"), (Bb, "M")], 4.0, bright=0.42, gain=0.58, choir_g=0.08)
    pads(s_(86), s_(88), DM, 5.0, bright=0.24, gain=0.58)
    sparse_piano(s_(86) + 0.6, s_(88) - 1, [65, 69, 74, 72, 70, 69], 2.0, 0.28)
    pads(s_(88), s_(89), MYST, 4.6, bright=0.30, gain=0.50, choir_g=0.08)
    heaven(s_(89) - 0.1, 7.0, 0.32)
    pads(s_(91), bounds[5], [(D, "m"), (Bb, "M")], 3.2, bright=0.30, gain=0.60)
    # ── V · Belém: estrada → porta fechada → choro → Stille Nacht inteiro
    pads(s_(92), s_(94), EAST, 5.0, bright=0.26, gain=0.60)
    pulse(s_(92) + 0.8, s_(93) - 0.4, 1.25, 50, 0.16)
    sparse_piano(s_(92) + 1, s_(94) - 0.6, [74, 77, 76, 72, 69], 1.9, 0.26)
    pads(s_(94), s_(96) - 0.3, [(D, "m"), (Bb, "M")], 4.4, bright=0.24, gain=0.52)
    k0 = s_(97) + 0.3
    bt = fit(SILENT, k0, s_(103), 0.42, 0.62)
    tune(SILENT, k0, bt, "box", vel=0.46, gain=0.52, until=s_(103))
    tune(SILENT, k0, bt, "piano", up=-12, vel=0.30, gain=0.50, until=s_(103), pan=0.15)
    pads(s_(99), s_(103), [(F, "M"), (F, "M"), (C, "M"), (F, "M")], bt * 6, bright=0.34, gain=0.40, choir_g=0.09)
    for k, m in enumerate((69, 65, 62)):                                               # pano, pedra, emprestado
        add(piano(m, 4.0, 0.42), s_(103) + 0.05 + k * 0.85, 0.8)
    pads(s_(104), s_(105), MYST, 5.0, bright=0.26, gain=0.48)
    heaven(s_(105) - 0.1, 6.0, 0.34)
    pads(s_(106), s_(107), HOPE, 4.0, bright=0.48, gain=0.60, choir_g=0.14)
    pads(s_(107), s_(109) - 0.2, INV, 4.0, bright=0.32, gain=0.56)
    tune(GLORIA, s_(109), 0.50, "choir", gain=0.42, until=s_(110) + 3.0)
    tune(GLORIA, s_(109), 0.50, "bells", vel=0.5, gain=0.40, until=s_(110) + 3.0)
    pads(s_(109), s_(110) + 1, [(F, "M"), (C, "M"), (Bb, "M"), (F, "M")], 2.0, bright=0.60, gain=0.85, choir_g=0.12)
    pads(s_(110) + 1, s_(114), EAST, 5.0, bright=0.28, gain=0.56)
    tune(KINGS, s_(110) + 1.6, 0.44, "cello", vel=0.5, gain=0.46, until=s_(112))
    tune(KINGS, s_(112) + 0.8, 0.62, "piano", vel=0.32, gain=0.75, until=s_(114), rit=0.25)
    pads(s_(114), s_(116), DARK, 4.6, bright=0.24, gain=0.82, choir_g=0.12, breath=0.6)
    pulse(s_(114) + 0.2, s_(116) - 0.6, 1.4, 42, 0.36)
    pads(s_(116), s_(117), GRACE, 5.0, bright=0.30, gain=0.46)
    tune(CHORAL1, s_(117), 0.70, "cello", vel=0.6, gain=0.60, until=bounds[6])
    drone(s_(117), bounds[6] - 0.3, 26, 0.36)
    # ── VI · que dia foi? investigação → o mundo inteiro → trégua de 1914
    tick(s_(118) + 0.2, s_(119), 1.0, 0.14)
    pads(s_(119), s_(124), INV, 5.4, bright=0.30, gain=0.50)
    piano_line(s_(119) + 0.8, s_(123) - 0.6, INV, 5.4, 0.48, 0.26, gain=0.48)
    tick(s_(120), s_(123), 1.0, 0.10)
    pads(s_(124), s_(126) - 0.2, GRACE, 5.0, bright=0.36, gain=0.50)
    heaven(s_(125), 5.0, 0.22)
    pads(s_(127), s_(131), HOPE, 4.8, bright=0.42, gain=0.60, choir_g=0.10)
    piano_line(s_(127) + 0.4, s_(131) - 0.6, HOPE, 4.8, 0.40, 0.28, gain=0.46)
    pads(s_(131), s_(132) - 0.2, MYST, 5.0, bright=0.28, gain=0.52)
    pads(s_(133), s_(135), DM, 5.0, bright=0.30, gain=0.58)
    tick(s_(133), s_(135) - 0.4, 0.5, 0.10)
    k0 = s_(135) + 3.2
    tune(SILENT, k0, 0.60, "choir", gain=0.30, until=s_(137) - 0.2)
    tune(SILENT, k0, 0.60, "piano", up=-12, vel=0.30, gain=0.55, until=s_(137) - 0.2)
    pads(s_(137), bounds[7], MYST, 5.0, bright=0.28, gain=0.56)
    # ── VII · o cordeiro: oficina → rio → Nazaré → "He lives it" → João 3:16
    pads(s_(138), s_(141) - 0.2, GRACE, 5.4, bright=0.34, gain=0.46)
    sparse_piano(s_(138) + 0.8, s_(141) - 0.6, [72, 69, 74, 77, 76, 72], 2.4, 0.28)
    heaven(s_(141) - 0.1, 6.0, 0.34)
    pads(s_(142) + 0.4, s_(143), [(D, "m")], 5.0, bright=0.26, gain=0.50)
    pads(s_(143), s_(145), INV, 5.0, bright=0.30, gain=0.54)
    tune(VENI, s_(143) + 0.8, 0.66, "piano", vel=0.32, gain=0.75, until=s_(145))
    add(bowed(62, s_(146) - s_(145) - 0.6, 0.35, 0.3, 0.4), s_(145), 0.22)
    heaven(s_(146), 5.0, 0.36)
    pads(s_(147), s_(152), HOPE, 4.2, bright=0.44, gain=0.64, choir_g=0.10)
    piano_line(s_(147), s_(152) - 0.4, HOPE, 4.2, 0.35, 0.30, gain=0.50)
    pads(s_(152), s_(153), [(D, "m"), (Bb, "M")], 4.6, bright=0.26, gain=0.52)
    pads(s_(153), s_(154), MYST, 5.0, bright=0.26, gain=0.48)
    heaven(s_(154) - 0.1, 6.4, 0.30)
    add(choir([70, 74, 77, 82], 6.5), s_(155), 0.30)
    add(pad_chord(Bb, "M", 4.0, bright=0.55, gain=1.0), s_(155), 0.5)
    add(pad_chord(F, "M", 5.0, bright=0.55, gain=1.0), s_(155) + 3.6, 0.5)
    pads(s_(156), s_(158), [(F, "M"), (C, "M")], 4.6, bright=0.36, gain=0.44)
    tune(SIL_A + SIL_A + SIL_B, s_(156) + 0.4, 0.52, "box", vel=0.42, gain=0.52, until=s_(158))
    pads(s_(158), bounds[8], [(D, "m"), (A, "M")], 3.4, bright=0.22, gain=0.76)
    # ── VIII · a última noite
    pads(s_(159), s_(161), EAST, 5.2, bright=0.24, gain=0.60)
    pulse(s_(159) + 0.6, s_(160) - 0.4, 2.4, 42, 0.24)
    pads(s_(161), s_(165), GRACE, 5.4, bright=0.28, gain=0.48)
    tune(CHORAL, s_(161) + 0.6, 0.86, "piano", vel=0.32, gain=0.78, until=s_(165))
    drone(s_(165), s_(171), 26, 0.42)
    pads(s_(165), s_(169), DARK, 5.6, bright=0.20, gain=0.56)
    sparse_piano(s_(166), s_(169) - 0.6, [62, 60, 57, 58], 3.6, 0.24)
    tune(CHORAL1, s_(169) + 0.6, 0.80, "cello", vel=0.55, gain=0.52, until=s_(171))
    pads(s_(171), s_(172) - 0.2, [(Bb, "M"), (F, "M")], 4.2, bright=0.30, gain=0.46)
    tune(SIL_A, s_(171) + 0.4, 0.62, "piano", vel=0.32, gain=0.75, until=s_(172))
    pads(s_(172), bounds[9], DARK, 3.6, bright=0.26, gain=0.92, choir_g=0.14, breath=0.6)
    pulse(s_(172) + 0.1, bounds[9] - 0.4, 0.95, 44, 0.36)
    # ── IX · a cruz: O Sacred Head
    pads(s_(173), s_(176), DM, 5.0, bright=0.22, gain=0.66)
    tick(s_(173) + 0.4, s_(174), 1.0, 0.10)
    pulse(s_(175), s_(176) - 0.3, 1.8, 40, 0.38)
    tune(CHORAL, s_(176) + 0.2, fit(CHORAL, s_(176), s_(179), 0.6, 0.9), "cello", vel=0.6, gain=0.62, until=s_(179))
    pads(s_(176), s_(179), DARK, 5.0, bright=0.22, gain=0.70, choir_g=0.08, breath=0.6)
    drone(s_(179), s_(182) - 0.2, 24, 0.50)
    pads(s_(179), s_(182) - 0.3, [(D, "m"), (Bb, "M")], 5.6, bright=0.18, gain=0.62)
    tune([(1.5, 72), (.5, 74), (1, 72), (3, 69), (1.5, 72), (.5, 74), (1.6, 72)], s_(182) + 0.2, 0.62, "box", vel=0.40, gain=0.62, until=s_(183) + 0.6, rit=0.7)   # a caixinha quebra
    drone(s_(183) + 1.6, s_(187), 26, 0.40)
    pads(s_(184), s_(187), DARK, 4.8, bright=0.20, gain=0.62)
    pads(s_(187), s_(190), [(D, "m"), (Bb, "M"), (F, "M"), (C, "M")], 5.4, bright=0.26, gain=0.60)
    tune(CHORAL, s_(187) + 0.4, 0.88, "piano", vel=0.34, gain=0.80, until=s_(190))
    pads(s_(190), s_(191), DM, 5.0, bright=0.22, gain=0.56)
    pads(s_(191), s_(194), GRACE, 4.6, bright=0.34, gain=0.56, choir_g=0.08)
    heaven(s_(192), 5.0, 0.30)
    pads(s_(194), s_(195), [(D, "m"), (G, "m")], 4.4, bright=0.22, gain=0.60)
    tune(SIL_A, s_(194) + 0.6, 0.80, "cello", vel=0.45, gain=0.46, until=s_(195))
    pads(s_(195), s_(196) - 0.2, DARK, 3.6, bright=0.20, gain=0.90, choir_g=0.16, breath=0.7)
    drone(s_(195), s_(196) - 0.2, 24, 0.55)
    add(bowed(38, tl_(197) - s_(197) - 0.3, 0.6, 0.2, 0.5), s_(197) + 0.6, 0.42)
    pads(s_(198) + 0.6, s_(200), [(Bb, "M"), (F, "M"), (G, "m"), (D, "m")], 5.4, bright=0.26, gain=0.56)
    tune(CHORAL, s_(198) + 1, 0.92, "cello", vel=0.55, gain=0.52, until=s_(200))
    heaven(s_(200) - 0.1, 7.5, 0.28)
    pads(s_(202), s_(204) - 0.2, HOPE, 5.0, bright=0.34, gain=0.54, choir_g=0.08)
    tune(CHORAL, s_(202) + 0.4, 0.84, "piano", vel=0.34, gain=0.78, until=s_(204))
    add(pad_chord(D, "M", 6.5, bright=0.52, gain=1.2), s_(205) + 1.6, 0.52)            # Tetelestai: o acorde menor vira maior
    add(choir([62, 66, 69, 74], 6.0), s_(205) + 1.6, 0.34)
    pads(s_(206) + 2, s_(207), [(D, "m"), (Bb, "M")], 5.0, bright=0.28, gain=0.52)
    pads(s_(207) + 1.2, bounds[10], [(G, "m"), (D, "M")], 4.4, bright=0.40, gain=0.72, choir_g=0.14)
    # ── X · túmulo → silêncio → JOY (guardado até aqui)
    pads(s_(208), s_(211), DM, 5.6, bright=0.20, gain=0.52)
    tune(CHORAL, s_(208) + 0.6, 0.96, "cello", vel=0.5, gain=0.46, until=s_(211))
    tune(SIL_A + SIL_A, s_(211) + 0.3, 0.74, "box", vel=0.36, gain=0.55, until=s_(212), rit=0.3)
    drone(s_(212), s_(213) - 0.4, 26, 0.36)
    add(bowed(50, s_(215) - s_(214) - 0.4, 0.35, 0.3, 0.4), s_(214), 0.26)              # antes do sol nascer
    add(bowed(57, s_(215) - s_(214) - 2.8, 0.35, 0.3, 0.4), s_(214) + 2.4, 0.22)
    pads(s_(214) + 3, s_(215) - 0.2, [(Bb, "M"), (C, "M")], 3.2, bright=0.34, gain=0.46)
    j0 = s_(215) + 0.05
    tune(JOY, j0, 0.52, "choir", gain=0.44)
    tune(JOY, j0, 0.52, "bells", vel=0.55, gain=0.42)
    tune(JOY, j0, 0.52, "piano", vel=0.50, gain=0.75)
    pads(j0, s_(218), [(F, "M"), (Bb, "M"), (C, "M"), (F, "M")], 3.1, bright=0.60, gain=0.90, choir_g=0.16)
    add(timpani(43, 3.0, 0.9), j0, 0.6)
    pads(s_(218), s_(220), GRACE, 5.0, bright=0.38, gain=0.50)
    sparse_piano(s_(218) + 0.6, s_(220) - 0.8, [72, 77, 81, 79, 76], 2.0, 0.32)
    pads(s_(220), s_(223), HOPE, 5.0, bright=0.36, gain=0.54)
    tune(VENI, s_(221), 0.66, "piano", vel=0.36, gain=0.78, until=s_(223))
    pads(s_(223), s_(227), [(Bb, "M"), (F, "M"), (C, "M"), (F, "M")], 5.0, bright=0.36, gain=0.52, choir_g=0.08)
    tune(SILENT, s_(225) + 0.3, 0.56, "piano", vel=0.36, gain=0.80, until=s_(227))
    pads(s_(227), s_(231), HOPE, 5.0, bright=0.44, gain=0.62, choir_g=0.12)
    tune(REJOICE, s_(229) + 0.2, 0.62, "choir", gain=0.30, until=s_(231) + 1)
    tune(REJOICE, s_(229) + 0.2, 0.62, "piano", vel=0.38, gain=0.70, until=s_(231) + 1)
    pads(s_(231), bounds[11], [(F, "M")], 6.0, bright=0.42, gain=0.56, choir_g=0.10)
    # ── XI · os que correram
    pads(s_(232), s_(236), DM, 4.4, bright=0.30, gain=0.72)
    pulse(s_(233) + 0.2, s_(236) - 0.4, 1.1, 50, 0.22)
    piano_line(s_(233), s_(236) - 0.4, DM, 4.4, 0.37, 0.28, gain=0.44)
    pads(s_(236), s_(238), DARK, 5.0, bright=0.24, gain=0.70, choir_g=0.10, breath=0.5)
    tune(CHORAL, s_(236) + 0.5, 0.72, "cello", vel=0.5, gain=0.44, until=s_(238))
    pads(s_(238), s_(241), GRACE, 5.0, bright=0.36, gain=0.52)
    piano_line(s_(238) + 0.4, s_(241) - 0.4, GRACE, 5.0, 0.46, 0.27, gain=0.44)
    pads(s_(241), s_(243), EAST, 5.0, bright=0.28, gain=0.52)
    heaven(s_(243) + 0.2, 5.0, 0.30)
    pads(s_(244), s_(247), DARK, 4.6, bright=0.22, gain=0.90, choir_g=0.14, breath=0.6)
    pulse(s_(244) + 0.2, s_(247) - 0.4, 1.5, 40, 0.36)
    pads(s_(247), bounds[12], MYST, 5.0, bright=0.26, gain=0.56)
    # ── XII · o monge, as duas razões
    pads(s_(248), s_(250) - 0.3, MYST, 5.2, bright=0.28, gain=0.54)
    tune(VENI, s_(248) + 0.8, 0.74, "cello", vel=0.5, gain=0.46, until=s_(249))
    tick(s_(249), s_(250) - 0.1, 0.5, 0.18)
    pads(s_(251), s_(253), INV, 5.0, bright=0.30, gain=0.58)
    tune(SIL_A + SIL_A + SIL_B, s_(253) + 0.4, 0.55, "piano", vel=0.38, gain=0.80, until=s_(255))
    pads(s_(253), s_(255) - 0.2, [(F, "M"), (F, "M"), (C, "M"), (F, "M")], 3.3, bright=0.36, gain=0.46, choir_g=0.06)
    tune(CHORAL, s_(256) + 0.3, fit(CHORAL, s_(256), s_(257) + 1, 0.56, 0.85), "choir", gain=0.34, until=s_(257) + 0.5)
    pads(s_(256), s_(257), DM, 4.6, bright=0.30, gain=0.72, choir_g=0.08)
    pads(s_(258), s_(259), [(D, "m"), (F, "M")], 4.0, bright=0.40, gain=0.70, choir_g=0.12)
    tune(SIL_A + SIL_A, s_(258) + 0.2, 0.60, "box", vel=0.5, gain=0.62)
    tune(CHORAL1, s_(258) + 0.2, 0.80, "cello", vel=0.6, gain=0.62)
    pads(s_(259), bounds[13], HOPE, 5.0, bright=0.46, gain=0.70, choir_g=0.14)
    tune(REJOICE, s_(261), 0.62, "choir", gain=0.28, until=bounds[13])
    # ── XIII · e o seu tempo?
    pads(s_(263) + 1, s_(267), [(D, "m"), (Bb, "M"), (F, "M"), (C, "M")], 6.0, bright=0.24, gain=0.44)
    sparse_piano(s_(263) + 1.4, s_(267) - 1, [65, 69, 72, 70, 69, 64], 2.6, 0.28)
    pads(s_(267), s_(269) - 0.2, [(D, "m"), (Bb, "M"), (F, "M")], 4.6, bright=0.32, gain=0.50)
    heaven(s_(270), 5.2, 0.28)
    pads(s_(271) + 0.6, s_(274), GRACE, 5.0, bright=0.38, gain=0.52, choir_g=0.06)
    tune(CHORAL, s_(272) + 0.3, 0.80, "piano", vel=0.36, gain=0.78, until=s_(274))
    pads(s_(274), s_(277), HOPE, 4.6, bright=0.48, gain=0.70, choir_g=0.14)
    tune(JOY, s_(276) + 0.1, 0.50, "choir", gain=0.34, until=s_(277) + 1)
    tune(JOY, s_(276) + 0.1, 0.50, "piano", vel=0.42, gain=0.70, until=s_(277) + 1)
    pads(s_(277), s_(278), [(Bb, "M"), (F, "M")], 5.0, bright=0.32, gain=0.46)
    pads(s_(278), s_(280), MYST, 5.0, bright=0.28, gain=0.48)
    k0 = s_(280) - 0.2
    tune(SIL_A + SIL_A + SIL_B, k0, 0.56, "box", vel=0.50, gain=0.62, until=bounds[14])
    pads(k0, bounds[14], [(F, "M"), (F, "M"), (C, "M"), (F, "M")], 3.36, bright=0.46, gain=0.60, choir_g=0.14)
    # ── XIV · de quem é o mundo → oração → fim
    pads(s_(282), s_(286), HOPE, 4.8, bright=0.44, gain=0.66, choir_g=0.12)
    tune(REJOICE, s_(285), 0.60, "choir", gain=0.30, until=s_(286) + 0.5)
    pads(s_(286), s_(288), INV, 5.0, bright=0.32, gain=0.52)
    tune(VENI1, s_(286) + 0.6, 0.66, "piano", vel=0.34, gain=0.75, until=s_(287))
    pads(s_(288), s_(291), GRACE, 6.0, bright=0.32, gain=0.42)
    sparse_piano(s_(288) + 0.6, s_(291) - 1, [72, 69, 65, 70, 72, 77], 2.8, 0.28)
    pads(s_(291), s_(294), GRACE, 5.0, bright=0.40, gain=0.52)
    piano_line(s_(291) + 0.4, s_(294) - 0.4, GRACE, 5.0, 0.42, 0.28, gain=0.46)
    pads(s_(294), s_(297), HOPE, 5.0, bright=0.44, gain=0.58, choir_g=0.10)
    k0 = s_(296) + 0.2
    tune(SILENT, k0, 0.60, "piano", vel=0.42, gain=0.85, until=TOTAL - 3)
    tune(SILENT, k0, 0.60, "box", vel=0.36, gain=0.40, until=TOTAL - 3)
    pads(k0, TOTAL - 1, [(F, "M"), (F, "M"), (C, "M"), (F, "M"), (Bb, "M"), (F, "M"), (Bb, "M"), (F, "M"), (C, "M"), (F, "M"), (C, "M"), (F, "M")], 3.6, bright=0.42, gain=0.52, choir_g=0.12)
    # ── silêncios dramáticos
    dip(s_(3) - 0.35, s_(4) - 0.15, 0.03)                    # "since what?"
    dip(s_(18) - 0.2, s_(18) + 1.4, 0.05)
    dip(s_(50) - 0.2, s_(51) - 0.1, 0.03)                    # "And he tells you why."
    dip(s_(63) - 0.15, s_(64) - 0.1, 0.04)                   # "They moved the calendar."
    dip(s_(68) - 0.3, s_(69) - 0.1, 0.03)                    # "Right words. Wrong baby."
    dip(s_(90) - 0.2, s_(91) - 0.1, 0.03)                    # "Not from Rome…"
    dip(s_(96) - 0.4, s_(97) - 0.1, 0.02)                    # o choro
    dip(s_(132) - 0.2, s_(133) - 0.1, 0.05)
    dip(s_(183) - 0.1, s_(183) + 2.6, 0.03)                  # "They opened it."
    dip(s_(196) - 0.3, s_(197) + 0.4, 0.02)
    dip(s_(201) - 0.2, s_(202) - 0.1, 0.05)                  # "While."
    dip(s_(204) - 0.3, s_(205) + 1.4, 0.02)                  # Tetelestai
    dip(s_(213) - 0.4, s_(214) - 0.1, 0.0)                   # sexta à noite, sábado: nada
    dip(s_(250) - 0.1, s_(251) - 0.1, 0.02)                  # "And he stops."
    dip(s_(255) - 0.2, s_(256) - 0.1, 0.02)                  # "But the sentence isn't over."
    dip(s_(271) - 0.2, s_(271) + 0.8, 0.04)                  # "All."
    master(os.path.join(WORK, "music.wav"))


def master(path):
    """igual ao synth.master, em blocos e float32 (30 min não cabem na memória do outro jeito)"""
    ir_n = int(3.4 * SR)
    tt = np.arange(ir_n) / SR
    chans = []
    for x in (synth.L, synth.R):
        ir = lp(synth.rng.standard_normal(ir_n) * np.exp(-tt / 0.95), 5500) * np.minimum(1, tt / 0.03)
        ir = (ir / np.sqrt(np.sum(ir ** 2))).astype(np.float32)
        y = (x * synth.DUCK).astype(np.float32)
        wet = oaconvolve(y, ir)[: len(y)]
        chans.append((y * 0.75 + wet * 0.55)[: int(TOTAL * SR)].astype(np.float32))
    fo = int(2.5 * SR)
    pk = 0
    for k in range(2):
        chans[k][-fo:] *= np.linspace(1, 0, fo, dtype=np.float32) ** 2
        chans[k] = hp(chans[k], 28).astype(np.float32)
        pk = max(pk, float(np.abs(chans[k]).max()))
    pcm = np.empty((len(chans[0]), 2), np.int16)
    for k in range(2):
        pcm[:, k] = (np.tanh(chans[k] / (pk + 1e-9) * 1.5) / np.tanh(1.5) * 0.92 * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print("OK", path, f"{len(pcm) / SR:.1f}s")


def boom(vel=1.0):
    n = int(2.2 * SR)
    t = np.arange(n) / SR
    sub = np.sin(2 * np.pi * (38 + 30 * np.exp(-t * 9)) * t) * np.exp(-t * 2.2)
    nz = lp(synth.rng.standard_normal(n), 900) * np.exp(-t * 14) * 0.6
    return (sub + nz + timpani(44, 2.2, 0.8) * 0.6) * vel


def knock(f0=430.0, vel=1.0):
    """batida seca de madeira (malho na bancada)."""
    n = int(0.28 * SR)
    t = np.arange(n) / SR
    body = np.sin(2 * np.pi * f0 * t) * np.exp(-t * 38) + 0.5 * np.sin(2 * np.pi * f0 * 2.31 * t) * np.exp(-t * 60)
    nz = lp(synth.rng.standard_normal(n), 2600) * np.exp(-t * 130) * 0.7
    return (body + nz) * vel


def crackle(dur):
    """fogo: ruído grave que respira + estalos"""
    n = int(dur * SR)
    t = np.arange(n) / SR
    env = np.minimum(1, np.minimum(t / 0.6, (dur - t) / 0.6)).clip(0)
    x = lp(synth.rng.standard_normal(n), 420) * (0.8 + 0.4 * np.sin(2 * np.pi * 0.9 * t + 1))
    for _ in range(int(dur * 11)):
        i = synth.rng.integers(0, max(1, n - 900))
        x[i:i + 900] += hp(synth.rng.standard_normal(900), 1500) * np.exp(-np.arange(900) / 90) * synth.rng.uniform(0.15, 0.7)
    return x * env


def tear(vel=1.0):
    """pano rasgando: rajada de estalos que acelera"""
    n = int(0.75 * SR)
    t = np.arange(n) / SR
    x = hp(lp(synth.rng.standard_normal(n), 5200), 700)
    g = (np.sin(2 * np.pi * (46 + 70 * t) * t) > -0.2) * np.minimum(1, t / 0.05) * np.exp(-((t - 0.42) / 0.30) ** 2)
    return x * g * vel


def wind(dur, vel=1.0):
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = lp(synth.rng.standard_normal(n), 520) - lp(synth.rng.standard_normal(n), 120)
    return x * (0.55 + 0.45 * np.sin(2 * np.pi * 0.13 * t + 1.1)) * np.minimum(1, np.minimum(t / 1.2, (dur - t) / 1.2)).clip(0) * vel


def nail(vel=1.0):
    """martelo no ferro: seco, sem exagero"""
    n = int(0.9 * SR)
    t = np.arange(n) / SR
    ring = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t * d) for f, a, d in ((1240, .5, 16), (2130, .35, 22), (3370, .2, 30)))
    return (knock_pad(n) + ring * 0.5) * vel


def knock_pad(n):
    k = knock(120, 1.2)
    out = np.zeros(n)
    out[:len(k)] = k[:n]
    return out


def scratch(dur=1.6, vel=1.0):
    """pena no pergaminho"""
    n = int(dur * SR)
    t = np.arange(n) / SR
    x = hp(lp(synth.rng.standard_normal(n), 6500), 2200)
    g = (np.sin(2 * np.pi * 3.1 * t) > -0.35) * (0.6 + 0.4 * np.sin(2 * np.pi * 11 * t)) * np.minimum(1, (dur - t) / 0.2)
    return lp(x * g.clip(0), 7000) * vel


def build_sfx():
    synth.setup(TOTAL)
    chapter_starts = {b["i"] for b in BEATS if b["ch"]}
    for bt in BEATS:
        t, fx = bt["start"], bt["fx"]
        if bt["i"] in chapter_starts and bt["i"] > 0:
            add(whoosh(1.4, True), t - 1.2, 0.45)
        if fx == "hit":
            add(boom(1.0), t - 0.02, 0.8)
        elif fx == "whoosh":
            add(whoosh(1.1, True), t - 0.9, 0.55)
        elif fx == "rise":
            add(cymbal_swell(2.6), t - 2.4, 0.25)
            add(whoosh(2.4, True), t - 2.3, 0.3)
        elif fx == "bell":
            add(bell(74, 4.0), t, 0.32)
            add(bell(62, 4.0), t + 0.02, 0.18)
        elif fx == "heart":
            for k in range(3):
                add(heartbeat(1.0), t + k * 1.05, 0.9)
        elif fx == "drop":
            add(boom(0.8), t - 0.02, 0.8)
        elif fx == "cry":                                     # o choro não é imitado: um sino alto e só
            add(bell(86, 5.0), t + 1.0, 0.30)
            add(bell(81, 5.0), t + 1.6, 0.18)
        elif fx == "choir":
            add(cymbal_swell(1.8), t - 1.6, 0.22)
        elif fx == "nail":
            for k, dt in enumerate((0.9, 1.75, 2.6)):
                add(nail(1.0 - 0.12 * k), t + dt, 0.62)
        elif fx == "tear":
            add(tear(), t + 1.4, 0.46)
            add(tear(0.7), t + 2.3, 0.32)
        elif fx == "joy":
            add(cymbal_swell(3.2), t - 3.0, 0.34)
            add(boom(0.9), t - 0.02, 0.6)
            for k, m in enumerate((77, 81, 84, 89)):
                add(bell(m, 4.0), t + 0.10 * k, 0.22, pan=0.2 * (k - 1.5))
        elif fx == "fire":
            add(crackle(bt["end"] - t), t, 0.22)
    for i, g in ((4, .14), (33, .16), (245, .22)):            # fogo onde ele aparece
        add(crackle(max(2.0, tl_(i) - st(i))), st(i), g)
    for i, g in ((11, .20), (59, .26), (60, .20), (92, .20), (93, .22), (166, .14), (199, .18), (213, .16), (277, .16), (281, .16)):
        add(wind(tl_(i) - st(i) + 0.6), st(i), g)
    for i in (5, 251, 292, 296):                              # a pena / a caneta
        add(scratch(1.7), st(i) + 0.5, 0.16, pan=0.2)
    for k, dt in enumerate((0.0, 0.44, 0.88)):                # a porta de Belém
        add(knock(150, 1.0), st(93) + 0.6 + dt, 0.45)
    master(os.path.join(WORK, "sfx.wav"))


def read(path):
    w = wave.open(path)
    sr, ch = w.getframerate(), w.getnchannels()
    x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return (x.reshape(-1, ch) if ch > 1 else x), sr


def mix(out_path=os.path.join(WORK, "mix.wav")):
    music, sr = read(os.path.join(WORK, "music.wav"))
    sfx, _ = read(os.path.join(WORK, "sfx.wav"))
    n = int(TOTAL * sr)
    music, sfx = music[:n], sfx[:n]
    voice = np.zeros(n, np.float32)
    spans = []
    for bt in BEATS:
        v, vsr = read(os.path.join(WORK, "narr", f"{bt['i']:03d}.wav"))
        x = np.arange(int(len(v) * sr / vsr)) * vsr / sr
        v = np.interp(x, np.arange(len(v)), v).astype(np.float32)
        v = v / (np.sqrt(np.mean(v ** 2)) + 1e-9) * 0.11
        i0 = int(bt["start"] * sr)
        v = v[: max(0, n - i0)]
        voice[i0:i0 + len(v)] += v
        spans.append((i0, i0 + len(v)))
    mono = music.mean(1)
    gain = np.full(n, 0.55, np.float32)        # teto da música entre falas
    for a, b in spans:
        vr = np.sqrt(np.mean(voice[a:b] ** 2))
        mr = np.sqrt(np.mean(mono[a:b] ** 2)) + 1e-9
        g = min(0.42, vr / 10 ** (10 / 20) / mr)      # música ≥10 dB abaixo da voz
        lo, hi = max(0, a - int(0.25 * sr)), min(n, b + int(0.4 * sr))
        gain[lo:hi] = np.minimum(gain[lo:hi], g)
    k = int(0.35 * sr)
    gp = np.pad(gain, (k, k), mode="edge").astype(np.float64)
    cs = np.concatenate([[0.0], np.cumsum(gp)])
    duck = ((cs[k:] - cs[:-k]) / k)[k // 2: k // 2 + n].astype(np.float32)      # média móvel rápida
        ir = np.random.default_rng(1).standard_normal(int(0.35 * sr)) * np.exp(-np.arange(int(0.35 * sr)) / (0.07 * sr))
    ir /= np.sqrt(np.sum(ir ** 2))
    vroom = voice + oaconvolve(voice, ir)[:n].astype(np.float32) * 0.10
    out = music * duck[:, None] * 0.85 + sfx * 0.42 + vroom[:, None]
    room = lp(np.random.default_rng(7).standard_normal(n), 700)      # chão de sala: o silêncio não vira "áudio caiu"
    out += (room / (np.sqrt(np.mean(room ** 2)) + 1e-9) * 0.0011)[:, None]
    out /= np.max(np.abs(out)) + 1e-9
    out = np.tanh(out * 1.25) / np.tanh(1.25) * 0.93
    pcm = (out * 32767).astype(np.int16)
    with wave.open(out_path, "wb") as w:
        w.setnchannels(2)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes(pcm.tobytes())
    print("OK", out_path, f"{len(pcm) / sr:.1f}s")


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else "all"
    if what in ("all", "music"):
        build_music()
    if what in ("all", "sfx"):
        build_sfx()
    if what in ("all", "mix"):
        mix()
