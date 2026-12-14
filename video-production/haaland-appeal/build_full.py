#!/usr/bin/env python3
"""Full film storyboard -> timeline.js (shots for stage_full.html) + audio.json (events for mix_full.py).
The approved 0:00-0:38.5 opening is the preview (stage.html, frames in build/anim, VO in assets/vo/pre)."""
import json, os, subprocess, hashlib
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
DUR = json.load(open('assets/vo/durations.json'))
SRC = {'FILM': 'assets/real/contract_film.mp4', 'INT': 'assets/real/contract_interview.mp4', 'MAR': 'assets/real/maresca_1412.mp4', 'FL': 'assets/real/flick_astv.mp4', 'TR': 'assets/real/train_micd.mp4'}
CROP = {'FILM': None, 'INT': '1280:720:0:0', 'MAR': '1280:720:420:0', 'FL': '1152:648:424:40', 'TR': None}
# contract film: only the clean windows (no Premier League / Champions League inserts)
FILM_OK = [(0, 10.9), (12.5, 15.9), (18.5, 20.4), (23.5, 28.4), (31, 32.9), (36.5, 43.4), (47.5, 53.4), (55, 66.9)]
TR_OK = [(208, 212.6), (214.5, 220.6), (222, 224.9), (225, 230.6), (231, 234.9), (246, 248.6), (259, 262.9), (269, 271), (281, 283.9)]   # Man City training (club film), Haaland close-ups
INT_OK = [(40, 52), (140, 150), (280, 292), (300, 310), (360, 372)]           # studio close-ups only
BANNED_SOURCES = ['sky_appeal', 'match footage', 'flick_rodri video']        # rights plan: never used as picture

def V(src, ss, **k): return dict(kind='video', src=src, ss=ss, **k)
def Pp(img, **k): return dict(type='photo', img=img, **k)
def G(t, **k): return dict(type=t, **k)

T0 = 38.5
shots, audio, used = [], [], set()
t = T0

def seq_for(sp, d):
    src, ss = sp['src'], sp['ss']
    ok = FILM_OK if src == 'FILM' else INT_OK if src == 'INT' else TR_OK if src == 'TR' else [(0, 1e9)]
    win = next((w for w in ok if w[0] <= ss < w[1]), None)
    assert win, f'{src} {ss} outside clean windows'
    n_s = min(d + .1, win[1] - ss)
    key = f"{src}_{ss}_{round(n_s, 2)}"
    assert key not in used, f'take repeated: {key}'; used.add(key)
    name = 'auto_' + hashlib.md5(key.encode()).hexdigest()[:8]
    out = f'assets/seq/{name}'
    if not os.path.exists(out):
        os.makedirs(out)
        vf = (f"crop={CROP[src]}," if CROP[src] else '') + 'scale=1920:1080:flags=lanczos,fps=30'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(ss), '-t', str(n_s), '-i', SRC[src], '-vf', vf, '-q:v', '3', f'{out}/%03d.jpg'], check=True)
    n = len(os.listdir(out))
    p = {k: v for k, v in sp.items() if k not in ('kind', 'src', 'ss')}
    p.update(type='video', seq=name, n=n)
    return p

def place(spec, a, b):
    p = seq_for(spec, b - a) if spec.get('kind') == 'video' else dict(spec)
    shots.append(dict(a=round(a, 3), b=round(b, 3), **p))

def B(bid, parts, gap=.35):
    """narration beat: audio bid, visual parts [(weight, spec)]"""
    global t
    d = DUR[bid]; audio.append(dict(f=f'assets/vo/{bid}.mp3', at=round(t, 3), kind='vo'))
    span = d + gap; W = sum(w for w, _ in parts); a = t
    for w, sp in parts:
        b = a + span * w / W; place(sp, a, b); a = b
    t += span

def SB(wav, spec, subs, tail=.25):
    """real soundbite with original audio"""
    global t
    d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', wav]))
    audio.append(dict(f=wav, at=round(t, 3), kind='nat'))
    spec = dict(spec); spec['subs'] = subs
    place(spec, t, t + d + tail); t += d + tail

def CH(kicker, title, sub, img, acc='lime', d=2.6):
    global t
    audio.append(dict(f='sfx:boom', at=round(t, 3), kind='sfx'))
    place(G('chapter', kicker=kicker, title=title, sub=sub, img=img, acc=acc), t, t + d); t += d

def HOLD(spec, d):
    global t
    place(spec, t, t + d); t += d

