#!/usr/bin/env python3
"""Full film of 'The Unthinkable Is Happening to Manchester United' -> timeline.js + build/audio.json (cold open = approved preview v4)"""
import json, os, subprocess, hashlib
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
DUR = json.load(open('assets/vo/durations.json'))
SRC = {'DEB': 'assets/real/debate.mp4', 'SLAP': 'assets/real/slap.mp4', 'CN': 'assets/real/carra_new.mp4', 'PP': 'assets/real/poch_pre.mp4', 'PAL': 'assets/real/poch_palace.mp4',
       'MNF': 'assets/real/carra_mnf.mp4', 'NC': 'assets/real/nev_circus.mp4', 'FF': 'assets/real/fergie_fan.mp4'}
CROP = {'DEB': '576:324:32:0', 'SLAP': '960:540:120:650', 'CN': None, 'PP': None, 'PAL': '1536:864:192:216', 'MNF': None, 'NC': '1080:608:0:180', 'FF': None}     # crops remove score bug / fan-repost captions
# Sky Super Sunday studio close-ups only; no match footage (Premier League) from these uploads
OK = {'DEB': [(330, 340), (918, 926), (1070, 1078), (1220, 1228), (1235, 1243)], 'SLAP': [(5.5, 8.9), (9, 15), (21, 26.5)], 'CN': [(1138.2, 1149.4), (1173.6, 1186)],
      'PP': [(1400, 1441.6), (1441.6, 1458), (690, 747)], 'PAL': [(95, 121.6), (121.6, 125), (166, 181.5)],
      'MNF': [(346.8, 353.0), (353.5, 366), (735, 750), (1806, 1822)],
      'NC': [(2.9, 4.4), (6.0, 8.4), (8.5, 10.0), (12.0, 14.3), (16.9, 20.3), (22.0, 24.3), (32.6, 37.3), (41.0, 44.3)], 'FF': [(109, 125)]}

shots, audio, used = [], [], set()
t = 0.0
def seq(src, ss, d):
    w = next((w for w in OK[src] if w[0] <= ss < w[1]), None); assert w, f'{src} {ss} not a clean studio window'
    n_s = min(d + .1, w[1] - ss); key = f'{src}_{ss}_{round(n_s, 2)}'; assert key not in used, key; used.add(key)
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
def B(bid, parts, gap=.3):
    global t
    d = DUR[bid]; audio.append(dict(f=f'assets/vo/{bid}.mp3', at=round(t, 3), kind='vo')); span = d + gap; W = sum(w for w, _ in parts); a = t
    for w, sp in parts: b = a + span * w / W; place(sp, a, b); a = b
    t += span
def SB(wav, spec, subs, tail=.2):
    global t
    d = wavdur(wav); audio.append(dict(f=wav, at=round(t, 3), kind='nat'))
    parts = spec if isinstance(spec, list) else [(1, spec)]; W = sum(w for w, _ in parts); a = t; span = d + tail
    for w, sp in parts:
        b = a + span * w / W; off = a - t
        sp = dict(sp); sp['subs'] = [[x - off, y - off, z] for x, y, z in subs if y - off > 0 and x - off < b - a]; place(sp, a, b); a = b
    t += span
CHS = []
def CH(kicker, title, img, acc='lime', d=2.6):
    global t
    CHS.append(round(t, 3))
    audio.append(dict(f='sfx:boom', at=round(t, 3), kind='sfx')); place(dict(type='chapter', kicker=kicker, title=title, img=img, acc=acc), t, t + d); t += d
P = lambda img, **k: dict(type='photo', img=img, **k)
G = lambda ty, **k: dict(type=ty, **k)
MON = lambda src, ss, **k: dict(dict(type='monitor', vsrc=src, ss=ss, kicker='Sky Sports · Super Sunday · 22 Nov 2026', acc='risk'), **k)

# ============================================================ COLD OPEN
SB('assets/vo/CAR1.wav', [(1, MON('CN', 1138.4, kicker='Sky Sports · after Newcastle 2–1 Man Utd · 2 Dec 2026', lt=['Jamie Carragher', 'Sky Sports pundit · former Liverpool captain'])),
   (1.05, MON('CN', 1173.8, kicker='Sky Sports · after Newcastle 2–1 Man Utd · 2 Dec 2026'))],
   [[0, 6.2, '“If that shirt those players are wearing didn’t have a Manchester United badge on,'], [6.2, 9.6, 'and had another badge… let’s say a promoted team,'], [9.6, 15, 'we’d be saying this team is <span style="color:var(--lime)">nailed on to go down</span>.”']])
