#!/usr/bin/env python3
"""'Mourinho Blamed Vinicius... Then He Became His Coach' — FULL FILM -> timeline.js + build/audio.json"""
import json, os, subprocess, hashlib, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
from cuts import *
DUR = json.load(open('assets/vo/durations.json'))
ANCH = json.load(open('anchors.json'))
SRC['CHW'] = SRC['CHI']
# crops keep logos, tickers, burned subtitles and name tags out of frame
CROP = {'KOM': '1500:844:170:0', 'CHI': '1146:645:774:140', 'CHW': '900:506:330:284', 'SEP': '1500:844:250:0', 'OCT': '1400:788:255:0', 'OC8': '1480:832:270:40', 'DOS': '1020:574:522:92', 'HEA': '1520:855:200:0'}
SCALE = {}
SHARP = {'DOS': ',unsharp=5:5:0.6', 'CHI': ',unsharp=5:5:0.4', 'CHW': ',unsharp=5:5:0.4'}
# ---- match footage, muted, never more than 3 s per take. Crops keep the score bug and channel badges out.
TV = {'LIS': 'tv_lis', 'INC': 'lisbon_inc', 'BER': 'tv_ber', 'OSA': 'tv_osa', 'DEP': 'tv_dep', 'ARS': 'tv_ars', 'CLA': 'tv_cla', 'DIO': 'tv_diom', 'HAI': 'tv_hair', 'BAC': 'vini_back', 'TRA': 'rm_train', 'V32': 'vini_2032'}
W = '1720:968:0:112'
CLIPS = {'LISS': (W, 39.98, 43.62), 'LISN': (W, 43.82, 46.1), 'LISC': (W, 46.45, 47.8), 'LISF': (W, 53.28, 54.75),
         'INCA': ('1420:799:300:120', 14.58, 16.95), 'INCB': ('1420:799:300:0', 16.95, 19.4), 'INCC': ('1420:799:300:60', 19.52, 21.2), 'INCD': ('1480:832:0:0', 41.0, 42.8), 'INCE': ('1200:675:500:250', 50.3, 52.0),
         'INCG': ('1420:799:300:20', 113.0, 119.7), 'INCH': ('1420:799:300:200', 120.0, 124.0), 'INCI': ('1420:799:300:100', 124.05, 127.0),
         'BERC': (W, 51.44, 52.9), 'BERS': (W, 61.4, 64.2), 'BERL': (W, 64.72, 69.3),
         'OSAS': ('1536:864:0:0', 137.56, 140.5), 'OSAB': ('1536:864:0:0', 140.65, 143.44), 'OSAC': ('1536:864:0:0', 129.6, 132.6), 'DEPA': ('1632:918:0:162', 0.0, 4.0), 'DEPW': ('1632:918:0:162', 5.0, 8.0), 'DEPR': ('1590:894:0:186', 171.6, 173.9),
         'ARSC': (W, 7.96, 9.6), 'ARSH': ('1536:864:100:0', 68.36, 69.55), 'CLAF': ('1632:918:0:162', 189.45, 192.9), 'CLAG': ('1190:669:710:162', 105.2, 107.95), 'DIOA': ('1060:596:215:60', 0.0, 2.92),
         'HAIR': ('1200:675:250:400', 6.2, 7.8), 'HAIM': ('1200:675:200:180', 10.2, 11.2),
         'BACT': ('1536:864:0:0', 4.0, 7.0), 'BACM': ('1300:731:0:0', 10.1, 13.0), 'BACF': ('1200:675:530:50', 17.3, 18.7), 'BACB': ('1520:855:200:0', 63.2, 65.4), 'BACU': (W, 65.5, 67.6), 'BACP': ('1720:968:0:0', 67.7, 70.6),
         'TRAW': ('1720:968:0:0', 16.04, 17.9), 'TRAT': ('1720:968:0:0', 54.1, 59.9),
         'V32A': ('1400:788:250:146', 4.6, 6.85), 'V32F': ('1400:788:200:146', 32.85, 35.0), 'V32T': ('1400:788:300:146', 35.22, 36.75), 'V32G': ('1400:788:330:146', 92.75, 95.95), 'V32P': ('1400:788:300:146', 136.0, 137.72),
         'V32K': ('1400:788:250:146', 181.4, 183.9), 'V32L': ('1400:788:60:146', 80.32, 83.9), 'V32E': ('1400:788:330:146', 174.2, 175.95)}
OK = {'KOM': [(60.0, 124.0)], 'CHI': [(60.0, 70.98), (71.04, 83.68), (88.8, 99.78), (101.96, 106.7), (114.76, 125.56), (183.64, 193.2), (197.96, 203.0)], 'CHW': [(60.0, 70.98), (106.76, 114.7)], 'SEP': [(36.0, 51.0), (84.0, 112.0)], 'OCT': [(100.0, 126.0)],
      'OC8': [(296.0, 341.0)], 'DOS': [(124.0, 142.0)], 'HEA': [(2.0, 31.0), (46.0, 73.0)]}
