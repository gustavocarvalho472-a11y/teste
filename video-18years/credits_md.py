"""Gera postar/CREDITOS.md: imagens, takes de filme e b-roll na ordem em que aparecem (a partir da timeline)."""
import json, os, re
import assets
HERE = os.path.dirname(os.path.abspath(__file__))
tl = json.load(open("/root/y18/timeline.json"))
cr = json.load(open(os.path.join(HERE, "credits.json")))
pex = {}
for fn in ("/root/y18/vid/list_g6.txt",):
    for ln in open(fn):
        p = ln.split()
        if len(p) >= 4:
            pex[p[0]] = (p[2].replace("_", " "), p[3])
MIX = {"river_v": 51662, "camels_v": 4285, "lathe_v": 772, "knead_v": 42467, "dough_v": 42466, "flour_v": 42464, "sadman_v": 4701,
       "windowsil_v": 924, "pew_v": 22718, "fire_v": 2709, "campfire_v": 1243, "plateau_v": 26070, "arid_v": 52009,
       "arid2_v": 50199, "desplat_v": 2092, "mother_v": 8734}
mk = {ln.split()[0]: ln.split()[1] for ln in open("/root/y18/q/mk_info.txt") if ln.strip()}
mk["8734"] = "https://mixkit.co/free-stock-video/mother-and-daughter-cleaning-the-kitchen-8734/"
seen, imgs, films, vids = set(), [], [], []
for s in tl["shots"]:
    f = assets.get(s["key"])["f"]
    if f in seen:
        continue
    seen.add(f)
    name = os.path.basename(f).rsplit(".", 1)[0]
    (imgs if f.startswith("img/") else films if f.startswith("vid/film/") else vids).append(name)
L = ["# Créditos: The Missing Years (Jesus dos 12 aos 30)", "", "## Imagens (ordem de aparição)", "",
     "| # | obra | autor | licença | fonte |", "|---|---|---|---|---|"]
for n, k in enumerate(imgs, 1):
    c = cr[k]
    t = c["title"].replace("File:", "").replace("|", "/")
    art = re.sub(r"^(.+?)\1$", r"\1", (c.get("artist") or "—").strip())     # "Unknown authorUnknown author"
    L.append(f"| {n} | {t} | {art} | {c['license']} | {c.get('source') or ''} |")
L += ["", "## Filmes (domínio público, takes de até 2,8 s, sem som)", "",
      "- **From the Manger to the Cross** (1912), dir. Sidney Olcott, filmado na Palestina e no Egito. Domínio público.",
      "  Cópia: Internet Archive, https://archive.org/details/from-the-manger-to-the-cross-1912_202605 (Public Domain Mark). Takes: " + ", ".join(f for f in films if f.startswith("m_")) + ".",
      "- **The King of Kings** (1927), dir. Cecil B. DeMille. Domínio público nos EUA desde 2023.",
      "  Cópia: Internet Archive, https://archive.org/details/the-king-of-kings_1927 . Takes: " + ", ".join(f for f in films if f.startswith("k_")) + ".",
      "", "## Vídeos de apoio", ""]
for v in vids:
    if v in pex:
        L.append(f"- {v}: {pex[v][0]}, {pex[v][1]} (licença Pexels)")
    else:
        L.append(f"- {v}: Mixkit, {mk[str(MIX[v])]} (Mixkit Stock Video Free License)")
L += ["", "## Textos citados", "",
      "- Bíblia: King James Version (domínio público).",
      "- Josefo, *Antiguidades* 17.271-272 e 17.289 (trad. Whiston): https://lexundria.com/j_aj/17.289/wst",
      "- Justino Mártir, *Diálogo com Trifão* 88: https://www.newadvent.org/fathers/01286.htm",
      "- Evangelho da Infância de Tomé, cap. 2 a 4: https://www.newadvent.org/fathers/0846.htm",
      "- J. Archibald Douglas e Max Müller sobre Notovitch (1894-1896): https://tertullian.org/rpearse/scanned/notovitch.htm",
      "- William Blake, prefácio de *Milton* (c. 1804), \"And did those feet in ancient time\".",
      "", "Narração (voz sintética Kokoro, am_michael), trilha e efeitos: produzidos para o canal.", ""]
open(os.path.join(HERE, "postar", "CREDITOS.md"), "w").write("\n".join(L))
print(len(imgs), "imagens,", len(films), "takes,", len(vids), "b-roll")