B('M01', [(1, G('results', kicker='Pochettino’s five Premier League games', img='ot_16.jpg', pos='50% 60%', crest='mu_crest.svg', step=.7, cstart=3.9, fstart=7.4,
    rows=[['22 NOV', 'Liverpool (A)', '4–0', 'L'], ['29 NOV', 'Brentford (H)', '0–4', 'L'], ['2 DEC', 'Newcastle (A)', '2–1', 'L'], ['5 DEC', 'Coventry (H)', '3–1', 'W'], ['13 DEC', 'Crystal Palace (A)', '2–1', 'L']],
    counters=[[32, 'GOALS CONCEDED IN 15 GAMES', 'var(--risk)'], [8, 'DEFEATS · 0 AWAY WINS', '#fff']],
    final='11 POINTS · <span style="color:var(--risk)">19TH</span> · LEVEL WITH THE BOTTOM CLUB', src='Source: Premier League, 14 Dec 2026 · scores shown home–away'))])
B('M02', [(1, G('statement2', img='ot_19.jpg', pos='50% 60%', gap=.45, lines=['SO WHY WON’T', 'ANYONE', '<span style="color:var(--risk)">SAY THE WORD?</span>']))])
B('M03', [(1, MON('SLAP', 9.0))])
SB('assets/vo/CAR2.wav', MON('DEB', 920.4, lt=['Jamie Carragher', 'Liverpool 4–0 Man Utd · Sky Sports']), [[0, 3.2, '“No one believes they are. <span style="color:var(--lime)">No one will say they are.</span>”']])
SB('assets/vo/NEV1a.wav', MON('DEB', 1223.3), [[0, 2.2, '“You wonder how low it can get…”']], tail=.1)
SB('assets/vo/NEV1b.wav', MON('DEB', 1237.0), [[0, 4.8, '“This is actually the worst Manchester United have ever been <span style="color:var(--lime)">in 53 years</span>. It’s a fact.”']])
SB('assets/vo/KEA.wav', MON('SLAP', 6.1, lt=['Roy Keane', 'Former Manchester United captain']), [[0, 2.5, '“<span style="color:var(--lime)">Take responsibility</span> for your decisions.”']], tail=.1)
SB('assets/vo/WAKE.wav', MON('SLAP', 21.9), [[0, 4, '“Wake up. Wake up. <span style="color:var(--lime)">You play for Man United.</span>”']])
B('M04', [(1, P('nev_27.jpg', pos='50% 30%', f=[45, 35], s=[1.0, 1.08]))])
SB('assets/vo/NEVDENY.wav', MON('DEB', 1073.0), [[0, 3.3, '“I don’t believe they’re in a <span style="color:var(--lime)">relegation fight</span>, Dave.”']], tail=.4)
B('M05', [(1, G('statement2', img='car_07.jpg', pos='50% 30%', gap=.9, lines=['THREE LEGENDS.', '<span style="color:var(--risk)">ONE MISSING WORD.</span>']))])
B('M06', [(1, P('ot_23.jpg', pos='50% 50%', s=[1.0, 1.08], f=[40, 50], slate='Old Trafford', acc='risk'))])
B('M07', [(1.4, G('number', n='88%', kicker='Bottom of the Premier League on Christmas Day', acc='risk', cap='WERE RELEGATED', sub='Next: Arsenal (A), Sunday 20 December', img='ot_18.jpg', pos='50% 50%', src='Source: Sky Sports, 14 Dec 2026')), (1, P('ot_19.jpg', pos='50% 60%', s=[1.0, 1.1], f=[50, 60]))])


R = '<span style="color:var(--risk)">%s</span>'
LM = '<span style="color:var(--lime)">%s</span>'
V = lambda src, ss, **k: dict(type='video', vsrc=src, ss=ss, **k)
PLT = ['Mauricio Pochettino', 'Manchester United manager']

