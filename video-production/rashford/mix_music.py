#!/usr/bin/env python3
"""Voice mix (mix.py) + music bed by chapter, ducked under the voice (sidechain), -15 LUFS -> build/final_audio.wav"""
import json, subprocess, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
A = json.load(open(os.environ.get('AUDIO', 'build/audio.json'))); FINAL = os.environ.get('FINAL', 'build/final_audio.wav'); VOICE = FINAL.replace('.wav', '_voice.wav'); END = A['END']; C = list(A['chapters'].values())
M = '../assets/music/'
at = lambda f: next(e['at'] for e in A['events'] if e['f'].endswith(f))

G = next((e['at'] for e in A['events'] if e['f'].endswith('crowd.wav')), None)   # the goal: music stops, only the crowd
segs = [('drone', 0.0, at('OP2.mp3') + 7.2, .30), ('beat', at('OP2.mp3') + 7.0, at('OP4.mp3') - .5, .26), ('drone', at('OP4.mp3') - .4, C[1], .30), ('beat', C[1], C[2], .24), ('drone', C[2], C[3], .28), ('beat', C[3], G - .2, .24), ('finale', at('NEV1.wav'), C[4], .25), ('beat', C[4], C[5], .24), ('finale', C[5], C[6], .27), ('beat', C[6], END - 1.0, .26)]
subprocess.run(['python3', 'mix.py', VOICE], check=True)
ins, fl = ['-i', VOICE], []
for i, (tr, a, b, vol) in enumerate(segs):
    d = b - a; ins += ['-stream_loop', '-1', '-i', M + tr + '.wav']; ms = int(a * 1000)
    fl.append(f'[{i+1}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{d + 1.5},afade=t=in:d=0.8,afade=t=out:st={d}:d=1.5,volume={vol},adelay={ms}|{ms}[m{i}]')
fl.append(''.join(f'[m{i}]' for i in range(len(segs))) + f'amix=inputs={len(segs)}:normalize=0,apad=whole_dur={END},atrim=0:{END}[mus]')
fl.append('[0:a]asplit=2[v][sc]'); fl.append('[mus][sc]sidechaincompress=threshold=0.02:ratio=8:attack=20:release=400[duck]')
fl.append(f'[v][duck]amix=inputs=2:normalize=0,loudnorm=I=-15:TP=-1.5:LRA=11[out]')
open(FINAL + '.txt', 'w').write(';\n'.join(fl))
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex_script', FINAL + '.txt', '-map', '[out]', '-ar', '48000', FINAL], check=True)
print('ok', END)