# ===================================================================== STORYBOARD
B('A06', [(1, V('TR', 208.0, s=[1.0, 1.06], f=[50, 35], label='Manchester City training')), (1, Pp('lon_17.jpg', pos='50% 40%', slate='London · Monday 14 December 2026', acc='risk', s=[1, 1.1], f=[50, 30]))])

CH('CHAPTER 1 · THE CONTRACT', 'THE CONTRACT', 'The deal that was supposed to settle everything', 'sign_still.jpg', 'city')
B('B01', [(1, V('FILM', 0.2, slate='17 January 2025 · Manchester', acc='city', s=[1.0, 1.08], f=[50, 40])), (1, V('FILM', 23.6, s=[1.06, 1.0], f=[45, 40]))])
B('B02', [(1, Pp('hcity_03.jpg', label='2022 · Arrival', f=[50, 25])), (1, Pp('treb_19.jpg', label='2023 · The treble', f=[45, 30])), (1, V('FILM', 36.6, s=[1.0, 1.06]))])
B('B03', [(1, G('calendar', title='The contract', items=[['2022', 'Arrival'], ['2023', 'Treble'], ['2025', 'New contract', 'var(--city)'], ['2027', 'Old deal would have ended', 'var(--lime)'], ['2034', 'New deal ends', 'var(--city)']], src='Source: Premier League / Manchester City'))])
B('B04', [(1, V('FILM', 55.2, s=[1.0, 1.07], f=[50, 50]))])
B('B05', [(1, V('INT', 44.0, lt=['Erling Haaland', 'City TV · contract interview · Jan 2025'], acc='city')), (1, Pp('flick_24.jpg', f=[50, 28], s=[1.0, 1.08], label='Hansi Flick · Barcelona'))])
B('B06', [(1, G('statement', text='WHAT COULD<br><span style="color:var(--risk)">CHANGE?</span>'))])

CH('DECISION 01', 'THE APPEAL', 'A ruling, an appeal and no sanction yet', 'lon_26.jpg', 'risk')
B('C01', [(1, Pp('lon_26.jpg', pos='50% 45%', slate='London', acc='risk', s=[1, 1.08], f=[60, 35]))])
B('C02', [(1, G('calendar', title='The case', items=[['FEB 2023', 'Charges brought'], ['29 SEP 2026', 'Commission findings', 'var(--risk)']], at=[.2, 1.6], src='Sources: Premier League, Sky Sports')),
          (1, G('number', n='114', kicker='Commission findings · 29 Sep 2026', acc='risk', cap='OF 115 CHARGES PROVEN', sub='80 financial · 34 failure to co-operate · contested by City', src='Source: independent commission decision, published by the Premier League'))])
B('C03', [(1, G('doc', head='SKY SPORTS · FOOTBALL NEWS', date='6 DEC 2026', pre=[92, 70],
          text='The commission ruled the club arranged *“sham” contracts* with a number of their commercial partners, as part of a *“disguised funding scheme”*.',
          post=[88], src='Sky Sports report on the published decision · findings contested by Manchester City'))])
B('C04', [(1, G('doc', head='MANCHESTER CITY · CLUB STATEMENT', date='6 DEC 2026', pre=[80],
          text='“All payments in question were therefore *permissible under the Premier League’s rules* and appropriately accounted for.”',
          post=[90, 64], src='Manchester City statement, 6 Dec 2026')), (1, Pp('hcity_25.jpg', f=[45, 35], label='File photo'))])
B('C05', [(1, G('calendar', title='The process', items=[['1 OCT', 'City lodge appeal'], ['6 DEC', '958-page decision published'], ['14 DEC', 'Hearing begins', 'var(--risk)'], ['BY 24 DEC', 'Hearing must end'], ['≤ 30 DAYS', 'Appeal decision']], at=[.2, 2.2, 5.6, 8.4, 10.2], src='Sources: Premier League rules, Sky Sports'))])
B('C06', [(1, G('statement', text='POINTS DEDUCTION?<br><span style="color:var(--risk)">NOT DECIDED.</span>'))])
B('C07', [(1, G('quote', img='lon_15.jpg', pos='50% 50%', acc='risk', kicker='Sanctions', text='A separate hearing with the independent commission will determine sanctions.', who='Sky Sports', src='Appeal explainer · 14 Dec 2026'))])
B('C08', [(1, V('TR', 231.0, s=[1.04, 1.0], f=[50, 35])), (1, Pp('nou_15.jpg', pos='50% 55%', slate='Barcelona', acc='barca'))])

