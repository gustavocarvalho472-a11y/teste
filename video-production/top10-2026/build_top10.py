#!/usr/bin/env python3
"""'The 10 Moments That Defined Football in 2026' — TOP 10 FILM -> timeline.js + build/audio.json"""
import json, os, subprocess, hashlib, re
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
from cuts import *
DUR = json.load(open('assets/vo/durations.json'))
# ---- sources. Crops keep logos, score bugs, burned subtitles, name tags and channel watermarks out of frame
SRC.update({'BOU': R + 'bou_city_hl.mp4', 'AMU': R + 'ars_mu_hl.mp4', 'ARR': R + 'ars_players_react.mp4', 'LIFT': R + 'ars_lift.mp4', 'SLS': R + 'salah_salutes.mp4',
            'KBD': R + 'kane_bdo_bayern.mp4', 'KBL': R + 'kane_bundesliga.mp4', 'UPF': R + 'ucl_pens_fan.mp4', 'THO': R + 'ucl_final_thogden.mp4', 'FER': R + 'ferran_goal_fan.mp4',
            'AFP': R + 'spain_fans_afp.mp4', 'SCF': R + 'sc_final_fcb.mp4', 'KVC': R + 'kdb_vs_city.mp4', 'CNH': R + 'city_napoli_hl.mp4', 'CVH': R + 'city_villa_hl.mp4',
            'LBH': R + 'liv_bre_hl.mp4', 'KSG': R + 'kane_season_goals.mp4', 'MFH': R + 'mu_forest_hl.mp4', 'WCA': R + 'wc_anthems_fan.mp4', 'FR2': R + 'ferran_goal_fan2.mp4',
            'ARS': R + 'arg_fans_semi.mp4', 'BOX': R + 'eng_fans_boxpark.mp4', 'BEL': R + 'bel_fans_41.mp4', 'R26': '/home/user/teste/video-production/kdb/assets/real/kdb_returns_2026.mp4'})
CROP = {'PEM': '1632:918:144:0', 'PES': '1100:619:40:70', 'ART': '1500:844:210:80', 'CAR': '1600:900:160:60', 'POA': '1600:900:160:40', 'SLS': '1680:945:60:100',
        'KBD': '1560:878:220:40', 'KBL': '1150:647:20:20', 'BOU': '1640:922:140:110', 'AMU': '1640:922:140:110', 'ARR': '1820:1024:50:28', 'LIFT': '1150:647:20:50',
        'UPF': '1800:1012:60:34', 'THO': '520:292:100:50', 'FER': '1800:1012:60:0', 'AFP': '1100:619:20:80',
        'SCF': '1600:900:160:130', 'KVC': '1440:810:240:0', 'CNH': '1200:675:360:120', 'CVH': '1440:810:240:40', 'LBH': '1640:922:140:110', 'KSG': '1440:810:120:180',
        'MFH': '1440:810:240:110', 'MOP': '1248:702:310:0', 'WCA': '1920:1080:0:0', 'FR2': '1920:1080:0:0', 'ARS': '1920:1080:0:0', 'BOX': '1920:1080:0:0',
        'BEL': '1440:810:240:40', 'R26': '1920:1080:0:0'}
SHARP = {'PES': ',unsharp=5:5:0.5', 'KBL': ',unsharp=5:5:0.5', 'LIFT': ',unsharp=5:5:0.5', 'AFP': ',unsharp=5:5:0.4', 'THO': ',unsharp=5:5:0.8', 'MOP': ',unsharp=5:5:0.3'}
TV = {'BOU', 'AMU', 'KBL', 'LIFT', 'PES', 'SLS', 'KBD', 'SCF', 'KVC', 'CNH', 'CVH', 'LBH', 'KSG', 'MFH'}   # broadcast / event feed: muted, never more than 3 s per take
BANNED = {'AUC', 'PBE', 'SAL'}                                                                          # audio only
OWNSOUND = {'FER', 'UPF', 'AFP', 'ARR', 'FR2', 'ARS', 'BOX', 'BEL', 'WCA', 'R26'}                       # fan and club recordings: their own crowd sound, low
OK = {}
for k, f in SRC.items():   # single-shot windows between hard cuts
    n = os.path.basename(f)[:-4]; j = f'build/sc_{n}.json'
    if os.path.exists(j): d = json.load(open(j)); c = [0] + d['cuts'] + [d['dur']]; OK[k] = [(round(a + .06, 2), round(b - .06, 2)) for a, b in zip(c, c[1:]) if b - a > .4]
