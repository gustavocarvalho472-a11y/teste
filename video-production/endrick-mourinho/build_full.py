#!/usr/bin/env python3
"""Endrick / Mourinho 'Mourinho Is Making the Same Mistake With Endrick' — FULL FILM -> timeline.js + build/audio.json"""
import json, os, subprocess, hashlib
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
DUR = json.load(open('assets/vo/durations.json'))
SRC = {'MAR': 'assets/real/marca_salir.mp4', 'MOU': 'assets/real/mou_1612.mp4', 'LYP': 'assets/real/lyon_pres.mp4', 'LYF': 'assets/real/lyon_first.mp4',
       'ENG': 'assets/real/eng_bra.mp4', 'OBI': 'assets/real/obione.mp4', 'NOV': 'assets/real/nov_as.mp4'}
# crops keep logos / clocks / burned subtitles out: MAR = the vertical phone strip; MOU drops RNMJ TV bug + clock; LYP drops OLPLAY bug + PR officer;
# LYF drops burned French subtitles; ENG drops the score bug.
CROP = {'MAR': '616:1080:652:0', 'MOU': '1280:720:320:150', 'LYP': '860:484:180:28', 'LYF': '1440:810:240:0', 'ENG': '1700:956:110:124'}
SCALE = {'MAR': '616:1080'}
OK = {'MAR': [(25.3, 62.0)], 'MOU': [(440.0, 470.0), (1100.0, 1160.0)], 'LYP': [(1220.0, 1280.0)],
      'LYF': [(101.7, 127.8), (145.8, 149.3), (149.3, 151.7), (151.7, 157.0), (157.0, 163.8), (165.7, 171.0), (177.1, 184.6), (201.2, 204.3), (209.8, 212.0), (212.0, 217.1),
              (222.5, 227.2), (236.8, 239.2), (243.0, 263.2), (268.6, 287.4), (322.9, 342.2), (355.2, 386.4), (392.0, 409.6), (132.1, 136.3), (136.3, 140.3)],
      'ENG': [(297.0, 301.6), (302.0, 304.9), (305.0, 308.7), (316.0, 318.8), (320.5, 325.6), (334.4, 338.9)]}
BANNED = ['OBI']   # 360p podcast: audio only
shots, audio, used = [], [], set(); t = 0.0
def seq(src, ss, d):
    assert src not in BANNED, src
    w = next((w for w in OK[src] if w[0] <= ss < w[1]), None); assert w, f'{src} {ss} not a checked single-shot window'
    n_s = min(d + .1, w[1] - ss); key = f'{src}_{ss}_{round(n_s, 2)}'
    for k in used:   # no overlapping reuse of the same footage
        s2, a2, d2 = k.split('_'); a2, d2 = float(a2), float(d2)
        assert not (s2 == src and ss < a2 + d2 - .15 and a2 < ss + n_s - .15), 'take repeated: ' + key + ' vs ' + k
    used.add(key)
    name = 'auto_' + hashlib.md5(key.encode()).hexdigest()[:8]; out = f'assets/seq/{name}'
    if not os.path.exists(out):
        os.makedirs(out); vf = (f'crop={CROP[src]},' if CROP.get(src) else '') + f'scale={SCALE.get(src, "1920:1080")}:flags=lanczos,fps=30'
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
def SB(wav, spec, subs=(), tail=.3, kind='nat'):
    global t
    d = wavdur(wav); audio.append(dict(f=wav, at=round(t, 3), kind=kind))
    parts = spec if isinstance(spec, list) else [(1, spec)]; W = sum(w for w, _ in parts); a = t; span = d + tail
    for w, sp in parts:
        b = a + span * w / W; off = a - t
        sp = dict(sp)
        if 'base' in sp: sp['ss'] = round(sp.pop('base') + off, 2)
        sp['subs'] = [[x - off, y - off, z] for x, y, z in subs if y - off > 0 and x - off < b - a]; place(sp, a, b); a = b
    t += span
