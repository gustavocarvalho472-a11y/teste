#!/usr/bin/env python3
"""'Liverpool Are Making the Same Mistake With Van Dijk' — FULL FILM -> timeline.js + build/audio.json"""
import json, os, subprocess, hashlib, numpy as np
from PIL import Image
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
DUR = json.load(open('assets/vo/durations.json'))
R = 'assets/real/'
SRC = {'GER': R + 'gerrard.mp4', 'TSP': R + 'vvd_talk.mp4', 'MQP': R + 'barca_es.mp4', 'GUN': R + 'gun_pep_sad.mp4', 'PEP': R + 'pep_return.mp4', 'IRA': R + 'iraola.mp4',
       'VVD': R + 'vvd_2026.mp4', 'VV2': R + 'vvd_2026.mp4', 'HOL': R + 'gun_first.mp4', 'ARA': R + 'araujo_future.mp4'}
# crops keep logos, tickers, burned subtitles and betting signs out of frame
CROP = {'GER': '920:518:360:40', 'TSP': '1440:810:250:0', 'MQP': '1540:866:215:0', 'GUN': '1500:844:50:105', 'PEP': '1300:731:190:42', 'IRA': '1500:844:210:0',
        'VVD': '1560:878:120:20', 'VV2': '1400:788:290:20', 'HOL': '770:850:577:0'}
SCALE = {'HOL': '770:850'}
SHARP = {'GER': ',eq=gamma=1.28:saturation=1.08,unsharp=5:5:0.7'}
OK = {'GER': [(2389.6, 2405.1), (2411.05, 2417.85), (2419.55, 2431.6), (2435.85, 2440.12)], 'TSP': [(26.3, 60.4)], 'MQP': [(0.0, 70.0)], 'GUN': [(0.5, 85.4), (85.6, 118.0)],
      'PEP': [(180.0, 205.0), (372.0, 402.0)], 'IRA': [(20.0, 560.0)], 'VVD': [(23.75, 26.0), (76.8, 79.1), (95.2, 111.7), (536.8, 565.8)],
      'VV2': [(196.95, 200.1), (200.3, 220.2), (276.98, 282.7), (417.95, 439.75)], 'HOL': [(0.3, 10.0)]}
BANNED = ['ARA']   # UEFA backdrop: audio only
SAMEFILE = {'VV2': 'VVD'}
shots, audio, used = [], [], set(); t = 0.0
def seq(src, ss, d):
    assert src not in BANNED, src
    w = next((w for w in OK[src] if w[0] <= ss < w[1]), None); assert w, f'{src} {ss} not a checked single-shot window'
    assert ss + d <= w[1] + .12, f'{src} {ss}+{round(d, 2)} runs past the shot (ends {w[1]})'
    n_s = min(d + .1, w[1] - ss); key = f'{src}_{ss}_{round(n_s, 2)}'; f = SAMEFILE.get(src, src)
    for k in used:   # no overlapping reuse of the same footage
        s2, a2, d2 = k.split('_'); a2, d2 = float(a2), float(d2)
        assert not (SAMEFILE.get(s2, s2) == f and ss < a2 + d2 - .15 and a2 < ss + n_s - .15), 'take repeated: ' + key + ' vs ' + k
    used.add(key)
    vf = f'crop={CROP[src]},scale={SCALE.get(src, "1920:1080")}:flags=lanczos{SHARP.get(src, "")},fps=30'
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
def V(src, ss=0, **k): return dict(type='video', vsrc=src, ss=ss, **k)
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
GER1 = cut('GER1', 'GER', [(2438.32, 2440.40)], fo=.05)            # "So I hope they don't make the same mistake again."
MQP1 = cut('MQP1', 'MQP', [(0.6, 6.2)])                    # "Ofrecen el fichaje de Virgil van Dijk… al Barça"
HOL1 = cut('HOL1', 'HOL', [(0.72, 3.62)])                  # "¡Hola, culers! Estoy muy feliz de fichar por el Barça"
GUN1 = cut('GUN1', 'GUN', [(94.12, 108.8)])                # "And of course he took it in kind of a sad way… joining his childhood club"
TSP1 = cut('TSP1', 'TSP', [(31.12, 45.28)]); TSP2 = cut('TSP2', 'TSP', [(54.75, 59.42)])
MQPB = cut('MQPB', 'MQP', [(38.52, 46.05)]); MQPC = cut('MQPC', 'MQP', [(49.0, 49.88), (51.02, 54.3)], gap=.35)
PEP2 = cut('PEP2', 'PEP', [(190.1, 199.72)]); PEP1 = cut('PEP1', 'PEP', [(386.24, 390.46)])
VVA = cut('VVA', 'VVD', [(433.35, 443.55)])                # Van Dijk on the day they won the league
GER3 = cut('GER3', 'GER', [(2420.5, 2435.8)]); GER2 = cut('GER2', 'GER', [(2390.88, 2411.2)])
ARA2 = cut('ARA2', 'ARA', [(269.42, 271.76), (283.45, 285.95)], gap=.35)
GER1B = cut('GER1B', 'GER', [(2436.46, 2440.40)], fo=.05)          # "Potentially a little bit too early for me. So I hope they don't make the same mistake again."

