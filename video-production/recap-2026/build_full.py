#!/usr/bin/env python3
"""'Nobody Predicted Football in 2026' — FULL FILM -> timeline.js + build/audio.json"""
import json, os, subprocess, hashlib, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
from cuts import *
DUR = json.load(open('assets/vo/durations.json'))
# ---- sources (pictures). Crops keep logos, score bugs, burned subtitles and name tags out of frame
SRC.update({'BOU': R + 'bou_city_hl.mp4', 'AMU': R + 'ars_mu_hl.mp4', 'ARR': R + 'ars_players_react.mp4', 'LIFT': R + 'ars_lift.mp4', 'SLS': R + 'salah_salutes.mp4',
            'KBD': R + 'kane_bdo_bayern.mp4', 'KBL': R + 'kane_bundesliga.mp4', 'UPF': R + 'ucl_pens_fan.mp4', 'THO': R + 'ucl_final_thogden.mp4', 'FER': R + 'ferran_goal_fan.mp4',
            'AFP': R + 'spain_fans_afp.mp4'})
CROP = {'PEM': '1632:918:144:0', 'PES': '1100:619:40:70', 'ART': '1500:844:210:80', 'CAR': '1600:900:160:60', 'POA': '1600:900:160:40', 'SLS': '1680:945:60:100',
        'KBD': '1560:878:220:40', 'KBL': '1150:647:20:20', 'BOU': '1640:922:140:110', 'AMU': '1640:922:140:110', 'ARR': '1820:1024:50:28', 'LIFT': '1150:647:20:50',
        'UPF': '1800:1012:60:34', 'THO': '520:292:100:50', 'FER': '1800:1012:60:0', 'AFP': '1100:619:20:80'}
SHARP = {'PES': ',unsharp=5:5:0.5', 'KBL': ',unsharp=5:5:0.5', 'LIFT': ',unsharp=5:5:0.5', 'AFP': ',unsharp=5:5:0.4', 'THO': ',unsharp=5:5:0.8'}
TV = {'BOU', 'AMU', 'KBL', 'LIFT', 'PES', 'SLS', 'KBD'}          # broadcast / event feed: muted, never more than 3 s per take
BANNED = {'AUC', 'PBE', 'SAL'}                                    # UEFA / FIFA press backdrops and the 360p Salah feed: audio only
OWNSOUND = {'FER', 'UPF', 'AFP', 'ARR'}                           # fan and club recordings: their own crowd sound, low, under narration
OK = {}
for k, f in SRC.items():   # single-shot windows between hard cuts
    n = os.path.basename(f)[:-4]; j = f'build/sc_{n}.json'
    if os.path.exists(j): d = json.load(open(j)); c = [0] + d['cuts'] + [d['dur']]; OK[k] = [(round(a + .06, 2), round(b - .06, 2)) for a, b in zip(c, c[1:]) if b - a > .4]
# dissolves the cut detector cannot see: windows checked by eye on the frame sheets
OK['SLS'] = [(24.5, 29.5), (36.5, 41.5), (186.5, 191.6), (193.0, 203.0), (204.5, 209.0), (210.5, 215.5), (264.5, 271.5), (306.0, 312.5)]
OK['UPF'] = [(0.0, 26.0), (57.0, 71.0), (114.5, 122.0)]
OK['FER'] = [(0.0, 6.35), (8.3, 16.9)]
shots, audio, used, ERR = [], [], set(), []; t = 0.0
def seq(src, ss, d):
    assert src not in BANNED, src
    assert src not in TV or d <= 3.02, f'{src}: broadcast footage longer than 3 s ({d:.2f})'
    w = next((w for w in OK[src] if w[0] <= ss < w[1]), None); assert w, f'{src} {ss} not a checked single-shot window {OK[src][:40]}'
    assert ss + d <= w[1] + .12, f'{src} {ss}+{round(d, 2)} runs past the shot (ends {w[1]})'
    n_s = min(d + .1, w[1] - ss); key = f'{src}_{ss}_{round(n_s, 2)}'
    for k in used:   # no overlapping reuse of the same footage
        s2, a2, d2 = k.split('_'); a2, d2 = float(a2), float(d2)
        assert not (s2 == src and ss < a2 + d2 - .15 and a2 < ss + n_s - .15), 'take repeated: ' + key + ' vs ' + k
    used.add(key)
    vf = f'crop={CROP[src]},scale=1920:1080:flags=lanczos{SHARP.get(src, "")},fps=25'
    name = 'v_' + hashlib.md5((key + vf).encode()).hexdigest()[:8]; out = f'assets/seq/{name}'
    if os.environ.get('CHECK'): return name, 1
    if not os.path.exists(out) or not os.listdir(out):
        os.makedirs(out, exist_ok=True); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(n_s), '-i', SRC[src], '-vf', vf, '-q:v', '3', f'{out}/%03d.jpg'], check=True)
    return name, len(os.listdir(out))