P = lambda img, **k: dict(type='photo', img=img, **k)
PP = lambda img, side='center', **k: dict(type='photo', img=img, panel=side, **k)   # vertical photo framed on its blurred copy
G = lambda ty, **k: dict(type=ty, **k)
V = lambda src, ss, **k: dict(type='video', vsrc=src, ss=ss, **k)
VP = lambda ss, **k: dict(type='vpanel', vsrc='MAR', ss=ss, **k)
LM = '<span style="color:var(--lime)">%s</span>'
Q = lambda img, text, who, src, **k: dict(type='quote', img=img, text=text, who=who, src=src, **k)
def cut(name, src, ss, d, fi=.06, fo=.25):
    out = f'assets/vo/{name}.wav'
    if not os.path.exists(out):
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(d), '-i', SRC[src], '-vn', '-ac', '2', '-ar', '48000', '-af', f'afade=t=in:d={fi},afade=t=out:st={d - fo}:d={fo}', out], check=True)
    return out
# ---------------------------------------------------------------- real soundbites (all checked with local Whisper + envelope)
END1 = cut('END1', 'MAR', 25.3, 36.7)            # Endrick, 17 Dec 2026, mixed zone (MARCA) — the full answer
MOU1 = cut('MOU1', 'MOU', 1148.8, 6.3)           # "Real Madrid ha dicho lo que tenía que decir: el jugador continuará."
OBI1 = cut('OBI1', 'OBI', 1779.4, 5.4)           # "History proves that their option was good."
ANC1 = cut('ANC1', 'LYP', 1251.9, 11.2)          # "Saia, jogue, desenvolva o seu futebol onde você possa jogar, onde você seja feliz."
GOAL = cut('GOAL', 'ENG', 297.0, 8.0, fo=1.2)    # Wembley, 23 Mar 2024 — the goal, original commentary
ANC2 = cut('ANC2', 'LYP', 1229.3, 22.4)          # "I spoke to him… he gave me instructions… I followed his advice"
ANC3 = cut('ANC3', 'LYP', 1267.8, 8.8)           # "the decision came from me too, but Carlo had a little to do with it"
NOV1 = cut('NOV1', 'NOV', 865.9, 8.2)            # "to get there we also need to do well at our clubs, to be here"
MOU2 = cut('MOU2', 'MOU', 453.3, 10.2)           # agent / "tranquilidad psicológica"
OBI2 = cut('OBI2', 'OBI', 1879.9, 10.9)          # "Kevin should go on loan to a German club… I want him with me"
OBI3 = cut('OBI3', 'OBI', 1816.7, 15.2)          # "I bought Salah… I made a war to make him come to Chelsea"
OBI4 = cut('OBI4', 'OBI', 1776.7, 13.0)          # "They left because they didn't want to wait. History proves…"
OBI5 = cut('OBI5', 'OBI', 1789.8, 17.6)          # "But sometimes kids… their career goes in the wrong direction"
MOU3 = cut('MOU3', 'MOU', 1113.2, 15.8)          # "Real Madrid is much bigger than a coach, an agent, a player…"
END2 = cut('END2', 'MAR', 46.9, 1.3, fo=.15)     # "Yo quiero salir."

# ================================================================ COLD OPEN
SB(END1, [(1.2, VP(0, base=25.3, slate='17 · 12 · 2026 — Copa del Rey · mixed zone', lt=None)), (1, VP(0, base=25.3)), (1, VP(0, base=25.3)), (1.1, VP(0, base=25.3, lt=['Endrick', 'Real Madrid · 20 years old'])), (1.3, VP(0, base=25.3))],
   [[0, 3.0, '“Of course, ' + LM % 'I want to leave' + '.'], [3.0, 6.0, 'I want to get minutes, to play.'], [6.0, 10.7, 'But let’s see what they’re going to do.'],
    [10.7, 14.7, 'I have faith that I’ll be able to leave, that I’ll be able to play.'], [14.7, 18.7, 'Let’s see what happens.'], [18.7, 22.7, 'I want to leave. I want to play.'],
    [22.7, 26.7, 'I have faith in God that everything will go well,'], [26.7, 31.7, 'and at the end of December, or the end of January, I leave'],
    [31.7, 36.7, 'so I can play, and ' + LM % 'do well with my football' + '.”']], tail=.1)
SB(MOU1, [(1, V('MOU', 1148.8, slate='16 · 12 · 2026 — Real Madrid press conference', acc='rma', s=[1.0, 1.08], f=[50, 30]))],
   [[0, 3.4, '“Real Madrid has said what it had to say.'], [3.4, 6.3, LM % 'The player will stay' + '.”']], tail=.4)
