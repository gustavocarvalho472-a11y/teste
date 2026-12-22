"""Trilha + sound design + mixagem de "The Missing Years" (Jesus dos 12 aos 30).
  python3 music.py [music|sfx|mix]   → /root/y18/music.wav, sfx.wav, mix.wav
Usa o sintetizador do toolkit (synth.py). Ideia central: o "Tema de Nazaré" (piano, Fá maior) nasce quando Jesus
volta para casa (Lucas 2:51), reaparece em cada cena da vida escondida e volta inteiro, com coro, quando a voz
do céu é explicada e em "accepted in the beloved". Os índices de beat (st(n)) seguem script.py.
"""
import json, os, sys, wave
import numpy as np

sys.path.insert(0, os.environ.get("TOOLKIT", "/root/video-ilustracao"))
import synth
from synth import add, pad_chord, choir, piano, bowed, timpani, whoosh, cymbal_swell, bell, heartbeat, lp, hp, SR

WORK = "/root/y18"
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

# "Tema de Nazaré": 4 compassos sobre GRACE (Fá · Dó · Ré m · Si b). (tempo em frações do acorde, nota MIDI)
NAZ = [[(0.0, 69), (0.25, 72), (0.5, 77), (0.75, 76)], [(0.0, 76), (0.375, 74), (0.5, 72), (0.75, 67)],
       [(0.0, 69), (0.25, 74), (0.5, 77), (0.75, 74)], [(0.0, 74), (0.5, 72), (0.75, 70)]]


def nazareth(t0, t1, clen=6.0, vel=0.36, gain=0.8, bright=0.42, pad=0.55, choir_g=0.0, bass=True, octave=0):
    """o tema da casa: volta sempre que o roteiro fala da vida escondida."""
    pads(t0, t1, GRACE, clen, bright=bright, gain=pad, choir_g=choir_g)
    t, k = t0, 0
    while t < t1 - 1.0:
        for frac, m in NAZ[k % 4]:
            tt = t + frac * clen
            if tt < t1 - 0.6:
                add(piano(m + octave, 3.6, vel), tt, gain, pan=-0.12)
        if bass:
            add(piano(36 + GRACE[k % 4][0] + (0 if GRACE[k % 4][0] > 4 else 12), 4.5, vel * 0.8), t, gain * 0.7, pan=0.1)
        t += clen
        k += 1


