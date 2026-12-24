#!/usr/bin/env python3
"""sc.py NAME : hard cuts of assets/real/NAME.mp4 -> build/sc_NAME.json (seconds)"""
import subprocess, sys, re, json
n = sys.argv[1]; f = f'assets/real/{n}.mp4'
r = subprocess.run(['ffmpeg', '-i', f, '-vf', "fps=25,scale=160:-2,scdet=threshold=9,metadata=print:file=-", '-an', '-f', 'null', '-'], capture_output=True, text=True).stdout
sc = [round(float(t), 2) for t, m in re.findall(r'pts_time:([\d.]+)\n(?:lavfi\.scd\.mafd=.*\n)lavfi\.scd\.score=([\d.]+)', r) if float(m) > 9]
d = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
json.dump(dict(cuts=sc, dur=d), open(f'build/sc_{n}.json', 'w')); print(n, len(sc), 'cuts')
