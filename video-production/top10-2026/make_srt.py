#!/usr/bin/env python3
"""English .srt: narration split by sentence (timed by length) + soundbite subtitles taken from the timeline shots."""
import json, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A = json.load(open('build/audio.json')); D = json.load(open('assets/vo/durations.json')); TL = json.load(open('build/timeline.json'))
L = dict(l.strip().split('|', 1) for l in open('lines.txt') if '|' in l)
NUM = {'twenty-second of May, twenty twenty-six': '22nd of May 2026', 'twenty-sixth of October, twenty twenty-six': '26th of October 2026', 'eight thousand and sixty': '8,060', 'nineteen thirty-six': '1936',
       'fifth of January': '5th of January', 'twenty-four wins from sixty-three games': '24 wins from 63 games', 'three-two': '3–2', 'twenty twenty-three': '2023', 'twenty twenty-four': '2024', 'twenty twenty-five': '2025',
       'twenty twenty-eight': '2028', 'twenty twenty-seven': '2027', 'twenty twenty-six': '2026', 'nineteenth of May': '19th of May', 'one-one': '1–1', 'two thousand and four': '2004', 'eighty-five points': '85 points',
       'two-one': '2–1', 'seventy-fourth minute': '74th minute', 'twenty-two years': '22 years', 'sixty-fifth minute': '65th minute', 'Four-three.': '4–3.', 'four-one': '4–1', 'fifteenth of July': '15th of July',
       'nineteenth of July': '19th of July', 'at thirty-nine': 'at 39', 'hundred and sixth minute': '106th minute', 'fifty million euros': '€50 million', 'twenty-five years': '25 years', 'ninety years': '90 years',
       'twentieth of December': '20th of December', 'fifth minute of stoppage time': '5th minute of stoppage time', 'eight goals': '8 goals'}
NUM.update({'Number ten': 'Number 10', 'Number nine': 'Number 9', 'Number eight': 'Number 8', 'Number seven': 'Number 7', 'Number six': 'Number 6', 'Number five': 'Number 5', 'Number four': 'Number 4', 'Number three': 'Number 3', 'Number two': 'Number 2', 'number one': 'number 1', 'Number one': 'Number 1', 'number ten': 'number 10', 'eleventh of June': '11th of June', 'thirteen years': '13 years', 'eight points': '8 points', 'twenty eighteen': '2018', 'twenty-fourth of November': '24th of November', 'two-two': '2–2', 'forty-eight teams': '48 teams', 'twenty-fourth of May': '24th of May', 'twenty-sixth of October': '26th of October', 'thirtieth of May': '30th of May', 'for twenty years': 'for 20 years', 'sixty-fifth': '65th', 'Four-three,': '4–3,', 'Ten of the last eleven': '10 of the last 11', 'Eight thousand and sixty': '8,060', 'six points clear': '6 points clear', 'ten years': '10 years', 'nine years': '9 years', 'six minutes': '6 minutes', 'six days': '6 days'})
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
with open('out/top10-2026-EN.srt', 'w') as f:
    for n, (a, b, p) in enumerate(out, 1): f.write(f'{n}\n{fmt(a)} --> {fmt(b)}\n{p}\n\n')
print(len(out), 'cues')
