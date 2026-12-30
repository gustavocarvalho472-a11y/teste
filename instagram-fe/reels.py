"""Reels estaticos (1080x1920, sem som: a musica entra pelo app do Instagram).
uso: python3 reels.py reels-01.json saida-reels/"""
import json, random, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont
from gerar import HELV, HELV_B, quebrar

W, H, SS, SEG = 1080, 1920, 3, 7
SRC = str(Path(__file__).parent / "fontes/SourceSerif4-Regular.ttf")
CORES = {"salmao": "#f58486", "azul": "#92eaf7", "branco": "#ffffff", "rubro": "#c72222"}
# fundo, cor, fonte, corpo, entrelinha, margem esquerda, largura da coluna, grao, afinar
FORMATOS = {
    "fino":     ("#000000", "#ffffff", HELV, 36, 49, 156, 560, 0, .010),
    "serifa":   ("#000000", "#ffffff", SRC, 37, 49, 133, 540, 0, 0),
    "grao":     ("#1f1f1f", None, HELV_B, 46, 60, 98, 700, 3, 0),
    "vermelho": ("#df2533", "#120000", HELV_B, 49, 58, 87, 700, 3, 0),
    "repita":   ("#161616", "#fff4a1", SRC, 52, 66, None, 960, 2, 0),
}


def luzes(semente):
    """Fundo proprio: luzes noturnas desfocadas em preto e branco."""
    r, img = random.Random(semente), Image.new("L", (W, H), 18)
    for raio, n, blur, br in ((70, 9, 26, 70), (26, 26, 7, 105), (7, 40, 2, 160)):
        c = Image.new("L", (W, H), 0); d = ImageDraw.Draw(c)
        for _ in range(n):
            x, y, q = r.gauss(W / 2, 330), r.triangular(500, 1750, 1350), raio * r.uniform(.6, 1.3)
            d.ellipse((x - q, y - q, x + q, y + q), fill=int(br * r.uniform(.35, 1)))
        img = ImageChops.lighter(img, c.filter(ImageFilter.GaussianBlur(blur)))
    return Image.merge("RGB", [img.point(lambda v: int(v * .62))] * 3)


def quadro(p):
    fundo, cor, arq, tam, entre, x, larg, grao, fino = FORMATOS[p["f"]]
    cor = cor or CORES[p["cor"]]
    linhas = quebrar(p["t"], ImageFont.truetype(arq, 1000), larg * 1000 / tam)
    fonte = ImageFont.truetype(arq, tam * SS)
    m = Image.new("L", (W * SS, H * SS), 0); d = ImageDraw.Draw(m)
    y = H * .502 - len(linhas) * entre / 2
    for i, l in enumerate(linhas):
        px = x * SS if x else (W * SS - fonte.getlength(l)) / 2
        d.text((px, (y + i * entre) * SS), l, font=fonte, fill=255)
    if fino:
        b = m.getbbox(); b = (b[0] - 9, b[1] - 9, b[2] + 9, b[3] + 9)
        m.paste(m.crop(b).filter(ImageFilter.MinFilter(3)), b[:2])
    m = m.resize((W, H), Image.LANCZOS)
    img = luzes(p["n"]) if p["f"] == "repita" else Image.new("RGB", (W, H), fundo)
    if grao:
        g = Image.effect_noise((W, H), 40).filter(ImageFilter.GaussianBlur(.7)).point(lambda v: int((v - 128) * grao / 14) + 128)
        img = Image.merge("RGB", [ImageChops.add(c, g, 1, -128) for c in img.split()])
    img.paste(Image.new("RGB", (W, H), cor), (0, 0), m)
    return img


def fazer(p, out):
    base = out / f"reel-{p['n']:02d}"
    quadro(p).save(f"{base}.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-framerate", "30", "-i", f"{base}.png", "-t", str(SEG),
                    "-c:v", "libx264", "-preset", "veryfast", "-tune", "stillimage", "-crf", "16", "-pix_fmt", "yuv420p",
                    "-movflags", "+faststart", f"{base}.mp4"], check=True)


if __name__ == "__main__":
    out = Path(sys.argv[2]); out.mkdir(exist_ok=True)
    ps = json.loads(Path(sys.argv[1]).read_text("utf-8"))
    with ThreadPoolExecutor(2) as ex:
        list(ex.map(lambda p: fazer(p, out), ps))
    print(len(ps), "reels")
