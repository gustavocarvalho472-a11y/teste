#!/usr/bin/env python3
"""Opening proof of 'Man United Tried to Get Rid of Rashford. Now They Need Him.'"""
import json, os, subprocess, hashlib, re, sys
import numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT); CHECK = bool(os.environ.get('CHECK'))
R = 'assets/real/'; SRC = {k: R + v + '.mp4' for k, v in dict(AMS='amo_sky', AMV='amo_vital', FOR='h_for', TRI='ras_trif', PL='gol_pl', VIL='vil', BAR='bar').items()}
CROP = dict(AMS='1500:844:180:120', AMV='1420:799:150:40', FOR='1300:731:480:206', TRI='1500:844:330:30', PL='1560:878:180:120', VIL='1600:900:160:0', BAR='1400:788:340:112')
TV = {'FOR', 'PL', 'VIL', 'BAR'}      # broadcast feed: muted, never more than 3 s per take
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
for k in ('AMS', 'AMV', 'TRI'): OK[k] = [(0, wavdur(SRC[k]))]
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
B('OP4', [(0, SPL(lab(P('amorim_14', .5, .3), 'Amorim?', '', .15), lab(P('ras27_05', .55, .2), 'Rashford?', '', .7), d=[-60, -60], date=['Who was right?', '', .05, 70, 52])), ('Rashford gave', V('TRI', 2064.0, z=(1.0, 1.05), f=(.5, .34), chip=['The Rest Is Football', 'August 2025', .3])), ('on camera', V('TRI', 2144.0, crop='1500:844:60:108', z=(1.0, 1.05), f=(.5, .34))), ('The headlines called', P('rasbench_04', .45, .2, (1.0, 1.08)))], gap=.8)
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
