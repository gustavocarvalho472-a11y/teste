#!/usr/bin/env python3
"""shots.py FILE a b out.jpg : camera cuts between a and b (scene>0.12) + one frame per second, to pick clean windows"""
import subprocess, sys, re
f, a, b, o = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]; n = int(b - a) + 1; c = 8
r = subprocess.run(['ffmpeg', '-ss', str(a), '-t', str(b - a), '-i', f, '-vf', "scale=320:-2,select='gt(scene,0.12)',showinfo", '-an', '-f', 'null', '-'], capture_output=True, text=True).stderr
print(f.split('/')[-1], 'cuts:', [round(a + float(x), 2) for x in re.findall(r'pts_time:([\d.]+)', r)])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(b - a), '-i', f, '-vf', f"fps=1,scale=400:-2,drawtext=text='%{{eif\\:t+{a}\\:d}}':x=6:y=6:fontsize=26:fontcolor=yellow:box=1:boxcolor=black,tile={c}x{-(-n // c)}", '-frames:v', '1', o])