# ============================================================ 1 · A NORMAL WEEKEND
CH('CHAPTER 1', 'A NORMAL<br>WEEKEND', 'ot_rain.jpg')
B('N01', [(1, G('match', home='mun', away='bre', score='0–4', kicker='Premier League · Old Trafford · Saturday 29 November', stamp='BRENTFORD’S FIRST WIN HERE SINCE 1937', img='ot_05.jpg'))])
B('N02', [(1, P('ot_12.jpg', pos='50% 50%', s=[1.0, 1.1], f=[50, 50], tag='“NOT FIT TO WEAR THE SHIRT”', crest='mun'))])
B('N03', [(1, G('print', img='kea_11.jpg', cap='Roy Keane · Sky Sports', year='29 NOV 2026', bw=1, w=760, h=860, pos='50% 30%', rot=2, crest='mun'))])
B('N04', [(1, G('quote', img='kea_cap.jpg', pos='50% 20%', kicker='Sky Sports · after United 0–4 Brentford', acc='risk', who='Roy Keane', src='Former Manchester United captain',
    text='A 4–0 at home defeat just seems like a ' + LM % 'normal weekend' + ' now… Just when you sit here saying it can’t get any worse, ' + LM % 'then it does.' ))])
B('N05', [(1.3, G('match', home='new', away='mun', score='2–1', kicker='Premier League · St James’ Park · 2 December', stamp='FIRST SINCE 1921 TO LOSE HIS FIRST THREE', stampAt=2.2, img='ot_14.jpg')),
          (1, MON('CN', 1181.9, kicker='Sky Sports · Newcastle 2–1 Man Utd · 2 Dec 2026', crest='mun'))])
B('N06', [(1, G('statement2', img='ot_night.jpg', pos='50% 60%', gap=.6, lines=['A 4–0 HOME DEFEAT', 'HAS BECOME', R % 'NORMAL.']))])

# ============================================================ 2 · THE MAN WHO SAID IT
CH('CHAPTER 2', 'THE MAN<br>WHO SAID IT', 'ot_aerial.jpg')
B('P01', [(1, V('PP', 1426.0, lt=['Mauricio Pochettino', 'Press conference · Carrington · 4 Dec 2026'], acc='risk', crest='mun', s=[1.0, 1.06], f=[50, 35]))])
SB('assets/vo/POCH1.wav', V('PP', 1441.7, s=[1.04, 1.12], f=[50, 35]), [[0, 3.6, '“I am realistic, because we need to ' + LM % 'see the reality' + '.'], [3.6, 9.6, 'If we don’t know where we are, in which place we are, who we are,'], [9.6, 15.4, 'it’s difficult to take the right decision.”']])
B('P02', [(1, P('poch_car.jpg', pos='50% 50%', s=[1.0, 1.1], f=[60, 45], label='Carrington · December 2026'))])
SB('assets/vo/POCH2.wav', V('PP', 721.4, s=[1.0, 1.1], f=[50, 35], crest='mun'), [[0, 2.2, '“That is Manchester United.'], [2.2, 5.0, 'And the ' + LM % 'history is massive' + ', this badge.'],
    [5.0, 11.0, 'And maybe it’s not that powerful, you know, that badge, to cope with everything.'], [11.0, 19.5, 'It’s not only because we have the badge here we are going to cope with all this trouble situation.'], [19.5, 25, 'The history that we have, ' + LM % 'it’s not enough' + '.”']])
B('P03', [(1, G('split', limg='protest.jpg', lk='THE REALITY', lt='19TH · 11 PTS', lacc='risk', rimg='statue_ap.jpg', rk='THE HISTORY', rt='3 EUROPEAN CUPS', racc='lime', center='crest/mun.svg', ch=420, fs=76))])
B('P04', [(1, G('statement2', img='ot_dusk.jpg', pos='50% 50%', gap=.5, lines=['THE LAST TIME,', R % 'IT ENDED IN', R % 'THE SECOND DIVISION.']))])

