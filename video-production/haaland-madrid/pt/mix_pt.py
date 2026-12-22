#!/usr/bin/env python3
"""PT mix: PT voices on top, the original soundbites low underneath, same music, crowd and hits -> build/final_pt.wav, muxed with the same picture -> out/haaland-bench-v3-PT.mp4"""
import json, os, subprocess, numpy as np, soundfile as sf
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..'); A = json.load(open('build/audio.json')); ev = [e for e in A['events'] if e['kind'] != 'vo']
for e in ev:
    if e['kind'] == 'nat': e['kind'] = 'under'
for s in json.load(open('pt/slots.json')):
    w, sr = sf.read(s['f'], dtype='float32'); fr = np.sqrt(np.mean(w[:len(w) // 480 * 480].reshape(-1, 480) ** 2, 1)); act = fr[fr > fr.max() * .12]
    w = np.tanh(w * 10 ** (-19.5 / 20) / np.sqrt(np.mean(act ** 2))); f = s['f'][:-4] + '_n.wav'; sf.write(f, w, sr); ev.append(dict(f=f, at=s['at'], kind='vo'))
json.dump(dict(END=A['END'], events=ev, chapters=A['chapters']), open('build/audio_pt.json', 'w'))
subprocess.run(['python3', 'mix_music.py'], check=True, env=dict(os.environ, AUDIO='build/audio_pt.json', FINAL='build/final_pt.wav'))
if os.environ.get('MUX', '1') == '1': subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'build/video3.mp4', '-i', 'build/final_pt.wav', '-map', '0:v', '-map', '1:a', '-vf', 'scale=1280:720', '-c:v', 'libx264', '-preset', 'fast', '-crf', '23', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k', '-shortest', '-movflags', '+faststart', 'out/haaland-bench-v3-PT.mp4'], check=True)
