#!/usr/bin/env python3
"""Pipeline do vídeo estilo GODZEAL.

Uso:
  python3 pipeline.py edl          # roteiro/plano.py + roteiro/clipes.csv -> build/edl.csv
  python3 pipeline.py legendas     # build/edl.csv -> build/legendas.ass
  python3 pipeline.py render [--ate SEG] [--saida ARQ]   # trechos + look + legendas -> out/

Arquivos de entrada:
  roteiro/plano.py   texto, destaque e cena de cada bloco
  roteiro/clipes.csv bloco,clipe,inicio,velocidade   (velocidade 1.0 = normal, 0.7 = câmera lenta)
  build/look.txt     filtro de cor único (etapa 5)
  fonts/             Inter Display Bold + Instrument Serif Italic
  logo.png           opcional, canto inferior direito
"""
import csv, os, re, subprocess, sys, unicodedata
from pathlib import Path

import pysubs2

ROOT = Path(__file__).resolve().parent
BUILD, OUT, RAW = ROOT / "build", ROOT / "out", ROOT / "clips_raw"
GRADED = ROOT / "clips_graded"
FPS = 30

# ---- estilo da legenda (medido a partir do GODZEAL, ver ESTILO.md) ----
FONTE = "Inter Display"          # bold
FONTE_DESTAQUE = "Instrument Serif"  # itálico, palavra-chave (~1 a cada 3 blocos)
TAM = 64                          # maiúsculas ~4,3% da altura (GODZEAL: 4–5%)
TAM_DESTAQUE = 84                 # serifa tem olho menor: compensa
TRACKING = -1                     # quase neutro (frames reais não mostram aperto forte)
POS = (960, 540)                  # centro exato (frames reais: ~49–50% da altura)
SOMBRA_DESLOC, SOMBRA_BLUR, SOMBRA_ALPHA = 2, 6, "BF"  # 25%: GODZEAL quase não usa sombra

# ---- película (família "documental", vídeo de 714 mil views) ----
PELICULA = True                   # moldura de fotograma + cintilação
GRAO = 10                         # intensidade do grão (6 = sutil, 10–12 = película)
CINTILACAO = "0.018*sin(t*11)+0.012*sin(t*29)+0.008*sin(t*53)"
FADE_MS = 120
PALAVRAS_POR_SEG = 2.1  # GODZEAL narra a ~2,0; 2,1 dá ~3min30 com este roteiro

FUNCIONAIS = set("a o as os e de do da dos das em no na nos nas um uma que se para pra por com "
                 "ao à aos às te me lhe seu sua meu minha teu tua não mais mas ele ela eu "
                 "esse essa isso desse dessa nesse nessa este esta quem onde quando".split())


def norm(w):
    w = unicodedata.normalize("NFKD", w.lower())
    return re.sub(r"[^a-z0-9:]", "", "".join(c for c in w if not unicodedata.combining(c)))


def func(w):
    """palavra funcional? (mantém acento: "é" não é "e")"""
    return re.sub(r"[^\w]", "", w.lower()) in FUNCIONAIS


def palavras(texto):
    return texto.split()


def dur_bloco(texto):
    return round(max(2.2, len(palavras(texto)) / PALAVRAS_POR_SEG), 2)


def carregar_plano():
    ns = {}
    exec((ROOT / "roteiro" / "plano.py").read_text(encoding="utf-8"), ns)
    return ns["BLOCOS"]


