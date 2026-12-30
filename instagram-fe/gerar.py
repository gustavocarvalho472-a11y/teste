"""Gera os JPEGs (1080x1350) e a agenda de uma semana de posts.
uso: python3 gerar.py semana-01.json saida/ --biblia pt_acf.json"""
import argparse, datetime as dt, json
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W, H, M = 1080, 1350, 110
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
INTER = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
# fundo, texto, fonte, tamanho, intensidade da textura
ESTILOS = {
    "cafe":     ("#29231f", "#ece6dc", SERIF, 54, 9),
    "noite":    ("#161d2b", "#e4e8f0", SERIF, 54, 9),
    "creme":    ("#e9e1d2", "#2b2520", SERIF, 56, 7),
    "branco":   ("#ffffff", "#141414", INTER % "Light", 66, 0),
    "preto":    ("#000000", "#f4f4f4", INTER % "Light", 62, 0),
    "vermelho": ("#cf3a3c", "#140606", INTER % "Bold", 54, 12),
}
LIVROS = {"is": "Isaías", "sl": "Salmos", "js": "Josué", "1pe": "1 Pedro", "mt": "Mateus"}
TAGS = ["#fé #Deus #Jesus", "#oração #fé #Deus", "#Jesus #esperança #fé", "#Bíblia #fé #Deus"]


def quebrar(d, texto, fonte, larg):
    linhas = []
    for par in texto.split("\n"):
        atual = ""
        for pal in par.split(" "):
            teste = (atual + " " + pal).strip()
            if atual and d.textlength(teste, font=fonte) > larg:
                linhas.append(atual)
                atual = pal
            else:
                atual = teste
        linhas.append(atual)
    return linhas


def desenhar(texto, estilo, pos, destino, rodape=None):
    fundo, cor, arq, tam, ruido = ESTILOS[estilo]
    img = Image.new("RGB", (W, H), fundo)
    if ruido:
        g = Image.effect_noise((W, H), ruido * 2).convert("L")
        img = Image.blend(img, Image.merge("RGB", [g] * 3), 0.05)
    d = ImageDraw.Draw(img)
    while True:
        f = ImageFont.truetype(arq, tam)
        linhas = quebrar(d, texto, f, W - 2 * M)
        alt = int(tam * 1.34)
        if len(linhas) * alt <= H * 0.6:
            break
        tam -= 2
    total = len(linhas) * alt + (90 if rodape else 0)
    y = {"alto": 300, "meio": (H - total) // 2, "baixo": H - 300 - total}[pos]
    for ln in linhas:
        d.text((M, y), ln, font=f, fill=cor)
        y += alt
    if rodape:
        d.text((M, y + 40), rodape, font=ImageFont.truetype(INTER % "Regular", 32), fill=cor)
    img.save(destino, quality=92, subsampling=0)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("semana"); a.add_argument("saida"); a.add_argument("--biblia", required=True)
    a = a.parse_args()
    cfg = json.loads(Path(a.semana).read_text("utf-8"))
    biblia = {l["abbrev"]: l["chapters"] for l in json.loads(Path(a.biblia).read_text("utf-8-sig"))}
    out = Path(a.saida); out.mkdir(parents=True, exist_ok=True)
    ini, hs, agenda = dt.date.fromisoformat(cfg["inicio"]), cfg["horarios"], []
    for i, p in enumerate(cfg["posts"]):
        dia, h = ini + dt.timedelta(days=i // len(hs)), hs[i % len(hs)]
        rod, slides = None, p.get("t")
        if "v" in p:
            l, c, v = p["v"]
            slides, rod = [biblia[l][c - 1][v - 1].strip().replace(" ;", ";")], f"{LIVROS[l]} {c}:{v} (ACF)"
        nomes = []
        for k, t in enumerate(slides, 1):
            n = f"{i + 1:02d}-{k}.jpg"
            desenhar(t, p["s"], p["p"], out / n, rod); nomes.append(n)
        agenda.append({"n": i + 1, "publishAt": f"{dia}T{h}:00{cfg['fuso']}", "imagens": nomes,
                       "texto": " / ".join(slides).replace("\n", " "),
                       "legenda": f"{p['l']}\n\n{TAGS[i % len(TAGS)]}"})
    (out / "agenda.json").write_text(json.dumps(agenda, ensure_ascii=False, indent=1), "utf-8")
    print(len(agenda), "posts,", sum(len(x["imagens"]) for x in agenda), "imagens")


if __name__ == "__main__":
    main()
