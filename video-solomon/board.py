"""Quadro de estilo: quadros reais do render com legenda em português. python3 board.py saida.jpg"""
import sys, os, json
from multiprocessing import Pool
import cv2
from PIL import Image, ImageDraw
import render as R

PICK = [("Molech. A god", .50, "1 · Abertura com filme de 1914"),
        ("lev shomea", .80, "2 · A palavra em hebraico"),
        ("A *hearing* heart", .62, "3 · A linha de som: Salomão ouve"),
        ("He *repeats*", .50, "4 · Versículo embaixo, rosto livre"),
        ("Chapter three:", .92, "5 · Dois versículos lado a lado"),
        ("Picture it.", .93, "6 · O mapa do monte (cor de brasa)"),
        ("And Solomon says…", .985, "7 · Silêncio: a linha morre"),
        ("You know this *hill*", .60, "8 · O mesmo monte, mil anos depois"),
        ("“Nevertheless not my will", .60, "9 · Getsêmani: a linha volta")]


def one(t):
    c = R.Compositor(R.timeline(), R.W, R.H, [t])
    c.frame(max(0, t - 0.04))
    return cv2.resize(c.frame(t), (960, 540), interpolation=cv2.INTER_AREA)


if __name__ == "__main__":
    tl = R.timeline()
    ts = [next(b["start"] + (b["end"] - b["start"]) * f for b in tl["beats"] if q in b["text"]) for q, f, _ in PICK]
    with Pool(3) as p:
        fr = p.map(one, ts)
    g, lab = 16, 52
    o = Image.new("RGB", (3 * 960 + 4 * g, 3 * (540 + lab) + 4 * g), (16, 16, 18))
    d = ImageDraw.Draw(o)
    f = R.font("Montserrat.ttf", 26, "SemiBold")
    for i, (im, (_, _, tx)) in enumerate(zip(fr, PICK)):
        x, y = g + (i % 3) * (960 + g), g + (i // 3) * (540 + lab + g)
        o.paste(Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB)), (x, y))
        d.text((x + 6, y + 540 + 10), tx, font=f, fill=(238, 228, 206))
    o.save(sys.argv[1], quality=90)
    print(sys.argv[1], o.size)
