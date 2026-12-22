#!/usr/bin/env python3
"""'Real Madrid Said Haaland Would Sit on the Bench... Now They Want Him' — FULL FILM -> timeline.js + build/audio.json"""
import json, os, subprocess, hashlib, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
DUR = json.load(open('assets/vo/durations.json'))
R = 'assets/real/'
SRC = {'F22': R + 'flo_2022.mp4', 'IVA': R + 'flo_ivan.mp4', 'ESP': R + 'espn_dec.mp4', 'ROM': R + 'rio_22.mp4', 'A22': R + 'anc_as22.mp4', 'ANA': R + 'anc_surp.mp4', 'JOS': R + 'jos_pres.mp4', 'JO2': R + 'jos_pres.mp4',
       'F26': R + 'flo_26.mp4', 'F2W': R + 'flo_26.mp4', 'RIQ': R + 'riq_dec.mp4', 'RIW': R + 'riq_dec.mp4', 'TSP': R + 'talk_jun.mp4', 'H25': R + 'haa_hayters.mp4', 'SKY': R + 'sky_dec.mp4', 'BYE': R + 'benz_bye.mp4', 'PRO': R + 'riq_prom.mp4'}
# crops keep logos, tickers, burned subtitles and name tags out of frame
CROP = {'IVA': '1920:1080:0:0', 'ESP': '1290:726:320:0', 'ROM': '860:484:52:564', 'ANA': '1100:619:450:36', 'JOS': '1100:619:450:150', 'JO2': '1300:731:0:205', 'F26': '1400:788:490:70', 'F2W': '900:506:1010:190',
        'RIQ': '1160:652:100:66', 'RIW': '1150:646:80:68', 'TSP': '1440:810:250:0', 'SKY': '1240:698:560:0', 'BYE': '1500:844:150:12', 'PRO': '1920:1080:0:0'}
SCALE = {}
# ---- match footage (goals), muted, never more than 3 s per take: club highlights (TV) and fans' own videos (CAM). Crops keep the score bug and channel badges out.
TV = {'BAR': 'tv_bar26', 'RMA': 'tv_rma25', 'BER': 'tv_ber25', 'ETI': 'tv_eti26', 'LEI': 'tv_7x0', 'FOU': 'tv_4x0', 'BVB': 'tv_bvb', 'CAM': 'fan_camp1'}
CLIPS = {'BARN': ('1720:968:200:112', 76.9, 78.46), 'BARH': ('1500:844:120:0', 84.3, 88.7), 'BARK': ('1720:968:200:112', 78.58, 80.3),
         'RMAR': ('1920:1080:0:0', 12.5, 17.45), 'RMAC': ('1720:968:200:112', 10.64, 11.95), 'RMAP': ('1400:788:350:112', 72.2, 77.4), 'RMAQ': ('1920:1080:0:0', 78.0, 81.9), 'RMAG': ('1500:844:300:0', 0.0, 3.1), 'RMAH': ('1400:788:300:50', 114.95, 116.4),
         'BERP': ('1920:1080:0:0', 68.1, 71.0), 'BERC': ('1720:968:200:112', 66.02, 68.0), 'ETIV': ('1720:968:100:112', 34.58, 38.5), 'ETIL': ('1920:1080:0:0', 61.3, 65.2), 'ETIU': ('1520:855:300:0', 115.4, 117.08),
         'LEIR': ('1720:968:200:112', 24.9, 26.5), 'LEIN': ('1720:968:200:112', 62.44, 64.3), 'FOUR': ('1536:864:60:170', 0.0, 2.6),
         'BVBS': ('1500:844:300:20', 46.2, 49.9), 'BVBN': ('1500:844:100:20', 195.0, 199.0), 'BVBA': ('1500:844:150:20', 157.66, 159.0), 'BVBX': ('1500:844:300:20', 70.2, 73.1), 'BVBE': ('1500:844:100:20', 234.12, 237.3), 'BVBO': ('1500:844:300:20', 237.95, 243.9),
         'CAMH': ('1080:608:100:110', 283.2, 287.0), 'CAMR': ('1080:608:100:110', 288.0, 295.5)}
