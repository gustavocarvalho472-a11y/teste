#!/usr/bin/env python3
"""'Real Madrid Think They're Losing Haaland to Barcelona' -> timeline.js + build/audio.json   (CHECK=1: plan only)"""
import json, os, subprocess, hashlib, re, sys
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT); CHECK = bool(os.environ.get('CHECK'))
R = 'assets/real/'; SRC = {k: R + v + '.mp4' for k, v in dict(FLO='flo_26', MC='h_mcrm', NEW='h_new', HUL='h_hull', HBC='h_bcn', OSA='h_osa', DEP='h_dep', ARS='h_ars', MBP='mbap_goals', RAP='rap_goals', LAP='laporta', HUG='hug_as', HTR='haa_train', CF='contract_film',
    ALE='espn_ale', KIR='espn_barca', MOU='mou_1912', MAR='mar_bar', JAN='espn_haa', FLK='flick_astv', SKY='sky_haa', ABT='abt', ROM='vini_roma', TAR='tr_ars', TPR='tr_pre', V32='v2_vini2032', PRE='pres18', EYE='d_eyes', SIG='d_sign').items()}
CROP = dict(FLO='1404:790:260:66', MC='1480:832:300:0', NEW='1400:788:480:60', HUL='1400:788:500:200', HBC='1440:810:300:90', OSA='1172:660:300:140', DEP='1376:774:300:150', ARS='1440:810:296:130', MBP='1500:844:180:0', RAP='1500:844:300:40', LAP='1640:922:60:20', HUG='1100:619:250:0', HTR='1740:979:90:50', CF='1880:1057:20:12',
    ALE='1500:844:400:0', KIR='1320:742:260:0', MOU='1240:698:240:100', MAR='1380:776:140:60', JAN='1880:1057:20:12', FLK='1152:648:424:40', SKY='1400:788:440:0', ABT='1640:922:234:0', ROM='1000:1080:400:0', TAR='1900:1069:10:5', TPR='1640:922:60:140', V32='1420:799:247:140', PRE='1240:698:440:120', EYE='1400:788:500:20', SIG='1480:832:120:90')
TV = {'MC', 'NEW', 'HUL', 'HBC', 'OSA', 'DEP', 'ARS', 'MBP', 'RAP', 'LAP', 'EYE', 'V32'}      # broadcast feed: muted, never more than 3 s per take
SHARP = dict(ABT=',unsharp=5:5:0.6', HTR=',unsharp=5:5:0.4', PRE=',unsharp=5:5:0.4', HUG=',unsharp=5:5:0.4')
DUR = json.load(open('assets/vo/durations.json')); AL = json.load(open('build/align.json')); TXT = dict(l.strip().split('|', 1) for l in open('lines.txt') if '|' in l)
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
for k in ('ALE', 'KIR', 'MOU', 'MAR', 'JAN', 'FLK', 'SKY', 'ABT', 'ROM', 'TAR', 'HTR', 'HUG', 'PRE', 'MC', 'NEW', 'HUL', 'HBC'): OK[k] = [(0, wavdur(SRC[k]))]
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
DIRS = ['assets/pin', '../vini-same-day/assets/pin', '../haaland-appeal/assets/pin']
def P(img, x=.5, y=.3, z=(1.0, 1.06), **k):
    f = next((f'{d}/{img}.jpg' for d in DIRS if os.path.exists(f'{d}/{img}.jpg')), None); assert f, img
    w, h = Image.open(f).size; return dict(type='v', img=f, ar=round(w / h, 4), f=[x, y], z=list(z), **k)
NW = dict(yahoo=[48, 197, 1004, 92], yard=[30, 579, 625, 140], barca=[20, 174, 830, 128], obj=[40, 482, 1020, 100], obj2=[40, 585, 690, 130], obj3=[40, 559, 690, 182], obj4=[40, 598, 690, 104], defcen=[55, 603, 990, 90], goal=[82, 578, 604, 144], goal2=[82, 578, 604, 144], xmas=[48, 197, 1004, 92], espn=[20, 14, 868, 264])
NS = dict(yahoo=('Yahoo Sports', '27 December 2026'), yard=('Yardbarker, via GOAL', '26 December 2026'), barca=('Barca Universal', '27 December 2026'), obj=('The Objective, Spain', '14 December 2026'), defcen=('Defensa Central, Spain', '20 December 2026'), goal=('GOAL', '24 July 2026'), xmas=('Yahoo Sports', '21 December 2026'), espn=('ESPN', '28 December 2026'))
MK = dict(fearY=[[271, 197, 74, 45]], rmfear=[[48, 197, 297, 45]], suited=[[759, 197, 280, 45], [48, 243, 180, 45]], fearK=[[386, 579, 66, 46]], blow=[[30, 579, 422, 46]], ground=[[469, 579, 161, 46], [30, 626, 315, 46]], likely=[[64, 240, 596, 56]], believe=[[20, 180, 423, 56]], objsell=[[480, 480, 543, 52], [40, 530, 175, 52]], defc=[[194, 647, 284, 46]], xm=[[764, 197, 251, 45], [48, 243, 333, 45]],
    erl=[[462, 655, 147, 25], [82, 691, 92, 25]], espnb=[[611, 109, 205, 26], [364, 137, 394, 26]], head=[[203, 612, 472, 24], [40, 638, 78, 24]], value=[[414, 638, 316, 24], [40, 664, 116, 24]], two=[[231, 599, 220, 24]])
