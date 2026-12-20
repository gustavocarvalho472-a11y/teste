"""Trilha + sound design + mixagem de "Who Is Jesus? Prophet, Messiah or God".
  python3 music.py            → /root/wj/music.wav, /root/wj/sfx.wav, /root/wj/mix.wav
Usa o sintetizador do toolkit (synth.py). Arco: mistério (Dm) → investigação (historiadores, relógio)
→ três respostas (solene) → o telhado (calor humano, Fá maior) → a tempestade e a calma (drone + silêncio)
→ EU SOU (sarça: coro, tensão das pedras) → o veredito (tímpano lento, silêncio antes do "I am")
→ os primeiros adoradores (esperança, melodia) → final calmo e quente.
"""
import json, os, sys, wave
import numpy as np

sys.path.insert(0, os.environ.get("TOOLKIT", "/root/video-ilustracao"))
import synth
from synth import add, pad_chord, choir, piano, bowed, timpani, whoosh, cymbal_swell, bell, heartbeat, lp, hp, SR

WORK = "/root/wj"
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


def build_music():
    synth.setup(TOTAL)
    b = bounds          # b[1]=I historiadores · b[2]=II três respostas · b[3]=III o telhado · b[4]=IV só Deus
    #                     b[5]=V EU SOU · b[6]=VI o veredito · b[7]=VII primeiros adoradores · b[8]=VIII final
    # 0 · abertura fria — drone grave + pulso; cresce até o título
    title = st(idx("Let's start with what all three agree on"))
    add(bowed(26, title + 2, 0.8, 0.2, 0.4), 0.0, 0.55)                       # D1 drone
    pads(0.0, title, MYST, 8.0, bright=0.30, gain=0.72)
    pulse(st(idx("They disagree on one question")), title - 1, 4.0, 50, 0.22)
    add(pad_chord(D, "m", 6.0, bright=0.7, gain=1.4), title, 0.6)               # acorde do título
    add(choir([62, 65, 69], 6.0), title, 0.35)
    # I · o que todos concordam — investigação: ostinato + relógio
    INV = [(D, "m"), (Bb, "M"), (F, "M"), (C, "M")]
    pads(b[1], b[2], INV, 8.0, bright=0.30, gain=0.50)
    piano_line(b[1] + 2, b[2] - 3, INV, 8.0, 0.42, 0.30, gain=0.55)
    tick(b[1] + 0.5, st(idx("Six centuries after Jesus")) - 1, 1.0, 0.14)
    # II · três respostas — solene, coro baixo
    pads(b[2], b[3], DM, 8.0, bright=0.30, gain=0.62, choir_g=0.08)
    pulse(b[2] + 1, b[3] - 2, 4.0, 46, 0.20)
    # III · o telhado — calor humano: Fá maior, piano esparso; coro no perdão e na cura
    forgive = st(idx("Son, thy sins be"))
    arise = st(idx("power on earth to forgive"))
    pads(b[3], forgive, GRACE, 7.0, bright=0.42, gain=0.56)
    sparse_piano(b[3] + 3, forgive, [69, 65, 72, 67, 69, 65, 64, 60], 2.2, 0.28)
    add(pad_chord(F, "M", 7.0, bright=0.65, gain=1.2), forgive + 0.2, 0.5)
    add(choir([65, 69, 72], 7.0), forgive + 0.2, 0.28)
    pads(forgive + 6.5, arise, MYST, 7.0, bright=0.34, gain=0.55)
    pulse(st(idx("the scribes are *right*")) + 0.5, arise - 1, 3.5, 46, 0.18)
    add(pad_chord(F, "M", 7.0, bright=0.7, gain=1.25), arise + 0.2, 0.55)
    add(choir([65, 69, 72, 77], 7.0), arise + 0.2, 0.32)
    pads(arise + 6.5, b[4], GRACE, 7.0, bright=0.48, gain=0.58)
    sparse_piano(arise + 8, b[4] - 2, [72, 69, 65, 67, 69, 72, 74, 72], 2.0, 0.26)
    # IV · o que só Deus faz — a tempestade (drone + pulsos), a calma (silêncio, Fá), "passou ao lado" (mistério)
    calm = st(idx("Peace, be still"))
    add(bowed(24, calm - b[4] + 1, 0.8, 0.2, 0.5), b[4], 0.5)                  # C1
    pads(b[4], calm, DARK, 6.0, bright=0.26, gain=0.72, choir_g=0.10, breath=0.5)
    pulse(b[4] + 1, calm - 0.5, 2.5, 42, 0.28)
    add(pad_chord(F, "M", 8.0, bright=0.4, gain=0.9), calm + 1.2, 0.45)
    walk = st(idx("He walks to them on the water"))
    pads(calm + 7, walk, GRACE, 8.0, bright=0.36, gain=0.48)
    pads(walk, b[5], MYST, 8.0, bright=0.34, gain=0.58, choir_g=0.12, breath=0.3)
    # V · EU SOU — tensão crescente; acorde com coro no "Before Abraham was"; sarça (coro); pedras (pulsos)
    iam = st(idx("Before Abraham was, *I am*"))
    pads(b[5], iam, DM, 7.0, bright=0.36, gain=0.62)
    pulse(b[5] + 1, iam - 0.8, 3.5, 48, 0.20)
    add(pad_chord(D, "M", 8.0, bright=0.7, gain=1.3), iam + 0.2, 0.55)
    add(choir([62, 66, 69, 74], 8.0), iam + 0.2, 0.36)
    bush = st(idx("A bush that burned"))
    pads(iam + 7.5, bush, MYST, 7.0, bright=0.36, gain=0.54)
    pads(bush, st(idx("Now watch their reaction")), [(D, "M"), (G, "M"), (A, "M"), (D, "M")], 7.0, bright=0.5,
         gain=0.60, choir_g=0.18, breath=0.2)
    stones = st(idx("Now watch their reaction"))
    pads(stones, b[6], DARK, 6.0, bright=0.30, gain=0.66)
    pulse(stones + 1, b[6] - 1, 2.6, 46, 0.24)
    # VI · o veredito — tímpano lento; silêncio antes do "I am"; Daniel sobe; a condenação; fim quieto
    no = st(idx("One word could have saved"))
    iam2 = st(idx("And Jesus said, *I am*"))
    add(bowed(26, no - b[6] + 1, 0.7, 0.2, 0.4), b[6], 0.45)
    pads(b[6], no, DARK, 8.0, bright=0.24, gain=0.62)
    pulse(b[6] + 1, no - 0.5, 4.0, 40, 0.26)
    add(pad_chord(D, "M", 8.0, bright=0.75, gain=1.35), iam2 + 0.2, 0.58)
    add(choir([62, 66, 69, 74], 8.0), iam2 + 0.2, 0.38)
    rent = st(idx("Then the high priest rent"))
    pads(iam2 + 7.5, rent, [(Bb, "M"), (F, "M"), (G, "m"), (D, "M")], 7.0, bright=0.5, gain=0.60, choir_g=0.16)
    pads(rent, b[7], DM, 7.0, bright=0.26, gain=0.58)
    pulse(rent + 0.5, st(idx("And He could have stopped it")), 3.0, 40, 0.24)
    # VII · os primeiros adoradores — esperança, melodia
    pads(b[7], b[8], HOPE, 6.0, bright=0.58, gain=0.66, choir_g=0.14)
    for k, t in enumerate(np.arange(b[7] + 8, b[8] - 6, 12.0)):
        synth.melody(HOPE[(k * 2) % len(HOPE)][0], "M", t, 6.0, "A" if k % 2 == 0 else "C", 0.42, 0, 0.5, ens=2, gain=0.45)
    # VIII · final — calmo e quente
    pads(b[8], TOTAL, GRACE, 8.0, bright=0.45, gain=0.55)
    piano_line(b[8] + 4, TOTAL - 4, GRACE, 8.0, 0.55, 0.30, gain=0.55)
    add(pad_chord(F, "M", 8.0, bright=0.5, gain=1.0), TOTAL - 8.5, 0.5)
    # silêncios dramáticos
    q = st(idx("A prophet? The Messiah? Or *God*?"))
    dip(q - 0.05, q + 2.6, 0.10)                                               # a pergunta
    dip(st(idx("the scribes are *right*")) - 0.05, st(idx("If you hurt me")) - 0.2, 0.06)
    dip(calm - 0.05, calm + 1.2, 0.04)                                         # "Peace, be still"
    dip(iam - 0.6, iam + 0.2, 0.05)                                            # respiração antes do "I am"
    dip(no - 0.05, iam2 + 0.2, 0.05)                                           # "No." … "I am"
    dip(st(idx("His enemies said it")) - 0.05, b[6] - 0.3, 0.10)
    synth.master(os.path.join(WORK, "music.wav"))


def boom(vel=1.0):
    n = int(2.2 * SR)
    t = np.arange(n) / SR
    sub = np.sin(2 * np.pi * (38 + 30 * np.exp(-t * 9)) * t) * np.exp(-t * 2.2)
    nz = lp(synth.rng.standard_normal(n), 900) * np.exp(-t * 14) * 0.6
    return (sub + nz + timpani(44, 2.2, 0.8) * 0.6) * vel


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
    synth.master(os.path.join(WORK, "sfx.wav"))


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
    from scipy.signal import fftconvolve
    ir = np.random.default_rng(1).standard_normal(int(0.35 * sr)) * np.exp(-np.arange(int(0.35 * sr)) / (0.07 * sr))
    ir /= np.sqrt(np.sum(ir ** 2))
    vroom = voice + fftconvolve(voice, ir)[:n].astype(np.float32) * 0.10
    out = music * duck[:, None] * 0.85 + sfx * 0.42 + vroom[:, None]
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
