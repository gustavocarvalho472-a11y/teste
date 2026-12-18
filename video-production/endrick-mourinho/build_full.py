#!/usr/bin/env python3
"""KDB 'Football Will Never See Another Kevin De Bruyne' — FULL FILM -> timeline.js + build/audio.json"""
import json, os, subprocess, hashlib, sys
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
DUR = json.load(open('assets/vo/durations.json'))
SRC = {'FC': 'assets/real/farewell_complete.mp4', 'FB': 'assets/real/farewell_bids.mp4', 'R26': 'assets/real/kdb_returns_2026.mp4', 'PLA': 'assets/real/pl_kdb_assists.mp4',
       'K100': 'assets/real/kdb_100.mp4', 'WOB': 'assets/real/wob_kdb.mp4', 'WW': 'assets/real/wob_weltstar.mp4', 'HEN': 'assets/real/henry_genius.mp4', 'PEPP': 'assets/real/pep_sad_day.mp4',
       'MOU13': 'assets/real/mou_walkout2.mp4'}
CROP = {'FC': '1568:882:96:96', 'FB': '1600:900:120:68', 'R26': None, 'PLA': '1600:900:40:110', 'K100': '1066:600:26:73', 'WOB': '1600:900:40:110', 'WW': '1600:900:40:110',
        'HEN': '1100:619:40:20', 'PEPP': '1600:900:160:30', 'MOU13': None}   # FC: fan-channel logo + label; FB: NBC bug + PL ticker
OK = {'FC': [(17.6, 21.0), (22.5, 26.5), (41.0, 44.5), (66.8, 72.0), (97.0, 104.0), (104.5, 110.0), (154.0, 162.0), (180.0, 186.0), (188.0, 194.0), (230.5, 236.0), (239.0, 245.0), (272.6, 277.0),
             (290.6, 295.0), (296.5, 303.0), (362.0, 366.0), (370.0, 376.5), (414.3, 418.8), (420.0, 427.0)],
      'FB': [(0.0, 5.3), (6.5, 14.0), (33.0, 40.0), (82.0, 84.8), (85.5, 88.0), (105.5, 108.5), (109.0, 113.8), (218.7, 229.0), (229.0, 231.6), (232.2, 234.6), (235.0, 238.5),
             (243.0, 246.0), (247.6, 250.0), (250.0, 253.0), (253.4, 256.0), (21.8, 24.6), (276.5, 288.0)], 'R26': [(0, 84)],
      'PLA': [(14.9, 17.5), (18.0, 19.6), (28.0, 30.6), (31.0, 32.9), (33.0, 35.5), (47.0, 50.6), (84.5, 87.6), (88.3, 90.3), (102.0, 105.0), (117.0, 120.8), (131.6, 135.5),
              (152.0, 158.8), (196.0, 199.6), (247.3, 253.0), (258.2, 262.8)],
      'WOB': [(92.0, 94.4), (131.5, 134.3), (144.6, 149.0), (201.0, 205.5)], 'WW': [(0.0, 4.6), (5.0, 9.5)], 'K100': [(44.5, 49.6), (412.0, 420.0), (427.0, 432.0)],
      'HEN': [(50.0, 62.0)], 'PEPP': [(456.8, 462.5)], 'MOU13': [(0, 76)]}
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


CHS = []
def CH(n, title, img, acc='lime', d=2.8, pos='50% 30%'):
    global t
    CHS.append(round(t, 3)); place(dict(type='chapter', kicker=n, title=title, img=img, acc=acc, pos=pos), t, t + d); t += d + .25
M = lambda src, ss, **k: dict(dict(type='monitor', vsrc=src, ss=ss, acc='sky'), **k)
Q = lambda img, text, who, src, **k: dict(type='quote', img=img, text=text, who=who, src=src, **k)
cut('MOU1', 'MOU13', 55.9, 9.8); cut('HENRY1', 'HEN', 53.9, 5.2); cut('PEP1', 'PEPP', 456.9, 5.4); cut('KDB2', 'FB', 21.8, 6.9); cut('KDB3', 'FB', 276.6, 10.6); cut('CHANT26', 'R26', 14.0, 9.0, fo=1.5)