# ================================================================ THE NEWS
SB(GER1, [(0, V('GER', base=2438.32, s=[1.0, 1.05], f=[40, 35], lt=['Steven Gerrard', 'The Overlap · 14 December 2026'])), (1.75, P('vvc_33', 50, 62, (1.02, 1.1)))],
   [[0, 2.6, '“So I hope they don’t make ' + LM % 'the same mistake again' + '.”']], tail=.46)
B('O01', [(0, G('cutout', cut='assets/photos/cut/vvd26.png', bg=K('anf_03'), bgpos='50% 82%', x=930, y=40, h=1250, big='VIRGIL<br>VAN DIJK', by=300, bs=230, small='Liverpool captain', sy=730)),
          (2.65, P('vvc_21', pan=[8, 88])),
          (5.25, G('number', n='£0', kicker='Transfer fee · summer 2027', acc='lime', cap='FOR NOTHING', img=K('vvc_30'), pos='50% 20%'))])
B('O02', [(0, V('VVD', 536.9, s=[1.0, 1.05], f=[50, 35])), (1.75, G('number', n='30 JUNE', kicker='Virgil van Dijk · contract', acc='lime', cap='THE DAY IT ENDS', sub='2027 · no new deal signed', img=K('kon_31'), pos='50% 30%')),
          (6.1, G('number', n='1 JAN', kicker='Pre-contract window', acc='lime', cap='ANY CLUB OUTSIDE ENGLAND CAN SIGN HIM', sub='For next season', img=K('vvc_08'), pos='50% 62%')),
          (10.75, P('vvc_26', 50, 25, (1.0, 1.08))), (12.7, V('VVD', 552.0, s=[1.05, 1.09], f=[55, 35]))])
B('O03', [(0, TQ('vvc_02', '“…at this moment of time, I’ve got no idea. […] If it’s getting extended, we will see then…', 'Virgil van Dijk', 'Sky Sports · 20 November 2026', dur=5.6, pos='50% 10%', f=[60, 20])),
          (6.75, TQ('vvc_12', '…if not, then I’m going to *say goodbye in the summer.”*', 'Virgil van Dijk', 'Sky Sports · 20 November 2026', dur=2.2, wt=0, pos='50% 24%', f=[60, 25], fs=92))])
B('O04', [(0, P('camp_15', 50, 78, (1.0, 1.1))), (2.0, P('campa_17', 50, 45, (1.0, 1.1), crest='bar', crests=120))], gap=.15)
SB(MQP1, [(0, V('MQP', base=.6, s=[1.0, 1.06], f=[50, 30], lt=['Más que Pelotas', 'Spanish YouTube · December 2026']))], [[0, 4.6, '“Virgil van Dijk has been offered…'], [4.6, 9, '“Virgil van Dijk has been offered… ' + LM % 'to Barça' + '.”']], tail=.26)
B('O04b', [(0, PP('vvr_13', 'right', 22, slate='Fabrizio Romano · as reported, December 2026')), (3.7, V('VV2', 201.0, s=[1.1, 1.16], f=[78, 30])), (5.9, P('vvr_10', 50, 47, (1.0, 1.08), bw=1))])
B('O05', [(0, P('treb_03', 50, 44, (1.0, 1.08))), (2.15, P('gunc_08', pan=[38, 82], slate='Istanbul · June 2023', acc='sky', crest='mci', crests=110)), (5.3, P('gunp_00', 50, 4, (1.0, 1.1), crest='bar', crests=110)),
          (7.9, G('word', img=K('gunc_15'), pos='50% 30%', word='+1 YEAR', sub='That was the whole argument.', f=[50, 30], filter='grayscale(1) brightness(.8) contrast(1.1)')), (10.35, P('gunw_12', 50, 12, (1.0, 1.08), slate='August 2024', acc='sky', crest='mci', crests=110)),
          (13.2, G('split', limg=K('gunk_04'), lpos='50% 55%', lk='MANCHESTER CITY · 2023', lt='ONE YEAR + OPTION', lacc='sky', rimg=K('kon_22'), rpos='50% 12%', rk='LIVERPOOL · 2026', rt='ONE YEAR + OPTION', racc='lime', fs=100, ty=850))], gap=.6)
