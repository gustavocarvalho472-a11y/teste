"""Thumbnail 1280x720 → /root/xm/thumb.png. O rosto do rei velho e o altar aceso ("WARNED TWICE").
  python3 thumb.py [saida.png] [--b]     --b = variante para teste A/B: o jovem e o velho, "WHAT DID HE LOSE?"
As duas usam as cenas de IA geradas para o vídeo (pasta ia/).
"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

W, H = 1280, 720
IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ia")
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


def main(out="/root/xm/thumb.png", variant="a"):
    if variant == "a":
        base = Image.new("RGB", (W, H), (9, 7, 8))
        fw = 1172                                                                     # a foto acaba antes da borda: o resto é fundo escuro
        base.paste(crop("ai_old_face", 0.205, 0.0, 0.795, (fw, H), 1.22), (0, 0))
        dark = np.clip((np.linspace(0, 1, W) - 0.49) / 0.12, 0, 1)                    # escurece o fundo da direita
        base = Image.composite(Image.new("RGB", (W, H), (9, 7, 8)), base,
                               Image.fromarray((np.repeat(dark[None, :], H, 0) * 235).astype(np.uint8)))
        fire = crop("ai_hill_dusk", 0.565, 0.265, 0.33, (640, 430), 1.18, 1.10, 1.2)
        m = ellipse_mask(fire.size, 74)
        base.paste(fire, (668, 322), m)
        base = text(base, (970, 130), "WARNED", font("Oswald.ttf", 166, "Bold"), CREAM)
        base = text(base, (970, 308), "TWICE", font("Oswald.ttf", 208, "Bold"), GOLD)
    else:
        base = Image.new("RGB", (W, H), (8, 7, 8))
        pw = 690
        left = crop("ai_young_face", 0.36, 0.03, 0.50, (pw, H), 1.25)
        right = crop("ai_old_face", 0.16, 0.0, 0.54, (pw, H), 1.2)
        ramp = np.clip(np.linspace(0, 1, pw) * 5.0, 0, 1) ** 1.2
        base.paste(left, (0, 0), Image.fromarray((np.repeat(ramp[None, ::-1], H, 0) * 255).astype(np.uint8)))
        base.paste(right, (W - pw, 0), Image.fromarray((np.repeat(ramp[None, :], H, 0) * 255).astype(np.uint8)))
        low = np.clip((np.linspace(0, 1, H) - 0.55) / 0.30, 0, 1)
        base = Image.composite(Image.new("RGB", (W, H), (6, 5, 6)), base,
                               Image.fromarray((np.repeat(low[:, None], W, 1) * 215).astype(np.uint8)))
        f = font("Oswald.ttf", 148, "Bold")
        d = ImageDraw.Draw(base)
        w1, w2 = d.textlength("WHAT DID HE ", font=f), d.textlength("LOSE?", font=f)
        x = (W - w1 - w2) / 2
        base = text(base, (x, 598), "WHAT DID HE ", f, CREAM, "lm")
        base = text(base, (x + w1, 598), "LOSE?", f, GOLD, "lm")
    base.save(out)
    print("OK", out)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    main(args[0] if args else "/root/xm/thumb.png", "b" if "--b" in sys.argv else "a")