B('O01', [(1, G('split', limg='e_bw.jpg', lpos='50% 30%', lk='17 DEC 2026', lt='“I WANT TO LEAVE”', lacc='lime', rimg='mou_rm5.jpg', rpos='50% 25%', rk='16 DEC 2026', rt='“HE WILL STAY”', racc='risk', fs=64))])
B('O02', [(1, V('MOU', 1102.0, s=[1.05, 1.12], f=[50, 30], bw=1)), (1.1, P('e_cele.jpg', pos='50% 25%', s=[1.0, 1.08], f=[50, 25], crest='rma', crests=100)), (1, P('e_tunnel.jpg', pos='50% 30%', s=[1.0, 1.08], f=[50, 30]))])
B('O03', [(1, P('mou_che_suit.jpg', pos='50% 20%', s=[1.0, 1.08], f=[50, 20], bw=1, slate='Chelsea · 2013', acc='risk', crest='che', crests=100)), (1.2, G('print', img='kdb_che_sign.jpg', cap='Kevin De Bruyne · Chelsea', year='2012–2014', w=1100, h=660, pos='50% 40%', rot=-1.5))])
B('O04', [(1, G('print', img='sal_che_d.jpg', cap='Mohamed Salah · Chelsea', year='JANUARY 2014', w=760, h=1000, pos='50% 25%', rot=1.5, crest='che', crests=100)),
          (1.2, G('duo', items=[['kdb_trophy.jpg', 'De Bruyne', 'Manchester City', '50% 22%'], ['sal_trophy.jpg', 'Salah', 'Liverpool', '50% 25%']]))])
SB(OBI1, [(1, PP('mou_che_smile.jpg', 'right', pos='50% 25%', s=[1.0, 1.06], f=[50, 25], lt=['José Mourinho', 'The Obi One Podcast · 2023'], acc='risk', label='Audio · podcast'))],
   [[0, 5.4, '“History proves that ' + LM % 'their option was good' + '.”']], tail=.4)
B('O05', [(1, P('e_bench2.jpg', pos='50% 30%', s=[1.0, 1.08], f=[50, 30])), (1.2, P('anc_end.jpg', pos='40% 30%', s=[1.0, 1.08], f=[40, 30], lt=['Carlo Ancelotti', 'Brazil head coach'], acc='lime'))])
SB(ANC1, [(1, V('LYP', 0, base=1251.9, slate='05 · 01 · 2026 — Lyon presentation', s=[1.0, 1.06], f=[45, 25])), (1, V('LYP', 0, base=1251.9, s=[1.06, 1.12], f=[45, 25]))],
   [[0, 3.6, '“His advice was: leave, play,'], [3.6, 7.0, 'develop your football somewhere you can play,'], [7.0, 11.2, 'somewhere ' + LM % 'you can be happy' + '.”']], tail=.3)
B('O06', [(1, P('l_heart.jpg', pos='50% 25%', s=[1.0, 1.08], f=[50, 25], crest='oly', crests=100)), (1, P('b_point.jpg', pos='50% 20%', s=[1.06, 1.0], f=[50, 20]))], gap=.8)
place(dict(type='title3', img='e_corner_bw.jpg', pos='50% 30%'), t, t + 4.4); t += 4.6

CHS = []
def CH(n, title, img, acc='lime', d=3.0, pos='50% 30%'):
    global t
    CHS.append(round(t, 3)); place(dict(type='chapter', kicker=n, title=title, img=img, acc=acc, pos=pos), t, t + d); t += d + .25

# ================================================================ 1 · THE BOY WHO SILENCED WEMBLEY
CH('CHAPTER ONE', 'THE BOY WHO<br>SILENCED WEMBLEY', 'b_2024.jpg', pos='50% 62%')
B('A01', [(1, V('ENG', 320.5, slate='Wembley · 23 March 2024', s=[1.0, 1.05], f=[50, 50])), (1.1, PP('b_15.jpg', 'right', pos='50% 25%', lt=['Endrick', 'Brazil · 17 years old'], acc='lime'))])
SB(GOAL, [(1.1, V('ENG', 297.0, s=[1.0, 1.05], f=[60, 50])), (1, V('ENG', 302.0, s=[1.0, 1.06], f=[50, 35]))], tail=.0)
B('A02', [(1, V('ENG', 316.0, s=[1.0, 1.06], f=[45, 45], bw=1)), (1, V('ENG', 305.0, s=[1.0, 1.06], f=[50, 35]))])
B('A03', [(1, G('number', n='17', kicker='Wembley · 23 March 2024', acc='lime', cap='YEARS AND 246 DAYS OLD', sub='Youngest man to score for a national team at Wembley', img='b_wembley.jpg', pos='30% 20%'))])
B('A04', [(1, V('ENG', 334.4, s=[1.0, 1.05], f=[55, 35])), (1, P('e_pres.jpg', pos='50% 30%', s=[1.0, 1.08], f=[50, 30], slate='Bernabéu · July 2024', acc='rma', crest='rma', crests=100)),
          (1.2, G('split', limg='e_rm_smile.jpg', lpos='50% 20%', lk='ARRIVES JULY 2024', lt='ENDRICK', lacc='lime', rimg='mbappe_a.jpg', rpos='50% 20%', rk='ARRIVES JULY 2024', rt='MBAPPÉ', racc='rma', fs=84))])

