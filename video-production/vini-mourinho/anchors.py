#!/usr/bin/env python3
"""anchors.py : when a narration beat is voiced again, maps the phrase starts of the first voicing (used in build_full.py) to the new ones -> anchors.json"""
import re, json
def L(f):
    d = {}
    for l in open(f):
        m = re.match(r'([A-O]\d\d) ([\d.]+) \| ?(.*)', l)
        if m: d[m[1]] = (float(m[2]), [float(x.split('(')[0]) for x in m[3].split()])
    return d
o, n = L('build/pauses_old.txt'), L('build/pauses.txt'); out = {}
for k, (d0, a) in o.items():
    d1, b = n[k]
    if len(a) == len(b): P = list(zip(a, b))
    else:
        P = []
        for x in a:
            c = [y for y in b if abs(y - x * d1 / d0) < .3 and (not P or y > P[-1][1] + .2)]
            if c: P.append((x, min(c, key=lambda y: abs(y - x * d1 / d0))))
    out[k] = [[0, *[p[0] for p in P], d0], [0, *[p[1] for p in P], d1]]
    print(k, d0, d1, f'{len(P)}/{len(a)}', 'max shift', round(max(abs(p[0] - p[1]) for p in P + [(0, 0)]), 2))
json.dump(out, open('anchors.json', 'w'))