CH('THE SCENARIOS', 'WHAT COULD<br>HAPPEN?', '', 'ucl_14.jpg', 'risk')
B('D01', [(1, G('scenarios', all=True))])
B('D02', [(1, G('scenarios', hi=0))])
B('D03', [(1, G('scenarios', hi=1))])
B('D04', [(1, G('scenarios', hi=2)), (1.4, G('table', rows=[['Club', '—'], ['Club', '—'], ['Man City', '—', 1], ['Club', '—'], ['Club', '—'], ['Club', '—'], ['Club', '—'], ['Club', '—'], ['Club', '—'], ['Club', '—'], ['Club', '—']], to=9, minus='− ? PTS', after='—'))])
B('D05', [(1, G('scenarios', hi=3))])
B('D06', [(1, V('TR', 225.0, s=[1.0, 1.04], f=[50, 50])), (1, Pp('ucl_15.jpg', f=[50, 22], pos='50% 20%', label='2023 Champions League final · file photo'))])
B('D07', [(1, Pp('ucl_14.jpg', f=[50, 30], s=[1.08, 1.0])), (1, Pp('ucl_19.jpg', panel='right', pos='50% 20%', label='File photo'))])

CH('THE COUNTERPOINT', 'WHY CITY<br>MIGHT NOT SELL', '', 'hcel_06.jpg', 'city')
B('E01', [(1, V('MAR', 120.0, lt=['Enzo Maresca', 'Manchester City manager · press conference · 14 Dec 2026'], acc='city'))])
SB('assets/vo/mar1.wav', V('MAR', 229.6, s=[1.0, 1.04], f=[50, 35], punch=4.2), [[0, 4.2, '“It’s something that thinking about, for me,'], [4.2, 10, 'is a <span style="color:var(--lime)">waste of energy</span>, because I don’t have any idea.”']])
B('E02', [(1, V('MAR', 300.0, s=[1.0, 1.05]))])
SB('assets/vo/mar2a.wav', V('MAR', 253.6, s=[1.0, 1.04], f=[50, 35], punch=4.0), [[0, 3.6, '“If Erling scores in the last minute the other day…'], [3.6, 9, 'if <span style="color:var(--lime)">Khusanov’s post against Barcelona</span> goes inside…']])
SB('assets/vo/mar2b.wav', V('MAR', 269.8, s=[1.04, 1.0], f=[50, 35], punch=5.0), [[0, 5.0, 'I think no one of you is asking: is there any impact on the players?'], [5.0, 10.5, 'I understand the question, I respect the question, but personally <span style="color:var(--lime)">I don’t think so.</span>”']])
B('E03', [(1, V('TR', 214.5, s=[1.0, 1.05], f=[50, 50])), (1, V('TR', 259.0, s=[1.05, 1.0], f=[50, 35])), (1, Pp('hcel_18.jpg', panel='right', pos='50% 25%'))])
B('E04', [(1, G('statement', text='CITY MAY NEED HIM<br><span style="color:var(--city)">EVEN MORE.</span>'))])
B('E05', [(1, G('number', n='13', kicker='Premier League goals · 2026-27', acc='city', cap='MOST IN THE LEAGUE', img='hcel_09.jpg', pos='50% 20%', src='Source: ESPN, 14 Dec 2026'))])
B('E06', [(1, V('TR', 222.0, s=[1.0, 1.05], f=[50, 35])), (1, Pp('hcel_16.jpg', pos='50% 10%', f=[50, 25]))])
B('E07', [(1, Pp('hcity_23.jpg', panel='center', pos='50% 30%', label='File photo'))])

CH('DECISION 02 · THE PLAYER', 'CAN HE<br>LEAVE?', '', 'hcel_11.jpg', 'city')
B('F01', [(1, V('INT', 142.0, lt=['Erling Haaland', 'Manchester City striker'], acc='city')),
          (1.2, G('quote', img='hcel_27.jpg', pos='50% 20%', acc='city', kicker='Haaland on the case', text='It’s a legal battle between the Premier League and Manchester City. It’s a matter that will have to be resolved by a commission.', who='Erling Haaland', src='TV 2 (Norway) · Nov 2026', note='Translated · via SPORT'))])
