#!/usr/bin/env python3
"""msheet.py out.jpg file:a:b:step ... : exact-time frames (label = real second), 10 per row, cut marks from build/sc_*.json"""
import sys, subprocess, os, json
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw
out = sys.argv[1]; jobs = []
for spec in sys.argv[2:]:
    n, a, b, st = spec.split(':'); a, b, st = float(a), float(b), float(st); t = a
    while t < b - 1e-6: jobs.append((n, round(t, 2))); t += st
def grab(j):
    n, t = j; f = f'/tmp/claude-0/s/393193072728/scratchpad/ms_{n}_{t}.jpg'
    if not os.path.exists(f): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', f'assets/real/{n}.mp4', '-frames:v', '1', '-vf', 'scale=240:-2', f], check=True)
    return f
with ThreadPoolExecutor(8) as ex: fs = list(ex.map(grab, jobs))
W, H, c = 240, 150, 10; rows = []
im = Image.new('RGB', (c * W, (len(jobs) + c - 1) // c * H)); d = ImageDraw.Draw(im)
for i, ((n, t), f) in enumerate(zip(jobs, fs)):
    p = Image.open(f); x, y = i % c * W, i // c * H; im.paste(p, (x, y + 14)); d.text((x + 2, y + 1), f'{n[:10]} {t}', fill='yellow')
im.save(out, quality=78); print(len(jobs), 'frames')
