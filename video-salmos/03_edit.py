"""Monta o vídeo com FFmpeg a partir de cenas.json + timeline.json + audio/narracao.wav.

  python 03_edit.py --previa 120     -> out/previa_2min.mp4
  python 03_edit.py                  -> out/oracao_da_noite_salmos.mp4

Etapas, todas retomáveis (o que já existe em work/ é reaproveitado):
  1. um segmento por cena (clipe em câmera lenta + Ken Burns + texto do versículo)
  2. um arquivo por bloco (crossfade de 1 s entre cenas + look: escurecer, tom quente, vinheta, grão)
  3. concatena os blocos
  4. trilha (pad sintetizado), ducking sob a voz, final só música + voz baixinha, -14 LUFS
"""
import argparse, hashlib, json, math, os, subprocess, sys, textwrap
from concurrent.futures import ThreadPoolExecutor
import numpy as np, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS, XF = 1920, 1080, 30, 1.0
LOOKS = {
 # escuro e quente (vídeos antigos, noturnos)
 "noite": ("eq=brightness=-0.06:saturation=0.85,"
           "colorbalance=rs=0.05:gs=0.01:bs=-0.05:rm=0.04:bm=-0.04,"
           "vignette=angle=PI/4.5,noise=c0s=5:c0f=t,format=yuv420p"),
 # editorial / filme: pretos levantados, contraste suave, quente nos claros, grão visível
 "filme": ("eq=contrast=0.93:brightness=0.015:saturation=1.06,"
           "curves=all='0/0.06 0.25/0.27 0.75/0.76 1/0.96',"
           "colorbalance=rs=0.03:bs=-0.03:rm=0.02:gm=0.01:bm=-0.03:rh=0.03:bh=-0.04,"
           "vignette=angle=PI/6,noise=c0s=8:c0f=t+u,format=yuv420p"),
}
LOOK = LOOKS[os.environ.get("LOOK", "filme")]
FONTE = "fonts/Inter[opsz,wght].ttf"  # sem serifa moderna, peso Bold
WORK = "work"
for d in (WORK, f"{WORK}/seg", f"{WORK}/txt", f"{WORK}/blocos", "out"): os.makedirs(d, exist_ok=True)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        sys.stderr.write(" ".join(cmd) + "\n" + r.stderr[-3000:]); raise RuntimeError("ffmpeg falhou")
    return r

def h(obj): return hashlib.md5(json.dumps(obj, sort_keys=True).encode()).hexdigest()[:10]

# ---------- texto na tela ----------
def png_texto(frase, ref):
    path = f"{WORK}/txt/{h([frase, ref])}.png"
    if os.path.exists(path): return path
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    f_txt = ImageFont.truetype(FONTE, 62); f_txt.set_variation_by_axes([32, 700])
    f_ref = ImageFont.truetype(FONTE, 30); f_ref.set_variation_by_axes([32, 600])
    linhas = textwrap.wrap(frase, 34)
    lh = 78
    bloco_h = lh * len(linhas) + (60 if ref else 0)
    y0 = int(H / 2 - bloco_h / 2)
    def escrever(d, dx, dy, fill, stroke=0):
        for i, l in enumerate(linhas):
            d.text((W / 2 + dx, y0 + i * lh + dy), l, font=f_txt, fill=fill, anchor="ma",
                   stroke_width=stroke, stroke_fill=fill)
        if ref:
            d.text((W / 2 + dx, y0 + lh * len(linhas) + 22 + dy), ref.upper(), font=f_ref, fill=fill, anchor="ma",
                   stroke_width=stroke, stroke_fill=fill)
    # sombra preta: halo borrado largo + sombra deslocada mais firme, para contraste em qualquer fundo
    halo = Image.new("RGBA", (W, H), (0, 0, 0, 0)); escrever(ImageDraw.Draw(halo), 0, 0, (0, 0, 0, 255), stroke=6)
    img.alpha_composite(halo.filter(ImageFilter.GaussianBlur(18)))
    img.alpha_composite(halo.filter(ImageFilter.GaussianBlur(18)))
    drop = Image.new("RGBA", (W, H), (0, 0, 0, 0)); escrever(ImageDraw.Draw(drop), 3, 4, (0, 0, 0, 220))
    img.alpha_composite(drop.filter(ImageFilter.GaussianBlur(3)))
    escrever(ImageDraw.Draw(img), 0, 0, (255, 255, 255, 255))
    img.save(path)
    return path

