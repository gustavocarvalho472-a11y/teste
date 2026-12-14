#!/usr/bin/env python3
"""Full audio mix: approved preview opening + narration/soundbites from build/audio.json + music by atmosphere + chapter booms.
Writes build/full_audio.wav (-15 LUFS, -1.5 dBTP)."""
import json, os, subprocess
MUS = float(os.environ.get('MUSIC', '1')); PT = os.environ.get('PT') == '1'; OUTF = os.environ.get('OUT', 'build/full_audio.wav')
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
A = json.load(open('build/audio.json')); END = A['END']
M = '../assets/music/'
if not os.path.exists('build/boom.wav'):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', "aevalsrc='0.9*sin(2*PI*(48+30*exp(-6*t))*t)*exp(-3.2*t)|0.9*sin(2*PI*(48+30*exp(-6*t))*t)*exp(-3.2*t)':s=48000:d=1.6", 'build/boom.wav'], check=True)
ev = [dict(f='assets/vo/HAAL.wav', at=0.0, kind='nat'), dict(f='assets/vo/pre/A01.mp3', at=4.1, kind='vo'), dict(f='assets/vo/pre/A02.mp3', at=10.0, kind='vo'),
      dict(f='assets/vo/FLICK.wav', at=15.95, kind='nat'), dict(f='assets/vo/pre/A03.mp3', at=20.95, kind='vo'), dict(f='assets/vo/pre/A05.mp3', at=28.45, kind='vo'),
      dict(f='assets/vo/pre/A04.mp3', at=31.0, kind='vo')] + A['events']
ev.sort(key=lambda e: e['at'])
if PT:   # replace each line by its Portuguese version, fitted into the English slot
    starts = [e['at'] for e in ev if e['kind'] != 'sfx'] + [END]
    new = []
    for e in ev:
        if e['kind'] == 'sfx': new.append(e); continue
        b = os.path.basename(e['f']); key = os.path.splitext(b)[0]; key = ('pre_' + key) if '/pre/' in e['f'] else key
        pf = f'pt/vo/{key}.wav'
        nxt = min(x for x in starts if x > e['at'] + 0.01); slot = nxt - e['at'] - 0.15
        d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', pf]))
        tempo = min(1.35, max(1.0, d / slot)); fit = f'build/pt_{key}.wav'
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', pf, '-af', f'atempo={tempo:.3f},aresample=48000', fit], check=True)
        if e['kind'] == 'nat': new.append(dict(f=e['f'], at=e['at'], kind='natlow'))
        new.append(dict(f=fit, at=e['at'], kind='vo'))
    ev = new
ch = A['chapters']   # chapter starts (seconds)
# music by atmosphere: (track, track_offset, start, end, gain)
mus = [('drone.wav', 0, 0, 20.65, .22), ('beat.wav', 0, 20.9, ch[0], .16),        # opening tension
       ('finale.wav', 0, ch[0], ch[1], .16),                                       # nostalgia: the contract
       ('drone.wav', 30, ch[1], ch[3], .20),                                       # investigation: appeal + scenarios
       ('beat.wav', 40, ch[3], ch[4], .15),                                        # counterpoint
       ('drone.wav', 100, ch[4], ch[5], .20),                                      # the player
       ('beat.wav', 100, ch[5], ch[6], .16),                                       # Barcelona: emotional growth
       ('drone.wav', 0, ch[6], ch[8], .18),                                        # can they afford him + what to watch
       ('finale.wav', 0, ch[8], END, .20)]                                         # reflective close
ins, fl, vo_lbl, mu_lbl = [], [], [], []
for i, e in enumerate(ev):
    f = 'build/boom.wav' if e['f'] == 'sfx:boom' else e['f']
    ins += ['-i', f]; ms = int(e['at'] * 1000)
    g = 1.5 if e['kind'] == 'nat' else .25 if e['kind'] == 'natlow' else .35 if e['kind'] == 'sfx' else 1.0
    fl.append(f'[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g},adelay={ms}|{ms}[e{i}]')
    (mu_lbl if e['kind'] == 'sfx' else vo_lbl).append(f'[e{i}]')
n = len(ev)
for j, (trk, off, a, b, g) in enumerate(mus):
    d = b - a
    ins += ['-stream_loop', '-1', '-i', M + trk]; k = n + j; ms = int(a * 1000)
    fl.append(f'[{k}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim={off}:{off + d},asetpts=N/SR/TB,volume={g * MUS},afade=t=in:d=0.8,afade=t=out:st={max(0, d - 1.2)}:d=1.2,adelay={ms}|{ms}[m{j}]')
    mu_lbl.append(f'[m{j}]')
fl.append(f"{''.join(vo_lbl)}amix=inputs={len(vo_lbl)}:normalize=0,apad=whole_dur={END}[vo]")
fl.append('[vo]asplit=2[vo1][key]')
fl.append(f"{''.join(mu_lbl)}amix=inputs={len(mu_lbl)}:normalize=0,apad=whole_dur={END}[mus]")
fl.append('[mus][key]sidechaincompress=threshold=0.03:ratio=6:attack=40:release=450[duck]')
fl.append(f'[vo1][duck]amix=inputs=2:normalize=0,atrim=0:{END},loudnorm=I=-15:TP=-1.5:LRA=11[out]')
open('build/mix.txt', 'w').write(';\n'.join(fl))
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex_script', 'build/mix.txt', '-map', '[out]', '-ar', '48000', OUTF], check=True)
print('audio ok', END)