BANNED = ['FEB', 'FKX', 'VAP', 'ARE']   # UEFA backdrop: audio only
SAMEFILE = {'CHW': 'CHI'}
for _k, (_c, _a, _b) in CLIPS.items(): SRC[_k] = R + TV[_k[:3]] + '.mp4'; CROP[_k] = _c; OK[_k] = [(_a, _b)]; SAMEFILE[_k] = _k[:3]
shots, audio, used = [], [], set(); t = 0.0
def seq(src, ss, d):
    assert src not in CLIPS or d <= 3.0, f'{src}: match footage longer than 3 s ({d:.2f})'
    r = 25
    assert src not in BANNED, src
    w = next((w for w in OK[src] if w[0] <= ss < w[1]), None); assert w, f'{src} {ss} not a checked single-shot window'
    assert ss + d <= w[1] + .12, f'{src} {ss}+{round(d, 2)} runs past the shot (ends {w[1]})'
    n_s = min(d + .1, w[1] - ss); key = f'{src}_{ss}_{round(n_s, 2)}'; f = SAMEFILE.get(src, src)
    for k in used:   # no overlapping reuse of the same footage
        s2, a2, d2 = k.split('_'); a2, d2 = float(a2), float(d2)
        assert not (SAMEFILE.get(s2, s2) == f and ss < a2 + d2 - .15 and a2 < ss + n_s - .15), 'take repeated: ' + key + ' vs ' + k
    used.add(key)
    vf = f'crop={CROP[src]},scale={SCALE.get(src, "1920:1080")}:flags=lanczos{SHARP.get(src, "")},fps={r}'
    name = 'v_' + hashlib.md5((key + vf).encode()).hexdigest()[:8]; out = f'assets/seq/{name}'
    if not os.path.exists(out) or not os.listdir(out):
        os.makedirs(out, exist_ok=True); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(n_s), '-i', SRC[src], '-vf', vf, '-q:v', '3', f'{out}/%03d.jpg'], check=True)
    return name, len(os.listdir(out))
def place(spec, a, b):
    p = dict(spec)
    if 'vsrc' in p: p['_k'] = p['vsrc']; p['seq'], p['n'] = seq(p.pop('vsrc'), p.pop('ss'), b - a)
    shots.append(dict(a=round(a, 3), b=round(b, 3), **p))
def wavdur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
def B(bid, parts, gap=.35):
    """narration beat: parts = [(start inside the narration, spec), ...]"""
    global t
    d = DUR[bid]; audio.append(dict(f=f'assets/vo/{bid}.mp3', at=round(t, 3), kind='vo')); span = d + gap
    parts = [(round(float(np.interp(x, *ANCH[bid])), 2), y) for x, y in parts]   # phrase starts of the first voicing -> current voicing
    for i, (s, sp) in enumerate(parts):
        e = parts[i + 1][0] if i + 1 < len(parts) else span
        assert e > s, bid; place(sp, t + s, t + e)
    t += span
def SB(wav, parts, subs=(), tail=.25, lead=0):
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
def P(img, x=50, y=30, z=(1.0, 1.08), **k):
    if 'pan' in k: w, h = Image.open(K(img)).size; k['over'] = round(1920 * h / w - 1080, 1)   # px the photo overflows the frame (vertical pan)
    return dict(type='photo', img=K(img), pos=f'{x}% {y}%', s=list(z), f=[x, y], **k)
def PP(img, side='right', y=25, **k): return dict(type='photo', img=K(img), panel=side, pos=f'50% {y}%', s=[1.0, 1.05], f=[50, y], **k)
G = lambda _t, **k: dict(type=_t, **k)
def V(src, ss=0, **k): return dict(type='video', vsrc=src, ss=ss, r=25, **k)
M = lambda src, ss, z=(1.0, 1.05), f=(50, 45), **k: V(src, ss, s=list(z), f=list(f), **k)   # match clip
def TQ(img, text, who, src, **k): return dict(type='tquote', img=img if '/' in img else K(img), text=text, who=who, src=src, **k)
LM = '<span style="color:var(--lime)">%s</span>'

# ================================================================ THE NEWS
SB(FEB1, [(0, P('mbf_21', 50, 22, (1.02, 1.08), lt=['José Mourinho', 'Benfica manager · 17 February 2026'])), (2.0, M('LISS', 42.0)), (3.6, M('LISN', 43.84)), (5.15, M('INCB', 17.0)), (7.2, M('LISF', 53.3))],
   [[0, 1.95, '“The only thing I say is'], [1.95, 4.8, 'that it happens in so many stadiums,'], [4.8, 6.75, LM % 'always with the same one' + '.'], [6.75, 10, 'Something isn’t right.”']], tail=.4)
B('O01', [(0, P('mbf_04', 50, 22, (1.0, 1.08))), (2.08, P('luz_16', 50, 45, (1.0, 1.1), slate='Estádio da Luz · 17 February 2026', acc='risk')), (4.04, PP('mbf_00', 'right', 20)), (6.7, M('INCC', 19.53)),
          (8.31, G('cutout', cut='assets/photos/cut/vini24.png', bg=K('luz_02'), bgpos='50% 40%', x=860, y=40, h=1150, big='VINÍCIUS<br>JÚNIOR', by=320, bs=215, bt=.1))])