# ================================================================ 2 · THE MAN WHO TOLD HIM TO LEAVE
CH('CHAPTER TWO', 'THE MAN WHO<br>TOLD HIM TO LEAVE', 'anc_suit2.jpg', pos='50% 25%')
B('B01', [(1, PP('anc_rm.jpg', 'left', pos='50% 25%', s=[1.0, 1.06], lt=None, slate='Real Madrid · 2024–25', acc='rma')), (1, P('e_trophy.jpg', pos='50% 20%', s=[1.0, 1.08], f=[50, 20]))])
B('B02', [(1, P('anc_bra.jpg', pos='50% 25%', s=[1.0, 1.08], f=[50, 25], slate='Brazil · from June 2025', acc='lime')), (1, P('e_bench.jpg', pos='50% 40%', s=[1.06, 1.14], f=[50, 40], bw=1)),
          (1.2, G('number', n='99', kicker='Under Xabi Alonso · first half of 2025–26', acc='risk', cap='MINUTES', sub='The World Cup was six months away', img='e_jacket.jpg', pos='50% 25%'))])
B('B03', [(1, V('LYP', 1220.0, slate='Lyon · 5 January 2026', s=[1.0, 1.05], f=[45, 25]))], gap=.3)
SB(ANC2, [(1, V('LYP', 0, base=1229.3, lt=['Endrick', 'Presentation · Olympique Lyonnais'], s=[1.0, 1.05], f=[45, 25])), (1, V('LYP', 0, base=1229.3, s=[1.07, 1.12], f=[45, 25])), (1, V('LYP', 0, base=1229.3, s=[1.0, 1.06], f=[45, 25]))],
   [[0, 1.4, '“Yes, I spoke to him, of course.'], [1.4, 9.4, 'He gave me some instructions on what I could do to improve.'], [9.4, 15.2, 'It was something that really ' + LM % 'touched my heart' + ','],
    [15.2, 22.4, 'because when he told me what I could do, I followed his advice.”']], tail=.2)
SB(ANC3, [(1, V('LYP', 1267.8, s=[1.0, 1.06], f=[45, 25]))], [[0, 4.4, '“The decision came from me too,'], [4.4, 8.8, 'but of course Carlo had a little to do with it. ' + LM % 'He’s a great coach' + '.”']], tail=.4)
B('B04', [(1, V('LYF', 149.3, s=[1.0, 1.05], f=[50, 30], crest='oly', crests=100)), (.9, V('LYF', 151.7, s=[1.0, 1.05], f=[60, 30])), (1, G('split', limg='mbappe_b.jpg', lpos='50% 20%', lk='MADRID', lt='WATCH', lacc='rma', rimg='l_point.jpg', rpos='50% 30%', rk='LYON', rt='DECIDE', racc='lime', fs=96)),
          (1, V('LYF', 165.7, s=[1.0, 1.05], f=[50, 40])), (1, V('LYF', 209.8, s=[1.0, 1.05], f=[50, 35]))])

