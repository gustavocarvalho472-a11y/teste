#!/usr/bin/env python3
"""'Vini Jr Signed Until 2032. 4 Months Later, He's on the Bench.' -> timeline.js + build/audio.json   (CHECK=1: plan only)"""
import json, os, subprocess, hashlib, re, sys
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT); CHECK = bool(os.environ.get('CHECK'))
R = 'assets/real/'; SRC = {k: R + v + '.mp4' for k, v in dict(HVI='h_vil', CVI='c_vil', SOC='h_soc', ARS='h_ars', BAR='h_bar', SEV='h_sev', RAC='h_rac', DEP='h_dep', VAR='var_vil', VAC='var_clean', EYE='d_eyes', SIG='d_sign', DTR='d_tr', CTY='h_city', TPR='tr_pre',
    TAR='tr_ars', V32='v2_vini2032', DRM='v2_diom_rm', FAN='v2_fan_bench', FA2='v2_fan_bench2', CBS='v2_cbs_diom', COS='v2_mou_cost', MDI='v2_mou_diom', MDE='v2_mou_depor', MAS='v2_mou_heart_as', SKB='v2_sky_both', CAL='v2_calderon', SKR='v2_sky_renew', BER='bern_cut', PRE='pres18', TUN='tunnel').items()}
TVC = '1376:774:300:150'
CROP = dict(HVI=TVC, SOC=TVC, BAR=TVC, SEV=TVC, RAC=TVC, DEP=TVC, ARS='1440:810:296:130', CTY='1440:810:296:140', EYE='1560:878:300:110', CVI='1300:731:200:110', VAR='800:450:760:290', SIG='1480:832:120:90', VAC='800:450:760:290', DTR='1560:878:60:140', TPR='1640:922:60:140', TAR='1900:1069:10:5',
    V32='1420:799:247:140', DRM='1420:799:247:140', FAN='1560:878:330:58', FA2='1080:608:420:200', CBS='1240:698:330:60', COS='1500:844:200:40', MDI='1400:788:260:60', MDE='960:540:525:110', MAS='1500:844:230:30', SKB='1800:1013:20:60', CAL='1600:900:160:40', SKR='1840:1035:0:45', BER='1920:1080:0:0', PRE='1240:698:440:120', TUN='1700:956:60:60')
TV = {'HVI', 'SOC', 'BAR', 'SEV', 'RAC', 'DEP', 'ARS', 'CTY', 'EYE', 'VAR', 'VAC', 'V32', 'DRM'}      # broadcast feed: muted, never more than 3 s per take
SHARP = dict(FAN=',unsharp=5:5:0.4', VAR=',unsharp=5:5:0.6', VAC=',unsharp=5:5:0.6', MDE=',unsharp=5:5:0.4', PRE=',unsharp=5:5:0.4', FA2=',unsharp=5:5:0.4')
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
for k in ('FAN', 'FA2', 'CBS', 'COS', 'MDI', 'MDE', 'MAS', 'SKB', 'CAL', 'BER', 'TAR', 'VAR', 'VAC'): OK[k] = [(0, wavdur(SRC[k]))]
def take(src, ss, d, crop=None, flip=False, slow=1):
    if src in TV and d > 3.03: ERR.append(f'{t:7.2f} {src} {ss}: broadcast longer than 3 s ({d:.2f})')
    w = next((w for w in OK[src] if w[0] - .05 <= ss < w[1]), None)
    if not w: ERR.append(f'{t:7.2f} {src} {ss}: on a cut {[(round(a,1),round(b,1)) for a,b in OK[src] if abs(a - ss) < 8]}'); w = (ss, ss + d)
    if ss + d / slow > w[1] + .1: ERR.append(f'{t:7.2f} {src} {ss}+{d / slow:.2f} runs past the shot (ends {w[1]:.2f})')
    n_s = min(d / slow + .1, w[1] - ss) if slow == 1 else d / slow + .05; key = f'{src}_{ss}_{round(n_s, 2)}'
    for k in used:
        s2, a2, d2 = k.split('_'); a2, d2 = float(a2), float(d2)
        if s2 == src and ss < a2 + d2 - .2 and a2 < ss + n_s - .2: ERR.append(f'{t:7.2f} take repeated: {key} vs {k}')
    used.add(key); _c = (crop or CROP[src]).split(':'); vf = (f'scale=1920:1080:flags=lanczos,' if SIZE[src] != '1920,1080' else '') + f'crop={crop or CROP[src]},scale={1920 if int(_c[0]) / int(_c[1]) > 1.5 else 1400}:-2:flags=lanczos{SHARP.get(src, "")}{",hflip" if flip else ""}' + (f',setpts={slow}*PTS,minterpolate=fps=25:mi_mode=mci:mc_mode=aobmc' if slow != 1 else '') + ',fps=25'
    name = 'v_' + hashlib.md5((key + vf).encode()).hexdigest()[:9]; JOBS.append((src, ss, n_s, vf, f'assets/seq/{name}')); return name