def build_music():
    synth.setup(TOTAL)
    b = bounds          # b[1]=I o menino · b[2]=II Índia/Inglaterra · b[3]=III os vizinhos · b[4]=IV a cidade queimada
    #                     b[5]=V José · b[6]=VI por que trinta · b[7]=VII a voz · b[8]=VIII a palavra que falta · b[9]=IX atrasado
    # 0 · abertura: drone + pulso; a voz (coro); corte seco e silêncio na pergunta
    voice0, ask, fill, title = st(4), st(6), st(7), st(13)
    add(bowed(26, voice0 + 1, 0.8, 0.2, 0.4), 0.0, 0.55)
    pads(0.0, voice0, MYST, 7.0, bright=0.28, gain=0.70)
    add(pad_chord(F, "M", 5.0, bright=0.65, gain=1.2), voice0, 0.5)
    add(choir([65, 69, 72, 77], 5.0), voice0, 0.34)
    pads(st(5) + 0.4, ask, [(D, "m")], 8.0, bright=0.24, gain=0.60)
    pads(fill, title, EAST, 7.0, bright=0.30, gain=0.70)
    pulse(fill + 0.5, st(12) - 0.5, 3.5, 50, 0.22)
    sparse_piano(st(12), title - 1, [69, 72, 77, 76], 2.2, 0.30)
    add(pad_chord(F, "M", 6.0, bright=0.7, gain=1.4), title, 0.55)
    add(choir([65, 69, 72], 6.0), title, 0.34)
    # I · o menino: busca (ostinato + relógio) → a resposta (coro) → ele volta para casa: nasce o tema
    find, home, one = st(18), st(24), st(26)
    pads(b[1], find, DM, 6.0, bright=0.30, gain=0.56)
    piano_line(b[1] + 1, find - 0.5, DM, 6.0, 0.40, 0.30, gain=0.55)
    tick(st(16), find - 0.4, 0.8, 0.16)
    pads(find, st(21), GRACE, 6.0, bright=0.40, gain=0.56)
    add(choir([65, 69, 72], 7.0), st(21), 0.26)
    pads(st(21), home, HOPE, 6.0, bright=0.46, gain=0.60)
    nazareth(home, one - 0.2, 6.0, vel=0.32)
    pads(st(27), b[2], GRACE, 7.0, bright=0.32, gain=0.46)
    # II · as teorias: Oriente (quinta aberta, cordas), "Lies" seco, Inglaterra pastoral, Tomé estranho
    lies, eng, thom, john = st(37), st(38), st(40), st(42)
    add(bowed(38, st(36) - b[2], 0.6, 0.2, 0.5), b[2], 0.34)
    pads(b[2], st(36), EAST, 7.0, bright=0.30, gain=0.56)
    for k, t in enumerate(np.arange(st(30) + 1.0, st(36) - 4, 7.0)):
        for j, m in enumerate([74, 77, 79, 81, 79] if k % 2 == 0 else [81, 79, 77, 74, 72]):
            add(piano(m, 3.0, 0.26), t + j * 0.62, 0.55, pan=0.25)
    pulse(st(31), st(36), 3.5, 48, 0.18)
    pads(st(36), lies - 0.35, [(A, "M")], 6.0, bright=0.45, gain=0.70)
    pads(eng, thom, [(F, "M"), (Bb, "M"), (C, "M"), (F, "M")], 4.0, bright=0.48, gain=0.56)
    sparse_piano(eng + 0.5, thom - 1, [72, 74, 77, 74, 72, 69], 1.4, 0.26)
    pads(thom, john, DARK, 5.0, bright=0.24, gain=0.62, choir_g=0.08, breath=0.6)
    pads(john, st(44), MYST, 6.0, bright=0.38, gain=0.58)
    nazareth(st(44), b[3] - 0.5, 6.0, vel=0.28, gain=0.7, pad=0.46)
    # III · pergunte aos vizinhos: investigação leve → a resposta (Nazaré) → "ninguém percebeu" (silêncio)
    ans, noticed = st(54), st(56)
    INV = [(D, "m"), (Bb, "M"), (F, "M"), (C, "M")]
    pads(b[3], ans - 0.4, INV, 7.0, bright=0.30, gain=0.50)
    piano_line(b[3] + 1, ans - 1.5, INV, 7.0, 0.42, 0.28, gain=0.52)
    tick(b[3] + 0.5, ans - 1.5, 1.0, 0.12)
    nazareth(ans + 0.2, noticed - 0.3, 6.0, vel=0.38, choir_g=0.10)
    pads(st(57), b[4], [(D, "m"), (Bb, "M"), (G, "m"), (C, "M")], 5.0, bright=0.30, gain=0.50)
    sparse_piano(st(57), b[4] - 1, [69, 77, 76, 72, 74, 70], 2.0, 0.25)
    # IV · o carpinteiro e a cidade queimada: calor → tensão/tímpano → reconstrução → jugos → "Vinde a mim"
    scar, rebuilt, justin, hear, bench = st(62), st(66), st(69), st(73), st(75)
    pads(b[4], scar, GRACE, 5.0, bright=0.36, gain=0.52)
    add(bowed(26, rebuilt - scar + 1, 0.8, 0.2, 0.5), scar, 0.46)
    pads(scar, rebuilt, DARK, 5.0, bright=0.28, gain=0.70, choir_g=0.10, breath=0.5)
    pulse(scar + 1, st(64) - 0.6, 2.4, 44, 0.26)
    pulse(st(65), rebuilt - 0.5, 3.2, 40, 0.24)
    pads(rebuilt, justin, INV, 7.0, bright=0.34, gain=0.52)
    pads(justin, hear, GRACE, 6.0, bright=0.38, gain=0.52)
    sparse_piano(justin + 1, hear - 1.5, [69, 72, 74, 72, 70, 69, 67, 65], 2.3, 0.26)
    add(choir([65, 69, 72, 77], 10.0), st(74), 0.24)
    nazareth(st(74), b[5] - 0.4, 6.0, vel=0.34, choir_g=0.06)
    # V · José: violoncelo sozinho, luto; termina quente em "He's been there"
    gone, been = st(79), st(85)
    pads(b[5], gone, [(D, "m"), (G, "m"), (Bb, "M"), (A, "M")], 6.0, bright=0.24, gain=0.50)
    for k, t in enumerate(np.arange(b[5] + 1.5, gone - 4, 7.5)):
        synth.melody([D, G][k % 2], "m", t, 6.0, "B", 0.36, -1, 0.35, gain=0.40)
    pads(gone + 0.4, st(81), [(Bb, "M"), (G, "m"), (D, "m")], 6.0, bright=0.26, gain=0.50)
    nazareth(st(81), been, 7.0, vel=0.28, pad=0.44, octave=-12, bass=False)
    add(pad_chord(F, "M", 6.0, bright=0.5, gain=1.0), been, 0.5)
    # VI · por que trinta: ampulheta (relógio), solene, sobe em "no escuro"
    pads(b[6], st(93), MYST, 6.0, bright=0.32, gain=0.54, choir_g=0.05)
    tick(b[6] + 0.3, st(90), 1.0, 0.14)
    pulse(st(88), st(92), 3.0, 46, 0.18)
    pads(st(93), b[7] - 0.2, HOPE, 5.0, bright=0.42, gain=0.58)
    # VII · a voz: rio calmo → céus abertos → coro cheio → silêncio na pergunta → tema de Nazaré completo
    opened, voice, what, first, lived, all_ = st(97), st(98), st(99), st(100), st(101), st(102)
    pads(b[7], opened, GRACE, 6.0, bright=0.34, gain=0.50)
    pads(opened, voice, [(C, "M")], 5.0, bright=0.55, gain=0.72, choir_g=0.16)
    add(pad_chord(F, "M", 7.5, bright=0.75, gain=1.35), voice + 0.1, 0.58)
    add(choir([65, 69, 72, 77], 7.5), voice + 0.1, 0.40)
    pads(what + 3.0, first, [(D, "m"), (Bb, "M")], 3.0, bright=0.28, gain=0.44)
    pads(first, lived, [(Bb, "M"), (C, "M")], 2.7, bright=0.50, gain=0.60, choir_g=0.12)
    nazareth(lived, all_ + 3.4, 4.6, vel=0.44, gain=0.9, bright=0.55, pad=0.66, choir_g=0.16)
    # VIII · o deserto: drone, pulsos; silêncio em "falta uma palavra"; acorde em BELOVED
    stone, catch, bel, perf, whisper = st(105), st(106), st(107), st(108), st(109)
    add(bowed(24, catch - b[8] + 0.5, 0.8, 0.2, 0.5), b[8], 0.5)
    pads(b[8], catch, DARK, 5.0, bright=0.26, gain=0.70, choir_g=0.10, breath=0.6)
    pulse(b[8] + 1, stone - 0.5, 2.5, 42, 0.28)
    add(pad_chord(F, "M", 5.5, bright=0.6, gain=1.15), bel + 0.1, 0.5)
    add(choir([65, 69, 72], 5.5), bel + 0.1, 0.30)
    pads(perf, whisper, GRACE, 3.0, bright=0.42, gain=0.54)
    pads(whisper, b[9], DM, 5.0, bright=0.24, gain=0.52)
    # IX · quem se sente atrasado: tema baixo → "por isso ele veio" sobe → Amado (sino + coro) → final quente
    best, came, paul, there, chal = st(114), st(115), st(116), st(117), st(118)
    nazareth(b[9], best, 7.0, vel=0.28, pad=0.46)
    pads(best, came, [(D, "m"), (Bb, "M")], 4.0, bright=0.30, gain=0.50)
    pads(came, paul, [(Bb, "M"), (C, "M")], 3.2, bright=0.50, gain=0.66, choir_g=0.14)
    pads(paul, chal, [(F, "M"), (C, "M"), (Bb, "M"), (F, "M")], 3.0, bright=0.62, gain=0.74, choir_g=0.22)
    synth.melody(F, "M", paul + 0.3, 5.5, "A", 0.44, 0, 0.5, ens=2, gain=0.42)
    synth.melody(Bb, "M", there + 0.3, 5.0, "A", 0.44, 0, 0.5, ens=2, gain=0.42)
    nazareth(chal, TOTAL - 5, 6.0, vel=0.36, pad=0.52)
    add(pad_chord(F, "M", 8.0, bright=0.5, gain=1.0), TOTAL - 8.0, 0.5)
    # silêncios dramáticos
    dip(ask - 0.35, fill - 0.05, 0.03)                       # "So pleased with what?"
    dip(one - 0.10, st(27) - 0.1, 0.10)                      # uma frase para dezoito anos
    dip(lies - 0.30, eng - 0.15, 0.03)                       # "Lies, lies, lies"
    dip(noticed - 0.10, st(57) - 0.1, 0.05)                  # ninguém percebeu
    dip(st(64) - 0.4, st(64) + 0.1, 0.05)                    # Roma responde
    dip(hear - 0.10, st(74) - 0.1, 0.10)                     # agora escute
    dip(gone - 0.10, gone + 1.8, 0.10)                       # o sino de José
    dip(what - 0.15, what + 2.6, 0.04)                       # "Pleased with what?"
    dip(catch - 0.05, bel - 0.05, 0.06)                      # falta uma palavra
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
    # a bancada: batidas espaçadas onde a oficina aparece (não competem com a voz)
    for i, times in {25: (0.3, 1.1, 1.9), 44: (2.6, 3.4), 60: (0.1, 0.8), 75: (3.6, 4.4, 5.2), 101: (0.2, 1.0, 1.8)}.items():
        for k, dt in enumerate(times):
            add(knock(400 + 35 * (k % 2), 0.9), st(i) + dt, 0.20, pan=0.35)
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