def pg(k): return dict(img=f'build/nw_{k}.jpg', pw=900 if k == 'espn' else 1100, ph=290 if k == 'espn' else 1300, box=NW[k])
def N(k, hl=(), W_=1420, bg=None, src=None, cap=None, box=None, **o):
    b = dict(bg or P('flowor_15', .5, .3)); [b.pop(x, None) for x in ('type',)]
    s = dict(type='news', **pg(k), W=W_, hl=[[a, MK[m]] for a, m in hl], src=list(src or NS[k.rstrip('234')]), bg=b, **o)
    if box: s['box'] = box
    if cap: s['cap'] = cap
    return s
def WI(k, x, y, W_, rot, at, src, hl=()): return dict(pg(k), x=x, y=y, W=W_, rot=rot, at=at, src=src, hl=[[a, MK[m]] for a, m in hl])
def V(src, ss=0, z=(1.0, 1.05), f=(.5, .4), **k): return dict(type='v', vsrc=src, ss=ss, z=list(z), f=list(f), **k)
def Q(*lines, at=(.1, .35), size=104, **k): return dict(lines=[list(l) if isinstance(l, tuple) else [l] for l in lines], at=list(at), size=size, seed=k.pop('seed', 7), **k)
def SPL(L, R, **k): return dict(type='split', L=L, R=R, **k)
def lab(spec, a, b, at0=.15, **k): return dict(spec, lab=[a, b], at0=at0, **k)
CHS = {}
def CH(n): CHS[n] = round(t, 3)
E = lambda b, s: W(b, s)
FPOR = '900:790:660:66'                                                          # Florentino, upright crop for half a screen

# ================================================================ OPENING : the thumbnail in his own voice, then the papers
CH('Real Madrid\u2019s fear')
F1 = cut('FLO', 'FLO', [(243.25, 249.15)])
SB(F1, [(0, SPL(V('FLO', 112.0, crop=FPOR, ar=round(900 / 790, 4), f=(.52, .32), z=(1.0, 1.05)), V('MC', .02, crop='1000:832:300:0', ar=round(1000 / 832, 4), f=(.5, .4), z=(1.02, 1.1)), d=[60, -40, 0, 2.2])), (2.35, SPL(P('florun_04', .5, .42, (1.0, 1.05)), P('haaface_12', .5, .3), d=[-40, -60, 0, 1])), (3.32, V('HBC', 89.12, crop='1200:675:330:160', f=(.45, .4))), (4.45, P('flowor_12', .45, .4, (1.0, 1.07)))],
   [[0, 2.35, '“Haaland, *impossible to sign?”*'], [2.35, 3.32, '“I don’t know.”'], [3.32, 4.45, '“Do you like Haaland?”'], [4.45, 6.1, '“I have *no opinion* on that.”']], tail=.15)
B('O01', [(0, V('FLO', 8.0, plate=['Florentino Pérez', 'President of Real Madrid', .1])), ('refusing to talk', V('NEW', 10.0, crop='1280:720:480:80', f=(.35, .4))), (4.95, V('FLO', 20.7, f=(.55, .35))),
          ('Seven months later', dict(type='wall', bg=P('flowor_16', .5, .3), items=[WI('barca', 120, 90, 900, -4, .1, 'Barca Universal'), WI('espn', 830, 130, 960, 3, .75, 'ESPN'), WI('yard', 190, 500, 760, 2.5, 1.45, 'Yardbarker, via GOAL', [(2.0, 'blow')]), WI('yahoo', 800, 560, 1010, -2.5, 2.1, 'Yahoo Sports', [(2.6, 'rmfear')])])),
          ('and one word', N('yahoo', [(.75, 'fearY')], W_=1500, box=[48, 197, 560, 92], bg=P('flowor_16', .5, .3), z=(1.0, 1.12))), (11.62, P('florun_00', .5, .36, (1.04, 1.14), big=dict(w='FEAR', at=.12, y=640, fs=330)))], gap=.75)
B('O02', [(0, N('espn', [(1.0, 'espnb')], W_=1640, bg=P('laporta2_09', .5, .4), rot=-.8, Y=500, z=(1.0, 1.3), zo=[620, 122])), (3.45, V('HBC', 78.75, f=(.55, .4))), ('And the plan', P('flowor_07', .5, .25, (1.0, 1.07))), ('For Haaland to come', lambda s: SPL(lab(P('haacity_02', .5, .22), 'Haaland', 'comes in', .1), lab(P('vclose_11', .5, .3), 'Vinicius', 'goes out', E('O02', 'somebody had to go') - s), d=[-60, 60, 1.0, 1.4])),
          (12.35, P('depor_19', .5, .17, (1.0, 1.06))), ('who finished the year', P('vseat_04', .5, .3, (1.0, 1.08), q=[Q(('On the bench', 1), at=(.4, .4), size=120)]))], gap=.35)