# ============================================================ 3 · THE LAST TIME
CH('CHAPTER 3', 'THE LAST<br>TIME', 'e68_match.jpg')
B('H01', [(1, G('print', img='e68_cup.jpg', cap='European Cup winners · Wembley', year='MAY 1968', bw=1, w=1000, h=760, pos='50% 35%', crest='mun'))])
B('H02', [(1, G('number', n='1974', kicker='Six years later', acc='risk', cap='RELEGATED', sub='Manchester United go down to the Second Division', img='inv74.jpg', pos='50% 50%'))])
B('H03', [(1, G('match', home='mun', away='mci', score='0–1', kicker='First Division · Old Trafford · 27 April 1974', stamp='DENIS LAW · BACK-HEEL', img='e68_best.jpg')),
          (1.3, G('print', img='law74.jpg', cap='Denis Law, now at Manchester City', year='27 APR 1974', w=1200, h=760, rot=-1.5, crest=['mun', 'mci'], crests=100))])
B('H04', [(1, G('statement', text='Law’s goal did not send United down. ' + LM % 'Results elsewhere already had.'))])
B('H05', [(1, P('ot_20.jpg', pos='50% 50%', s=[1.0, 1.1], f=[50, 50], bw=1))])
B('H06', [(1, G('number', n='20TH', kicker='December 2026 · bottom of the table', acc='risk', cap='FIRST TIME SINCE APRIL 1974', img='ot_lights.jpg', pos='50% 50%'))])
SB('assets/vo/SKYSTAT.wav', MON('MNF', 735.6, kicker='Sky Sports News · December 2026', crest='mun'), [[0, 6.6, '“…Manchester United’s own record, because they haven’t found themselves'], [6.6, 14, 'bottom of the league at Christmas since 1936. They also did so in 1930, but in both of those seasons, United were ' + LM % 'relegated' + '.”']])
B('H07', [(1, G('number', n='2 / 2', kicker='Bottom at Christmas · 1930 and 1936', acc='risk', cap='RELEGATED BOTH TIMES', img='ot_scarves.jpg', pos='50% 50%', src='Source: Sky Sports News')), (1, P('fg86_wide.jpg', pos='50% 30%', f=[55, 30]))])

# ============================================================ 4 · THE MAN WHO STARTED AT THE BOTTOM
CH('CHAPTER 4', 'THE MAN WHO STARTED<br>AT THE BOTTOM', 'fg86_look.jpg')
B('F01', [(1, P('fg86_close.jpg', pos='50% 30%', s=[1.02, 1.12], f=[50, 30], lt=['Alex Ferguson', 'Appointed 6 November 1986 · United 21st of 22'], crest='mun')),
          (1, G('match', home='oxf', away='mun', score='2–0', kicker='First Division · Manor Ground · 8 November 1986', stamp='FERGUSON’S FIRST GAME', img='crowd86.jpg'))])
B('F02', [(1, G('number', n='11TH', kicker='Season one · 1986–87', acc='lime', cap='SURVIVAL FIRST', sub='Then he started to build', img='fg_cc_touchline.jpg', pos='50% 30%'))])
B('F03', [(1, P('sp_mic2.jpg', pos='50% 40%', s=[1.0, 1.1], f=[40, 40], lt=['Sir Alex Ferguson', 'Old Trafford · 12 May 2013'], crest='mun'))])
SB('assets/vo/FERG.wav', [(1, V('FF', 109.6, label='Fan footage · Old Trafford · 12 May 2013', s=[1.1, 1.25], f=[50, 50])), (1, P('sp_close3.jpg', pos='50% 35%', s=[1.05, 1.15], f=[45, 35]))],
   [[0.4, 4.3, '“When we had bad times here, the club stood by me.'], [6.4, 10.3, 'All my staff stood by me. The players stood by me.'], [10.4, 15, 'Your job now is to ' + LM % 'stand by our new manager' + '.”']])
B('F04', [(1, P('fg_aj_statue.jpg', pos='50% 40%', s=[1.0, 1.1], f=[50, 40]))])
B('F05', [(1, P('sp_fans.jpg', pos='50% 40%', s=[1.0, 1.08], f=[50, 40])), (1, P('fg_aj_banner.jpg', pos='50% 40%', s=[1.08, 1.0], f=[50, 40]))])
B('F06', [(1, P('fg86_close2.jpg', pos='50% 30%', s=[1.0, 1.12], f=[50, 30], crest='mun'))])

