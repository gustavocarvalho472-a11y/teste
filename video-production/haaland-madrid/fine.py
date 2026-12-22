#!/usr/bin/env python3
"""fine.py NAME a b [step=.2] -> hard cuts between a and b + sheet build/f_NAME_a.jpg (one frame every <step> s, second printed)"""
import subprocess, sys, re
n, a, b = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]); st = float(sys.argv[4]) if len(sys.argv) > 4 else .2; f = f'assets/real/{n}.mp4'
r = subprocess.run(['ffmpeg', '-ss', str(a), '-t', str(b - a), '-i', f, '-vf', "fps=25,scale=160:-2,scdet=threshold=9,metadata=print:file=-", '-an', '-f', 'null', '-'], capture_output=True, text=True).stdout
sc = [(float(t), float(m)) for t, m in re.findall(r'pts_time:([\d.]+)\n(?:lavfi\.scd\.mafd=.*\n)lavfi\.scd\.score=([\d.]+)', r)]
print(n, a, b, 'cuts:', [(round(a + t, 2), round(m)) for t, m in sc if m > 9])
k = int((b - a) / st); c = 10
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(a), '-t', str(b - a), '-i', f, '-vf', f"fps={1/st},scale=300:-2,drawtext=text='%{{eif\\:({a}+n*{st})*10\\:d}}':x=4:y=4:fontsize=20:fontcolor=yellow:box=1:boxcolor=black,tile={c}x{-(-k // c)}", '-frames:v', '1', f'build/f_{n}_{int(a)}.jpg'])
