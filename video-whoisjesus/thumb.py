"""Thumbnail 1280x720 → /root/wj/thumb.png (e cópia em postar/)."""
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H = 1280, 720
IMG = "/root/wj/img"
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


def main(out="/root/wj/thumb.png"):
    # fundo: folha do Corão Azul (ouro sobre azul) em duotone escuro, quase invisível — as três tradições
    bg = Image.open(f"{IMG}/quran_blue.jpg").convert("L")
    bg = cover(bg, W, H, 0.5, 0.5)
    g = np.asarray(bg).astype(np.float32) / 255
    dark, light = np.array([7, 10, 16], np.float32), np.array([40, 52, 66], np.float32)
    bga = dark * (1 - g[..., None]) + light * g[..., None]
    base = Image.fromarray(bga.astype(np.uint8))
    # Cristo Pantocrator do Sinai (séc. VI), à direita, em cor
    pan = Image.open(f"{IMG}/pantocrator.jpg").convert("RGB")
    iw, ih = pan.size
    pan = pan.crop((int(0.10 * iw), int(0.06 * ih), int(0.90 * iw), int(0.46 * ih)))
    pan = ImageEnhance.Contrast(pan).enhance(1.15)
    pan = ImageEnhance.Color(pan).enhance(1.05)
    pw = 720
    pan = cover(pan, pw, H, 0.5, 0.45)
    ramp = np.clip(np.linspace(0.0, 3.0, pw), 0, 1) ** 1.4
    mask = np.repeat(ramp[None, :], H, 0)
    base.paste(pan, (W - pw, 0), Image.fromarray((mask * 255).astype(np.uint8)))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W * 0.70) / W) ** 2 + ((yy - H * 0.45) / H) ** 2)
    vig = np.clip(1 - 0.9 * np.clip(r - 0.40, 0, 1), 0.25, 1)
    left = np.clip(1 - 0.55 * np.clip((W * 0.55 - xx) / (W * 0.55), 0, 1), 0, 1)
    arr = np.asarray(base).astype(np.float32) * (vig * left)[..., None]
    base = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(base)
    x0 = 58
    fr = font("Oswald.ttf", 36, "Medium")
    xx_ = x0
    for c in "WHO IS JESUS?":
        d.text((xx_, 62), c, font=fr, fill=GOLD)
        xx_ += d.textlength(c, font=fr) + 7
    d.line([(x0, 118), (x0 + 90, 118)], fill=GOLD, width=4)
    big = font("Oswald.ttf", 150, "Bold")
    lines = [("PROPHET?", CREAM), ("MESSIAH?", CREAM), ("GOD?", GOLD)]
    y = 134
    for txt, col in lines:
        sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((x0 + 4, y + 6), txt, font=big, fill=(0, 0, 0, 220))
        sh = sh.filter(ImageFilter.GaussianBlur(6))
        base = Image.alpha_composite(base.convert("RGBA"), sh).convert("RGB")
        d = ImageDraw.Draw(base)
        d.text((x0, y), txt, font=big, fill=col)
        y += 170
    base.save(out)
    print("OK", out)


if __name__ == "__main__":
    main()
