#!/usr/bin/env python3
"""Mix (no music): narration + real soundbites + crowd bed + chapter booms from build/audio.json -> build/<out> (-15 LUFS, -1.5 dBTP)."""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
OUT = sys.argv[1] if len(sys.argv) > 1 else 'build/prev_audio.wav'
A = json.load(open('build/audio.json')); END = A['END']
if not os.path.exists('build/boom.wav'):  # low chapter boom, same as the Man United film
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', "aevalsrc='0.9*sin(2*PI*(48+30*exp(-6*t))*t)*exp(-3.2*t)|0.9*sin(2*PI*(48+30*exp(-6*t))*t)*exp(-3.2*t)':s=48000:d=1.6", 'build/boom.wav'], check=True)
EV = A['events'] + [dict(f='build/boom.wav', at=c, kind='sfx') for c in A.get('chapters', [])]
ins, fl, lbl = [], [], []
for i, e in enumerate(EV):
    ins += ['-i', e['f']]; ms = int(e['at'] * 1000); g = {'nat': 1.35, 'amb': .32, 'sfx': .35}.get(e['kind'], 1.0)
    trim = f",atrim=0:{e['dur']},afade=t=out:st={max(0, e['dur'] - 1.5)}:d=1.5" if e.get('dur') else ''
    fl.append(f'[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo{trim},volume={g},adelay={ms}|{ms}[e{i}]'); lbl.append(f'[e{i}]')
fl.append(f"{''.join(lbl)}amix=inputs={len(lbl)}:normalize=0,apad=whole_dur={END},atrim=0:{END},loudnorm=I=-15:TP=-1.5:LRA=11[out]")
open('build/mix.txt', 'w').write(';\n'.join(fl))
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex_script', 'build/mix.txt', '-map', '[out]', '-ar', '48000', OUT], check=True)
print('audio ok', END)
