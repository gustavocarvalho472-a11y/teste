#!/usr/bin/env python3
"""Voice mix (mix.py) + music bed by chapter, ducked under the voice (sidechain), -15 LUFS -> build/final_audio.wav"""
import json, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A = json.load(open(os.environ.get('AUDIO', 'build/audio.json'))); FINAL = os.environ.get('FINAL', 'build/final_audio.wav'); VOICE = FINAL.replace('.wav', '_voice.wav'); END = A['END']; C = list(A['chapters'].values())
M = '../assets/music/'
TB = next(e['at'] for e in A['events'] if e['f'].endswith('T02.mp3'))   # the scoreboard closes: the finale track enters
# (track, start, end) — the film opens dry on Mourinho's line, music enters with the first narration
segs = [('beat', 0.0, C[2]), ('drone', C[2], C[3]), ('beat', C[3], C[4]), ('finale', C[4], C[5]), ('beat', C[5], C[7]), ('drone', C[7], C[8]), ('beat', C[8], C[9]), ('drone', C[9], TB), ('finale', TB, C[10]), ('beat', C[10], END - 1.5)]
subprocess.run(['python3', 'mix.py', VOICE], check=True)
ins, fl = ['-i', VOICE], []
for i, (tr, a, b) in enumerate(segs):
    d = b - a; ins += ['-stream_loop', '-1', '-i', M + tr + '.wav']; ms = int(a * 1000)
    fl.append(f'[{i+1}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{d + 1.5},afade=t=in:d=1.5,afade=t=out:st={d}:d=1.5,volume=0.24,adelay={ms}|{ms}[m{i}]')
fl.append(''.join(f'[m{i}]' for i in range(len(segs))) + f'amix=inputs={len(segs)}:normalize=0,apad=whole_dur={END},atrim=0:{END}[mus]')
fl.append('[0:a]asplit=2[v][sc]'); fl.append('[mus][sc]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=400[duck]')
fl.append(f'[v][duck]amix=inputs=2:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11[out]')
open(FINAL + '.txt', 'w').write(';\n'.join(fl))
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex_script', FINAL + '.txt', '-map', '[out]', '-ar', '48000', FINAL], check=True)
print('ok', END)
