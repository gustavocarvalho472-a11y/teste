#!/usr/bin/env python3
"""env2.py FILE a b : speech/pauses (>=.12 s under peak-26 dB) between a and b, in source seconds"""
import subprocess, sys, numpy as np
for z in sys.argv[1:]:
    f, a, b = z.split(':'); a, b = float(a), float(b)
    x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(b - a), '-i', f'assets/real/{f}.mp4', '-vn', '-ac', '1', '-ar', '16000', '-af', 'highpass=f=90', '-f', 'f32le', '-']), np.float32)
    F = x[:len(x) // 160 * 160].reshape(-1, 160); d = 20 * np.log10(np.sqrt((F ** 2).mean(1)) + 1e-9); th = np.percentile(d, 95) - 24; q = d < th; out = []; s = None
    for k, v in enumerate(list(q) + [False]):
        if v and s is None: s = k
        if not v and s is not None:
            if k - s >= 12: out.append(f'{a + s / 100:.2f}-{a + k / 100:.2f}')
            s = None
    print(f, 'pauses:', ' '.join(out))