B('O03', [(0, P('haavini_08', .5, .35, (1.0, 1.06))), ('In July', V('HUG', 22.85, f=(.45, .4), z=(1.05, 1.12))), (3.7, P('haavini_02', .62, .22, (1.0, 1.06))), (5.5, N('goal', [], W_=1180, bg=P('haavini_11', .5, .3))), ("we're waiting for", N('goal2', [(.25, 'erl')], W_=1500, bg=P('haavini_11', .5, .3), still=1, z=(1.0, 1.06))),
          ('In December', N('xmas', [(1.1, 'xm')], bg=P('haavini_15', .6, .3))), (11.7, V('HUL', 83.8, crop='1400:788:500:60', f=(.4, .35))), ('and the first name', P('haavini_09', .5, .22, (1.0, 1.05), q=[Q(('Vini.', 1), at=(1.35, 1.35), size=170)]))], gap=.45)
B('O04', [(0, V('FLO', 212.75, crop='1500:844:210:70', f=(.5, .35))), (1.75, V('CF', 40.7, f=(.35, .4), z=(1.0, 1.06))), ('There are three', N('yard', [(.35, 'blow')], W_=1360, bg=P('flowor_16', .5, .3))),
          ('One of them plays', lambda s: dict(type='panes', items=[dict(P('mbappe_01', .5, .33), a='Fear no. 1', b=['Mbappé'], at=.1, dl=.8, fa=66, fb=104), dict(P('laporta2_08', .55, .3), a='Fear no. 2', b=['Barcelona'], at=E('O04', 'one of them is') - s, dl=.6, fa=66, fb=104), dict(P('vclose_22', .5, .3), a='Fear no. 3', b=['Vinicius'], c='', at=E('O04', 'and the third') - s, dl=1.0, fa=66, fb=104)]))], gap=.7)

# ================================================================ THE PLAN
CH('The plan')
B('A01', [(0, P('flowor_15', .5, .3, (1.0, 1.08))), ('the Spanish paper', N('obj', [(1.6, 'objsell')], W_=1440, bg=P('flowor_15', .5, .3), cap=[[.5, 9, 'Florentino’s plan: *sell Vinicius* and sign Haaland']])), (6.0, V('HBC', 85.6, crop='1100:619:120:250', f=(.5, .4))), ('and wants to sell', V('TAR', 506.6, f=(.45, .4))),
          ('Six days later', N('defcen', [(1.4, 'defc')], W_=1440, bg=P('floren_13', .5, .3), cap=[[.6, 9, 'Haaland or Olise: *only if Vinicius goes*']])), (13.4, P('flowor_03', .5, .3, (1.0, 1.06))), ("He'll only go", V('NEW', 12.1, crop='1280:720:560:180', f=(.42, .45))), ('or for Michael', P('olise_06', .5, .25, (1.0, 1.06), plate=['Michael Olise', 'Bayern Munich', .1])), ('if Vinícius leaves', P('vclose_09', .5, .25, (1.0, 1.06))), ('The club has', V('FLO', 256.6, f=(.55, .35)))], gap=.5)
B('A02', [(0, V('SIG', 27.5, crop='1300:731:310:170', f=(.5, .4))), (2.4, P('vren_01', .5, .22, (1.0, 1.06))), (4.6, SPL(lab(P('vren_02', .36, .17), 'Vinicius', 'until 2032', .1), lab(P('diom_08', .5, .25), 'Diomande', 'same day', .9), d=[-60, -60])), ('and I said I', V('TAR', 484.3, f=(.55, .4))), (10.2, P('vsad_05', .5, .2, (1.0, 1.06))),
          ("But there's now", N('obj2', [], W_=1500, bg=P('flowor_15', .5, .3), z=(1.0, 1.06))), ('This plan was', N('obj2', [(.2, 'head')], W_=1760, box=[40, 585, 690, 104], bg=P('flowor_15', .5, .3), still=1, Y=400, z=(1.0, 1.05), cap=[[.1, 9, '“This plan was already *in Florentino’s head* when they signed Diomande.”']]))], gap=.6)
