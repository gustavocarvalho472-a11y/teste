#!/usr/bin/env python3
"""seg.py file a b [db=-38] : speech runs (start-end) between a and b, split at pauses >= .12 s"""
import sys, subprocess, numpy as np
f, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); th = float(sys.argv[4]) if len(sys.argv) > 4 else -38
x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(b - a), '-i', f, '-vn', '-ac', '1', '-ar', '16000', '-af', 'highpass=f=120', '-f', 'f32le', '-']), np.float32)
fr = x[:len(x) // 320 * 320].reshape(-1, 320); db = 20 * np.log10(np.sqrt((fr ** 2).mean(1)) + 1e-9); ref = np.percentile(db, 95); on = db > max(th, ref - 30)
runs = []; s = None; gap = 0
for i, v in enumerate(on):
    if v:
        if s is None: s = i
        gap = 0; e = i
    elif s is not None:
        gap += 1
        if gap >= 6: runs.append((s, e)); s = None
if s is not None: runs.append((s, e))
print(' '.join(f'{a + p * .02:.2f}-{a + (q + 1) * .02:.2f}' for p, q in runs))
