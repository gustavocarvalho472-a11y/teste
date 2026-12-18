#!/usr/bin/env python3
"""English .srt: narration split by sentence (timed by length) + soundbite subtitles taken from the timeline shots."""
import json, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A = json.load(open('build/audio.json')); D = json.load(open('assets/vo/durations.json')); TL = json.load(open('build/timeline.json'))
L = dict(l.strip().split('|', 1) for l in open('lines.txt') if '|' in l)
NUM = {'twenty twenty-four': '2024', 'twenty twenty-five': '2025', 'twenty twenty-six': '2026', 'twenty thirteen': '2013', 'twenty fourteen': '2014', 'twenty fifteen': '2015', 'twenty thirty': '2030',
       'twenty-four hours': '24 hours', 'seventeen years and two hundred and forty-six days': '17 years and 246 days', 'seventeen-year-old': '17-year-old', 'twenty-year-old': '20-year-old',
       'two hundred and sixty minutes': '260 minutes', 'ninety-nine minutes': '99 minutes', 'Twenty-one games': '21 games', 'Eight goals': '8 goals', 'Eight assists': '8 assists', 'seven goals': '7 goals',
       'ten league goals': '10 league goals', 'Six Premier League titles': 'Six Premier League titles', 'three-one': '3-1', 'Four-three': '4-3', 'One-nil': '1-0', 'Eighty minutes': '80 minutes'}
cues = []
for e in A['events']:
    if e['kind'] != 'vo': continue
    i = os.path.splitext(os.path.basename(e['f']))[0]; txt = L[i]
    for a, b in NUM.items(): txt = txt.replace(a, b)
    parts = [s for s in re.split(r'(?<=[.?!])\s+', txt) if s]
    def split(p):
        if len(p) <= 84: return [p]
        cs = [m.end() for m in re.finditer(r', ', p)]
        if not cs: return [p]
        k = min(cs, key=lambda c: abs(c - len(p) / 2)); return split(p[:k].strip()) + split(p[k:].strip())
    parts = [q for p in parts for q in split(p)]; tot = sum(len(p) for p in parts); t = e['at']
    for p in parts: dd = D[i] * len(p) / tot; cues.append((t, t + dd, p)); t += dd
for s in TL['shots']:
    for x, y, z in s.get('subs', []): cues.append((s['a'] + max(0, x), min(s['b'], s['a'] + y), re.sub(r'<[^>]+>', '', z)))
cues.sort(); out = []
for a, b, p in cues:
    if out and out[-1][2] == p and a - out[-1][1] < .3: out[-1] = (out[-1][0], b, p)   # merge a subtitle split across shots
    else: out.append((a, b, p))
fmt = lambda s: f'{int(s // 3600):02d}:{int(s % 3600 // 60):02d}:{int(s % 60):02d},{int(round((s % 1) * 1000)) % 1000:03d}'
os.makedirs('out', exist_ok=True)
with open('out/endrick-same-mistake-EN.srt', 'w') as f:
    for n, (a, b, p) in enumerate(out, 1): f.write(f'{n}\n{fmt(a)} --> {fmt(b)}\n{p}\n\n')
print(len(out), 'cues')