def place(spec, a, b):
    p = dict(spec)
    if 'vsrc' in p:
        p['_k'] = p['vsrc']; p['_ss'] = p['ss']
        try: p['seq'], p['n'] = seq(p.pop('vsrc'), p.pop('ss'), b - a)
        except AssertionError as e:
            if not os.environ.get('CHECK'): raise
            ERR.append(f'{a:7.2f} {e}'); p['seq'], p['n'] = 'x', 1
    shots.append(dict(a=round(a, 3), b=round(b, 3), **p))
def wavdur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
def B(bid, parts, gap=.35):
    """narration beat: parts = [(start inside the narration, spec), ...]"""
    global t
    d = DUR[bid]; audio.append(dict(f=f'assets/vo/{bid}.mp3', at=round(t, 3), kind='vo')); span = d + gap
    for i, (s, sp) in enumerate(parts):
        e = parts[i + 1][0] if i + 1 < len(parts) else span
        assert e > s, bid; place(sp, t + s, t + e)
    t += span
def SB(wav, parts, subs=(), tail=.3, lead=0):
    """real soundbite: parts = [(start inside the audio, spec), ...]; base=<source second of the audio start> keeps lips in sync"""
    global t
    d = wavdur(wav); audio.append(dict(f=wav, at=round(t + lead, 3), kind='nat')); span = d + tail + lead
    if isinstance(parts, dict): parts = [(0, parts)]
    for i, (s, sp) in enumerate(parts):
        e = parts[i + 1][0] if i + 1 < len(parts) else span; sp = dict(sp)
        if 'base' in sp: sp['ss'] = round(sp.pop('base') + s, 2)
        sp['subs'] = [[round(x + lead - s, 2), round(y + lead - s, 2), z] for x, y, z in subs if y + lead - s > 0 and x + lead - s < e - s]; place(sp, t + s, t + e)
    t += span
K = lambda k: f'assets/pin/{k}.jpg'
def P(img, x=50, y=30, z=(1.0, 1.08), **k): return dict(type='photo', img=K(img), pos=f'{x}% {y}%', s=list(z), f=[x, y], **k)
def PP(img, side='right', y=25, **k): return dict(type='photo', img=K(img), panel=side, pos=f'50% {y}%', s=[1.0, 1.05], f=[50, y], **k)
G = lambda _t, **k: dict(type=_t, **k)
def V(src, ss=0, z=(1.0, 1.05), f=(50, 40), **k): return dict(type='video', vsrc=src, ss=ss, r=25, s=list(z), f=list(f), **k)
def TQ(img, text, who, src, **k): return dict(type='tquote', img=K(img), text=text, who=who, src=src, **k)
def N(n, kicker, cap, img, x=50, y=30, acc='lime', **k): return G('number', n=n, kicker=kicker, cap=cap, img=K(img), pos=f'{x}% {y}%', acc=acc, **k)
LM = '<span style="color:var(--lime)">%s</span>'
CHS = []
def CH(n, title, img, acc='lime', d=2.7, pos='50% 30%'):
    global t
    CHS.append(round(t, 3)); place(dict(type='chapter', kicker=n, title=title, img=K(img), acc=acc, pos=pos), t, t + d); t += d + .1

# ================================================================ OPENING
SB(PEP0, [(0, V('PEM', base=31.8, z=(1.0, 1.06), f=(52, 35), lt=['Pep Guardiola', 'Farewell message · 22 May 2026'])), (3.38, V('PEM', base=31.8, z=(1.08, 1.12), f=(50, 35)))],
   [[0, 1.3, '“' + LM % 'Nothing is eternal' + '.'], [1.45, 3.7, 'If it was, I would be here.”']], tail=.25)
B('O01', [(0, V('BOU', 100.3, z=(1.0, 1.06), f=(55, 45))), (1.0, V('ARR', 3.2, f=(50, 35))), (2.1, V('UPF', 12.0, f=(50, 40))), (3.05, V('KBL', 6.6, f=(50, 45))), (3.9, P('havertz_02', 50, 30, (1.0, 1.1))), (4.75, P('spaintrophy_14', 50, 25, (1.0, 1.1))),
          (5.6, P('kroupi_00', 50, 30, (1.0, 1.1))), (6.3, P('pepbye_02', 50, 30, (1.0, 1.1), slate='Manchester · 22 May 2026', acc='sky')), (8.0, V('PES', 461.0, z=(1.0, 1.06), f=(50, 30))), (10.85, V('PEM', 201.4, z=(1.0, 1.05), f=(50, 35)))], gap=.3)
