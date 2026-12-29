#!/usr/bin/env python3
"""English .srt: narration split by sentence (timed by length) + soundbite subtitles taken from the timeline shots."""
import json, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A = json.load(open('build/audio.json')); D = json.load(open('assets/vo/durations.json')); TL = json.load(open('build/timeline.json')); AL = json.load(open('build/align.json'))
L = dict(l.strip().split('|', 1) for l in open('lines.txt') if '|' in l)
NUM = {'January, twenty twenty-five': 'January 2025', 'twenty twenty-five': '2025', 'twenty twenty-six': '2026', 'seven hundred and fifty-six': '756', 'a hundred and thirty-eight': '138', "He's sixty-three": "He's 63", 'thirteenth of December': '13th of December', 'fifteenth of June': '15th of June', 'half past three in the morning': '3:30 in the morning', 'thirty million euros': '€30 million', 'twenty thousand': '20,000', 'Fourteen goals, fourteen assists': '14 goals, 14 assists', 'United eighteenth': 'United 18th'}
cues = []
for e in A['events']:
    if e['kind'] != 'vo': continue
    i = os.path.splitext(os.path.basename(e['f']))[0]; txt = L[i]; A_ = AL[i]
    def sec(c):
        for (c0, s0), (c1, s1) in zip(A_, A_[1:]):
            if c0 <= c <= c1: return s0 + (s1 - s0) * (c - c0) / max(1, c1 - c0)
        return D[i]
    def split(a, b):
        p = txt[a:b]
        if len(p) <= 84: return [(a, b)]
        cs = [a + m.end() for m in re.finditer(r', ', p)] or [a + m.end() for m in re.finditer(r' (?=and (?!forty)|that |who |to )', p)]
        cs = [c for c in cs if a + 12 < c < b - 12]
        if not cs: return [(a, b)]
        k = min(cs, key=lambda c: abs(c - (a + b) / 2)); return split(a, k) + split(k, b)
    idx = [0] + [m.end() for m in re.finditer(r'[.?!]\s+', txt)] + [len(txt)]
    for a, b in [q for x, y in zip(idx, idx[1:]) for q in split(x, y)]:
        p = txt[a:b].strip()
        for x, y in NUM.items(): p = p.replace(x, y)
        cues.append((e['at'] + sec(a), e['at'] + sec(b) - .04, p))
for s in TL['shots']:
    for x, y, z in (s.get('subs') or []): cues.append((s['a'] + max(0, x), min(s['b'], s['a'] + y), re.sub(r'<[^>]+>|\*', '', z)))
cues.sort(); out = []
for a, b, p in cues:
    if out and out[-1][2] == p and a - out[-1][1] < .3: out[-1] = (out[-1][0], b, p)   # merge a subtitle split across shots
    else: out.append((a, b, p))
fmt = lambda s: f'{int(s // 3600):02d}:{int(s % 3600 // 60):02d}:{int(s % 60):02d},{int(round((s % 1) * 1000)) % 1000:03d}'
os.makedirs('out', exist_ok=True)
with open('out/who-ruined-united-EN.srt', 'w') as f:
    for n, (a, b, p) in enumerate(out, 1): f.write(f'{n}\n{fmt(a)} --> {fmt(b)}\n{p}\n\n')
print(len(out), 'cues')
