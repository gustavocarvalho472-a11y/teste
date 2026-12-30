"""Gera os JPEGs (1080x1350) e a agenda de uma semana de posts.
uso: python3 gerar.py semana-01.json saida/ --biblia pt_acf.json"""
import argparse, datetime as dt, json
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

W, H = 1080, 1350
# As medidas abaixo sao do quadro 3:4 da grade do perfil (1080x1440). O post e 4:5,
# que a grade amplia por 1440/1350; dividir por Z faz a miniatura sair no tamanho certo.
Z = 1440 / 1350
SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
HELV = "/usr/share/fonts/opentype/urw-base35/NimbusSans-Regular.otf"
HELV_B = "/usr/share/fonts/opentype/urw-base35/NimbusSans-Bold.otf"
SS = 4  # superamostragem
# fundo, texto, fonte, tamanho, entrelinha, margem, textura, afinar traco (fracao do corpo)
ESTILOS = {
    "cafe":     ("#27221e", "#f3efea", SERIF, 50, 56, 116, 2, 0),
    "branco":   ("#ffffff", "#000000", HELV, 98, 119, 66, 0, 0.008),
    "preto":    ("#000000", "#ffffff", HELV, 67, 96, 101, 0, 0.008),
    "vermelho": ("#cf3a3c", "#140000", HELV_B, 48, 58, 109, 3, 0),
}
LIVROS = {"is": "Isaías", "sl": "Salmos", "js": "Josué", "1pe": "1 Pedro", "mt": "Mateus"}
TAGS = ["#fé #Deus #Jesus", "#oração #fé #Deus", "#Jesus #esperança #fé", "#Bíblia #fé #Deus"]


def quebrar(texto, fonte, larg):
    linhas = []
    for par in texto.split("\n"):
        atual = ""
        for pal in par.split(" "):
            teste = (atual + " " + pal).strip()
            if atual and fonte.getlength(teste) > larg:
                linhas.append(atual)
                atual = pal
            else:
                atual = teste
        linhas.append(atual)
    return linhas


def desenhar(texto, estilo, pos, destino, rodape=None):
    fundo, cor, arq, tam, entre, marg, ruido, fino = ESTILOS[estilo]
    if estilo in ("cafe", "vermelho"):  # nesses o texto corre em linha longa
        texto = " ".join(texto.split())
    if rodape:
        texto += "\n\n" + rodape
    larg = 1080 - 2 * marg + 40
    f = ImageFont.truetype(arq, 1000)
    while True:
        linhas = quebrar(texto, f, larg * 1000 / tam)
        if len(linhas) * entre <= 760:
            break
        tam, entre = tam * 0.96, entre * 0.96
    # evita palavra sozinha na ultima linha: estreita sem criar linha nova
    alvo = larg
    while len(linhas) > 1 and " " not in linhas[-1] and estilo in ("cafe", "vermelho") and alvo > 300:
        alvo -= 15
        nova = quebrar(texto, f, alvo * 1000 / tam)
        if len(nova) > len(linhas):
            break
        linhas = nova
    total = len(linhas) * entre
    y = {"alto": 430, "meio": (1440 - total) / 2, "baixo": 1050 - total + entre}[pos]
    x = marg
    if estilo == "vermelho":
        x = (1080 - max(f.getlength(l) for l in linhas) * tam / 1000) / 2
    k = SS / Z
    masc = Image.new("L", (W * SS, H * SS), 0)
    d = ImageDraw.Draw(masc)
    fonte = ImageFont.truetype(arq, tam * k)
    for i, ln in enumerate(linhas):
        d.text((((x - 540) / Z + 540) * SS, (y + i * entre) * k), ln, font=fonte, fill=255)
    if fino:
        cx = masc.getbbox()  # so a area do texto, o filtro e lento
        cx = (cx[0] - 9, cx[1] - 9, cx[2] + 9, cx[3] + 9)
        masc.paste(masc.crop(cx).filter(ImageFilter.MinFilter(2 * round(tam * k * fino) + 1)), cx[:2])
    masc = masc.resize((W, H), Image.LANCZOS)
    img = Image.new("RGB", (W, H), fundo)
    if ruido:
        g = Image.effect_noise((W, H), 40).filter(ImageFilter.GaussianBlur(0.7))
        r = [c.point(lambda v: v) for c in img.split()]
        r = [ImageChops.add(c, g.point(lambda v: int((v - 128) * ruido / 14) + 128), 1, -128) for c in r]
        img = Image.merge("RGB", r)
    img.paste(Image.new("RGB", (W, H), cor), (0, 0), masc)
    img.save(destino, quality=95, subsampling=0)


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