B('O02', [(0, V('ARR', 8.0, f=(50, 35))), (1.06, V('ARR', 12.6, f=(50, 35))), (2.0, P('arsTV_00', 50, 45, (1.0, 1.1), crest='ars')), (4.55, V('SLS', 306.0, z=(1.0, 1.06), f=(45, 30))), (6.12, P('salahbye_00', 50, 25, (1.0, 1.1), crest='liv')),
          (7.92, P('messicry_11', 50, 30, (1.0, 1.1))), (9.6, P('messicry_06', 50, 22, (1.0, 1.1), crest='arg')), (11.93, V('KBD', 70.8, z=(1.0, 1.05), f=(50, 35))), (13.15, P('kanespurs_00', 50, 35, (1.0, 1.1), crest='tot')),
          (15.97, P('kanebdo_08', 40, 30, (1.0, 1.1)))])
B('O03', [(0, V('AMU', 22.0, f=(50, 45))), (1.42, P('mubottom_13', 50, 30, (1.0, 1.1), crest='mun', slate='Christmas Day 2026', acc='risk')), (4.27, G('word', img=K('mubottom_02'), pos='50% 30%', word='BOTTOM', fs=260, color='var(--risk)', f=[60, 30])),
          (6.39, V('POA', 386.0, z=(1.0, 1.04), f=(50, 30))), (8.16, P('carrick_00', 50, 25, (1.0, 1.1), slate='May 2026 · third place', acc='lime'))])
B('O04', [(0, P('pepbye_13', 50, 25, (1.0, 1.1))), (1.94, V('UPF', 2.0, f=(50, 40))), (4.0, P('ferranwc_14', 50, 40, (1.0, 1.08))), (6.04, P('amorim_00', 45, 30, (1.0, 1.1), slate='January 2026', acc='risk')),
          (8.02, P('alonso_02', 50, 25, (1.0, 1.1))), (10.31, P('amorim_06', 50, 30, (1.0, 1.1)))], gap=.4)
place(G('title2', img=K('arsfans_11'), pos='50% 30%', t1='Nobody predicted', t2='FOOTBALL IN 2026'), t, t + 4.0); t += 4.1

# ================================================================ 1 · JANUARY
CH('CHAPTER ONE', 'THE YEAR STARTS<br>WITH THE SACK', 'amorim_05', acc='risk', pos='50% 30%')
B('A01', [(0, P('amorim_11', 50, 30, (1.0, 1.1), slate='Old Trafford · 5 January 2026', acc='risk', crest='mun')), (1.53, P('amorim_09', 50, 30, (1.0, 1.1))), (4.43, P('amorim_04', 50, 25, (1.0, 1.1))),
          (7.32, N('24/63', 'Rúben Amorim at Manchester United', 'WINS', 'amorim_10', 50, 25, acc='risk'))])
B('A02', [(0, P('alonso_06', 50, 25, (1.0, 1.1), slate='Super Cup final · Jeddah · January 2026', acc='risk', crest=['bar', 'rma'])), (4.61, N('3–2', 'Barcelona v Real Madrid', 'SUPER CUP FINAL', 'alonso_00', 50, 25, acc='risk')),
          (7.51, P('alonso_10', 50, 25, (1.0, 1.1))), (10.27, P('alonso_15', 50, 25, (1.0, 1.1)))])
B('A03', [(0, P('carrick_01', 55, 30, (1.0, 1.1), crest='mun')), (3.82, P('carrick_06', 50, 30, (1.0, 1.08))), (6.29, P('carrick_12', 50, 25, (1.0, 1.1))), (8.1, P('carrick_04', 50, 30, (1.0, 1.1), slate='May 2026', acc='lime')),
          (11.07, V('CAR', 104.0, z=(1.0, 1.04), f=(50, 30), lt=['Michael Carrick', 'Manchester United · 17 May 2026']))], gap=.2)
SB(CAR1, [(0, V('CAR', base=110.1, z=(1.04, 1.08), f=(50, 30)))], [[0, 2.25, '“I do genuinely think it was'], [2.25, 5.0, LM % 'a really fantastic achievement' + ' to be where we are at the moment.”']], tail=.35)
B('A04', [(0, N('3rd', 'Premier League 2025/26', 'MANCHESTER UNITED', 'carrick_11', 50, 25)), (3.46, P('mubottom_09', 50, 30, (1.0, 1.1), bw=1)), (6.32, P('mubottom_06', 50, 25, (1.0, 1.1), bw=1))], gap=.5)

# ================================================================ 2 · 19 MAY
CH('CHAPTER TWO', '8,060<br>DAYS', 'arsfans_06', pos='50% 30%')
B('B01', [(0, P('arteta_09', 50, 30, (1.0, 1.1), crest='ars')), (2.51, N('2nd', '2022/23 · champions: Manchester City', 'ARSENAL', 'pepbye_15', 50, 40, acc='risk')),
          (4.34, N('2nd', '2023/24 · champions: Manchester City', 'ARSENAL', 'pepbye_01', 50, 30, acc='risk')), (6.16, N('2nd', '2024/25 · champions: Liverpool', 'ARSENAL', 'salahbye_10', 50, 25, acc='risk')),
          (8.5, P('arteta_13', 50, 25, (1.0, 1.1), bw=1)), (10.62, G('word', img=K('arteta_07'), pos='50% 25%', word='BUILT TO<br>FINISH SECOND?', fs=180, f=[60, 30], filter='grayscale(1) brightness(.6)'))])