# ---------- legenda sincronizada (ASS, karaokê palavra a palavra) ----------
# Hierarquia: referência do versículo como rótulo pequeno acima (caixa alta, espaçada, 70%);
# frase em Inter Bold 64px, no máximo 2 linhas; palavras ainda não ditas em branco 45%,
# preenchem para branco 100% no tempo exato da fala. Sombra em 3 camadas: halo difuso
# largo e fraco + sombra curta suave + texto nítido (sem contorno duro).
ASS_HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 2
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Main,Inter Legenda,64,&H00FFFFFF,&H66FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,-0.5,0,1,0,0,5,0,0,0,1
Style: Ref,Inter Legenda Ref,27,&H26FFFFFF,&H26FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,5,0,1,0,0,5,0,0,0,1
Style: Serif,Instrument Serif,150,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,-1,0,1,0,0,5,0,0,0,1
Style: Micro,Inter Legenda Ref,22,&H1AFFFFFF,&H1AFFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,6,0,1,0,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
CX, CY = 960, 560

def ass_t(s):
    s = max(0, s); cs = int(round(s * 100)); h, cs = divmod(cs, 360000); m, cs = divmod(cs, 6000); ss, cs = divmod(cs, 100)
    return f"{h}:{m:02d}:{ss:02d}.{cs:02d}"

FUNCIONAIS = set("a o as os e de do da dos das no na nos nas em à ao aos que se me te um uma por para com sem mas nem quando como desta deste nesta neste dessa desse essa esse esta este minha meu minhas meus tua teu tuas teus sua seu suas seus nossa nosso vossa vosso".split())
def norm_w(w): return w.lower().strip(",;:.!?")

def chunks_da_frase(pal):
    """Quebra a frase em trechos curtos (até 7 palavras / ~34 caracteres), preferindo pontuação."""
    out, cur = [], []
    for k, p in enumerate(pal):
        cur.append(p)
        txt = " ".join(x["w"] for x in cur)
        resto = len(pal) - k - 1
        pont = p["w"][-1] in ",;:.!?"
        if resto and ((pont and len(cur) >= 3 and resto >= 2) or len(cur) >= 7 or len(txt) >= 34):
            if resto == 1 and len(cur) < 7: continue  # evita sobrar 1 palavra sozinha
            prox = []
            while not pont and len(cur) > 2 and norm_w(cur[-1]["w"]) in FUNCIONAIS:
                prox.insert(0, cur.pop())  # não termina o trecho em "do", "que", "a"...
            out.append(cur); cur = prox
    if cur: out.append(cur)
    return out

def duas_linhas(ws):
    txt = " ".join(ws)
    if len(txt) <= 24: return [ws]
    best, bi = 1e9, 1
    for i in range(1, len(ws)):
        d = abs(len(" ".join(ws[:i])) - len(" ".join(ws[i:])))
        if d < best: best, bi = d, i
    return [ws[:bi], ws[bi:]]

AMARELO = "&H6BD1F2&"  # #F2D16B em BGR

def destaque_ass(txt):
    """'Ele *cuida* de você' -> palavras entre * em itálico amarelo; quebra em até 2 linhas equilibradas."""
    ws = txt.split()
    linhas = duas_linhas(ws) if len(txt) > 20 else [ws]
    def fmt(w):
        if w.startswith("*") and w.rstrip(",.;:!?").endswith("*"):
            core = w.strip("*,.;:!?"); tail = w[len(w.rstrip(",.;:!?")):]
            # a pontuação fica em itálico (branca): itálico -> romano antes do ponto abria um buraco ("fé .")
            return f"{{\\i1\\c{AMARELO}}}{core}{{\\c&HFFFFFF&}}{tail}{{\\i0}}"
        return w
    return "\\N".join(" ".join(fmt(w) for w in ln) for ln in linhas), "\\N".join(" ".join(w.replace("*", "") for w in ln) for ln in linhas)