# ================================================================ 1 · THE BOY THEY DIDN'T WANT
CH('CHAPTER ONE', 'THE BOY<br>THEY DIDN’T WANT', 'kid_gent.jpg', acc='lime')
B('A01', [(1, G('map', kicker='2005 · age 14', pts=[dict(name='Drongen', sub='home · near Ghent', lat=51.05, lon=3.66, dx=-300, dy=20), dict(name='Genk', sub='KRC Genk academy', lat=50.965, lon=5.50, dx=36, dy=-90)], dist='≈ 170 km', t0=.6, dt=2.6))], gap=.8)
B('A02', [(1, P('pitch_fog.jpg', pos='50% 50%', s=[1.0, 1.08], f=[50, 55], bw=1, label='Illustrative')), (1, G('print', img='kid_club.jpg', cap='Kevin De Bruyne, youth football', year='BELGIUM', w=1000, h=560, bw=1, rot=-1.5)),
          (1, P('pitch_goal.jpg', pos='50% 50%', s=[1.06, 1.0], f=[45, 50], bw=1, label='Illustrative'))])
B('A03', [(1, G('print', img='genk_youth.jpg', cap='Genk youth team', year='KRC GENK', w=1000, h=640, bw=1, rot=1.5, crest='gnk', crests=100)), (1, P('pitch_rural.jpg', pos='50% 60%', s=[1.0, 1.08], f=[50, 60], bw=1, label='Illustrative'))])
B('A04', [(1, P('pitch_rain.jpg', pos='50% 50%', s=[1.0, 1.1], f=[50, 50], bw=1, label='Illustrative')), (1.2, G('word', img='pitch_night.jpg', pos='50% 50%', word='TOO QUIET.', sub='No incident. No complaint about his football.', f=[50, 50]))])
B('A05', [(1, G('statement2', img='genk_title.jpg', pos='50% 40%', gap=.5, lines=['ALONE,', '<span style="color:var(--lime)">WITH SOMETHING</span>', '<span style="color:var(--lime)">TO PROVE.</span>']))])
B('A06', [(1, P('genk_title.jpg', pos='50% 35%', s=[1.1, 1.0], f=[50, 35], crest='gnk', crests=100, slate='KRC Genk · first team'))])
B('A07', [(1, G('doc', lines=['“You threw me in the garbage.', 'Now I’m doing well and you want me back?”'], hl=1.0, hd=1.6, hs=1.2, zoom=.08, fs=54, x=430, y=60, label='Kevin De Bruyne · The Players’ Tribune · 2019'))], gap=.7)
B('A08', [(1, P('bel_bw_portrait.jpg', pos='45% 35%', s=[1.02, 1.12], f=[45, 35], bw=1))])
B('A09', [(1, G('doc', lines=['“In the end, I should have just said thank you.', 'That experience was the fuel for my career.”'], hl=.1, hd=1.9, hs=1.3, zoom=.08, fs=50, x=430, y=60, label='Kevin De Bruyne · The Players’ Tribune · 2019', before=[90, 80], after=[94, 60, 88]))], gap=.8)
B('A10', [(1, P('young_blue.jpg', pos='50% 30%', s=[1.12, 1.0], f=[50, 30], bw=1)), (1, P('genk_white.jpg', pos='45% 30%', s=[1.0, 1.1], f=[45, 30]))])