B('F02', [(1, G('contract'))])
B('F03', [(1, V('INT', 282.0, s=[1.0, 1.05])), (1, V('TR', 246.0, s=[1.0, 1.06], f=[50, 35]))])
B('F04', [(1, G('split', limg='hcel_06.jpg', rimg='desk_still.jpg', lk='Wanting to leave', lt='DESIRE', rk='Being entitled to leave', rt='RIGHT', lacc='city', racc='risk', center='hcel_27_cut.png', band='TWO VERY DIFFERENT THINGS'))])
B('F05', [(1, G('statement', text='NO VERIFIED<br>RELEASE CLAUSE<br><span style="color:var(--risk);font-size:60px">IN THE EVENT OF SANCTIONS</span>'))])
B('F06', [(1, V('FILM', 12.6, s=[1.0, 1.06])), (1, V('FILM', 47.6, s=[1.06, 1.0]))])
B('F07', [(1, G('list', title='For Barcelona, both are needed', acc='barca', items=[['The sporting circumstances', 'A sanction serious enough to change his outlook'], ['A contractual route', 'An agreement City see some advantage in']]))])

CH('THE BARCELONA ANGLE', 'WHAT HAPPENED<br>IN BARCELONA', '', 'nou_00.jpg', 'barca')
B('G01', [(1, Pp('nou_15.jpg', pos='50% 50%', slate='Barcelona · 7 December 2026', acc='barca')), (1, Pp('rod_26.jpg', f=[55, 30], pos='50% 30%', lt=['Rodri', 'Haaland’s former City teammate'], acc='city'))])
SB('assets/vo/rod1.wav', Pp('rod_16.jpg', pos='50% 30%', f=[40, 30], s=[1.0, 1.1], label='Audio · press conference, 7 Dec 2026'), [[0, 5.2, '“I’ve shared a dressing room with Erling for many years…'], [5.2, 12, 'He’s a <span style="color:var(--lime)">goalscoring machine</span> — practically everything he touches in the box goes in.”']])
SB('assets/vo/rod2.wav', Pp('rod_10.jpg', pos='50% 25%', f=[50, 25], s=[1.06, 1.0], label='Audio · press conference, 7 Dec 2026'), [[0, 7, '“Logically, Erling <span style="color:var(--lime)">would fit into any team in the world</span>.”']])
B('G02', [(1, V('FL', 600.4, bw=True, s=[1.0, 1.05])), (1, V('FL', 613.2, s=[1.05, 1.12], subs=[[0, 3, '“Three times, yes.”']]))])
B('G03', [(1, G('minutes'))])
B('G04', [(1, Pp('rap_14.jpg', panel='left', pos='50% 20%', lt=['Raphinha', 'Barcelona captain · scored the winner'], acc='barca')),
          (1.1, G('quote', img='rap_07.jpg', pos='50% 20%', acc='barca', kicker='After the match', text='That would be amazing, oh my God!', who='Raphinha', src='On playing alongside Haaland · 8 Dec 2026 · via ESPN, beIN'))])
B('G05', [(1, Pp('rap_11.jpg', panel='right', pos='50% 20%')), (1, Pp('nou_00.jpg', pos='50% 60%', s=[1.0, 1.1], f=[50, 60]))])
B('G06', [(1, G('split', limg='nou_15.jpg', rimg='rap_14.jpg', rpos='50% 20%', lk='Hypothetical', lt='BARCELONA', rk='Already scoring', rt='+ HAALAND?', lacc='barca', racc='barca', center='hcel_27_cut.png', band='HYPOTHETICAL TRANSFER · NO OFFER REPORTED', ltint='rgba(140,36,68,.35)', rtint='rgba(11,28,70,.4)'))])
B('G07', [(1, Pp('flick_10.jpg', panel='center', pos='50% 20%', label='Hansi Flick · file photo'))])

CH('DECISION 03 · BARCELONA', 'CAN THEY<br>AFFORD HIM?', '', 'lap_00.jpg', 'barca')
B('H01', [(1, Pp('lap_00.jpg', pos='50% 30%', f=[75, 35], s=[1.0, 1.08], lt=['Joan Laporta', 'Barcelona president'], acc='barca'))])
B('H02', [(1, G('list', cols=True, title='What a deal would cost', acc='barca', items=[['TRANSFER FEE', 'Agreed with City'], ['WAGES', 'For one of the best-paid players'], ['CONTRACT LENGTH', 'Years of commitment'], ['REGISTRATION', 'Within LaLiga’s financial controls']], note='No figures shown: none have been verified', at=[.2, 1.4, 2.6, 3.8]))])
B('H03', [(1, G('statement', text='AND THE COST<br>NOBODY COUNTS:<br><span style="color:var(--barca)">THE REST OF THE SQUAD</span>'))])
B('H04', [(1, Pp('rap_07.jpg', panel='left', pos='50% 20%')), (1, Pp('nou_00.jpg', pos='50% 55%', s=[1.1, 1.0], f=[50, 55]))])
B('H05', [(1, G('split', limg='lap_00.jpg', lpos='60% 30%', rimg='flo_01.jpg', rpos='50% 20%', lk='Joan Laporta', lt='BARCELONA', rk='Florentino Pérez', rt='REAL MADRID', lacc='barca', racc='rma', center='hcel_27_cut.png', band='HYPOTHETICAL · NO OFFER FROM EITHER CLUB'))])
B('H06', [(1.2, G('quote', img='hcel_06.jpg', pos='50% 25%', acc='rma', kicker='Opinion · not a report', text='I’m absolutely certain he’ll be in a Real Madrid shirt in the next eighteen months.', who='Gary Neville', src='Stick to Football · 26 Nov 2026')), (1, Pp('flo_12.jpg', pos='50% 40%', label='Real Madrid · file photo'))])

