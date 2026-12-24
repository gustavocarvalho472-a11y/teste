"""Trilha + sound design + mixagem de "What Did Solomon Lose?".
  python3 music.py [music|sfx|mix]   → /root/xm/music.wav, sfx.wav, mix.wav
Usa o sintetizador do toolkit (synth.py). Ideia central: o "Tema da Escuta" (piano, Fá maior) nasce quando Salomão pede
o coração que ouve. Conforme ele para de ouvir (campo h do roteiro), a trilha inteira vai ficando abafada, como se o
ouvido fosse fechando (mix(): passa-baixas proporcional a 1-h), some no silêncio do trono e volta limpa no Getsêmani.
"""
import json, os, sys, wave
import numpy as np

sys.path.insert(0, os.environ.get("TOOLKIT", "/root/video-ilustracao"))
import synth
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

# "Tema da Escuta": 4 compassos sobre GRACE (Fá · Dó · Ré m · Si b). Três notas que sobem e esperam resposta (she-ma'...).
EAR = [[(0.0, 72), (0.18, 77), (0.36, 81)], [(0.0, 79), (0.25, 76), (0.55, 72)],
       [(0.0, 74), (0.18, 77), (0.36, 81)], [(0.0, 79), (0.25, 77), (0.55, 74), (0.80, 70)]]
EAR_M = [[(0.0, 72), (0.18, 77), (0.36, 80)], [(0.0, 79), (0.25, 75), (0.55, 72)]]


def shema(t0, t1, clen=6.0, vel=0.36, gain=0.8, bright=0.42, pad=0.55, choir_g=0.0, bass=True, octave=0):
    """o tema volta sempre que alguém ouve."""
    pads(t0, t1, GRACE, clen, bright=bright, gain=pad, choir_g=choir_g)
    t, k = t0, 0
    while t < t1 - 1.0:
        for frac, m in EAR[k % 4]:
            tt = t + frac * clen
            if tt < t1 - 0.6:
                add(piano(m + octave, 3.8, vel), tt, gain, pan=-0.12)
        if bass:
            add(piano(36 + GRACE[k % 4][0] + (0 if GRACE[k % 4][0] > 4 else 12), 4.5, vel * 0.8), t, gain * 0.7, pan=0.1)
        t += clen
        k += 1


def heaven(t, dur=6.0, g=0.36):
    """quando Deus fala: acorde aberto + coro"""
    add(pad_chord(F, "M", dur, bright=0.62, gain=1.2), t, 0.52)
    add(choir([65, 69, 72, 77], dur), t, g)


