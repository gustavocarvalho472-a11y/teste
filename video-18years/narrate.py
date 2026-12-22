"""Narração Kokoro (am_michael) para cada beat do script.py → /root/y18/narr/NNN.wav + timing.json
Uso: python3 narrate.py [--only 12,13]   (VOICE / SPEED por variável de ambiente)
"""
import json, os, re, sys
import numpy as np
import soundfile as sf

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import script

VOICE = os.environ.get("VOICE", "am_michael")
SPEED = float(os.environ.get("SPEED", "0.96"))
OUT = os.environ.get("NARR_DIR", "/root/y18/narr")
SR = 24000


def spoken(beat):
    s = beat["say"] or beat["t"]
    s = s.replace("*", "").replace("“", "").replace("”", "").replace("…", ",")
    s = re.sub(r"\bLORD\b", "Lord", s)
    s = re.sub(r"\bGOD\b", "God", s)
    s = re.sub(r"\bliveth\b", "liv-eth", s)       # "liveth" sozinho sai "live" (QA Whisper)
    s = re.sub(r"\bhast\b", "hass", s)            # "hast" sai "haste" (QA Whisper)
    return re.sub(r"\s+", " ", s).strip()


def sentences(s):
    parts = re.split(r"(?<=[.!?:;])\s+", s)
    out, cur = [], ""
    for p in parts:                      # junta frases muito curtas para manter a prosódia
        if cur and len(cur) + len(p) < 140:
            cur += " " + p
        else:
            if cur:
                out.append(cur)
            cur = p
    if cur:
        out.append(cur)
    return out


def main():
    from kokoro_onnx import Kokoro
    tts = Kokoro(os.path.expanduser("~/tts/kokoro-v1.0.onnx"), os.path.expanduser("~/tts/voices-v1.0.bin"))
    os.makedirs(OUT, exist_ok=True)
    only = None
    if "--only" in sys.argv:
        only = {int(x) for x in sys.argv[sys.argv.index("--only") + 1].split(",")}
    tpath = os.path.join(OUT, "timing.json")
    timing = json.load(open(tpath)) if os.path.exists(tpath) else {}
    for i, beat in enumerate(script.B):
        if only is not None and i not in only:
            continue
        text = spoken(beat)
        key = f"{VOICE}|{SPEED}|{text}"
        path = os.path.join(OUT, f"{i:03d}.wav")
        if str(i) in timing and timing[str(i)]["key"] == key and os.path.exists(path):
            continue
        chunks = []
        for s in sentences(text):
            a, sr = tts.create(s, voice=VOICE, speed=SPEED, lang="en-us")
            # corta silêncio das pontas
            nz = np.where(np.abs(a) > 0.01)[0]
            if len(nz):
                a = a[max(0, nz[0] - 240): nz[-1] + 1200]
            chunks.append(a)
            chunks.append(np.zeros(int(0.16 * sr), dtype=np.float32))
        audio = np.concatenate(chunks[:-1]) if chunks else np.zeros(SR // 2, np.float32)
        sf.write(path, audio, SR)
        timing[str(i)] = {"key": key, "dur": round(len(audio) / SR, 3), "text": text}
        print(f"{i:03d} {len(audio) / SR:5.1f}s  {text[:70]}", flush=True)
        json.dump(timing, open(tpath, "w"), indent=0)
    tot = sum(timing[str(i)]["dur"] + script.B[i]["p"] for i in range(len(script.B)) if str(i) in timing)
    print(f"TOTAL ~{tot / 60:.1f} min")


if __name__ == "__main__":
    main()