B('B02', [(0, V('BOU', 19.0, f=(50, 45), slate='Bournemouth · Tuesday 19 May 2026', acc='sky', crest=['bou', 'mci'])), (1.84, V('ARR', 40.0, f=(50, 35))), (3.9, V('ARR', 42.6, f=(50, 35))), (6.04, V('BOU', 36.0, f=(50, 45))),
          (8.45, V('BOU', 40.0, f=(50, 45))), (10.5, P('arsfans_09', 50, 30, (1.0, 1.1)))])
B('B03', [(0, V('BOU', 66.0, f=(50, 45))), (2.95, P('kroupi_08', 50, 30, (1.0, 1.1))), (3.49, N('90+5′', 'Bournemouth v Manchester City', 'STOPPAGE TIME', 'haaland_15', 50, 25, acc='sky')),
          (5.59, V('BOU', 102.8, f=(55, 45))), (7.57, P('haaland_13', 50, 30, (1.0, 1.1))), (9.95, P('haaland_06', 50, 30, (1.0, 1.1)))])
B('B04', [(0, V('ARR', 19.2, f=(50, 35))), (2.25, V('ARR', 30.0, f=(50, 35))), (4.2, V('ARR', 46.0, f=(50, 35))), (6.19, N('8,060', 'Since the Invincibles of 2004', 'DAYS', 'arsTV_12', 50, 40)),
          (8.62, N('85', 'Premier League 2025/26 · champions', 'POINTS · SEVEN CLEAR OF CITY', 'arsfans_12', 50, 25, crest='ars'))])
B('B05', [(0, V('LIFT', 54.0, f=(50, 40), slate='Selhurst Park · 24 May 2026', acc='lime', crest=['pal', 'ars'])), (2.67, V('LIFT', 527.0, f=(50, 40))), (4.3, V('LIFT', 542.0, f=(50, 40))), (5.82, P('arteta_02', 50, 25, (1.0, 1.1))),
          (7.08, P('arteta_04', 50, 30, (1.0, 1.12))), (9.99, P('artemo_09', 50, 25, (1.0, 1.1), lt=['Mikel Arteta', 'Arsenal manager · 24 May 2026']))], gap=.25)
SB(ART1, [(0, V('ART', base=6.0, z=(2.0, 2.05), f=(84, 38))), (1.38, V('ART', base=6.0, z=(1.04, 1.08), f=(50, 35)))], [[0, 1.65, '“They’ve been waiting for so long.'], [1.65, 3.3, LM % 'They fully deserve it' + '.”']], tail=.35)
B('B06', [(0, P('arsTV_02', 50, 25, (1.0, 1.1))), (2.73, V('LIFT', 553.6, f=(50, 40))), (4.6, P('arteta_14', 50, 30, (1.0, 1.1))), (6.03, V('LIFT', 612.2, f=(50, 40))), (7.7, V('LIFT', 696.0, f=(50, 40))),
          (9.35, G('split', limg=K('pepbye_06'), lpos='50% 20%', lk='MANCHESTER CITY', lt='GUARDIOLA', lacc='sky', rimg=K('salahbye_15'), rpos='50% 20%', rk='LIVERPOOL', rt='SALAH', racc='risk', fs=130, ty=830))], gap=.4)

# ================================================================ 3 · 24 MAY
CH('CHAPTER THREE', 'THE SUNDAY<br>OF GOODBYES', 'pepbye_12', acc='sky', pos='50% 40%')
B('C01', [(0, V('PES', 1.0, f=(50, 35), slate='Etihad Stadium · 24 May 2026', acc='sky', crest='mci')), (1.6, V('PES', 84.0, z=(1.0, 1.05), f=(50, 30))), (3.92, P('pepbye_08', 50, 30, (1.0, 1.1))),
          (5.26, V('PEM', 8.0, f=(50, 35))), (7.19, V('PEM', 183.6, f=(50, 40))), (8.75, V('PES', 250.5, f=(50, 35))), (10.08, P('pepbye_04', 50, 40, (1.0, 1.1))), (12.2, V('PES', 108.0, z=(1.0, 1.05), f=(50, 30)))], gap=.2)
SB(PEP1, [(0, V('PES', 132.0, z=(1.0, 1.05), f=(50, 30), lt=['Pep Guardiola', 'Farewell message · 22 May 2026'])), (2.95, P('pepbye_05', 50, 25, (1.0, 1.1)))],
   [[0, 2.2, '“Don’t ask me the reasons I’m leaving.'], [2.4, 3.7, 'There is no reason.'], [3.9, 6.6, 'But deep inside, ' + LM % 'I know it’s my time' + '.”']], tail=.4)