# ================================================================ 2 · BETRAYED BY SOMEONE HE KNEW
CH('CHAPTER TWO', 'BETRAYED BY<br>SOMEONE HE KNEW', 'kdb_courtois.jpg', acc='risk')
B('B01', [(1, G('print', img='svw_sign.jpg', cap='Werder Bremen · loan', year='2012–13', w=1050, h=680, rot=-1.5, crest='svw', crests=110)), (1, P('svw_play.jpg', pos='50% 30%', s=[1.0, 1.1], f=[50, 30])),
          (1.1, P('hazard_kdb.jpg', pos='50% 35%', s=[1.0, 1.08], f=[50, 35], slate='Belgium · the golden generation', acc='gold', crest='bel', crests=110))])
B('B02', [(1, P('courtois_che.jpg', pos='50% 30%', s=[1.02, 1.12], f=[50, 30], lt=['Thibaut Courtois', 'Chelsea · on loan at Atlético Madrid'], acc='risk', crest='che', crests=100)),
          (1.2, G('split', limg='bel_portrait.jpg', lpos='50% 25%', lk='CHELSEA', lt='DE BRUYNE', lacc='sky', rimg='courtois_b.jpg', rpos='50% 30%', rk='CHELSEA', rt='COURTOIS', racc='risk', fs=80))])
B('B03', [(1, G('clips', kicker='Belgian press · 2014')), (1.3, G('print', img='kdb_courtois.jpg', cap='Belgium · 2014', year='TWO VERSIONS', w=1100, h=770, rot=1.2, bw=1))])
B('B04', [(1, G('print', img='book.jpg', cap='“Keep It Simple” · autobiography', year='KDB', w=620, h=860, rot=-2)), (1.1, P('wilmots.jpg', pos='50% 35%', s=[1.02, 1.12], f=[50, 35], lt=['Marc Wilmots', 'Belgium head coach · 2012–2016'], acc='risk', crest='bel', crests=100))])
B('B05', [(1, P('bel_selfie.jpg', pos='50% 40%', s=[1.0, 1.08], f=[50, 40])), (1, P('bel_squad.jpg', pos='50% 40%', s=[1.08, 1.0], f=[50, 40], tint='rgba(120,10,12,.25)'))])
B('B06', [(1, G('statement2', img='bel_squad.jpg', pos='30% 40%', gap=.5, lines=['A DRESSING ROOM', 'IS A FAMILY.', '<span style="color:var(--risk)">SOMETIMES.</span>']))])
B('B07', [(1, P('che_point.jpg', pos='50% 30%', s=[1.0, 1.1], f=[50, 30], crest='che', crests=100)), (1, P('che_cele.jpg', pos='50% 30%', s=[1.1, 1.0], f=[50, 30], bw=1))])

# ================================================================ 3 · THE CHELSEA MISTAKE
CH('CHAPTER THREE', 'THE CHELSEA<br>MISTAKE', 'che_bench.jpg', acc='risk', pos='70% 30%')
B('C01', [(1, P('mou_2013.jpg', pos='50% 30%', s=[1.02, 1.12], f=[50, 30], slate='Stamford Bridge · June 2013', acc='risk', crest='che', crests=100)), (1, G('print', img='svw_b.jpg', cap='Werder Bremen · 10 goals, 9 assists', year='2012–13', w=1000, h=740, rot=1.5, crest='svw', crests=100)),
          (1.1, P('mou_kdb.jpg', pos='50% 35%', s=[1.0, 1.1], f=[40, 35]))])
B('C02', [(1, P('che_run.jpg', pos='50% 30%', s=[1.0, 1.08], f=[50, 30], bw=1)), (1.1, P('mou_presser.jpg', pos='50% 35%', s=[1.02, 1.1], f=[50, 35], slate='Chelsea press conference · 2013', acc='risk'))])
SB('assets/vo/MOU1.wav', [(1, P('mou_portrait.jpg', pos='50% 22%', s=[1.0, 1.08], f=[50, 22], lt=['José Mourinho', 'Chelsea manager · 30 Sep 2013'], acc='risk', label='Audio · press conference')), (1, P('che_bench.jpg', pos='75% 35%', s=[1.08, 1.18], f=[75, 35], bw=1))],
   [[0, 2.2, '“With Kevin, it’s the same.'], [2.2, 6.4, 'He’s not selected because I didn’t like the match he played against Swindon,'], [6.4, 9.9, 'and I didn’t like ' + LM % 'the way he was training' + '.”']], tail=.3)