# ================================================================ 3 · ANCELOTTI WAS RIGHT
CH('CHAPTER THREE', 'ANCELOTTI<br>WAS RIGHT', 'l_big.jpg', pos='50% 20%')
B('C01', [(1, P('l_play.jpg', pos='50% 30%', s=[1.0, 1.08], f=[50, 30], slate='Olympique Lyonnais · 2026', acc='lime', crest='oly', crests=100))], gap=.2)
B('C02', [(1, G('list', title='Lyon · 2026', acc='lime', items=[['21 GAMES', ''], ['8 GOALS', ''], ['8 ASSISTS', '']], at=[.1, .9, 1.8], note='All competitions'))], gap=.6)
B('C03', [(1, P('anc_press.jpg', pos='50% 25%', s=[1.0, 1.08], f=[50, 25], slate='18 May 2026 · World Cup squad', acc='lime')), (1.1, PP('b_24.jpg', 'right', pos='50% 20%'))])
B('C04', [(1, P('b_ball.jpg', pos='50% 20%', s=[1.08, 1.0], f=[50, 20])), (1, V('MOU', 1138.0, s=[1.0, 1.06], f=[50, 30], lt=['José Mourinho', 'Real Madrid head coach'], acc='rma')), (1, P('e_back16.jpg', pos='50% 30%', s=[1.0, 1.06], f=[50, 30], bw=1))])

# ================================================================ 4 · ONE NIGHT IN ROME
CH('CHAPTER FOUR', 'ONE NIGHT<br>IN ROME', 'e_rm_d.jpg', pos='50% 25%')
B('D01', [(1, G('match', home='rom', away='rma', score='3–1', kicker='Stadio Olimpico · 14 October 2026', acc='risk', names='ROMA · REAL MADRID', src='Champions League · 83rd minute')),
          (1, P('e_rm_walk.jpg', pos='50% 30%', s=[1.0, 1.08], f=[50, 30]))])
B('D02', [(1, P('e_rm_cele2.jpg', pos='50% 25%', s=[1.0, 1.1], f=[50, 25])), (1.2, G('match', home='rom', away='rma', score='3–4', kicker='Full time', acc='lime', names='ROMA · REAL MADRID', stamp='ENDRICK · MAN OF THE MATCH', stampAt=1.6, src='Goals: Espí 83′, Endrick 87′, Rüdiger 89′ · Source: realmadrid.com'))])
B('D03', [(1, V('MOU', 440.0, s=[1.0, 1.06], f=[50, 30])), (1, P('e_cele3.jpg', pos='50% 20%', s=[1.12, 1.2], f=[50, 20], bw=1))])
B('D04', [(1, G('split', limg='e_rm_g.jpg', lpos='50% 25%', lk='WHAT MOURINHO SEES', lt='THE SUB', lacc='rma', rimg='e_back9.jpg', rpos='50% 25%', rk='WHAT ENDRICK WANTS', rt='THE STARTER', racc='lime', fs=96)),
          (1, PP('e_wave.jpg', 'right', pos='50% 25%'))])

# ================================================================ 5 · THE WARNING
CH('CHAPTER FIVE', 'THE WARNING<br>NOBODY HEARD', 'e_back9b.jpg', acc='risk')
B('E01', [(1, PP('b_small.jpg', 'right', pos='50% 20%', slate='Singapore · 10 November 2026', acc='lime'))], gap=.3)
SB(NOV1, [(1, PP('b_ball2.jpg', 'left', pos='50% 20%', s=[1.02, 1.08], lt=None, label='Audio · Brazil press conference'))],
   [[0, 3.6, '“But to get there,'], [3.6, 8.2, 'we also need to ' + LM % 'do well at our clubs' + ', to be here.”']], tail=.3)
B('E02', [(1, G('duo', items=[['mbappe_c.jpg', 'Mbappé', 'Real Madrid', '50% 20%'], ['mou_rm.jpg', 'Mourinho', 'Real Madrid', '50% 25%'], ['l_point2.jpg', 'Lyon', '2026', '50% 25%']], bw=1))])
B('E03', [(1, G('number', n='2', kicker='Endrick · 2026–27 · by 17 December', acc='risk', cap='STARTS · ≈260 MINUTES', sub='Less than three full matches', img='e_walkbag.jpg', pos='50% 25%')), (1, P('e_rm_b.jpg', pos='50% 25%', s=[1.0, 1.08], f=[50, 25], bw=1))])
B('E04', [(1, G('doc', pub='INSTAGRAM', date='DECEMBER 2026', by='A POST BY ENDRICK’S AGENT', title='Endrick’s agent', lines=['“…if at least they let him play.”'], hl=.2, hs=1.0, zoom=.08, fs=60, label='Endrick’s agent · as quoted at the press conference · 16 Dec 2026'))], gap=.2)
SB(MOU2, [(1, V('MOU', 453.3, s=[1.0, 1.07], f=[50, 30], lt=['José Mourinho', '16 December 2026'], acc='rma'))],
   [[0, 3.6, '“What I’m saying is: if his agent'], [3.6, 10.2, 'gives him ' + LM % 'psychological calm' + ', maybe he’ll play more.”']], tail=.3)