B('O02', [(0, P('vmou_14', 50, 12, (1.0, 1.1))), (3.2, M('DEPW', 5.16, slate='Riazor · 20 December 2026', acc='sky')), (4.66, M('DEPA', 0.15)), (7.38, P('rz_face', 45, 40, (1.0, 1.08))), (9.2, G('number', n='81′', kicker='Deportivo 0–3 Real Madrid', acc='risk', cap='VINÍCIUS COMES ON', img=K('vmou_11'), pos='50% 20%')),
          (11.14, P('rz_warm', 75, 30, (1.0, 1.1))), (12.6, P('ria_22', 50, 40, (1.0, 1.1))), (14.65, G('word', img=K('vsad_10'), pos='50% 12%', word='SUBSTITUTE', fs=210, color='var(--lime)', f=[60, 30])), (15.76, V('HEA', 3.0, s=[1.0, 1.05], f=[50, 30], lt=['José Mourinho', 'Real Madrid manager · 20 December 2026']))], gap=.25)
SB(DEZ3, [(0, V('HEA', base=12.8, s=[1.0, 1.05], f=[50, 30])), (5.98, V('HEA', base=19.3, s=[1.14, 1.2], f=[50, 25]))],
   [[0, 3.2, '“It is a decision that is'], [3.2, 6.0, LM % 'extraordinarily difficult for me' + '. […]'], [6.1, 12, '“' + LM % 'My heart hurts' + ' when I do it.”']], tail=.4)
B('O03', [(0, P('mpre_02', 45, 30, (1.0, 1.08))), (1.27, M('V32P', 136.2)), (2.45, P('ria_05', 50, 60, (1.0, 1.1))), (4.4, G('split', limg=K('mbf_01'), lpos='50% 5%', lk='17 FEBRUARY', lt='BENFICA', lacc='risk', rimg=K('mreal_24'), rpos='50% 8%', rk='20 DECEMBER', rt='REAL MADRID', racc='lime', fs=120, ty=850)),
          (7.41, V('CHI', 116.0, s=[1.0, 1.05], f=[62, 30])), (9.85, G('word', img=K('mreal_06'), pos='50% 20%', word='THREE<br>MOMENTS', fs=210, f=[60, 30])), (11.27, V('OCT', 122.2, s=[1.0, 1.05], f=[50, 30])), (13.31, G('word', img=K('mpre_03'), pos='50% 12%', word='TO MY<br>SURPRISE', fs=230, color='var(--lime)', f=[60, 30]))], gap=.7)
place(G('title5', cut='assets/photos/cut/duo.png', bg=K('bern_16'), bgpos='50% 60%', x=800, y=66, h=1060, t1='Mourinho blamed', w='VINICIUS', t3='Then he became his coach'), t, t + 4.4); t += 4.5

CHS = []
def CH(n, title, img, acc='lime', d=2.7, pos='50% 30%'):
    global t
    CHS.append(round(t, 3)); place(dict(type='chapter', kicker=n, title=title, img=K(img), acc=acc, pos=pos), t, t + d); t += d + .1
# ================================================================ 1 · ALWAYS THE SAME ONE
CH('CHAPTER ONE', 'ALWAYS THE<br>SAME ONE', 'luz_11', pos='50% 60%')
B('A01', [(0, P('luz_20', 50, 40, (1.0, 1.1), slate='Lisbon · 17 February 2026 · 50′', acc='risk')), (1.49, M('LISS', 40.0)), (3.39, M('LISC', 46.46)), (4.82, M('INCA', 14.6)), (6.91, M('INCG', 117.5)), (8.57, P('luz_02', pan=[30, 75])), (10.67, M('INCD', 41.0)), (12.45, M('INCE', 50.32)),
          (13.95, P('pres_01', 50, 32, (1.0, 1.08), lt=['Gianluca Prestianni', 'Benfica'], acc='risk')), (16.76, P('vben_24', 60, 15, (1.0, 1.08))), (18.81, PP('pres_13', 'right', 30)), (20.47, M('INCG', 113.1))])