# dissolves and continuous fan recordings: windows checked by eye on the frame sheets
OK['SLS'] = [(24.5, 29.5), (36.5, 41.5), (186.5, 191.6), (193.0, 203.0), (204.5, 209.0), (210.5, 215.5), (264.5, 271.5), (306.0, 312.5)]
OK['UPF'] = [(0.0, 26.0), (57.0, 71.0), (114.5, 122.0)]
OK['FER'] = [(0.0, 6.35), (8.3, 16.9)]
OK['LBH'] = [(11.7, 15.6), (91.6, 95.6), (96.0, 101.6), (102.0, 103.8)]
OK['CVH'] = [(36.25, 42.1), (105.6, 108.78), (112.0, 119.6)]
OK['WCA'] = [(0.0, 361.0)]
OK['FR2'] = [(0.0, 38.0)]
OK['R26'] = [(0.0, 84.0)]
OK['BEL'] = [(377.6, 389.4), (451.5, 460.5)]
shots, audio, used, ERR = [], [], set(), []; t = 0.0
def seq(src, ss, d):
    assert src not in BANNED, src
    assert src not in TV or d <= 3.02, f'{src}: broadcast footage longer than 3 s ({d:.2f})'
    w = next((w for w in OK[src] if w[0] <= ss < w[1]), None); assert w, f'{src} {ss} not a checked single-shot window {[x for x in OK[src] if abs(x[0] - ss) < 40]}'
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
G = lambda _t, **k: dict(type=_t, **k)
def V(src, ss=0, z=(1.0, 1.05), f=(50, 40), **k): return dict(type='video', vsrc=src, ss=ss, r=25, s=list(z), f=list(f), **k)
def TQ(img, text, who, src, **k): return dict(type='tquote', img=K(img), text=text, who=who, src=src, **k)
def N(n, kicker, cap, img, x=50, y=30, acc='lime', **k): return G('number', n=n, kicker=kicker, cap=cap, img=K(img), pos=f'{x}% {y}%', acc=acc, **k)
LM = '<span style="color:var(--lime)">%s</span>'
BOARD = lambda n, **k: G('top10', lit=n, done=True, litAt=.05, hide1=True, **k)
CHS = []   # start of each countdown item (for music and chapters)
def ITEM(): CHS.append(round(t, 3))

# ================================================================ OPENING · curiosity hooks, then the list
B('I01', [(0, V('MFH', 105.0, slate='Old Trafford · May 2026', acc='lime', crest='mun')), (2.2, V('CAR', 100.0, z=(1.0, 1.04), f=(50, 30))), (4.0, V('AMU', 22.0, f=(50, 45))),
          (5.26, P('mubottom_13', 50, 30, (1.0, 1.1), slate='Christmas Day 2026', acc='risk', crest='mun')), (6.55, N('1936', 'Bottom on Christmas Day', 'THE LAST TIME', 'pochmu_06', 50, 25, acc='risk'))], gap=.3)
B('I02', [(0, V('FR2', 3.6, z=(1.0, 1.06), f=(40, 55), slate='World Cup final · 19 July 2026', acc='gold')), (3.79, V('FR2', 16.0, f=(50, 50))),
          (5.45, P('ferranpsg_05', 50, 25, (1.0, 1.1), slate='Paris · August 2026', acc='sky'))], gap=.3)
B('I03', [(0, V('CVH', 106.0, z=(1.0, 1.05), f=(45, 35), slate='Etihad Stadium · 24 May 2026', acc='sky', crest='mci')), (2.51, V('PEM', 8.0, f=(50, 35))), (3.86, V('PEM', 183.6, f=(50, 40))), (5.4, P('pepbye_13', 50, 25, (1.0, 1.1))),
          (6.48, P('kanespurs_07', 50, 30, (1.0, 1.1), bw=1, crest='tot')), (9.17, P('kanespurs_10', 50, 30, (1.0, 1.1), bw=1)), (11.55, V('KBD', 70.8, z=(1.0, 1.05), f=(50, 35)))], gap=.3)
B('I04', [(0, V('UPF', 2.0, f=(50, 40), slate='Budapest · 30 May 2026', acc='lime', crest=['psg', 'ars'])), (1.27, V('THO', 760.0, f=(50, 50))), (3.77, P('gabriel_13', 50, 30, (1.0, 1.1))),
          (5.41, V('LIFT', 527.0, f=(50, 40))), (7.41, V('ARR', 12.6, f=(50, 35)))], gap=.45)
