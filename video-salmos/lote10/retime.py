"""Refaz o tempo das palavras de algumas frases de uma timeline (quando o alinhamento
espremeu várias palavras no mesmo instante ou deixou uma palavra longa demais).
Uso: python lote10/retime.py rXX idx1 idx2 ...
Transcreve só o trecho dessas frases com o Whisper,
casa palavra a palavra e grava de volta em lote10/timeline_rXX.json (cópia em .bak)."""
import difflib, json, re, shutil, subprocess, sys, unicodedata
import soundfile as sf
from faster_whisper import WhisperModel

v, idxs = sys.argv[1], {int(x) for x in sys.argv[2:]}
tlp = f"lote10/timeline_{v}.json"
tl = json.load(open(tlp, encoding="utf-8"))
fr = [f for f in tl["frases"] if f["idx"] in idxs]
t0 = max(0.0, min(f["inicio"] for f in fr) - 3); t1 = max(f["fim"] for f in fr) + 3
tmp = f"/tmp/claude-0/retime_{v}.wav"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t0), "-t", str(t1 - t0),
                "-i", f"work/{v}/narracao.wav", "-ar", "16000", "-ac", "1", tmp], check=True)
a, _ = sf.read(tmp, dtype="float32")

def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))

m = WhisperModel("small", device="cpu", compute_type="int8", cpu_threads=2)
segs, _ = m.transcribe(a, language="pt", word_timestamps=True)  # sem initial_prompt: com ele o Whisper alucina
ww = [(norm(w.word), t0 + w.start, t0 + w.end) for s in segs for w in s.words if norm(w.word)]
sw = [(f, w) for f in fr for w in f["palavras"]]
sm = difflib.SequenceMatcher(a=[norm(w["w"]) for _, w in sw], b=[x[0] for x in ww], autojunk=False)
tempos = [None] * len(sw)
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == "equal" or (op == "replace" and i2 - i1 == j2 - j1):
        for k in range(i2 - i1): tempos[i1 + k] = (ww[j1 + k][1], ww[j1 + k][2])
    elif op == "replace":  # quantidades diferentes: reparte o trecho por igual
        ini, fim = ww[j1][1], ww[j2 - 1][2]; n = i2 - i1
        for k in range(n): tempos[i1 + k] = (ini + (fim - ini) * k / n, ini + (fim - ini) * (k + 1) / n)
# palavras que o Whisper não ouviu: reparte entre as vizinhas; numa pausa longa,
# elas ficam coladas na palavra seguinte (a pausa vem antes da frase, não no meio dela)
i = 0
while i < len(tempos):
    if tempos[i] is not None: i += 1; continue
    j = i
    while j < len(tempos) and tempos[j] is None: j += 1
    k = j - i
    ant = tempos[i - 1][1] if i > 0 else sw[i][1]["ini"]
    pro = tempos[j][0] if j < len(tempos) else ant + 0.35 * k
    if pro - ant > 0.45 * k + 1.0: ant = pro - 0.35 * k
    passo = max(0.05, (pro - ant) / k)
    for n in range(k): tempos[i + n] = (ant + passo * n, ant + passo * (n + 1))
    i = j
casadas = sum(1 for op, i1, i2, *_ in sm.get_opcodes() if op == "equal" for _ in range(i2 - i1))
shutil.copy(tlp, tlp + ".bak")
ult = None
for (f, w), (ini, fim) in zip(sw, tempos):
    if ult is not None and ini < ult: ini = ult
    w["ini"], w["fim"] = round(ini, 2), round(max(fim, ini + 0.05), 2); ult = w["fim"]
for f in fr:
    p = f["palavras"]
    print(f["idx"], f"{p[0]['ini']:.2f}-{p[-1]['fim']:.2f}", " ".join(f"{w['w']}[{w['ini']:.2f}]" for w in p))
json.dump(tl, open(tlp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"ok {v}: {casadas}/{len(sw)} palavras casadas no trecho")
