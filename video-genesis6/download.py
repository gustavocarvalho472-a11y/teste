"""Baixa as imagens escolhidas (pick.json) em alta e grava credits.json."""
import json, os, sys, time, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commons import get
HERE = os.path.dirname(os.path.abspath(__file__))
C = json.load(open("/root/g6/cands.json")); M = json.load(open("/root/g6/mcands.json"))
pick = json.load(open(os.path.join(HERE, "pick.json")))
credits = {}
for name, ref in pick.items():
    src, kk = ref.split(":"); key, idx = kk.split("#")
    c = (C if src == "C" else M)[key][int(idx)]
    out = f"/root/g6/img/{name}.jpg"
    url = c["url"]
    if src == "C" and c.get("thumb"):
        std = [w for w in (3840, 1920, 1280, 960, 500) if w <= c["w"]]
        url = re.sub(r"/\d+px-", f"/{std[0] if std else 500}px-", c["thumb"])
    elif c["src"] == "AIC":
        url = url.replace("/full/1686,/", "/full/3000,/")
    credits[name] = dict(title=c["title"], artist=c.get("artist", ""), license=c["license"],
                         source=c.get("descurl"), via=("Wikimedia Commons" if src == "C" else c["src"]))
    if os.path.exists(out) and os.path.getsize(out) > 20000:
        continue
    for attempt in range(3):
        try:
            data = get(url)
            if len(data) < 5000 and c["src"] == "AIC":
                raise RuntimeError("small")
            open(out, "wb").write(data); break
        except Exception as e:
            print("retry", name, e)
            if c.get("src") == "AIC":
                url = c["url"]
            time.sleep(2)
    print(name, os.path.getsize(out) if os.path.exists(out) else "FAIL", flush=True)
    time.sleep(0.4)
json.dump(credits, open(os.path.join(HERE, "credits.json"), "w"), indent=1, ensure_ascii=False)