place(G('title4', cut='assets/photos/cut/vvd_run.png', bg=K('anf_04'), bgpos='50% 60%', x=622, y=70, h=1030, t1='Liverpool are making', wa='THE SAME', wb='MISTAKE', t3='Van Dijk', cx=50), t, t + 4.4); t += 4.5

CHS = []
def CH(n, title, img, acc='lime', d=2.7, pos='50% 30%'):
    global t
    CHS.append(round(t, 3)); place(dict(type='chapter', kicker=n, title=title, img=K(img), acc=acc, pos=pos), t, t + d); t += d + .1

# ================================================================ 1 · THE SAME MISTAKE
CH('CHAPTER ONE', 'THE SAME<br>MISTAKE', 'treb_09')
B('A01', [(0, P('gunc_11', pan=[4, 56], slate='June 2023', acc='sky')), (3.0, P('treb_05', 50, 28, (1.0, 1.08))), (5.55, P('gunc_01', 50, 45, (1.0, 1.08), lt=['Ilkay Gündogan', 'Manchester City captain'], acc='sky')),
          (8.5, G('cutout', cut='assets/photos/cut/gun_pl.png', bg=K('treb_12'), x=1010, y=70, h=1250, big='32', bs=420, by=250, small='years old, and the contract is running out', sy=650, sw=700, ss=60)), (11.7, P('pep_09', 50, 52, (1.05, 1.13)))])
B('A02', [(0, TQ('gunk_26', '“I hope *he stays with us.* But if he finally decides to come to Barça, he will make an extraordinary signing.”', 'Pep Guardiola', 'June 2023', dur=5.2, pos='50% 22%', f=[62, 25]))], gap=.5)
B('A03', [(0, G('offers', items=[dict(img=K('gunw_02'), pos='50% 50%', crest='mci', k='MANCHESTER CITY', a='1', b='1', cap='year, with an option for a second', c='#fff', at=.05, bt=1.6),
                                  dict(img=K('gunw_06'), br=1.5, pos='50% 92%', crest='bar', k='BARCELONA', a='2', b='1', cap='years, with an option for a third', c='var(--lime)', at=3.2, bt=1.85)], src='As reported · June 2023')),
          (6.75, PP('gunk_05', 'left', 20))], gap=.15)
SB(HOL1, [(0, V('HOL', base=.72, lt=['Ilkay Gündogan', 'FC Barcelona · June 2023'], acc='barca') | dict(type='vpanel'))], [[0, 1.1, '“Hello, culers!'], [1.1, 4, 'I’m very happy to ' + LM % 'sign for Barça' + '.”']], tail=.2)
SB(GUN1, [(0, V('GUN', base=94.12, s=[1.0, 1.04], f=[58, 35], lt=['Ilkay Gündogan', 'Barcelona presentation · July 2023'], acc='barca')), (5.6, V('GUN', base=94.12, s=[1.12, 1.16], f=[58, 32])), (10.4, V('GUN', base=94.12, s=[1.0, 1.05], f=[58, 35]))],
   [[0, 5.3, '“Of course he took it in ' + LM % 'kind of a sad way' + '.'], [6.1, 9.9, 'But on the other side, this is my interpretation,'], [9.9, 12.9, 'he was maybe also a little bit happy'], [12.9, 15, 'that I’m joining his childhood club.”']])
