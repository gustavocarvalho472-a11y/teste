#!/usr/bin/env python3
"""Mix (no music): narration + real soundbites + crowd bed from build/audio.json -> build/<out> (-15 LUFS, -1.5 dBTP)."""
import json, os, subprocess, sys
ROOT = os.path.dirname(os.path.abspath(__file__)); os.chdir(ROOT)
OUT = sys.argv[1] if len(sys.argv) > 1 else 'build/prev_audio.wav'
A = json.load(open(os.environ.get('AUDIO', 'build/audio.json'))); END = A['END']
MIX = OUT + '.txt'; ins, fl, lbl = [], [], []
for i, e in enumerate(A['events']):
    ins += ['-i', e['f']]; ms = int(e['at'] * 1000); g = {'nat': 1.0, 'amb': .32, 'sfx': .30, 'under': .12, 'crowd': .5}.get(e['kind'], 1.0)
    trim = f",atrim=0:{e['dur']},afade=t=out:st={max(0, e['dur'] - 1.5)}:d=1.5" if e.get('dur') else ''
    fl.append(f'[{i}:a]aformat=sample_rates=48000:channel_layouts=stereo{trim},volume={g},adelay={ms}|{ms}[e{i}]'); lbl.append(f'[e{i}]')
fl.append(f"{''.join(lbl)}amix=inputs={len(lbl)}:normalize=0,apad=whole_dur={END},atrim=0:{END},loudnorm=I=-15:TP=-1.5:LRA=11[out]")
open(MIX, 'w').write(';\n'.join(fl))
subprocess.run(['ffmpeg', '-v', 'error', '-y', *ins, '-filter_complex_script', MIX, '-map', '[out]', '-ar', '48000', OUT], check=True)
print('audio ok', END)