SHARP = {'ROM': ',unsharp=5:5:0.8', 'IVA': ',eq=contrast=1.04:saturation=.95', 'F2W': ',unsharp=5:5:0.6'}
OK = {'IVA': [(111.12, 117.96), (120.44, 124.16), (124.24, 126.76), (139.24, 146.9), (257.9, 271.0), (281.7, 306.8)], 'ESP': [(24.0, 95.0)], 'ROM': [(100.0, 124.0)], 'ANA': [(10.0, 35.0), (45.5, 67.8)],
      'JOS': [(96.3, 111.18), (117.8, 126.0)], 'JO2': [(94.1, 96.2)], 'F26': [(214.0, 218.12), (218.2, 223.8), (223.92, 229.6), (229.75, 234.3), (234.4, 238.58), (238.65, 242.4), (242.48, 244.72), (244.76, 248.84)], 'F2W': [(248.9, 255.8)],
      'RIQ': [(1190.25, 1205.1), (1205.2, 1214.64), (1214.72, 1233.4)], 'RIW': [(1186.96, 1190.16)], 'TSP': [(318.0, 333.92), (334.0, 335.76), (335.84, 350.0)], 'SKY': [(270.0, 277.6), (282.52, 303.0)],
      'BYE': [(10.1, 13.3), (18.16, 21.56), (21.64, 26.24), (26.32, 29.9), (29.96, 36.96), (37.04, 42.3), (42.4, 53.3), (56.5, 58.6), (63.1, 69.6), (78.2, 80.1), (83.64, 88.4)], 'PRO': [(27.3, 29.56), (29.66, 33.4), (33.5, 36.3), (36.42, 39.02), (39.14, 41.2), (41.3, 43.9), (44.02, 46.08), (49.94, 54.4)]}