# ============================================================ 5 · THE CIRCUS
CH('CHAPTER 5', 'THE<br>CIRCUS', 'protest.jpg', acc='risk')
B('C01', [(1, P('fan_scream.jpg', pos='50% 30%', s=[1.0, 1.1], f=[50, 30]))])
B('C02', [(.8, V('NC', 3.0, slate='Carrington · 5 December 2026', acc='risk')), (1.2, V('NC', 12.0)), (.8, V('NC', 8.5)),
          (2.2, G('match', home='mun', away='cov', kicker='Premier League · Old Trafford · 5 December', stamp='KICK-OFF DELAYED ~95 MINUTES', stampAt=1.0, img='ot_aerial.jpg'))])
B('C03', [(.9, V('NC', 6.0, slate='The Glazer family', acc='risk')), (1.3, G('print', img='ratcliffe.jpg', cap='Sir Jim Ratcliffe', year='CO-OWNER', w=1100, h=700, pos='50% 40%', rot=1.5)), (1, P('ot_welcome.jpg', pos='50% 50%', s=[1.0, 1.1], f=[50, 50], tag='NEW 100,000-SEAT STADIUM PLAN'))])
B('C04', [(1, G('match', home='mun', away='cov', score='3–1', kicker='Premier League · Old Trafford · 5 December', img='ot_scarves.jpg')), (1, P('nev_19.jpg', pos='50% 25%', s=[1.02, 1.12], f=[50, 25], lt=['Gary Neville', 'Sky Sports · 6 Dec 2026'], crest='mun'))])
SB('assets/vo/NEVC.wav', [(3.3, MON('NC', 16.9, kicker='Sky Sports · 6 Dec 2026')), (2.3, MON('NC', 22.0, kicker='Sky Sports · 6 Dec 2026')), (4.6, MON('NC', 32.6, kicker='Sky Sports · 6 Dec 2026')), (3.2, MON('NC', 41.0, kicker='Sky Sports · 6 Dec 2026'))],
   [[0, 3.2, '“Manchester United, it’s become a ' + LM % 'circus' + ', hasn’t it? On and off the pitch.'], [3.2, 9.6, 'It has become a circus. For a long part of yesterday, Manchester United sat there in mid-December'], [9.6, 16, 'as the ' + LM % '20th team in the Premier League' + '. It’s unbelievable, with the money that’s been spent, the stature of the club.”']])
B('C05', [(1, G('match', home='pal', away='mun', score='2–1', kicker='Premier League · Selhurst Park · 13 December', stamp='BACK LEVEL WITH THE BOTTOM CLUB', stampAt=1.8, img='ot_rain.jpg'))])
B('C06', [(1, P('ot_fan.jpg', pos='50% 50%', s=[1.0, 1.1], f=[40, 60])), (1, V('NC', 44.6 - 0.1) if False else P('ot_flags.jpg', pos='50% 50%', s=[1.08, 1.0], f=[50, 50]))])
SB('assets/vo/SHER.wav', MON('MNF', 1808.0, kicker='Sky Sports · The Premier League Show · Dec 2026', lt=['Tim Sherwood', 'Former Premier League manager'], crest='mun'),
   [[0, 3.0, '“For me, Man United still don’t get relegated.'], [3.0, 9.6, 'I find it very hard to believe that that group of players…'], [9.6, 14, 'that group of players ' + LM % 'cannot get relegated. Impossible.' + '”']])
B('C07', [(1, G('statement2', img='badge_shirt.jpg', pos='50% 40%', gap=.5, lines=['THAT IS NOT ANALYSIS.', R % 'THAT IS THE BADGE', R % 'TALKING.']))])