def IT(spec, d):
    """resolve one picture spec for a shot of d seconds"""
    p = dict(spec)
    if 'vsrc' in p: p['_k'] = p['vsrc']; p['_ss'] = p['ss']; p['seq'] = take(p.pop('vsrc'), p.pop('ss'), d - p.get('at', 0), p.pop('crop', None), p.pop('flip', False), p.pop('slow', 1)); p['n'] = 1
    return p
def place(spec, a, b):
    s = dict(spec); d = b - a
    if s['type'] == 'v': s = IT(s, d)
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
        sp['subs'] = [[round(x - s, 2), round(y - s, 2), z] for x, y, z in subs if y - s > .02 and x - s < e - s]; place(sp, t + s, t + e)
    t += span
AR = {}
def P(img, x=.5, y=.3, z=(1.0, 1.06), **k):
    f = f'assets/pin/{img}.jpg'; w, h = Image.open(f).size; return dict(type='v', img=f, ar=round(w / h, 4), f=[x, y], z=list(z), **k)
def V(src, ss=0, z=(1.0, 1.05), f=(.5, .4), **k): return dict(type='v', vsrc=src, ss=ss, z=list(z), f=list(f), **k)
def Q(*lines, at=(.1, .35), size=104, **k): return dict(lines=[list(l) if isinstance(l, tuple) else [l] for l in lines], at=list(at), size=size, seed=k.pop('seed', 7), **k)
def SPL(L, R, **k): return dict(type='split', L=L, R=R, **k)
def lab(spec, a, b, at0=.15, **k): return dict(spec, lab=[a, b], at0=at0, **k)
CHS = {}
def CH(n): CHS[n] = round(t, 3)
E = lambda b, s: W(b, s)

# ================================================================ OPENING : title said by the news itself, then the thumbnail in Mourinho's own voice
CH('Signed until 2032')
S1 = cut('SKY1a', 'SKR', [(.2, 3.98)]); S2 = cut('SKY1b', 'SKR', [(12.85, 17.67)]); audio += [dict(f=S1, at=0, kind='nat'), dict(f=S2, at=3.8, kind='nat')]
place(dict(type='raw', dir='build/fr', n0=458, n1=673), 0, 8.64); t = 8.64
H1, H2, H3 = cut('MH1', 'MAS', [(19.27, 19.99)]), cut('MH2', 'MAS', [(21.18, 23.7)]), cut('MH3', 'MAS', [(24.28, 29.26)]); H4 = cut('MR', 'MDE', [(367.9, 376.4)])
audio += [dict(f=H1, at=t, kind='nat'), dict(f=H2, at=t + .74, kind='nat'), dict(f=H3, at=t + 3.3, kind='nat'), dict(f=H4, at=t + 8.3, kind='nat')]; T_MOU = t
place(dict(type='raw', dir='build/fr', n0=0, n1=457), t, t + 18.32); t += 18.32; T_CC = T_MOU + 16.8
B('O01', [(0, V('TPR', 25.1, f=(.55, .35), q=[Q('Vinicius', ('until 2032', 1), at=(1.0, 1.25))])), ('and four months', P('vbench_00', .53, .33, (1.0, 1.08), q=[Q('4 months later', ('on the bench', 1), at=(.1, 1.0))])), ('because of', V('EYE', 3.2, f=(.6, .35))), (6.6, P('diom_06', .55, .2, (1.0, 1.06))), ('Except that', V('SIG', 18.7, f=(.5, .4))), ('since the day', V('SIG', 10.85, f=(.5, .4)))], gap=.3)
T_E = t; audio.append(dict(f=cut('SKY2', 'SKR', [(237.78, 242.5)]), at=round(t, 3), kind='nat')); place(dict(type='raw', dir='build/fr', n0=674, n1=816), t, t + 5.7); t += 5.7
B('O02', [(0, V('SIG', 1.66, z=(1.0, 1.04), date=['6 August', 'afternoon'])), (2.35, V('DTR', 9.0, f=(.4, .4))), ('the most expensive', V('DTR', 20.75, f=(.45, .4), q=[Q('Club record', ('€125 million', 1), at=(.1, .7), size=120)])), (7.12, V('DRM', 240.72, f=(.55, .4), plate=['Yan Diomande', '19 years old, winger', .7])),
          ('That same evening', V('V32', 4.75, f=(.45, .3), date=['6 August', 'evening'])), (11.0, P('vren_10', .55, .3, (1.0, 1.07))), ('and Vinícius writes', V('V32', 280.2, f=(.4, .5))), ('six more years', P('vbench_09', .5, .22, (1.0, 1.08), q=[Q('6 more years,', ('and forever!', 1), at=(.05, 1.25), size=120, marks=True)]))], gap=.35)
B('O03', [(0, V('TAR', 641.0, f=(.5, .35))), ('Mourinho, in December', lambda s: SPL(lab(V('TAR', 695.4, f=(.45, .42), crop='1280:720:380:20'), 'Mourinho', 'in December', .05), lab(P('floren_02', .5, .22), 'Real Madrid', 'in August', E('O03', 'or Real Madrid') - s), d=[0, 0], date=['Who took him out?', '', .0, 70, 52])), ('And what I found', V('EYE', 344.3, f=(.55, .35))), (10.9, P('guler_10', .5, .35, (1.0, 1.07)))], gap=.6)