def camada_versiculo(f, t0, ev, lim=1e9):
    """Gráfico editorial: grade fina que se desenha, quadradinhos, referência e rodapé em micro caixa alta,
    frase de destaque em serifa grande subindo e ganhando foco; fundo escurece de leve."""
    a_s = f["inicio"] - 0.35; b_s = max(min(f["fim"] + 0.7, lim), f["fim"])
    a, b = ass_t(a_s - t0), ass_t(b_s - t0); D = int((b_s - a_s) * 1000)
    Y1, Y2, X1, X2 = 232, 812, 250, 1670
    ev.append(f"Dialogue: 0,{a},{b},Micro,,0,0,0,,{{\\an7\\pos(0,0)\\p1\\bord0\\1c&H000000&\\1a&HFF&\\t(0,600,\\1a&HC4&)\\t({D-600},{D},\\1a&HFF&)}}m 0 0 l 1920 0 l 1920 1080 l 0 1080{{\\p0}}")
    for k, y in enumerate((Y1, Y2)):
        ev.append(f"Dialogue: 1,{a},{b},Micro,,0,0,0,,{{\\an7\\pos(0,{y})\\p1\\bord0\\1c&HFFFFFF&\\1a&H8C&\\fscx0\\t({k*150},{900+k*150},0.6,\\fscx100)\\fad(0,400)}}m 0 0 l 1920 0 l 1920 2 l 0 2{{\\p0}}")
    for k, x in enumerate((X1, X2)):
        ev.append(f"Dialogue: 1,{a},{b},Micro,,0,0,0,,{{\\an7\\pos({x},0)\\p1\\bord0\\1c&HFFFFFF&\\1a&H8C&\\fscy0\\t({200+k*150},{1100+k*150},0.6,\\fscy100)\\fad(0,400)}}m 0 0 l 2 0 l 2 1080 l 0 1080{{\\p0}}")
    for k, (x, y) in enumerate(((X1, Y1), (X2, Y1), (X1, Y2), (X2, Y2))):
        ev.append(f"Dialogue: 2,{a},{b},Micro,,0,0,0,,{{\\an5\\pos({x+1},{y+1})\\p1\\1a&HFF&\\3c&HFFFFFF&\\3a&HFF&\\bord1.5\\shad0\\t({700+k*90},{1000+k*90},\\3a&H30&)\\fad(0,400)}}m 0 0 l 16 0 l 16 16 l 0 16{{\\p0}}")
    ref = (f.get("referencia") or "").upper()
    rod = (f.get("rodape") or "").upper()
    for txt, an, x in ((ref, 1, X1 + 14), (rod, 3, X2 - 14)):
        if not txt: continue
        ev.append(f"Dialogue: 2,{a},{b},Micro,,0,0,0,,{{\\an{an}\\move({x},{Y1-4},{x},{Y1-14},300,1000)\\fad(700,400)\\shad0\\blur0.4}}{txt}")
    rotulo = (f.get("titulo_bloco") or "").upper()
    if rotulo:
        ev.append(f"Dialogue: 2,{a},{b},Micro,,0,0,0,,{{\\an7\\pos({X1+14},{Y2+16})\\fad(900,400)\\shad0}}{rotulo}")
    selo = "PALAVRA DE DEUS" if f.get("referencia") else "ORAÇÃO"
    ev.append(f"Dialogue: 2,{a},{b},Micro,,0,0,0,,{{\\an9\\pos({X2-14},{Y2+16})\\fad(900,400)\\shad0}}{selo}")
    cor, limpo = destaque_ass(f["destaque"])
    mv = f"\\an5\\move(960,{560},960,{500},0,1100)"
    ev.append(f"Dialogue: 3,{a},{b},Serif,,0,0,0,,{{{mv}\\fad(600,450)\\1c&H000000&\\1a&H50&\\blur22\\bord0}}{limpo}")
    ev.append(f"Dialogue: 4,{a},{b},Serif,,0,0,0,,{{{mv}\\fad(600,450)\\blur8\\t(0,900,\\blur0.6)\\fsp6\\t(0,1400,0.5,\\fsp-1)}}{cor}")