B('C02', [(0, V('SLS', 194.0, f=(50, 40), slate='Anfield · 24 May 2026', acc='risk', crest=['liv', 'bre'])), (2.7, P('salahbye_02', 50, 30, (1.0, 1.1))), (6.12, V('SLS', 265.0, f=(50, 40))), (7.66, V('SLS', 37.0, f=(50, 40))),
          (9.1, V('SLS', 205.0, f=(50, 40))), (10.96, P('salahbye_09', 50, 25, (1.0, 1.1))), (13.11, V('SLS', 308.0, z=(1.0, 1.06), f=(45, 30)))], gap=.2)
SB(SAL1, [(0, P('salahbye_04', 50, 30, (1.0, 1.1), lt=['Mohamed Salah', 'Anfield · 24 May 2026'], acc='risk')), (4.0, V('SLS', 187.0, z=(1.0, 1.06), f=(50, 35)))],
   [[0, 2.2, '“Not like, ‘Oh, come on, just go away,'], [2.2, 3.4, 'we don’t want you anymore.’'], [3.5, 6.9, 'You see ' + LM % 'the love from the fans' + '. This is the most important thing.”']], tail=.4)
B('C03', [(0, G('duo', items=[['assets/pin/pepbye_03.jpg', 'Pep Guardiola', 'Manchester City · 2016–2026', '50% 20%'], ['assets/pin/salahbye_03.jpg', 'Mohamed Salah', 'Liverpool · 2017–2026', '50% 20%']])),
          (6.4, V('LIFT', 615.0, f=(50, 40))), (8.04, V('LIFT', 545.0, f=(50, 40)))])
B('C04', [(0, P('arsTV_11', 50, 40, (1.0, 1.1))), (2.41, V('UPF', 58.0, f=(50, 40), slate='Puskás Aréna · Budapest · 30 May 2026', acc='lime', crest=['psg', 'ars'])), (5.23, V('THO', 269.0, f=(50, 50)))], gap=.4)

# ================================================================ 4 · BUDAPEST
CH('CHAPTER FOUR', 'BUDAPEST', 'gabriel_10', acc='risk', pos='50% 30%')
B('D01', [(0, V('THO', 342.0, f=(50, 50))), (2.6, V('UPF', 61.5, f=(50, 40))), (5.27, P('havertz_04', 50, 30, (1.0, 1.1))), (6.5, P('havertz_11', 55, 35, (1.0, 1.1)))])
B('D02', [(0, V('THO', 402.0, f=(50, 50))), (3.37, N('65′', 'Paris Saint-Germain 1–1 Arsenal', 'DEMBÉLÉ · PENALTY', 'havertz_07', 50, 40, acc='risk', crest='psg')), (6.0, V('THO', 588.0, f=(50, 50))), (7.88, V('THO', 760.0, f=(50, 50)))])
B('D03', [(0, N('4–3', 'Penalty shoot-out · Budapest', 'PARIS SAINT-GERMAIN', 'gabriel_01', 50, 40, acc='risk')), (2.0, P('gabriel_13', 50, 30, (1.0, 1.1))), (3.9, V('UPF', 115.0, f=(50, 40))), (5.54, V('UPF', 7.0, f=(50, 40))),
          (8.8, P('gabriel_15', 50, 22, (1.0, 1.12)))], gap=.3)
SB(ART2, [(0, P('gabriel_09', 50, 30, (1.0, 1.08), lt=['Mikel Arteta', 'After the final · 30 May 2026 · original audio'])), (3.6, P('artemo_01', 50, 25, (1.0, 1.1))), (7.0, P('gabriel_11', 50, 25, (1.0, 1.1))),
          (10.4, P('artemo_06', 50, 25, (1.0, 1.08))), (13.2, P('gabriel_12', 50, 30, (1.0, 1.08), bw=1))],
   [[0, 1.35, '“' + LM % 'Pain' + '.'], [1.35, 3.45, 'That’s it.'], [3.7, 6.9, 'When you are so close in the competition,'], [6.9, 9.6, 'a few penalty kicks away'], [9.6, 12.4, 'from winning the biggest football club competition,'], [12.4, 16.5, LM % 'that’s the way we should feel' + '.”']], tail=.4)
B('D04', [(0, G('split', limg=K('arsTV_13'), lpos='50% 30%', lk='24 MAY', lt='CHAMPIONS', lacc='lime', rimg=K('gabriel_06'), rpos='50% 30%', rk='30 MAY', rt='RUNNERS-UP', racc='risk', fs=130, ty=830)), (3.39, P('artemo_04', 50, 25, (1.0, 1.1), bw=1))], gap=.3)
B('D05', [(0, V('UPF', 20.0, f=(50, 40))), (2.23, V('FER', 0.0 + .05, z=(1.0, 1.04), f=(50, 50), slate='World Cup 2026 · United States, Canada, Mexico', acc='gold')), (5.79, P('messi26_14', 50, 25, (1.0, 1.1), crest='arg'))], gap=.4)