# ================================================================ 1 · THE WRONG PLAYER
CH('The wrong player')
TK = lambda key, fx, fy, name, path, i, **k: dict(img=f'assets/pin/{key}.jpg', ar=round(Image.open(f'assets/pin/{key}.jpg').size[0] / Image.open(f'assets/pin/{key}.jpg').size[1], 4), f=[fx, fy], name=name, path=path, **{'in': i}, **k)
VT = lambda path, i, **k: TK('vclose_02', .54, .40, 'Vinicius', path, i, zz=1.75, **k); DT = lambda path, i, **k: TK('diom2_23', .5, .28, 'Diomande', path, i, zz=1.8, ring='#FFC45A', **k)
GT = lambda path, i, **k: TK('guler_07', .5, .37, 'Güler', path, i, zz=1.75, **k); MT = lambda path, i, **k: TK('mbap_04', .5, .36, 'Mbappé', path, i, zz=1.8, **k)
LW, ST, RW = (430, 360), (960, 210), (1490, 360)
def pit1(s):
    e = lambda x: E('A01', x) - s
    return dict(type='pitch', date=['The plan in August', '', .05, 70, 40], zones=[dict(x=1300, y=210, w=400, h=560, at=.2, out=e('Diomande on') + .1, t='Empty since Bale')],
        tokens=[DT([[0, *RW]], e('Diomande on'), hot=[e('Diomande on'), e('Mbappé through')]), MT([[0, *ST]], e('Mbappé through'), hot=[e('Mbappé through'), e('Vinícius on')]), VT([[0, *LW]], e('Vinícius on'), hot=[e('Vinícius on'), e('If anyone')]), GT([[0, 1490, 760]], e("it's Arda") - .1, hot=[e("it's Arda"), 99])])
B('A01', [(0, V('TPR', 138.9, f=(.5, .45))), ('Real Madrid have gone', P('bale_03', .55, .16, (1.0, 1.07))), ('ever since', P('bale_13', .5, .25, (1.0, 1.06), bw=1)), ('and the plan', pit1)], gap=.35)
CBS = cut('CBS', 'CBS', [(112.1, 118.68), (118.85, 119.72)], gap=.1)
SB(CBS, [(0, V('CBS', base=112.1, z=(1.0, 1.05), f=(.62, .4), plate=['CBS Sports Golazo', 'August 2026, before the signing', .1, 90, 60])), (3.05, V('CBS', base=112.1, z=(1.12, 1.18), f=(.68, .3)))],
   [[0, 1.25, 'He’ll get in the team. That’s obvious.'], [1.25, 3.55, 'You don’t pay that sort of money *and don’t start him.*'], [3.55, 6.65, 'So I think *Güler* will probably be the one to pay the price'], [6.65, 7.6, 'for him coming in.']], tail=.35)
B('A02', [(0, V('TPR', 60.9, crop='1640:922:60:20', f=(.5, .4))), (1.55, V('SOC', 114.95, f=(.45, .35))), ('He scores', V('SOC', 99.75, f=(.45, .55), q=[Q('Real Madrid 4–1', ('Real Sociedad', 1), at=(.2, .4), size=84)])), ('and when Mourinho', P('vbench_03', .55, .16, (1.0, 1.06))), ('the man who comes', V('DTR', 13.06, crop='1400:788:330:170', f=(.7, .35))), (10.0, P('moudi_00', .45, .12, (1.0, 1.05))),
          ('Two games', V('DTR', 41.55, f=(.5, .45))), ('the hundred and', P('diom2_15', .5, .13, (1.0, 1.07), big=dict(w='€125M', at=.15, y=830, fs=230))), ('has played little', V('DTR', 48.95, f=(.5, .45), q=[Q('Two games', ('just over 30 minutes', 1), at=(.1, .7), size=112)])), ('They ask', V('COS', 44.7, f=(.5, .4)))], gap=.2)
CO = cut('MOU1', 'COS', [(50.32, 56.42), (58.62, 60.75)], gap=.05)
SB(CO, [(0, V('COS', base=50.32, z=(1.0, 1.04), f=(.5, .35), plate=['José Mourinho', 'After three league games', .1, 90, 60])), (3.9, V('COS', base=50.32, z=(1.14, 1.2), f=(.48, .28)))],
   [[0, 1.95, '“I can’t look at the hundred and whatever.'], [1.95, 4.1, '*A hundred and twenty,* a hundred and thirty,'], [4.1, 6.3, 'how much did we pay?”']], tail=.25)
def pit2(s):
    e = lambda x: E('A03', x) - s
    return dict(type='pitch', zones=[dict(x=1290, y=180, w=400, h=430, at=.05, t='', c='#fff', bg='rgba(255,255,255,.06)'), dict(x=1290, y=180, w=400, h=430, at=4.05, t='', solid=1)], tokens=[MT([[0, *ST]], 0), VT([[0, *LW]], 0), GT([[0, *RW]], .2, hot=[.6, 99]), DT([[0, 1490, 830]], e('which was'))], big=dict(w='CLOSED', at=4.1, y=560, fs=190))
