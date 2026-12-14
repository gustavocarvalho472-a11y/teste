#!/usr/bin/env python3
"""Cut people out of photos (rembg isnet) -> assets/photos/cut/<name>.png (RGBA, trimmed). Usage: python3 cutout.py name [name…]"""
import os, sys, cv2, numpy as np
from rembg import remove, new_session
ROOT = os.path.dirname(os.path.abspath(__file__)); S = new_session("isnet-general-use")
for n in sys.argv[1:]:
    out = f"{ROOT}/assets/photos/cut/{n}.png"
    if os.path.exists(out): continue
    im = cv2.imread(f"{ROOT}/assets/photos/p/{n}.jpg"); rgba = np.array(remove(im, session=S))
    a = rgba[:, :, 3]; a = cv2.GaussianBlur(a, (3, 3), 0); rgba[:, :, 3] = a
    ys, xs = np.where(a > 20); y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
    cv2.imwrite(out, rgba[y0:y1 + 1, max(0, x0 - 4):x1 + 5]); print(n, rgba[y0:y1 + 1].shape, flush=True)