B('A03', [(0, V('FLO', 215.0, crop='1500:844:210:70', f=(.5, .35), z=(1.08, 1.14))), (3.1, V('TAR', 650.0, f=(.25, .35), z=(1.1, 1.16))), (5.4, P('vsad_10', .5, .3, (1.0, 1.05))), ('On ESPN', V('ALE', 421.4, f=(.5, .4)))], gap=.25)
AL_ = cut('ALE', 'ALE', [(426.4, 428.05), (428.65, 430.35), (431.35, 437.6)], gap=.1)
SB(AL_, [(0, V('ALE', base=426.4, z=(1.0, 1.04), f=(.5, .4), chip=['Alejandro Moreno', 'ESPN FC, 17 December 2026', .1])), (1.75, P('depor_04', .5, .2, (1.0, 1.06))), (3.55, V('MC', 12.5, crop='1300:731:420:60', f=(.6, .5))), (5.35, V('MBP', 368.1, f=(.5, .45))), (8.0, V('ALE', 435.55, z=(1.12, 1.16), f=(.5, .36)))],
   [[0, 1.75, '“I can see a scenario: *Vini gone,*'], [1.75, 3.55, 'out the door.'], [3.55, 5.35, 'You put *Haaland* down the middle'], [5.35, 8.0, 'and have *Mbappé* do what he actually wants to do,'], [8.0, 10.2, 'which is just roam.”']], tail=.45)

# ================================================================ FEAR 1 : MBAPPÉ
CH('Fear no. 1: Mbappé')
def TK(key, fx, fy, name, path, i, **k):
    p = P(key); return dict(img=p['img'], ar=p['ar'], f=[fx, fy], name=name, path=path, **{'in': i}, **k)
LW, ST, RW = (430, 360), (960, 210), (1490, 360)
HT = lambda path, i, **k: TK('haaface_03', .5, .38, 'Haaland', path, i, zz=1.6, ring='#7FC4F5', **k); MT = lambda path, i, **k: TK('mbappe_01', .5, .36, 'Mbappé', path, i, zz=1.8, **k); VT = lambda path, i, **k: TK('vclose_02', .54, .40, 'Vinicius', path, i, zz=1.75, **k)
def pitA(s): return dict(type='pitch', tokens=[VT([[0, *LW]], .0, hot=[.9, 9]), MT([[0, *ST]], .0), HT([[0, 960, 830]], .5)])
def pitB(s):
    e = lambda x: E('B01', x) - s
    return dict(type='pitch', tokens=[VT([[0, *LW], [e('and Mbappé moves') + 1.0, 430, 830]], 0, dim=e('and Mbappé moves') + 1.2), MT([[0, *ST], [e('and Mbappé moves') + .25, *LW]], 0, hot=[e('and Mbappé moves'), 99]), HT([[0, 960, 830], [.35, *ST]], 0, hot=[.3, e('and Mbappé moves')])])
B('B01', [(0, P('mbappe_07', .5, .3, (1.0, 1.06), chip=['Fear no. 1', 'Mbappé', .05])), ("Haaland doesn't", pitA), (4.6, V('MC', 114.0, crop='1480:832:300:0', f=(.55, .4))), ('So Haaland', pitB)], gap=.5)
B('B02', [(0, P('mbappe_14', .5, .3, (1.0, 1.05))), ('Diario Sport', N('barca', [(1.2, 'likely')], W_=1300, bg=P('laporta2_07', .5, .4), src=('Barca Universal', 'quoting Diario Sport, 27 December'))), (5.6, P('flowor_06', .5, .28, (1.0, 1.06))), ('Mbappé likes', V('MBP', 327.45, f=(.5, .3))),
          ('and playing the two', SPL(lab(P('mbappe_15', .5, .2), 'Mbappé', 'the middle', .2), lab(P('haacity_07', .5, .2), 'Haaland', 'the middle', .8), d=[-60, -60, .1, .2])), (12.2, V('TAR', 661.6, crop='1500:844:300:110', f=(.45, .35))), ("ESPN's Alex", V('KIR', 410.6, f=(.5, .4))), (16.1, V('HUL', 25.22, f=(.35, .45))), (17.4, P('haacity_03', .5, .25, (1.0, 1.05)))], gap=.25)
KQ = cut('KIRK', 'KIR', [(416.15, 421.75)])
SB(KQ, [(0, V('KIR', base=416.15, z=(1.0, 1.04), f=(.5, .4), chip=['Alex Kirkland', 'ESPN, 24 December 2026', .1])), (2.5, P('hcel_17', .5, .3, (1.0, 1.06))), (3.95, V('KIR', base=416.15, z=(1.14, 1.18), f=(.5, .36)))],
   [[0, 2.5, '“Madrid are a club that would be more like,'], [2.5, 3.98, 'let’s *bring in this superstar,*'], [3.98, 5.9, 'we’ll make it work *afterwards.”*']], tail=.45)
B('B03', [(0, V('EYE', 287.1, f=(.5, .35))), ('He needed four', P('moudi_05', .55, .22, (1.0, 1.06), q=[Q('4 months', ('to win the left', 1), at=(.1, .8), size=110)])), ("and he'd lose", SPL(lab(P('moudi_14', .5, .22), 'Diomande', 'back out', .1), lab(P('mbappe_16', .5, .2), 'Mbappé', 'on the left', .9), d=[60, -160, .5, 1.6])), ('Mourinho gets', P('moupc_13', .5, .3, (1.0, 1.06)))], gap=.25)
MQ = cut('MOU', 'MOU', [(960.25, 961.9), (962.65, 966.0), (966.35, 967.4), (967.85, 969.3), (969.9, 971.62)], gap=.12)
SB(MQ, [(0, V('MOU', base=960.25, z=(1.0, 1.03), f=(.5, .4), chip=['José Mourinho', '19 December 2026', .1])), (3.0, P('diom_15', .5, .2, (1.0, 1.06))), (6.35, V('MOU', 967.85, z=(1.14, 1.2), f=(.5, .33)))],
   [[0, 1.78, '“If Arda and *Vinicius* play,'], [1.78, 6.35, 'you’ll ask me why *Yan Diomande* isn’t playing.'], [6.35, 7.95, 'Real Madrid is like that.'], [7.95, 10.2, 'There isn’t *a single normal player.”*']], tail=.5)