def pit3(s):
    e = lambda x: E('A03', x) - s
    return dict(type='pitch', zones=[dict(x=230, y=180, w=400, h=430, at=e('on the other') - .1, t='', solid=1)], tokens=[MT([[0, *ST]], 0), GT([[0, *RW]], 0), VT([[0, *LW]], 0, hot=[e('and it already'), 99]), DT([[0, 1490, 830], [e('on the other') - .2, 700, 830]], 0, hot=[e('on the other'), e('and it already')])], q=[Q('One place', ('one owner', 1), at=(e('and it already'), e('and it already') + .4), size=100, x=960, w=900)])
B('A03', [(0, V('EYE', 347.3, f=(.5, .35))), ('He gets', P('guler_02', .42, .2, (1.0, 1.07), big=dict(w='10 ASSISTS', at=1.0, y=850, fs=190))), ('and the right wing', pit2), ('That leaves', P('moudi_11', .5, .3, (1.0, 1.05))), ('The most expensive', V('DTR', 52.65, f=(.5, .45))), (14.45, P('diom2_19', .55, .12, (1.0, 1.04))), ("there's only", pit3)], gap=.7)

# ================================================================ 2 · TWENTY MINUTES
CH('Twenty minutes')
B('B01', [(0, V('CVI', 82.7, z=(1.0, 1.05), crop='1600:900:60:120', date=['10 October', 'Real Madrid v Villarreal'])), ('Vinícius hasn', P('vsad_12', .45, .5, (1.0, 1.05))), ("he's been", P('vsad_23', .45, .5, (1.0, 1.08))), ('and he starts', P('vbench_01', .56, .25, (1.0, 1.08), q=[Q(('On the bench', 1), at=(.2, .2), size=110)])),
          ('He comes on', V('HVI', 67.75, f=(.5, .45), q=[Q('52nd minute', ('on for Trent', 1), at=(.3, .6), size=84)])), (11.72, V('HVI', 73.82, f=(.55, .3))), ('Ten minutes', V('HVI', 117.2, f=(.5, .45))), ('and Diomande', V('HVI', 119.4, f=(.45, .45))), (17.35, V('HVI', 100.42, f=(.5, .35), q=[Q('62nd minute', ('Diomande 1–0', 1), at=(.05, .15), size=84)]))], gap=.75)
B('B02', [(0, V('HVI', 130.1, f=(.5, .35))), ('and Vinícius scores', V('HVI', 152.95, f=(.45, .5))), ('The Bernabéu', V('CVI', 110.35, crop='1360:765:360:40')), ('until VAR', V('HVI', 156.62, crop='1600:900:100:90', z=(1.0, 1.02))), (6.95, V('VAC', .6, crop='800:450:700:400', f=(.5, .5))), (8.75, V('VAC', 17.0, crop='640:360:930:400', z=(1.0, 1.1), f=(.5, .4), q=[Q(('The hair', 1), at=(.4, .4), size=120)])), ('The goal is', V('HVI', 142.5, f=(.55, .35), big=dict(w='NO GOAL', at=.25, y=560, fs=230))),
          (12.5, V('HVI', 158.98, crop='1300:731:380:100', f=(.6, .4))), ("and he's banned", P('vsad_04', .4, .2, (1.0, 1.08), bw=1, big=dict(w='4-GAME BAN', at=.45, y=580, fs=220)))], gap=.65)
B('B03', [(0, P('vsad_15', .5, .24, (1.0, 1.05), big=dict(w='20 MINUTES', at=.5, y=850, fs=190))), ('Real Madrid win', dict(type='panes', items=[dict(img='build/st_sev.jpg', ar=16 / 9, f=[.45, .4], z=[1, 1.05], a='Sevilla', b=['4–1'], at=.05, dl=.1, fb=120), dict(img='build/st_bar.jpg', ar=16 / 9, f=[.5, .4], z=[1, 1.05], a='Barcelona', b=['2–1'], at=.6, dl=.1, fb=120),
            dict(img='build/st_rac.jpg', ar=16 / 9, f=[.5, .35], z=[1, 1.05], a='Racing', b=['3–0'], at=1.15, dl=.1, fb=120), dict(P('mbap_07', .5, .18), a='Valencia', b=['3–0'], at=1.7, dl=.1, fb=120)])), ('including the one', V('BAR', 87.35, f=(.5, .4))), ('with Diomande', V('BAR', 74.35, f=(.5, .45))), ('After one of', V('TAR', 126.2, f=(.55, .4))), (12.0, V('MDI', 14.0, f=(.5, .35))), ('and he answers', V('MDI', 60.0, z=(1.1, 1.14), f=(.5, .3)))], gap=.25)
