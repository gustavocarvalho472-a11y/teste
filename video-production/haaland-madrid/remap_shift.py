#!/usr/bin/env python3
"""remap_shift.py : after the new opening every later shot moved by the same whole number of frames; hard-link old frames, print the ranges to render"""
import json, os, shutil
O = json.load(open('build/timeline_v1.json'))['shots']; T = json.load(open('build/timeline.json')); N = T['shots']; d = len(O) - len(N)
sh = round((O[-1]['a'] - N[-1]['a']) * 25, 3); assert abs(sh - round(sh)) < .02, sh; sh = round(sh)
st = lambda s: {k: v for k, v in s.items() if k not in ('a', 'b')}
new = [k for k in range(len(N)) if k + d < 0 or st(N[k]) != st(O[k + d]) or abs(O[k + d]['a'] - N[k]['a'] - sh / 25) > .0015]; print('shift', sh, 'changed shots', new)
shutil.rmtree('build/frames2', ignore_errors=True); os.makedirs('build/frames2'); todo = []; at = lambda t: next((k for k, s in enumerate(N) if s['a'] <= t + 1e-6 < s['b']), len(N) - 1)
gaps = lambda t: next((k for k, s in enumerate(N) if s['a'] <= t + 1e-6 < s['b']), None)
for j in range(round(T['END'] * 25)):
    f = f'build/frames/{j + sh:05d}.jpg'
    if at(j / 25) not in new and os.path.exists(f): os.link(f, f'build/frames2/{j:05d}.jpg')
    else: todo.append(j)
r = []
for j in todo:
    if r and j == r[-1][1]: r[-1][1] = j + 1
    else: r.append([j, j + 1])
print(' '.join(f'{a}:{b}' for a, b in r)); open('build/todo.txt', 'w').write(''.join(f'{a} {b}\n' for a, b in r))