B('A04', [(0, P('anf_08', 50, 62, (1.0, 1.12), crest='liv', crests=110)), (1.35, G('offers', items=[dict(img=K('gunk_00'), pos='50% 15%', crest='mci', k='GÜNDOGAN · 2023', a='1', b='1', cap='year, with an option', c='#fff', at=.0, bt=.3),
                                  dict(img=K('vvc_20'), pos='50% 18%', crest='liv', k='VAN DIJK · 2026', a='1', b='1', cap='year, with an option', c='var(--lime)', at=.75, bt=2.6)], src='As reported · December 2026')),
          (6.6, V('VV2', 277.2, s=[1.08, 1.13], f=[76, 30])), (8.4, V('IRA', 331.0, s=[1.0, 1.05], f=[50, 30], lt=['Andoni Iraola', 'Liverpool manager'])), (10.3, P('anf_02', 52, 25, (1.0, 1.08))), (12.7, P('kon_30', 55, 60, (1.05, 1.14)))])
SB(TSP1, [(0, V('TSP', base=31.12, s=[1.0, 1.04], f=[45, 30], lt=['talkSPORT', 'UK radio · November 2026'])), (6.1, V('TSP', base=31.12, s=[1.12, 1.17], f=[45, 25])), (10.2, V('TSP', base=31.12, s=[1.0, 1.05], f=[45, 30]))],
   [[0, 2.2, '“What happens next year?'], [2.2, 6.1, 'Do they give him a year, which I think they’ll probably do?'], [6.1, 8.7, 'Or will he say: no, ' + LM % 'I want two' + '?'], [8.7, 15, 'And that two will be offered by every other European big dog.']], tail=.1)
SB(TSP2, [(0, V('TSP', base=54.75, s=[1.14, 1.2], f=[45, 25]))], [[0, 2.7, 'It’s going to come to a head where they have to'], [2.7, 5.5, 'give him what he wants, or ' + LM % 'he says goodbye' + '.”']], tail=.35)

# ================================================================ 2 · WHY IT KEEPS HAPPENING
CH('CHAPTER TWO', 'WHY IT KEEPS<br>HAPPENING', 'anf_01', pos='50% 60%')
B('B01', [(0, P('anf_10', 70, 38, (1.0, 1.1))), (1.45, G('statement2', img=K('vvr_20'), lines=['On paper,', LM % 'the club is right.'], gap=.55, pos='50% 25%')),
          (3.75, G('nums', cut='assets/photos/cut/vvd_point.png', bg=K('champ_39'), bgpos='50% 90%', x=860, y=30, h=1750, items=[[0.1, '36', 'in July 2027', 'Virgil van Dijk'], [2.6, '£350K', 'a week, as reported', 'Salary', 340], [6.5, '37', 'in the second year of a new deal', 'Virgil van Dijk']])),
          (14.95, P('anf_07', 50, 24, (1.0, 1.1), bw=1))])
B('B02', [(0, V('VVD', 97.0, s=[1.0, 1.06], f=[50, 35], bw=1)), (3.55, P('kon_29', 50, 12, (1.0, 1.1))),
          (6.5, G('exits', items=[dict(img=K('vvc_17'), pos='50% 45%', name='An expensive veteran', sub='For a club with money', stamp='£350K', ss=150, at=.05, sd=1.3), dict(img=K('vvda_08'), pos='50% 15%', name='The best free transfer in the world', sub='For a club that cannot pay fees', stamp='£0', ss=230, at=3.0, sd=2.6)], fs=52, sb=230))])
B('B03', [(0, P('campa_11', 50, 50, (1.0, 1.12), crest='bar', crests=130)), (2.6, P('camp_00', 50, 45, (1.0, 1.1))), (5.75, G('word', img=K('campa_07'), pos='50% 85%', word='NO FEE', sub='One of the few doors still open to Barcelona.', f=[60, 60])),
          (10.6, G('print', img=K('gunb_00'), cap='Gündogan & Joan Laporta', year='JULY 2023', w=1240, h=690, pos='50% 40%', rot=-1.5)), (13.05, P('campa_05', 50, 55, (1.0, 1.1), bw=1))])
