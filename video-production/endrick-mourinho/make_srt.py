#!/usr/bin/env python3
"""English .srt: narration split by sentence (timed by length) + soundbite subtitles taken from the timeline shots."""
import json, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A = json.load(open('build/audio.json')); D = json.load(open('assets/vo/durations.json')); TL = json.load(open('build/timeline.json'))
L = dict(l.strip().split('|', 1) for l in open('lines.txt') if '|' in l)
NUM = {'twenty twenty-five': '2025', 'twenty twenty-six': '2026', 'twenty twenty-one': '2021', 'twenty twenty-three': '2023', 'twenty thirteen': '2013', 'twenty fourteen': '2014', 'twenty fifteen': '2015', 'twenty eighteen': '2018', 'sixty-eighth': '68th', 'thirty-five': '35', 'fifty-five million': '55 million', 'eighteen million': '18 million', 'nineteen trophies': '19 trophies', 'one hundred points': '100 points', 'twenty assists': '20 assists', 'twenty-five minutes': '25 minutes', 'fourteen': '14'}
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
with open('out/kdb-never-another-EN.srt', 'w') as f:
    for n, (a, b, p) in enumerate(out, 1): f.write(f'{n}\n{fmt(a)} --> {fmt(b)}\n{p}\n\n')
print(len(out), 'cues')