BANNED = ['A22', 'H25', 'F22']   # UEFA backdrop (audio only) / unusable picture
SAMEFILE = {'JO2': 'JOS', 'F2W': 'F26', 'RIW': 'RIQ'}
for _k, (_c, _a, _b) in CLIPS.items(): SRC[_k] = R + TV[_k[:3]] + '.mp4'; CROP[_k] = _c; OK[_k] = [(_a, _b)]; SAMEFILE[_k] = _k[:3]
shots, audio, used = [], [], set(); t = 0.0
def seq(src, ss, d):
    assert src not in CLIPS or d <= 3.0, f'{src}: match footage longer than 3 s ({d:.2f})'
    r = 25 if src in CLIPS else 30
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
    if 'vsrc' in p: p['seq'], p['n'] = seq(p.pop('vsrc'), p.pop('ss'), b - a)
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
def V(src, ss=0, **k): return dict(type='video', vsrc=src, ss=ss, **(dict(r=25) if src in CLIPS else {}), **k)
M = lambda src, ss, z=(1.0, 1.05), f=(50, 45), **k: V(src, ss, s=list(z), f=list(f), **k)   # match clip
def TQ(img, text, who, src, **k): return dict(type='tquote', img=img if '/' in img else K(img), text=text, who=who, src=src, **k)
LM = '<span style="color:var(--lime)">%s</span>'
def cut(name, src, segs, fi=.04, fo=.12, gap=.3):
    """segs = [(start, end), ...] joined with a short pause; level matched to the narration"""
    out = f'assets/vo/{name}.wav'; tag = json.dumps([src, segs, fi, fo, gap, 2]); meta = out + '.json'
    if os.path.exists(out) and os.path.exists(meta) and open(meta).read() == tag: return out
    xs = []
    for a, b in segs:
        x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(round(b - a, 3)), '-i', SRC[src], '-vn', '-ac', '1', '-ar', '48000', '-af', 'highpass=f=80', '-f', 'f32le', '-']), dtype=np.float32).copy()
        n = int(fi * 48000); m = int(fo * 48000); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m); xs += [x, np.zeros(int(gap * 48000), np.float32)]
    x = np.concatenate(xs[:-1]); fr = np.sqrt(np.mean(x[:len(x) // 960 * 960].reshape(-1, 960) ** 2, 1)); act = fr[fr > fr.max() * .12]
    x = np.tanh(x * (10 ** (-19.5 / 20) / np.sqrt(np.mean(act ** 2))) * 1.0) ; x = np.clip(x, -.95, .95)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', '48000', '-ac', '1', '-i', '-', '-ac', '2', out], input=x.astype(np.float32).tobytes(), check=True); open(meta, 'w').write(tag); return out
# ---------------------------------------------------------------- real soundbites (all checked with local Whisper + envelope)
FLO22B = cut('FLO22B', 'F22', [(1224.66, 1227.84)])
ESP1 = cut('ESP1', 'ESP', [(32.60, 37.50), (42.06, 48.68)], gap=.2); ESP2 = cut('ESP2', 'ESP', [(59.97, 71.24)])
ROM22 = cut('ROM22', 'ROM', [(112.22, 119.10)])
ANC22 = cut('ANC22', 'A22', [(40.62, 44.72)]); ANCA = cut('ANCA', 'ANA', [(11.88, 14.56)]); ANCB = cut('ANCB', 'ANA', [(45.70, 50.18)])
JOS23 = cut('JOS23', 'JOS', [(101.75, 105.05), (108.02, 111.12)], gap=.22)
FLO26 = cut('FLO26', 'F26', [(236.02, 237.96), (244.02, 251.80)], gap=.3)
RIQ26 = cut('RIQ26', 'RIQ', [(1211.24, 1219.88)])
TALK = cut('TALK', 'TSP', [(327.98, 334.46)]); HAA25 = cut('HAA25', 'H25', [(347.74, 351.55)]); SKYO = cut('SKYO', 'SKY', [(290.36, 298.92)])

# ================================================================ THE NEWS
SB(FLO22B, [(0, P('fs_02', 64, 40, (1.04, 1.1), lt=['Florentino Pérez', 'El Chiringuito · 15 June 2022 · original audio'])), (1.6, M('RMAR', 14.55, slate='Man City v Real Madrid · February 2025', acc='sky'))],
   [[0, 1.6, '“We are not going to bring Haaland here'], [1.6, 6, '“We are not going to bring Haaland here ' + LM % 'to sit on the bench' + '.”']], tail=.52)
B('O01', [(0, V('IVA', 112.0, s=[1.0, 1.05], f=[52, 40])), (3.88, V('IVA', 139.3, s=[1.0, 1.04], f=[60, 40], slate='June 2022')), (6.0, M('BERP', 68.9, lt=['Erling Haaland', 'Real Madrid 1–2 Man City · December 2025'])), (8.1, M('BARH', 85.2, slate='Barcelona v Man City · December 2026', acc='barca')),
          (10.03, V('IVA', 124.3, s=[1.0, 1.03], f=[52, 40], bw=1))])
B('O02', [(0, M('BARN', 76.94)), (1.48, G('cutout', cut='assets/photos/cut/flo.png', bg=K('bern2_27'), bgpos='50% 60%', x=930, y=60, h=1180, big='REAL MADRID<br>WANT HIM', by=330, bs=165, small='As reported in Spain this week', sy=650, ss=52, bt=.05, st=.4)),
          (4.0, G('exits', items=[dict(img=K('h26_27'), pos='50% 0%', name='Erling Haaland', sub='Manchester City', stamp='1ST', at=.9, sd=1.6), dict(img=K('oli_16'), pos='50% 30%', name='Michael Olise', sub='Bayern Munich', stamp='2ND', at=6.75, sd=.45)], ss=230, fs=62, slate='Carlos Carpio · as reported, 22 December 2026')),
          (12.77, G('number', n='€300M+', kicker='Fabrizio Romano · the whole operation', acc='risk', cap='FEE AND WAGES', sub='Estimate reported on 21 December 2026', img=K('h26b_14'), pos='50% 20%')),
          (17.82, G('number', n='€60M', kicker='Release clause · Borussia Dortmund', acc='lime', cap='SUMMER 2022', img=K('hbvb2_07'), pos='52% 40%'))])
SB(ESP1, [(0, V('ESP', base=32.60, s=[1.0, 1.05], f=[50, 35], lt=['Alex Kirkland', 'ESPN FC · December 2026'])), (2.1, M('CAMH', 285.0, crest='bar', crests=120)), (3.5, M('BERC', 66.1, crest='rma', crests=120)), (5.1, V('ESP', base=36.96, s=[1.1, 1.15], f=[50, 33])), (6.3, P('mba26_09', 50, 41, (1.0, 1.08))), (8.4, V('ESP', base=36.96, s=[1.0, 1.05], f=[50, 35]))],
   [[0, 1.75, '“Where’s he going to go if he leaves City?'], [1.75, 3.45, 'It’s going to be a Barcelona,'], [3.45, 5.1, 'it’s going to be ' + LM % 'a Real Madrid' + '. […]'], [5.1, 9.0, 'Mbappé makes it difficult, if not impossible,'], [9.0, 12, 'although ' + LM % 'that’s never stopped Florentino Pérez' + '.”']], tail=.35)
B('O03', [(0, G('word', img=K('h26b_17'), pos='50% 20%', word='NO DEAL', sub='Romano: nobody is negotiating today.', f=[60, 25])), (4.29, P('eti_10', 50, 45, (1.0, 1.1))), (7.03, P('flo_21', 40, 18, (1.0, 1.08))), (9.6, P('rm24_03', 50, 60, (1.0, 1.12))), (11.43, M('BVBN', 195.0)), (13.33, M('BVBA', 157.66)),
          (14.66, V('IVA', 282.0, s=[1.0, 1.05], f=[55, 40])), (18.9, G('number', n='12', kicker='June 2022 – June 2023', acc='lime', cap='MONTHS', img=K('h26b_11'), pos='50% 10%'))], gap=.55)
place(G('title4', cut='assets/photos/cut/haa_clap.png', bg=K('bern_16'), bgpos='50% 60%', x=705, y=30, h=1190, t1='Real Madrid said he’d', t1s=72, wa='SIT ON', wb='THE BENCH', t3='Now they want him', t3pre='', cx=50), t, t + 4.4); t += 4.5

CHS = []
def CH(n, title, img, acc='lime', d=2.7, pos='50% 30%'):
    global t
    CHS.append(round(t, 3)); place(dict(type='chapter', kicker=n, title=title, img=K(img), acc=acc, pos=pos), t, t + d); t += d + .1

# ================================================================ 1 · WHY HE SAID NO
CH('CHAPTER ONE', 'WHY HE<br>SAID NO', 'flo_08', pos='50% 62%')
B('A01', [(0, P('hbvb_15', pan=[62, 98], slate='March 2022', acc='gold')), (3.41, M('BVBS', 46.22)), (5.05, M('BVBX', 70.7)), (6.68, P('hbvb_20', 50, 70, (1.0, 1.1))), (8.9, M('BVBO', 238.0)), (11.27, V('ROM', 108.0, s=[1.0, 1.05], f=[48, 40], lt=['Fabrizio Romano', 'Rio Ferdinand Presents · March 2022']))])
SB(ROM22, [(0, V('ROM', base=112.22, s=[1.0, 1.05], f=[48, 40])), (2.0, P('bern_06', 50, 78, (1.0, 1.1))), (3.45, P('mba26_38', 50, 62, (1.0, 1.08))), (5.3, V('ROM', base=112.22, s=[1.1, 1.15], f=[48, 38]))],
   [[0, 1.9, '“For sure they want Erling Haaland,'], [1.9, 3.4, 'but also ' + LM % 'Real Madrid want him' + ','], [3.4, 5.3, 'even if they’re going for Kylian Mbappé,'], [5.3, 9, LM % 'they also want Erling Haaland' + '.”']], tail=.3)
B('A02', [(0, P('flo_03', 50, 45, (1.0, 1.1))), (2.22, P('h26_13', 60, 14, (1.0, 1.1)))], gap=.25)
SB(ESP2, [(0, V('ESP', base=59.97, s=[1.0, 1.05], f=[50, 35])), (3.6, G('split', limg=K('campa_10'), lpos='50% 60%', lk='HE SPOKE TO', lt='BARCELONA', lacc='gold', rimg=K('bern_01'), rpos='50% 45%', rk='AND TO', rt='REAL MADRID', racc='lime', fs=120, ty=820)), (7.1, V('ESP', base=59.97, s=[1.1, 1.16], f=[50, 33]))],
   [[0, 3.6, '“We know that before Haaland went to City,'], [7.1, 9.0, '“His camp were ' + LM % 'in both cities' + ','], [9.0, 12, 'talking to the clubs about a potential move.”']], tail=.3)
B('A03', [(0, P('ben22_12', 50, 10, (1.0, 1.08))), (2.38, G('cutout', cut='assets/photos/cut/benz_medal.png', bg=K('bern_02'), bgpos='50% 60%', x=940, y=40, h=1330, big='KARIM<br>BENZEMA', by=290, bs=220, small='34 years old', sy=700)),
          (6.81, P('anc_01', 50, 7, (1.0, 1.08), lt=['Carlo Ancelotti', 'Real Madrid manager · April 2022'])), (9.6, M('BVBE', 234.14)), (10.8, M('BVBO', 240.7)), (11.76, P('bern2_29', 50, 72, (1.0, 1.14))), (13.14, G('split', limg=K('ben22_39'), lpos='50% 25%', lk='REAL MADRID', lt='BENZEMA', lacc='lime', rimg=K('hbvb2_13'), rpos='40% 30%', rk='DORTMUND', rt='HAALAND', racc='gold', fs=110, ty=850)),
          (14.83, P('hbvb_19', 50, 6, (1.0, 1.08))), (17.27, P('anc_21', 50, 28, (1.0, 1.1)))], gap=.2)
SB(ANC22, [(0, P('anc_14', 50, 20, (1.0, 1.1), slate='Carlo Ancelotti · audio, April 2022'))], [[0, 1.7, '“No, no, no.'], [1.7, 6, 'I’m sorry, ' + LM % 'I can’t answer that' + '.”']], tail=.35)
B('A04', [(0, PP('alf1_00', 'right', 40, lt=['Alf-Inge Haaland', 'With Erling as a baby'])), (2.69, P('h26b_36', 45, 4, (1.0, 1.08))), (5.72, M('LEIN', 62.82))], gap=.2)
B('A05', [(0, G('split', limg=K('etin_01'), lpos='50% 70%', lk='MANCHESTER CITY', lt='10', lacc='sky', rimg=K('ben22_06'), rpos='50% 20%', rk='REAL MADRID', rt='5 OR 6', racc='lime', fs=330, ty=560, band='“WHO NEEDS A NINE?” · ALF-INGE HAALAND, VIAPLAY, 2022'))])
B('A06', [(0, PP('h26b_04', 'right', 15)), (2.0, P('ben22_05', pan=[34, 3])), (5.14, G('number', n='44', kicker='Karim Benzema · 2021–22', acc='lime', cap='GOALS', img=K('ben22_08'), pos='50% 30%')), (7.64, P('benb_05', 50, 6, (1.0, 1.1), slate='Ballon d’Or · October 2022', acc='gold')), (10.51, V('IVA', 258.2, s=[1.0, 1.05], f=[68, 40])), (14.09, P('h26b_18', 50, 30, (1.0, 1.08)))])
B('A07', [(0, TQ('htro_20', '“Look at Karim Benzema at Real Madrid. He’s 34 now, and suddenly *he’s developed into an even better player.”*', 'Erling Haaland', 'FourFourTwo · 2022', dur=6.6, pos='58% 30%', f=[60, 30], fs=74))], gap=.5)

# ================================================================ 2 · TWELVE MONTHS
CH('CHAPTER TWO', 'TWELVE<br>MONTHS', 'bek_01', pos='50% 20%')
B('B01', [(0, G('word', img=K('ben22_30'), pos='50% 30%', word='34', fs=460, f=[60, 35])), (4.74, G('number', n='4 JUNE', kicker='Real Madrid · official statement', acc='risk', cap='2023', sub='Less than a year after “the best striker in the world”', img=K('bek_22'), pos='50% 12%')),
          (9.35, V('BYE', 18.2, s=[1.0, 1.05], f=[50, 25])), (12.0, P('bek_13', 50, 32, (1.0, 1.1), slate='Al-Ittihad · Saudi Arabia', acc='gold')), (14.01, G('number', n='€0', kicker='Transfer fee', acc='risk', cap='FOR REAL MADRID', img=K('benb_08'), pos='50% 20%')), (15.75, V('BYE', 21.7, s=[1.04, 1.1], f=[50, 30]))], gap=.2)
SB(ANCA, [(0, V('ANA', base=11.05, s=[1.0, 1.05], f=[50, 30], lt=['Carlo Ancelotti', '4 June 2023']))], [[0, 6, '“It was ' + LM % 'a surprise for everyone' + '.”']], tail=.3)
B('B02', [(0, V('ANA', 24.0, s=[1.12, 1.17], f=[50, 28], bw=1))], gap=.2)
SB(ANCB, [(0, V('ANA', base=45.70, s=[1.0, 1.05], f=[50, 30]))], [[0, 2.5, '“What we’re looking for is ' + LM % 'a striker who scores goals' + ','], [2.5, 6, 'who can link up well with the others.”']], tail=.35)
B('B02b', [(0, P('htro_17', 50, 4, (1.0, 1.1), slate='Istanbul · 10 June 2023', acc='sky')), (3.0, P('htro_12', 50, 2, (1.0, 1.08))), (5.81, M('LEIR', 24.9)), (7.4, G('number', n='52', kicker='Erling Haaland · first season at City', acc='sky', cap='GOALS', sub='2022–23, all competitions', img=K('h26b_10'), pos='50% 12%')), (9.81, P('mtre_13', 50, 40, (1.0, 1.12))), (13.3, M('FOUR', 0.1)),
          (15.3, G('number', n='4–0', kicker='Man City v Real Madrid · semi-final', acc='risk', cap='17 MAY 2023', img=K('rud2_00'), pos='60% 20%'))])
B('B03', [(0, V('JOS', 96.5, s=[1.0, 1.05], f=[50, 30], lt=['Florentino Pérez', 'June 2023']))], gap=.15)
SB(JOS23, [(0, V('JOS', base=101.75, s=[1.12, 1.17], f=[50, 28])), (3.52, V('JOS', base=104.5, s=[1.0, 1.04], f=[50, 30]))], [[0, 3.45, '“Today we also welcome ' + LM % 'a goalscorer' + '. […]'], [3.45, 7, 'We welcome ' + LM % 'Joselu' + '.”']], tail=.1)
B('B04', [(0, V('JO2', 94.1, s=[1.0, 1.05], f=[25, 35], lt=['Joselu', '33 years old'])), (1.95, G('word', img=K('jos_04'), pos='50% 20%', word='ON LOAN', sub='From Espanyol, just relegated to the second division.', f=[60, 25])), (5.59, P('h26b_08', 50, 0, (1.0, 1.08))), (8.18, P('jos_13', 45, 22, (1.0, 1.1))), (11.77, V('JOS', 118.0, s=[1.0, 1.06], f=[50, 30], bw=1))])

# ================================================================ 3 · THE YEAR HE WAS RIGHT
CH('CHAPTER THREE', 'THE YEAR HE<br>WAS RIGHT', 'rmu_08', pos='50% 60%')
B('C01', [(0, P('jos_18', 50, 72, (1.0, 1.1))), (1.13, G('number', n='88′', kicker='Champions League semi-final · 8 May 2024', acc='risk', cap='REAL MADRID 0–1 BAYERN', img=K('bern_12'), pos='50% 70%')), (7.16, P('rmbay_20', 62, 40, (1.0, 1.1), slate='88′ · 1–1')), (8.69, P('rmu_31', 50, 10, (1.0, 1.1), slate='91′ · 2–1')), (10.94, P('rm24_10', 50, 25, (1.0, 1.1))), (13.61, P('flo_06', pan=[4, 26], slate='Mbappé, with Florentino Pérez'))])
B('C02', [(0, P('flo_18', 60, 20, (1.0, 1.08))), (3.17, G('exits', items=[dict(img=K('hbvb2_01'), pos='50% 25%', name='Erling Haaland', sub='Summer 2022', stamp='NO', at=0, sd=.5), dict(img=K('jos_08'), pos='50% 15%', name='Joselu', sub='Champions League winner', stamp='LOAN', at=2.3, sd=1.6), dict(img=K('flo_15'), pos='45% 20%', name='Kylian Mbappé', sub='Summer 2024', stamp='FREE', at=5.0, sd=.8)], ss=180))])
B('C03', [(0, P('rud5_00', 50, 4, (1.0, 1.08))), (2.68, M('ETIV', 34.7, slate='Man City v Real Madrid · March 2026', acc='risk')), (5.4, G('nums', cut='assets/photos/cut/rudi.png', bg=K('bern_05'), bgpos='50% 60%', x=820, y=60, h=1120, items=[[.05, '2024', 'Quarter-final, on penalties', 'City eliminated'], [3.05, '2025', 'Play-off, 6–3 on aggregate', 'City eliminated'], [4.95, '2026', 'Last 16, 5–1 on aggregate', 'City eliminated']])),
          (11.83, P('mba_25', 45, 18, (1.0, 1.08))), (13.4, P('bern_32', 50, 80, (1.0, 1.1))), (15.4, G('statement2', img=K('rud4_00'), lines=['They keep beating him.', LM % 'Why do they want him now?'], gap=1.4, pos='50% 20%'))], gap=.55)

# ================================================================ 4 · THE BILL
CH('CHAPTER FOUR', 'THE BILL', 'flo_19', pos='70% 10%')
B('D01', [(0, P('mba26_11', 50, 62, (1.0, 1.08))), (2.97, G('number', n='0', kicker='Real Madrid · 2024–25 and 2025–26', acc='risk', cap='LEAGUE, COPA DEL REY OR CHAMPIONS LEAGUE TITLES', img=K('rm24_05'), pos='50% 40%')), (9.06, P('mba_13', 50, 20, (1.0, 1.08))), (11.16, G('number', n='8', kicker='La Liga · after 17 rounds', acc='barca', cap='POINTS BEHIND BARCELONA', img=K('campa_04'), pos='50% 60%'))])
B('D02', [(0, V('PRO', 27.36, s=[1.0, 1.05], f=[70, 40], slate='Real Madrid presidential campaign · 2026')), (1.83, V('F26', 214.1, s=[1.0, 1.05], f=[50, 30], lt=['Florentino Pérez', 'laSexta · 13 May 2026'])), (4.86, V('F26', 224.0, s=[1.08, 1.13], f=[50, 30])), (9.63, V('F26', 218.4, s=[1.0, 1.05], f=[70, 45]))], gap=.2)
SB(FLO26, [(0, V('F26', base=236.02, s=[1.0, 1.05], f=[50, 30])), (2.24, V('F26', base=241.78, s=[1.0, 1.02], f=[50, 30])), (3.0, V('F26', base=241.78, s=[1.0, 1.05], f=[40, 30])), (7.14, V('F2W', base=241.78, s=[1.0, 1.06], f=[60, 35]))],
   [[0, 2.24, '“When there’s a good one, ' + LM % 'I go for him' + '.”'], [2.24, 4.15, '— Haaland, is it impossible to sign him?'], [4.15, 5.0, '“I don’t know.”'], [5.0, 5.85, '— Do you like Haaland?'], [5.85, 12, '“On that, ' + LM % 'I have no opinion' + '.”']], tail=.4)
B('D03', [(0, V('IVA', 292.0, s=[1.0, 1.05], f=[52, 40], bw=1, slate='June 2022')), (2.35, V('PRO', 36.44, s=[1.0, 1.05], f=[45, 35], lt=['Enrique Riquelme', 'Presidential candidate'])), (4.95, V('RIQ', 1190.4, s=[1.0, 1.04], f=[45, 35], slate='El Hormiguero · 3 June 2026')), (6.74, V('RIW', 1187.1, s=[1.0, 1.05], f=[60, 40])), (9.11, P('riq_shirt', 60, 40, (1.0, 1.14)))], gap=.2)
SB(RIQ26, [(0, V('RIQ', base=1211.24, s=[1.0, 1.04], f=[45, 35])), (3.5, V('RIQ', base=1211.24, s=[1.02, 1.08], f=[55, 4]))], [[0, 1.75, '“And the other one is ' + LM % 'Haaland' + '.'], [1.75, 3.5, 'That one is different:'], [3.5, 5.6, 'he has a clause,'], [5.6, 10, 'and ' + LM % 'he would want to come to Real Madrid' + '.”']], tail=.3)
B('D04', [(0, TQ('eti_07', '“There is *no chance of this happening* and there is no contractual clause to enable it.”', 'Manchester City', 'Statement · June 2026', dur=2.2, wt=.2, pos='50% 70%', f=[60, 60], fs=74)), (3.6, P('htro_39', 50, 0, (1.0, 1.08))), (6.43, V('PRO', 51.6, s=[1.0, 1.05], f=[45, 35], bw=1)), (8.22, M('RMAP', 72.4)), (10.02, M('RMAQ', 78.05)), (11.79, V('PRO', 39.16, s=[1.0, 1.04], f=[50, 40])), (13.6, P('riq_doc', 60, 30, (1.0, 1.1)))])
SB(TALK, [(0, V('TSP', base=327.98, s=[1.0, 1.05], f=[42, 30], lt=['Simon Jordan', 'talkSPORT · June 2026'])), (5.92, V('TSP', 334.02, s=[1.0, 1.02], f=[55, 35]))],
   [[0, 2.6, '— Do you believe in this conversation'], [2.6, 5.0, 'that Haaland will ' + LM % 'end up at Real Madrid' + ' at some point?'], [5.0, 9, '“' + LM % 'Yes, probably' + '.”']], tail=.4)
B('D05', [(0, M('RMAG', 0.0)), (2.94, G('number', n='2034', kicker='Haaland · contract signed in January 2025', acc='sky', cap='THE YEAR IT ENDS', img=K('h26b_02'), pos='50% 20%')), (8.36, P('bern_15', 50, 80, (1.0, 1.12)))], gap=.2)
SB(HAA25, [(0, P('htro_28', 50, 25, (1.0, 1.1), slate='Erling Haaland · audio, January 2025'))], [[0, 2.35, '“I just signed ' + LM % 'a nine-and-a-half-year deal' + ','], [2.35, 6, 'so what do you want me to say?”']], tail=.4)
B('D06', [(0, G('nums', cut='assets/photos/cut/flo2.png', bg=K('rm24_15'), bgpos='50% 60%', x=1010, y=40, h=1500, items=[[.9, '€150M', 'for Manchester City', 'The fee'], [5.4, '€32M', 'a year, for five years', 'The salary'], [9.0, '€310M', 'before the commissions', 'The total']], src='Estimate in this week’s reports'))])

# ================================================================ 5 · WHO SITS DOWN NOW
CH('CHAPTER FIVE', 'WHO SITS<br>DOWN NOW', 'vin1_00', pos='50% 30%')
B('E01', [(0, M('CAMR', 291.0, crest='bar', crests=120)), (2.04, P('fli1_00', 50, 30, (1.0, 1.08), lt=['Joan Laporta and Hansi Flick', 'Barcelona'], acc='barca')), (5.49, PP('fli2_00', 'right', 14, lt=['Hansi Flick', 'Barcelona manager'], acc='gold')), (8.84, G('word', img=K('fli3_00'), pos='50% 30%', word='YES. YES.<br>YES.', fs=190, f=[60, 35])),
          (10.77, G('split', limg=K('campa_07'), lpos='50% 80%', lk='BARCELONA', lt='WAITING', lacc='gold', rimg=K('bern_10'), rpos='50% 60%', rk='REAL MADRID', rt='WAITING', racc='lime', fs=120, ty=820)), (14.68, G('number', n='JAN', kicker='Manchester City’s appeal · London', acc='risk', cap='DECISION DUE', sub='The hearing ended on 21 December 2026', img=K('etin_03'), pos='30% 40%')), (19.08, V('SKY', 270.1, s=[1.0, 1.06], f=[40, 40], slate='Sky Sports News · 9 December 2026', acc='sky'))], gap=.2)
SB(SKYO, [(0, V('SKY', base=290.36, s=[1.0, 1.05], f=[52, 35], lt=['Jamie O’Hara', 'Sky Sports News · December 2026'])), (5.0, V('SKY', base=290.36, s=[1.13, 1.19], f=[52, 30]))],
   [[0, 2.3, '“Barcelona might want to think that,'], [2.3, 5.0, 'but if ' + LM % 'Real Madrid come knocking on the door' + ','], [5.0, 7.42, 'I think there’s ' + LM % 'only one place he’s going' + ', in my opinion.'], [7.42, 12, 'He’d go to Real Madrid, wouldn’t he?”']], tail=.35)
B('E02', [(0, P('mba26_29', 50, 22, (1.0, 1.08))), (1.55, M('RMAH', 115.0)), (2.91, P('vini_04', 50, 25, (1.0, 1.08))), (4.25, M('ETIU', 115.44)), (5.85, G('cutout', cut='assets/photos/cut/vini.png', bg=K('bern_07'), bgpos='50% 40%', x=820, y=60, h=1230, big='VINÍCIUS<br>JÚNIOR', by=300, bs=230, bt=1.3)), (9.38, G('number', n='2032', kicker='Vinícius Júnior · signed in August 2026', acc='lime', cap='THE YEAR IT ENDS', img=K('vini_00'), pos='50% 15%')), (12.21, P('vini_05', 50, 35, (1.0, 1.14)))])
B('E03', [(0, V('IVA', 297.0, s=[1.0, 1.05], f=[52, 40])), (4.36, M('ETIL', 62.0)), (7.29, G('exits', items=[dict(img=K('mba_00'), pos='50% 15%', name='Kylian Mbappé', stamp='', at=2.2, sd=.3), dict(img=K('vini_11'), pos='50% 12%', name='Vinícius Júnior', stamp='', at=2.5, sd=.3), dict(img=K('h26b_01'), pos='50% 45%', name='Erling Haaland', stamp='', at=.2, sd=.3)], band='WHO SITS DOWN?', bt=2.9, bdy=690)),
          (11.91, G('split', limg=K('hbvb_00'), lpos='50% 10%', lk='2022', lt='€60M · AGE 22', lacc='gold', rimg=K('h26b_25'), rpos='50% 15%', rk='2027', rt='€150M · AGE 27', racc='risk', fs=110, ty=850))], gap=.45)
B('E04', [(0, P('benb_12', 50, 22, (1.0, 1.08))), (2.6, P('bek_10', 60, 40, (1.0, 1.1))), (5.05, V('BYE', 30.4, s=[1.0, 1.06], f=[50, 25], bw=1)), (7.9, V('BYE', 37.1, s=[1.0, 1.06], f=[40, 35])), (12.26, V('BYE', 84.0, s=[1.0, 1.06], f=[50, 25])), (15.76, G('number', n='€300M', kicker='What it may cost', acc='risk', cap='AND SOMEBODY ELSE', img=K('h26b_20'), pos='50% 0%')), (18.31, P('vini_12', 50, 25, (1.0, 1.06)))], gap=.45)
B('E05', [(0, M('BARK', 78.6)), (1.68, M('RMAC', 10.64)), (3.0, G('cutout', cut='assets/photos/cut/haa_fist.png', bg=K('bern_18'), bgpos='50% 50%', x=930, y=50, h=1290, big='NOW THEY<br>WANT HIM', by=330, bs=205, bt=.25))], gap=.55)
SB(FLO22B, [(0, P('fs_07', 60, 40, (1.04, 1.12), bw=1))], [[0, 1.6, '“We are not going to bring Haaland here'], [1.6, 6, '“We are not going to bring Haaland here ' + LM % 'to sit on the bench' + '.”']], tail=1.3)
place(dict(type='end'), t, t + 10); t += 10

# ---- crowd from the stands (fan recording of the Bernabeu penalty) low under the goals, never under a real soundbite
def crowd(at, d, off):
    f = f'assets/vo/crowd_{off}_{d}.wav'
    if not os.path.exists(f): subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(off), '-t', str(d), '-i', R + 'fan_ber25.mp4', '-vn', '-af', f'highpass=f=150,lowpass=f=6500,volume=-9dB,afade=t=in:d=0.12,afade=t=out:st={d - .7:.2f}:d=0.7', '-ar', '48000', '-ac', '2', f], check=True)
    audio.append(dict(f=f, at=round(at, 3), kind='amb'))
for a, d, o in [(9.7, 4.4, 5.6), (14.95, 1.7, 10.2), (59.65, 3.5, 12.0), (80.43, 3.6, 15.6), (215.48, 2.0, 19.3), (371.8, 3.8, 6.0), (470.4, 3.2, 9.0), (504.31, 3.2, 21.6)]: crowd(a, d, o)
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