M2 = cut('MOU2', 'MDI', [(102.45, 105.98), (106.43, 108.72), (109.15, 112.3), (113.2, 114.42), (115.86, 117.02), (117.62, 118.72)], gap=.16)
SB(M2, [(0, V('MDI', base=102.45, z=(1.0, 1.04), f=(.5, .33), plate=['José Mourinho', '18 October 2026, on Diomande', .1, 90, 60])), (3.69, V('PRE', 436.6, f=(.45, .35))), (6.2, V('V32', 20.75, f=(.45, .4))), (7.55, V('MDI', 110.2, z=(1.14, 1.2), f=(.5, .28)))],
   [[0, 1.45, '“That will come.'], [1.45, 3.69, 'I also remember *Vinicius* a lot,'], [3.69, 6.1, 'when he arrived at Real Madrid.'], [6.1, 9.45, 'And two, three years later,'], [9.45, 13.4, 'Vinicius was a player of *the very highest level.”*']], tail=.45)
B('B04', [(0, V('V32', 11.27, f=(.45, .35), date=['July 2018', 'eighteen years old'])), (1.45, V('PRE', 448.1, f=(.5, .35))), ('for around', V('V32', 8.7, f=(.5, .4))), ('and spent', V('V32', 42.95, f=(.4, .4))), (5.75, V('V32', 46.55, f=(.5, .4))), (7.1, V('V32', 48.7, f=(.45, .4))), ('The club waited', P('vren_00', .45, .28, (1.0, 1.08))), ('In October', SPL(lab(P('vren_22', .3, .14), 'Vinicius', '2018', .1), lab(P('diom2_13', .33, .13), 'Diomande', '2026', .7), d=[60, -170, 1.6, 1.6])), ('for the kid', V('EYE', 297.35, f=(.5, .35)))], gap=.7)

# ================================================================ 3 · LONDON
CH('London')
B('C01', [(0, V('ARS', .35, crop='1800:1012:60:30', z=(1.0, 1.04), date=['9 December', 'Champions League'])), (2.55, V('TUN', 14.1, crop='1560:878:200:130', f=(.5, .4))), ('Arsenal had wanted', P('emir_05', .5, .38, (1.0, 1.08))), ('One of Arteta', P('arteta_10', .5, .16, (1.0, 1.08), q=[Q('A name', ('on the table', 1), at=(1.6, 2.1), size=120, marks=True)], plate=['Mikel Arteta', 'His assistant Miguel Molina told Radio Marca', .2, 96, 60])),
          ('and The Athletic', V('TPR', 199.55, f=(.5, .4))), (13.9, V('TPR', 70.85, f=(.5, .4), q=[Q('He preferred', ('Madrid', 1), at=(.2, .5), size=120)])), (16.0, V('TAR', 645.8, f=(.45, .4))), (17.9, V('CAL', 105.95, f=(.45, .35))), ], gap=.2)
M3 = cut('MOU3', 'CAL', [(110.5, 111.95), (113.45, 115.72), (116.55, 119.4), (119.95, 122.02)], gap=.12)
SB(M3, [(0, V('CAL', base=110.5, z=(1.0, 1.04), f=(.45, .35), plate=['José Mourinho', 'Original audio, before Arsenal', .1, 90, 60])), (3.96, V('CAL', 116.55, z=(1.14, 1.18), f=(.45, .28))), (6.93, P('floren_07', .5, .3, (1.0, 1.06)))],
   [[0, 1.57, '“From my point of view,'], [1.57, 3.96, 'Vini is *to stay and to help the team.*'], [3.96, 6.93, 'But of course, not everything'], [6.93, 9.1, 'is *under my control.”*']], tail=.4)
B('C02', [(0, V('ARS', 27.62, crop='1280:720:200:60', f=(.4, .5))), ('and scores', V('ARS', 23.85, crop='1100:619:120:210', f=(.45, .45))), (E('C02', 'and scores') + .95, V('ARS', 25.2, f=(.5, .3), q=[Q('4th minute', ('Diomande', 1), at=(.02, .12), size=100)])), ('Real Madrid put', V('ARS', 8.25, f=(.5, .45))), (5.15, V('ARS', 61.5, f=(.5, .4))), (6.0, V('ARS', 48.85, crop='1360:765:296:65', f=(.5, .4), q=[Q('Arsenal 2', ('Real Madrid 4', 1), at=(.02, .1), size=100)])), ('and Vinícius', P('emir_14', .38, .28, (1.05, 1.12), big=dict(w='0 MINUTES', at=.9, y=610, fs=210))), ('At half-time', V('FA2', 7.25, crop='1066:600:424:170', f=(.55, .4)))], gap=.2)
FN = cut('FANQ', 'FAN', [(.03, 7.7)], lvl=-18.5)
SB(FN, [(0, V('FAN', base=.03, z=(1.0, 1.03), f=(.6, .4), plate=['Emirates Stadium', 'Filmed by an Arsenal fan', .2, 90, 60])), (1.7, V('TUN', 24.2, crop='1560:878:200:110', f=(.55, .38))), (3.6, V('FA2', 14.45, crop='1066:600:424:222', f=(.6, .35)))], [[.05, 1.55, '“Vini! Vini!'], [1.75, 3.5, '*It’s time to come Arsenal!*'], [3.6, 5.6, 'You need to come Arsenal, yeah?'], [5.6, 7.5, '*My friend!”*']], tail=.2)
B('C03', [(0, V('FAN', 16.3, z=(1.03, 1.08), f=(.6, .35))), ('and he sits', V('FAN', 6.4, z=(1.0, 1.04), f=(.5, .5))), ('In August he could', P('arteta_05', .5, .2, (1.0, 1.06))), ('and had the', P('diom_17', .45, .22, (1.0, 1.06))), ('He chose Madrid', P('vclose_12', .5, .3, (1.0, 1.05))), ('and here he is', SPL(lab(V('FA2', 26.85, crop='470:455:850:90', f=(.5, .35), ar=round(470 / 455, 4)), 'Vinicius', 'in a coat', .55), lab(P('diom_10', .45, .2), 'Diomande', 'on the left', 1.5), d=[-170, -330, .4, 2.4]))], gap=1.0)
CH('March')
B('CTA1', [(0, lambda s: dict(type='cta', L=P('vclose_04', .5, .32), R=P('diom2_22', .5, .22), at=W('CTA1', 'Subscribe') - .25, click=W('CTA1', 'Subscribe') + .7, d=[-330, 0]))], gap=.5)

