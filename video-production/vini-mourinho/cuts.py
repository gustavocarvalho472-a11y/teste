"""cuts.py : sources and real soundbites of the film (imported by build_full.py)"""
import json, os, subprocess, numpy as np
R = 'assets/real/'
SRC = {'FEB': R + 'feb_full.mp4', 'FKX': R + 'feb_kix.mp4', 'KOM': R + 'kompany.mp4', 'VAP': R + 'vini_apr.mp4', 'CHI': R + 'aug_chir.mp4', 'SEP': R + 'sep_prov.mp4', 'OCT': R + 'oct_treat.mp4', 'OC8': R + 'oct_8min.mp4',
       'ARE': R + 'dec_ars_es.mp4', 'DOS': R + 'dec_osa.mp4', 'HEA': R + 'dec_heart.mp4'}
def cut(name, src, segs, fi=.04, fo=.1, gap=.3):
    """segs = [(start, end), ...] joined with a short pause; level matched to the narration"""
    out = f'assets/vo/{name}.wav'; tag = json.dumps([src, segs, fi, fo, gap, 3]); meta = out + '.json'
    if os.path.exists(out) and os.path.exists(meta) and open(meta).read() == tag: return out
    xs = []
    for a, b in segs:
        x = np.frombuffer(subprocess.check_output(['ffmpeg', '-v', 'error', '-ss', str(a), '-t', str(round(b - a, 3)), '-i', SRC[src], '-vn', '-ac', '1', '-ar', '48000', '-af', 'highpass=f=80', '-f', 'f32le', '-']), dtype=np.float32).copy()
        n = int(fi * 48000); m = int(fo * 48000); x[:n] *= np.linspace(0, 1, n); x[-m:] *= np.linspace(1, 0, m); xs += [x, np.zeros(int(gap * 48000), np.float32)]
    x = np.concatenate(xs[:-1]); fr = np.sqrt(np.mean(x[:len(x) // 960 * 960].reshape(-1, 960) ** 2, 1)); act = fr[fr > fr.max() * .12]
    x = np.tanh(x * (10 ** (-19.5 / 20) / np.sqrt(np.mean(act ** 2)))); x = np.clip(x, -.95, .95)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', '48000', '-ac', '1', '-i', '-', '-ac', '2', out], input=x.astype(np.float32).tobytes(), check=True); open(meta, 'w').write(tag); return out
FEB1 = cut('FEB1', 'FEB', [(170.18, 176.55), (177.38, 178.9)], gap=.45)
FEB2 = cut('FEB2', 'FKX', [(75.52, 77.75), (78.5, 79.1), (79.75, 80.3)], gap=.3)
KOM1 = cut('KOM1', 'KOM', [(71.8, 80.2), (81.3, 84.35)], gap=.45)
KOM2 = cut('KOM2', 'KOM', [(113.68, 116.9), (117.72, 122.2)], gap=.3)
VIN = cut('VIN', 'VAP', [(533.88, 543.3), (543.98, 546.28)], gap=.35)
AGO1 = cut('AGO1', 'CHI', [(68.82, 70.92), (71.3, 73.32)], gap=.4)
AGO2 = cut('AGO2', 'CHI', [(89.2, 90.87)])
AGO3 = cut('AGO3', 'CHI', [(178.83, 182.0), (182.62, 184.85), (198.03, 200.82)], gap=.3)
SET1 = cut('SET1', 'SEP', [(38.36, 40.45), (45.42, 50.02)], gap=.35, fo=.06)
SET2 = cut('SET2', 'SEP', [(98.72, 110.02)])
OUT1 = cut('OUT1', 'OCT', [(105.22, 111.98), (113.18, 115.65), (116.72, 118.3)], gap=.35)
OUT2 = cut('OUT2', 'OC8', [(310.2, 312.6), (314.2, 315.87), (317.5, 320.62), (323.02, 324.2), (325.45, 329.5), (331.2, 333.6), (334.2, 336.75), (337.55, 338.75)], gap=.18)
DEZ1 = cut('DEZ1', 'ARE', [(518.98, 521.85), (522.3, 523.48), (523.98, 525.98), (526.55, 528.5)], gap=.2)
DEZ2 = cut('DEZ2', 'DOS', [(129.1, 131.52), (136.42, 137.86)], gap=.25, fo=.05)
DEZ3 = cut('DEZ3', 'HEA', [(12.8, 18.58), (25.48, 29.32)], gap=.4)
DEZ4 = cut('DEZ4', 'HEA', [(57.48, 64.85), (65.22, 67.45), (68.0, 71.42)], gap=.35)
ALL = [k for k in list(globals()) if k.isupper() and k not in ('R', 'SRC', 'ALL')]
