#!/usr/bin/env python3
"""remap3.py OLD.json OLD_FRAMES NEW_FRAMES : same timing, some shots changed -> hard-link the frames whose shot is identical, write build/todo.txt with the ranges to render"""
import json, os, shutil, sys
O = json.load(open(sys.argv[1])); T = json.load(open('build/timeline.json')); F, G = sys.argv[2], sys.argv[3]; assert O['END'] == T['END'], (O['END'], T['END'])
def at(S, t): return next((s for s in S if s['a'] <= t + 1e-6 < s['b']), None)
shutil.rmtree(G, ignore_errors=True); os.makedirs(G); r = []; n = round(T['END'] * 25)
for j in range(n):
    f = f'{F}/{j:05d}.jpg'
    if at(O['shots'], j / 25) == at(T['shots'], j / 25) and os.path.exists(f): os.link(f, f'{G}/{j:05d}.jpg')
    elif r and r[-1][1] == j: r[-1][1] = j + 1
    else: r.append([j, j + 1])
print(sum(b - a for a, b in r), 'frames to render of', n, r); open('build/todo.txt', 'w').write(''.join(f'{a} {b}\n' for a, b in r))