B('C03', [(1, P('mou_1.jpg' if False else 'mou_2013.jpg', pos='60% 30%', s=[1.14, 1.2], f=[60, 30], bw=1))], gap=.2)
B('C03b', [(1, Q('mou_portrait.jpg', '“They were just kids who couldn’t wait. And their careers say they were right. ' + LM % 'But it wasn’t down to me.' + '”', 'José Mourinho', 'The Obi One Podcast', acc='risk', kicker='Years later'))], gap=.6)
B('C04', [(1, P('che_run.jpg', pos='40% 30%', s=[1.15, 1.25], f=[40, 30])), (1, P('che_sign.jpg', pos='40% 30%', s=[1.0, 1.1], f=[40, 30], bw=1))])
B('C05', [(1, G('print', img='wob_sign.jpg', cap='VfL Wolfsburg · January 2014', year='£18M', w=1050, h=700, rot=-1.5, crest='wob', crests=110)),
          (1.6, G('transfer', img='che_bench.jpg', pos='60% 30%', rows=[['che', 'wob', 'JANUARY 2014', '£18M', '#fff', 'Chelsea let him go'], ['wob', 'mci', 'AUGUST 2015', '£55M', 'var(--sky)', 'City bring him back']], gap=1.4, src='Fees as reported'))])
B('C06', [(1, V('PLA', 258.2, s=[1.0, 1.06])), (1.2, G('statement2', img='city_bw.jpg', pos='50% 30%', gap=.5, lines=['FIRST, HE HAD', 'TO CONVINCE', '<span style="color:var(--sky)">ENGLAND.</span>']))])

# ================================================================ 4 · THE PLAYER ENGLAND HAD MISJUDGED
CH('CHAPTER FOUR', 'THE PLAYER ENGLAND<br>HAD MISJUDGED', 'wob_a.jpg', acc='lime')
B('D01', [(1, V('WOB', 201.0, slate='VfL Wolfsburg · 2014–15', acc='lime', crest='wob', crests=90)), (.8, V('WW', 5.0)), (.8, V('WOB', 131.5)), (.8, V('WOB', 144.6)),
          (1.2, G('print', img='wob_pokal.jpg', cap='German Cup winners', year='MAY 2015', w=900, h=920, pos='50% 40%', rot=1.5)), (1, P('wob_a.jpg', pos='50% 30%', s=[1.0, 1.08], f=[50, 30], tag='BUNDESLIGA PLAYER OF THE SEASON'))])
B('D02', [(1, P('city2015.jpg', pos='50% 30%', s=[1.0, 1.1], f=[50, 30], slate='Manchester City · August 2015', acc='sky', crest='mci', crests=100)), (1, G('number', n='£55M', kicker='The fee', acc='sky', cap='FOR A CHELSEA REJECT?', img='city_poster.jpg', pos='50% 25%'))])
B('D03', [(1, P('city_run.jpg', pos='50% 20%', s=[1.0, 1.08], f=[50, 25])), (1, P('pep_face.jpg', pos='50% 30%', s=[1.02, 1.12], f=[50, 30], lt=['Pep Guardiola', 'Manchester City · from 2016'], acc='sky'))])
B('D04', [(1, P('pep_kdb.jpg', pos='50% 30%', s=[1.0, 1.1], f=[50, 30]))], gap=.3)
B('D05', [(1, G('doc', pub='THE PLAYERS’ TRIBUNE', title='Let Me Talk', lines=['“You can be — easily —', 'a top five player in the world.”'], hl=.1, hd=1.0, hs=1.1, zoom=.08, fs=60, label='Pep Guardiola to Kevin De Bruyne, as recalled by De Bruyne · 2019'))], gap=.8)
B('D06', [(1, P('crown.jpg', pos='50% 25%', s=[1.0, 1.1], f=[50, 25])), (1, P('kdb_pl_trophy.jpg', pos='50% 30%', s=[1.1, 1.0], f=[50, 30], crest='mci', crests=100))])

