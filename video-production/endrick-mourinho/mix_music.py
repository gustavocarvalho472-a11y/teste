#!/usr/bin/env python3
"""Voice mix (mix.py) + music bed by chapter, ducked under the voice (sidechain), -15 LUFS -> build/final_audio.wav"""
import json, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A = json.load(open('build/audio.json')); END = A['END']; C = A['chapters']
M = '../assets/music/'
# (track, start, end) — no music under the opening Endrick answer (first ~37 s)
first_vo = next(e['at'] for e in A['events'] if e['kind'] == 'vo')
segs = [('drone', first_vo - 1.0, C[0]), ('beat', C[0], C[4]), ('drone', C[4], C[6]), ('beat', C[6], C[7]), ('finale', C[7], END - 9.0)]
subprocess.run(['python3', 'mix.py', 'build/voice.wav'], check=True)
ins, fl = ['-i', 'build/voice.wav'], []
for i, (tr, a, b) in enumerate(segs):
    d = b - a; ins += ['-stream_loop', '-1', '-i', M + tr + '.wav']; ms = int(a * 1000)
    fl.append(f'[{i+1}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{d + 1.5},afade=t=in:d=1.5,afade=t=out:st={d}:d=1.5,volume=0.17,adelay={ms}|{ms}[m{i}]')
fl.append(''.join(f'[m{i}]' for i in range(len(segs))) + f'amix=inputs={len(segs)}:normalize=0,apad=whole_dur={END},atrim=0:{END}[mus]')
fl.append('[0:a]asplit=2[v][sc]'); fl.append('[mus][sc]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=400[duck]')
fl.append(f'[v][duck]amix=inputs=2:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11[out]')
open('build/mix2.txt', 'w').write(';\n'.join(fl))
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex_script', 'build/mix2.txt', '-map', '[out]', '-ar', '48000', 'build/final_audio.wav'], check=True)
print('ok', END)
