#!/usr/bin/env python3
"""Concept shirt for the thumbnail: the light-blue City shirt of a cut-out is repainted as flat blaugrana stripes
(an obvious illustration, no crest, no sponsor). Usage: recolor.py in.png out.png [stripes]"""
import sys, cv2, numpy as np
im = cv2.imread(sys.argv[1], cv2.IMREAD_UNCHANGED); n = int(sys.argv[3]) if len(sys.argv) > 3 else 7
bgr, a = im[:, :, :3], im[:, :, 3]
hsv = cv2.cvtColor(bgr, cv2.COLOR_BGR2HSV); h, s, v = cv2.split(hsv)
blue = ((h >= 88) & (h <= 118) & (s > 35) & (v > 70) & (a > 128)).astype(np.uint8) * 255
K = max(41, int(0.11 * im.shape[1]) | 1); k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (K, K))
m = cv2.morphologyEx(blue, cv2.MORPH_CLOSE, k)                       # swallow sponsor text, crest, logo
cnts, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
fill = np.zeros_like(m); cv2.drawContours(fill, [c for c in cnts if cv2.contourArea(c) > 0.02 * m.size], -1, 255, -1)
red = (((h <= 8) | (h >= 165)) & (s > 60) & (v > 40)).astype(np.uint8) * 255   # keep the collar trim
nl, lab, st, _ = cv2.connectedComponentsWithStats(red)
red = np.isin(lab, [j for j in range(1, nl) if st[j, cv2.CC_STAT_AREA] > 0.0015 * red.size]).astype(np.uint8) * 255   # trims only, not logo dots
fill = cv2.bitwise_and(fill, cv2.bitwise_not(cv2.dilate(red, np.ones((3, 3), np.uint8))))
fill = cv2.bitwise_and(fill, (a > 128).astype(np.uint8) * 255)
ys, xs = np.where(fill > 0); x0, x1 = xs.min(), xs.max(); W = x1 - x0
vv = v.copy(); med = int(np.median(v[blue > 0])); vv[(fill > 0) & ((blue == 0) | (v < 0.8 * med) | (s < 25))] = med           # text/crest pixels -> shirt tone
shade = cv2.medianBlur(vv, 31).astype(np.float32); shade = cv2.GaussianBlur(shade, (0, 0), 0.012 * im.shape[1])
shade = np.clip(shade / np.median(shade[fill > 0]), 0.55, 1.18)
cols = [np.array([152, 77, 0], np.float32), np.array([68, 0, 165], np.float32)]      # blau, grana (BGR)
X = np.arange(im.shape[1]); idx = (((X - x0) / (W / n)).astype(int) % 2)
stripe = np.stack([cols[0], cols[1]])[idx][None, :, :].repeat(im.shape[0], 0)
out = bgr.astype(np.float32); sel = fill > 0
paint = stripe * shade[:, :, None]
soft = cv2.GaussianBlur(fill, (0, 0), 1.2).astype(np.float32)[:, :, None] / 255
out = out * (1 - soft) + paint * soft
res = np.dstack([np.clip(out, 0, 255).astype(np.uint8), a]); cv2.imwrite(sys.argv[2], res)
print("shirt px", int(sel.sum()), "stripes", n)