SB(MQPB, [(0, V('MQP', base=38.52, s=[1.0, 1.05], f=[50, 30], lt=['Más que Pelotas', 'Spanish YouTube · December 2026']))], [[0, 2.7, '“If Barça accept, they could sign'], [2.7, 6.45, 'the best centre-back in the world,'], [6.45, 9, 'the best centre-back in the world, ' + LM % 'for free' + '.']], tail=.21)
SB(MQPC, [(0, V('MQP', 48.98, s=[1.14, 1.16], f=[50, 25])), (1.05, V('MQP', 50.85, s=[1.14, 1.2], f=[50, 25]))], [[0, 6, 'But ' + LM % 'free is not the same as cheap' + '.”']], tail=.4)

# ================================================================ 3 · WHAT IT HAS ALREADY COST
CH('CHAPTER THREE', 'WHAT IT HAS<br>ALREADY COST', 'champ_07', pos='50% 20%')
B('C01', [(0, P('pep_02', 60, 14, (1.0, 1.08))), (1.75, G('number', n='4', kicker='Manchester City · 2024', acc='sky', cap='LEAGUE TITLES IN A ROW', sub='The fourth came without Gündogan', img=K('pep_06'), pos='80% 45%')), (4.2, P('campa_15', 50, 72, (1.0, 1.1), slate='Barcelona · August 2024', acc='barca')),
          (6.2, P('olmo_06', 45, 25, (1.0, 1.1), lt=['Dani Olmo', 'Barcelona’s new signing'], acc='barca')), (8.8, G('number', n='51', kicker='Gündogan in Barcelona', acc='barca', cap='GAMES, ONE SEASON', img=K('gunw_00'), pos='60% 48%')), (12.75, V('GUN', 111.3, s=[1.12, 1.17], f=[58, 8], bw=1))], gap=.3)
B('C02', [(0, TQ('gunw_16', '“…*mainly for economic reasons.”*', 'Ilkay Gündogan', 'Sport · May 2025', dur=1.6, t0=1.6, wt=.1, pos='50% 42%', f=[60, 40], fs=104))], gap=.25)
B('C03', [(0, TQ('gunw_15', '“Call Pep!”', 'His wife, half joking', 'As told by Gündogan · 2025', dur=.8, t0=1.2, wt=.2, pos='50% 22%', f=[60, 25], fs=170, w=1100))], gap=.2)
SB(PEP2, [(0, V('PEP', base=190.1, s=[1.0, 1.04], f=[60, 30], lt=['Pep Guardiola', '23 August 2024'], acc='sky')), (4.3, V('PEP', base=190.1, s=[1.12, 1.17], f=[60, 28]))],
   [[0, 3.4, '“He called me and asked me the situation.'], [3.6, 8.3, 'The chance to come back, if you would like it…'], [8.3, 10, 'We say ' + LM % 'yes, immediately' + '.”']], tail=.25)
SB(PEP1, [(0, V('PEP', base=386.24, s=[1.0, 1.06], f=[60, 30]))], [[0, 1.6, '“The situation, everybody knows,'], [1.6, 3.4, 'in Barcelona. And it happened.'], [3.4, 5, LM % 'It wasn’t expected' + '.”']], tail=.35)
B('C04', [(0, P('gunk_03', 50, 15, (1.0, 1.1), lt=['Back at City', '33 years old'], acc='sky')), (1.65, G('number', n='3RD', kicker='Manchester City · 2024–25', acc='risk', cap='NO MAJOR TROPHY', img=K('gunc_16'), pos='50% 20%')),
          (6.05, G('split', limg=K('gunc_03'), lpos='50% 18%', lk='2023 · THE YEAR THEY REFUSED', lt='CAPTAIN, 32', lacc='sky', rimg=K('gunc_07'), rpos='50% 12%', rk='2024 · THE YEAR THEY PAID', rt='BACK, 33', racc='lime', fs=130, ty=820))])
B('C05', [(0, P('anf_18', 50, 60, (1.0, 1.1), crest='liv', crests=110)), (2.95, P('trob_34', 50, 25, (1.0, 1.1), lt=['Trent Alexander-Arnold', 'Left in 2025'])), (6.0, G('number', n='£8M', kicker='Alexander-Arnold to Real Madrid', acc='risk', cap='REPORTED FEE', sub='Weeks before his contract ended', img=K('trob_25'), pos='50% 12%')),
          (10.5, G('exits', items=[dict(img=K('sal26_22'), pos='50% 8%', name='Mohamed Salah', sub='Summer 2026', stamp='FREE', at=1.0, sd=3.75), dict(img=K('champ_40'), pos='60% 10%', name='Andy Robertson', sub='Summer 2026', stamp='FREE', at=2.25, sd=2.65), dict(img=K('kon_03'), pos='50% 12%', name='Ibrahima Konaté', sub='Summer 2026', stamp='FREE', at=3.35, sd=1.7)], ss=170)),
          (17.5, P('champ_11', 50, 25, (1.0, 1.1), slate='Premier League champions · 2024–25'))], gap=.3)