B('A02', [(0, M('INCI', 124.1)), (2.54, P('vben_01', 50, 47, (1.0, 1.08)))], gap=.25)
SB(FEB2, [(0, PP('mpre_01', 'right', 12, slate='José Mourinho · original audio'))], [[0, 2.4, '“In how many stadiums has this happened?'], [2.4, 6, LM % 'In how many' + '? In how many?”']], tail=.35)
B('A03', [(0, PP('vben_12', 'right', 40)), (1.72, M('INCH', 120.24)), (3.74, P('komp_06', 50, 12, (1.0, 1.08))), (6.59, V('KOM', 92.0, s=[1.0, 1.05], f=[50, 25], lt=['Vincent Kompany', 'Bayern Munich manager · 20 February 2026']))], gap=.2)
SB(KOM1, [(0, V('KOM', base=71.8, s=[1.0, 1.04], f=[50, 25])), (2.85, P('vja_35', 45, 40, (1.0, 1.08))), (5.55, V('KOM', base=71.8, s=[1.0, 1.04], f=[50, 25])), (8.65, V('KOM', base=72.45, s=[1.12, 1.15], f=[50, 22])), (10.1, P('km_lisbon', 45, 30, (1.0, 1.06)))],
   [[0, 2.85, '“[He] attacks the character of Vinícius Júnior'], [2.85, 5.55, 'by bringing in the type of celebration'], [5.55, 8.65, 'to discredit what Vinícius is doing in this moment.'], [8.65, 14, 'For me, in terms of leadership, it’s ' + LM % 'a huge mistake' + '.”']], tail=.35)
B('A04', [(0, P('komp_24', 50, 40, (1.0, 1.08))), (2.06, P('mcam_02', 55, 35, (1.0, 1.1), slate='Camp Nou · 2010', acc='barca')), (4.27, P('mpre_18', 50, 22, (1.0, 1.1), slate='Turin · 2018'))], gap=.2)
SB(KOM2, [(0, V('KOM', base=113.68, s=[1.0, 1.04], f=[50, 25])), (3.36, V('KOM', base=114.2, s=[1.12, 1.18], f=[50, 22]))],
   [[0, 3.36, '“In that moment, if ' + LM % 'someone was racist to Mourinho' + ','], [3.36, 6.2, 'I would have hoped that all of us would say: stop.'], [6.2, 10, LM % 'It doesn’t matter' + ', his celebration.”']], tail=.45)
B('A05', [(0, P('vsad_13', 50, 16, (1.0, 1.08)))], gap=.25)
SB(VIN, [(0, P('vsad_20', 50, 55, (1.0, 1.08), lt=['Vinícius Júnior', 'Press conference · April 2026 · original audio'])), (4.0, P('vsad_14', 50, 18, (1.0, 1.08))), (6.45, PP('vsad_21', 'right', 30, slate='Vinícius, talking about racism · March 2024')), (9.7, P('vsad_05', 50, 12, (1.0, 1.08)))],
   [[0, 4.0, '“We are famous, we have money,'], [4.0, 6.45, 'we can deal with this better.'], [6.45, 9.65, 'But poor people, Black people, who are everywhere,'], [9.65, 14, 'surely ' + LM % 'have it harder than we do' + '.”']], tail=.45)
B('A06', [(0, P('pres_23', 50, 4, (1.0, 1.08), slate='UEFA decision · 24 April 2026', acc='risk')), (1.8, G('number', n='6', kicker='Gianluca Prestianni · UEFA ban', acc='risk', cap='MATCHES, THREE OF THEM SUSPENDED', sub='For a homophobic insult', img=K('luz_16'), pos='50% 50%')),
          (7.66, G('word', img=K('vja_36'), pos='50% 35%', word='NOT<br>PROVEN', sub='UEFA, on the racist insult', fs=230, f=[60, 35])), (10.03, P('bern_01', 50, 45, (1.0, 1.1))), (11.5, G('cutout', cut='assets/photos/cut/mou_rm.png', bg=K('bern_02'), bgpos='50% 60%', x=1000, y=60, h=1200, big='JOSÉ<br>MOURINHO', by=320, bs=215, small='Real Madrid manager', sy=720, bt=.05, st=.4))], gap=.6)

# ================================================================ 2 · WHICH SIDE HE IS ON
CH('CHAPTER TWO', 'WHICH SIDE<br>HE IS ON', 'mreal_03', pos='50% 15%')
B('B01', [(0, M('TRAW', 16.05, slate='11 June 2026')), (1.83, M('BACF', 17.32)), (2.89, G('number', n='2032', kicker='Vinícius Júnior · renewed in August 2026', acc='lime', cap='THE YEAR HIS CONTRACT ENDS', img=K('vben_03'), pos='50% 12%')), (6.55, P('ria_01', 50, 50, (1.0, 1.1), slate='La Coruña · 12 August 2026', acc='sky')), (9.45, P('vja_39', 50, 22, (1.0, 1.1))),
          (12.18, V('CHW', 106.8, s=[1.0, 1.05], f=[30, 40], slate='El Chiringuito · August 2026')), (14.98, V('CHI', 60.1, s=[1.0, 1.04], f=[74, 40])), (16.6, P('vmou_18', 50, 18, (1.0, 1.1), slate='Lisbon · 17 February 2026', acc='risk'))], gap=.2)
SB(AGO1, [(0, V('CHI', base=68.82, s=[1.06, 1.1], f=[74, 40])), (2.12, V('CHI', base=68.98, s=[1.0, 1.05], f=[62, 30]))],
   [[0, 2.3, '“For me, the answer is very simple:'], [2.3, 4.0, LM % 'Prestianni was my player' + '.'], [4.0, 7, LM % 'Prestianni was my player' + '. Full stop.”']], tail=.45)
