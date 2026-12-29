#!/usr/bin/env python3
"""Opening proof of 'Man United Tried to Get Rid of Rashford. Now They Need Him.'"""
import json, os, subprocess, hashlib, re, sys
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT); CHECK = bool(os.environ.get('CHECK'))
R = 'assets/real/'; SRC = {k: R + v + '.mp4' for k, v in dict(AMS='amo_sky', AMV='amo_vital', FOR='h_for', TRI='ras_trif', PL='gol_pl', VIL='vil', BAR='bar', ARS='ars', PAL='pal', KEA='keane_micah', NEV='nev_pod', RIO='rio_ras', POC='poch_table').items()}
CROP = dict(AMS='1500:844:180:120', AMV='1420:799:150:40', FOR='1300:731:480:206', TRI='1500:844:330:30', PL='1560:878:180:120', VIL='1600:900:160:0', BAR='1400:788:340:112', ARS='1300:731:480:206', PAL='1300:731:480:206', KEA='1920:1080:0:0', NEV='1600:900:60:60', RIO='1500:844:200:60', POC='1500:844:210:100')
TV = {'FOR', 'PL', 'VIL', 'BAR', 'ARS', 'PAL'}      # broadcast feed: muted, never more than 3 s per take
SHARP = {}
DUR = json.load(open('assets/vo/durations.json')); AL = json.load(open('build/align.json')); TXT = dict(l.strip().split('|', 1) for l in open(os.environ.get('LINES', 'lines.txt')) if '|' in l)
def wavdur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
def cut(name, src, segs, gap=.2, fi=.03, fo=.08, lvl=-19.5):
    """segs = [(start, end), ...] of the source, joined with a short pause, levelled to the narration"""
    out = f'assets/vo/{name}.wav'; tag = json.dumps([src, segs, gap, fi, fo, lvl, 1]); meta = out + '.json'
    if os.path.exists(out) and os.path.exists(meta) and open(meta).read() == tag: return out
    xs = []
    for a, b in segs:
        x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(round(b - a, 3)), '-i', SRC[src], '-vn', '-ac', '1', '-ar', '48000', '-af', 'highpass=f=80', '-f', 'f32le', '-']), np.float32).copy()
        n, m = int(fi * 48000), int(fo * 48000); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m); xs += [x, np.zeros(int(gap * 48000), np.float32)]
    x = np.concatenate(xs[:-1]); fr = np.sqrt(np.mean(x[:len(x) // 960 * 960].reshape(-1, 960) ** 2, 1)); act = fr[fr > fr.max() * .12]
    x = np.clip(np.tanh(x * (10 ** (lvl / 20) / np.sqrt(np.mean(act ** 2)))), -.95, .95)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', '48000', '-ac', '1', '-i', '-', '-ac', '2', out], input=x.astype(np.float32).tobytes(), check=True); open(meta, 'w').write(tag); return out
shots, audio, used, ERR, JOBS = [], [], set(), [], []; t = 0.0
SIZE = {k: subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', f], text=True).strip().strip(',') for k, f in SRC.items()}
OK = {}
for k, f in SRC.items():
    j = f'build/sc_{os.path.basename(f)[:-4]}.json'
    if os.path.exists(j): d = json.load(open(j)); c = [0] + d['cuts'] + [d['dur']]; OK[k] = [(a + .04, b - .04) for a, b in zip(c, c[1:]) if b - a > .3]
    else: OK[k] = [(0, wavdur(f))]
for k in ('AMS', 'AMV', 'TRI', 'KEA', 'NEV', 'RIO', 'POC'): OK[k] = [(0, wavdur(SRC[k]))]
CALLBACK = False
def take(src, ss, d, crop=None, flip=False, slow=1):
    if src in TV and d > 3.03: ERR.append(f'{t:7.2f} {src} {ss}: broadcast longer than 3 s ({d:.2f})')
    w = next((w for w in OK[src] if w[0] - .05 <= ss < w[1]), None)
    if not w: ERR.append(f'{t:7.2f} {src} {ss}: on a cut {[(round(a,1),round(b,1)) for a,b in OK[src] if abs(a - ss) < 8]}'); w = (ss, ss + d)
    if ss + d / slow > w[1] + .1: ERR.append(f'{t:7.2f} {src} {ss}+{d / slow:.2f} runs past the shot (ends {w[1]:.2f})')
    n_s = min(d / slow + .1, w[1] - ss) if slow == 1 else d / slow + .05; key = f'{src}_{ss}_{round(n_s, 2)}'
    for k in used:
        s2, a2, d2 = k.split('_'); a2, d2 = float(a2), float(d2)
        if not CALLBACK and s2 == src and ss < a2 + d2 - .2 and a2 < ss + n_s - .2: ERR.append(f'{t:7.2f} take repeated: {key} vs {k}')
    used.add(key); _c = (crop or CROP[src]).split(':'); vf = (f'scale=1920:1080:flags=lanczos,' if SIZE[src] != '1920,1080' else '') + f'crop={crop or CROP[src]},scale={1920 if int(_c[0]) / int(_c[1]) > 1.5 else 1400}:-2:flags=lanczos{SHARP.get(src, "")}{",hflip" if flip else ""}' + (f',setpts={slow}*PTS,minterpolate=fps=25:mi_mode=mci:mc_mode=aobmc' if slow != 1 else '') + ',fps=25'
    name = 'v_' + hashlib.md5((key + vf).encode()).hexdigest()[:9]; JOBS.append((src, ss, n_s, vf, f'assets/seq/{name}')); return name
def IT(spec, d):
    """resolve one picture spec for a shot of d seconds"""
    p = dict(spec)
    if 'vsrc' in p: p['_k'] = p['vsrc']; p['_ss'] = p['ss']; p['seq'] = take(p.pop('vsrc'), p.pop('ss'), d - p.get('at', 0), p.pop('crop', None), p.pop('flip', False), p.pop('slow', 1)); p['n'] = 1
    return p
def place(spec, a, b):
    s = dict(spec); d = b - a
    if s['type'] in ('v', 'qs'): s = IT(s, d)
    for k in ('L', 'R', 'L2', 'R2'):
        if k in s: s[k] = IT(s[k], d)
    shots.append(dict(a=round(a, 3), b=round(b, 3), **s))
def W(bid, snip):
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
def SB(wav, parts, subs=(), tail=.3, **k):
    """real voice: parts = [(start, spec)], spec['base'] = second of the source that plays at the start of the sound"""
    global t
    d = wavdur(wav); audio.append(dict(f=wav, at=round(t, 3), kind='nat')); span = d + tail
    for i, (s, sp) in enumerate(parts):
        e = parts[i + 1][0] if i + 1 < len(parts) else span; sp = dict(sp)
        if 'base' in sp: sp['ss'] = round(sp.pop('base') + s, 2)
        for k_ in ('L', 'R'):
            if k_ in sp and 'base' in sp[k_]: sp[k_] = dict(sp[k_]); sp[k_]['ss'] = round(sp[k_].pop('base') + s, 2)
        sp['subs'] = [[round(x - s, 2), round(y - s, 2), z] for x, y, z in subs if y - s > .02 and x - s < e - s]; place(sp, t + s, t + e)
    t += span
DIRS = ['assets/pin', '../vini-haaland/assets/pin', '../ronaldo-united/assets/pin', '../mu-unthinkable/assets/pin']
def P(img, x=.5, y=.3, z=(1.0, 1.06), **k):
    f = next((f'{d}/{img}.jpg' for d in DIRS if os.path.exists(f'{d}/{img}.jpg')), None); assert f, img
    w, h = Image.open(f).size; return dict(type='v', img=f, ar=round(w / h, 4), f=[x, y], z=list(z), **k)
def V(src, ss=0, z=(1.0, 1.05), f=(.5, .4), **k): return dict(type='v', vsrc=src, ss=ss, z=list(z), f=list(f), **k)
def Q(*lines, at=(.1, .35), size=104, **k): return dict(lines=[list(l) if isinstance(l, tuple) else [l] for l in lines], at=list(at), size=size, seed=k.pop('seed', 7), **k)
def SPL(L, R, **k): return dict(type='split', L=L, R=R, **k)
def lab(spec, a, b, at0=.15, **k): return dict(spec, lab=[a, b], at0=at0, **k)
CHS = {}
def CH(n): CHS[n] = round(t, 3)
E = lambda b, s: W(b, s)
sys.path.insert(0, ROOT); from cuts_voz import VOZ
CUT = {k: cut(k, s, g, gap=gp) for k, (s, g, gp) in VOZ.items()}
ND = json.load(open('build/news_all.json')); NS = dict(si=('Sports Illustrated', '13 August 2025'), night=('Sports Illustrated', '18 December 2026'), gor=('GOAL', '10 June 2026'), mole=('Sports Mole', '13 August 2025'), off=('The Irish News', '27 December 2026'), bay=('Soccer News', '27 December 2026'))
def N(k, hl=(), W_=1420, bg=None, **o):
    b = dict(bg or P('ras27_10', .5, .3)); b.pop('type', None); return dict(type='news', img=f'build/nw_{k}.jpg', pw=1100, ph=1300, box=ND[k]['box'], W=W_, hl=[[a, ND[k]['m'][m]] for a, m in hl], src=list(NS[k]), bg=b, **o)
KC = '800:450:560:210'                                       # Keane inside the wide shot of the studio
SCORE = []
CH('Opening')
Q1 = cut('AMO1', 'AMS', [(396.2, 397.72), (397.85, 399.48), (400.2, 400.86), (401.44, 403.28)], gap=.08)
SB(Q1, [(0, V('AMS', 396.2, z=(1.0, 1.04), f=(.52, .38))), (1.55, P('vital_10', .5, .22, (1.0, 1.06), chip=['Jorge Vital', 'goalkeeping coach, 63', .1])), (3.25, P('rasbench_11', .62, .3, (1.0, 1.06))), (4.7, V('AMS', 402.0, z=(1.12, 1.16), f=(.52, .34)))],
   [[0, 1.6, '“I will put *Vital*'], [1.6, 3.3, 'before I put a player'], [3.3, 6.3, 'that doesn’t give *the maximum every day.”*']], tail=.15)
B('OP1', [(0, P('amorim_11', .5, .2, (1.0, 1.06), chip=['Rúben Amorim', 'Manchester United manager', .1])), ('Vital is', P('vital_00', .45, .16, (1.0, 1.06), q=[Q('Goalkeeping coach', ('63 years old', 1), at=(.15, 1.45), size=104)])),
          ('And the player is', P('thumb_a', .5, .4, (1.0, 1.07))), ('at this club', V('PL', 33.9, f=(.5, .4), z=(1.0, 1.04))), ('with a hundred', V('PL', 366.0, f=(.5, .4), z=(1.0, 1.05), q=[Q('138 goals', ('for Man United', 1), at=(.1, .7), size=112)]))], gap=.12)
B('OPB', [(0, P('rasbench_10', .5, .22, (1.0, 1.06), big=dict(w='JANUARY 2025', at=.1, y=800, fs=150))), ("Rashford hasn't", P('rasbench_07', .5, .2, (1.0, 1.06))), ('and after a win', V('AMV', 1.3, crop='1700:956:0:100', z=(1.0, 1.0), f=(.5, .5), chip=['Fulham 0–1 Man United', '26 January 2025', .2]))], gap=.1)
SRC['AMQ'] = 'assets/real/amo_q.wav'; Q2 = cut('AMOQ', 'AMQ', [(.0, 5.25)], lvl=-19)
SB(Q2, [(0, V('AMV', 384.2, z=(1.0, 1.03), f=(.5, .36))), (2.75, V('AMS', 346.6, z=(1.12, 1.18), f=(.5, .34)))], [[0, 2.75, '“Is there *any way back* for Marcus Rashford?'], [2.75, 5.6, 'He hasn’t played for your team for *11 games.”*']], tail=.12)
Q3 = cut('AMO2', 'AMS', [(352.45, 354.95), (358.2, 359.9), (372.0, 375.05)], gap=.12)
SB(Q3, [(0, V('AMS', 352.45, z=(1.0, 1.02), f=(.53, .36))), (2.62, V('AMS', 358.2, z=(1.06, 1.1), f=(.52, .36))), (4.44, V('AMS', 372.0, z=(1.16, 1.22), f=(.5, .34)))], [[0, 2.62, '“It’s always the same reason.'], [2.62, 4.44, 'The reason is *the training.*'], [4.44, 7.9, 'If things don’t change, *I will not change.”*']], tail=.1)
Q4 = cut('AMO3', 'AMV', [(448.25, 449.1)]); SB(Q4, [(0, V('AMV', 448.6, z=(1.0, 1.0), crop='1900:1069:10:5'))], [[0, 1.0, '“Thank you.”']], tail=2.1)
B('OP2', [(0, P('rasbench_09', .5, .3, (1.0, 1.08), big=dict(w='A WEEK LATER', at=.05, y=800, fs=150))), ('He goes to', V('VIL', 60.35, f=(.5, .3), z=(1.0, 1.04), q=[Q('Aston Villa', at=(.1, .7), size=112)])), ('then to Barcelona', V('BAR', 512.15, f=(.5, .02), z=(1.0, 1.04), q=[Q('Barcelona', at=(.1, .7), size=112)])), ('and neither', P('rasbench_13', .5, .2, (1.0, 1.06))), ('Now, this is', V('FOR', 291.35, crop='1400:788:260:206', f=(.6, .35), z=(1.0, 1.08)))], gap=.5)
B('OP3', [(0, V('FOR', 350.7, crop='1300:731:380:206', f=(.55, .3), z=(1.0, 1.06), q=[Q('First United goal', ('in 756 days', 1), at=(.2, .9), size=112)])), (2.7, V('FOR', 357.2, f=(.55, .35))), ('in the win', V('FOR', 337.6, crop='1500:844:330:206', f=(.6, .45), z=(1.0, 1.04))), (6.2, V('FOR', 303.35, crop='1300:731:560:206', f=(.5, .4))), ('Amorim has been', P('amorim_16', .5, .2, (1.0, 1.06), bw=1, big=dict(w='SACKED', at=.45, y=880, fs=190))),
          ('Bayern Munich are', P('ras27_06', .5, .16, (1.0, 1.06))), (13.72, V('FOR', 324.5, f=(.5, .4)))], gap=.3)

B('OP4', [(0, P('thumb_e', .5, .4, (1.0, 1.06))), ('the manager or', lambda s: SPL(lab(P('amorim_14', .5, .3), 'The manager?', '', .1), lab(P('ras27_05', .55, .2), 'The player?', '', E('OP4', 'the player?') - s), d=[-60, -60])), ('Rashford gave', V('TRI', 2054.4, z=(1.0, 1.05), f=(.5, .34), chip=['The Rest Is Football', 'August 2025', .3])), ('on camera', V('TRI', 2039.0, crop='1500:844:60:108', z=(1.0, 1.05), f=(.5, .34))), ('The headlines', N('si', [(.7, 0)], W_=1560, bg=P('ras27_10', .5, .3), z=(1.0, 1.08)))], gap=.7)

# ================================================================ ONE-NIL TO AMORIM
CH('One point for Amorim')
B('A1', [(0, P('rasbench_04', .45, .2, (1.0, 1.08))), ('On the thirteenth', V('PAL', 228.7, crop='1180:664:520:96', f=(.5, .1), chip=['Crystal Palace 2–1 Man United', '13 December 2026', .1])), ('United lose', V('PAL', 292.0, f=(.5, .3))), ('and hours later', N('night', [(1.6, 1)], W_=1500, bg=P('rasang_14', .5, .3), z=(1.0, 1.05))), ('at half past', P('rasang_14', .62, .52, (1.0, 1.08), big=dict(w='3:30 AM', at=.1, y=800, fs=190))), ('Pochettino says', P('poc26_17', .5, .16, (1.0, 1.07), q=[Q(('No rules broken', 1), at=(.5, .5), size=112)])),
          ('The next Sunday', V('ARS', 80.7, f=(.35, .4), chip=['Arsenal 3–2 Man United', '20 December 2026', .1])), ('he gets a big', V('ARS', 82.75, crop='1100:619:320:240', f=(.4, .4))), ('and hits it', V('ARS', 86.4, f=(.5, .3))), ('United lose three', V('ARS', 565.6, f=(.5, .35))), ('and they spend', P('poc26_11', .5, .36, (1.0, 1.06), big=dict(w='20TH', at=.35, y=800, fs=210)))], gap=.45)
B('A2', [(0, V('KEA', 129.1, crop='1700:956:110:30', f=(.5, .3), chip=['Micah Richards', 'Sky Sports, 20 December 2026', .1])), (2.75, P('rasbench_17', .3, .3, (1.0, 1.06))), ('so he isn', P('ras27_07', .5, .2, (1.0, 1.06))), ('Roy Keane', V('KEA', 119.4, crop='1500:844:210:30', f=(.5, .3), chip=['Roy Keane', 'Man United captain, 1997–2005', .05]))], gap=.1)
SB(CUT['KEA2'], [(0, V('KEA', 234.3, crop=KC, z=(1.0, 1.02), f=(.5, .3))), (.94, V('KEA', 236.95, crop='700:394:610:235', z=(1.0, 1.06), f=(.5, .3)))], [[0, .94, '“How do you *get sharp?*'], [.94, 2.2, 'Late nights? *Nightclubs?*'], [2.2, 3.9, 'Does that *get you sharp?”*']], tail=.35)
B('A3', [(0, V('KEA', 196.15, crop='1500:844:210:30', f=(.5, .3))), ('that really', P('rasang_12', .5, .16, (1.0, 1.05)))], gap=.15)
SB(CUT['KEA1'], [(0, V('KEA', 134.95, crop=KC, z=(1.0, 1.02), f=(.5, .3))), (1.25, P('rasbar_16', .5, .2, (1.0, 1.08)))], [[0, 1.25, '“Why is he *always injured?*'], [1.25, 3.7, 'Why didn’t *Barcelona* sign him, when they had *a good look at him?”*']], tail=.45)
B('A4', [(0, V('BAR', 407.1, f=(.4, .4), chip=['Barcelona, 2025/26', '49 games', .1])), ('Fourteen goals', V('BAR', 85.6, f=(.5, .3), q=[Q('14 goals', at=(.1, .5), size=120)])), ('fourteen assists', V('BAR', 160.4, f=(.5, .3), q=[Q('14 assists', at=(.1, .5), size=120)])), ('and a league', P('rasbar_05', .5, .2, (1.0, 1.06))), ('For thirty', P('rasbar_10', .5, .16, (1.0, 1.06), big=dict(w='€30M', at=.15, y=760, fs=240))), ('Barcelona can keep', P('rasbar_00', .5, .1, (1.0, 1.07))), ('The deadline', N('gor', [(1.0, 0)], W_=1180, bg=P('rasbar_16', .5, .2), z=(1.0, 1.08))), ('and they let', P('rasbar_03', .5, .14, (1.0, 1.06)))], gap=.5)
B('A5', [(0, P('rasbar_09', .5, .06, (1.0, 1.08))), ('He plays eight', lambda s: P('ras27_16', .5, .08, (1.0, 1.08), q=[Q('8 games', ('0 goals', 1), ('0 assists', 1), at=(.1, E('A5', 'with no goals') - s, E('A5', 'with no goals') - s + .9), size=108)])), ('and then his hip', P('rasbar_02', .5, .1, (1.0, 1.05))), ('and he', P('rasang_11', .5, .2, (1.0, 1.06), q=[Q(('2 months out', 1), at=(.3, .3), size=108)])), ("That's one", SPL(lab(P('amorim_01', .5, .3), 'Amorim', '1', .1, fs=130), lab(P('rasang_10', .5, .3), 'Rashford', '0', .4, fs=130), d=[60, -60, 0, 1.0]))], gap=.75)
S10 = t

# ================================================================ ONE-ALL
CH('One point for Rashford')
B('B1', [(0, V('TRI', 1030.2, crop='1700:956:200:60', z=(1.0, 1.04), f=(.5, .4))), ("It's August", P('rasbar_08', .5, .14, (1.0, 1.06), big=dict(w='AUGUST 2025', at=.1, y=800, fs=150))), ('Rashford has just', V('TRI', 2057.3, z=(1.0, 1.05), f=(.5, .34))), ('and he', V('TRI', 2083.2, crop='1700:956:200:60', z=(1.0, 1.05), f=(.5, .35), chip=['Gary Lineker and Micah Richards', 'The Rest Is Football', .1])), ('who has one', V('TRI', 999.2, crop='1700:956:200:60', z=(1.0, 1.03), f=(.5, .3)))], gap=.15)
SB(CUT['RIC1'], [(0, V('TRI', 987.35, crop='1700:956:200:60', z=(1.0, 1.0), f=(.5, .3))), (1.7, V('TRI', 989.05, crop='1500:844:60:108', z=(1.0, 1.0), f=(.5, .3))), (3.5, V('TRI', 990.95, crop='1700:956:200:60', z=(1.0, 1.0), f=(.5, .3)))], [[.1, 2.9, '“One criticism from me in your game'], [2.9, 6.2, 'is I feel like you can be *more selfish.”*']], tail=.25)
SB(CUT['RAS4'], [(0, V('TRI', base=1010.9, crop='1700:956:200:30', z=(1.0, 1.02), f=(.5, .34))), (6.45, V('TRI', base=1010.9, z=(1.04, 1.1), f=(.5, .34)))], [[0, 2.4, '“This is why I probably can’t'], [2.4, 5.6, '*consistently be a number nine,*'], [5.6, 9.4, 'because it’s *not natural for me* to do that.'], [9.4, 12.2, 'If I am doing that, I feel like *I’m forcing it.”*']], tail=.4)
B('B2', [(0, P('ras27_03', .5, .2, (1.0, 1.08), big=dict(w='NUMBER 9', at=1.6, y=800, fs=170))), ('And when', V('TRI', 2076.2, z=(1.0, 1.05), f=(.5, .34))), ('he goes a lot', V('TRI', 2112.3, crop='1500:844:60:108', z=(1.0, 1.04), f=(.5, .34)))], gap=.1)
SB(CUT['RAS1'], [(0, V('TRI', base=2066.4, crop='1700:956:200:60', z=(1.0, 1.0), f=(.5, .34))), (3.42, V('TRI', base=2066.4, crop='1500:844:60:108', z=(1.0, 1.05), f=(.5, .34)))], [[0, 1.85, '“It’s *reactionary.*'], [1.85, 4.3, 'If your direction’s *always changing,*'], [4.3, 7.6, 'you can’t expect to be able to *win the league.”*']], tail=.35)
SB(CUT['RAS2'], [(0, V('TRI', base=2098.7, crop='1700:956:200:60', z=(1.0, 1.0), f=(.5, .34))), (3.45, V('TRI', base=2098.7, z=(1.0, 1.03), f=(.5, .34))), (6.45, V('TRI', base=2098.7, z=(1.1, 1.16), f=(.5, .34)))], [[0, 3.4, '“People say we’ve been in *a transition* for years.'], [3.4, 6.45, 'To be in a transition, you have to *start* a transition.'], [6.45, 10.3, 'The actual transition’s *not started yet.”*']], tail=.45)
B('B3', [(0, P('amoang_11', .5, .3, (1.0, 1.08))), ('In January', P('amorim_17', .5, .16, (1.0, 1.05))), ('Amorim is sacked', P('amoang_05', .72, .3, (1.0, 1.06), bw=1, big=dict(w='SACKED', at=.2, y=800, fs=200))), ('Michael Carrick', P('car26_12', .5, .2, (1.0, 1.06), chip=['Michael Carrick', 'Man United manager, January 2026', .1])), ('finishes third', P('car26_01', .5, .22, (1.0, 1.06), q=[Q(('3rd', 1), at=(.1, .1), size=190)])), ('In November', P('car26_15', .5, .24, (1.0, 1.06), q=[Q(('18th', 1), at=(1.0, 1.0), size=190)])), ("he's sacked", P('car26_07', .5, .3, (1.0, 1.05), bw=1, big=dict(w='SACKED', at=.15, y=800, fs=200))),
          ('In comes', dict(type='panes', items=[dict(P('amorim_10', .5, .3), a='Manager 1', b=['Amorim'], at=.05, dl=.1, fa=58, fb=92), dict(P('car26_10', .5, .2), a='Manager 2', b=['Carrick'], at=.45, dl=.1, fa=58, fb=92), dict(P('poc26_12', .5, .12), a='Manager 3', b=['Pochettino'], at=.95, dl=.1, fa=58, fb=92)]))], gap=.35)
SB(CUT['RAS3'], [(0, V('TRI', 2143.45, crop='1500:844:60:108', z=(1.0, 1.05), f=(.5, .34))), (4.95, V('TRI', 2148.4, crop='1500:844:60:108', z=(1.08, 1.12), f=(.5, .34))), (7.4, V('TRI', 2151.08, crop='1500:844:60:108', z=(1.14, 1.2), f=(.5, .34)))], [[0, 3.0, '“We’ve had that many *different managers*'], [3.0, 7.4, 'and *different ideas* and *strategies* in order to win.'], [7.4, 10.8, 'You end up in *no man’s land.”*']], tail=.5)
B('B4', [(0, P('rasfor_09', .5, .3, (1.0, 1.08))), ('He ends up', P('amoang_02', .5, .25, (1.0, 1.06))), ("So it's one", SPL(lab(P('amorim_09', .5, .3), 'Amorim', '1', .05, fs=130), lab(P('rasang_17', .5, .25), 'Rashford', '1', .15, fs=130), d=[-60, 60, 0, 1.0]))], gap=.75)
S11 = t

# ================================================================ SUNDAY
CH('Last Sunday')
B('C1', [(0, V('KEA', 80.2, crop='1500:844:210:30', f=(.5, .3))), ('Keane had said', V('KEA', 186.05, crop='1500:844:210:30', f=(.5, .3), z=(1.04, 1.08)))], gap=.1)
SB(CUT['KEA3'], [(0, V('KEA', base=87.3, crop='1700:956:110:30', z=(1.0, 1.0), f=(.5, .34))), (3.6, V('KEA', base=87.3, crop='1700:956:110:30', z=(1.06, 1.12), f=(.5, .3)))], [[0, 1.95, '“I don’t need one chance,'], [1.95, 3.6, 'I don’t need *four or five chances.*'], [3.6, 6.0, '*Just give me one.* I’ll slot it in for you.”']], tail=.35)
B('C2', [(0, V('FOR', 12.2, chip=['Man United v Nottingham Forest', '27 December 2026', .1])), ('The fans hold', P('prot_05', .5, .3, (1.0, 1.06))), (3.9, V('FOR', 523.3, f=(.6, .4))), ('At half-time', P('rat26_09', .5, .5, (1.0, 1.06), q=[Q('Half-time', ('0–0', 1), at=(.1, .5), size=112)])), ('Early in', V('FOR', 181.6, crop='1300:731:300:206', f=(.5, .4))), ('Youri', V('FOR', 188.95, crop='1500:844:200:206', f=(.5, .3), z=(1.0, 1.04))), ('Four minutes', V('FOR', 278.6, crop='1300:731:60:240', f=(.5, .3))), ('Bruno Fernandes', V('FOR', 287.5, crop='1493:840:200:240', f=(.5, .4))), ('Rashford gets', V('FOR', 328.5, crop='1200:675:640:206', f=(.6, .4), z=(1.0, 1.0))), ('takes one', V('FOR', 330.72, crop='1200:675:500:206', f=(.5, .4), z=(1.0, 1.0))), ('and hits it', V('FOR', 333.25, crop='1500:844:210:206', z=(1.0, 1.0)))], gap=.55)
# the goal: nobody talks, only the crowd
G0 = t; audio.append(dict(f='assets/vo/crowd.wav', at=round(t - .75, 3), kind='crowd'))
for s_, d_ in [(V('FOR', round(333.25 + shots[-1]['b'] - shots[-1]['a'], 2), crop='1500:844:210:206', z=(1.0, 1.0)), 1.5), (V('FOR', 295.55, crop='1400:788:420:206', f=(.5, .4)), 1.6), (V('FOR', 343.9, f=(.4, .3), z=(1.0, 1.04)), 2.6), (V('FOR', 320.95, f=(.5, .3), z=(1.0, 1.05)), 2.3)]: place(s_, t, t + d_); t += d_
SB(CUT['NEV1'], [(0, V('NEV', base=541.4, z=(1.0, 1.03), f=(.55, .4), chip=['Gary Neville', 'Man United captain, 2005–2010', .1])), (2.75, V('FOR', 339.1, crop='1400:788:420:206', f=(.5, .5), z=(1.0, 1.04))), (5.1, V('NEV', base=541.4, z=(1.1, 1.14), f=(.6, .36)))], [[.3, 2.75, '“The speed that he’s had to hit that at,'], [2.75, 5.1, 'the dip, the ferocity, *the technique…*'], [5.1, 7.7, '*Not many players* can do that.”']], tail=.35)
B('C3', [(0, V('PAL', 440.35, f=(.5, .4), q=[Q('2 assists', ('1 goal', 1), at=(.5, 1.2), size=112)])), (2.1, V('ARS', 368.7, crop='1300:731:300:206', f=(.5, .4), q=[Q('3 games', at=(.6, .6), size=112)])), ('When he goes', V('FOR', 570.8, f=(.45, .35), z=(1.0, 1.04))), (6.05, V('FOR', 308.75, crop='1500:844:210:206', f=(.5, .6))), ('This is the player', V('AMV', 400.0, z=(1.0, 1.05), f=(.5, .36))), (9.3, P('thumb_a', .5, .4, (1.04, 1.12)))], gap=.5)
S12 = t
B('CTA1', [(0, lambda s: dict(type='cta', L=P('ras27_12', .5, .1), R=P('ras27_08', .5, .2), t=['Rashford goals', 'So far: 1', 'The count', 'until the window shuts'], at=W('CTA1', 'Subscribe') - .25, click=W('CTA1', 'Subscribe') + .7, d=[-200, 0]))], gap=.5)

# ================================================================ STAY OR GO
CH('Stay or go')
B('D1', [(0, P('rasang_16', .5, .3, (1.0, 1.06))), ('Harry Kane', P('kan26_12', .28, .2, (1.0, 1.06), chip=['Harry Kane', 'Bayern Munich, out until March', .1])), ('and Bayern need', N('bay', [(.5, 1)], W_=1500, bg=P('kan26_06', .5, .3), z=(1.0, 1.06))), ("They'd like", P('kan26_10', .75, .55, (1.0, 1.05), q=[Q(('A loan', 1), at=(.1, .1), size=130)])), ('United would only', P('rat26_05', .5, .2, (1.0, 1.06), chip=['Sir Jim Ratcliffe', 'Man United co-owner', .1])), ('or lend him', P('ras27_01', .5, .4, (1.0, 1.08), q=[Q(('Sell, or', 0), ('must-buy loan', 1), at=(.1, .5), size=108)])), ('And two United', SPL(lab(V('NEV', 536.2, crop='1000:1080:330:0', ar=.926, f=(.5, .3)), 'Neville', '', .2), lab(V('RIO', 505.3, crop='1000:1080:440:0', ar=.926, f=(.5, .3)), 'Rio', '', .6), d=[-60, -60]))], gap=.3)
SB(CUT['NEV2'], [(0, V('NEV', base=668.55, z=(1.0, 1.05), f=(.6, .36), chip=['Gary Neville', 'Sky Sports', .1]))], [[.2, 2.6, '“It feels like it’s *a marriage of convenience,*'], [2.6, 5.0, 'and that both are *stuck with each other.”*']], tail=.35)
SB(CUT['RIO1'], [(0, V('RIO', base=509.9, z=(1.0, 1.03), f=(.5, .34), chip=['Rio Ferdinand', 'Rio Ferdinand Presents', .1])), (4.0, V('RIO', base=509.9, z=(1.12, 1.16), f=(.5, .34)))], [[0, 2.0, '“Right now, after *the last three games,*'], [2.0, 4.0, 'there’s *no way* Man United can afford'], [4.0, 5.6, 'to let him go *anywhere.*'], [5.6, 7.2, '*They’d be stupid.”*']], tail=.4)
B('D2', [(0, P('rasbar_12', .5, .26, (1.0, 1.08))), ('Benjamin', P('ses26_15', .5, .14, (1.0, 1.06), chip=['Benjamin Šeško', 'out since the autumn', .1])), ('and United are', P('poc26_14', .5, .2, (1.0, 1.06), q=[Q('17th', ('1 point above the drop', 1), at=(.15, .6), size=112)])), ('So what does', V('PAL', 548.6, f=(.5, .3), z=(1.0, 1.05)))], gap=.2)
SB(CUT['POC1'], [(0, V('POC', base=220.0, z=(1.0, 1.04), f=(.5, .36), chip=['Mauricio Pochettino', '27 December 2026', .1])), (3.7, V('POC', base=220.0, z=(1.12, 1.18), f=(.5, .36)))], [[0, 3.7, '“That question, *today,* is not on the table,'], [3.7, 7.4, 'because Marcus is *an important player* for us.”']], tail=.3)
B('D3', [(0, P('poc26_05', .5, .26, (1.0, 1.05), big=dict(w='TODAY', at=.9, y=760, fs=240)))], gap=.8)

# ================================================================ VERDICT
CH('Who ruined United?')

B('E1', [(0, SPL(P('ryellp', .5, .3), P('amoang_06', .55, .3), d=[-60, 0, 0, 1.6], date=['Who ruined United?', '', .1, 70, 52])), ('Amorim was right', P('amoang_15', .5, .25, (1.0, 1.06), q=[Q('Amorim', ('right about the training', 1), at=(.1, .7), size=96)])), ('and that nightclub', P('ras27_11', .5, .16, (1.0, 1.07))), ('And Rashford was', P('ras27_15', .5, .08, (1.0, 1.05), q=[Q('Rashford', ('right about the club', 1), at=(.1, .5), size=96)]))], gap=.35)
SB(CUT['RAS5'], [(0, V('TRI', 2125.75, crop='1500:844:60:108', z=(1.0, 1.05), f=(.5, .34)))], [[0, 1.8, '“To start a transition,'], [1.8, 6.0, 'you have to *make a plan* and *stick to it.”*']], tail=.4)
B('E2', [(0, SPL(P('amorim_07', .5, .3), P('rasang_06', .5, .16), d=[60, -60, .2, 1.6])), ('They kept', P('amorim_06', .45, .3, (1.0, 1.06))), (3.6, P('rasbar_15', .5, .12, (1.0, 1.05))), ('Eleven months', P('amoang_00', .5, .4, (1.0, 1.06), bw=1, big=dict(w='SACKED', at=1.4, y=800, fs=200))), ('So for me', P('amoang_14', .3, .3, (1.0, 1.04))), ('The people above', P('rat26_15', .5, .2, (1.0, 1.05))), ('by giving', P('rat26_10', .5, .22, (1.0, 1.05))), ('and then on', P('prot_15', .5, .35, (1.0, 1.05))), ('And now that', V('FOR', 354.95, f=(.5, .3))), (17.0, P('rasbench_12', .5, .3, (1.0, 1.06)))], gap=1.0)
audio.append(dict(f='assets/vo/CTA2.mp3', at=round(t + .4, 3), kind='vo')); CH('End screen')
place(dict(type='end', L=P('rasang_02', .5, .2), R=P('ronend', .5, .25), hs=84, hy=400, head=[['Sell him'], ['to Bayern?', 1], ['Or keep him?']], next=W('CTA2', 'And if this') + .5, sub=W('CTA2', 'and subscribe') + .4), t, t + 15.0); t += 15.0
PN = next(s for s in shots if s['type'] == 'panes'); SCORE += [[round(S10, 3), PN['a'], 1, 0, 0, 0], [PN['b'], round(S11 - 1.7, 3), 1, 0, 1, 0], [round(S11, 3), round(S12, 3), 1, 1, 0, 1]]
# ---- crowd beds under the muted broadcast shots, never under a real voice
NAT = [(e['at'], e['at'] + wavdur(e['f'])) for e in audio if e['kind'] == 'nat']; BED = 'assets/vo/bed_bernabeu.wav'
if not os.path.exists(BED): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '../ronaldo-united/assets/real/ron_newcastle_fan.mp4', '-ss', '57', '-t', '60', '-vn', '-af', 'highpass=f=150,lowpass=f=7000', '-ar', '48000', '-ac', '2', BED], check=True)
n = 0
for s in shots:
    if s['type'] == 'v' and s.get('_k') in TV and not any(a < s['b'] and s['a'] < b for a, b in NAT):
        d = round(s['b'] - s['a'], 2); f = f'assets/vo/amb_{n % 9}_{d}.wav'
        if not os.path.exists(f) and not CHECK: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(6 * (n % 9)), '-t', str(d), '-i', BED, '-af', f'volume=-9dB,afade=t=in:d=0.15,afade=t=out:st={max(0, d - .4):.2f}:d=0.4', f], check=True)
        audio.append(dict(f=f, at=s['a'], kind='amb')); n += 1
