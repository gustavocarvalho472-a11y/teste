#!/usr/bin/env python3
"""chk_subs.py : transcribes the final mix inside each soundbite subtitle window, to check that text and voice match"""
import json, re, sys
from concurrent.futures import ProcessPoolExecutor
import asr_p
if __name__ == '__main__':
    T = json.load(open('build/timeline.json'))['shots']; W = []
    for s in T:
        for x, y, z in s.get('subs', []):
            a, b = s['a'] + x, s['a'] + y; z = re.sub('<[^>]+>', '', z)
            if W and W[-1][2] == z: continue
            W.append([a, b, z])
    L = [W[i] + [min(W[i][1], W[i + 1][0]) if i + 1 < len(W) and W[i + 1][0] > W[i][0] else W[i][1]] for i in range(len(W))]
    k, n = map(int, sys.argv[1].split('/')) if len(sys.argv) > 1 else (0, 1); L = L[k::n]
    lang = lambda a: 'en' if any(l <= a < h for l, h in EN) else 'es'
    ev = json.load(open('build/audio.json'))['events']; EN = [(e['at'] - .1, e['at'] + 12.5) for e in ev if 'KOM' in e['f']]
    J = [('build/final_audio.wav', max(0, a - .1), min(e, a + 6) - a + .2, lang(a)) for a, b, z, e in L]
    if len(sys.argv) > 2: J = [j for j in J if j[1] >= float(sys.argv[2])]   # second argument: only from this second on
    J.sort(key=lambda j: j[3])
    for lg in ('en', 'es'):
        jj = [j for j in J if j[3] == lg]
        with ProcessPoolExecutor(2) as ex:
            for j, r in zip(jj, ex.map(asr_p.one, jj)): print(f"{j[1]:.1f}+{j[2]:.1f} | {next(z for a, b, z, e in L if abs(max(0, a - .1) - j[1]) < .001)} | {r[2]}", flush=True)
