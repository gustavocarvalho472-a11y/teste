"""Folha de contato dos candidatos do Commons: sheet.py cands.json out_prefix [keys...]"""
import json, sys, os, io, time, urllib.request
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(__file__))
from commons import get
cands = json.load(open(sys.argv[1])); pref = sys.argv[2]
keys = sys.argv[3:] or list(cands)
cache = os.environ.get("G6","/root/y18")+"/cands"
W, H, per = 192, 150, int(os.environ.get("PER", 10))
font = ImageFont.truetype("/root/fonts/Oswald.ttf", 13)
rows = []
for k in keys:
    row = []
    for i, c in enumerate(cands.get(k, [])[:per]):
        fn = os.path.join(cache, f"{k}_{i}.jpg")
        if not os.path.exists(fn) and c.get("thumb"):
            try:
                open(fn, "wb").write(get(c["thumb"])); time.sleep(0.3)
            except Exception as e:
                print("thumb err", k, i, e); continue
        try:
            im = Image.open(fn).convert("RGB")
        except Exception:
            continue
        im.thumbnail((W, H)); row.append((i, im, c))
    rows.append((k, row))
for s in range(0, len(rows), 8):
    chunk = rows[s:s + 8]
    sheet = Image.new("RGB", (W * per, (H + 34) * len(chunk)), (20, 20, 20))
    d = ImageDraw.Draw(sheet)
    for r, (k, row) in enumerate(chunk):
        y = r * (H + 34)
        for i, im, c in row:
            x = i * W
            sheet.paste(im, (x + (W - im.width) // 2, y))
            lic = c["license"].replace("Public domain", "PD")[:14]
            d.text((x + 3, y + H + 1), f"{k}#{i} {lic} {c['w']}x{c['h']}", fill=(255, 220, 120), font=font)
            d.text((x + 3, y + H + 16), c["title"][5:40], fill=(200, 200, 200), font=font)
    out = f"{pref}_{s // 8}.jpg"; sheet.save(out, quality=85); print(out)
