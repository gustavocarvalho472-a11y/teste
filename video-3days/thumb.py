"""Thumbnail 1280x720 → /root/j3/thumb.png (e cópia em postar/)."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H = 1280, 720
IMG = "/root/j3/img"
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


def main(out="/root/j3/thumb.png"):
    # fundo: dilúvio de Doré em duotone azul-petróleo
    bg = Image.open(f"{IMG}/deluge_dore.jpg").convert("L")
    bg = cover(bg, W, H, 0.5, 0.42)
    g = np.asarray(bg).astype(np.float32) / 255
    dark, light = np.array([8, 14, 20], np.float32), np.array([78, 102, 112], np.float32)
    bga = dark * (1 - g[..., None]) + light * g[..., None]
    base = Image.fromarray(bga.astype(np.uint8))
    # anjo segurando a mão (recorte sem nudez), à direita
    ang = Image.open(f"{IMG}/sons_god.jpg").convert("RGB")
    iw, ih = ang.size
    ang = ang.crop((int(0.40 * iw), int(0.02 * ih), int(0.86 * iw), int(0.36 * ih)))
    ang = ImageEnhance.Brightness(ang).enhance(2.1)
    ang = ImageEnhance.Contrast(ang).enhance(1.15)
    ang = cover(ang, 760, H, 0.45, 0.4)
    mask = np.ones((H, 760), np.float32)
    ramp = np.clip(np.linspace(0.0, 3.0, 760), 0, 1) ** 1.2
    mask *= ramp[None, :]
    base.paste(ang, (W - 760, 0), Image.fromarray((mask * 255).astype(np.uint8)))
    # vinheta + escurecer à esquerda para o texto
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W * 0.6) / W) ** 2 + ((yy - H / 2) / H) ** 2)
    vig = np.clip(1 - 0.9 * np.clip(r - 0.35, 0, 1), 0.25, 1)
    left = np.clip(1 - 0.55 * np.clip((W * 0.55 - xx) / (W * 0.55), 0, 1), 0, 1)
    arr = np.asarray(base).astype(np.float32) * (vig * left)[..., None]
    base = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(base)
    # texto
    x0 = 58
    fr = font("Oswald.ttf", 34, "Medium")
    xx_ = x0
    for c in "GENESIS 6:4":
        d.text((xx_, 70), c, font=fr, fill=GOLD)
        xx_ += d.textlength(c, font=fr) + 9
    d.line([(x0, 124), (x0 + 90, 124)], fill=GOLD, width=4)
    big = font("Oswald.ttf", 150, "Bold")
    lines = [("ANGELS", CREAM), ("MARRIED", CREAM), ("WOMEN?", GOLD)]
    y = 140
    for txt, col in lines:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((x0 + 4, y + 6), txt, font=big, fill=(0, 0, 0, 200))
        sh = sh.filter(ImageFilter.GaussianBlur(6))
        base = Image.alpha_composite(base.convert("RGBA"), sh).convert("RGB")
        d = ImageDraw.Draw(base)
        d.text((x0, y), txt, font=big, fill=col)
        y += 168
    base.save(out)
    print("OK", out)


if __name__ == "__main__":
    main()