def gerar_ass(frases, t0, t1, path):
    ev = []
    ordem = list(dict.fromkeys(x["bloco"] for x in frases))
    for i, f in enumerate(frases):
        if f["fim"] < t0 or f["inicio"] > t1: continue
        verso = bool(f.get("destaque"))
        # nada desta frase fica na tela quando a próxima aparece (sem legenda por cima de legenda)
        nx = frases[i + 1] if i + 1 < len(frases) else None
        lim = (nx["inicio"] - (0.35 if nx.get("destaque") else 0.12)) if nx else 1e9
        if verso: camada_versiculo(f, t0, ev, lim)
        elif (i == 0 or frases[i - 1]["bloco"] != f["bloco"]) and f.get("titulo_bloco"):
            # abertura de capítulo: número + título em micro caixa alta, com fio que se desenha
            n = ordem.index(f["bloco"]) + 1
            a, b = ass_t(f["inicio"] - 0.2 - t0), ass_t(f["inicio"] + 5.5 - t0)
            ev.append(f"Dialogue: 2,{a},{b},Micro,,0,0,0,,{{\\an8\\move(960,118,960,106,0,900)\\fad(700,700)\\shad0\\1a&HFF&\\3c&H000000&\\3a&H90&\\bord5\\blur10}}{n:02d}  ·  {f['titulo_bloco'].upper()}")
            ev.append(f"Dialogue: 3,{a},{b},Micro,,0,0,0,,{{\\an8\\move(960,118,960,106,0,900)\\fad(700,700)\\shad0}}{n:02d}  ·  {f['titulo_bloco'].upper()}")
            ev.append(f"Dialogue: 3,{a},{b},Micro,,0,0,0,,{{\\an8\\pos(960,92)\\p1\\bord0\\1c&HFFFFFF&\\1a&H60&\\fscx0\\t(200,1200,0.5,\\fscx100)\\fad(0,700)}}m 0 0 l 90 0 l 90 2 l 0 2{{\\p0}}")
        cy, fs = (930, "\\fs44") if verso else (CY, "")
        if f.get("so_destaque"): continue  # encerramento: só o título editorial, sem legenda embaixo
        grupos = chunks_da_frase(f["palavras"])
        for gi, g in enumerate(grupos):
            ini = (f["inicio"] - 0.12) if gi == 0 else g[0]["ini"] - 0.04
            fim = grupos[gi + 1][0]["ini"] - 0.04 if gi + 1 < len(grupos) else max(min(f["fim"] + 0.45, lim), ini + 0.3)
            fad = f"\\fad({180 if gi == 0 else 0},{220 if gi + 1 == len(grupos) else 0})"
            linhas = duas_linhas([p["w"] for p in g])
            # karaokê: {\kf} com duração até o início da palavra seguinte
            kar, cursor, idx = [], ini, 0
            for li, ln in enumerate(linhas):
                parts = []
                for w in ln:
                    p = g[idx]; nxt = g[idx + 1]["ini"] if idx + 1 < len(g) else p["fim"]
                    lead = max(0, p["ini"] - cursor); dur = max(0.05, nxt - p["ini"])
                    parts.append((f"{{\\k{int(round(lead*100))}}}" if lead >= 0.01 else "") + f"{{\\kf{int(round(dur*100))}}}{w}")
                    cursor = p["ini"] + dur; idx += 1
                kar.append(" ".join(parts))
            limpo = "\\N".join(" ".join(ln) for ln in linhas)
            a, b = ass_t(ini - t0), ass_t(fim - t0)
            pos = f"\\an5\\pos({CX},{cy}){fs}"
            L0 = 5 if verso else 0
            ev.append(f"Dialogue: {L0},{a},{b},Main,,0,0,0,,{{{pos}{fad}\\1a&HFF&\\3c&H000000&\\3a&H80&\\bord8\\blur18}}{limpo}")
            ev.append(f"Dialogue: {L0+1},{a},{b},Main,,0,0,0,,{{\\an5\\pos({CX + 2},{cy + 3}){fs}{fad}\\1c&H000000&\\1a&H70&\\blur3}}{limpo}")
            ev.append(f"Dialogue: {L0+2},{a},{b},Main,,0,0,0,,{{{pos}{fad}}}" + "\\N".join(kar))
        if f["mostrar_texto"] and f["referencia"] and not verso:
            a, b = ass_t(f["inicio"] - 0.12 - t0), ass_t(max(min(f["fim"] + 0.45, lim), f["inicio"] + 0.3) - t0)
            ref = f["referencia"].upper()
            ev.append(f"Dialogue: 0,{a},{b},Ref,,0,0,0,,{{\\an5\\pos({CX},{CY - 118})\\fad(250,250)\\1a&HFF&\\3a&H70&\\bord6\\blur12}}{ref}")
            ev.append(f"Dialogue: 1,{a},{b},Ref,,0,0,0,,{{\\an5\\pos({CX},{CY - 118})\\fad(250,250)}}{ref}")
    open(path, "w", encoding="utf-8").write(ASS_HEAD + "\n".join(ev) + "\n")
    return path