# ================================================================ MANCHESTER
CH('Manchester decides first')
B('C01', [(0, V('HUL', .1, crop='1760:990:60:0', f=(.5, .45), chip=['Manchester', 'nothing moves before this', .1])), ('In September', P('haacity_10', .5, .25, (1.0, 1.05))), (5.6, P('hcel_01', .5, .3, (1.0, 1.07), big=dict(w='GUILTY', at=.35, y=790, fs=230))), ('City appeal', P('haaface_11', .5, .35, (1.0, 1.06), big=dict(w='20 JAN', at=1.9, y=790, fs=220))), ('If they lose', P('haacity_16', .5, .2, (1.0, 1.05))), (15.6, V('HTR', 131.0, f=(.55, .4), q=[Q('The punishment', ('not before February', 1), at=(.1, 1.7), size=100)]))], gap=.45)
B('C02', [(0, V('CF', 13.0, f=(.45, .4))), ('City are second', V('LAP', 67.2, f=(.45, .35))), ('he has sixteen', V('NEW', 8.05, crop='1200:675:560:200', f=(.5, .4), big=dict(w='16 GOALS', at=.15, y=800, fs=170))), ('his contract runs', V('CF', 60.42, f=(.4, .4))), (7.6, V('CF', 67.2, z=(1.0, 1.03), f=(.55, .4))), ('and the club say', V('CF', 63.95, z=(1.0, 1.06), f=(.5, .45), q=[Q('No release clause', ('says the club', 1), at=(.6, 1.2), size=100)])), ('This is his', V('MAR', 424.4, f=(.5, .35)))], gap=.15)
MA = cut('MAR', 'MAR', [(440.05, 443.7)])
SB(MA, [(0, V('MAR', base=440.05, z=(1.04, 1.09), f=(.5, .35), chip=['Enzo Maresca', 'Manchester City manager', .1]))], [[0, 1.75, '“He is *very happy* to stay with us,'], [1.75, 4.2, 'and we are very happy with him.”']], tail=.5)
B('C03', [(0, P('haaface_01', .5, .35, (1.0, 1.06))), ('On ESPN', V('JAN', 117.0, z=(1.0, 1.05), f=(.5, .4))), (4.4, P('haadad_03', .5, .3, (1.0, 1.06), plate=['Alfie Haaland', 'Erling’s father', .2]))], gap=.25)
JQ = cut('JAN', 'JAN', [(129.7, 135.05)])
SB(JQ, [(0, V('JAN', base=129.7, z=(1.04, 1.08), f=(.5, .36), chip=['ESPN FC', 'after speaking to Haaland’s father', .1])), (3.45, SPL(P('nou_02', .5, .5), P('bernab_02', .5, .45), d=[-60, -60]))],
   [[0, 1.75, '“The worst thing that can happen'], [1.75, 3.45, 'to the best players of Manchester City'], [3.45, 6, 'is that they go to *Barcelona or Real Madrid.”*']], tail=.7)

