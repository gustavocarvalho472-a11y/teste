"""Gera postar/CREDITOS.md: imagens, takes de filme e b-roll na ordem em que aparecem (a partir da timeline)."""
import json, os, re
import assets
HERE = os.path.dirname(os.path.abspath(__file__))
tl = json.load(open("/root/wj/timeline.json"))
cr = json.load(open(os.path.join(HERE, "credits.json")))
pex = {}
for fn in ("/root/wj/vid/list_g6.txt",):
    for ln in open(fn):
        p = ln.split()
        if len(p) >= 4:
            pex[p[0]] = (p[2].replace("_", " "), p[3])
seen, imgs, films, vids = set(), [], [], []
for s in tl["shots"]:
    f = assets.get(s["key"])["f"]
    if f in seen:
        continue
    seen.add(f)
    name = os.path.basename(f).rsplit(".", 1)[0]
    (imgs if f.startswith("img/") else films if f.startswith("vid/film/") else vids).append(name)
L = ["# Créditos — Who Is Jesus? Prophet, Messiah or God?", "", "## Imagens (ordem de aparição)", "",
     "| # | obra | autor | licença | fonte |", "|---|---|---|---|---|"]
for n, k in enumerate(imgs, 1):
    c = cr[k]
    t = c["title"].replace("File:", "").replace("|", "/")
    art = re.sub(r"^(.+?)\1$", r"\1", (c.get("artist") or "—").strip())     # "Unknown authorUnknown author"
    L.append(f"| {n} | {t} | {art} | {c['license']} | {c.get('source') or ''} |")
L += ["", "## Filmes (domínio público, takes de até 2,8 s, sem som)", "",
      "- **The King of Kings** (1927), dir. Cecil B. DeMille. Domínio público nos EUA desde 2023. Cópia: Internet Archive,",
      "  https://archive.org/details/the-king-of-kings_1927 . Takes usados: " + ", ".join(f for f in films if not f.startswith("c_")) + ".",
      "", "## Vídeos de apoio (Pexels, licença Pexels)", ""]
for v in vids:
    if v in pex:
        L.append(f"- {v}: {pex[v][0]} — {pex[v][1]}")
L += ["", "## Textos citados", "",
      "- Bíblia: King James Version (domínio público).",
      "- Corão: tradução de Marmaduke Pickthall, *The Meaning of the Glorious Koran* (1930), domínio público nos EUA;",
      "  texto conferido em api.quran.com (tradução 19). Versículos: 3:45, 3:49, 4:48, 4:157, 4:171, 5:110.",
      "- Josefo, *Antiguidades* 20.200; Tácito, *Anais* 15.44; Talmude Babilônico, Sanhedrin 43a; Maimônides, *Mishné Torá*,",
      "  Reis 11:4; Plínio, o Jovem, *Cartas* 10.96; C. S. Lewis, *Mere Christianity* (paráfrase do trilema).",
      "", "Narração (voz sintética Kokoro, am_michael), trilha e efeitos: produzidos para o canal.", ""]
open(os.path.join(HERE, "postar", "CREDITOS.md"), "w").write("\n".join(L))
print(len(imgs), "imagens,", len(films), "takes,", len(vids), "b-roll")