# ---------- 1. segmentos ----------
def render_segmento(job):
    c, L, fade_in, fade_out, textos, path = job
    if os.path.exists(path): return path
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-ss", "0.3", "-stream_loop", "-1",
           "-i", c["clip"]["arquivo_local"]]
    # câmera lenta + Ken Burns 1,00 -> 1,06 numa única escala por frame (cobre 16:9 e já aplica o zoom)
    z = f"(1+0.06*t/{L:.3f})"
    fc = [f"[0:v]setpts=1.25*PTS,fps={FPS},trim=duration={L:.3f},setpts=PTS-STARTPTS,"
          f"scale=w='trunc({W}*{z}/2)*2':h='trunc({H}*{z}/2)*2':force_original_aspect_ratio=increase:"
          f"eval=frame:flags=bicubic,crop={W}:{H},setsar=1"]
    if fade_in: fc[0] += ",fade=t=in:st=0:d=1.2"
    if fade_out: fc[0] += f",fade=t=out:st={max(0, L - 1.6):.3f}:d=1.5"
    fc[0] += "[v0]"
    last = "v0"
    for k, (png, a, b, fin, fout) in enumerate(textos, 1):
        cmd += ["-loop", "1", "-framerate", str(FPS), "-t", f"{L:.3f}", "-i", png]
        chain = f"[{k}:v]format=rgba"
        if fin: chain += f",fade=t=in:st={a:.3f}:d=0.3:alpha=1"
        if fout: chain += f",fade=t=out:st={b - 0.3:.3f}:d=0.3:alpha=1"
        fc.append(chain + f"[t{k}]")
        fc.append(f"[{last}][t{k}]overlay=0:0:enable='between(t,{a:.3f},{b:.3f})'[v{k}]")
        last = f"v{k}"
    cmd += ["-filter_complex", ";".join(fc), "-map", f"[{last}]", "-t", f"{L:.3f}", "-an",
            # intermediário: ultrafast é ~2x mais rápido; a qualidade final vem da codificação do bloco
            "-c:v", "libx264", "-preset", "ultrafast", "-crf", "18", "-tune", "fastdecode", "-pix_fmt", "yuv420p", "-r", str(FPS),
            path + ".tmp.mp4"]
    run(cmd); os.replace(path + ".tmp.mp4", path)
    return path

# ---------- 2. blocos ----------
def render_bloco(segs, slots, path, ass=None):
    if os.path.exists(path): return path
    dur = sum(slots)
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"]
    for s in segs: cmd += ["-i", s]
    fc, last, off = [], "0:v", 0.0
    for k in range(1, len(segs)):
        off += slots[k - 1]
        fc.append(f"[{last}][{k}:v]xfade=transition=fade:duration={XF}:offset={off - 0 :.3f}[x{k}]")
        last = f"x{k}"
    sub = f",subtitles={ass}:fontsdir=fonts" if ass else ""  # legenda depois do look: nítida, sem grão
    fc.append(f"[{last}]{LOOK}{sub}[out]")
    cmd += ["-filter_complex", ";".join(fc), "-map", "[out]", "-t", f"{dur:.3f}", "-an",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-r", str(FPS),
            "-g", "60", path + ".tmp.mp4"]
    run(cmd); os.replace(path + ".tmp.mp4", path)
    return path

# ---------- 4. trilha ----------
def gerar_musica(dur, path, sr=44100):
    if os.path.exists(path) and sf.info(path).duration >= dur - 0.5: return path
    print("sintetizando pad ambiente...", flush=True)
    rng = np.random.default_rng(7)
    acordes = [[50, 57, 62, 66, 69], [47, 54, 62, 66, 69], [43, 50, 59, 62, 66], [45, 52, 57, 62, 64],
               [50, 57, 62, 66, 69, 76], [43, 50, 55, 59, 66], [40, 47, 55, 59, 62], [45, 52, 57, 61, 64]]
    N = int(dur * sr) + sr
    out = np.zeros((N, 2), np.float32)
    passo, ataque = 12.0, 5.0
    win = passo + ataque
    n_ac = int(math.ceil(dur / passo)) + 1
    t = np.arange(int(win * sr)) / sr
    env = np.ones_like(t)
    a = t < ataque; env[a] = 0.5 - 0.5 * np.cos(np.pi * t[a] / ataque)
    r = t > win - ataque; env[r] = 0.5 + 0.5 * np.cos(np.pi * (t[r] - (win - ataque)) / ataque)
    hz = lambda m: 440.0 * 2 ** ((m - 69) / 12)
    for i in range(n_ac):
        notas = acordes[i % len(acordes)]
        s0 = int(i * passo * sr)
        if s0 >= N: break
        buf = np.zeros((len(t), 2), np.float32)
        for m in notas:
            f = hz(m); amp = 0.16 if m < 48 else 0.11
            trem = 1 + 0.12 * np.sin(2 * np.pi * (0.07 + 0.03 * rng.random()) * t + rng.random() * 6.28)
            for ch, det in ((0, -0.15), (1, 0.15)):
                v = np.zeros_like(t)
                for hh, ah in ((1, 1.0), (2, 0.28), (3, 0.09), (4, 0.03)):
                    v += ah * np.sin(2 * np.pi * (f + det) * hh * t + rng.random() * 6.28)
                buf[:, ch] += (amp * v * trem).astype(np.float32)
        # notas de "piano" esparsas (seno com decaimento) sobre o acorde
        for k in range(2):
            st = rng.uniform(1.5, passo)
            m = int(rng.choice(notas[-3:])) + 12
            tt = t[int(st * sr):] - st
            nota = (np.sin(2 * np.pi * hz(m) * tt) + 0.2 * np.sin(4 * np.pi * hz(m) * tt)) * np.exp(-tt / 2.8)
            nota *= np.minimum(1, tt / 0.02) * 0.07
            pan = rng.uniform(0.3, 0.7)
            buf[int(st * sr):, 0] += (nota * (1 - pan)).astype(np.float32)
            buf[int(st * sr):, 1] += (nota * pan).astype(np.float32)
        buf *= env[:, None]
        e = min(N, s0 + len(t)); out[s0:e] += buf[: e - s0]
    out = out[: int(dur * sr)]
    fade = int(4 * sr); out[:fade] *= np.linspace(0, 1, fade)[:, None]; out[-fade * 2:] *= np.linspace(1, 0, fade * 2)[:, None]
    out /= np.abs(out).max() / 0.89
    tmp = path + ".dry.wav"; sf.write(tmp, out, sr, subtype="PCM_16")
    # reverberação simples
    run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", tmp, "-af",
         "aecho=0.8:0.75:90|180|330|520:0.35|0.25|0.16|0.10,lowpass=f=5200,alimiter=limit=0.9", path])
    os.remove(tmp)
    return path

