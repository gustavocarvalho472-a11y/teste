#!/usr/bin/env python3
"""Parallel local Whisper small (multilingual). asr_p.py lang win file[:a:b] ...  -> build/asr/<name>.txt (4 processes, 1 thread each)"""
import sys, os, subprocess, numpy as np
from concurrent.futures import ProcessPoolExecutor
M = "/opt/asr/sherpa-onnx-whisper-small"; rec = None
def one(job):
    global rec
    f, a, w, lang = job
    if rec is None:
        import sherpa_onnx
        rec = sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f"{M}/small-encoder.int8.onnx", decoder=f"{M}/small-decoder.int8.onnx", tokens=f"{M}/small-tokens.txt", language=lang, task="transcribe", num_threads=1)
    x = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-ss", str(a), "-t", str(w), "-i", f, "-vn", "-ac", "1", "-ar", "16000", "-f", "f32le", "-"]), dtype=np.float32)
    s = rec.create_stream(); s.accept_waveform(16000, x); rec.decode_stream(s); return f, a, s.result.text.strip()
if __name__ == "__main__":
    lang, w = sys.argv[1], float(sys.argv[2]); jobs = []
    for z in sys.argv[3:]:
        f, *r = z.split(":"); d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f])); a, b = (float(r[0]), min(d, float(r[1]))) if r else (0, d)
        while a < b - .5: jobs.append((f, round(a, 1), w, lang)); a += w
    os.makedirs("build/asr", exist_ok=True)
    with ProcessPoolExecutor(4) as ex:
        for f, a, t in ex.map(one, jobs): print(f"{os.path.basename(f)[:-4]} [{a:6.1f}] {t}", flush=True)
