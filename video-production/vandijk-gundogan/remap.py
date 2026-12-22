#!/usr/bin/env python3
"""Reuse rendered frames after a timing change: build/frames (old timeline) -> build/frames2 (new one), hard links. Prints ranges still to render."""
import json, os, sys, shutil
O = json.load(open(sys.argv[1]))['shots']; N = json.load(open('build/timeline.json')); S = N['shots']; force = {i for i, s in enumerate(S) if s['type'] in sys.argv[2].split(',')} if len(sys.argv) > 2 else set()
strip = lambda s: {k: v for k, v in s.items() if k not in ('a', 'b')}
at = lambda L, T: next((i for i, s in enumerate(L) if s['a'] <= T < s['b']), None)
shutil.rmtree('build/frames2', ignore_errors=True); os.makedirs('build/frames2'); todo = []
for j in range(round(N['END'] * 25)):
    k = at(S, j / 25); k = k if k is not None else len(S) - 1; off = (S[k]['a'] - O[k]['a']) * 25; i = round(j - off)
    ok = k not in force and strip(S[k]) == strip(O[k]) and abs(off - round(off)) < .02 and abs((S[k]['b'] - S[k]['a']) - (O[k]['b'] - O[k]['a'])) < .0015 and at(O, i / 25) in (k, None)
    f = f'build/frames/{i:05d}.jpg'
    if ok and os.path.exists(f): os.link(f, f'build/frames2/{j:05d}.jpg')
    else: todo.append(j)
r = []
for j in todo:
    if r and j == r[-1][1]: r[-1][1] = j + 1
    else: r.append([j, j + 1])
print(' '.join(f'{a}:{b}' for a, b in r))