def gerar_chuva(path, dur=150.0, sr=44100):
    """Chuva leve sintetizada: chiado filtrado + gotículas aleatórias + leve ronco grave.
    Gera 150 s e faz o fim emendar no começo (crossfade), para tocar em loop sem costura."""
    if os.path.exists(path): return path
    print("sintetizando chuva...", flush=True)
    rng = np.random.default_rng(11)
    n, xf = int(dur * sr), int(6 * sr)
    freqs = np.fft.rfftfreq(n + xf, 1 / sr)
    def ruido_filtrado(shape_fn):
        out = []
        for _ in range(2):
            X = np.fft.rfft(rng.standard_normal(n + xf)) * shape_fn(freqs)
            out.append(np.fft.irfft(X, n + xf))
        return np.stack(out, 1)
    # chiado: banda 600 Hz-7 kHz, suave
    chiado = ruido_filtrado(lambda f: (f / 600) ** 2 / (1 + (f / 600) ** 2) / (1 + (f / 7000) ** 2) / np.sqrt(np.maximum(f, 20) / 1000))
    t = np.arange(n + xf) / sr
    chiado *= (1 + 0.12 * np.sin(2 * np.pi * 0.05 * t) + 0.06 * np.sin(2 * np.pi * 0.13 * t + 1))[:, None]
    ronco = ruido_filtrado(lambda f: 1 / (1 + (f / 180) ** 4) / np.maximum(f, 20) * 60)
    # gotículas: impulsos de Poisson (~60/s) com decaimento curto e brilho variável
    gotas = np.zeros((n + xf, 2))
    k = rng.poisson(60 * (dur + 6))
    pos = rng.integers(0, n + xf - 2000, k)
    amp = rng.lognormal(-2.2, 0.8, k)
    pan = rng.uniform(0.15, 0.85, k)
    gotas[pos, 0] += amp * (1 - pan); gotas[pos, 1] += amp * pan
    ker_t = np.arange(int(0.012 * sr)) / sr
    ker = rng.standard_normal(len(ker_t)) * np.exp(-ker_t / 0.0025)
    G = np.fft.rfft(np.r_[ker, np.zeros(n + xf - len(ker))])
    hp = (freqs / 2500) ** 2 / (1 + (freqs / 2500) ** 2) / (1 + (freqs / 9000) ** 2)
    for ch in range(2):
        gotas[:, ch] = np.fft.irfft(np.fft.rfft(gotas[:, ch]) * G * hp, n + xf)
    x = chiado / np.abs(chiado).std() * 0.10 + ronco / np.abs(ronco).std() * 0.035 + gotas / gotas.std() * 0.035
    # emenda sem costura: o fim (xf) faz crossfade com o começo
    w = np.linspace(0, 1, xf)[:, None]
    x[:xf] = x[:xf] * w + x[n:n + xf] * (1 - w)
    x = x[:n]
    x /= np.abs(x).max() / 0.9
    sf.write(path, x.astype(np.float32), sr, subtype="PCM_16")
    return path