fx = lambda f, at: audio.append(dict(f=f'../ronaldo-united/assets/sfx/{f}.wav', at=round(max(0, at), 3), kind='sfx'))
for s in shots:
    if s['type'] in ('split', 'pitch', 'panes', 'record', 'cta', 'end') or s['type'] == 'news' and not s.get('still'): fx('whoosh', s['a'] - .15)
    if s.get('big'): fx('hit', s['a'] + s['big'].get('at', .08) + .08)
    if s.get('date') and s['type'] == 'v': fx('hit', s['a'] + .15)
    if s['type'] == 'panes': [fx('hit', s['a'] + o['at'] + o.get('dl', .5)) for o in s['items']]
    if s['type'] == 'record': fx('hit', s['a'] + s['n1']); fx('boom', s['a'] + s['n2'])
    if s['type'] == 'wall': [fx('hit', s['a'] + o['at'] + .05) for o in s['items']]
    if s['type'] == 'price': fx('whoosh', s['a'] + s['a2']); fx('boom', s['a'] + s['a2'] + 1.1)
    if s['type'] == 'qs': [fx('hit', s['a'] + q[2]) for q in s['qs'] if q[2] is not None]
    if s['type'] == 'cta': fx('hit', s['a'] + s['click'])
audio.sort(key=lambda e: e['at'])
TLD = dict(END=round(t, 3), shots=shots, score=globals().get('SCORE', [])); imgs = re.findall(r'"((?:[^"]*assets/pin|build)/[^"]+\.jpg)"', json.dumps(shots)); miss = [i for i in set(imgs) if not os.path.exists(i)]
L_ = [s['b'] - s['a'] for s in shots[:-1]]; print('shots', len(shots), 'end', round(t, 1), 'avg', round(sum(L_) / len(L_), 2)); print(CHS)
print('\n'.join(ERR)); print('repeats:', {i: imgs.count(i) for i in set(imgs) if imgs.count(i) > 1}, '\nmissing:', miss, '\nlong:', [(round(s['a'], 1), s['type'], round(s['b'] - s['a'], 1)) for s in shots[:-1] if s['b'] - s['a'] > 4.3])
if not CHECK:
    from concurrent.futures import ThreadPoolExecutor
    def ex(j):
        src, ss, n_s, vf, out = j
        if os.path.exists(out) and os.listdir(out): return
        os.makedirs(out, exist_ok=True); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-threads', '1', '-ss', str(ss), '-t', str(round(n_s, 2)), '-i', SRC[src], '-vf', vf, '-q:v', '3', f'{out}/%03d.jpg'], check=True)
    with ThreadPoolExecutor(4) as p: list(p.map(ex, JOBS))
    for s in shots:
        for o in [s] + [s[k] for k in ('L', 'R', 'L2', 'R2') if k in s]:
            if o.get('seq'): o['n'] = len(os.listdir('assets/seq/' + o['seq']))
    json.dump(TLD, open('build/timeline.json', 'w')); open('timeline.js', 'w').write('window.TL = ' + json.dumps(TLD) + ';'); json.dump(dict(END=round(t, 3), events=audio, chapters=CHS), open('build/audio.json', 'w'), indent=0); print('written')