# ================================================================ 5 · FOOTBALL FELT DIFFERENT
CH('CHAPTER FIVE', 'FOOTBALL<br>FELT DIFFERENT', 'city_bw.jpg', acc='sky')
B('E01', [(1, V('PLA', 117.0, s=[1.0, 1.05])), (1, P('haaland_smile.jpg', pos='50% 25%', s=[1.0, 1.08], f=[50, 25])), (1, V('PLA', 47.0, s=[1.0, 1.05])), (1.1, V('PLA', 102.0, s=[1.0, 1.05])), (1.2, P('haaland_hug.jpg', pos='50% 30%', s=[1.0, 1.08], f=[50, 30]))])
B('E02', [(1, V('PLA', 152.0, s=[1.0, 1.04])), (1.3, G('tactic', img='city_run.jpg', pos='50% 18%', kicker='Tactical vision · the pass nobody else saw', line=[1180, 330, 1860, 620], path='M 960 1000 C 1150 640, 1400 470, 1720 430', zone=[1720, 430, 70], cap='Doors where everyone else saw walls.')),
          (1, V('PLA', 28.0, s=[1.0, 1.05])), (.8, V('PLA', 31.0, s=[1.0, 1.05]))])
SB('assets/vo/HENRY1.wav', [(1, M('HEN', 53.9, kicker='CBS Sports · Thierry Henry', lt=['Thierry Henry', 'Arsenal & France legend']))], [[0, 2.0, '“…you’re not on his level.'], [2.0, 5.3, 'But I think he’s ' + LM % 'the most clever player I’ve seen in my life' + '.”']], tail=.4)
B('E03', [(1, V('PLA', 196.0, s=[1.0, 1.04], slate='2017–18 · the Centurions', acc='sky')), (1, P('pl_2018.jpg', pos='50% 30%', s=[1.0, 1.08], f=[50, 30])), (1.2, G('number', n='20', kicker='2019–20 · Premier League assists', acc='sky', cap='LEVEL WITH THIERRY HENRY’S RECORD', img='kdb_selfie_trophy.jpg', pos='50% 30%', src='Source: Premier League'))])
B('E04', [(1, V('PLA', 33.0, s=[1.0, 1.05])), (1, V('PLA', 14.9, s=[1.0, 1.05])), (1, V('PLA', 18.0, s=[1.0, 1.05]))])
B('E05', [(1, V('PLA', 84.5, s=[1.0, 1.05])), (1, V('PLA', 88.3, s=[1.0, 1.05])), (1, V('PLA', 131.6, s=[1.0, 1.05])), (1, V('K100', 412.0, s=[1.0, 1.05])), (1.1, V('PLA', 247.3, s=[1.0, 1.05])), (1, V('K100', 427.0, s=[1.0, 1.05]))])
B('E06', [(1, P('haaland_trophy.jpg', pos='50% 30%', s=[1.0, 1.08], f=[50, 30])), (1.2, P('kdb_baby_cele.jpg', pos='50% 35%', s=[1.08, 1.0], f=[50, 35], bw=1))])