B('I05', [(0, G('top10', stagger=True, hide1=True, t0=.3, dt=.55, bg='arsfans_11'))], gap=.3)
B('I06', [(0, G('top10', lit=1, hide1=True, litAt=.1)), (6.43, P('alonso_02', 50, 25, (1.0, 1.1), slate='Madrid · January 2026', acc='risk', crest='rma')),
          (9.71, P('alonso_15', 50, 25, (1.0, 1.1)))], gap=.4)

# ================================================================ #10 · REAL MADRID
ITEM()
B('R10', [(0, BOARD(10)), (0.95, V('SCF', 175.0, f=(50, 45), rank=[10, 'Real Madrid’s revolving door', 'Jeddah · Madrid · 2026']))], gap=.6)
B('T10A', [(0, V('SCF', 104.4, f=(50, 45), slate='Super Cup final · Jeddah · January 2026', acc='risk', crest=['bar', 'rma'])), (2.8, V('SCF', 98.0, f=(50, 40))), (4.72, V('SCF', 238.1, f=(50, 40))),
           (6.16, N('3–2', 'Barcelona v Real Madrid · Super Cup final', 'XABI ALONSO SACKED', 'alonso_06', 50, 25, acc='risk')), (8.84, P('alonso_10', 50, 25, (1.0, 1.1))), (10.61, P('alonso_00', 50, 25, (1.0, 1.1), bw=1))])
B('T10B', [(0, V('MOP', 82.85, f=(50, 35), slate='Real Madrid · 11 June 2026', acc='lime', crest='rma')), (1.58, V('MOP', 106.7, f=(50, 35))), (3.6, P('mou26_15', 50, 25, (1.0, 1.1))),
           (6.94, N('13', 'José Mourinho left Real Madrid in 2013', 'YEARS', 'mou26_12', 50, 25))], gap=.3)
SB(MOU1, [(0, V('MOP', base=24.0, z=(1.0, 1.04), f=(40, 30), lt=['José Mourinho', 'Real Madrid presentation · June 2026 · original audio'])), (2.7, V('MOP', base=29.2, z=(1.08, 1.12), f=(38, 28)))],
   [[0, 2.4, '“It’s coming home.'], [2.7, 5.5, 'It’s ' + LM % 'more beautiful than the first time' + '.”']], tail=.35)
B('T10C', [(0, P('barca26_01', 50, 30, (1.0, 1.1), slate='La Liga · Christmas Day 2026', acc='barca', crest='bar')), (2.2, N('+8', 'La Liga · Christmas Day 2026', 'BARCELONA TOP', 'barca26_00', 50, 30, acc='barca')),
           (4.45, V('SCF', 220.92, f=(50, 35))), (6.3, V('SCF', 233.1, f=(50, 35))), (7.56, P('mou26_08', 50, 25, (1.0, 1.1)))], gap=.5)

# ================================================================ #9 · DE BRUYNE
ITEM()
B('R09', [(0, BOARD(9)), (0.93, V('KVC', 7.2, z=(1.0, 1.05), f=(50, 35), rank=[9, 'De Bruyne comes home', 'Etihad Stadium · 24 November 2026']))], gap=.6)
B('T09A', [(0, V('R26', 2.0, f=(50, 40), slate='Etihad Stadium · 24 November 2026', acc='sky', crest='mci')), (1.82, V('KVC', 12.0, f=(50, 35))), (3.2, P('kdbnap_07', 50, 25, (1.0, 1.1))),
           (4.43, P('kdbnap_06', 50, 20, (1.0, 1.1))), (6.0, V('CNH', 10.0, f=(50, 45))), (7.69, V('KVC', 30.0, f=(50, 45)))])
B('T09B', [(0, V('CNH', 115.0, f=(50, 45))), (1.82, N('2–2', 'Manchester City v Napoli · Champions League', 'FULL TIME', 'kdbnap_12', 50, 25, acc='sky')), (3.85, V('KVC', 121.9, f=(50, 35))),
           (5.1, V('R26', 60.0, f=(50, 40))), (7.45, V('KVC', 3.3, z=(1.0, 1.06), f=(50, 40)))], gap=.2)
SB('assets/vo/CHANT26.wav', [(0, V('R26', base=14.0, z=(1.0, 1.05), f=(50, 40), label='Etihad Stadium · original sound'))], tail=-.4)
B('T09C', [(0, P('kdbnap_09', 50, 25, (1.0, 1.1))), (2.0, P('kdbnap_01', 50, 25, (1.0, 1.1))), (3.63, V('R26', 70.0, f=(50, 40)))], gap=.5)