def build_music():
    synth.setup(TOTAL)
    b = bounds      # b[1]=I pede · b[2]=II o livro · b[3]=III oito vezes · b[4]=IV mil vozes · b[5]=V a colina
    #                 b[6]=VI avisado duas vezes · b[7]=VII o filho · b[8]=VIII a última página · b[9]=IX a mesma colina · b[10]=X o outro nome
    # 0 · abertura: drone, fogo, tímpano; silêncio em "So what did he lose?"
    INV = [(D, "m"), (Bb, "M"), (F, "M"), (C, "M")]
    ask, word, you, title = st(6), st(7), st(10), st(11)
    add(bowed(26, st(3) + 0.5, 0.9, 0.2, 0.5), 0.0, 0.6)
    pads(0.0, st(2), [(D, "m"), (Bb, "M")], 5.0, bright=0.26, gain=0.75, choir_g=0.12, breath=0.6)
    pulse(0.1, st(2), 2.5, 42, 0.36)
    pads(st(2), ask - 0.4, MYST, 6.0, bright=0.30, gain=0.70)
    sparse_piano(st(3), ask - 1.5, [69, 74, 77, 76, 74, 70], 2.1, 0.28)
    pads(word, you, DARK, 5.0, bright=0.32, gain=0.72, choir_g=0.06)
    pulse(word + 0.5, you - 0.4, 2.5, 48, 0.24)
    pads(you, title - 0.2, [(Bb, "M"), (F, "M")], 3.6, bright=0.34, gain=0.50)
    sparse_piano(you + 0.3, title - 1, [70, 74, 77], 2.0, 0.28)
    add(pad_chord(D, "m", 6.5, bright=0.6, gain=1.35), title, 0.55)
    add(choir([62, 65, 69], 6.5), title, 0.34)
    # I · pede: trono grande demais → a pergunta de Deus → nasce o tema → tribunal (tensão) → bebê vivo (tema)
    god, says, wave_, court, mercy = st(14), st(16), st(19), st(23), st(29)
    pads(b[1], god, MYST, 7.0, bright=0.28, gain=0.52)
    sparse_piano(b[1] + 1, god - 1, [62, 65, 69, 74], 3.0, 0.24)
    heaven(god - 0.1, 5.5)
    pads(st(15) + 1.2, says, [(D, "m")], 4.0, bright=0.28, gain=0.44)
    pads(says, wave_, GRACE, 4.8, bright=0.32, gain=0.46)
    shema(wave_, court - 0.2, 6.0, vel=0.40, choir_g=0.08)
    pads(court, st(28), DM, 5.0, bright=0.28, gain=0.62)
    piano_line(court + 0.6, st(26), DM, 5.0, 0.42, 0.28, gain=0.5)
    tick(court + 0.5, st(27), 0.84, 0.14)
    pulse(st(26), st(28) - 0.4, 2.2, 46, 0.24)
    pads(st(28) + 0.2, mercy, [(Bb, "M")], 5.0, bright=0.36, gain=0.52)
    shema(mercy, b[2] - 0.6, 5.0, vel=0.36)
    # II · o livro: investigação leve, brilho de ouro, e a dúvida sozinha no piano
    three, read_, bless, mid = st(36), st(41), st(42), st(43)
    pads(b[2], three, INV, 6.0, bright=0.32, gain=0.52)
    piano_line(b[2] + 1, three - 0.8, INV, 6.0, 0.46, 0.27, gain=0.5)
    pads(three, st(37), [(D, "m")], 7.0, bright=0.28, gain=0.60)
    pads(st(37), read_ - 0.3, [(D, "M"), (G, "M"), (A, "M")], 3.8, bright=0.50, gain=0.58)
    piano_line(st(37), read_ - 0.6, [(D, "M"), (G, "M"), (A, "M")], 3.8, 0.30, 0.28, gain=0.45)
    sparse_piano(read_ + 0.2, bless - 0.5, [69, 65, 62], 1.9, 0.30)
    pads(bless, mid, [(Bb, "M"), (F, "M")], 3.9, bright=0.44, gain=0.54)
    pads(mid, st(44), DM, 4.7, bright=0.26, gain=0.54)
    pads(st(44), b[3], GRACE, 5.0, bright=0.42, gain=0.50)
    # III · oito vezes: a oração sobe degrau por degrau → "I have heard" → aviso → silêncio dele
    eight, back, heard, warn, talk, none_, deal = st(48), st(50), st(51), st(53), st(54), st(55), st(56)
    pads(b[3], eight, HOPE, 5.0, bright=0.42, gain=0.58, choir_g=0.10)
    for k, m in enumerate([60, 62, 64, 65, 67, 69, 71, 72]):            # oito pedidos, oito notas subindo
        add(piano(m, 3.0, 0.40), eight + 0.15 + k * 0.50, 0.75, pan=-0.3 + 0.08 * k)
    pads(eight, back, [(F, "M"), (C, "M")], 4.6, bright=0.46, gain=0.60, choir_g=0.14)
    pads(back, heard - 0.3, [(Bb, "M")], 6.0, bright=0.36, gain=0.52)
    heaven(heard - 0.1, 4.2)
    pads(warn, talk, DARK, 4.7, bright=0.26, gain=0.70, choir_g=0.10, breath=0.5)
    pulse(warn + 0.4, talk - 0.5, 2.3, 42, 0.30)
    shema(talk, none_ - 0.3, 6.0, vel=0.30, pad=0.40)
    pads(deal, b[4], [(D, "m"), (C, "M")], 3.0, bright=0.26, gain=0.46)
    # IV · mil vozes: quinta aberta do Oriente; Rute é o único momento claro; depois desce, degrau por degrau
    pair, ruth, whose, small = st(61), st(63), st(64), st(66)
    add(bowed(38, st(60) - b[4], 0.6, 0.2, 0.5), b[4], 0.34)
    pads(b[4], pair, EAST, 6.0, bright=0.28, gain=0.60)
    for k, t in enumerate(np.arange(b[4] + 2.0, st(60) - 4, 7.0)):
        for j, m in enumerate([74, 77, 79, 81, 79] if k % 2 == 0 else [81, 79, 77, 74, 72]):
            add(piano(m, 3.0, 0.26), t + j * 0.62, 0.55, pan=0.25)
    pads(pair, ruth, [(Bb, "M"), (G, "m"), (D, "m")], 4.2, bright=0.28, gain=0.56)
    shema(ruth, whose - 0.2, 4.4, vel=0.32, pad=0.46)
    pads(whose, b[5], DARK, 5.5, bright=0.22, gain=0.60)
    for k, m in enumerate([77, 74, 72, 69, 67, 65, 62, 60, 57]):
        add(piano(m, 3.4, 0.30), small + k * 2.0, 0.62, pan=0.2 * ((k % 3) - 1))
    # V · a colina: tímpano, drone, fogo; "agora lembre do bebê" no vazio; tema quebrado; Josias
    hill_, baby, built, josiah_, oil = st(71), st(74), st(75), st(76), st(77)
    add(bowed(24, baby - b[5], 0.95, 0.2, 0.5), b[5], 0.62)
    pads(b[5], baby - 0.4, DARK, 5.0, bright=0.24, gain=0.85, choir_g=0.16, breath=0.6)
    pulse(b[5] + 0.8, baby - 0.8, 2.5, 40, 0.40)
    pads(built, josiah_, [(D, "m"), (Bb, "M")], 5.0, bright=0.24, gain=0.74, choir_g=0.12, breath=0.5)
    for frac, m in EAR[2][:2]:
        add(piano(m, 3.8, 0.34), built + 0.6 + frac * 5, 0.8)
    pulse(josiah_, oil - 0.5, 2.0, 46, 0.34)
    pads(josiah_, oil, DM, 4.0, bright=0.30, gain=0.72)
    pads(oil, b[6], MYST, 5.0, bright=0.26, gain=0.64)
    # VI · avisado duas vezes: dois golpes iguais; Davi confessa (tema); Salomão: nada
    nathan, throne, noth, cloak, does, last, young = st(83), st(84), st(85), st(86), st(87), st(89), st(90)
    pads(b[6], nathan, DM, 5.0, bright=0.24, gain=0.80)
    shema(nathan, throne - 0.2, 4.6, vel=0.38, pad=0.62)
    pads(cloak, does, DARK, 5.0, bright=0.24, gain=0.85)
    pulse(cloak + 0.4, last, 2.4, 42, 0.42)
    pads(does, last, [(D, "m"), (A, "M")], 3.1, bright=0.26, gain=0.90, choir_g=0.16, breath=0.6)
    pads(young, b[7] - 0.4, [(F, "m"), (C, "m")], 3.4, bright=0.30, gain=0.80)
    for bar in range(2):
        for frac, m in EAR_M[bar]:
            add(piano(m, 4.0, 0.42), young + 0.2 + bar * 3.1 + frac * 3.1, 0.95)
    # VII · o filho: violoncelo sozinho; "ele não ouviu"; "His hearing" no silêncio
    sent, lo_, same, lost, knew = st(94), st(96), st(97), st(98), st(99)
    pads(b[7], sent, [(D, "m"), (G, "m"), (Bb, "M"), (A, "M")], 6.0, bright=0.24, gain=0.85)
    for k, t in enumerate(np.arange(b[7] + 1.5, sent - 4, 7.5)):
        synth.melody([D, G][k % 2], "m", t, 6.0, "B", 0.40, -1, 0.35, gain=0.62)
    pulse(st(92), sent, 3.0, 44, 0.34)
    pads(lo_, same, [(D, "m")], 5.0, bright=0.22, gain=0.80)
    pads(same, lost - 0.4, [(D, "m"), (Bb, "M"), (G, "m")], 3.2, bright=0.26, gain=0.90, choir_g=0.14)
    pads(knew, b[8], [(G, "m"), (D, "m")], 5.0, bright=0.24, gain=0.76)
    # VIII · a última página: dúvida; "nishma" reabre uma fresta (o tema volta baixinho)
    concl, guess, nishma, think = st(110), st(111), st(112), st(113)
    pads(b[8], concl, MYST, 7.0, bright=0.28, gain=0.76)
    sparse_piano(b[8] + 1, st(105) - 1, [69, 65, 67, 62], 3.2, 0.32)
    sparse_piano(st(105), concl - 1, [74, 72, 69, 67, 65, 62], 2.6, 0.32)
    pads(concl, guess, [(Bb, "M"), (C, "M")], 3.8, bright=0.36, gain=0.74, choir_g=0.12)
    shema(nishma, b[9] - 0.8, 6.0, vel=0.42, gain=0.95, pad=0.72)
    # IX · a mesma colina: noite; o ouvido reabre; "thine, be done" devolve tudo; "This is my beloved Son"
    greater, night, hill2, listen, cup, thine, hears, isa, father, son = (st(116), st(117), st(118), st(120), st(121), st(122),
                                                                          st(123), st(124), st(126), st(127))
    pads(b[9], greater, GRACE, 6.0, bright=0.36, gain=0.66)
    heaven(greater + 0.1, 4.6, 0.34)
    pads(night, listen, MYST, 6.0, bright=0.28, gain=0.70, choir_g=0.06)
    pulse(hill2, st(119) + 2.5, 2.4, 42, 0.30)
    add(bowed(38, thine - listen, 0.7, 0.2, 0.4), listen, 0.36)
    pads(listen, thine, [(D, "m"), (Bb, "M"), (G, "m")], 4.0, bright=0.28, gain=0.62)
    add(pad_chord(F, "M", 5.0, bright=0.66, gain=1.25), thine + 1.6, 0.5)
    shema(hears, isa - 0.1, 4.4, vel=0.46, gain=0.95, bright=0.55, pad=0.70, choir_g=0.18)
    pads(isa, father, [(D, "m"), (Bb, "M"), (F, "M"), (C, "M")], 4.2, bright=0.40, gain=0.60, choir_g=0.08)
    pads(father, son, [(Bb, "M"), (C, "M")], 3.0, bright=0.52, gain=0.68, choir_g=0.16)
    add(pad_chord(F, "M", 7.5, bright=0.75, gain=1.35), son, 0.58)
    add(choir([65, 69, 72, 77], 7.5), son, 0.42)
    # X · o outro nome: caixinha de música para o bebê; perguntas quase nuas; esperança; oração
    jed, once, when, cross, silent_, door, notfar, lord, chal = (st(130), st(132), st(134), st(138), st(139), st(140), st(141),
                                                                 st(142), st(143))
    pads(b[10], jed, [(F, "M"), (Bb, "M")], 5.0, bright=0.34, gain=0.46)
    for k, m in enumerate([84, 81, 79, 77, 79, 81, 84, 86, 84, 81]):
        add(piano(m, 2.6, 0.24), b[10] + 1.0 + k * 1.05, 0.55, pan=0.25)
    heaven(jed + 0.2, 4.5, 0.26)
    shema(st(131), when - 0.5, 5.0, vel=0.32, pad=0.46)
    pads(st(135), cross, DM, 6.0, bright=0.26, gain=0.50)
    sparse_piano(st(135) + 0.4, cross - 1, [69, 65, 62, 67, 64], 3.0, 0.26)
    pads(cross, silent_, [(Bb, "M"), (F, "M")], 3.4, bright=0.44, gain=0.60, choir_g=0.14)
    pads(silent_, notfar, HOPE, 4.4, bright=0.42, gain=0.58, choir_g=0.08)
    pads(notfar, lord - 0.2, [(F, "M"), (C, "M"), (Bb, "M")], 2.4, bright=0.54, gain=0.68, choir_g=0.16)
    add(pad_chord(F, "M", 4.6, bright=0.70, gain=1.3), lord, 0.55)
    add(choir([65, 69, 72, 77], 4.6), lord, 0.36)
    shema(chal, TOTAL - 5, 6.0, vel=0.38, gain=0.85, pad=0.54)
    add(pad_chord(F, "M", 8.0, bright=0.5, gain=1.0), TOTAL - 8.0, 0.5)
    # silêncios dramáticos
    dip(ask - 0.35, word - 0.15, 0.03)                       # "So what did he lose?"
    dip(says - 0.15, says + 0.9, 0.12)                       # antes de "And Solomon says"
    dip(st(28) - 0.45, st(28) + 0.15, 0.04)                  # a espada
    dip(none_ - 0.2, deal - 0.15, 0.03)                      # a Bíblia não registra uma palavra dele
    dip(baby - 0.35, built - 0.1, 0.03)                      # agora lembre do bebê
    dip(throne + 6.2, cloak - 0.2, 0.02)                     # silêncio do trono
    dip(sent + 2.6, lo_ - 0.1, 0.05)                         # o rei não ouviu
    dip(lost - 0.35, knew - 0.1, 0.03)                       # "His hearing"
    dip(guess - 0.1, nishma - 0.15, 0.05)                    # adivinhe a palavra
    dip(st(119) + 4.6, listen, 0.10)
    dip(when - 0.3, st(135) - 0.1, 0.06)                     # quando a voz virou ruído de fundo?
    synth.master(os.path.join(WORK, "music.wav"))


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


