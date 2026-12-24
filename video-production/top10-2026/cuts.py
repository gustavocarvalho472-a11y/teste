"""cuts.py : sources and real soundbites of the film (imported by build_full.py)"""
import json, os, subprocess, numpy as np
R = 'assets/real/'
SRC = {'PEM': R + 'pep_message.mp4', 'PES': R + 'pep_speech_etihad.mp4', 'ART': R + 'arteta_trophy.mp4', 'AUC': R + 'arteta_ucl_final.mp4', 'CAR': R + 'carrick_forest.mp4', 'SAL': R + 'salah_inside.mp4',
       'PBE': R + 'poch_belgium.mp4', 'POA': R + 'poch_post_arsenal.mp4', 'KAN': R + 'kane_bdo_bayern.mp4'}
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
PEP0 = cut('PEP0', 'PEM', [(31.8, 35.4)])
PEP1 = cut('PEP1', 'PEM', [(24.4, 30.95)])
PEP2 = cut('PEP2', 'PEM', [(37.7, 45.75)])
CAR1 = cut('CAR1', 'CAR', [(110.1, 114.95)])
ART1 = cut('ART1', 'ART', [(6.0, 9.05)])
ART2 = cut('ART2', 'AUC', [(0.0, 3.35), (3.55, 16.0)], gap=.35)
POC1 = cut('POC1', 'PBE', [(27.1, 29.45), (31.0, 33.4)], gap=.3)
POC2 = cut('POC2', 'POA', [(400.8, 407.95)])
SAL1 = cut('SAL1', 'SAL', [(1673.0, 1679.6)])
KAN1 = cut('KAN1', 'KAN', [(300.3, 303.6), (310.0, 316.0)], gap=.35)
ALL = [k for k in list(globals()) if k.isupper() and k not in ('R', 'SRC', 'ALL')]
SRC['MOP'] = R + 'mou_presentation.mp4'
MOU1 = cut('MOU1', 'MOP', [(24.0, 26.3), (31.9, 34.6)], gap=.4)   # "Y es volver a casa ... es más bonito que la primera vez."