# ================================================================ 6 · THE ONE TROPHY THAT WAS MISSING
CH('CHAPTER SIX', 'THE ONE TROPHY<br>THAT WAS MISSING', 'ucl_bw.jpg', acc='gold')
B('F01', [(1, P('pep_clap.jpg', pos='50% 30%', s=[1.0, 1.08], f=[50, 30], bw=1))])
B('F02', [(1, G('print', img='kdb_injured_finals.jpg', cap='Porto, 29 May 2021 · Istanbul, 10 June 2023', year='TWO FINALS', w=900, h=1000, pos='50% 40%', rot=-1.2)), (1, P('che_cele.jpg', pos='60% 30%', s=[1.2, 1.28], f=[60, 30], bw=1, tint='rgba(120,10,12,.35)'))])
B('F03', [(1, P('bernabeu.jpg', pos='50% 50%', s=[1.0, 1.1], f=[50, 50], slate='Bernabéu · May 2022', acc='risk'))])
B('F04', [(1, P('ist_bosphorus.jpg', pos='50% 50%', s=[1.0, 1.08], f=[50, 50], slate='Istanbul · 10 June 2023', acc='gold')), (1, P('kdb_ucl_pitch.jpg', pos='50% 30%', s=[1.0, 1.08], f=[50, 30], bw=1)), (1.2, P('pep_face.jpg', pos='50% 30%', s=[1.15, 1.22], f=[50, 30], bw=1))])
B('F05', [(1, P('rodri_goal.jpg', pos='50% 12%', s=[1.0, 1.1], f=[50, 20], slate='68′ · Istanbul', acc='sky'))], gap=.8)
B('F06', [(1, P('ist_winners.jpg', pos='50% 40%', s=[1.0, 1.08], f=[50, 40], crest='mci', crests=100))], gap=.8)
B('F07', [(1, P('ist_trophy.jpg', pos='50% 30%', s=[1.0, 1.08], f=[50, 30])), (1, P('kdb_lift_ucl.jpg', pos='50% 35%', s=[1.08, 1.0], f=[50, 35])), (1, P('ist_group.jpg', pos='50% 40%', s=[1.0, 1.06], f=[50, 40])), (1, P('ucl_bw.jpg', pos='50% 30%', s=[1.1, 1.0], f=[50, 30], bw=1))])

# ================================================================ 7 · THE GOODBYE HE DESERVED
CH('CHAPTER SEVEN', 'THE GOODBYE<br>HE DESERVED', 'fw_cele.jpg', acc='sky')
B('G01', [(1, V('FC', 17.6, slate='Etihad Stadium · 20 May 2025', acc='sky', s=[1.0, 1.05])), (1, V('FC', 22.5, s=[1.0, 1.05])), (1.2, G('number', n='19', kicker='Ten seasons at City', acc='sky', cap='TROPHIES · BY THE CLUB’S OWN COUNT', img='kdb_pl_trophy.jpg', pos='50% 30%'))])
B('G02', [(1, V('FB', 33.0, s=[1.0, 1.04])), (1, V('FB', 250.0, s=[1.0, 1.05])), (1, V('FC', 180.0, s=[1.0, 1.05])), (1, V('FB', 243.0, s=[1.0, 1.05]))])
SB('assets/vo/KDB2.wav', [(1, V('FB', 21.8, s=[1.0, 1.04])), (1.4, V('FB', 6.5, s=[1.0, 1.04], f=[55, 35]))], [[0, 3.0, '“Manchester is home.'], [3.0, 7.0, 'Manchester is where ' + LM % 'these little kids are born' + '.”']], tail=.3)
SB('assets/vo/PEP1.wav', [(1, V('PEPP', 456.9, lt=['Pep Guardiola', 'Press conference · April 2025'], acc='sky', s=[1.02, 1.08], f=[50, 35]))], [[0, 2.4, '“Always we had a special relation.'], [2.4, 5.6, 'Kevin is ' + LM % 'a special person, a special player' + '.”']], tail=.3)
B('G03', [(1, V('FC', 104.5, s=[1.0, 1.05])), (1.2, G('print', img='fw_chest.jpg', cap='A statue, outside the Etihad', year='ANNOUNCED 20 MAY 2025', w=780, h=900, pos='50% 25%', rot=1.5))])
SB('assets/vo/KDB3.wav', [(1, V('FB', 276.5, s=[1.0, 1.04], f=[55, 35]))], [[0, 4.4, '“Whenever I come back with these guys, with family and friends,'], [4.4, 8.0, 'I will be able to see myself standing around the stadium.'], [8.0, 10.8, 'So ' + LM % 'I will always be here' + '.”']], tail=.3)
B('G04', [(1, P('napoli_run.jpg', pos='50% 30%', s=[1.0, 1.08], f=[50, 30], slate='Napoli · September 2025', acc='sky', crest='nap', crests=100)), (1, P('napoli_a.jpg', pos='50% 30%', s=[1.08, 1.0], f=[50, 30])),
          (1.2, V('R26', 2.0, slate='Etihad Stadium · 24 November 2026', acc='sky', s=[1.0, 1.06]))])
