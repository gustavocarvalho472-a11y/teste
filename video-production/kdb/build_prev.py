#!/usr/bin/env python3
"""KDB 'Football Will Never See Another Kevin De Bruyne' — preview (opening + start of ch.1) -> timeline.js + build/audio.json"""
import json, os, subprocess, hashlib, sys
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
DUR = json.load(open('assets/vo/durations.json'))
SRC = {'FC': 'assets/real/farewell_complete.mp4', 'FB': 'assets/real/farewell_bids.mp4', 'R26': 'assets/real/kdb_returns_2026.mp4'}
CROP = {'FC': '1568:882:96:96', 'FB': '1600:900:120:68', 'R26': None}   # FC: fan-channel logo + label; FB: NBC bug + PL ticker
OK = {'FC': [(17.6, 21.0), (22.5, 26.5), (41.0, 44.5), (66.8, 72.0), (97.0, 104.0), (104.5, 110.0), (154.0, 162.0), (180.0, 186.0), (188.0, 194.0), (230.5, 236.0), (239.0, 245.0), (272.6, 277.0),
             (290.6, 295.0), (296.5, 303.0), (362.0, 366.0), (370.0, 376.5), (414.3, 418.8), (420.0, 427.0)],
      'FB': [(0.0, 5.3), (6.5, 14.0), (33.0, 40.0), (82.0, 84.8), (85.5, 88.0), (105.5, 108.5), (109.0, 113.8), (218.7, 229.0), (229.0, 231.6), (232.2, 234.6), (235.0, 238.5),
             (243.0, 246.0), (247.6, 250.0), (250.0, 253.0), (253.4, 256.0)], 'R26': [(0, 84)]}
shots, audio, used = [], [], set(); t = 0.0
def seq(src, ss, d):
    w = next((w for w in OK[src] if w[0] <= ss < w[1]), None); assert w, f'{src} {ss} not a checked single-shot window'
    n_s = min(d + .1, w[1] - ss); key = f'{src}_{ss}_{round(n_s, 2)}'; assert key not in used, 'take repeated: ' + key; used.add(key)
    name = 'auto_' + hashlib.md5(key.encode()).hexdigest()[:8]; out = f'assets/seq/{name}'
    if not os.path.exists(out):
        os.makedirs(out); vf = (f'crop={CROP[src]},' if CROP[src] else '') + 'scale=1920:1080:flags=lanczos,fps=30'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(n_s), '-i', SRC[src], '-vf', vf, '-q:v', '3', f'{out}/%03d.jpg'], check=True)
    return name, len(os.listdir(out))
def place(spec, a, b):
    p = dict(spec)
    if 'vsrc' in p: p['seq'], p['n'] = seq(p.pop('vsrc'), p.pop('ss'), b - a)
    shots.append(dict(a=round(a, 3), b=round(b, 3), **p))
def wavdur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
def B(bid, parts, gap=.45, lead=0):
    global t
    t += lead; d = DUR[bid]; audio.append(dict(f=f'assets/vo/{bid}.mp3', at=round(t, 3), kind='vo')); span = d + gap; W = sum(w for w, _ in parts); a = t - lead
    for w, sp in parts: b = a + (span + lead) * w / W; place(sp, a, b); a = b
    t += span
def SB(wav, spec, subs=(), tail=.2, kind='nat'):
    global t
    d = wavdur(wav); audio.append(dict(f=wav, at=round(t, 3), kind=kind))
    parts = spec if isinstance(spec, list) else [(1, spec)]; W = sum(w for w, _ in parts); a = t; span = d + tail
    for w, sp in parts:
        b = a + span * w / W; off = a - t
        sp = dict(sp); sp['subs'] = [[x - off, y - off, z] for x, y, z in subs if y - off > 0 and x - off < b - a]; place(sp, a, b); a = b
    t += span
def AMB(wav, a, b): audio.append(dict(f=wav, at=round(a, 3), kind='amb', dur=round(b - a, 3)))
P = lambda img, **k: dict(type='photo', img=img, **k)
G = lambda ty, **k: dict(type=ty, **k)
V = lambda src, ss, **k: dict(type='video', vsrc=src, ss=ss, **k)
LM = '<span style="color:var(--lime)">%s</span>'
# ---------------------------------------------------------------- soundbites (cut once)
def cut(name, src, ss, d, fi=.06, fo=.25):
    out = f'assets/vo/{name}.wav'
    if not os.path.exists(out):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', SRC[src], '-vn', '-ac', '2', '-ar', '48000', '-af', f'afade=t=in:d={fi},afade=t=out:st={d - fo}:d={fo}', out], check=True)
    return out
KDB1 = cut('KDB1', 'FB', 219.35, 9.65)                   # "Who can have 50,000 people just waiting for you to say goodbye…"
ROAR = cut('ROAR', 'FB', 228.9, 9.4, fi=.02, fo=1.2)    # the crowd answers him (same night, same feed)
BED = cut('BED', 'FB', 229.5, 9.0, fi=1.5, fo=2.0)      # low crowd bed under the first narration line