# ================================================================ 4 · WHY RENEW HIM
CH('Why renew him, then?')
B('D01', [(0, P('vren_15', .4, .2, (1.0, 1.05), q=[Q('Why', ('until 2032?', 1), at=(.6, 2.4), size=130)])), ('Sky had', V('SKB', 26.3, z=(1.0, 1.04), f=(.55, .35)))], gap=.25)
S3 = cut('SKY3', 'SKB', [(39.5, 45.03), (45.36, 47.42), (47.58, 54.05), (54.28, 54.95)], gap=.08)
SB(S3, [(0, V('SKB', 39.0, z=(1.0, 1.05), f=(.5, .4), plate=['Sky Sports News', 'July 2026, before he signed', .1, 90, 60])), (5.61, V('SKB', 50.4, z=(1.0, 1.05), f=(.5, .4))), (11.3, V('SKB', 57.4, z=(1.0, 1.05), f=(.5, .4)))],
   [[0, 2.75, '“Real Madrid are in a bit of *a sticky situation,*'], [2.75, 5.6, 'because Vinicius has only got *one year left* on his contract.'], [5.6, 7.7, 'So in six months from now he could'], [7.7, 11.2, 'sign a pre-contract agreement with a club outside Spain,'], [11.2, 15.1, 'and then he could join any club for *no money at all* next summer.”']], tail=.35)
B('D02', [(0, P('vsad_20', .5, .72, (1.0, 1.05), cy=.36, big=dict(w='€0', at=.1, y=560, fs=330))), ('On the morning', P('vsad_14', .5, .32, (1.0, 1.05), date=['6 August', 'morning'])), ('a player valued', P('vclose_01', .5, .35, (1.0, 1.05), q=[Q('Valued at', ('over €100 million', 1), at=(.2, .8), size=112)])), (5.6, P('vsad_17', .5, .35, (1.0, 1.07), q=[Q('Free to walk', ('next summer', 1), at=(.2, .9), size=112)])), ('By that night', V('V32', 283.08, slow=1.7, f=(.5, .5), date=['6 August', 'night'])),
          ('Today the radio', lambda s: dict(type='panes', items=[dict(P('vclose_10', .5, .3), a='Sell', b=['€130 million'], c='COPE', at=.3, dl=1.6, fa=120, fb=80), dict(P('vclose_13', .4, .28), a='Loan', b=['offers heard'], c='Sky Sports', at=E('D02', 'and even a loan') - s - 1.2, dl=.5, fa=120, fb=80), dict(P('vclose_06', .5, .3), a='Keep', b=['still in the plans'], c='Fabrizio Romano', at=E('D02', 'and Fabrizio') - s, dl=.8, fa=120, fb=80)])),
          ('Sell him, lend', P('floren_09', .5, .22, (1.0, 1.08), q=[Q('Real Madrid', ('get to choose', 1), at=(2.3, 2.9), size=120)]))], gap=.6)
B('D03', [(0, V('TPR', 88.2, f=(.5, .45), date=['6 August', 'again'])), ('The club leaves', P('floren_05', .5, .3, (1.0, 1.06), q=[Q('The club', ('the price protected', 1), at=(.1, 1.2), size=112)])), ('Mourinho leaves', V('TAR', 700.6, crop='1280:720:380:110', f=(.5, .36), q=[Q('Mourinho', ('one more winger', 1), at=(.1, 1.2), size=112)])), ('Diomande leaves', V('SIG', 13.75, f=(.5, .4))), (9.4, V('SIG', 22.24, f=(.5, .4), q=[Q('Diomande', ('until 2033', 1), at=(.1, .3), size=112)])),
          ('a year longer', V('DTR', 38.0, f=(.45, .4))), ('and time to', V('DTR', 35.2, f=(.5, .4))), ('And Vinícius leaves', P('vclose_02', .54, .38, (1.0, 1.06), q=[Q('Vinicius', ('until 2032', 1), at=(.1, 1.0), size=112)])), ('only no contract', dict(type='panes', items=[dict(P('floren_01', .5, .25), a='The club', b=['the price'], at=.0, dl=.1), dict(P('moupc_14', .5, .25), a='Mourinho', b=['the options'], at=.2, dl=.1), dict(P('diom2_17', .6, .15), a='Diomande', b=['the time'], at=.4, dl=.1), dict(P('vsad_01', .5, .22), a='Vinicius', b=['no place', 'guaranteed'], at=.9, dl=.9)]))], gap=.75)