# ================================================================ FEAR 2 : BARCELONA
CH('Fear no. 2: Barcelona')
QS = lambda s, tick=None: [[s[0], 'Would Haaland fit in any team?', tick and tick[0]], [s[1], 'Can you imagine <span style="color:#FF5A6A">coaching him?</span>', tick and tick[1]], [s[2], 'Is Raphinha the fittest player in the world?', tick and tick[2]]]
B('D01', [(0, P('laporta2_06', .5, .25, (1.0, 1.06), chip=['Fear no. 2', 'Barcelona', .05])), ('The day before', V('LAP', 52.0, f=(.55, .35))), ('the Barcelona coach', dict(V('FLK', 594.0, crop='1500:844:220:0', f=(.45, .4), z=(1.0, 1.04)), type='qs', qs=QS([.3, 1.1, 1.9]), chip=['Hansi Flick', '7 December 2026', .05]))], gap=.75)
FQ = cut('FLICK', 'FLK', [(612.1, 613.25), (614.28, 615.12)], gap=.22)
SB(FQ, [(0, dict(V('FLK', base=612.1, crop='1500:844:220:0', f=(.45, .4), z=(1.04, 1.08)), type='qs', still=1, qs=QS([0, 0, 0], [.1, .42, .74]), chip=['Hansi Flick', '7 December 2026', -1]))], [[0, 1.3, '“Yes, yes, yes.'], [1.35, 3.2, '*Three times, yes.”*']], tail=.8)
B('D02', [(0, V('LAP', 62.1, f=(.4, .35))), ("he's friends with", V('RAP', 305.9, f=(.55, .35))), (4.4, V('RAP', 194.72, f=(.5, .35))), ('and the English', N('yard', [(1.1, 'ground')], W_=1360, bg=P('laporta2_15', .5, .4), src=('Quoting TEAMtalk', '26 December 2026')))], gap=.5)
B('D03', [(0, P('laporta2_15', .62, .35, (1.0, 1.07))), ('Diario Sport is', P('nou_22', .5, .45, (1.0, 1.08), q=[Q('Diario Sport', ('is from Barcelona', 1), at=(.2, .9), size=104)])), ('and this is exactly', V('LAP', 57.0, f=(.55, .3))), ('And Barcelona have', P('laporta2_11', .5, .2, (1.0, 1.06))), ('which is money', P('laporta2_03', .5, .3, (1.0, 1.05))), ('The bill starts', P('laporta2_05', .4, .22, (1.0, 1.06), big=dict(w='€150M', at=1.0, y=790, fs=250))), ('plus wages', P('laporta2_17', .4, .4, (1.0, 1.06))),
          ('And they already', V('RAP', 62.75, f=(.55, .35))), (17.65, SPL(lab(P('rapho_15', .5, .25), 'Raphinha', '29 goals', .1), lab(P('haacity_04', .5, .25), 'Haaland', '21 goals', .7), d=[60, 60], date=['22 games each', 'All competitions. Source: ESPN', .1, 70, 52])), ('Raphinha.', P('rap_07', .5, .25, (1.0, 1.06)))], gap=.6)
B('D04', [(0, P('haacity_05', .5, .2, (1.0, 1.05))), ('when another report', P('haacity_09', .5, .17, (1.0, 1.05))), (3.3, P('haaface_07', .5, .28, (1.0, 1.06))), ('this was the answer', V('SKY', 279.2, crop='1880:1057:20:12', f=(.5, .45)))], gap=.2)
OQ = cut('OHARA', 'SKY', [(284.0, 285.35), (288.75, 290.2), (293.88, 298.95)], gap=.14)
SB(OQ, [(0, V('SKY', base=284.0, z=(1.0, 1.03), f=(.5, .4), chip=['Jamie O’Hara', 'Sky Sports News, 9 December 2026', .1])), (1.45, V('SKY', 288.72, z=(1.14, 1.17), f=(.5, .34))), (3.05, P('bernab_06', .5, .3, (1.0, 1.06))), (5.1, V('SKY', 295.9, z=(1.04, 1.1), f=(.5, .38)))],
   [[0, 1.42, '“Why would he only want Barcelona?'], [1.45, 3.0, '*That’s absolute rubbish.*'], [3.05, 5.1, 'If *Real Madrid* come knocking on the door,'], [5.1, 6.9, 'there’s only one place he’s going, in my opinion.'], [6.9, 8.7, 'He’d go *Real Madrid,* wouldn’t he?”']], tail=.45)
B('D05', [(0, SPL(P('laporta2_00', .5, .3), P('flowor_08', .55, .25), d=[-60, -60])), ('But if Haaland', V('LAP', 104.0, f=(.5, .45))), ('Real Madrid will', P('vseat_03', .5, .2, (1.0, 1.08)))], gap=.7)

# ================================================================ THE BENCH
CH('The price is falling')
B('E01', [(0, P('vsad_19', .55, .3, (1.0, 1.06))), ('The source in', N('obj4', [(1.6, 'two')], W_=1500, bg=P('vclose_00', .5, .3), cap=[[.6, 9, '“The idea was to ask for *€200 million*”']])), (6.7, lambda s: dict(type='price', bg=P('vbench_10', .5, .22), v=[200, 130], a1=.15, a2=E('E01', 'Now the radio') - s + .9, note='Sources: The Objective, COPE')), ("And there's another", V('TAR', 512.3, crop='1500:844:230:60', f=(.45, .35))),
          ('the one that stayed', N('obj3', [], W_=1500, bg=P('vclose_00', .5, .3), z=(1.0, 1.05))), ('Vinícius will play', N('obj3', [(.2, 'value')], W_=1760, box=[40, 612, 690, 104], bg=P('vclose_00', .5, .3), still=1, Y=400, z=(1.0, 1.05), cap=[[.1, 9, '“Vinicius will play, but more in the league, *so he doesn’t lose value.”*']]))], gap=.6)