# ================================================================ 5 · JULY
CH('CHAPTER FIVE', 'A WORLD CUP<br>IN AMERICA', 'ferranwc_07', acc='gold', pos='50% 25%')
B('E01', [(0, P('pochusa_00', 50, 25, (1.0, 1.1), slate='United States · June 2026', acc='sky', crest='usa')), (1.69, P('pochusa_10', 50, 25, (1.0, 1.1))), (3.6, P('pochusa_06', 50, 30, (1.0, 1.08))),
          (5.71, N('4–1', 'Round of 16 · Belgium v United States', 'OUT', 'pochusa_03', 50, 25, acc='risk', crest='bel'))], gap=.25)
SB(POC1, [(0, P('pochusa_13', 50, 25, (1.0, 1.08), lt=['Mauricio Pochettino', 'United States coach · July 2026 · original audio'], acc='sky'))], [[0, 2.45, '“I think we were not in our level.'], [2.6, 5.2, 'I think ' + LM % 'we never connect with the game' + '.”']], tail=.4)
B('E02', [(0, P('tuchel_01', 50, 25, (1.0, 1.1), crest='eng')), (1.6, P('tuchel_03', 50, 25, (1.0, 1.08))), (4.49, P('tuchel_11', 50, 25, (1.0, 1.1), slate='Atlanta · 15 July 2026', acc='risk')),
          (7.2, N('2–1', 'Semi-final · England v Argentina', 'ARGENTINA', 'tuchel_02', 50, 25, acc='risk', crest='arg')), (9.27, N('7', 'World Cups in a row', 'ENGLAND OUT TO A TOP-TEN TEAM', 'tuchel_00', 50, 25, acc='risk'))])
B('E03', [(0, N('19', 'July 2026 · World Cup final', 'METLIFE STADIUM · NEW JERSEY', 'ferranwc_10', 50, 40, acc='gold')), (4.74, G('split', limg=K('ferranwc_06'), lpos='50% 25%', lk='WORLD CUP FINAL', lt='SPAIN', lacc='gold', rimg=K('messi26_02'), rpos='50% 20%', rk='WORLD CUP FINAL', rt='ARGENTINA', racc='sky', fs=130, ty=830)),
          (6.77, P('messi26_03', 50, 20, (1.0, 1.1))), (9.35, P('messi26_12', 50, 20, (1.0, 1.1)))])
B('E04', [(0, N('8', 'Lionel Messi · World Cup 2026', 'GOALS', 'messi26_00', 50, 20, acc='sky')), (2.43, P('messicry_09', 50, 30, (1.0, 1.1))), (5.04, P('messicry_13', 50, 25, (1.0, 1.1))), (6.97, V('AFP', 1.0, f=(50, 40), slate='Madrid · 19 July 2026', acc='gold')),
          (9.95, N('106′', 'Spain v Argentina · extra time', 'FERRAN TORRES', 'ferranwc_03', 50, 25, acc='gold')), (12.51, V('FER', 3.7, z=(1.0, 1.05), f=(45, 55))), (14.9, V('FER', 8.4, z=(1.0, 1.05), f=(40, 50))), (16.52, P('ferranwc_08', 50, 25, (1.0, 1.1), crest='esp'))], gap=.25)
B('E05', [(0, P('messicry_03', 50, 20, (1.0, 1.1)))], gap=.2)
place(TQ('messicry_00', '“The pain is immense and it’s going to take a long time for *this wound to heal.”*', 'Lionel Messi', 'Social media · July 2026', dur=3.4, pos='50% 20%', f=[60, 25], fs=80), t, t + 6.0); t += 6.1
B('E06', [(0, P('ferranwc_13', 50, 25, (1.0, 1.1))), (3.16, P('ferranpsg_05', 50, 25, (1.0, 1.1), slate='Paris · 15 August 2026', acc='sky')),
          (4.62, G('transfer', img=K('ferranpsg_04'), pos='50% 20%', rows=[['bar', 'psg', 'AUGUST 2026 · AROUND', '€50M', None, 'Ferran Torres']])), (8.14, P('ferranpsg_07', 50, 25, (1.0, 1.1))), (10.3, P('ferranwc_09', 50, 30, (1.0, 1.1), bw=1))], gap=.5)

# ================================================================ 6 · OCTOBER
CH('CHAPTER SIX', 'THE STRIKER WHO<br>NEVER WON ANYTHING', 'kanespurs_05', pos='50% 25%')
B('F01', [(0, P('kanespurs_07', 50, 30, (1.0, 1.1), crest='tot')), (2.31, P('kanespurs_10', 50, 30, (1.0, 1.1))), (4.43, P('kanespurs_03', 50, 25, (1.0, 1.1))), (6.31, V('KBL', 0.2, f=(50, 45))), (8.15, P('kanespurs_14', 50, 30, (1.0, 1.1)))])
B('F02', [(0, P('kanespurs_12', 50, 30, (1.0, 1.1), crest='bay')), (2.68, V('KBD', 8.5, z=(1.0, 1.05), f=(45, 35), slate='London Palladium · 26 October 2026', acc='gold')), (5.0, V('KBD', 23.0, f=(50, 35))),
          (7.48, V('KBD', 52.0, f=(50, 35))), (9.16, P('kanebdo_07', 50, 25, (1.0, 1.1))), (12.44, N('25', 'Ballon d’Or · the last English winner: Michael Owen, 2001', 'YEARS', 'kanebdo_12', 50, 25, acc='gold')),
          (15.41, V('KBD', 98.0, f=(50, 35)))], gap=.25)