# ================================================================ 5 · IN HIS FAVOUR
CH('In his favour')
def pit4(s): return dict(type='pitch', date=['The plan', '', .0, 70, 40], tokens=[VT([[0, *LW]], 0), MT([[0, *ST]], 0), DT([[0, *RW]], .1, hot=[.3, 99])])
B('E01', [(0, P('floren_13', .5, .3, (1.0, 1.04))), ("I haven't", V('TAR', 656.6, f=(.5, .4))), ('The plan was', pit4), ('The one who', P('vsad_22', .5, .35, (1.0, 1.06))), ('in those twenty', P('var_30', .45, .45, (1.0, 1.12))), ('And the numbers', lambda s: dict(type='record', L=P('vclose_15', .5, .3), R=P('diom2_21', .5, .25), dt=.09, a1=E('E01', 'With Vinícius') - s, n1=E('E01', 'thirteen wins') - s, a2=E('E01', 'Without him') - s, n2=E('E01', 'eight out') - s + .1))], gap=.8)
B('E02', [(0, V('EYE', 423.7, f=(.45, .4))), ("and there's", V('TPR', 163.45, f=(.55, .45), plate=['Bernardo Silva', 'Real Madrid, ex-Manchester City', 1.2])), ('Bernardo Silva spent', V('CTY', 28.05, crop='1500:844:200:10', f=(.5, .35))), (9.1, V('CTY', 56.0, f=(.55, .45)))], gap=.25)
BR = cut('BERQ', 'BER', [(14.12, 17.42), (17.66, 20.86)], gap=.08)
SB(BR, [(0, V('BER', base=14.12, z=(1.0, 1.04), f=(.5, .4), plate=['Bernardo Silva', 'Panini Studios, December 2026', .1, 90, 60]))], [[0, 1.75, '“Sometimes people write him off *as dead.*'], [1.75, 3.35, 'It’s happened many times,'], [3.35, 5.2, 'many times in recent years,'], [5.2, 6.9, '*and he always turns up.”*']], tail=.45)
B('E03', [(0, V('V32', 266.05, f=(.5, .4))), ('The kid who', V('V32', 273.5, f=(.45, .5), date=['2022', 'Champions League final'])), (4.0, V('V32', 277.3, f=(.5, .45))), ('and he scored', V('V32', 29.55, f=(.5, .5), date=['2024', 'Champions League final'])), (9.1, V('V32', 32.95, f=(.5, .4))), ('in the same press', V('MAS', 40.0, f=(.5, .35))), ('is already', V('TAR', 338.0, f=(.48, .4), crop='1180:664:400:90'))], gap=.25)
o = 118.43
M4 = cut('MOU4', 'MAS', [(175.85 - o, 179.42 - o), (179.78 - o, 183.2 - o), (183.66 - o, 185.82 - o), (186.45 - o, 187.62 - o), (188.58 - o, 189.88 - o)], gap=.14)
SB(M4, [(0, V('MAS', base=175.85 - o, z=(1.0, 1.04), f=(.5, .35), plate=['José Mourinho', '20 December 2026', .1, 90, 60])), (3.71, P('emir_15', .42, .24, (1.0, 1.09))), (7.27, V('MAS', round(183.66 - o, 2), z=(1.14, 1.17), f=(.5, .3))), (9.57, V('MAS', 186.45 - o, z=(1.22, 1.28), f=(.5, .28)))],
   [[0, 3.71, '“When things get *really tight,*'], [3.71, 7.27, 'when it’s Champions League knockouts,'], [7.27, 9.57, '*live or die,*'], [9.57, 12.6, 'I think we’re going to *have him.”*']], tail=.6)