# ================================================================ #8 · WORLD CUP IN AMERICA
ITEM()
B('R08', [(0, BOARD(8)), (0.92, V('ARS', 153.8, f=(50, 40), rank=[8, 'The World Cup comes to America', 'United States · Canada · Mexico']))], gap=.6)
B('T08A', [(0, N('48', 'The first World Cup with', 'TEAMS', 'pochusa_06', 50, 30, acc='gold')), (2.75, P('pochusa_00', 50, 25, (1.0, 1.1), slate='United States · June 2026', acc='sky', crest='usa')),
           (4.74, P('pochusa_10', 50, 25, (1.0, 1.1))), (6.39, V('BEL', 378.5, f=(50, 40), crest='bel')), (8.79, N('4–1', 'Round of 16 · Belgium v United States', 'OUT', 'pochusa_03', 50, 25, acc='risk', crest='bel'))], gap=.25)
SB(POC1, [(0, P('pochusa_13', 50, 25, (1.0, 1.08), lt=['Mauricio Pochettino', 'United States coach · July 2026 · original audio'], acc='sky'))],
   [[0, 2.45, '“I think we were not in our level.'], [2.6, 5.2, 'I think ' + LM % 'we never connect with the game' + '.”']], tail=.4)
B('T08B', [(0, V('BOX', 30.0, f=(50, 40), crest='eng')), (1.58, P('tuchel_01', 50, 25, (1.0, 1.1))), (3.0, P('tuchel_03', 50, 25, (1.0, 1.08))),
           (4.5, V('ARS', 22.0, f=(50, 45), slate='Atlanta · 15 July 2026', acc='risk', crest=['arg', 'eng'])), (7.16, N('2–1', 'Semi-final · Argentina v England', 'ARGENTINA', 'tuchel_02', 50, 25, acc='risk', crest='arg'))])
B('T08C', [(0, V('BOX', 194.5, f=(50, 40))), (2.36, N('7', 'World Cups in a row', 'ENGLAND OUT TO A TOP-TEN TEAM', 'tuchel_00', 50, 25, acc='risk')), (5.8, V('ARS', 436.0, f=(50, 45))),
           (7.4, V('ARS', 446.0, f=(50, 45)))], gap=.5)

# ================================================================ #7 · SALAH
ITEM()
B('R07', [(0, BOARD(7)), (0.99, V('LBH', 12.0, z=(1.0, 1.05), f=(50, 35), rank=[7, 'Salah says goodbye', 'Anfield · 24 May 2026']))], gap=.6)
B('T07A', [(0, V('SLS', 194.0, f=(50, 40), slate='Anfield · 24 May 2026', acc='risk', crest=['liv', 'bre'])), (1.48, P('salahbye_02', 50, 30, (1.0, 1.1))), (3.1, V('SLS', 265.0, f=(50, 40))),
           (4.64, V('LBH', 92.0, f=(50, 45))), (6.4, V('LBH', 102.0, f=(50, 45)))], gap=.2)
B('T07B', [(0, N('74′', 'Liverpool v Brentford', 'SALAH OFF', 'salahbye_09', 50, 25, acc='risk')), (2.97, V('SLS', 198.0, f=(50, 40))), (4.86, V('SLS', 205.0, f=(50, 40))),
           (6.79, P('salahbye_00', 50, 25, (1.0, 1.1)))], gap=.2)
SB(SAL1, [(0, P('salahbye_04', 50, 30, (1.0, 1.1), lt=['Mohamed Salah', 'Anfield · 24 May 2026'], acc='risk')), (4.0, V('SLS', 187.0, z=(1.0, 1.06), f=(50, 35)))],
   [[0, 2.2, '“Not like, ‘Oh, come on, just go away,'], [2.2, 3.4, 'we don’t want you anymore.’'], [3.5, 6.9, 'You see ' + LM % 'the love from the fans' + '. This is the most important thing.”']], tail=.4)
B('T07C', [(0, V('PES', 1.0, f=(50, 35), slate='Etihad Stadium · 24 May 2026', acc='sky', crest='mci')), (1.43, V('PES', 250.5, f=(50, 35))), (2.58, P('pepbye_12', 50, 40, (1.0, 1.1), bw=1))], gap=.5)