B('B02', [(0, G('word', img=K('st_aug_chir'), pos='70% 30%', word='THE FIRST<br>MOMENT', fs=200, f=[60, 35])), (1.7, P('vja_30', 50, 15, (1.0, 1.08))), (5.42, P('mbf_05', 50, 18, (1.0, 1.1))), (9.28, V('CHI', 102.0, s=[1.0, 1.05], f=[62, 30])), (12.19, M('TRAT', 54.2))], gap=.3)
SB(AGO2, [(0, V('CHI', base=89.2, s=[1.05, 1.1], f=[62, 28]))], [[0, 5, '“Now he knows ' + LM % 'which side I’m on' + '.”']], tail=.6)
B('B03', [(0, V('CHW', 110.2, s=[1.0, 1.05], f=[60, 40]))], gap=.2)
SB(AGO3, [(0, P('ria_10', 50, 50, (1.0, 1.08))), (2.3, M('V32G', 92.8)), (4.52, V('CHI', base=179.15, s=[1.0, 1.04], f=[62, 30])), (5.95, V('CHI', base=192.03, s=[1.1, 1.16], f=[62, 28]))],
   [[0, 1.75, '“But what sense does it make'], [1.75, 3.4, 'for a stadium to whistle'], [3.4, 5.95, LM % 'one of the best players in the world' + '? […]'], [5.95, 11, 'Why whistle him the first time he touches the ball?”']], tail=.4)
B('B04', [(0, G('exits', items=[dict(img=K('vsad_07'), pos='50% 15%', name='February', sub='What is wrong with him?', stamp='THE PLAYER', at=0, sd=1.6), dict(img=K('ria_17'), pos='50% 50%', name='August', sub='What is wrong with them?', stamp='THE STADIUM', at=3.29, sd=2.4)], ss=170, fs=62)), (6.92, P('ria_07', 50, 58, (1.0, 1.12))), (8.52, M('DEPW', 6.72)), (9.9, M('DEPA', 2.92))], gap=.1)

# ================================================================ 3 · TO MY SURPRISE
CH('CHAPTER THREE', 'TO MY<br>SURPRISE', 'mreal_09', pos='50% 12%')
B('C01', [(0, P('bern_10', 50, 60, (1.0, 1.08), slate='8 September 2026')), (1.45, G('number', n='2–1', kicker='Champions League', acc='lime', cap='REAL MADRID v INTER', img=K('bern_12'), pos='50% 60%')), (3.61, P('bern_32', 50, 72, (1.0, 1.08))), (6.71, P('vmou_17', 50, 12, (1.0, 1.08))), (8.35, P('mpre_14', 50, 24, (1.0, 1.1)))], gap=.25)
SB(SET1, [(0, V('SEP', base=38.36, s=[1.0, 1.03], f=[45, 30], lt=['José Mourinho', '8 September 2026'])), (2.26, V('SEP', base=42.98, s=[1.1, 1.16], f=[45, 27]))],
   [[0, 2.35, '“In Portugal there is a proverb. […]'], [2.35, 4.6, 'You only throw stones'], [4.6, 9, 'at ' + LM % 'the trees that bear fruit' + '.”']], tail=.4)
B('C02', [(0, M('V32A', 4.65)), (2.15, P('vsad_01', 50, 32, (1.0, 1.08))), (3.66, V('OCT', 100.1, s=[1.0, 1.04], f=[50, 30], slate='9 October 2026'))], gap=.2)
SB(OUT1, [(0, V('OCT', base=105.22, s=[1.0, 1.05], f=[50, 30], lt=['José Mourinho', '9 October 2026'])), (4.4, P('vmou_16', 50, 8, (1.0, 1.1))), (6.95, V('OCT', base=106.07, s=[1.0, 1.04], f=[50, 30])), (9.76, V('OCT', base=106.79, s=[1.14, 1.2], f=[50, 25]))],
   [[0, 2.65, '“What hurts me most'], [2.65, 6.9, 'is feeling the pain he feels.'], [6.95, 9.76, 'He is a guy who, ' + LM % 'to my surprise' + ','], [9.76, 14, 'is ' + LM % 'an extraordinary guy' + '.”']], tail=.5)