SB(KAN1, [(0, V('KBD', 336.0, f=(50, 35), lt=['Harry Kane', 'Ballon d’Or · 26 October 2026'], acc='gold')), (3.0, P('kanebdo_04', 50, 25, (1.0, 1.08))), (6.3, V('KBD', 398.4, z=(1.04, 1.08), f=(50, 32))), (9.2, P('kanebdo_09', 50, 25, (1.0, 1.08)))],
   [[0, 3.45, '“I want to say thank you to Tottenham Hotspur as well.'], [3.75, 9.9, 'I wouldn’t be where I am today ' + LM % 'without Tottenham' + ', for sure.”']], tail=.4)
B('F03', [(0, P('kanebdo_15', 50, 25, (1.0, 1.1))), (3.64, V('AMU', 114.0, f=(50, 40))), (5.04, P('mubottom_07', 50, 40, (1.0, 1.1), bw=1)), (7.4, P('pochmu_03', 50, 25, (1.0, 1.1)))], gap=.4)

# ================================================================ 7 · DECEMBER
CH('CHAPTER SEVEN', 'CHRISTMAS<br>AT THE BOTTOM', 'pochmu_09', acc='risk', pos='50% 30%')
B('G01', [(0, P('carrick_09', 50, 25, (1.0, 1.1), crest='mun')), (2.79, P('carrick_15', 50, 25, (1.0, 1.1))), (4.7, N('2028', 'Michael Carrick · new contract', 'UNTIL JUNE', 'carrick_10', 50, 25))])
B('G02', [(0, P('carrick_13', 50, 30, (1.0, 1.1), slate='November 2026', acc='risk', bw=1)), (4.32, P('carrick_08', 50, 25, (1.0, 1.1), bw=1)), (5.63, P('pochusa_01', 50, 25, (1.0, 1.1))), (8.0, P('pochmu_13', 50, 30, (1.0, 1.1))),
          (11.11, N('5/6', 'Pochettino’s first six league games', 'DEFEATS', 'pochmu_04', 50, 30, acc='risk'))])
B('G03', [(0, V('AMU', 8.0, f=(50, 45), slate='Emirates Stadium · 20 December 2026', acc='risk', crest=['ars', 'mun'])), (1.5, V('AMU', 48.0, f=(50, 40))), (2.64, V('AMU', 90.5, f=(50, 40))), (4.9, V('AMU', 115.75, f=(50, 40))),
          (6.2, P('mubottom_05', 50, 30, (1.0, 1.1))), (8.04, N('1936', 'Bottom on Christmas Day', 'THE LAST TIME', 'pochmu_06', 50, 25, acc='risk'))], gap=.2)
SB(POC2, [(0, V('POA', base=400.8, z=(1.0, 1.04), f=(50, 30), lt=['Mauricio Pochettino', 'Manchester United manager · 20 December 2026'], acc='risk')), (4.6, V('POA', base=400.8, z=(1.12, 1.16), f=(50, 26)))],
   [[0, 2.7, '“When you are in the bottom three,'], [2.7, 4.3, LM % 'that is a disaster' + '.'], [4.3, 7.5, 'It’s a disaster for a club, for Manchester United.”']], tail=.4)
B('G04', [(0, N('10/11', 'Bottom on Christmas Day', 'RELEGATED', 'mubottom_00', 50, 30, acc='risk')), (4.79, V('AMU', 111.6, f=(50, 40))), (6.82, V('AMU', 118.55, f=(50, 40))),
          (8.29, N('+6', 'Premier League · Christmas Day 2026', 'ARSENAL TOP', 'arteta_01', 50, 25, crest='ars'))], gap=.5)

# ================================================================ 8 · VERDICT
CH('THE VERDICT', 'NOTHING<br>IS ETERNAL', 'pepbye_10', acc='lime', pos='50% 40%')
B('H01', [(0, V('PEM', 30.15, f=(50, 35))), (1.55, V('PEM', 194.47, f=(50, 40))), (2.58, V('LIFT', 576.0, f=(50, 40))), (4.0, V('PES', 552.0, f=(50, 35))), (5.26, V('SLS', 211.0, f=(50, 40))), (6.53, P('messicry_07', 50, 40, (1.0, 1.08))),
          (8.24, P('kanebdo_00', 50, 25, (1.0, 1.1))), (11.3, P('mubottom_03', 50, 30, (1.0, 1.1), bw=1))], gap=.3)