# ================================================================ #6 · GUARDIOLA
ITEM()
B('R06', [(0, BOARD(6)), (0.98, V('PES', 461.0, z=(1.0, 1.06), f=(50, 30), rank=[6, 'Guardiola leaves City', 'Manchester · 22 May 2026']))], gap=.6)
B('T06A', [(0, V('PEM', 3.0, f=(50, 35), slate='Manchester · 22 May 2026', acc='sky')), (2.5, P('pepbye_04', 50, 40, (1.0, 1.1))), (4.76, N('10', 'Pep Guardiola at Manchester City', 'YEARS · 2016–2026', 'pepbye_15', 50, 40, acc='sky')),
           (7.04, P('pepbye_01', 50, 30, (1.0, 1.1))), (9.0, V('PES', 84.0, z=(1.0, 1.05), f=(50, 30)))], gap=.2)
SB(PEP1, [(0, V('PES', 132.0, z=(1.0, 1.05), f=(50, 30), lt=['Pep Guardiola', 'Farewell message · 22 May 2026'])), (2.95, P('pepbye_05', 50, 25, (1.0, 1.1)))],
   [[0, 2.2, '“Don’t ask me the reasons I’m leaving.'], [2.4, 3.7, 'There is no reason.'], [3.9, 6.6, 'But deep inside, ' + LM % 'I know it’s my time' + '.”']], tail=.4)
B('T06B', [(0, V('PES', 552.0, f=(50, 35))), (2.0, P('pepbye_06', 50, 20, (1.0, 1.1))), (4.42, V('PEM', 201.4, f=(50, 35)))], gap=.25)
SB(PEP0, [(0, V('PEM', base=31.8, z=(1.0, 1.06), f=(52, 35))), (3.38, V('PEM', base=31.8, z=(1.08, 1.12), f=(50, 35)))],
   [[0, 1.3, '“' + LM % 'Nothing is eternal' + '.'], [1.45, 3.7, 'If it was, I would be here.”']], tail=.4)
B('T06C', [(0, V('CVH', 112.2, f=(50, 35))), (1.65, V('PES', 108.0, z=(1.0, 1.05), f=(50, 30))), (3.83, P('maresca_09', 50, 30, (1.0, 1.1), crest='mci')),
           (5.33, P('maresca_07', 50, 25, (1.0, 1.1), lt=['Enzo Maresca', 'Manchester City manager'], acc='sky'))], gap=.5)

# ================================================================ #5 · KANE
ITEM()
B('R05', [(0, BOARD(5)), (0.96, V('KSG', 83.0, f=(50, 40), rank=[5, 'Harry Kane finally wins', 'London · 26 October 2026']))], gap=.6)
B('T05A', [(0, P('kanespurs_03', 50, 25, (1.0, 1.1), crest='tot')), (1.9, V('KBL', 0.2, f=(50, 45))), (3.41, P('kanespurs_14', 50, 30, (1.0, 1.1), bw=1)), (5.08, V('KSG', 65.5, f=(50, 40), crest='bay')),
           (6.61, V('KSG', 98.0, f=(50, 40))), (8.0, V('KSG', 220.54, f=(50, 40)))])
B('T05B', [(0, V('KBD', 8.5, z=(1.0, 1.05), f=(45, 35), slate='London Palladium · 26 October 2026', acc='gold')), (1.65, V('KBD', 23.0, f=(50, 35))), (3.18, V('KBD', 52.0, f=(50, 35))),
           (4.83, P('mbyamal_05', 50, 25, (1.0, 1.08))), (8.13, N('25', 'Ballon d’Or · the last English winner: Michael Owen, 2001', 'YEARS', 'kanebdo_12', 50, 25, acc='gold')), (11.21, V('KBD', 98.0, f=(50, 35)))], gap=.25)
SB(KAN1, [(0, V('KBD', 336.0, f=(50, 35), lt=['Harry Kane', 'Ballon d’Or · 26 October 2026'], acc='gold')), (3.0, P('kanebdo_04', 50, 25, (1.0, 1.08))), (6.3, V('KBD', 398.4, z=(1.04, 1.08), f=(50, 32))), (9.2, P('kanebdo_09', 50, 25, (1.0, 1.08)))],
   [[0, 3.45, '“I want to say thank you to Tottenham Hotspur as well.'], [3.75, 9.9, 'I wouldn’t be where I am today ' + LM % 'without Tottenham' + ', for sure.”']], tail=.5)