# ================================================================ VERDICT
CH('The verdict')
B('V01', [(0, SPL(P('vclose_00', .4, .35), P('diom2_18', .55, .4), d=[-200, -200], date=['Who took him out?', '', .1, 70, 52])), ('Mourinho gave', V('MAS', 46.0, f=(.5, .35))), ("and it's Diomande", V('EYE', .9, f=(.45, .45))), ('But Diomande', V('SIG', 4.3, f=(.45, .4))), (E('V01', 'But Diomande') + 1.45, V('SIG', 6.42, f=(.5, .4))), ('on the day', SPL(lab(P('vbench_19', .55, .3), 'Vinicius', 'until 2032', .5), lab(P('diom2_16', .5, .22), 'Diomande', 'until 2033', 2.6), d=[-200, -200], date=['6 August', 'same day', .1, 70, 52])), ('they also', P('diom_13', .45, .25, (1.0, 1.06)))], gap=.3)
M5 = cut('MOU5', 'MDE', [(385.74, 387.8), (388.5, 390.72), (391.12, 392.92)], gap=.14)
SB(M5, [(0, V('MDE', base=385.74, z=(1.0, 1.04), f=(.45, .38))), (2.2, V('MDE', 388.5, z=(1.12, 1.18), f=(.45, .34)))], [[0, 2.2, '“A coach is paid'], [2.2, 4.56, '*to make decisions.* Sometimes they’re right,'], [4.56, 6.6, 'sometimes they’re not.”']], tail=.4)
B('V02', [(0, V('TAR', 344.2, crop='1180:664:420:90', f=(.48, .4), date=['December', 'Mourinho'])), ('The one in', P('floren_10', .5, .3, (1.0, 1.06), date=['August', 'the club'])), ('Vinícius signed until', lambda s: SPL(lab(P('vbench_00', .53, .33, (1.04, 1.14)), 'Vinicius', 'until 2032', .3, fs=108), lab(P('diom_09', .5, .2, (1.0, 1.1)), 'Diomande', 'same day', E('V02', 'and on that') - s, fs=108), d=[-260, 0, .5, 3.0]))], gap=1.4)
CH('End')
audio.append(dict(f='assets/vo/CTA2.mp3', at=round(t + .5, 3), kind='vo')); place(dict(type='end', L=P('vclose_05', .5, .3), R=P('diom2_20', .5, .2), next=W('CTA2', 'And if you think') + .5, sub=W('CTA2', 'and subscribe') + .5), t, t + 14.6); t += 14.6

# ---- crowd beds under the muted broadcast shots, never under a real voice
NAT = [(e['at'], e['at'] + wavdur(e['f'])) for e in audio if e['kind'] == 'nat']; BED = 'assets/vo/bed_bernabeu.wav'
if not os.path.exists(BED): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', '../ronaldo-united/assets/real/ron_newcastle_fan.mp4', '-ss', '57', '-t', '60', '-vn', '-af', 'highpass=f=150,lowpass=f=7000', '-ar', '48000', '-ac', '2', BED], check=True)
n = 0
for s in shots:
    if s['type'] == 'v' and s.get('_k') in TV and not any(a < s['b'] and s['a'] < b for a, b in NAT):
        d = round(s['b'] - s['a'], 2); f = f'assets/vo/amb_{n % 9}_{d}.wav'
        if not os.path.exists(f) and not CHECK: subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(6 * (n % 9)), '-t', str(d), '-i', BED, '-af', f'volume=-9dB,afade=t=in:d=0.15,afade=t=out:st={max(0, d - .4):.2f}:d=0.4', f], check=True)
        audio.append(dict(f=f, at=s['a'], kind='amb')); n += 1
wh = 'assets/vo/whistles.wav'                                                    # the Bernabéu whistles of 8 September, their own sound
if not os.path.exists(wh): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', '4', '-t', '3.2', '-i', R + 'whistle.mp4', '-vn', '-af', 'highpass=f=200,volume=-4dB,afade=t=in:d=0.4,afade=t=out:st=2.4:d=0.8', '-ar', '48000', '-ac', '2', wh], check=True)
bt = next(e['at'] for e in audio if e['f'].endswith('B01.mp3')); audio.append(dict(f=wh, at=round(bt + W('B01', "he's been") - .2, 3), kind='amb'))
fx = lambda f, at: audio.append(dict(f=f'../ronaldo-united/assets/sfx/{f}.wav', at=round(max(0, at), 3), kind='sfx'))
fx('whoosh', T_MOU - .25); fx('hit', T_MOU); fx('whoosh', T_MOU + 8.05); fx('whoosh', T_MOU + 13.45); fx('hit', T_CC); fx('whoosh', T_E + 2.15); fx('boom', T_E + 4.1)
for s in shots:
    if s['type'] in ('split', 'pitch', 'panes', 'record', 'cta', 'end'): fx('whoosh', s['a'] - .15)
    if s.get('big'): fx('hit', s['a'] + s['big'].get('at', .08) + .08)
    if s.get('date') and s['type'] == 'v': fx('hit', s['a'] + .15)
    if s['type'] == 'panes': [fx('hit', s['a'] + o['at'] + o.get('dl', .5)) for o in s['items']]
    if s['type'] == 'record': fx('hit', s['a'] + s['n1']); fx('boom', s['a'] + s['n2'])
    if s['type'] == 'cta': fx('hit', s['a'] + s['click'])
audio.sort(key=lambda e: e['at'])
TLD = dict(END=round(t, 3), shots=shots); imgs = re.findall(r'"((?:assets/pin|build)/[^"]+\.jpg)"', json.dumps(shots)); miss = [i for i in set(imgs) if not os.path.exists(i)]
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