B('H02', [(0, V('PEM', 189.55, f=(50, 40))), (1.5, V('PEM', 191.19, f=(50, 40))), (2.76, V('PEM', 186.63, f=(50, 40))), (4.1, V('PES', 560.0, f=(50, 35)))], gap=.25)
SB(PEP2, [(0, V('PEM', 37.99, f=(50, 35))), (1.47, V('PEM', 39.59, f=(50, 35))), (2.2, V('PEM', 40.43, f=(50, 35))), (3.02, V('PEM', 41.35, f=(50, 35))), (4.24, V('PEM', 42.67, f=(50, 35))),
          (5.38, V('PEM', 43.91, f=(50, 35))), (6.0, V('PEM', 44.63, f=(50, 35))), (6.78, V('PEM', 45.51, f=(50, 35))), (7.66, V('PEM', 46.5, f=(50, 35)))],
   [[0, 1.5, '“' + LM % 'Eternal' + ' will be the feeling,'], [1.7, 4.5, 'the people, the memories,'], [4.7, 8.2, 'the love I have for my Manchester City.”']], tail=.4)
B('H03', [(0, V('LIFT', 721.0, f=(50, 40))), (2.49, V('ART', 9.5, z=(1.04, 1.08), f=(50, 35))), (5.08, V('SLS', 197.0, f=(50, 35))), (7.05, P('messicry_02', 50, 30, (1.0, 1.1))), (9.15, V('POA', 392.0, z=(1.0, 1.04), f=(50, 30))),
          (12.56, G('duo', items=[['assets/pin/st_lift657.jpg', 'Arsenal', 'Premier League', '50% 40%'], ['assets/pin/st_upf118.jpg', 'Paris Saint-Germain', 'Champions League', '50% 50%'], ['assets/pin/spaintrophy_04.jpg', 'Spain', 'World Cup', '50% 30%']]))], gap=1.2)
place(dict(type='end'), t, t + 10); t += 10

# ---- crowd: fan recordings keep their own sound (low); broadcast clips are muted and get a stadium bed instead; never under a real soundbite
_nat = [(e['at'], e['at'] + wavdur(e['f'])) for e in audio if e['kind'] == 'nat']
def amb(src, ss, at, d, gain=-6):
    f = f'assets/vo/amb_{src}_{ss}_{round(d, 2)}.wav'
    if not os.path.exists(f): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', SRC[src], '-vn', '-af', f'highpass=f=150,lowpass=f=7000,volume={gain}dB,afade=t=in:d=0.15,afade=t=out:st={max(0, d - .5):.2f}:d=0.5', '-ar', '48000', '-ac', '2', f], check=True)
    audio.append(dict(f=f, at=round(at, 3), kind='amb'))
_bed = [8.0, 14.0, 21.0, 59.0, 63.0, 66.0, 116.0, 118.5, 3.0, 10.5]; _n = 0
for s in shots:
    if s['type'] != 'video' or any(a < s['b'] and s['a'] < b for a, b in _nat): continue
    k = s['_k']; d = s['b'] - s['a']
    if k in OWNSOUND: amb(k, s['_ss'], s['a'], d)
    elif k in ('BOU', 'AMU', 'KBL', 'LIFT', 'SLS', 'PES'): amb('UPF', _bed[_n % 10], s['a'], d, -10); _n += 1
# ---- light sound design: sub hit on chapters and titles, air on graphic cards
for s in shots:
    ty = s['type']; fx = lambda f, at: audio.append(dict(f=f'assets/sfx/{f}.wav', at=round(max(0, at), 3), kind='sfx'))
    if ty == 'chapter': fx('boom', s['a'] + .05)
    if ty == 'title2': fx('boom', s['a'] + .5); fx('whoosh', s['a'] - .1)
    if ty in ('number', 'word', 'split', 'duo', 'transfer', 'tquote'): fx('whoosh', s['a'] - .15)
    if ty == 'number': fx('hit', s['a'] + .1)
json.dump(dict(T0=0, END=round(t, 3), shots=shots), open('build/timeline.json', 'w'))
open('timeline.js', 'w').write('window.TL = ' + json.dumps(dict(T0=0, END=round(t, 3), shots=shots)) + ';')
json.dump(dict(END=round(t, 3), events=audio, chapters=CHS), open('build/audio.json', 'w'), indent=0)
import re
imgs = re.findall(r'"((?:assets/pin|assets/photos)/[^"]+\.(?:jpg|png))"', json.dumps(shots))
miss = [i for i in set(imgs) if not os.path.exists(i)]
main = [s['b'] - s['a'] for s in shots[:-1]]
print('shots', len(shots), 'end', round(t, 1), 'avg', round(sum(main) / len(main), 2), 'chapters', CHS)
print('\n'.join(ERR)); print('repeats:', {i: imgs.count(i) for i in set(imgs) if imgs.count(i) > 1}, '\nmissing:', miss)