# ================================================================ #4 · PSG
ITEM()
B('R04', [(0, BOARD(4)), (0.89, V('UPF', 12.0, f=(50, 40), rank=[4, 'PSG rule Europe again', 'Puskás Aréna · Budapest · 30 May 2026']))], gap=.6)
B('T04A', [(0, V('UPF', 58.0, f=(50, 40), slate='Puskás Aréna · Budapest · 30 May 2026', acc='lime', crest=['psg', 'ars'])), (2.44, V('THO', 269.0, f=(50, 50))),
           (4.48, N('20', 'Arsenal’s first Champions League final since 2006', 'YEARS', 'arsTV_11', 50, 40))])
B('T04B', [(0, P('havertz_04', 50, 30, (1.0, 1.1))), (2.63, V('THO', 402.0, f=(50, 50))), (4.2, N('65′', 'Paris Saint-Germain 1–1 Arsenal', 'DEMBÉLÉ · PENALTY', 'havertz_07', 50, 40, acc='risk', crest='psg')),
           (7.15, V('THO', 588.0, f=(50, 50))), (8.63, V('UPF', 61.5, f=(50, 40)))])
B('T04C', [(0, P('gabriel_15', 50, 22, (1.0, 1.12))), (2.83, N('4–3', 'Penalty shoot-out · Budapest', 'PARIS SAINT-GERMAIN', 'gabriel_01', 50, 40, acc='risk')), (5.38, V('UPF', 116.0, f=(50, 40))),
           (8.0, V('UPF', 20.0, f=(50, 40)))], gap=.3)
SB(ART2, [(0, P('gabriel_09', 50, 30, (1.0, 1.08), lt=['Mikel Arteta', 'After the final · 30 May 2026 · original audio'])), (3.6, P('artemo_01', 50, 25, (1.0, 1.1))), (7.0, P('gabriel_11', 50, 25, (1.0, 1.1))),
          (10.4, P('artemo_06', 50, 25, (1.0, 1.08))), (13.2, P('gabriel_12', 50, 30, (1.0, 1.08), bw=1))],
   [[0, 1.35, '“' + LM % 'Pain' + '.'], [1.35, 3.45, 'That’s it.'], [3.7, 6.9, 'When you are so close in the competition,'], [6.9, 9.6, 'a few penalty kicks away'], [9.6, 12.4, 'from winning the biggest football club competition,'], [12.4, 16.5, LM % 'that’s the way we should feel' + '.”']], tail=.4)
B('T04D', [(0, P('artemo_04', 50, 25, (1.0, 1.1), bw=1)), (1.45, P('arsTV_13', 50, 30, (1.0, 1.1), bw=1)), (4.48, BOARD(2))], gap=.5)

# ================================================================ #3 · MANCHESTER UNITED
ITEM()
B('R03', [(0, BOARD(3)), (1.05, V('AMU', 68.6, f=(50, 40), rank=[3, 'United, bottom at Christmas', 'Premier League · Christmas Day 2026']))], gap=.6)
B('T03A', [(0, V('MFH', 102.98, f=(50, 40), slate='Old Trafford · May 2026', acc='lime', crest='mun')), (1.7, N('3rd', 'Premier League 2025/26', 'MANCHESTER UNITED', 'carrick_11', 50, 25)),
           (3.97, P('carrick_04', 50, 30, (1.0, 1.1))), (5.93, N('2028', 'Michael Carrick · new contract', 'UNTIL JUNE', 'carrick_10', 50, 25))], gap=.3)
SB(CAR1, [(0, V('CAR', base=110.1, z=(1.04, 1.08), f=(50, 30), lt=['Michael Carrick', 'Manchester United · 17 May 2026']))], [[0, 2.25, '“I do genuinely think it was'], [2.25, 5.0, LM % 'a really fantastic achievement' + ' to be where we are at the moment.”']], tail=.35)
B('T03B', [(0, P('carrick_13', 50, 30, (1.0, 1.1), slate='November 2026', acc='risk', bw=1)), (2.4, V('AMU', 73.0, f=(50, 40))), (4.64, P('carrick_08', 50, 25, (1.0, 1.1), bw=1)),
           (5.98, P('pochusa_01', 50, 25, (1.0, 1.1))), (7.68, P('pochmu_13', 50, 30, (1.0, 1.1)))])
B('T03C', [(0, V('AMU', 8.0, f=(50, 45), slate='Emirates Stadium · 20 December 2026', acc='risk', crest=['ars', 'mun'])), (1.64, V('AMU', 90.5, f=(50, 40))), (2.9, V('AMU', 113.98, f=(50, 40))),
           (4.32, P('mubottom_05', 50, 30, (1.0, 1.1))), (5.87, G('word', img=K('mubottom_02'), pos='50% 30%', word='BOTTOM', fs=260, color='var(--risk)', f=[60, 30])), (8.25, P('mubottom_06', 50, 25, (1.0, 1.1), bw=1))], gap=.2)
