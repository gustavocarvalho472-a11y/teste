"""Thumbnail 1280x720 → /root/y18/thumb.png. Dois rostos (o menino de 12, o homem de 30) e o vazio entre eles.
  python3 thumb.py [saida.png] [--b]     --b = variante só com o menino
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H = 1280, 720
IMG = "/root/y18/img"
F = "/root/fonts"
CREAM = (244, 234, 212)
GOLD = (232, 180, 70)


def font(name, size, var=None):
    f = ImageFont.truetype(os.path.join(F, name), size)
    if var:
        f.set_variation_by_name(var)
    return f


def face(name, cx, cy, h_frac, w, h, bright=1.05):
    """recorta w×h (px finais) centrado em (cx, cy) com altura h_frac da imagem."""
    im = Image.open(f"{IMG}/{name}.jpg").convert("RGB")
    iw, ih = im.size
    ch = h_frac * ih
    cw = ch * w / h
    x0, y0 = cx * iw - cw / 2, cy * ih - ch / 2
    im = im.crop((round(x0), round(y0), round(x0 + cw), round(y0 + ch))).resize((w, h), Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(2, 35, 3))
    im = ImageEnhance.Contrast(im).enhance(1.14)
    im = ImageEnhance.Color(im).enhance(1.08)
    return ImageEnhance.Brightness(im).enhance(bright)


def text(base, xy, txt, f, col, anchor="mm", blur=10):
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ds = ImageDraw.Draw(sh)
    for dx, dy in ((0, 0), (4, 6)):
        ds.text((xy[0] + dx, xy[1] + dy), txt, font=f, fill=(0, 0, 0, 255), anchor=anchor, stroke_width=6, stroke_fill=(0, 0, 0, 255))
    base = Image.alpha_composite(base.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(blur))).convert("RGB")
    ImageDraw.Draw(base).text(xy, txt, font=f, fill=col, anchor=anchor)
    return base


def main(out="/root/y18/thumb.png", variant="a"):
    base = Image.new("RGB", (W, H), (8, 10, 15))
    if variant == "a":
        pw = 500
        left = face("hunt_temple", 0.6700, 0.3300, 0.190, pw, H, 1.12)
        right = face("bloch_sermon", 0.690, 0.262, 0.185, pw, H, 0.98)
        ramp = np.clip(np.linspace(0, 1, pw) * 2.7, 0, 1) ** 1.3           # 0 no centro do quadro → 1 na borda
        base.paste(left, (0, 0), Image.fromarray((np.repeat(ramp[None, ::-1], H, 0) * 255).astype(np.uint8)))
        base.paste(right, (W - pw, 0), Image.fromarray((np.repeat(ramp[None, :], H, 0) * 255).astype(np.uint8)))
        base = text(base, (W / 2, 250), "18", font("Oswald.ttf", 330, "Bold"), GOLD)
        base = text(base, (W / 2, 478), "YEARS", font("Oswald.ttf", 118, "Bold"), CREAM)
        base = text(base, (W / 2, 602), "MISSING", font("Oswald.ttf", 118, "Bold"), CREAM)
        f = font("Oswald.ttf", 74, "SemiBold")
        base = text(base, (34, H - 92), "AGE 12", f, CREAM, "ls")
        base = text(base, (W - 34, H - 92), "AGE 30", f, CREAM, "rs")
    else:
        pw = 760
        p = face("hunt_temple", 0.672, 0.300, 0.262, pw, H)
        ramp = np.clip(np.linspace(0, 1, pw) * 2.6, 0, 1) ** 1.3
        base.paste(p, (W - pw, 0), Image.fromarray((np.repeat(ramp[None, :], H, 0) * 255).astype(np.uint8)))
        base = text(base, (56, 210), "18 YEARS", font("Oswald.ttf", 190, "Bold"), GOLD, "lm")
        base = text(base, (56, 420), "NOBODY", font("Oswald.ttf", 150, "Bold"), CREAM, "lm")
        base = text(base, (56, 590), "EXPLAINS", font("Oswald.ttf", 150, "Bold"), CREAM, "lm")
    base.save(out)
    print("OK", out)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    main(args[0] if args else "/root/y18/thumb.png", "b" if "--b" in sys.argv else "a")