B('E02', [(0, P('vclose_03', .5, .25, (1.0, 1.06))), ('On the ninth', V('ARS', 56.6, f=(.5, .4), chip=['9 December', 'Champions League, Arsenal', .05])), ("he doesn't play", P('depor_06', .5, .2, (1.0, 1.05), big=dict(w='0 MINUTES', at=.2, y=800, fs=200))), ('On the thirteenth', V('OSA', .1, crop='1172:660:360:190', f=(.5, .45), chip=['13 December', 'League, Osasuna', .05])), ('against Osasuna', V('OSA', 8.45, crop='1172:660:360:150', f=(.5, .45), chip=['13 December', 'League, Osasuna', -1])), ('he plays all', V('OSA', 133.35, crop='1172:660:520:140', f=(.45, .5), z=(1.0, 1.06))), ('So far', V('OSA', 142.0, f=(.5, .4))), ('A week later', V('DEP', 5.25, crop='1600:900:60:150', f=(.5, .4), chip=['20 December', 'League, Deportivo', .05])), ("he's on the bench", P('vseat_01', .5, .22, (1.0, 1.06))), ('and comes on', P('vbench_16', .5, .16, (1.0, 1.06), q=[Q(('On at 81’', 1), at=(.3, .3), size=120)])),
          ('The quote explains', dict(type='panes', items=[dict(P('depor_14', .5, .3), a='Arsenal', b=['0 minutes'], c='Champions League. It fits', at=.05, dl=.15, fa=90, fb=84), dict(P('vclose_23', .5, .25), a='Osasuna', b=['90, and a goal'], c='League. It fits', at=.6, dl=.15, fa=90, fb=84), dict(P('depor_21', .45, .2), a='Deportivo', b=['on at 81’'], c='League. It doesn’t', at=1.2, dl=.15, fa=90, fb=84)]))], gap=.9)

# ================================================================ FEAR 3 : VINICIUS
CH('Fear no. 3: Vinicius')
B('F01', [(0, P('vseat_11', .5, .2, (1.0, 1.05), chip=['Fear no. 3', 'Vinicius himself', .05])), ('because for the', P('vren_04', .47, .3, (1.0, 1.08), q=[Q('He has to', ('want to leave', 1), at=(1.2, 1.7), size=120)])), ('In Christmas week', V('ABT', 1999.0, f=(.45, .4), z=(1.0, 1.04))), ('and he talks', V('PRE', 200.0, crop='1300:731:330:80', f=(.5, .4), date=['July 2018', '18 years old', .05]))], gap=.35)
VQ = cut('VIN1', 'ABT', [(2007.6, 2011.42), (2011.85, 2016.5), (2017.15, 2018.42), (2021.2, 2026.15), (2026.3, 2028.3), (2029.0, 2032.6), (2032.7, 2034.68)], gap=.15)
SB(VQ, [(0, V('ABT', 2007.6, z=(1.0, 1.03), f=(.45, .4), chip=['Vinicius Junior', 'ABtalks, December 2026', .15])), (3.0, V('PRE', 431.2, crop='1340:754:330:110', f=(.45, .4))), (5.9, V('ABT', 2013.78, z=(1.1, 1.14), f=(.42, .36))), (8.75, V('PRE', 302.0, crop='1340:754:330:110', f=(.45, .4))), (10.2, V('ABT', 2021.2, z=(1.0, 1.03), f=(.45, .4))), (12.6, V('V32', 32.82, f=(.5, .35))), (15.2, V('ABT', 2026.3, z=(1.1, 1.13), f=(.42, .36))), (17.45, V('ABT', 2029.0, z=(1.2, 1.24), f=(.42, .34))), (21.2, V('ABT', 2032.7, z=(1.3, 1.36), f=(.42, .33)))],
   [[0, 3.95, '“I was just a kid who only wanted to play football,'], [3.95, 8.75, 'but I had to work hard to be worth the *€45 million*'], [8.75, 10.15, 'Real Madrid paid for me.'], [10.2, 12.6, '*A lot of people laughed at me,*'], [12.6, 15.25, 'but that only gave me strength to get here.'], [15.3, 17.45, 'And today I’m also *going through a hard time.*'], [17.45, 21.2, 'I didn’t start the season well.'], [21.2, 23.9, 'But things *come and go.”*']], tail=.6)
B('F02', [(0, P('vsad_11', .5, .3, (1.0, 1.05))), ('and he scored', P('vinicel_10', .5, .22, (1.0, 1.08), q=[Q('2022, 2024', ('two finals, two goals', 1), at=(.2, .8), size=104)])), ("He's been here", P('vclose_07', .5, .52, (1.0, 1.05))), ('In October', P('vsad_02', .5, .25, (1.0, 1.05), date=['14 October', 'Rome, Champions League', .05])), (9.4, P('moupc_11', .5, .35, (1.0, 1.05))), ("he's asked", SPL(V('ROM', 124.0, f=(.5, .4), ar=round(1000 / 1080, 4)), P('vren_12', .35, .75, cy=.55), d=[60, 60]))], gap=.25)
RQ = cut('VIN2', 'ROM', [(134.0, 136.55), (137.12, 142.5), (142.8, 145.78)], gap=.12)
RC = dict(ar=round(1000 / 1080, 4), f=[.5, .4])
SB(RQ, [(0, SPL(V('ROM', base=134.0, **{'ar': RC['ar'], 'f': (.5, .4)}), P('vsad_00', .5, .35), d=[60, 60], chip=['Vinicius Junior', '14 October 2026', .1])), (5.4, SPL(V('ROM', 139.9, ar=RC['ar'], f=(.5, .4)), P('vsad_08', .5, .2), d=[60, 60])), (9.5, SPL(V('ROM', 144.12, ar=RC['ar'], f=(.5, .4), z=(1.05, 1.1)), P('vren_06', .6, .22), d=[60, 60]))],
   [[0, 2.65, '“I know I’m *not at my best,*'], [2.65, 5.55, 'but I’ve had worse moments, and I came back.'], [5.55, 8.1, '*Many people doubted me.*'], [8.1, 9.5, 'I’ve always stood up for this club.'], [9.5, 11.9, 'That’s why I signed for *six more years.”*']], tail=.7)
