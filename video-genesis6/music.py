"""Trilha + sound design + mixagem do Gênesis 6.
  python3 music.py            → /root/g6/music.wav, /root/g6/sfx.wav, /root/g6/mix.wav
Usa o sintetizador do toolkit (synth.py). Arco: escuro/misterioso (Dm) → silêncio no "drop" → graça (F maior)
→ esperança (Bb/F, coro) → final calmo.
"""
import json, os, sys, wave
import numpy as np

sys.path.insert(0, os.environ.get("TOOLKIT", "/root/video-ilustracao"))
import synth
from synth import add, pad_chord, choir, piano, bowed, timpani, whoosh, cymbal_swell, bell, heartbeat, lp, hp, SR

WORK = "/root/g6"
tl = json.load(open(os.path.join(WORK, "timeline.json")))
BEATS = tl["beats"]
TOTAL = tl["total"]
C, Cs, D, Eb, E, F, G, A, Bb, B = 0, 1, 2, 3, 4, 5, 7, 9, 10, 11


def st(i):
    return BEATS[i]["start"]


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
    b = bounds
    # 0 · abertura fria — drone baixo + pulso, cresce até o título
    title = st(17)
    add(bowed(26, title + 2, 0.8, 0.2, 0.4), 0.0, 0.55)                       # D1 drone
    pads(0.0, title, DM, 8.0, bright=0.28, gain=0.75)
    pulse(2.0, title - 1, 4.0, 50, 0.22)
    add(pad_chord(D, "m", 6.0, bright=0.7, gain=1.4), title, 0.6)               # acorde do título
    add(choir([62, 65, 69], 6.0), title, 0.35)
    # I · capítulo de funerais — piano esparso
    pads(b[1], b[2], DM, 8.0, bright=0.25, gain=0.55)
    sparse_piano(b[1] + 2, b[2], [62, 65, 69, 67, 65, 64, 62, 57], 2.4, 0.33)
    # II · viram, tomaram — tensão
    pads(b[2], b[3], [(G, "m"), (Eb, "M"), (Bb, "M"), (D, "M")], 7.0, bright=0.45, gain=0.7, choir_g=0.12)
    pulse(b[2] + 1, b[3] - 1, 3.5, 45, 0.18)
    # III · três respostas — mistério longo, com piano que entra e sai
    pads(b[3], b[4], MYST, 8.0, bright=0.35, gain=0.62, choir_g=0.10, breath=0.4)
    piano_line(b[3] + 60, b[3] + 120, MYST, 8.0, 0.5, 0.30, gain=0.55)
    piano_line(b[4] - 70, b[4] - 6, MYST, 8.0, 0.5, 0.30, gain=0.55)
    # IV · contagem de 120 anos — tique-taque
    pads(b[4], b[5], [(A, "m"), (F, "M"), (D, "m"), (E, "M")], 7.0, bright=0.3, gain=0.6)
    tick(b[4] + 0.5, b[5] - 0.5, 1.0, 0.22)
    # V · Nefilins — escuro, timpanos
    pads(b[5], b[6], DARK, 7.0, bright=0.3, gain=0.72, choir_g=0.14)
    pulse(b[5] + 1, b[6] - 2, 4.0, 42, 0.26)
    # VI · sequestrada — corte seco e ostinato investigativo
    pads(b[6] + 2.5, b[7], [(D, "m"), (Bb, "M"), (F, "M"), (C, "M")], 8.0, bright=0.3, gain=0.5)
    piano_line(b[6] + 2.5, b[7] - 2, [(D, "m"), (Bb, "M"), (F, "M"), (C, "M")], 8.0, 0.42, 0.32, gain=0.6)
    # VII · Pedro e Judas — coro sombrio
    pads(b[7], b[8], [(G, "m"), (Eb, "M"), (C, "m"), (D, "M")], 8.0, bright=0.25, gain=0.65, choir_g=0.18, breath=0.3)
    # VIII · a resposta — cresce, silêncio no "drop", graça em Fá maior
    drop = st(126)
    grace = st(132)
    pads(b[8], drop, DM, 7.0, bright=0.45, gain=0.72, choir_g=0.10)
    pulse(b[8] + 1, drop - 1, 3.5, 48, 0.22)
    add(bowed(29, grace - drop + 1, 0.5, 0.15, 0.3), drop + 2.5, 0.35)          # nota grave solitária
    add(pad_chord(F, "M", 7.0, bright=0.65, gain=1.2), grace, 0.55)
    add(choir([65, 69, 72], 7.0), grace, 0.30)
    pads(grace + 6.5, b[9], GRACE, 7.0, bright=0.5, gain=0.62)
    sparse_piano(grace + 7, b[9], [72, 69, 65, 67, 69, 72, 74, 72], 1.8, 0.30)
    # IX · o céu desceu de novo — esperança
    pads(b[9], b[10], HOPE, 6.0, bright=0.6, gain=0.72, choir_g=0.16)
    for k, t in enumerate(np.arange(b[9] + 6, b[10] - 6, 12.0)):
        synth.melody(HOPE[(k * 2) % len(HOPE)][0], "M", t, 6.0, "A" if k % 2 == 0 else "C", 0.45, 0, 0.5, ens=2, gain=0.5)
    # X · final — calmo e quente
    pads(b[10], TOTAL, GRACE, 8.0, bright=0.45, gain=0.55)
    piano_line(b[10] + 4, TOTAL - 4, GRACE, 8.0, 0.55, 0.30, gain=0.55)
    add(pad_chord(F, "M", 8.0, bright=0.5, gain=1.0), TOTAL - 8.5, 0.5)
    # silêncios dramáticos
    dip(st(97) - 0.05, st(97) + 2.4)           # "hijacked"
    dip(drop - 0.05, drop + 2.4, 0.04)         # "verse 6"
    dip(st(129), st(132) - 0.1, 0.35)          # luto contido até a graça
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