# ================================================================ OPENING
AMB(BED, 0.0, 17.8)
B('O01', [(1.0, V('FB', 232.2, slate='Etihad Stadium · 20 May 2025', acc='sky', s=[1.0, 1.05])), (.9, V('FC', 41.0, s=[1.02, 1.07])), (.9, V('FB', 247.6, s=[1.0, 1.05])),
          (1.1, V('FC', 188.0, s=[1.0, 1.07], f=[45, 45])), (.9, V('FC', 296.5, s=[1.0, 1.05], f=[60, 40])), (1.0, V('FC', 272.6, s=[1.0, 1.05], f=[45, 40])),
          (1.2, V('FC', 362.0, s=[1.0, 1.05], f=[35, 45])), (1.0, V('FC', 99.0, s=[1.0, 1.05], f=[50, 35]))], lead=1.2)
SB(KDB1, [(1.1, V('FB', 219.35, s=[1.0, 1.04], f=[60, 35], lt=['Kevin De Bruyne', 'Farewell speech · Etihad Stadium'], acc='sky')), (.8, V('FB', 82.0, s=[1.0, 1.05])),
          (.8, V('FB', 109.0, s=[1.0, 1.04])), (.8, V('FB', 105.5, s=[1.0, 1.04]))],
   [[0, 3.0, '“Who can have 50,000 people'], [3.0, 6.0, 'just waiting for you to say goodbye?'], [6.0, 9.8, 'You know, it’s ' + LM % 'indescribable' + '. Thank you very much.”']], tail=.0)
SB(ROAR, [(1, V('FB', 229.0)), (1, V('FB', 235.0, s=[1.0, 1.05])), (1, V('FC', 420.0, s=[1.0, 1.05]))], tail=-2.2)
B('O02', [(.9, V('FC', 159.4, s=[1.0, 1.05], f=[60, 35])), (.8, V('FC', 370.0, s=[1.0, 1.05], f=[50, 35])), (1.4, P('kid_gent.jpg', pos='50% 30%', s=[1.0, 1.1], f=[50, 35], bw=1, slate='Ghent · Belgium'))], gap=.6)
B('O03', [(1.1, G('duo', items=[['genk_a.jpg', '', '', '50% 20%'], ['genk_c.jpg', '', '', '50% 20%'], ['genk_b.jpg', '', '', '40% 25%']], slate='KRC Genk · academy', crest='gnk', crests=110, bw=1)),
          (.9, P('genk_white.jpg', pos='45% 30%', s=[1.03, 1.12], f=[45, 30], bw=1)), (1, P('young_blue.jpg', pos='50% 35%', s=[1.02, 1.12], f=[50, 35], bw=1))])
B('O04', [(1, G('doc', lines=['“They said you’re too quiet.”'], hl=.25, hs=1.1, zoom=.12, label='Kevin De Bruyne · The Players’ Tribune · 2019'))], gap=.9)
B('O05', [(1, P('genk_b.jpg', pos='45% 25%', s=[1.08, 1.18], f=[45, 25], bw=1))], gap=.5)
B('O06', [(1, G('print', img='che_sign.jpg', cap='Chelsea · January 2012', year='AGE 20', w=1100, h=670, pos='50% 30%', rot=-1.5, crest='che', crests=110)),
          (1.1, P('che_bench.jpg', pos='70% 35%', s=[1.04, 1.14], f=[72, 35])), (1.4, G('clips'))])
B('O07', [(1, G('word', img='bw_portrait.jpg', pos='50% 30%', word='ABANDONED.', f=[50, 30])),
          (1, G('word', img='kdb_courtois.jpg', pos='50% 30%', word='BETRAYED.', color='var(--risk)', filter='grayscale(1) brightness(.55) contrast(1.2)', tint='rgba(170,20,24,.55)', f=[30, 30])),
          (1.5, G('word', img='fw_chest.jpg', pos='50% 25%', word='GLORIFIED.', color='var(--sky)', filter='saturate(.9) brightness(.55)', f=[50, 25]))])
SB(cut('CHANT', 'FC', 66.8, 5.0, fi=.3, fo=1.0), [(1, V('FC', 66.8, s=[1.0, 1.06]))], tail=-.4)
B('O08', [(1, G('title2', img='city_bw.jpg', pos='50% 30%'))], gap=1.2)

# ================================================================ CHAPTER 1 (start)
B('A01', [(1, G('map', kicker='2005 · age 14', pts=[dict(name='Drongen', sub='home · near Ghent', lat=51.05, lon=3.66, dx=-300, dy=20), dict(name='Genk', sub='KRC Genk academy', lat=50.965, lon=5.50, dx=36, dy=-90)], dist='≈ 170 km', t0=.6, dt=2.6))], gap=1.0)

json.dump(dict(T0=0, END=round(t, 3), shots=shots), open('build/timeline.json', 'w'))
open('timeline.js', 'w').write('window.TL = ' + json.dumps(dict(T0=0, END=round(t, 3), shots=shots)) + ';')
json.dump(dict(END=round(t, 3), events=audio), open('build/audio.json', 'w'), indent=0)
print('shots', len(shots), 'end', round(t, 1))