B('C03', [(0, G('word', img=K('st_oct_treat'), pos='50% 30%', word='THE SECOND<br>MOMENT', fs=200, f=[60, 35])), (2.98, G('cutout', cut='assets/photos/cut/mou_ben.png', bg=K('luz_11'), bgpos='50% 60%', x=880, y=40, h=1180, big='THE OTHER<br>BENCH', by=330, bs=200, bt=.1)), (5.35, P('vmou_15', 50, 22, (1.0, 1.08))), (7.64, V('OCT', 119.0, s=[1.0, 1.05], f=[50, 30])), (10.39, M('BACU', 65.52)), (12.44, M('BACP', 67.75)), (14.13, P('mreal_12', 50, 7, (1.0, 1.12)))])
B('C04', [(0, P('bern2_30', 50, 60, (1.0, 1.08), slate='Real Madrid v Villarreal · 10 October 2026', acc='gold')), (1.96, M('HAIR', 6.22, z=(1.1, 1.18), f=(45, 60))), (3.5, M('HAIM', 10.22)), (4.45, P('vja_00', 50, 30, (1.0, 1.08))), (6.27, G('word', img=K('vmou_23'), pos='60% 30%', word='RED CARD', fs=230, color='var(--risk)', f=[60, 30])), (7.57, G('number', n='4', kicker='Suspension', acc='risk', cap='MATCHES OUT', sub='Sevilla, Barcelona, Racing and Valencia', img=K('vjb_33'), pos='50% 20%')),
          (9.59, V('OC8', 300.0, s=[1.0, 1.02], f=[50, 30])), (10.7, M('V32L', 80.34)), (12.6, G('number', n='511', kicker='Vinícius in Spain · as put to Mourinho', acc='risk', cap='FOULS SUFFERED', img=K('vben_05'), pos='50% 30%'))], gap=.3)
SB(OUT2, [(0, V('OC8', base=310.2, s=[1.0, 1.02], f=[50, 30], lt=['José Mourinho', '17 October 2026'])), (2.49, V('OC8', base=311.62, s=[1.1, 1.13], f=[50, 28])), (4.35, M('V32K', 181.42)), (6.7, V('OC8', base=313.07, s=[1.0, 1.01], f=[50, 30])), (7.64, V('OC8', base=315.29, s=[1.1, 1.12], f=[50, 28])), (9.0, V('OC8', base=316.36, s=[1.0, 1.02], f=[50, 30])), (11.0, P('vjb_32', 50, 45, (1.0, 1.08))),
          (13.23, V('OC8', base=317.88, s=[1.1, 1.13], f=[50, 28])), (15.8, M('V32E', 174.22)), (17.45, V('OC8', base=318.3, s=[1.0, 1.02], f=[50, 30])), (18.54, V('OC8', base=318.92, s=[1.12, 1.18], f=[50, 27]))],
   [[0, 2.49, '“If I were him,'], [2.49, 4.35, LM % 'I probably wouldn’t be here' + '.'], [4.35, 7.64, 'Probably, last summer,'], [7.64, 9.0, 'I would have forced'], [9.0, 13.23, 'a move to a competition, to a country,'], [13.23, 15.8, 'to a group of clubs, of stadiums,'], [15.8, 23, 'of ' + LM % 'opponents who respect him' + '.”']], tail=.5)
B('C05', [(0, G('word', img=K('st_oct_8min'), pos='50% 30%', word='THE THIRD<br>MOMENT', fs=200, f=[60, 35])), (1.62, TQ('mbf_17', '“It happens in so many stadiums, *always with the same one.”*', 'José Mourinho', 'Benfica · February 2026', dur=2.6, pos='50% 40%', f=[60, 40], fs=80)), (6.49, TQ('mreal_22', '“I would have forced a move to […] stadiums, *opponents who respect him.”*', 'José Mourinho', 'Real Madrid · October 2026', dur=2.8, pos='50% 10%', f=[60, 25], fs=80)), (11.59, P('vmou_01', 50, 17, (1.0, 1.1)))], gap=.55)

# ================================================================ 4 · EIGHT OUT OF EIGHT
CH('CHAPTER FOUR', 'EIGHT OUT<br>OF EIGHT', 'diom_08', pos='50% 20%')
B('D01', [(0, V('SEP', 86.0, s=[1.0, 1.05], f=[50, 30])), (2.85, M('BACB', 63.22)), (4.06, M('CLAG', 105.3, slate='Barcelona v Real Madrid · La Liga', acc='barca')), (6.64, M('CLAF', 189.5)), (8.64, G('cutout', cut='assets/photos/cut/diom.png', bg=K('bern_07'), bgpos='50% 40%', x=1010, y=50, h=1500, big='YAN<br>DIOMANDE', by=320, bs=210, bt=.05)), (11.19, M('ARSC', 7.98)),
          (12.74, P('diom_16', 50, 20, (1.0, 1.1), slate='Arsenal 2–4 Real Madrid · 9 December 2026', acc='risk')), (15.0, M('ARSH', 68.37)), (16.2, P('vbe_00', 55, 30, (1.0, 1.14)))], gap=.3)
SB(DEZ1, [(0, M('DIOA', 0.0, slate='Question to Mourinho · 9 December 2026')), (2.87, P('vmou_20', 62, 45, (1.0, 1.12))), (6.55, P('mreal_16', 50, 10, (1.0, 1.08), lt=['José Mourinho', '9 December 2026']))],
   [[0, 2.95, '— Do you understand why Madrid fans think'], [2.95, 4.4, 'that without Vinícius'], [4.4, 6.55, 'Real Madrid are ' + LM % 'much better' + ' than with him?'], [6.55, 12, '“No, no. ' + LM % 'I don’t think so' + '.”']], tail=.45)
