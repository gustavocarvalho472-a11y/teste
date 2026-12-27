"""cuts.py : sources and real soundbites of the Ronaldo / United film (imported by build_ron.py)"""
import json, os, subprocess, numpy as np
R = 'assets/real/'
SRC = {'PB': R + 'piers_bella.mp4', 'RSI': R + 'ron_siu.mp4', 'EVR': R + 'evra_rio.mp4', 'R24': R + 'ron_rio24.mp4', 'THG': R + 'tenhag_never.mp4'}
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
BETR = cut('BETR', 'PB', [(168.38, 169.86)])                       # "Yes, I feel betrayed"
EXCH = cut('EXCH', 'PB', [(148.36, 158.5)], fo=.25)             # Piers: "They're trying to force you out?" ... "Yes. I felt betrayed." (uncut)
WINT = cut('WINT', 'PB', [(447.98, 454.02)])                       # "He's 37. He's played, I think, 520 minutes in the Premier League, one goal, no assist."
BEL1 = cut('BEL1', 'PB', [(547.05, 554.0)])                        # "I never, Piers, ever gonna change the health of my family for the football. Never."
BEL2 = cut('BEL2', 'PB', [(560.55, 564.2)])                        # "And it's something that really hurt me, because they doubt of my words."
RONS = cut('RONS', 'RSI', [(27.25, 31.88)])                        # "For me, it's an honour, but I hope that tomorrow he can see my celebration."
EVRA = cut('EVRA', 'EVR', [(8.14, 11.42)])                         # "I don't like his energy. No, no, no, I'm being straight."
RON24 = cut('RON24', 'R24', [(189.36, 195.2)])                     # "Manchester, they need to rebuild everything, in my opinion."
TENH = cut('TENH', 'THG', [(76.15, 82.02)])                        # "For me, it's no problem. He was never the problem, and I think that's the past."
