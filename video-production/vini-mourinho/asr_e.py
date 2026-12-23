#!/usr/bin/env python3
"""asr_e.py win file[:a:b] ... : asr_fast.py in up to 4 parallel processes; writes build/asr/<file>.txt"""
import sys, os, subprocess
from concurrent.futures import ThreadPoolExecutor
w = float(sys.argv[1]); jobs = []; os.makedirs("build/asr", exist_ok=True)
for z in sys.argv[2:]:
    f, *r = z.split(":"); p = f"assets/real/{f}.mp4"; d = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p])); a, b = (float(r[0]), min(d, float(r[1]))) if r else (0, d)
    n = max(1, round((b - a) / 150)); s = w * max(1, -(-(b - a) // (n * w)))
    while a < b - 1: jobs.append((f, a, min(b, a + s))); a += s
run = lambda j: (j, subprocess.run(["python3", "asr_fast.py", f"assets/real/{j[0]}.mp4", "en", str(w), str(j[1]), str(j[2])], capture_output=True, text=True).stdout)
out = {}
with ThreadPoolExecutor(4) as ex:
    for (f, a, b), t in ex.map(run, jobs): out[f] = out.get(f, "") + t; open(f"build/asr/{f}.txt", "w").write(out[f])