B('D02', [(0, P('vmou_10', 50, 30, (1.0, 1.08))), (1.51, G('nums', cut='assets/photos/cut/vini_white.png', bg=K('bern_05'), bgpos='50% 60%', x=1060, y=70, h=1240, items=[[.1, '17', 'games with him in the starting eleven', 'With Vinícius'], [4.99, '13', 'wins, one draw, three defeats', 'With Vinícius']], src='Opta, via Goal · until 20 December 2026')),
          (9.29, G('number', n='8/8', kicker='Without Vinícius in the starting eleven', acc='lime', cap='GAMES WON', img=K('diom_05'), pos='50% 8%', src='Opta, via Goal · until 20 December 2026'))], gap=.5)
B('D03', [(0, M('TRAT', 56.9)), (2.35, M('BACT', 4.05))], gap=.2)
SB(DEZ2, [(0, V('DOS', base=129.1, s=[1.0, 1.04], f=[35, 30], lt=['José Mourinho', '12 December 2026'])), (2.56, V('DOS', base=133.75, s=[1.12, 1.18], f=[35, 27]))],
   [[0, 2.56, '“He’s not playing because I want to do him a favour. […]'], [2.56, 6, 'He’s playing because ' + LM % 'he deserves to play' + '.”']], tail=.45)
B('D04', [(0, M('OSAC', 130.0, slate='Real Madrid 5–0 Osasuna · 13 December 2026')), (2.01, M('OSAS', 137.58)), (4.88, M('OSAB', 140.67)), (7.76, M('DEPR', 171.65)), (8.82, P('vsad_23', 50, 47, (1.0, 1.08))), (10.1, P('ria_09', 50, 70, (1.0, 1.1), slate='20 December 2026', acc='sky'))])
B('D05', [(0, P('ria_18', 50, 50, (1.0, 1.1))), (3.61, P('rz_cry', 47, 30, (1.0, 1.12))), (6.61, V('CHI', 186.6, s=[1.0, 1.06], f=[62, 30], slate='August 2026')), (10.73, G('statement2', img=K('mreal_19'), lines=['His own team sheet', LM % 'gave them the words.'], gap=1.5, pos='50% 15%'))], gap=.55)

# ================================================================ 5 · WHO KNOWS THIS VINICIUS
CH('CHAPTER FIVE', 'WHO KNOWS<br>THIS VINÍCIUS', 'vsad_09', pos='50% 25%')
B('E01', [(0, G('split', limg=K('mbf_19'), lpos='50% 25%', lk='DID HE CHANGE', lt='HIS MIND?', lacc='risk', rimg=K('mreal_05'), rpos='50% 10%', rk='OR ONLY', rt='HIS SHIRT?', racc='lime', fs=150, ty=820)), (4.17, V('CHI', 76.6, s=[1.0, 1.04], f=[62, 30])), (7.4, V('CHI', 79.83, s=[1.12, 1.16], f=[62, 27])), (10.08, P('mreal_13', 50, 12, (1.0, 1.08))), (13.11, V('OCT', 124.35, s=[1.1, 1.13], f=[50, 27])),
          (14.54, P('mreal_23', 50, 8, (1.0, 1.08))), (16.59, V('HEA', 5.4, s=[1.05, 1.1], f=[50, 28]))], gap=.4)
B('E02', [(0, P('bern2_27', 50, 45, (1.0, 1.08))), (2.46, G('number', n='€130M', kicker='COPE radio · as reported', acc='risk', cap='IN JANUARY', img=K('vmou_21'), pos='50% 12%')), (8.18, P('vmou_22', 50, 5, (1.0, 1.08))), (11.76, V('HEA', 46.3, s=[1.0, 1.05], f=[50, 30], slate='20 December 2026'))], gap=.2)
SB(DEZ4, [(0, V('HEA', base=57.48, s=[1.0, 1.05], f=[50, 30])), (3.9, M('V32F', 32.88)), (5.95, M('V32T', 35.24)), (7.55, V('HEA', base=57.5, s=[1.0, 1.03], f=[50, 30])), (10.12, V('HEA', base=57.7, s=[1.14, 1.2], f=[50, 25]))],
   [[0, 3.9, '“When things ' + LM % 'really get tight' + ','], [3.9, 7.55, 'when you have Champions League knockout ties,'], [7.55, 10.12, 'live or die,'], [10.12, 16, LM % 'I believe we will have him' + '.”']], tail=.5)
B('E03', [(0, V('SEP', 89.0, s=[1.0, 1.04], f=[50, 30])), (1.91, P('bern2_29', 50, 60, (1.0, 1.1), slate='Bernabéu · 25 February 2026')), (4.81, G('number', n='0–1', kicker='Real Madrid v Benfica · second leg', acc='risk', cap='BENFICA SCORE FIRST', img=K('bern_02'), pos='50% 60%')), (7.39, M('BERS', 61.42)), (10.15, M('BERC', 51.46)), (11.57, P('vben_17', 50, 15, (1.0, 1.08))), (12.95, P('mbf_07', 50, 18, (1.0, 1.16))), (16.59, V('SEP', 92.0, s=[1.0, 1.05], f=[50, 30], slate='September 2026'))], gap=.2)
SB(SET2, [(0, V('SEP', base=98.72, s=[1.0, 1.04], f=[50, 30])), (3.0, M('BERL', 64.75)), (5.9, V('SEP', base=98.72, s=[1.0, 1.05], f=[50, 30])), (9.6, V('SEP', base=98.72, s=[1.14, 1.2], f=[52, 26]))],
   [[0, 2.4, '“Last season, against Benfica,'], [2.4, 6.3, 'the Bernabéu was scared,'], [6.3, 9.6, 'and ' + LM % 'he finished the tie on his own' + '.'], [9.6, 14, '“' + LM % 'That Vinícius' + ' is going to arrive.”']], tail=.45)
