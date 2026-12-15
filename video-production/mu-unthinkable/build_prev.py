#!/usr/bin/env python3
"""90-second preview of 'The Unthinkable Is Happening to Manchester United' -> timeline.js + build/audio.json"""
import json, os, subprocess, hashlib
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
DUR = json.load(open('assets/vo/durations.json'))
SRC = {'DEB': 'assets/real/debate.mp4', 'SLAP': 'assets/real/slap.mp4', 'CN': 'assets/real/carra_new.mp4'}
CROP = {'DEB': '576:324:32:0', 'SLAP': '960:540:120:650', 'CN': None}     # crops remove score bug / fan-repost captions
# Sky Super Sunday studio close-ups only; no match footage (Premier League) from these uploads
OK = {'DEB': [(330, 340), (918, 926), (1070, 1078), (1220, 1228), (1235, 1243)], 'SLAP': [(5.5, 8.9), (9, 15), (21, 26.5)], 'CN': [(1138.2, 1149.4), (1173.6, 1186)]}

shots, audio, used = [], [], set()
t = 0.0
def seq(src, ss, d):
    w = next((w for w in OK[src] if w[0] <= ss < w[1]), None); assert w, f'{src} {ss} not a clean studio window'
    n_s = min(d + .1, w[1] - ss); key = f'{src}_{ss}_{round(n_s, 2)}'; assert key not in used, key; used.add(key)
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
def B(bid, parts, gap=.3):
    global t
    d = DUR[bid]; audio.append(dict(f=f'assets/vo/{bid}.mp3', at=round(t, 3), kind='vo')); span = d + gap; W = sum(w for w, _ in parts); a = t
    for w, sp in parts: b = a + span * w / W; place(sp, a, b); a = b
    t += span
def SB(wav, spec, subs, tail=.2):
    global t
    d = wavdur(wav); audio.append(dict(f=wav, at=round(t, 3), kind='nat'))
    parts = spec if isinstance(spec, list) else [(1, spec)]; W = sum(w for w, _ in parts); a = t; span = d + tail
    for w, sp in parts:
        b = a + span * w / W; off = a - t
        sp = dict(sp); sp['subs'] = [[x - off, y - off, z] for x, y, z in subs if y - off > 0 and x - off < b - a]; place(sp, a, b); a = b
    t += span
def CH(kicker, title, img, acc='lime', d=2.4):
    global t
    audio.append(dict(f='sfx:boom', at=round(t, 3), kind='sfx')); place(dict(type='chapter', kicker=kicker, title=title, img=img, acc=acc), t, t + d); t += d
P = lambda img, **k: dict(type='photo', img=img, **k)
G = lambda ty, **k: dict(type=ty, **k)
MON = lambda src, ss, **k: dict(dict(type='monitor', vsrc=src, ss=ss, kicker='Sky Sports · Super Sunday · 22 Nov 2026', acc='risk'), **k)

# ============================================================ COLD OPEN
SB('assets/vo/CAR1.wav', [(1, MON('CN', 1138.4, kicker='Sky Sports · after Newcastle 2–1 Man Utd · 2 Dec 2026', lt=['Jamie Carragher', 'Sky Sports pundit · former Liverpool captain'])),
   (1.05, MON('CN', 1173.8, kicker='Sky Sports · after Newcastle 2–1 Man Utd · 2 Dec 2026'))],
   [[0, 6.2, '“If that shirt those players are wearing didn’t have a Manchester United badge on,'], [6.2, 9.6, 'and had another badge… let’s say a promoted team,'], [9.6, 15, 'we’d be saying this team is <span style="color:var(--lime)">nailed on to go down</span>.”']])
B('M01', [(1, G('results', kicker='Pochettino’s five Premier League games', img='ot_16.jpg', pos='50% 60%', crest='mu_crest.svg', step=.7, cstart=3.9, fstart=7.4,
    rows=[['22 NOV', 'Liverpool (A)', '4–0', 'L'], ['29 NOV', 'Brentford (H)', '0–4', 'L'], ['2 DEC', 'Newcastle (A)', '2–1', 'L'], ['5 DEC', 'Coventry (H)', '3–1', 'W'], ['13 DEC', 'Crystal Palace (A)', '2–1', 'L']],
    counters=[[32, 'GOALS CONCEDED IN 15 GAMES', 'var(--risk)'], [8, 'DEFEATS · 0 AWAY WINS', '#fff']],
    final='11 POINTS · <span style="color:var(--risk)">19TH</span> · LEVEL WITH THE BOTTOM CLUB', src='Source: Premier League, 14 Dec 2026 · scores shown home–away'))])
B('M02', [(1, G('statement2', img='ot_19.jpg', pos='50% 60%', gap=.45, lines=['SO WHY WON’T', 'ANYONE', '<span style="color:var(--risk)">SAY THE WORD?</span>']))])
B('M03', [(1, MON('SLAP', 9.0))])
SB('assets/vo/CAR2.wav', MON('DEB', 920.4, lt=['Jamie Carragher', 'Liverpool 4–0 Man Utd · Sky Sports']), [[0, 3.2, '“No one believes they are. <span style="color:var(--lime)">No one will say they are.</span>”']])
SB('assets/vo/NEV1a.wav', MON('DEB', 1223.3), [[0, 2.2, '“You wonder how low it can get…”']], tail=.1)
SB('assets/vo/NEV1b.wav', MON('DEB', 1237.0), [[0, 4.8, '“This is actually the worst Manchester United have ever been <span style="color:var(--lime)">in 53 years</span>. It’s a fact.”']])
SB('assets/vo/KEA.wav', MON('SLAP', 6.1, lt=['Roy Keane', 'Former Manchester United captain']), [[0, 2.5, '“<span style="color:var(--lime)">Take responsibility</span> for your decisions.”']], tail=.1)
SB('assets/vo/WAKE.wav', MON('SLAP', 21.9), [[0, 4, '“Wake up. Wake up. <span style="color:var(--lime)">You play for Man United.</span>”']])
B('M04', [(1, P('nev_27.jpg', pos='50% 30%', f=[45, 35], s=[1.0, 1.08]))])
SB('assets/vo/NEVDENY.wav', MON('DEB', 1073.0), [[0, 3.3, '“I don’t believe they’re in a <span style="color:var(--lime)">relegation fight</span>, Dave.”']], tail=.4)
B('M05', [(1, G('statement2', img='car_07.jpg', pos='50% 30%', gap=.9, lines=['THREE LEGENDS.', '<span style="color:var(--risk)">ONE MISSING WORD.</span>']))])
B('M06', [(1, P('ot_23.jpg', pos='50% 50%', s=[1.0, 1.08], f=[40, 50], slate='Old Trafford', acc='risk'))])
B('M07', [(1.4, G('number', n='88%', kicker='Bottom of the Premier League on Christmas Day', acc='risk', cap='WERE RELEGATED', sub='Next: Arsenal (A), Sunday 20 December', img='ot_18.jpg', pos='50% 50%', src='Source: Sky Sports, 14 Dec 2026')), (1, P('ot_19.jpg', pos='50% 60%', s=[1.0, 1.1], f=[50, 60]))])

json.dump(dict(T0=0, END=round(t, 3), shots=shots), open('build/timeline.json', 'w'))
open('timeline.js', 'w').write('window.TL = ' + json.dumps(dict(T0=0, END=round(t, 3), shots=shots)) + ';')
json.dump(dict(END=round(t, 3), events=audio), open('build/audio.json', 'w'), indent=0)
print('shots', len(shots), 'end', round(t, 1))