FINAL_SUAVE = 180
MUSICA_DB = -22  # trilha sintetizada; -90 desliga (ex.: narração que já tem música)
CHUVA_DB = -90   # chuva sintetizada: desligada (o usuário ouviu como chiado, nov/2026); o nível antigo era -18
# voz: "quente_sala" = menos agudo, mais corpo, de-esser e um leve ambiente de sala (opção C, escolhida pelo usuário
# em nov/2026); "crua" deixa como veio da Suno
VOZ = "quente_sala"
VOZ_QUENTE = "highshelf=f=6500:g=-3,equalizer=f=220:t=q:w=0.9:g=1.5,lowpass=f=13000,deesser=i=0.35"

def gerar_sala(path, sr=48000):
    """Resposta de sala curta e quente (1,1 s, pré-atraso de 18 ms), estéreo, com energia normalizada."""
    if os.path.exists(path): return path
    rng = np.random.default_rng(3); n = int(1.1 * sr); t = np.arange(n) / sr
    ir = rng.standard_normal((n, 2)) * np.exp(-t / 0.22)[:, None]
    X = np.fft.rfft(ir, axis=0); f = np.fft.rfftfreq(n, 1 / sr); X *= (1 / (1 + (f / 4500) ** 2))[:, None]
    ir = np.r_[np.zeros((int(0.018 * sr), 2)), np.fft.irfft(X, n, axis=0)]
    ir /= np.sqrt((ir ** 2).sum(0)).max()
    sf.write(path, ir.astype(np.float32), sr)
    return path

def mixar_audio(limite, total_video, path):
    """voz + trilha com ducking; nos últimos 3 min a trilha sobe e a voz fica baixinha; -14 LUFS."""
    musica = gerar_musica(math.ceil(total_video) + 2, f"{WORK}/musica.wav")
    T = total_video
    rampa = f"clip((t-{T - FINAL_SUAVE:.2f})/12,0,1)" if FINAL_SUAVE > 0 else "0"
    entradas = ["-i", "audio/narracao.wav", "-i", musica]
    if VOZ == "quente_sala":
        entradas += ["-i", gerar_sala(f"{WORK}/sala.wav")]; k = len(entradas) // 2 - 1
        fx = (f"{VOZ_QUENTE},asplit[vd][vw];[vw][{k}:a]afir=gtype=-1[vr];[vr]volume=-25dB[vrw];"
              f"[vd][vrw]amix=inputs=2:normalize=0,")
    else:
        fx = ""
    fc = (f"[0:a]aresample=48000,aformat=channel_layouts=stereo,{fx}apad,atrim=0:{limite:.3f},"
          f"volume='1-0.6*{rampa}':eval=frame,asplit=2[voz][sc];"
          f"[1:a]aresample=48000,atrim=0:{limite:.3f}," + (f"volume=-20dB,volume='{rampa}':eval=frame[mus];" if MUSICA_DB <= -80 else f"volume={MUSICA_DB}dB,volume='1+1.5*{rampa}':eval=frame[mus];") +
          f"[mus][sc]sidechaincompress=threshold=0.015:ratio=5:attack=120:release=1200:makeup=1[duck];")
    if CHUVA_DB > -80:
        fc += (f"[{len(entradas) // 2}:a]aresample=48000,atrim=0:{limite:.3f},volume={CHUVA_DB}dB,afade=t=in:d=4[chuva];"
               f"[voz][duck][chuva]amix=inputs=3:normalize=0:duration=first[mix]")
        entradas += ["-stream_loop", "-1", "-i", gerar_chuva(f"{WORK}/chuva.wav")]
    else:
        fc += "[voz][duck]amix=inputs=2:normalize=0:duration=first[mix]"
    mix = f"{WORK}/mix_{int(limite)}.wav"
    run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", *entradas,
         "-filter_complex", fc, "-map", "[mix]", "-c:a", "pcm_f32le", mix])
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", mix, "-af",
                        "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                       capture_output=True, text=True)
    js = json.loads(r.stderr[r.stderr.rindex("{"):r.stderr.rindex("}") + 1])
    ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:"
          f"measured_LRA={js['input_lra']}:measured_thresh={js['input_thresh']}:"
          f"offset={js['target_offset']}:linear=true")
    run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", mix, "-af", ln + ",aresample=48000",
         "-c:a", "pcm_s16le", path])
    os.remove(mix)
    return path

