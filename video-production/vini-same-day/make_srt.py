#!/usr/bin/env python3
"""English .srt: narration split by sentence (timed by length) + soundbite subtitles taken from the timeline shots."""
import json, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A = json.load(open('build/audio.json')); D = json.load(open('assets/vo/durations.json')); TL = json.load(open('build/timeline.json')); AL = json.load(open('build/align.json'))
L = dict(l.strip().split('|', 1) for l in open('lines.txt') if '|' in l)
NUM = {'twenty thirty-two': '2032', 'twenty thirty-three': '2033', 'twenty twenty-two': '2022', 'twenty twenty-four': '2024', 'four months later': '4 months later', 'twenty-year-old': '20-year-old', 'hundred and twenty-five million euro': '€125 million', 'the €125 million signing': 'the €125 million signing',
       'forty-five million euros': '€45 million', 'a hundred and thirty million euros': '€130 million', 'well over a hundred million': 'well over €100 million', 'sixth of August': '6th of August', 'tenth of October': '10th of October', 'ninth of December': '9th of December', 'with ten assists': 'with 10 assists', 'thirteen wins in seventeen games': '13 wins in 17 games', 'eight out of eight': '8 out of 8', 'eight games': '8 games', 'six more years': '6 more years'}
cues = [(0.05, 2.05, 'I’ve got to stop you there.'), (2.05, 3.75, 'I’m hearing there’s breaking news.'), (3.8, 6.25, 'He’s extended his contract to Real Madrid'), (6.25, 8.6, 'until June 30th, 2032.'),
        (8.64, 11.9, '“Leaving one of the best players in the world on the bench is difficult.'), (11.94, 16.85, 'It hurts my heart when I do it.”'), (16.94, 22.2, '“When you see the level of Yan Diomande, Vinicius on the bench is easier to understand.”'), (22.25, 25.4, '“No. That is the reason I am doing it.”'),
        (40.22, 42.4, 'So Vini Jr stays at Real Madrid,'), (42.4, 44.95, 'and they’ve added in that position today as well.')]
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
    for x, y, z in s.get('subs', []): cues.append((s['a'] + max(0, x), min(s['b'], s['a'] + y), re.sub(r'<[^>]+>|\*', '', z)))
cues.sort(); out = []
for a, b, p in cues:
    if out and out[-1][2] == p and a - out[-1][1] < .3: out[-1] = (out[-1][0], b, p)   # merge a subtitle split across shots
    else: out.append((a, b, p))
fmt = lambda s: f'{int(s // 3600):02d}:{int(s % 3600 // 60):02d}:{int(s % 60):02d},{int(round((s % 1) * 1000)) % 1000:03d}'
os.makedirs('out', exist_ok=True)
with open('out/vini-until-2032-EN.srt', 'w') as f:
    for n, (a, b, p) in enumerate(out, 1): f.write(f'{n}\n{fmt(a)} --> {fmt(b)}\n{p}\n\n')
print(len(out), 'cues')