CH('WHAT TO WATCH', 'THE WINDOW<br>MAY CLOSE', '', 'lon_19.jpg' if os.path.exists('assets/photos/lon_19.jpg') else 'lon_15.jpg', 'lime')
B('I01', [(1, V('TR', 269.0, s=[1.0, 1.05], f=[50, 35])), (1, Pp('nou_15.jpg', pos='50% 45%', s=[1.08, 1.0]))])
B('I02', [(1, G('calendar', title='What happens next', items=[['14 DEC', 'Hearing begins', 'var(--risk)'], ['BY 24 DEC', 'Hearing ends'], ['EARLY 2027', 'Appeal decision'], ['IF IT FAILS', 'Sanctions hearing'], ['?', 'Sanction (if any)', 'var(--risk)']], src='Sources: Premier League, Sky Sports · no sanction has been decided'))])
B('I03', [(1, Pp('hcity_25.jpg', pos='50% 30%', f=[45, 35], s=[1.08, 1.0]))])
B('I04', [(1, G('cards', title='Three decisions', cs=.1))])
B('I05', [(1, G('list', title='What to watch', acc='lime', items=[['The appeal', 'Decision expected in the new year'], ['Any sanction', 'Fine, points, or more'], ['Haaland’s own words', 'His statements, not reports'], ['Barcelona’s finances', 'Can they actually pay?']], at=[.1, 2.2, 5.0, 6.6]))])
B('I06', [(1, G('cards', title='Separate pieces of evidence', cs=0, link=True))])

CH('THE YEARS HE CANNOT GET BACK', 'HIS PRIME', '', 'hcel_16.jpg', 'lime')
B('J01', [(1, V('FILM', 60.4, s=[1.0, 1.08], f=[55, 55])), (1, V('INT', 300.0, s=[1.0, 1.04]))])
B('J02', [(1, Pp('treb_03.jpg', pos='50% 40%', label='2023 · treble parade')), (1, Pp('ucl_18.jpg', panel='right', pos='50% 20%'))])
B('J03', [(1, Pp('lon_15.jpg', pos='50% 50%', s=[1.0, 1.08], f=[60, 40]))])
B('J04', [(1, V('TR', 281.0, s=[1.05, 1.0], f=[50, 35], bw=True)), (1, Pp('treb_13.jpg', pos='50% 40%'))])
B('J05', [(1, Pp('lap_00.jpg', pos='60% 30%', s=[1.0, 1.06], f=[70, 35], tint='rgba(140,36,68,.2)')), (1, Pp('flick_24.jpg', pos='50% 25%', f=[50, 28]))])
B('J06', [(1, V('FILM', 62.5, s=[1.08, 1.0], f=[50, 45]))], gap=.6)
B('J07', [(1, G('split', limg='sign_still.jpg', rimg='lon_17.jpg', rpos='50% 40%', lk='The contract', lt='UNTIL 2034', rk='The appeal', rt='UNDERWAY', lacc='city', racc='risk', band='SANCTIONS NOT YET DECIDED')), (1, Pp('lon_26.jpg', pos='50% 45%', s=[1.0, 1.1], f=[60, 35]))], gap=1.2)
HOLD(G('end'), 12.0)

# ===================================================================== write
json.dump(dict(T0=T0, END=round(t, 3), shots=shots), open('build/timeline.json', 'w'), indent=0)
open('timeline.js', 'w').write('window.TL = ' + json.dumps(dict(T0=T0, END=round(t, 3), shots=shots)) + ';')
json.dump(dict(T0=T0, END=round(t, 3), events=audio, chapters=[s['a'] for s in shots if s['type'] == 'chapter']), open('build/audio.json', 'w'), indent=0)
print(f'shots {len(shots)}  end {t:.1f}s = {int(t // 60)}:{t % 60:04.1f}')
