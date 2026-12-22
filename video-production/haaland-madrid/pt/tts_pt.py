#!/usr/bin/env python3
"""PT-BR audio over the same picture: narrator (pm_alex) and translated real lines (pm_santa / pm_alex pitched as 2nd voice), every phrase starts where the English phrase starts.
A phrase that is too long is sped up (max 1.32x) and may run into the next pause; prints the ones that needed more than 1.2x. Output: pt/vo/*.wav + pt/slots.json"""
import json, os, subprocess, sys, re
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
D = os.path.dirname(os.path.abspath(__file__)); os.chdir(D + '/..'); os.makedirs('pt/vo', exist_ok=True)
A = json.load(open('build/audio.json')); ev = [e for e in A['events'] if e['kind'] in ('vo', 'nat')]; at = {}
for e in ev: at.setdefault(os.path.splitext(os.path.basename(e['f']))[0], []).append(e['at'])
starts = sorted(e['at'] for e in ev); END = A['END']
k = Kokoro('/opt/kokoro/kokoro-v1.0.onnx', '/opt/kokoro/voices-v1.0.bin'); V = {'N': ('pm_alex', 1.05), 'F': ('pm_santa', 1.0), 'G': ('pm_alex', 1.0)}
SAY = {'Haaland': 'Rálan', 'Mbappé': 'Embapê', 'Olise': 'Olissê', 'Michael': 'Máicol', 'Riquelme': 'Riquélme', 'Joselu': 'Rosselú', 'Hansi Flick': 'Rânsi Flíqui', 'Bayern': 'Báiern', 'Enrique': 'Enríque', 'Champions': 'Tchémpions', 'FA Cup': 'éf êi câp', 'Premier League': 'Premiêr Lígui', 'Erling': 'Érlin', 'Espanyol': 'Espanhol', 'Michael Olise': 'Máicol Olissê', 'City': 'Cíti'}
def tts(t, v, sp):
    for a, b in SAY.items(): t = t.replace(a, b)
    s, sr = k.create(t, voice=V[v][0], speed=sp, lang='pt-br', sentence_pause=.22, clause_pause=.08); q = np.abs(s) > .008; i = np.where(q)[0]; return s[max(0, i[0] - 480):i[-1] + 1200], sr
only = sys.argv[1:]; slots = json.load(open('pt/slots.json')) if only and os.path.exists('pt/slots.json') else []; slots = [s for s in slots if s['id'] not in only]
for l in open('pt/lines_pt.txt'):
    if l[0] == '#' or '|' not in l: continue
    i, v, body = l.strip().split('|', 2); base = re.sub(r'(?<=[a-z0-9A-Z])[qb]$', '', i) if i not in at else i
    if only and i not in only: continue
    segs = [(float(x.split('@', 1)[0]), x.split('@', 1)[1].strip()) for x in body.split(' ~ ')]
    for t0 in at[base]:
        nxt = next((s for s in starts if s > t0 + .01), END); cur = 0
        for n, (s0, tx) in enumerate(segs):
            a = max(t0 + s0, cur + .06); lim = (t0 + segs[n + 1][0] if n + 1 < len(segs) else nxt) - .1; w, sr = tts(tx, v, V[v][1]); need = len(w) / sr / (lim - a)
            if need > 1: sp = min(1.32, need) * V[v][1]; w, sr = tts(tx, v, sp)
            f = f'pt/vo/{i}_{n}.wav'; sf.write(f, w, sr); d = len(w) / sr; cur = a + d; slots.append(dict(id=i, n=n, v=v, f=f, at=round(a, 3), dur=round(d, 3)))
            if need > 1.2 or cur > nxt: print(i, n, f'precisa {need:.2f}x', f'passa {cur - nxt:.2f}s' if cur > nxt else '', tx[:60], flush=True)
json.dump(sorted(slots, key=lambda s: s['at']), open('pt/slots.json', 'w'), indent=0, ensure_ascii=False); print('ok', len(slots))
