#!/usr/bin/env python3
"""'I Added Up Every Goal by the Strikers Who Replaced Ronaldo' -> timeline.js + build/audio.json   (CHECK=1: plan only)"""
import json, os, subprocess, hashlib, re
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
from cuts import *
DUR = json.load(open('assets/vo/durations.json')); AL = json.load(open('build/align.json'))
TXT = dict(l.strip().split('|', 1) for l in open('lines.txt') if '|' in l)
SRC.update({k: R + v + '.mp4' for k, v in dict(KIS='kuw_kiss', KHL='kuw_hl', ODR='ot_drone', ROT='ron_leaves_ot', TSK='ron_tunnel_sky', RSP='ron_spurs_hl', RNF='ron_newcastle_fan', VIL='villa_hl', HVF='hoj_villa_fan',
    ZFU='zir_fulham', ZOF='zir_off', SES='ses_goals', CUP='cup23', FAC='facup24_dress', RVN='rvn_top10', R07='ron0607', CAM='ron_cam0607', FKD='fk2011', HBT='hoj_bts', S5B='hoj_siu25b', S5C='hoj_siu25c', S6B='hoj_siu26b',
    PDK='por_den52', TRN='ron_training', MFH='mu_forest_hl', AMU='ars_mu_hl', CAR='carrick_forest', POA='poch_post_arsenal', AMO='amorim_last', BRU='bruno_sky22', THN='tenhag_nl', BIC='bicycle', N30='nassr30').items()})
CROP = {'PB': '1480:832:0:28', 'WIN': '1340:754:330:66', 'RSI': '1040:585:160:82', 'EVR': '1000:562:270:40', 'R24': '1600:900:200:60', 'THG': '1700:956:0:60',
        'KIS': '1800:1012:60:30', 'KHL': '1640:922:140:140', 'ODR': '1920:1080:0:0', 'ROT': '1600:900:60:130', 'TSK': '1800:1012:60:34', 'RSP': '1640:922:60:158', 'RNF': '1800:1012:60:34', 'VIL': '1640:922:60:158', 'HVF': '1300:731:300:150',
        'ZFU': '1640:922:60:158', 'ZOF': '1480:832:440:240', 'SES': '1640:922:60:158', 'CUP': '1640:922:60:158', 'FAC': '1060:596:40:110', 'RVN': '1640:922:240:158', 'R07': '1040:585:0:120', 'CAM': '1560:878:0:180', 'FKD': '620:349:146:80',
        'HBT': '1500:844:0:200', 'S5B': '1800:1012:60:34', 'S5C': '1640:922:100:130', 'S6B': '1680:945:0:120', 'PDK': '1600:900:100:170', 'TRN': '1640:922:0:0', 'MFH': '1400:788:260:60', 'AMU': '1640:922:140:110', 'CAR': '1600:900:160:60',
        'POA': '1600:900:160:40', 'AMO': '1600:900:160:90', 'BRU': '1600:900:0:0', 'THN': '1800:1012:60:34', 'BIC': '1600:900:160:180', 'N30': '1400:788:440:140'}
SHARP = {'EVR': ',unsharp=5:5:0.5', 'RSI': ',unsharp=5:5:0.5', 'FAC': ',unsharp=5:5:0.4', 'R07': ',unsharp=5:5:0.4', 'FKD': ',unsharp=5:5:0.6', 'S6B': ',unsharp=5:5:0.3'}
TV = {'KHL', 'RSP', 'VIL', 'ZFU', 'SES', 'RVN', 'R07', 'CAM', 'FKD', 'S5B', 'S5C', 'PDK', 'MFH', 'AMU', 'TSK', 'CUP', 'BIC', 'N30'}   # broadcast feed: muted, never more than 3 s per take
OWNSOUND = {'KIS', 'ROT', 'RNF', 'HVF', 'ZOF', 'S6B'}                                                                        # stadium recordings by fans: their own sound, low
OK = {}
for k, f in SRC.items():
    j = f'build/sc_{os.path.basename(f)[:-4]}.json'
    if os.path.exists(j): d = json.load(open(j)); c = [0] + d['cuts'] + [d['dur']]; OK[k] = [(round(a + .08, 2), round(b - .08, 2)) for a, b in zip(c, c[1:]) if b - a > .4]