SB(POC2, [(0, V('POA', base=400.8, z=(1.0, 1.04), f=(50, 30), lt=['Mauricio Pochettino', 'Manchester United manager · 20 December 2026'], acc='risk')), (4.6, V('POA', base=400.8, z=(1.12, 1.16), f=(50, 26)))],
   [[0, 2.7, '“When you are in the bottom three,'], [2.7, 4.3, LM % 'that is a disaster' + '.'], [4.3, 7.5, 'It’s a disaster for a club, for Manchester United.”']], tail=.4)
B('T03D', [(0, N('10/11', 'Bottom on Christmas Day', 'RELEGATED', 'mubottom_00', 50, 30, acc='risk')), (4.05, P('pochmu_09', 50, 30, (1.0, 1.1), bw=1))], gap=.5)

# ================================================================ #2 · ARSENAL
ITEM()
B('R02', [(0, BOARD(2)), (0.91, V('LIFT', 553.6, f=(50, 40), rank=[2, 'Arsenal end the wait', 'Premier League champions · May 2026']))], gap=.7)
B('T02A', [(0, N('2nd', '2022/23 · 2023/24 · 2024/25', 'THREE YEARS IN A ROW', 'arteta_07', 50, 25, acc='risk')), (3.15, V('BOU', 19.0, f=(50, 45), slate='Bournemouth · Tuesday 19 May 2026', acc='sky', crest=['bou', 'mci'])),
           (5.22, V('ARR', 40.0, f=(50, 35)))])
B('T02B', [(0, V('ARR', 42.6, f=(50, 35))), (2.29, V('BOU', 36.0, f=(50, 45))), (3.75, V('BOU', 66.0, f=(50, 45))), (5.6, N('90+5′', 'Bournemouth v Manchester City', 'STOPPAGE TIME', 'haaland_15', 50, 25, acc='sky')),
           (7.95, V('BOU', 102.8, f=(55, 45))), (10.5, V('ARR', 46.0, f=(50, 35)))])
B('T02C', [(0, N('8,060', 'Since the Invincibles of 2004', 'DAYS', 'arsTV_12', 50, 40)), (3.16, V('ARR', 19.2, f=(50, 35))), (5.56, N('85', 'Premier League 2025/26 · champions', 'POINTS · SEVEN CLEAR OF CITY', 'arsfans_12', 50, 25, crest='ars')),
           (8.69, V('LIFT', 54.0, f=(50, 40), slate='Selhurst Park · 24 May 2026', acc='lime', crest=['pal', 'ars'])), (10.23, V('LIFT', 542.0, f=(50, 40)))], gap=.25)
SB(ART1, [(0, V('ART', base=6.0, z=(2.0, 2.05), f=(84, 38))), (1.38, V('ART', base=6.0, z=(1.04, 1.08), f=(50, 35), lt=['Mikel Arteta', 'Arsenal manager · 24 May 2026']))],
   [[0, 1.65, '“They’ve been waiting for so long.'], [1.65, 3.3, LM % 'They fully deserve it' + '.”']], tail=.35)
B('T02D', [(0, P('arteta_02', 50, 25, (1.0, 1.1))), (1.89, N('+6', 'Premier League · Christmas Day 2026', 'ARSENAL TOP', 'arteta_01', 50, 25, crest='ars'))], gap=.6)

# ================================================================ #1 · SPAIN AND MESSI
ITEM()
B('R01', [(0, G('top10', lit=1, hide1=True, reveal=1.0, litAt=.05)), (2.3, V('FR2', 19.0, f=(50, 45), rank=[1, 'Spain, and Messi’s last World Cup', 'MetLife Stadium · 19 July 2026']))], gap=1.0)
B('T01A', [(0, V('WCA', 64.0, f=(50, 45), slate='MetLife Stadium · New Jersey · 19 July 2026', acc='gold', crest=['esp', 'arg'])), (2.5, V('WCA', 18.0, f=(50, 50))), (3.93, V('WCA', 300.0, f=(50, 50))),
           (5.6, V('WCA', 345.0, f=(50, 50))), (7.0, P('messi26_03', 50, 20, (1.0, 1.1))), (8.23, N('39', 'Lionel Messi · World Cup final', 'YEARS OLD', 'messi26_12', 50, 20, acc='sky'))], gap=.25)