B('E05', [(1, P('mou_che_blue.jpg', pos='50% 20%', s=[1.0, 1.1], f=[50, 20], bw=1, slate='Chelsea · 2013', acc='risk', crest='che', crests=100))])

# ================================================================ 6 · THE GHOSTS OF STAMFORD BRIDGE
CH('CHAPTER SIX', 'THE GHOSTS OF<br>STAMFORD BRIDGE', 'sal_che_c.jpg', acc='risk', pos='50% 20%')
B('F01', [(1, G('print', img='kdb_svw.jpg', cap='Werder Bremen · loan', year='2012–13', w=1050, h=680, rot=-1.5, crest='svw', crests=100)), (1, PP('mou_che_a.jpg', 'right', pos='50% 20%', slate='Stamford Bridge · summer 2013', acc='risk'))])
SB(OBI2, [(1, PP('mou_che_jm.jpg', 'left', pos='50% 25%', s=[1.0, 1.06], lt=None, label='Audio · The Obi One Podcast · 2023')), (1, G('print', img='kdb_che_run.jpg', cap='Kevin De Bruyne · Chelsea', year='2013', w=520, h=560, pos='50% 25%', rot=1.5, crest='che', crests=90))],
   [[0, 4.6, '“Kevin should go on loan to a German club.'], [4.6, 8.7, 'And I told the club: no, ' + LM % 'I want him with me' + '.'], [8.7, 10.9, 'He stays with me.”']], tail=.3)
B('F02', [(1, PP('kdb_che_b.jpg', 'center', pos='50% 25%', bw=1)), (1, G('print', img='kdb_wob.jpg', cap='VfL Wolfsburg', year='JANUARY 2014', w=1050, h=660, rot=-1.5, crest='wob', crests=100)),
          (1, P('kdb_city.jpg', pos='50% 30%', s=[1.0, 1.08], f=[50, 30], crest='mci', crests=100)), (1.1, G('number', n='6', kicker='Kevin De Bruyne · Manchester City', acc='sky', cap='PREMIER LEAGUE TITLES', img='kdb_pep.jpg', pos='50% 30%'))])
B('F03', [(1, PP('sal_che_b.jpg', 'right', pos='50% 25%', slate='Chelsea · January 2014', acc='risk', crest='che', crests=90))], gap=.2)
SB(OBI3, [(1, G('print', img='mou_che_luca.jpg', cap='José Mourinho · Stamford Bridge', year='2013–14', w=900, h=520, pos='50% 35%', rot=-1.5, label='Audio · The Obi One Podcast · 2023')), (1, PP('sal_che_a.jpg', 'right', pos='50% 25%', s=[1.0, 1.06]))],
   [[0, 3.3, '“I bought Salah.'], [3.3, 7.3, 'I told them: buy that guy.'], [7.3, 9.8, 'He was going from Basel to Liverpool,'], [9.8, 15.2, 'and I ' + LM % 'made a war' + ' to make him come to Chelsea.”']], tail=.3)
B('F04', [(1, G('duo', items=[['sal_roma.jpg', 'Roma', '2015–2017', '50% 25%'], ['sal_lfc2.jpg', 'Liverpool', 'from 2017', '50% 22%']]))])
B('F05', [(1, P('sal_ucl.jpg', pos='50% 25%', s=[1.0, 1.08], f=[50, 25], crest='liv', crests=100)), (1, P('kdb_city2.jpg', pos='50% 30%', s=[1.08, 1.0], f=[50, 30], crest='mci', crests=100))])
SB(OBI4, [(1, Q('mou_bw.jpg', '“They left because they didn’t want to wait. ' + LM % 'History proves that their option was good' + ', because they did the career that they did.”', 'José Mourinho', 'The Obi One Podcast · 2023', acc='risk', kicker='Audio · on the record'))], [], tail=.3)
B('F06', [(1, P('mou_rm2.jpg', pos='50% 25%', s=[1.0, 1.06], f=[50, 25], bw=1))], gap=.2)
SB(OBI5, [(1, Q('mou_che_train.jpg', '“Sometimes kids make decisions like that because ' + LM % 'they don’t have the patience' + ' to wait for the right moment. And sometimes their career goes in the wrong direction.”', 'José Mourinho', 'The Obi One Podcast · 2023', acc='risk', kicker='The warning'))], [], tail=.3)
B('F07', [(1, P('e_pink.jpg', pos='50% 30%', s=[1.08, 1.16], f=[50, 30], bw=1))], gap=.6)