# ---------- plano ----------
def planejar(limite):
    tl = json.load(open("timeline.json")); frases = tl["frases"]; total = tl["duracao_total"]
    cenas = [c for c in json.load(open("cenas.json")) if c["inicio"] < limite - 0.5]
    cenas[-1] = {**cenas[-1], "fim": min(cenas[-1]["fim"], limite)}
    blocos = []
    for i, c in enumerate(cenas):
        if not blocos or blocos[-1]["id"] != c["bloco"]: blocos.append({"id": c["bloco"], "cenas": []})
        blocos[-1]["cenas"].append(i)
    jobs, plano = [], []
    for b in blocos:
        segs, slots = [], []
        for n, i in enumerate(b["cenas"]):
            c = cenas[i]; slot = c["fim"] - c["inicio"]
            ultimo = n == len(b["cenas"]) - 1
            L = slot + (0 if ultimo else XF)
            textos = []  # o texto agora é a legenda ASS sincronizada, queimada por bloco
            key = h([c["clip"]["id"], round(L, 3), n == 0, ultimo, [t[1:] + (os.path.basename(t[0]),) for t in textos]])
            path = f"{WORK}/seg/{i:04d}_{key}.mp4"
            jobs.append((c, L, n == 0, ultimo, textos, path))
            segs.append(path); slots.append(slot)
        t0 = cenas[b["cenas"][0]]["inicio"]
        plano.append((b["id"], segs, slots, t0))
    return plano, jobs, total, len(cenas)

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--previa", type=float); ap.add_argument("--jobs", type=int, default=4); ap.add_argument("--saida", default="out/oracao_da_noite_salmos.mp4"); ap.add_argument("--final-suave", type=float, default=180); ap.add_argument("--musica-db", type=float, default=-22); ap.add_argument("--chuva-db", type=float, default=-90)
    a = ap.parse_args(); global FINAL_SUAVE, MUSICA_DB, CHUVA_DB; FINAL_SUAVE = a.final_suave; MUSICA_DB = a.musica_db; CHUVA_DB = a.chuva_db
    tl_total = json.load(open("timeline.json"))["duracao_total"]
    limite = a.previa or tl_total
    plano, jobs, total, ncenas = planejar(limite)
    print(f"{ncenas} cenas em {len(plano)} blocos, {limite/60:.1f} min", flush=True)
    import threading, time as _time
    t_ini = _time.time()
    # o áudio (trilha + chuva + mix + loudnorm) roda em paralelo ao vídeo
    audio_path = f"{WORK}/audio_{int(limite)}.wav"
    erro_audio = []
    def fazer_audio():
        try: mixar_audio(limite, tl_total if not a.previa else limite + 180 + 60, audio_path)
        except Exception as e: erro_audio.append(e)
    th = threading.Thread(target=fazer_audio); th.start()
    por_seg = {j[5]: j for j in jobs}
    blocos = []
    frases = json.load(open("timeline.json"))["frases"]
    os.makedirs(f"{WORK}/ass", exist_ok=True)
    feitos = [0]
    for bid, segs, slots, t0 in plano:
        ass = gerar_ass(frases, t0, t0 + sum(slots), f"{WORK}/ass/{bid}_{int(limite)}.ass")
        p = f"{WORK}/blocos/{bid}_{h([segs, slots, open(ass).read()])}.mp4"
        if not os.path.exists(p):
            # bloco a bloco: segmentos em paralelo -> bloco -> apaga segmentos (economiza disco e permite retomar)
            with ThreadPoolExecutor(a.jobs) as ex: list(ex.map(lambda s: render_segmento(por_seg[s]), segs))
            render_bloco(segs, slots, p, ass)
            if not a.previa:
                for s in segs:
                    if os.path.exists(s): os.remove(s)
        blocos.append(p); feitos[0] += len(segs)
        print(f"  bloco {bid} ok ({sum(slots)/60:.2f} min) | {feitos[0]}/{len(jobs)} cenas | {(_time.time()-t_ini)/60:.1f} min decorridos", flush=True)
    th.join()
    if erro_audio: raise erro_audio[0]
    lista = f"{WORK}/concat_{int(limite)}.txt"
    open(lista, "w").write("".join(f"file '{os.path.abspath(p)}'\n" for p in blocos))
    video = f"{WORK}/video_{int(limite)}.mp4"
    run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", video])
    audio = audio_path
    saida = "out/previa_2min.mp4" if a.previa else a.saida
    run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", video, "-i", audio, "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{limite:.3f}",
         "-movflags", "+faststart", saida])
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", saida],
                             capture_output=True, text=True).stdout)
    print(f"OK {saida}  {int(d//60)}:{d%60:05.2f}")

if __name__ == "__main__":
    main()
