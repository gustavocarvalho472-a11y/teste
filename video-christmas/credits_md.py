"""Gera postar/CREDITOS.md: imagens, takes de filme e b-roll na ordem em que aparecem (a partir da timeline)."""
import json, os, re
import assets
HERE = os.path.dirname(os.path.abspath(__file__))
tl = json.load(open("/root/xm/timeline.json"))
cr = json.load(open(os.path.join(HERE, "credits.json")))
broll = json.load(open(os.path.join(HERE, "broll.json")))        # b-roll → [autor, página]
seen, imgs, films, vids, ia = set(), [], [], [], []
for s in tl["shots"]:
    f = assets.get(s["key"])["f"]
    if f in seen:
        continue
    seen.add(f)
    name = os.path.basename(f).rsplit(".", 1)[0]
    if f.startswith("img/ai_"):
        ia.append(name)
    else:
        (imgs if f.startswith("img/") else films if f.startswith("vid/film/") else vids).append(name)
L = ["# Créditos: Why Is It 2026?", "", "## Imagens (ordem de aparição)", "",
     "| # | obra | autor | licença | fonte |", "|---|---|---|---|---|"]
for n, k in enumerate(imgs, 1):
    c = cr[k]
    t = c["title"].replace("File:", "").replace("|", "/")
    art = re.sub(r"\s+", " ", re.sub(r"^(.+?)\1$", r"\1", (c.get("artist") or "—").strip()))
    L.append(f"| {n} | {t} | {art} | {c['license']} | {c.get('source') or ''} |")
if ia:
    L += ["", "## Imagens geradas por IA para o canal", "", "Ilustrações, não fotografias: " + ", ".join(ia) + "."]
L += ["", "## Desenhadas em código para o vídeo", "",
      "- A pedra com o decreto do calendário é uma ILUSTRAÇÃO com a tradução em inglês do texto de Priene (9 a.C.). O original é em grego.",
      "- A linha do tempo, a porta com luz por trás e o céu estrelado."]
IA = "https://archive.org/details/"
FILMS = [("m_", "From the Manger to the Cross", 1912, "Sidney Olcott", "from-the-manger-to-the-cross-1912_202605"),
         ("c_", "Christus", 1916, "Giulio Antamoro", "christmas3_202512"),
         ("b_", "Ben-Hur: A Tale of the Christ", 1925, "Fred Niblo", "benhur-a-tale-of-the-christ_1927"),
         ("k_", "The King of Kings", 1927, "Cecil B. DeMille", "the-king-of-kings_1927")]
L += ["", "## Filmes mudos (domínio público nos EUA, takes de até 2,8 s, sem som)", ""]
for pre, t, y, d, page in FILMS:
    L.append(f"- **{t}** ({y}), dir. {d}. Cópia: Internet Archive, {IA}{page} . Takes: " + ", ".join(f for f in films if f.startswith(pre)) + ".")
left = [f for f in films if not f.startswith(tuple(p for p, *_ in FILMS))]
assert not left, left
L += ["", "## Vídeos de apoio", ""]
for v in vids:
    a, u = broll[v]
    L.append(f"- {v}: {u} (Mixkit Stock Video Free License)" if a == "Mixkit" else f"- {v}: {a}, {u} (licença Pexels)")
L += ["", "## Textos citados", "",
      "- Bíblia: King James Version (domínio público).",
      "- Dionísio Exíguo, carta a Petrônio (525 d.C.): https://www.tertullian.org/fathers/dionysius_exiguus_easter_01.htm",
      "- Inscrição do calendário de Priene (9 a.C.): https://en.wikipedia.org/wiki/Priene_calendar_inscription",
      "- Grande Rolo de Isaías: https://en.wikipedia.org/wiki/Isaiah_Scroll",
      "- Édito de Diocleciano (303 d.C.): https://www.historytoday.com/archive/months-past/diocletians-great-persecution",
      "", "## Trilha", "",
      "Arranjo original, tocado por síntese, sobre melodias em domínio público: Veni Emmanuel, Silent Night, O Sacred Head, "
      "Angels We Have Heard on High, We Three Kings e Joy to the World.",
      "", "Narração (voz sintética Kokoro, am_michael), trilha e efeitos: produzidos para o canal.", ""]
open(os.path.join(HERE, "postar", "CREDITOS.md"), "w").write("\n".join(L))
print(len(imgs), "imagens,", len(ia), "IA,", len(films), "takes,", len(vids), "b-roll")