# ============================================================ 6 · THE LAST LINE OF DEFENCE
CH('CHAPTER 6', 'THE LAST LINE<br>OF DEFENCE', 'bruno_bw.jpg')
B('D01', [(1, G('duo', slate='The case for survival', items=[['bruno_clap.jpg', 'Bruno Fernandes', 'Captain', '50% 25%'], ['mbeumo.jpg', 'Bryan Mbeumo', 'Signed in 2025', '50% 25%']], crest='mun'))])
B('D02', [(1, V('PAL', 108.0, lt=['Mauricio Pochettino', 'After Crystal Palace 2–1 Man Utd · 13 Dec 2026'], acc='risk', crest=['pal', 'mun'], crests=90, s=[1.0, 1.06]))])
SB('assets/vo/POCH3a.wav', V('PAL', 121.7, s=[1.06, 1.1]), [[0, 3.4, '“Are these players good? ' + LM % 'For me, yes.' + '”']], tail=.15)
SB('assets/vo/POCH3b.wav', V('PAL', 166.6, s=[1.0, 1.08]), [[0, 4.4, '“I think we have ' + LM % 'enough quality' + '…'], [4.4, 9.4, 'Now it’s about to work hard and to try to keep believing,'], [9.4, 14.2, 'because if we don’t believe, ' + LM % 'we can give up' + '.”']])
B('D03', [(1, MON('MNF', 347.0, kicker='Sky Sports · Monday Night Football · 14 Dec 2026', lt=['Jamie Carragher', 'Sky Sports'], crest='mun'))])
SB('assets/vo/CAR3.wav', G('print', img='car_06.jpg', cap='Jamie Carragher', year='MNF · 14 DEC 2026', w=560, h=600, pos='50% 25%', rot=-2, label='Audio · Sky Sports'),
   [[0, 4.2, '“They’re not one of the big teams. ' + LM % 'Big team in name' + ', Man United.'], [4.2, 8.8, 'But you can’t keep playing like it’s a top team.”']])
SB('assets/vo/CAR4.wav', MON('MNF', 353.6, kicker='Sky Sports · Monday Night Football · 14 Dec 2026'), [[0, 2.6, '“You stick with your principles? No. Forget principles.'], [2.6, 7.4, 'They brought Pochettino in to do a three, four year job…'], [7.4, 10.6, 'But right now, ' + LM % 'forget the three-year plan. You’ve got to stay in the league.' + '”']])
B('D04', [(1, P('ot_pitchnight.jpg', pos='50% 50%', s=[1.0, 1.12], f=[50, 60], tag='HIGH LINE · SPACE IN BEHIND'))])
B('D05', [(1, G('print', img='tenhag.jpg', cap='Erik ten Hag', year='SACKED OCT 2024', w=1150, h=700, pos='50% 40%', rot=1.5, crest='mun'))])

# ============================================================ 7 · THE UNTHINKABLE
CH('CHAPTER 7', 'THE<br>UNTHINKABLE', 'ot_aj_facade.jpg', acc='risk')
B('V01', [(1, G('statement', text='So here is the ' + R % 'uncomfortable truth.'))])
B('V02', [(1, P('fan_stand.jpg', pos='50% 50%', s=[1.0, 1.1], f=[50, 50]))])
B('V03', [(1, G('list', title='What has to change', acc='risk', at=[.2, 3.9, 7.6, 10.4], items=[['The players', 'Defend like a team at the bottom'], ['The manager', 'Win ugly before building anything beautiful'], ['The legends', 'Finish their sentences'], ['The supporters', 'A 52-year-old memory is not a guarantee']]))])
B('V04', [(1, G('split', limg='inv74.jpg', lk='1974', lt='TOO LATE', lacc='risk', rimg='fg86_close.jpg', rk='1986', rt='SURVIVE FIRST', racc='lime', fs=80))])
B('V05', [(1, G('match', home='ars', away='mun', kicker='Next · Emirates Stadium · Sunday 20 December', stamp='11 PTS · 15 GAMES · 19TH', stampAt=.9, img='ot_lights.jpg'))])
B('V06', [(1, P('badge_shirt.jpg', pos='50% 45%', s=[1.25, 1.0], f=[50, 45]))])
B('V07', [(1, G('statement2', img='ot_dusk2.jpg', pos='50% 50%', gap=.45, lines=['THE UNTHINKABLE', 'IS HAPPENING TO', R % 'MANCHESTER UNITED.'], crest='mun'))], gap=1.2)
place(dict(type='end'), t, t + 12); t += 12

json.dump(dict(T0=0, END=round(t, 3), shots=shots), open('build/timeline.json', 'w'))
open('timeline.js', 'w').write('window.TL = ' + json.dumps(dict(T0=0, END=round(t, 3), shots=shots)) + ';')
json.dump(dict(END=round(t, 3), events=audio, chapters=CHS), open('build/audio.json', 'w'), indent=0)
print('shots', len(shots), 'end', round(t, 1), 'chapters', CHS)
