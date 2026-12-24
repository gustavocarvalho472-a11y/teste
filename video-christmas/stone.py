"""Pedra de Priene (ilustração feita em código, com a tradução em inglês; NÃO é foto da inscrição original)."""
import os
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont
WORK = os.environ.get("G6", "/root/xm")
W, H = 3200, 1800
r = np.random.default_rng(9)


def fbm(w, h, base, octv, seed, p=0.55):
    q = np.random.default_rng(seed)
    out, a, tot = np.zeros((h, w), np.float32), 1.0, 0.0
    for o in range(octv):
        n = base * 2 ** o
        g = q.random((max(2, int(n * h / w)) + 2, n + 2)).astype(np.float32)
        out += a * cv2.resize(g, (w, h), interpolation=cv2.INTER_CUBIC)
        tot += a
        a *= p
    return out / tot


LINES = ["PROVIDENCE HAS SENT US AUGUSTUS", "AS A SAVIOR FOR US AND FOR THOSE", "WHO COME AFTER US · TO END ALL WAR",
         "AND THE BIRTHDAY OF THE GOD", "AUGUSTUS WAS THE BEGINNING OF", "THE GOOD TIDINGS FOR THE WORLD"]
f = ImageFont.truetype("/root/fonts/CormorantGaramond.ttf", 150)
f.set_variation_by_name("Bold")
m = Image.new("L", (W, H), 0)
d = ImageDraw.Draw(m)
y = 190
for ln in LINES:
    ws = [d.textlength(c, font=f) for c in ln]
    sp = 6
    x = (W - sum(ws) - sp * (len(ln) - 1)) / 2
    for c, w in zip(ln, ws):
        d.text((x + r.normal(0, 1.2), y + r.normal(0, 1.8)), c, font=f, fill=255)
        x += w + sp
    y += 232
txt = np.asarray(m).astype(np.float32) / 255
er = fbm(W, H, 24, 5, 3)                                  # desgaste: parte das letras some
txt *= np.clip((er - 0.36) * 11, 0.22, 1)
height = 0.30 * fbm(W, H, 5, 5, 1, 0.50) + 0.010 * fbm(W, H, 420, 2, 2, 0.7)
crack = np.abs(fbm(W, H, 4, 6, 7) - 0.5)
cr = np.clip(1 - crack / 0.0035, 0, 1) * np.clip((fbm(W, H, 3, 2, 8) - 0.5) * 9, 0, 1)
height -= 0.050 * cv2.GaussianBlur(txt, (0, 0), 2.6) + 0.05 * cv2.GaussianBlur(cr, (0, 0), 1.6)
gx, gy = cv2.Sobel(height, cv2.CV_32F, 1, 0, ksize=3) * 10, cv2.Sobel(height, cv2.CV_32F, 0, 1, ksize=3) * 10
light = 0.60 + 1.55 * gx + 1.25 * gy                       # luz rasante vindo de cima, à esquerda
light -= 0.30 * cv2.GaussianBlur(txt, (0, 0), 2.0) + 0.30 * cv2.GaussianBlur(cr, (0, 0), 1.2)
tone = 0.80 + 0.40 * (fbm(W, H, 4, 5, 11) - 0.5)
X, Y = np.meshgrid(np.linspace(0, 1, W), np.linspace(0, 1, H))
spot = np.exp(-(((X - 0.36) / 0.55) ** 2 + ((Y - 0.40) / 0.62) ** 2))
v = np.clip(light * tone * (0.22 + 0.95 * spot), 0, 1.0)[..., None]
img = v * np.array([232, 212, 182], np.float32) + (1 - v) * np.array([14, 11, 9], np.float32) * 0.5
Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save(f"{WORK}/img/priene.jpg", quality=93)
