"""folha de conferência: um quadro do meio de cada tomada. uso: prev.py saida.jpg fala_ini fala_fim"""
import sys
import cv2, numpy as np
import render as R
out, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
tl = R.timeline()
sh = [s for s in tl["shots"] if a <= s["beat"] <= b]
ts = [s["t0"] + max(0.62, (s["t1"] - s["t0"]) * 0.62) for s in sh]
C = R.Compositor(tl, 1920, 1080, near=ts)
W, H, N = 480, 270, 5
S = np.zeros((-(-len(sh) // N) * (H + 20), N * (W + 4), 3), np.uint8)
for j, (s, t) in enumerate(zip(sh, ts)):
    f = cv2.resize(C.frame(t), (W, H), interpolation=cv2.INTER_AREA)
    y, x = (j // N) * (H + 20), (j % N) * (W + 4)
    S[y:y + H, x:x + W] = f
    cv2.putText(S, f'{s["beat"]} {s["key"]} {t:.0f}s', (x + 2, y + H + 14), 0, 0.45, (90, 220, 255), 1, cv2.LINE_AA)
cv2.imwrite(out, S, [cv2.IMWRITE_JPEG_QUALITY, 82])
print(out, len(sh))
