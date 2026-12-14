#!/usr/bin/env python3
"""English .srt from the audio events: narration split by sentence (timed by length), soundbites as translated/quoted."""
import json, re, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A = json.load(open('build/audio.json')); D = json.load(open('assets/vo/durations.json')); DP = json.load(open('assets/vo/pre/durations.json'))
L = dict(l.strip().split('|', 1) for l in open('lines.txt') if '|' in l)
LP = dict(l.strip().split('|', 1) for l in open('lines_preview.txt') if '|' in l)
for k, v in LP.items(): LP[k] = v.replace('twenty twenty-five', '2025').replace('twenty thirty-four', '2034').replace('a hundred and fourteen', '114')
NAT = {'HAAL.wav': ['…and I look forward to staying there for a long time.'], 'FLICK.wav': ['Yes, yes, yes. Three times, yes.'],
       'mar1.wav': ["It's something that thinking about, for me, is a waste of energy,", "because I don't have any idea."],
       'mar2a.wav': ['If Erling scores in the last minute the other day…', "if Khusanov's post against Barcelona goes inside…"],
       'mar2b.wav': ['I think no one of you is asking: is there any impact on the players?', "I understand the question, I respect the question, but personally I don't think so."],
       'rod1.wav': ["[Spanish] I've shared a dressing room with Erling for many years…", "He's a goalscoring machine: practically everything he touches in the box goes in."],
       'rod2.wav': ['[Spanish] Logically, Erling would fit into any team in the world.']}
NATD = {'HAAL.wav': 3.9, 'FLICK.wav': 4.7, 'mar1.wav': 9.8, 'mar2a.wav': 8.8, 'mar2b.wav': 10.1, 'rod1.wav': 11.6, 'rod2.wav': 5.6}
ev = [('HAAL.wav', 0.0), ('pre/A01', 4.1), ('pre/A02', 10.0), ('FLICK.wav', 15.95), ('pre/A03', 20.95), ('pre/A05', 28.45), ('pre/A04', 31.0)]
for e in A['events']:
    if e['kind'] == 'sfx': continue
    b = os.path.basename(e['f']); ev.append((b if b.endswith('.wav') else os.path.splitext(b)[0], e['at']))
cues = []
for k, at in ev:
    if k in NAT:
        parts, d = NAT[k], NATD[k]
    else:
        pre = k.startswith('pre/'); i = k.split('/')[-1]; txt = (LP if pre else L)[i]; d = (DP if pre else D)[i]
        parts = [s for s in re.split(r'(?<=[.?!:;])\s+', txt) if s]
    tot = sum(len(p) for p in parts); t = at
    for p in parts:
        dd = d * len(p) / tot
        # long sentences: split at a comma near the middle for two-line readability
        cues.append((t, t + dd, p)); t += dd
fmt = lambda s: f'{int(s // 3600):02d}:{int(s % 3600 // 60):02d}:{int(s % 60):02d},{int(round((s % 1) * 1000)) % 1000:03d}'
with open('out/haaland-city-appeal-EN.srt', 'w') as f:
    for n, (a, b, p) in enumerate(cues, 1): f.write(f'{n}\n{fmt(a)} --> {fmt(b)}\n{p}\n\n')
print(len(cues), 'cues')