SB(VVA, [(0, V('VV2', base=433.35, s=[1.06, 1.12], f=[76, 28], lt=['Virgil van Dijk', 'On the day they won the league · Beast Mode On, 2026'])), (6.2, P('champ_05', 70, 30, (1.0, 1.1)))],
   [[0, 2.4, '“That day I was emotional, had some tears,'], [2.4, 6.2, 'and it was special. It was very, very special.'], [6.2, 11, 'Standing there, You’ll Never Walk Alone, ' + LM % 'in front of the Kop' + '.”']], tail=.35)
B('C06', [(0, G('number', n='£90M', kicker='Liverpool · two summers', acc='risk', cap='ON TWO DEFENDERS', sub='Reported fees, add-ons included', img=K('anf_05'), pos='50% 30%')),
          (4.25, G('exits', items=[dict(img=K('frim_02'), pos='50% 70%', name='Jeremie Frimpong', sub='2025', stamp='£29.5M', at=1.35, sd=.25), dict(img=K('jac2_00'), pos='66% 40%', name='Jeremy Jacquet', sub='2026 · with add-ons', stamp='£60M', at=2.8, sd=.25)], ss=170)), (8.7, P('trob_09', 50, 10, (1.0, 1.08)))], gap=.4)
SB(GER3, [(0, V('GER', base=2420.5, s=[1.0, 1.05], f=[40, 35], lt=['Steven Gerrard', 'The Overlap · 14 December 2026'])), (4.6, V('GER', base=2420.5, s=[1.12, 1.17], f=[38, 32])), (8.6, V('GER', base=2420.5, s=[1.0, 1.06], f=[40, 35])), (11.0, P('vvc_04', 50, 62, (1.0, 1.1)))],
   [[0, 3.9, '“I’d give him and the goalkeeper ' + LM % 'another year, instantly' + ', in my opinion.'], [3.9, 7.3, 'Because I look at this Liverpool squad now and I think,'], [7.3, 10.6, 'it lacks a bit of a killer instinct.'], [10.6, 12.6, 'But what else is it missing?'], [12.6, 16, 'I think it lacks ' + LM % 'a bit of leadership' + '.”']], tail=.35)

# ================================================================ 4 · WHAT COMES NEXT
CH('CHAPTER FOUR', 'WHAT<br>COMES NEXT', 'anf_00', pos='50% 55%')
B('D01', [(0, PP('vvdi_32', 'right', 20)), (2.0, P('anf_38', 50, 70, (1.0, 1.1), slate='December 2026')), (4.35, P('anf_35', 50, 45, (1.1, 1.22))),
          (7.65, G('games', img=K('vvc_10'), pos='50% 40%', kicker='Liverpool without Van Dijk', acc='risk', rows=[['por', '1–2', 'Champions League'], ['lee', '0–0', 'Premier League']], at=[.55, 2.4])), (11.85, V('GER', 2413.4, s=[1.05, 1.1], f=[40, 35], bw=1))], gap=.2)
SB(GER2, [(0, V('GER', base=2390.88, s=[1.0, 1.05], f=[40, 35])), (4.4, V('GER', base=2390.88, s=[1.13, 1.18], f=[38, 32])), (8.9, P('vvc_36', pan=[6, 78])), (12.6, V('GER', base=2390.88, s=[1.0, 1.03], f=[40, 35])), (14.15, P('anf_43', 45, 25, (1.0, 1.1), slate='Ronald Araújo · Liverpool’s No. 33')), (17.4, PP('vvdi_31', 'right', 12))],
   [[0, 2.9, '“It wasn’t. But I say that respectfully,'], [2.9, 5.1, 'because he’d be in my starting team all day long,'], [5.1, 7.2, 'because of ' + LM % 'his leadership' + '.'], [7.2, 11.9, 'I still think he’s in a good place. I still think he’s playing well.'], [11.9, 14.9, LM % 'First name on the team sheet' + ', him and the goalkeeper.'], [14.9, 18.4, 'But Araújo moved inside and played centre-back with Jacquet,'], [18.4, 21, 'and the pair of them were outstanding.”']], tail=.35)