# ---------------------------------------------------------------- EDL
def cmd_edl():
    plano = carregar_plano()
    clipes = {}
    with open(ROOT / "roteiro" / "clipes.csv", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            clipes[int(r["bloco"])] = r
    linhas, t = [], 0.0
    for i, (texto, destaque, *_ ) in enumerate(plano, 1):
        c = clipes.get(i)
        if not c:
            continue
        d = dur_bloco(texto)
        linhas.append(dict(bloco=i, texto=texto, destaque=destaque, clipe=c["clipe"],
                           inicio_no_clipe=float(c["inicio"]), duracao=d,
                           velocidade=float(c.get("velocidade") or 1.0), inicio_no_video=round(t, 2)))
        t += d
    validar(linhas)
    with open(BUILD / "edl.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(linhas[0]))
        w.writeheader(); w.writerows(linhas)
    print(f"edl.csv: {len(linhas)} blocos, {t:.1f}s")


def validar(linhas):
    uso, prev = {}, None
    for l in linhas:
        a, b = l["inicio_no_clipe"], l["inicio_no_clipe"] + l["duracao"] * l["velocidade"]
        for (x, y) in uso.get(l["clipe"], []):
            if a < y and x < b:
                sys.exit(f"bloco {l['bloco']}: trecho repetido de {l['clipe']}")
        uso.setdefault(l["clipe"], []).append((a, b))
        if len(uso[l["clipe"]]) > 3:
            sys.exit(f"{l['clipe']} usado mais de 3 vezes")
        if l["clipe"] == prev:
            sys.exit(f"bloco {l['bloco']}: mesmo clipe em blocos seguidos")
        prev = l["clipe"]


def ler_edl():
    with open(BUILD / "edl.csv", encoding="utf-8") as f:
        return [dict(r, duracao=float(r["duracao"]), inicio_no_clipe=float(r["inicio_no_clipe"]),
                     velocidade=float(r["velocidade"]), inicio_no_video=float(r["inicio_no_video"]))
                for r in csv.DictReader(f)]


# ----------------------------------------------------------- legendas
CUSTO_TAM = {1: 4.0, 2: 1.0, 3: 0.0, 4: 0.6}


def quebrar(ws, dest=frozenset()):
    """Pedaços de 1 a 4 palavras. Sempre quebra na pontuação; dentro de cada frase escolhe
    as quebras de menor custo: evita terminar em palavra funcional ("de", "que", "o"...),
    evita partir o destaque, prefere pedaços de 3 palavras."""
    fim = [bool(re.search(r"[.,!?:;…][\"”']?$", w)) for w in ws]
    frases, cur = [], []
    for i in range(len(ws)):
        cur.append(i)
        if fim[i]:
            frases.append(cur); cur = []
    if cur:
        frases.append(cur)
    out = []
    for fr in frases:
        n = len(fr)
        if n <= 4:
            out.append(fr); continue
        melhor = [0.0] + [float("inf")] * n
        de = [0] * (n + 1)
        for j in range(1, n + 1):
            for k in range(1, 5):
                if j - k < 0:
                    break
                c = melhor[j - k] + CUSTO_TAM[k]
                ult = fr[j - 1]
                if j < n:  # quebra depois de ult
                    if func(ws[ult]):
                        c += 3.0
                    if ult in dest and fr[j] in dest:
                        c += 10.0
                    if func(ws[fr[j]]):
                        c -= 0.5  # quebrar ANTES de "de/que/para..." soa natural
                if c < melhor[j]:
                    melhor[j], de[j] = c, j - k
        j, partes = n, []
        while j > 0:
            partes.append(fr[de[j]:j]); j = de[j]
        out.extend(reversed(partes))
    return out


def marcar_destaque(ws, destaque):
    alvo = [norm(x) for x in destaque.split()]
    nw = [norm(w) for w in ws]
    for i in range(len(ws) - len(alvo) + 1):
        if nw[i:i + len(alvo)] == alvo:
            return set(range(i, i + len(alvo)))
    return set()


def texto_ass(ws, idx, dest):
    base = f"{{\\fn{FONTE}\\b1\\i0\\fs{TAM}\\fsp{TRACKING}}}"
    acc = f"{{\\fn{FONTE_DESTAQUE}\\b0\\i1\\fs{TAM_DESTAQUE}\\fsp0}}"
    partes, modo = [], None
    for i in idx:
        m = i in dest
        if m != modo:
            partes.append(acc if m else base); modo = m
        partes.append(ws[i] + " ")
    return "".join(partes).rstrip()


def cmd_legendas(edl=None, saida=None):
    edl = edl or ler_edl()
    subs = pysubs2.SSAFile()
    subs.info.update({"PlayResX": "1920", "PlayResY": "1080", "WrapStyle": "2", "ScaledBorderAndShadow": "yes"})
    st = pysubs2.SSAStyle(fontname=FONTE, fontsize=TAM, bold=True, primarycolor=pysubs2.Color(255, 255, 255),
                          outline=0, shadow=0, spacing=TRACKING, alignment=pysubs2.Alignment.MIDDLE_CENTER,
                          marginl=0, marginr=0, marginv=0)
    subs.styles["Default"] = st
    x, y = POS
    for b in edl:
        ws = palavras(b["texto"])
        dest = marcar_destaque(ws, b.get("destaque", ""))
        pedacos = quebrar(ws, dest)
        t0, total = b["inicio_no_video"], b["duracao"]
        n = sum(len(p) for p in pedacos)
        for p in pedacos:
            d = total * len(p) / n
            s, e = pysubs2.make_time(s=t0), pysubs2.make_time(s=t0 + d)
            txt = texto_ass(ws, p, dest)
            sombra = (f"{{\\an5\\pos({x + SOMBRA_DESLOC},{y + SOMBRA_DESLOC})\\fad({FADE_MS},0)"
                      f"\\blur{SOMBRA_BLUR}\\1c&H000000&\\1a&H{SOMBRA_ALPHA}&}}")
            frente = f"{{\\an5\\pos({x},{y})\\fad({FADE_MS},0)}}"
            subs.append(pysubs2.SSAEvent(start=s, end=e, layer=0, text=sombra + txt))
            subs.append(pysubs2.SSAEvent(start=s, end=e, layer=1, text=frente + txt))
            t0 += d
    saida = saida or BUILD / "legendas.ass"
    subs.save(str(saida))
    print(f"{saida.name}: {len(subs) // 2} legendas")


# ------------------------------------------------------------- render
def run(cmd):
    print("$", " ".join(str(c) for c in cmd[:6]), "...", flush=True)
    subprocess.run(cmd, check=True)


def look():
    arq = "look_pelicula.txt" if PELICULA else "look.txt"  # documental/película | cinematográfico
    return " ".join((BUILD / arq).read_text().split())


def cmd_render(ate=None, saida=None):
    edl = ler_edl()
    if ate:
        edl = [b for b in edl if b["inicio_no_video"] < ate]
    GRADED.mkdir(exist_ok=True); OUT.mkdir(exist_ok=True)
    lista = BUILD / "concat.txt"
    with open(lista, "w") as L:
        for k, b in enumerate(edl, 1):
            seg = GRADED / f"{int(b['bloco']):02d}_{Path(b['clipe']).stem}_{b['inicio_no_clipe']:g}.mp4"
            if not seg.exists():
                v = b["velocidade"]
                print(f"[{k}/{len(edl)}] bloco {b['bloco']}: {b['clipe']} @{b['inicio_no_clipe']}s", flush=True)
                vf = f"setpts=PTS/{v}," + look() if v != 1 else look()
                run(["ffmpeg", "-v", "error", "-stats", "-y", "-ss", str(b["inicio_no_clipe"]),
                     "-t", f"{b['duracao'] * v + 0.5:.3f}", "-i", RAW / b["clipe"], "-filter_complex", vf,
                     "-t", f"{b['duracao']:.3f}", "-r", str(FPS), "-an", "-c:v", "libx264", "-crf", "16",
                     "-preset", "veryfast", "-pix_fmt", "yuv420p", seg])
            L.write(f"file '{seg}'\n")
    total = sum(b["duracao"] for b in edl)
    corte = BUILD / "corte.mp4"
    run(["ffmpeg", "-v", "error", "-stats", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", corte])
    ass = BUILD / "legendas.ass"
    cmd_legendas(edl, ass)
    saida = Path(saida) if saida else OUT / "se_voce_caiu_de_novo_v1.mp4"
    fontes = ROOT / "fonts"
    entradas = ["-i", corte, "-f", "lavfi", "-t", f"{total:.3f}", "-i", "anullsrc=r=48000:cl=stereo",
                "-loop", "1", "-i", BUILD / "moldura_pelicula.png"]
    fc = "[0:v]"
    if PELICULA:  # cintilação + moldura de fotograma com cantos arredondados
        fc += f"eq=brightness='{CINTILACAO}':eval=frame[f0];[f0][2:v]overlay=0:0:shortest=1"
    else:
        fc += "null"
    # legenda por cima da moldura; grão por último, sobre tudo, como película
    fc += f",ass={ass}:fontsdir={fontes},noise=alls={GRAO}:allf=t"
    logo = ROOT / "logo.png"
    if logo.exists():
        entradas += ["-i", logo]
        fc += "[v0];[3:v]scale=110:-1,format=rgba,colorchannelmixer=aa=0.6[lg];[v0][lg]overlay=W-w-40:H-h-40[v]"
    else:
        fc += "[v]"
    run(["ffmpeg", "-v", "error", "-stats", "-y", *entradas, "-filter_complex", fc, "-map", "[v]", "-map", "1:a",
         "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", "-maxrate", "16M", "-bufsize", "32M",
         "-r", str(FPS), "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "128k", "-shortest", "-movflags", "+faststart", saida])
    print(f"\n{saida}  {total:.1f}s  {len(edl)} cortes")


# ------------------------------------------------------ folha de contato
def cmd_contato(filtro=""):
    """Um quadro por clipe (3 momentos: 20%, 50%, 80%) com nome e duração -> build/contact_sheet.jpg"""
    thumbs = BUILD / "thumbs"; thumbs.mkdir(exist_ok=True)
    fonte = ROOT / "fonts" / "InterDisplay-Bold.otf"
    linhas = []
    for c in sorted(RAW.glob("*.mp4")):
        if filtro and filtro not in c.name:
            continue
        d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", c],
                                 capture_output=True, text=True).stdout or 0)
        tira = thumbs / f"{c.stem}.jpg"
        quadros = []
        for k, frac in enumerate((0.2, 0.5, 0.8)):
            q = thumbs / f"{c.stem}_{k}.png"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{d * frac:.2f}", "-i", c, "-frames:v", "1",
                            "-vf", "scale=400:225:force_original_aspect_ratio=increase,crop=400:225", q], check=True)
            quadros.append(q)
        rot = f"{c.stem}  {d:.0f}s  · 20 / 50 / 80".replace(":", "\\:")
        subprocess.run(["ffmpeg", "-v", "error", "-y", *sum([["-i", q] for q in quadros], []), "-filter_complex",
                        f"hstack=3,pad=iw:ih+44:0:44:color=0x111111,drawtext=fontfile={fonte}:text='{rot}':"
                        f"fontcolor=white:fontsize=26:x=12:y=10", tira], check=True)
        for q in quadros:
            q.unlink()
        linhas.append(tira)
    lista = BUILD / "contato.txt"
    lista.write_text("".join(f"file '{t}'\n" for t in linhas))
    saida = BUILD / "contact_sheet.jpg"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *sum([["-i", t] for t in linhas], []), "-filter_complex",
                    f"vstack={len(linhas)}" if len(linhas) > 1 else "null", saida], check=True)
    print(f"{saida}: {len(linhas)} clipes")


if __name__ == "__main__":
    a = sys.argv[1:] or ["render"]
    if a[0] == "edl":
        cmd_edl()
    elif a[0] == "contato":
        cmd_contato(a[1] if len(a) > 1 else "")
    elif a[0] == "legendas":
        cmd_legendas()
    elif a[0] == "render":
        ate = float(a[a.index("--ate") + 1]) if "--ate" in a else None
        saida = a[a.index("--saida") + 1] if "--saida" in a else None
        cmd_render(ate, saida)