B('T01B', [(0, N('8', 'Lionel Messi · World Cup 2026', 'GOALS', 'messi26_00', 50, 20, acc='sky')), (3.05, P('messicry_09', 50, 30, (1.0, 1.1))),
           (5.15, G('word', img=K('messi26_14'), pos='50% 25%', word='ONE<br>SHOT', fs=220, f=[60, 30], filter='grayscale(1) brightness(.6)'))], gap=.25)
B('T01C', [(0, P('enzored_08', 50, 30, (1.0, 1.08), crest='arg')), (2.68, N('106′', 'Spain v Argentina · extra time', 'FERRAN TORRES', 'ferranwc_03', 50, 25, acc='gold')), (5.34, V('FER', 2.4, z=(1.0, 1.05), f=(45, 55))),
           (8.78, V('FER', 8.4, z=(1.0, 1.05), f=(40, 50))), (10.72, V('AFP', 1.0, f=(50, 40), slate='Madrid · 19 July 2026', acc='gold'))], gap=.25)
B('T01D', [(0, P('messicry_03', 50, 20, (1.0, 1.1))), (2.6, P('messicry_13', 50, 25, (1.0, 1.1)))], gap=.2)
place(TQ('messicry_00', '“The pain is immense and it’s going to take a long time for *this wound to heal.”*', 'Lionel Messi', 'Social media · July 2026', dur=3.4, pos='50% 20%', f=[60, 25], fs=80), t, t + 6.0); t += 6.1
B('T01E', [(0, P('ferranpsg_07', 50, 25, (1.0, 1.1), slate='Paris · 15 August 2026', acc='sky')), (1.51, G('transfer', img=K('ferranpsg_04'), pos='50% 20%', rows=[['bar', 'psg', 'AUGUST 2026 · AROUND', '€50M', None, 'Ferran Torres']])),
           (5.45, P('ferranwc_09', 50, 30, (1.0, 1.1), bw=1))], gap=.6)

# ================================================================ OUTRO · the full list, then the verdict
ITEM()
B('X01', [(0, G('top10', stagger=True, t0=.05, dt=.12, bg='spaintrophy_14')), (4.45, V('PEM', 189.55, f=(50, 40))), (5.8, V('SLS', 211.0, f=(50, 40))), (7.13, V('LIFT', 576.0, f=(50, 40))),
          (8.85, V('ARR', 30.0, f=(50, 35)))], gap=.3)
B('X02', [(0, V('POA', 392.0, z=(1.0, 1.04), f=(50, 30))), (1.56, P('mubottom_03', 50, 30, (1.0, 1.1), bw=1))], gap=1.2)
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
    elif k in TV - {'PES', 'KBD'}: amb('UPF', _bed[_n % 10], s['a'], d, -10); _n += 1
# ---- sound design: the number slams in on each reveal; air on the board and the graphic cards
for s in shots:
    ty = s['type']; fx = lambda f, at: audio.append(dict(f=f'assets/sfx/{f}.wav', at=round(max(0, at), 3), kind='sfx'))
    if s.get('rank'): fx('boom', s['a'] + .03); fx('hit', s['a'] + .05)
    if ty == 'top10': fx('whoosh', s['a'] - .1)
    if ty == 'top10' and s.get('reveal') is not None: fx('boom', s['a'] + s['reveal'])
    if ty in ('number', 'word', 'split', 'duo', 'transfer', 'tquote'): fx('whoosh', s['a'] - .15)
    if ty == 'number': fx('hit', s['a'] + .1)
json.dump(dict(T0=0, END=round(t, 3), shots=shots), open('build/timeline.json', 'w'))
open('timeline.js', 'w').write('window.TL = ' + json.dumps(dict(T0=0, END=round(t, 3), shots=shots)) + ';')
json.dump(dict(END=round(t, 3), events=audio, chapters=CHS), open('build/audio.json', 'w'), indent=0)
imgs = re.findall(r'"((?:assets/pin|assets/photos)/[^"]+\.(?:jpg|png))"', json.dumps(shots))
miss = [i for i in set(imgs) if not os.path.exists(i)]
main = [s['b'] - s['a'] for s in shots[:-1]]
print('shots', len(shots), 'end', round(t, 1), 'avg', round(sum(main) / len(main), 2), 'items', CHS)
print('\n'.join(ERR)); print('repeats:', {i: imgs.count(i) for i in set(imgs) if imgs.count(i) > 1}, '\nmissing:', miss)