B('E04', [(0, P('vben_14', 50, 20, (1.0, 1.1)))], gap=.4)
B('E05', [(0, M('INCH', 122.25)), (1.7, M('INCG', 115.2)), (3.19, P('vmou_04', 50, 5, (1.0, 1.08)))], gap=.75)
SB(FEB1, [(0, P('vsad_17', 50, 55, (1.0, 1.07), bw=1)), (4.75, P('mbf_20', 50, 18, (1.0, 1.1)))], [[0, 1.95, '“The only thing I say is'], [1.95, 4.75, 'that it happens in so many stadiums,'], [4.75, 6.75, LM % 'always with the same one' + '.'], [6.75, 10, 'Something isn’t right.”']], tail=1.0)
place(dict(type='end'), t, t + 10); t += 10

# ---- crowd from the stands (fan recording) low under the goals, never under a real soundbite
def crowd(at, d, off):
    f = f'assets/vo/crowd_{off}_{d}.wav'
    if not os.path.exists(f): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(off), '-t', str(d), '-i', '../haaland-madrid/assets/real/fan_ber25.mp4', '-vn', '-af', f'highpass=f=150,lowpass=f=6500,volume=-9dB,afade=t=in:d=0.12,afade=t=out:st={d - .7:.2f}:d=0.7', '-ar', '48000', '-ac', '2', f], check=True)
    audio.append(dict(f=f, at=round(at, 3), kind='amb'))
_nat = [(e['at'], e['at'] + wavdur(e['f'])) for e in audio if e['kind'] == 'nat']; _off = [5.6, 10.2, 12.0, 15.6, 19.3, 6.0, 9.0, 21.6, 7.2, 13.4]; _n = 0; _run = None
for s in shots + [dict(a=1e9, b=1e9, type='x')]:   # one crowd bed per run of goal / dance clips over narration
    g = s['type'] == 'video' and any(s.get('_k', '').startswith(p) for p in ('LIS', 'INCA', 'INCB', 'INCC', 'BER', 'OSA', 'ARSC', 'HAI')) and not any(a < s['b'] and s['a'] < b for a, b in _nat)
    if g: _run = [_run[0], s['b']] if _run and s['a'] - _run[1] < .05 else [s['a'], s['b']]
    elif _run: crowd(_run[0] - .1, round(_run[1] - _run[0] + .7, 2), _off[_n % 10]); _n += 1; _run = None
# ---- light sound design: sub hit on titles, air on graphic cards, short hit on stamps
for s in shots:
    ty = s['type']; fx = lambda f, at: audio.append(dict(f=f'assets/sfx/{f}.wav', at=round(max(0, at), 3), kind='sfx'))
    if ty == 'chapter': fx('boom', s['a'] + .05)
    if ty == 'title4': fx('boom', s['a'] + .7); fx('whoosh', s['a'] - .1)
    if ty in ('number', 'cutout', 'word', 'nums', 'doors', 'split'): fx('whoosh', s['a'] - .15)
    if ty == 'nums': [fx('hit', s['a'] + x[0]) for x in s['items']]
    if ty == 'exits': [fx('hit', s['a'] + x['at'] + x['sd']) for x in s['items'][:1] + ([] if s['items'][0]['stamp'] == 'FREE' else s['items'][1:])]
    if ty == 'offers': [fx('hit', s['a'] + x['at'] + .25) for x in s['items']]
    if ty == 'games': [fx('hit', s['a'] + x) for x in s['at']]
json.dump(dict(T0=0, END=round(t, 3), shots=shots), open('build/timeline.json', 'w'))
open('timeline.js', 'w').write('window.TL = ' + json.dumps(dict(T0=0, END=round(t, 3), shots=shots)) + ';')
json.dump(dict(END=round(t, 3), events=audio, chapters=CHS), open('build/audio.json', 'w'), indent=0)
import re
imgs = re.findall(r'"((?:assets/pin|assets/photos)/[^"]+\.(?:jpg|png))"', json.dumps(shots))
miss = [i for i in set(imgs) if not os.path.exists(i)]
main = [s['b'] - s['a'] for s in shots[:-1]]
print('shots', len(shots), 'end', round(t, 1), 'avg', round(sum(main) / len(main), 2), 'chapters', CHS)
print('repeats:', {i: imgs.count(i) for i in set(imgs) if imgs.count(i) > 1}, '\nmissing:', miss)