# ================================================================ 7 · MOURINHO'S DILEMMA
CH('CHAPTER SEVEN', 'MOURINHO’S<br>DILEMMA', 'mou_rm4.jpg', acc='rma')
B('G01', [(1, P('mbappe_wide.jpg', pos='50% 30%', s=[1.0, 1.08], f=[50, 30], crest='rma', crests=100)), (1, V('MOU', 1132.0, s=[1.0, 1.06], f=[50, 30]))])
SB(MOU3, [(1, V('MOU', 0, base=1113.2, s=[1.0, 1.06], f=[50, 30])), (1, V('MOU', 0, base=1113.2, s=[1.08, 1.14], f=[50, 30]))],
   [[0, 2.6, '“Real Madrid is much bigger'], [2.6, 5.2, 'than a coach,'], [5.2, 9.0, 'much bigger than an agent, ' + LM % 'much bigger than a player' + '.'], [9.0, 15.8, 'Real Madrid has already said what it thinks about the player’s future.”']], tail=.4)
B('G02', [(1, G('split', limg='e_rm_e.jpg', lpos='50% 20%', lk='REAL MADRID', lt='6 MONTHS', lacc='rma', rimg='l_portrait.jpg', rpos='50% 25%', rk='ENDRICK', rt='6 YEARS', racc='lime', fs=120)), (1, P('e_rm_c.jpg', pos='50% 25%', s=[1.0, 1.08], f=[50, 25], bw=1))])
B('G03', [(1, G('transfer', img='e_rm_f.jpg', pos='50% 30%', rows=[['rma', 'mil', 'JANUARY 2027?', 'MILAN', '#fff', 'Interested · no agreement'], ['rma', 'rma', 'CONTRACT UNTIL', '2030', 'var(--lime)', 'Madrid will not release him']], gap=1.4, src='As reported · December 2026'))])

# ================================================================ 8 · THE PRICE OF WAITING
CH('CHAPTER EIGHT', 'THE PRICE<br>OF WAITING', 'e_bw3.jpg')
B('H01', [(1, G('print', img='anc_end2.jpg', cap='Ancelotti & Endrick', year='BRAZIL', w=1100, h=740, pos='50% 30%', rot=-1.5, bw=1)), (1, P('l_knee.jpg', pos='50% 30%', s=[1.0, 1.06], f=[50, 30])), (1, PP('b_small2.jpg', 'center', pos='50% 20%', bw=1))])
B('H02', [(1, P('mou_rm3.jpg', pos='50% 25%', s=[1.0, 1.08], f=[50, 25], bw=1))])
B('H03', [(1, G('duo', items=[['kdb_city3.jpg', '', '', '50% 25%'], ['l_slide.jpg', '', '', '50% 30%'], ['sal_lfc.jpg', '', '', '50% 25%']], bw=1))])
B('H04', [(1, G('word', img='e_bwcorner2.jpg', pos='50% 30%', word='THE SAME MISTAKE?', sub='Or has Mourinho learned from the past?', f=[50, 30]))], gap=.6)
SB(END2, [(1, P('e_rm_tall.jpg', pos='50% 25%', s=[1.12, 1.16], f=[50, 25], bw=1))], [[0, 1.3, '“' + LM % 'I want to leave' + '.”']], tail=1.0)
place(dict(type='end'), t, t + 10); t += 10

json.dump(dict(T0=0, END=round(t, 3), shots=shots), open('build/timeline.json', 'w'))
open('timeline.js', 'w').write('window.TL = ' + json.dumps(dict(T0=0, END=round(t, 3), shots=shots)) + ';')
json.dump(dict(END=round(t, 3), events=audio, chapters=CHS), open('build/audio.json', 'w'), indent=0)
imgs = [s.get('img') for s in shots if s.get('img')]
print('shots', len(shots), 'end', round(t, 1), 'chapters', CHS)
print('photo repeats:', {i: imgs.count(i) for i in set(imgs) if imgs.count(i) > 1})
