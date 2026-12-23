#!/usr/bin/env python3
"""pauses.py : start second of every phrase in each narration beat (pause >= .16 s under -42 dB), next to the text"""
import subprocess, numpy as np, json
L = [l.strip().split('|', 1) for l in open('lines.txt') if '|' in l]; D = json.load(open('assets/vo/durations.json'))
for i, t in L:
    x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-i', f'assets/vo/{i}.mp3', '-ac', '1', '-ar', '16000', '-f', 'f32le', '-']), np.float32)
    f = x[:len(x) // 160 * 160].reshape(-1, 160); q = 20 * np.log10(np.sqrt((f ** 2).mean(1)) + 1e-9) < -42; st = []; n = 0
    for k, s in enumerate(q):
        if s: n += 1
        else:
            if n >= 16: st.append((round(k / 100, 2), n / 100))
            n = 0
    print(f"{i} {D[i]:.2f} | " + ' '.join(f"{a}({b:.2f})" for a, b in st) + '\n    ' + t)