CH('January')
B('CTA1', [(0, lambda s: dict(type='cta', L=P('laporta2_01', .7, .4), R=P('flowor_01', .5, .35), t=['Barcelona?', 'Real Madrid?', 'January 2027', 'City’s appeal decision'], at=W('CTA1', 'Subscribe') - .25, click=W('CTA1', 'Subscribe') + .7, d=[-200, 0]))], gap=.5)

# ================================================================ VERDICT
CH('The verdict')
B('V01', [(0, SPL(P('flowor_10', .5, .3), P('haacity_15', .5, .25), d=[-60, 60, .3, 1.6], date=['Are they losing him?', '', .1, 70, 52])), ("From what's being", dict(type='wall', bg=P('laporta2_15', .5, .4), items=[WI('yahoo', 100, 110, 1080, -3, .05, 'Yahoo Sports', [(.7, 'suited')]), WI('barca', 900, 300, 900, 3.5, .5, 'Barca Universal', [(1.3, 'likely')]), WI('espn', 240, 590, 1040, -1.5, 1.1, 'ESPN', [(2.0, 'espnb')])])),
          ('Mbappé wants', V('MBP', 551.55, f=(.5, .35), chip=['Fear no. 1', 'Mbappé wants the middle', .05])), ('Barcelona have', V('LAP', 15.0, f=(.5, .35), chip=['Fear no. 2', 'Barcelona are closer', .05])), ('And Vinícius has', P('vren_08', .5, .35, (1.0, 1.06), chip=['Fear no. 3', 'his contract until 2032', .05])), ('so nobody can', P('vclose_16', .5, .22, (1.0, 1.05)))], gap=.55)
B('V02', [(0, P('haacity_12', .5, .17, (1.0, 1.05))), ('The mistake is', P('depor_09', .5, .3, (1.0, 1.06))), (5.4, V('FLO', 259.6, crop='1500:844:210:70', f=(.5, .35), z=(1.1, 1.16))), ('Real Madrid could', SPL(lab(P('bernab_04', .5, .5), 'May 2027', 'no Haaland', .3), lab(P('hcel_02', .5, .3), '', '', 9), d=[-60, -60])), ('and with a', P('vsad_13', .5, .3, (1.0, 1.06), q=[Q('Vinicius', ('worth less', 1), at=(.3, 1.1), size=120)])), ('and has every', P('vsad_09', .4, .45, (1.0, 1.06))), ('And then', P('vclose_01', .5, .35, (1.0, 1.06)))], gap=.3)
RB = cut('VIN2b', 'ROM', [(144.1, 145.8)])
CALLBACK = True
SB(RB, [(0, SPL(V('ROM', 144.1, ar=RC['ar'], f=(.5, .38), z=(1.12, 1.18)), P('vren_03', .5, .25), d=[60, 60]))], [[0, 2.6, '“That’s why I signed for *six more years.”*']], tail=.9)
CALLBACK = False
B('V03', [(0, P('florun_00', .5, .36, (1.0, 1.1))), ("If they're not", lambda s: SPL(lab(P('hcel_16', .5, .25, (1.0, 1.08)), 'Haaland', 'lost', E('V03', "they'll lose") - s + .1, fs=108), lab(P('vsad_18', .5, .22, (1.0, 1.08)), 'Vinicius', 'lost', E('V03', "they'll lose") - s + .55, fs=108), d=[-60, -60]))], gap=1.3)
CH('End')
audio.append(dict(f='assets/vo/CTA2.mp3', at=round(t + .5, 3), kind='vo')); place(dict(type='end', L=P('haacity_13', .5, .25), R=P('flowor_04', .5, .3), hs=84, hy=410, head=[['Haaland at'], ['Barcelona?', 1], ['or Real Madrid?']], next=W('CTA2', 'And if you want') + .5, sub=W('CTA2', 'and subscribe') + .5), t, t + 14.2); t += 14.2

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
fx('hit', 2.35); fx('whoosh', 3.2)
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
TLD = dict(END=round(t, 3), shots=shots); imgs = re.findall(r'"((?:[^"]*assets/pin|build)/[^"]+\.jpg)"', json.dumps(shots)); miss = [i for i in set(imgs) if not os.path.exists(i)]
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
