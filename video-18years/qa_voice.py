"""QA de pronúncia ANTES do render: transcreve cada narr/NNN.wav (faster-whisper) e compara com o texto falado.
Uso: python3 qa_voice.py [--only 6,12]   → lista beats com palavras trocadas (prováveis erros de pronúncia)."""
import difflib, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import script
from narrate import spoken, OUT
from faster_whisper import WhisperModel
import numpy as np, soundfile as sf
from scipy.signal import resample_poly

def norm(s):
    s = s.lower().replace("’", "'")
    s = re.sub(r"[^a-z0-9' ]+", " ", s)
    return s.split()

only = None
if "--only" in sys.argv:
    only = {int(x) for x in sys.argv[sys.argv.index("--only") + 1].split(",")}
m = WhisperModel("small.en", device="cpu", compute_type="int8")
bad = {}
for i, bt in enumerate(script.B):
    if only and i not in only:
        continue
    ref = bt["t"].replace("*", "")
    x, sr = sf.read(os.path.join(OUT, f"{i:03d}.wav"), dtype="float32")
    if x.ndim > 1:
        x = x.mean(1)
    x = resample_poly(x, 16000, sr).astype(np.float32)          # o decodificador do faster-whisper (av) falha aqui
    segs, _ = m.transcribe(x, beam_size=5, language="en")
    hyp = " ".join(s.text for s in segs)
    a, b = norm(ref), norm(hyp)
    diffs = [(" ".join(a[i1:i2]), " ".join(b[j1:j2])) for op, i1, i2, j1, j2 in
             difflib.SequenceMatcher(None, a, b).get_opcodes() if op != "equal"]
    if diffs:
        bad[i] = diffs
        print(f"{i:03d}", diffs, flush=True)
json.dump(bad, open(os.path.join(OUT, "qa.json"), "w"), indent=1)
print("QA FIM", len(bad), "beats com diferença")