for k in ('PB', 'R24', 'EVR', 'ODR', 'KIS', 'S6B', 'HBT', 'ROT', 'TSK', 'THG', 'THN', 'RSI', 'BRU', 'TRN', 'FAC', 'ZOF', 'HVF', 'RNF', 'CAR', 'POA', 'AMO', 'CAM', 'R07', 'BIC', 'N30'):
    OK[k] = [(0, float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', SRC[k]])))]      # windows checked by eye on the frame sheets
shots, audio, used, ERR = [], [], set(), []; t = 0.0
def seq(src, ss, d, crop=None, flip=False):
    assert src not in TV or d <= 3.02, f'{src}: broadcast footage longer than 3 s ({d:.2f})'
    w = next((w for w in OK[src] if w[0] <= ss < w[1]), None); assert w, f'{src} {ss} not a single-shot window {[x for x in OK[src] if abs(x[0] - ss) < 40]}'
    assert ss + d <= w[1] + .12, f'{src} {ss}+{round(d, 2)} runs past the shot (ends {w[1]})'
    n_s = min(d + .1, w[1] - ss); key = f'{src}_{ss}_{round(n_s, 2)}'
    for k in used:
        s2, a2, d2 = k.split('_'); a2, d2 = float(a2), float(d2)
        assert not (s2 == src and ss < a2 + d2 - .15 and a2 < ss + n_s - .15), 'take repeated: ' + key + ' vs ' + k
    used.add(key); vf = f'crop={CROP.get(crop, crop) or CROP[src]},scale=1920:1080:flags=lanczos{SHARP.get(src, "")}{",hflip" if flip else ""},fps=25'
    name = 'v_' + hashlib.md5((key + vf).encode()).hexdigest()[:8]; out = f'assets/seq/{name}'
    if os.environ.get('CHECK'): return name, 1
    JOBS.append((src, ss, n_s, vf, out)); return name, int(round(n_s * 25))
JOBS = []
def place(spec, a, b):
    p = dict(spec)
    if 'vsrc' in p:
        p['_k'] = p['vsrc']; p['_ss'] = p['ss']
        try: p['seq'], p['n'] = seq(p.pop('vsrc'), p.pop('ss'), b - a, p.pop('crop', None), p.pop('flip', False))
        except AssertionError as e:
            if not os.environ.get('CHECK'): raise
            ERR.append(f'{a:7.2f} {e}'); p['seq'], p['n'] = 'x', 1
    shots.append(dict(a=round(a, 3), b=round(b, 3), **p))
def wavdur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
def W(bid, snip):
    """second of the narration beat where the words `snip` start"""
    if not isinstance(snip, str): return snip
    c = TXT[bid].index(snip); A = AL[bid]
    for (c0, s0), (c1, s1) in zip(A, A[1:]):
        if c0 <= c <= c1: return s0 if c == c0 else round(s0 + (s1 - s0) * (c - c0) / (c1 - c0), 2)
def B(bid, parts, gap=.35):
    global t
    d = DUR[bid]; audio.append(dict(f=f'assets/vo/{bid}.mp3', at=round(t, 3), kind='vo')); span = d + gap; P_ = [(W(bid, s), sp) for s, sp in parts]
    for i, (s, sp) in enumerate(P_):
        e = P_[i + 1][0] if i + 1 < len(P_) else span; assert e > s + .3, (bid, i, s, e); place(sp(s) if callable(sp) else sp, t + s, t + e)
    t += span
def SB(wav, parts, subs=(), tail=.3, lead=0):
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
def N(n, kicker, cap, img, x=50, y=30, acc='lime', **k): return G('number', n=n, kicker=kicker, cap=cap, img=K(img), pos=f'{x}% {y}%', acc=acc, **k)
LM = '<span style="color:var(--lime)">%s</span>'
SUSP = lambda out=(), **k: G('suspects', items=[dict(name='RONALDO', img=K('ron21_03'), pos='50% 12%', **({'out': True} if 0 in out else {})), dict(name='THE STRIKERS', img=K('hojmu_15'), pos='50% 5%', **({'out': True} if 1 in out else {})),
        dict(name='THE CAPTAIN', img=K('brucr_01'), pos='32% 20%', **({'out': k.pop('o2')} if 'o2' in k else {})), dict(name='THE CLUB', img=K('ot_06'), pos='50% 60%', **({'on': k.pop('o3')} if 'o3' in k else {}))], **k)
CHS = {}
def CH(n): CHS[n] = round(t, 3)

# ================================================================ OPENING · title and thumbnail said out loud: one man against the four who replaced him
CH('One man against four')
B('A01', [(0, V('RSP', 67.3, z=(1.0, 1.05), f=(50, 35))), (1.45, V('TSK', 13.7, f=(50, 40), slate='Old Trafford · October 2022', acc='risk')), ('the club brought', V('HBT', 239.6, crop='1590:894:0:60', f=(55, 30))),
          (5.52, G('managers', items=[dict(name=n, when='Signed ' + y, img=K(im), pos=ps, t=W('A01', n) - 5.57) for n, y, im, ps in (('Weghorst', 'January 2023 · loan', 'weg_02', '14% 0%'), ('Højlund', 'August 2023', 'hojmu_19', '50% 10%'), ('Zirkzee', 'July 2024', 'zir_16', '50% 10%'), ('Šeško', 'August 2025', 'ses_11', '50% 5%'))])),
          ('In the four', V('N30', 36.3, f=(50, 45))), ('Ronaldo, on', V('N30', 58.7, f=(50, 45))), ('has scored', G('seats', img=K('ot_13'), lt0=.05, ld=1.5))], gap=.3)
B('A03', [(0, V('VIL', 113.82, f=(50, 35))), (.86, P('weg_13', 50, 22, (1.0, 1.06))), (1.72, P('zir_11', 50, 25, (1.0, 1.06))), (2.58, V('SES', 487.5, f=(50, 35))), ('the four of', lambda s: G('versus', img=K('ot_03'), qAt=W('A03', 'to put it') - s)), ("I'll show", G('versus', img=K('ot_03'), qAt=-9, t0=10, zoom=1)),
          ('because for', V('EVR', 546.4, crop='1240:698:36:10', f=(50, 40))), (10.75, V('TSK', 61.0, crop='1240:698:620:110', f=(45, 35))), ('and that number', P('hojmu_05', 50, 15, (1.0, 1.08)))], gap=.45)
CH('How it ended')
B('A02', [(0, P('ronsad_14', 40, 30, (1.0, 1.08), bw=1)), ('Ronaldo sat', V('PB', 100.0, crop='1390:782:70:78', f=(50, 35), slate='November 2022', acc='risk')), ('and told him', V('PB', 160.6, f=(46, 35)))], gap=.25)
_PM = '<span style="font-weight:500;color:#C9CDD2">Piers Morgan:</span> '
SB(EXCH, [(0, V('PB', base=148.36, f=(65, 35))), (.72, V('PB', base=148.36, z=(1.0, 1.02), f=(46, 35))), (1.74, V('TSK', 153.6, crop='1440:810:240:60', f=(50, 35))), (3.06, V('PB', base=148.36, z=(1.06, 1.1), f=(46, 32), lt=['Cristiano Ronaldo', 'Piers Morgan Uncensored · original audio'])),
          (6.2, V('PB', base=148.36, f=(65, 35))), (7.7, V('PB', base=148.36, z=(1.12, 1.2), f=(47, 30)))],
   [[0, .95, _PM + '“They’re trying to force you out?”'], [.95, 3.06, '“Yes. Not only the coach,'], [3.06, 5.9, 'but the other two or three guys ' + LM % 'around the club' + '.”'], [6.2, 7.65, _PM + '“At the senior executive level?”'], [7.75, 8.45, '“Yes.'], [8.45, 10.4, LM % 'I felt betrayed' + '.”']], tail=.45)
SC0 = t
B('A04', [(0, V('KIS', 35.6, f=(45, 40), slate='Kuwait · 23 December 2026')), ('at forty-one', V('KIS', 10.55, crop='1920:1080:0:0', z=(1.0, 1.05), f=(45, 5))), ('he had lost', V('KHL', 67.8, f=(50, 35))),
          ('And that same', V('ODR', 23.0, slate='Old Trafford · Manchester', acc='risk')), ('Manchester United', P('amorim_03', 50, 30, (1.0, 1.06))), ('are bottom', G('word', img=K('mubottom_04'), pos='50% 60%', word='BOTTOM', fs=250, color='var(--risk)', f=[60, 60]))], gap=.35)
B('A05', [(0, V('BIC', 20.88, f=(50, 45))), ('even though', V('ROT', 16.2, crop='1360:765:200:160', f=(50, 45))), ('and got them', P('ronsad_12', 50, 12, (1.0, 1.06), bw=1))], gap=.35)
B('S02', [(0, SUSP(intro=True, dt=.16)), (2.6, P('tenhag_14', 50, 18, (1.0, 1.07), lt=['Erik ten Hag', 'Manchester United manager, 2022–2024'])), ("and I've kept", P('tenhag_10', 45, 18, (1.0, 1.08), bw=1))], gap=.5)

# ================================================================ 1 · RONALDO
CH('The case against Ronaldo')
B('R01', [(0, V('RNF', 105.0, f=(50, 40), slate='Old Trafford', acc='risk')), ('the answer', P('ronsad_09', 50, 12, (1.0, 1.08))), ('Against Tottenham', V('ROT', 1.0, crop='1360:765:200:160', f=(55, 40))), ('Erik ten Hag', P('tenhag_09', 50, 12, (1.0, 1.06))), (8.7, P('ronsad_15', 45, 35, (1.12, 1.18))),
          ('He refuses', P('ronsad_16', 50, 48, (1.0, 1.1), bw=1)), ('gets up', V('ROT', 13.9, crop='1360:765:200:160', f=(50, 45))), (13.3, V('ROT', 28.6, crop='1440:810:240:140', f=(50, 40))), ('and for the', P('ronsad_00', 50, 75, (1.0, 1.1)))], gap=.35)
B('R02', [(0, V('RSP', 112.3, crop='1400:788:440:170', f=(60, 45), slate='March 2022 · a hat-trick v Tottenham')), (2.3, N('3', 'Ronaldo · 2022/23', 'GOALS IN 16 GAMES', 'ronsad_06', 50, 12, acc='risk')), ('and a good', P('ronsad_03', 50, 10, (1.0, 1.08)))], gap=.3)
SB(WINT, [(0, V('PB', base=447.98, crop='WIN', z=(1.0, 1.04), f=(50, 35), lt=['Henry Winter', 'The Times · November 2022'], acc='risk')), (3.3, V('PB', base=447.98, crop='WIN', z=(1.12, 1.16), f=(50, 30)))],
   [[0, 1.0, '“He’s 37.'], [1.1, 4.4, 'He’s played, I think, 520 minutes in the Premier League,'], [4.4, 6.2, LM % 'one goal, no assist' + '.”']], tail=.35)
B('R03', [(0, P('ronsad_13', 50, 20, (1.0, 1.06))), (2.3, V('PB', 171.3, f=(46, 35), slate='November 2022')), ('In April', P('ronsad_05', 50, 25, (1.0, 1.08), bw=1)), ('Three months', P('ronsad_01', 50, 34, (1.0, 1.08), bw=1)), (12.1, P('ronsad_02', 50, 30, (1.0, 1.07))),
          ('Ronaldo missed', P('ron21_06', 50, 8, (1.0, 1.07))), ('and he says', V('PB', 164.9, f=(46, 35))), (18.9, P('ot_10', 50, 60, (1.0, 1.08)))], gap=.35)
SB(BEL1, [(0, V('PB', base=547.05, z=(1.0, 1.04), f=(46, 35), lt=['Cristiano Ronaldo', 'Piers Morgan Uncensored · November 2022'])), (3.4, V('PB', base=547.05, z=(1.12, 1.17), f=(47, 30)))],
   [[0, 1.0, '“I never, Piers,'], [1.0, 5.4, 'ever gonna change ' + LM % 'the health of my family' + ' for the football.'], [5.5, 7.1, 'Never.”']], tail=.25)
SB(BEL2, V('PB', base=560.55, z=(1.04, 1.09), f=(46, 32)), [[0, 1.75, '“It’s something that really hurt me,'], [1.75, 3.8, 'because ' + LM % 'they doubt of my words' + '.”']], tail=.4)
B('R04', [(0, V('ODR', 14.0, f=(50, 50))), ('and just over', P('ron21_08', 60, 15, (1.0, 1.08), slate='22 November 2022 · contract over', acc='risk')), ('What he did', V('TSK', 157.0, crop='1440:810:240:60', f=(50, 35))), ('and he said', P('brucr_12', 50, 12, (1.0, 1.07))), ('But for', P('ronpor_01', 50, 12, (1.0, 1.1)))], gap=.55)

# ================================================================ 2 · IT HAD WORKED BEFORE
CH('It had worked before')
B('P01', [(0, P('ron21_07', 50, 12, (1.0, 1.06))), ('because United', V('CUP', 11.0, f=(50, 40))), ('Three months', V('CUP', 15.2, f=(50, 40), slate='Wembley · February 2023')), ('they finished', P('tenhag_08', 50, 15, (1.0, 1.07))), ('and the year', V('FAC', 279.8, f=(50, 40), slate='Wembley · May 2024')), (11.6, P('tenhag_00', 50, 12, (1.0, 1.08)))], gap=.35)
B('P02', [(0, P('ot_03', 50, 50, (1.0, 1.08))), ('because in', P('fergie_01', 45, 6, (1.0, 1.06))), (5.0, V('CAM', 199.62, f=(50, 35))), (6.55, V('RVN', 40.0, f=(50, 35), lt=['Ruud van Nistelrooy', 'Manchester United, 2001–2006'])), ('the great', V('RVN', 89.05, f=(50, 35))), (10.3, P('rvn_04', 50, 10, (1.0, 1.06))), ('and won', P('ron06_01', 50, 12, (1.0, 1.08), slate='Premier League champions · 2007'))], gap=.3)
B('P03', [(0, P('ron06_11', 50, 15, (1.0, 1.06))), (1.9, V('CAM', 159.0, f=(35, 45))), (3.6, P('ron06_09', 50, 8, (1.0, 1.06))), ('and the boy', V('CAM', 162.15, f=(50, 40))), ('Sixteen years', V('ODR', 30.0, f=(50, 50))), ('United needed', P('hojmu_08', 50, 20, (1.0, 1.06))), ('and they went', V('HBT', 12.35, crop='1500:844:10:60', f=(50, 35), lt=['Rasmus Højlund', 'Signed for Manchester United · August 2023'])), (14.4, P('ron21_02', 50, 37, (1.0, 1.08)))], gap=.4)

# ================================================================ 3 · THE KID
CH('The kid who grew up a fan')
B('H01', [(0, V('HBT', 100.6, f=(38, 45))), (2.9, V('FKD', 9.0, f=(60, 45), slate='Copenhagen · 11 October 2011')), ('Denmark won', V('FKD', 30.55, f=(50, 40))), ('but what', V('FKD', 17.8, f=(55, 45))), (9.0, V('FKD', 43.2, f=(50, 45))), (10.95, V('HBT', 28.3, crop='1500:844:210:180', f=(50, 40))), ('Twelve years', V('HBT', 243.0, crop='1500:844:200:180', f=(50, 45))),
          ('United paid', N('£72m', 'August 2023 · up to', 'FOR A 20-YEAR-OLD', 'hojmu_16', 50, 20))], gap=.35)
B('H02', [(0, V('HBT', 254.7, crop='1500:844:200:150', f=(60, 45))), (.0 + 1.35, P('hojmu_03', 50, 45, (1.0, 1.06))), ('He arrived', V('HBT', 229.7, f=(45, 35))), ('game after', P('hojmu_01', 50, 15, (1.0, 1.08))), ('with the ground', V('RNF', 60.0, f=(50, 40))),
          ('until the', V('VIL', 101.0, f=(50, 40), slate='Old Trafford · 26 December 2023')), ('late on', V('VIL', 105.0, f=(50, 45))), ('when the ball', V('VIL', 110.75, f=(45, 45))), (16.35, V('VIL', 115.0, f=(50, 35))), (17.35, V('HVF', 58.95, f=(50, 45))), ('He came off', V('VIL', 145.6, f=(55, 35)))], gap=.35)
B('H03', [(0, P('hojmu_17', 50, 12, (1.0, 1.06))), ('just never', P('hojmu_09', 50, 12, (1.0, 1.06))), ('and after', N('26', 'Rasmus Højlund · 95 games', 'GOALS IN TWO SEASONS', 'hojmu_07', 50, 15))], gap=.45)
B('H04', [(0, P('hojmu_18', 50, 12, (1.0, 1.06))), ('for me', V('S5B', 15.9, f=(50, 45), slate='Copenhagen · 20 March 2025', acc='risk')), ('Højlund, still', P('hojden_10', 50, 12, (1.0, 1.06))), ('scores the', V('S5B', 23.0, f=(50, 45))), ('runs to', V('S5C', 28.5, f=(55, 40))), (10.0, P('hojden_01', 65, 30, (1.0, 1.08))),
          ('with Ronaldo', P('siuron_406', 50, 40, (1.0, 1.12))), (13.1, V('S5B', 49.0, f=(55, 60))), ('He swore', V('S5B', 43.12, z=(1.0, 1.06), f=(60, 40))), ('And two days', V('RSI', 5.0, f=(50, 35), slate='Portugal camp · 22 March 2025'))], gap=.2)
SB(RONS, [(0, V('RSI', base=27.25, z=(1.0, 1.04), f=(50, 30), lt=['Cristiano Ronaldo', 'Portugal press conference · original audio'])), (2.35, V('RSI', base=27.25, z=(1.14, 1.18), f=(48, 26)))],
   [[0, 2.0, '“For me, ' + LM % 'it’s an honour' + ','], [2.0, 4.7, 'but I hope that tomorrow ' + LM % 'he can see my celebration' + '.”']], tail=.35)
B('H05', [(0, V('PDK', 62.5, f=(50, 35), slate='Lisbon · 23 March 2025')), ('Portugal went', V('PDK', 119.42, f=(50, 40))), (2.8, P('ronpor_10', 50, 12, (1.0, 1.06))), ('and less', P('hojmu_12', 50, 15, (1.0, 1.08), slate='Napoli · September 2025', acc='sky'))], gap=.35)
CH('The count')
B('CTA1', [(0, V('TRN', 20.1, f=(55, 35))), ('because Ronaldo', V('TRN', 96.1, f=(50, 40))), ("I'm keeping", lambda s: G('cta', vsrc='TRN', ss=66.0, r=25, at=W('CTA1', 'so subscribe') - s - .25, click=W('CTA1', 'so subscribe') - s + .95))], gap=.45)

# ================================================================ 4 · THE OTHERS
CH('The other three')
B('O01', [(0, P('weg_04', 50, 12, (1.0, 1.06), lt=['Wout Weghorst', '2 goals'])), ('on loan', P('weg_10', 50, 12, (1.0, 1.06))), ('Then came', V('ZFU', 98.4, f=(55, 35), lt=['Joshua Zirkzee', '11 goals'])), ('who one night', V('ZOF', 19.0, crop='1300:731:280:260', flip=True, f=(60, 45), slate='v Newcastle · 30 December 2024', acc='risk')), ('and walked', V('ZOF', 54.4, crop='1500:844:210:230', f=(45, 55))), (11.5, V('ZOF', 60.0, crop='1500:844:210:230', f=(45, 55))),
          ("He's on eleven", P('zir_09', 55, 20, (1.0, 1.06))), ('And then', V('SES', 521.5, f=(50, 35), lt=['Benjamin Šeško', '14 goals'])), ('got to', P('ses_12', 50, 13, (1.0, 1.06))), ('and has been', P('ses_15', 50, 15, (1.0, 1.08), bw=1))], gap=.35)
B('O02', [(0, G('managers', items=[dict(name='Weghorst', when='2 goals', big=1, img=K('weg_05'), pos='50% 5%', t=.05), dict(name='Højlund', when='26 goals', big=1, img=K('hojden_00'), pos='50% 10%', t=.45), dict(name='Zirkzee', when='11 goals', big=1, img=K('zir_10'), pos='50% 5%', t=.85), dict(name='Šeško', when='14 goals', big=1, img=K('ses_17'), pos='50% 15%', t=1.25)])),
          ('and when all', P('ot_02', 50, 50, (1.0, 1.08))), ('I start', P('ot_08', 50, 60, (1.0, 1.1)))], gap=.5)

# ================================================================ 5 · THE CAPTAIN
CH('The captain')
B('E01', [(0, V('EVR', 5.6, crop='760:428:500:60', f=(55, 35), lt=['Patrice Evra', 'Rio Ferdinand Presents · 21 December 2026'])), ('He won', P('evra_02', 50, 6, (1.0, 1.06))), (3.4, P('evra_08', 50, 20, (1.0, 1.06))), ('and in Christmas', V('EVR', 542.0, crop='1240:698:36:10', f=(50, 40))), ('he pointed', P('brucr_02', 30, 30, (1.0, 1.08)))], gap=.3)
SB(EVRA, [(0, V('EVR', base=8.14, crop='900:506:380:50', z=(1.0, 1.03), f=(60, 35))), (1.0, V('EVR', base=8.14, crop='1240:698:20:10', z=(1.0, 1.04), f=(55, 35)))], [[0, 1.2, '“' + LM % 'I don’t like his energy' + '.'], [1.3, 3.5, 'No, no, I’m being straight.”']], tail=.4)
B('E02', [(0, V('EVR', 553.6, crop='900:506:380:50', f=(60, 35))), (2.5, P('brucr_16', 50, 4, (1.0, 1.07))), ('I looked', P('brucr_09', 50, 6, (1.0, 1.07))), ('Bruno has', V('BRU', 27.2, f=(40, 35), lt=['Bruno Fernandes', 'Asked about Ronaldo · November 2022'])), ('and in that', V('EVR', 557.2, crop='760:428:500:60', f=(55, 35))), (13.0, P('brucr_18', 45, 2, (1.0, 1.06))),
          ('For me', lambda s: SUSP((0, 1), o2=W('E02', 'Bruno comes') - s + .2, o3=W('E02', 'and that leaves') - s + .15))], gap=.6)

# ================================================================ 6 · THE CLUB
CH('The club')
B('C01', [(0, V('R24', 0.3, f=(50, 35), slate='Portugal · September 2024')), ('In twenty', V('R24', 4.4, f=(50, 45))), ('talking to', V('R24', 9.6, f=(50, 35))), ('he spoke', V('R24', 196.4, f=(52, 32)))], gap=.25)
SB(RON24, [(0, V('R24', base=189.36, z=(1.0, 1.04), f=(55, 32), lt=['Cristiano Ronaldo', 'Rio Ferdinand Presents · 2024 · original audio'])), (3.2, V('R24', base=189.36, z=(1.14, 1.19), f=(56, 28)))],
   [[0, 2.0, '“Manchester… they need'], [2.0, 4.95, LM % 'to rebuild everything' + ','], [4.95, 6.1, 'in my opinion.”']], tail=.4)
B('C02', [(0, V('R24', 206.0, f=(52, 32))), (2.4, P('ron21_05', 50, 8, (1.0, 1.07), bw=1)), ('Since then', G('managers', items=[dict(name='Erik ten Hag', when='Sacked · October 2024', img=K('tenhag_13'), pos='45% 10%', t=.05, gone=1.5), dict(name='Rúben Amorim', when='Sacked · January 2026', img=K('amorim_10'), pos='50% 15%', t=2.1, gone=3.2)])),
          ('They finished', P('carrick_02', 50, 25, (1.0, 1.06), lt=['Michael Carrick', 'Third in the Premier League · May 2026'])), (10.05, V('MFH', 134.55, crop='1400:788:100:20', f=(48, 40))), ('when it finally', V('MFH', 105.0, crop='1500:844:60:200', f=(50, 40))), ('and six months', P('carrick_06', 45, 25, (1.0, 1.07), bw=1, slate='November 2026', acc='risk')), (15.0, V('POA', 225.0, f=(48, 35), lt=['Mauricio Pochettino', 'Manchester United manager since November 2026'])),
          ('on the way', V('AMU', 57.6, f=(50, 45))), (19.3, G('word', img=K('ot_11'), pos='50% 40%', word='LAST<br>PLACE', fs=230, color='var(--risk)', f=[60, 60], sub='at Christmas, first time since 1936'))], gap=.55)

# ================================================================ 7 · THE ANSWER
CH('What Ten Hag answered')
B('T01', [(0, P('tenlev_01', 45, 50, (1.0, 1.06))), ('This autumn', V('THN', 126.0, crop='1500:844:120:60', f=(45, 35), slate='Dutch television · autumn 2026', acc='risk')), (4.4, P('ronnassr_17', 50, 9, (1.0, 1.07))), ('so nobody', V('THN', 187.1, f=(50, 35))), ('But the year', P('tenlev_00', 45, 12, (1.0, 1.07))), ('after a', V('THG', 14.0, f=(42, 35), slate='London · August 2025')), ('a reporter', V('THG', 26.0, f=(45, 35))), (15.6, P('ron21_19', 50, 12, (1.0, 1.08)))], gap=.35)
SB(TENH, [(0, V('THG', base=76.15, z=(1.0, 1.04), f=(42, 35), lt=['Erik ten Hag', 'Stamford Bridge · 8 August 2025 · original audio'])), (2.75, V('THG', base=76.15, z=(1.1, 1.16), f=(45, 32)))],
   [[0, 1.45, '“For me, it’s no problem.'], [1.45, 3.1, LM % 'He was never the problem' + ','], [3.1, 5.9, 'and I think that’s the past.”']], tail=.9)
SC1 = t
B('T02', [(0, lambda s: G('seats', img=K('ot_07'), pos='50% 50%', fill=[['Weghorst', 2, W('T02', 'Weghorst'), .3], ['Højlund', 26, W('T02', 'Højlund'), .6], ['Zirkzee', 11, W('T02', 'Zirkzee'), .4], ['Šeško', 14, W('T02', 'Šeško'), .7]], total=W('T02', 'fifty-three') + .1))], gap=1.3)
B('T03', [(0, V('KIS', 3.6, z=(1.0, 1.05), f=(50, 40))), ("in a weaker", V('BIC', 44.6, f=(55, 35))), ('and at an age', P('ronnassr_10', 50, 18, (1.0, 1.08))), ('And that penalty', V('KHL', 122.75, f=(60, 50))), ('the one for', V('KIS', 20.0, f=(50, 40))), ('was number', N('145', 'Kuwait · 23 December 2026', 'GOALS FOR AL NASSR', 'ronnassr_09', 50, 12)),
          ("which means", P('ron21_00', 50, 15, (1.0, 1.06))), (15.8, P('ron06_05', 50, 15, (1.0, 1.06))), (17.5, P('ron21_13', 50, 12, (1.0, 1.06)))], gap=.6)
B('T04', [(0, V('S6B', 0.05, f=(75, 60), slate='Copenhagen · 1 October 2026', acc='risk')), (1.9, P('hojden_16', 50, 12, (1.0, 1.06))), ('the day after', P('ronnassr_19', 50, 15, (1.0, 1.08))), ('and he did', V('S6B', 2.45, z=(1.05, 1.25), f=(42, 55))), ('He said', G('tquote', img=K('hojden_03'), pos='72% 30%', text='“He will *never be forgotten.”*', who='Rasmus Højlund', src='On Cristiano Ronaldo · October 2026', dur=1.6, t0=2.2, wt=.3, f=[60, 30], fs=108, ty=300))], gap=1.0)
B('T05', [(0, G('managers', items=[dict(name='Weghorst', when='2 goals', big=1, img=K('weg_11'), pos='50% 5%', t=.05), dict(name='Zirkzee', when='11 goals', big=1, img=K('zir_17'), pos='60% 10%', t=.35), dict(name='Šeško', when='14 goals', big=1, img=K('ses_16'), pos='50% 12%', t=.65), dict(name='Højlund', when='26 goals', big=1, img=K('hojden_07'), pos='52% 20%', t=.95)])),
          ('and one of', G('duo', items=[[K('hojden_02'), '', '', '50% 8%'], [K('ronnassr_14'), '', '', '50% 35%']]))], gap=1.5)
CH('End')
audio.append(dict(f='assets/vo/CTA2.mp3', at=round(t + .5, 3), kind='vo')); place(G('end2', img=K('ronnassr_08'), pos='50% 20%'), t, t + 15.0); t += 15.0

# ---- crowd beds: fan recordings keep their own sound (low); broadcast clips are muted and get the Old Trafford crowd instead; never under a real soundbite
_nat = [(e['at'], e['at'] + wavdur(e['f'])) for e in audio if e['kind'] == 'nat']; AMB = []
def amb(src, ss, at, d, gain=-6):
    f = f'assets/vo/amb_{src}_{ss}_{round(d, 2)}_{gain}.wav'
    if not os.path.exists(f) and not os.environ.get('CHECK'): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', SRC[src], '-vn', '-af', f'highpass=f=150,lowpass=f=7000,volume={gain}dB,afade=t=in:d=0.15,afade=t=out:st={max(0, d - .5):.2f}:d=0.5', '-ar', '48000', '-ac', '2', f], check=True)
    audio.append(dict(f=f, at=round(at, 3), kind='amb'))
_bed = [57.0, 62.0, 67.0, 96.0, 101.0, 106.0, 111.0, 30.0, 33.0, 42.0]; _n = 0
for s in shots:
    if s['type'] != 'video' or any(a < s['b'] and s['a'] < b for a, b in _nat): continue
    k = s['_k']; d = s['b'] - s['a']
    if k in OWNSOUND: amb(k, s['_ss'], s['a'], d, 0 if k == 'S6B' else -4)
    elif k in TV: amb('RNF', _bed[_n % 10], s['a'], d, -10); _n += 1
# ---- sound design
fx = lambda f, at: audio.append(dict(f=f'assets/sfx/{f}.wav', at=round(max(0, at), 3), kind='sfx'))
for s in shots:
    ty = s['type']
    if ty in ('number', 'word', 'duo', 'tquote', 'suspects', 'managers', 'seats', 'cta', 'versus'): fx('whoosh', s['a'] - .15)
    if ty in ('number', 'word'): fx('hit', s['a'] + .1)
    if ty == 'seats' and s.get('fill'):
        for x in s['fill']: fx('hit', s['a'] + x[2])
        fx('boom', s['a'] + s['total'])
    if ty == 'suspects':
        for x in s['items']:
            if isinstance(x.get('out'), float): fx('hit', s['a'] + x['out'])
            if x.get('on') is not None: fx('boom', s['a'] + x['on'])
    if ty == 'cta': fx('hit', s['a'] + s['click'])
    if ty == 'versus' and not s.get('zoom'): fx('hit', s['a'] + .1); fx('boom', s['a'] + s['qAt'])
TLD = dict(T0=0, END=round(t, 3), score=[round(SC0, 2), round(SC1, 2)], shots=shots)
imgs = re.findall(r'"((?:assets/pin|assets/photos)/[^"]+\.(?:jpg|png))"', json.dumps(shots)); miss = [i for i in set(imgs) if not os.path.exists(i)]
main = [s['b'] - s['a'] for s in shots[:-1]]
print('shots', len(shots), 'end', round(t, 1), 'avg', round(sum(main) / len(main), 2), 'video share', round(sum(s['b'] - s['a'] for s in shots if s['type'] == 'video') / t, 2), 'photo', round(sum(s['b'] - s['a'] for s in shots if s['type'] == 'photo') / t, 2)); print(CHS)
print('\n'.join(ERR)); print('repeats:', {i: imgs.count(i) for i in set(imgs) if imgs.count(i) > 1}, '\nmissing:', miss, '\nlong:', [(round(s['a'], 1), s['type'], round(s['b'] - s['a'], 1)) for s in shots[:-1] if s['b'] - s['a'] > 4.2])
if not os.environ.get('CHECK'):
    from concurrent.futures import ThreadPoolExecutor
    def ex(j):
        src, ss, n_s, vf, out = j
        if os.path.exists(out) and os.listdir(out): return
        os.makedirs(out, exist_ok=True); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-threads', '1', '-ss', str(ss), '-t', str(round(n_s, 2)), '-i', SRC[src], '-vf', vf, '-q:v', '3', f'{out}/%03d.jpg'], check=True)
    with ThreadPoolExecutor(4) as p: list(p.map(ex, JOBS))
    for s in shots:
        if s.get('seq'): s['n'] = len(os.listdir('assets/seq/' + s['seq']))
    json.dump(TLD, open('build/timeline.json', 'w')); open('timeline.js', 'w').write('window.TL = ' + json.dumps(TLD) + ';')
    json.dump(dict(END=round(t, 3), events=audio, chapters=CHS), open('build/audio.json', 'w'), indent=0); print('written')