def build_sfx():
    synth.setup(TOTAL)
    chapter_starts = {b["i"] for b in BEATS if b["ch"]}
    for bt in BEATS:
        t, fx = bt["start"], bt["fx"]
        if bt["i"] in chapter_starts and bt["i"] > 0:
            add(whoosh(1.4, True), t - 1.2, 0.45)
        if fx == "hit":
            add(boom(1.0), t - 0.02, 0.9)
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
    # fogo do altar: crepitar baixo onde ele aparece
    for i, dur in {1: 4.4, 2: 6.8, 70: 7.4, 73: 2.2, 75: 4.6}.items():
        add(crackle(dur), st(i) + (st(i + 1) - st(i) - dur if i in (73, 75) else 0.0), 0.20)
    add(tear(), st(86) + 2.3, 0.42)                          # a capa rasgada em doze pedaços
    add(tear(0.7), st(86) + 3.3, 0.30)
    for k, dt in enumerate((0.0, 0.42, 0.84)):               # Apocalipse 3:20: três batidas na porta
        add(knock(170, 1.0), st(140) - 1.35 + dt, 0.55)
    synth.master(os.path.join(WORK, "sfx.wav"))


def hearing_curve(n, sr):
    """mesma curva da linha dourada do vídeo (render.Compositor.hearing)"""
    t = np.arange(0, n, sr // 20) / sr
    v = np.ones_like(t)
    for bt in BEATS:
        if bt.get("h") is not None:
            a = bt["start"] + (bt["adur"] - 0.2 if bt["h"] == 0 else 0.0)
            u = ((t - a) / 1.4).clip(0, 1)
            v += (bt["h"] - v) * u * u * (3 - 2 * u)
    return np.interp(np.arange(n) / sr, t, v).clip(0, 1).astype(np.float32)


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
    # o ouvido que se fecha: quanto menor h, mais abafada a trilha (e volta limpa no Getsêmani)
    h = hearing_curve(n, sr)[:, None]
    from scipy.signal import butter, sosfiltfilt
    dull = sosfiltfilt(butter(3, 420, fs=sr, output="sos"), music, axis=0).astype(np.float32)
    music = music * h ** 0.8 + dull * (1 - h ** 0.8) * 1.15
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
    from scipy.signal import fftconvolve
    ir = np.random.default_rng(1).standard_normal(int(0.35 * sr)) * np.exp(-np.arange(int(0.35 * sr)) / (0.07 * sr))
    ir /= np.sqrt(np.sum(ir ** 2))
    vroom = voice + fftconvolve(voice, ir)[:n].astype(np.float32) * 0.10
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
