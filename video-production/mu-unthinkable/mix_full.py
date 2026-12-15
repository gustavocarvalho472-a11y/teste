#!/usr/bin/env python3
"""Full mix (no music, GOALATO style): narration + real soundbites + chapter booms from build/audio.json -> build/full_audio.wav (-15 LUFS, -1.5 dBTP)."""
import json, os, subprocess
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
A = json.load(open('build/audio.json')); END = A['END']
if not os.path.exists('build/boom.wav'):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', "aevalsrc='0.9*sin(2*PI*(48+30*exp(-6*t))*t)*exp(-3.2*t)|0.9*sin(2*PI*(48+30*exp(-6*t))*t)*exp(-3.2*t)':s=48000:d=1.6", 'build/boom.wav'], check=True)
ins, fl, lbl = [], [], []
for i, e in enumerate(A['events']):
    f = 'build/boom.wav' if e['f'] == 'sfx:boom' else e['f']
    ins += ['-i', f]; ms = int(e['at'] * 1000); g = {'nat': 1.6, 'sfx': .35}.get(e['kind'], 1.0)
    fl.append(f'[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={g},adelay={ms}|{ms}[e{i}]'); lbl.append(f'[e{i}]')
fl.append(f"{''.join(lbl)}amix=inputs={len(lbl)}:normalize=0,apad=whole_dur={END},atrim=0:{END},loudnorm=I=-15:TP=-1.5:LRA=11[out]")
open('build/mix.txt', 'w').write(';\n'.join(fl))
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex_script', 'build/mix.txt', '-map', '[out]', '-ar', '48000', 'build/full_audio.wav'], check=True)
print('audio ok', END)
