#!/usr/bin/env python3
"""Six styleframes (one per atmosphere) -> timeline_frames.js"""
import json
F = [dict(type='video_still'),]
shots = []
def add(sp, d=4.0):
    a = len(shots) * d; shots.append(dict(a=a, b=a + d, **sp))
add(dict(type='photo', img='pep_close.jpg', pos='40% 40%', s=[1.0, 1.05], f=[40, 40], slate='Etihad Stadium · 20 May 2025', acc='sky'))          # 1 GLORIFIED · the goodbye
add(dict(type='map', kicker='2005 · age 14', pts=[dict(name='Drongen', sub='home · near Ghent', lat=51.05, lon=3.66, dx=-300, dy=20), dict(name='Genk', sub='KRC Genk academy', lat=50.965, lon=5.50, dx=36, dy=-90)], dist='≈ 170 km', t0=.2, dt=1.4))  # 2 ABANDONED · archive
add(dict(type='doc', lines=['“You threw me in the garbage.', 'Now I’m doing well and you want me back?”'], hl=.3, hd=.7, hs=.8, zoom=.06, fs=52, label='Kevin De Bruyne · The Players’ Tribune · 2019'))  # 3 ABANDONED · his own words
add(dict(type='word', img='kdb_courtois.jpg', pos='50% 30%', word='BETRAYED.', sub='Two Belgians. The same club, the same national team, the same future.', color='var(--risk)', filter='grayscale(1) brightness(.6) contrast(1.2)', tint='rgba(170,20,24,.5)', f=[30, 30]))  # 4 BETRAYED
add(dict(type='transfer', img='che_bench.jpg', pos='60% 30%', rows=[['che', 'wob', 'JANUARY 2014', '£18M', '#fff', 'Chelsea let him go'], ['wob', 'mci', 'AUGUST 2015', '£55M', 'var(--sky)', 'City bring him back']], gap=.6, src='Fees as reported · Sky Sports, BBC'))  # 5 the Chelsea mistake
add(dict(type='tactic', img='city_run.jpg', pos='50% 18%', kicker='Tactical vision · the pass nobody else saw', line=[1180, 330, 1860, 620], path='M 960 1000 C 1150 640, 1400 470, 1720 430', zone=[1720, 430, 70], cap='Doors where everyone else saw walls.'))  # 6 GLORIFIED · football felt different
open('timeline_frames.js', 'w').write('window.TL = ' + json.dumps(dict(T0=0, END=len(shots) * 4.0, shots=shots)) + ';')
print(len(shots))
