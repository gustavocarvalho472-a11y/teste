"""Thumbnail 1280x720 → /root/xm/thumb.png. O bebê na luz e a pergunta: "2026 SINCE WHAT?".
  python3 thumb.py [saida.png] [--b]     --b = variante para teste A/B: o berço e a cruz, divididos por uma linha de luz ("HE SPLIT TIME")
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H = 1280, 720
IMG = "/root/xm/img"
F = "/root/fonts"
CREAM = (244, 234, 212)
GOLD = (232, 180, 70)


def font(name, size, var=None):
    f = ImageFont.truetype(os.path.join(F, name), size)
    if var:
        f.set_variation_by_name(var)
    return f


def text(base, xy, txt, f, col, anchor="mm", blur=10):
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ds = ImageDraw.Draw(sh)
    for dx, dy in ((0, 0), (4, 6)):
        ds.text((xy[0] + dx, xy[1] + dy), txt, font=f, fill=(0, 0, 0, 255), anchor=anchor, stroke_width=6, stroke_fill=(0, 0, 0, 255))
    base = Image.alpha_composite(base.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(blur))).convert("RGB")
    ImageDraw.Draw(base).text(xy, txt, font=f, fill=col, anchor=anchor)
    return base


def crop(name, x0, y0, w, size, bright=1.1, contrast=1.12, color=1.12):
    im = Image.open(f"{IMG}/{name}.jpg").convert("RGB")
    iw, ih = im.size
    h = w * iw * size[1] / size[0] / ih
    im = im.crop((round(x0 * iw), round(y0 * ih), round((x0 + w) * iw), round((y0 + h) * ih))).resize(size, Image.LANCZOS)
    im = im.filter(ImageFilter.UnsharpMask(2, 45, 2))
    for E, v in ((ImageEnhance.Brightness, bright), (ImageEnhance.Contrast, contrast), (ImageEnhance.Color, color)):
        im = E(im).enhance(v)
    return im


def ellipse_mask(size, soft):
    m = Image.new("L", size, 0)
    ImageDraw.Draw(m).ellipse([soft, soft, size[0] - soft, size[1] - soft], fill=255)
    return m.filter(ImageFilter.GaussianBlur(soft / 2.2))


def glow_line(base, x, w=5):
    """linha vertical de luz dourada: o ponto em que o tempo se divide."""
    a = np.asarray(base).astype(np.float32)
    xx = np.arange(W)[None, :].astype(np.float32)
    yy = np.arange(H)[:, None].astype(np.float32)
    core = np.exp(-((xx - x) / w) ** 2)
    halo = .55 * np.exp(-((xx - x) / 34) ** 2) + .8 * np.exp(-(((xx - x) / 120) ** 2 + ((yy - 250) / 120) ** 2))
    L = np.repeat(core, H, 0)[..., None] * np.array([255, 244, 214]) + (np.zeros((H, 1)) + halo)[..., None] * np.array([232, 170, 70]) * .8
    return Image.fromarray(np.clip(a + L, 0, 255).astype(np.uint8))


def shade(base, m, col=(7, 6, 8)):
    """escurece base onde m (0..1, H×W) é alto."""
    return Image.composite(Image.new("RGB", (W, H), col), base, Image.fromarray((np.clip(m, 0, 1) * 255).astype(np.uint8)))


def main(out="/root/xm/thumb.png", variant="a"):
    xx = np.repeat(np.linspace(0, 1, W)[None, :], H, 0)
    yy = np.repeat(np.linspace(0, 1, H)[:, None], W, 1)
    if variant == "a":
        base = Image.new("RGB", (W, H), (7, 6, 8))
        fw = 900
        base.paste(crop("shep_night", 0.372, 0.43, 0.59, (fw, H), 1.32, 1.12, 1.2), (0, 0))
        base = shade(base, np.clip((xx - .42) / .20, 0, 1) * 1.0)
        base = shade(base, np.clip((yy - .80) / .2, 0, 1) * .5)
        base = text(base, (926, 236), "2026", font("Oswald.ttf", 306, "Bold"), GOLD)
        base = text(base, (926, 480), "SINCE WHAT?", font("Oswald.ttf", 124, "Bold"), CREAM)
    else:
        base = Image.new("RGB", (W, H), (7, 6, 8))
        base.paste(crop("shep_night", 0.375, 0.447, 0.47, (W // 2, H), 1.28, 1.12, 1.2), (0, 0))
        base.paste(crop("cross_dark", 0.10, 0.05, 0.80, (W // 2, H), 1.30, 1.14, 1.05), (W // 2, 0))
        base = shade(base, np.clip((yy - .68) / .20, 0, 1) * .90)
        base = glow_line(base, W // 2)
        f = font("Oswald.ttf", 158, "Bold")
        base = text(base, (W // 2 - 30, 606), "HE SPLIT", f, CREAM, "rm")
        base = text(base, (W // 2 + 30, 606), "TIME", f, GOLD, "lm")
        f = font("Oswald.ttf", 84, "Bold")
        base = text(base, (W // 2 - 34, 66), "B.C.", f, CREAM, "rm")
        base = text(base, (W // 2 + 34, 66), "A.D.", f, GOLD, "lm")
    base.save(out)
    print("OK", out)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    main(args[0] if args else "/root/xm/thumb.png", "b" if "--b" in sys.argv else "a")
