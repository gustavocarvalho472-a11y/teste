"""Gera postar/CREDITOS.md: imagens, takes de filme e b-roll na ordem em que aparecem (a partir da timeline)."""
import json, os, re
import assets
HERE = os.path.dirname(os.path.abspath(__file__))
tl = json.load(open("/root/so/timeline.json"))
cr = json.load(open(os.path.join(HERE, "credits.json")))
broll = json.load(open(os.path.join(HERE, "broll.json")))        # b-roll → [autor, página]
seen, imgs, films, vids = set(), [], [], []
for s in tl["shots"]:
    f = assets.get(s["key"])["f"]
    if f in seen:
        continue
    seen.add(f)
    name = os.path.basename(f).rsplit(".", 1)[0]
    (imgs if f.startswith("img/") else films if f.startswith("vid/film/") else vids).append(name)
L = ["# Créditos: What Did Solomon Lose?", "", "## Imagens (ordem de aparição)", "",
     "| # | obra | autor | licença | fonte |", "|---|---|---|---|---|"]
for n, k in enumerate(imgs, 1):
    c = cr[k]
    t = c["title"].replace("File:", "").replace("|", "/")
    art = re.sub(r"^(.+?)\1$", r"\1", (c.get("artist") or "—").strip())     # "Unknown authorUnknown author"
    L.append(f"| {n} | {t} | {art} | {c['license']} | {c.get('source') or ''} |")
IA = "https://archive.org/details/"
FILMS = [("f_", "Cabiria", 1914, "Giovanni Pastrone", "GiovanniPastroneCabiria1914YouTube"),
         ("i_", "Intolerance", 1916, "D. W. Griffith", "intolerance-loves-struggle-throughout-the-ages-1916-1080p"),
         ("t_", "The Ten Commandments", 1923, "Cecil B. DeMille", "thetencommandments1923syncedsymphonicmusic"),
         ("b_", "Ben-Hur: A Tale of the Christ", 1925, "Fred Niblo", "ben-hur-fred-niblo-1925-ramon-novarro-film-muet"),
         ("k_", "The King of Kings", 1927, "Cecil B. DeMille", "the-king-of-kings_1927")]
L += ["", "## Filmes mudos (domínio público nos EUA, takes de até 2,8 s, sem som)", ""]
for pre, t, y, d, page in FILMS:
    L.append(f"- **{t}** ({y}), dir. {d}. Cópia: Internet Archive, {IA}{page} . Takes: " + ", ".join(f for f in films if f.startswith(pre)) + ".")
L += ["", "## Vídeos de apoio", ""]
for v in vids:
    a, u = broll[v]
    L.append(f"- {v}: {u} (Mixkit Stock Video Free License)" if a == "Mixkit" else f"- {v}: {a}, {u} (licença Pexels)")
L += ["", "## Textos citados", "",
      "- Bíblia: King James Version (domínio público).",
      "- Hebraico: texto massorético (1 Reis 3:9; 12:15; 2 Reis 23:13; 2 Samuel 12:25; Eclesiastes 12:13).",
      "- O escrito no rolo do rei (cena das mãos): Deuteronômio 6:4 em paleo-hebraico, fonte Noto Sans Phoenician (SIL OFL).",
      "", "Narração (voz sintética Kokoro, am_michael), trilha e efeitos: produzidos para o canal.", ""]
open(os.path.join(HERE, "postar", "CREDITOS.md"), "w").write("\n".join(L))
print(len(imgs), "imagens,", len(films), "takes,", len(vids), "b-roll")
