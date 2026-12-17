"""Thumbnail 1280x720 → /root/mz/thumb.png (e cópia em postar/)."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H = 1280, 720
IMG = "/root/mz/img"
F = "/root/fonts"
CREAM = (244, 234, 212)
GOLD = (222, 174, 74)


def font(name, size, var=None):
    f = ImageFont.truetype(os.path.join(F, name), size)
    if var:
        f.set_variation_by_name(var)
    return f


def cover(im, w, h, fx=0.5, fy=0.5):
    iw, ih = im.size
    s = max(w / iw, h / ih)
    im = im.resize((round(iw * s), round(ih * s)), Image.LANCZOS)
    x = int((im.size[0] - w) * fx)
    y = int((im.size[1] - h) * fy)
    return im.crop((x, y, x + w, y + h))


def main(out="/root/mz/thumb.png"):
    # fundo: portal do Inferno de Doré em duotone azul-petróleo (o "mundo dos mortos")
    bg = Image.open(f"{IMG}/dore_gate.jpg").convert("L")
    bw, bh = bg.size
    bg = cover(bg.crop((int(0.03 * bw), int(0.04 * bh), int(0.97 * bw), int(0.90 * bh))), W, H, 0.5, 0.5)
    g = np.asarray(bg).astype(np.float32) / 255
    dark, light = np.array([8, 12, 18], np.float32), np.array([70, 92, 104], np.float32)
    bga = dark * (1 - g[..., None]) + light * g[..., None]
    base = Image.fromarray(bga.astype(np.uint8))
    # Anastasis de Chora (Cristo arrombando as portas do Hades), à direita, em cor
    ana = Image.open(f"{IMG}/anastasis_chora.jpg").convert("RGB")
    iw, ih = ana.size
    ana = ana.crop((int(0.27 * iw), int(0.02 * ih), int(0.73 * iw), int(0.80 * ih)))
    ana = ImageEnhance.Contrast(ana).enhance(1.12)
    ana = ImageEnhance.Color(ana).enhance(1.10)
    ana = cover(ana, 700, H, 0.5, 0.35)
    ramp = np.clip(np.linspace(0.0, 3.2, 700), 0, 1) ** 1.3
    mask = np.repeat(ramp[None, :], H, 0)
    base.paste(ana, (W - 700, 0), Image.fromarray((mask * 255).astype(np.uint8)))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W * 0.62) / W) ** 2 + ((yy - H / 2) / H) ** 2)
    vig = np.clip(1 - 0.9 * np.clip(r - 0.38, 0, 1), 0.25, 1)
    left = np.clip(1 - 0.5 * np.clip((W * 0.55 - xx) / (W * 0.55), 0, 1), 0, 1)
    arr = np.asarray(base).astype(np.float32) * (vig * left)[..., None]
    base = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(base)
    x0 = 58
    fr = font("Oswald.ttf", 34, "Medium")
    xx_ = x0
    for c in "FRIDAY – SUNDAY":
        d.text((xx_, 70), c, font=fr, fill=GOLD)
        xx_ += d.textlength(c, font=fr) + 7
    d.line([(x0, 124), (x0 + 90, 124)], fill=GOLD, width=4)
    big = font("Oswald.ttf", 150, "Bold")
    lines = [("DID JESUS", CREAM), ("GO TO", CREAM), ("HELL?", GOLD)]
    y = 140
    for txt, col in lines:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((x0 + 4, y + 6), txt, font=big, fill=(0, 0, 0, 210))
        sh = sh.filter(ImageFilter.GaussianBlur(6))
        base = Image.alpha_composite(base.convert("RGBA"), sh).convert("RGB")
        d = ImageDraw.Draw(base)
        d.text((x0, y), txt, font=big, fill=col)
        y += 168
    base.save(out)
    print("OK", out)


if __name__ == "__main__":
    main()