SB('assets/vo/CHANT26.wav', [(1, V('R26', 40.0, s=[1.0, 1.05]))], tail=-.6)
B('G05', [(1, P('kid_gent.jpg', pos='50% 30%', s=[1.1, 1.0], f=[50, 30], bw=1)), (1.6, V('R26', 60.0, s=[1.0, 1.05]))])
B('G06', [(1, V('FC', 414.3, s=[1.0, 1.05])), (1, V('FB', 253.4, s=[1.0, 1.05]))])

# ================================================================ 8 · THERE WILL ONLY BE ONE
CH('CHAPTER EIGHT', 'THERE WILL<br>ONLY BE ONE', 'kdb_close.jpg', acc='lime')
B('H01', [(1, P('napoli_a.jpg', pos='50% 20%', s=[1.15, 1.25], f=[50, 20], bw=1)), (1.3, G('transfer', img='pitch_night.jpg', pos='50% 30%', rows=[['nap', 'psv', 'DECEMBER 2026', 'TALKS', '#fff', 'Confirmed by PSV coach Peter Bosz · no deal yet']], src='Ankle injury v Milan, Dec 2026 · Flashscore, Sky Italia'))])
B('H02', [(1, P('ist_julian.jpg' if False else 'kdb_kids.jpg', pos='50% 30%', s=[1.0, 1.08], f=[50, 30]))])
B('H03', [(1, P('kid_gent.jpg', pos='50% 30%', s=[1.0, 1.04], f=[50, 30], bw=1)), (1, P('che_bench.jpg', pos='75% 35%', s=[1.0, 1.04], f=[75, 35], bw=1)), (1, P('pep_kdb.jpg', pos='50% 30%', s=[1.04, 1.0], f=[50, 30]))])
B('H04', [(1, V('WW', 0.0, s=[1.0, 1.06])), (1, V('WOB', 92.0, s=[1.0, 1.06])), (1, V('FC', 230.5, s=[1.0, 1.05])), (1, V('FC', 239.0, s=[1.0, 1.05]))])
B('H05', [(1, V('FB', 232.6, s=[1.0, 1.04])), (1, V('FC', 41.6, s=[1.0, 1.04])), (1.2, V('FC', 362.4, s=[1.0, 1.04], f=[35, 45]))], gap=1.0)
B('H06', [(1, G('word', img='kdb_smile_end.jpg', pos='45% 30%', word='YOU HAD TO BE THERE.', color='#fff', filter='saturate(.85) brightness(.55)', f=[45, 30]))], gap=3.5)
place(dict(type='end'), t, t + 10); t += 10

json.dump(dict(T0=0, END=round(t, 3), shots=shots), open('build/timeline.json', 'w'))
open('timeline.js', 'w').write('window.TL = ' + json.dumps(dict(T0=0, END=round(t, 3), shots=shots)) + ';')
json.dump(dict(END=round(t, 3), events=audio, chapters=CHS), open('build/audio.json', 'w'), indent=0)
print('shots', len(shots), 'end', round(t, 1), 'chapters', CHS)
