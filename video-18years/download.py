"""Baixa as imagens escolhidas (pick.json) em alta e grava credits.json."""
import json, os, sys, time, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from commons import get
HERE = os.path.dirname(os.path.abspath(__file__))
W = os.environ.get("G6", "/root/y18")
SRC = {}
for tag, fn in (("C", "cands.json"), ("C2", "cands2.json"), ("C3", "cands3.json"), ("M", "mcands.json"), ("M2", "mcands2.json")):
    if os.path.exists(os.path.join(W, fn)):
        SRC[tag] = json.load(open(os.path.join(W, fn)))
pick = json.load(open(os.path.join(HERE, "pick.json")))
credits = {}
for name, ref in pick.items():
    src, kk = ref.split(":"); key, idx = kk.split("#")
    c = SRC[src][key][int(idx)]
    out = f"{W}/img/{name}.jpg"
    url = c["url"]
    alt = None
    if src.startswith("C") and c.get("thumb"):
        # miniaturas em larguras-padrão vêm do cache; o arquivo original costuma dar 429
        std = [w for w in (3840, 1920, 1280, 960) if w <= c["w"]]
        if std:
            url = re.sub(r"([/-])\d+px-", lambda m_: f"{m_.group(1)}{std[0]}px-", c["thumb"])
        else:
            alt = re.sub(r"([/-])\d+px-", lambda m_: f"{m_.group(1)}500px-", c["thumb"])      # original pequeno; se falhar, 500 px
    elif c.get("src") == "AIC":
        url = url.replace("/full/1686,/", "/full/3000,/")
    credits[name] = dict(title=c["title"], artist=c.get("artist", ""), license=c["license"],
                         source=c.get("descurl"), via=("Wikimedia Commons" if src.startswith("C") else c.get("src")))
    if os.path.exists(out) and os.path.getsize(out) > 20000:
        continue
    for attempt in range(2):
        try:
            data = get(url)
            if len(data) < 5000 and c.get("src") == "AIC":
                raise RuntimeError("small")
            open(out, "wb").write(data); break
        except Exception as e:
            print("retry", name, e)
            if c.get("src") == "AIC":
                url = c["url"]
            elif alt:
                url = alt
            time.sleep(2)
    print(name, os.path.getsize(out) if os.path.exists(out) else "FAIL", flush=True)
    time.sleep(0.4)
old = json.load(open(os.path.join(HERE, "credits.json"))) if os.path.exists(os.path.join(HERE, "credits.json")) else {}
old.update(credits)
json.dump(old, open(os.path.join(HERE, "credits.json"), "w"), indent=1, ensure_ascii=False)