B('D02', [(0, G('games', img=K('anf_15'), pos='50% 60%', kicker='Still without Van Dijk', acc='lime', rows=[['bou', '4–2', 'Carabao Cup', 'var(--lime)'], ['tot', '2–1', 'Premier League', 'var(--lime)']], at=[.55, 2.2])), (4.8, P('vvda_29', 50, 62, (1.0, 1.1))), (7.3, P('vvc_28', 50, 40, (1.0, 1.1), bw=1)),
          (9.75, G('cutout', cut='assets/photos/cut/ara.png', bg=K('campa_16'), x=760, y=50, h=1290, big='RONALD<br>ARAÚJO', by=300, bs=210, bt=1.2)),
          (13.4, G('word', img=K('ara_30'), pos='50% 26%', word='ON LOAN', sub='From Barcelona. His contract there runs until 2031.', f=[60, 25], filter='saturate(.9) brightness(.9)'))], gap=.35)
SB(ARA2, [(0, P('vvda_17', 50, 22, (1.0, 1.1), slate='Ronald Araújo · 2026 · audio, interpreter’s voice'))], [[0, 2.5, '“It’s very early to talk about these things.'], [2.6, 6, 'I’m really happy, ' + LM % 'really happy to be here' + '.”']], tail=.35)
B('D03', [(0, G('doors', items=[dict(img=K('vvr_19'), pos='50% 55%', t='TWO YEARS', s='Liverpool pay for the second one', at=1.95), dict(img=K('vvr_06'), pos='50% 8%', t='ONE YEAR', s='And back to this table', at=5.45), dict(img=K('vvr_16'), pos='50% 60%', t='BARCELONA', s='For free', at=10.1)])),
          (14.8, G('number', n='£60M', kicker='The market for a leader', acc='risk', cap='JACQUET, AGED 20', sub='Reported fee, add-ons included', img=K('anf_12'), pos='50% 30%'))])
B('D04', [(0, V('VVD', 104.5, s=[1.0, 1.06], f=[50, 35])), (2.75, V('GUN', 86.5, s=[1.05, 1.1], f=[58, 33], bw=1)), (6.55, P('olmo_04', 50, 35, (1.0, 1.1))), (9.4, P('camp_07', 50, 72, (1.0, 1.1), crest='bar', crests=110))])
B('D05', [(0, V('IRA', 214.0, s=[1.0, 1.06], f=[50, 30], lt=['Andoni Iraola', 'Liverpool manager']))], gap=.15)
B('D06', [(0, TQ('assets/photos/ira_still.jpg', '“For me, he is *fundamental.* He gives us *leadership.”*', 'Andoni Iraola', 'On Van Dijk · December 2026', dur=2.4, wt=.1, pos='50% 30%', f=[50, 30], fs=96, w=800))], gap=.45)
B('D07', [(0, P('treb_10', 50, 62, (1.0, 1.14))), (3.2, P('gunk_07', 50, 20, (1.0, 1.1), bw=1)), (4.6, P('vvr_12', 60, 3, (1.0, 1.1))), (8.1, G('number', n='1 JAN', kicker='The deadline that matters', acc='lime', cap='NO SIGNATURE', img=K('vvc_01'), pos='50% 75%')),
          (11.4, G('cutout', cut='assets/photos/cut/vvd_back.png', bg=K('champ_12'), bgpos='50% 100%', bgf='grayscale(.6) brightness(.45) blur(5px)', x=1090, y=60, h=1180, big='THE SAME<br>MISTAKE', by=310, bs=250, bt=.3))], gap=.5)
SB(GER1B, [(0, V('GER', base=2436.46, s=[1.08, 1.14], f=[40, 33], bw=1)), (1.8, P('vvc_25', 50, 24, (1.0, 1.08)))], [[0, 1.75, '“Potentially a little bit too early for me.'], [1.75, 5, 'So I hope they don’t make ' + LM % 'the same mistake again' + '.”']], tail=1.26)
place(dict(type='end'), t, t + 10); t += 10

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
