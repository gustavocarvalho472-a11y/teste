"""Renderizador documental: Ken Burns em pinturas/gravuras + b-roll, cards de versículo, legendas discretas.
Uso:
  python3 render.py timeline            → imprime/salva timeline.json (tempos de cada beat e cena)
  python3 render.py frames out.jpg t1 t2 ...   → grade de quadros para conferência
  python3 render.py video out.mp4 [--short t0:t1] [--workers 4]

Novidades deste vídeo:
  linha de som   onda dourada no rodapé; a amplitude é o campo `h` do roteiro (1 = Salomão ouve, 0 = linha reta).
                 O card ("wave",) leva a mesma onda para o centro da tela.
  cor por ato    MOOD: ouro (I a III), brasa (IV a VI), cinza (VII e VIII), noite (IX), aurora (X). Transição de 2 s.
  ("pair", …)    dois versículos lado a lado, a palavra em comum em dourado; o segundo entra na metade da fala.
  ("hill", n)    corte do terreno: templo, vale do Cedrom e o monte (1 = altares de Salomão, 2 = noite do Getsêmani).
"""
import json, math, os, re, subprocess, sys, hashlib
import numpy as np
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import script
import assets

WORK = os.environ.get("G6", "/root/xm")
NARR = os.path.join(WORK, "narr")
FPS = 30
W, H = 1920, 1080
XF = 0.45            # crossfade
LONG_XF = {("ai_young_face", "ai_old_face2"): 1.9, ("ai_hill_dusk", "ai_hill_night2"): 2.1}      # transformações
FONT = "/root/fonts"
CREAM = (240, 230, 208)
GOLD = (214, 168, 74)
SHORT = None         # (t0, t1) quando renderiza o Short 9:16


def font(name, size, var=None):
    f = ImageFont.truetype(os.path.join(FONT, name), size)
    if var:
        try:
            f.set_variation_by_name(var)
        except Exception:
            pass
    return f


# ── timeline ──────────────────────────────────────────────────────────────────────────────────────
FILM_MAX = 2.8


def timeline():
    timing = json.load(open(os.path.join(NARR, "timing.json")))
    t = 0.7
    beats, shots = [], []
    for i, bt in enumerate(script.B):
        card = bt["card"]
        if card and card[0] == "chapter" and i > 0:
            t += 1.1
        d = timing[str(i)]["dur"]
        end = t + d + bt["p"]
        beats.append(dict(i=i, start=round(t, 3), adur=d, end=round(end, 3), card=card, fx=bt["fx"],
                          text=bt["t"], ch=bt["ch"], h=bt.get("h")))
        keys = bt["v"]
        n = len(keys)
        span = end - t
        # takes de filme ficam no máximo FILM_MAX s; a sobra vai para as imagens do mesmo beat
        durs = [span / n] * n
        film = [bool(assets.get(k).get("film")) for k in keys]
        if any(film) and not all(film) and span / n > FILM_MAX:
            rest = span - FILM_MAX * sum(film)
            durs = [FILM_MAX if f else rest / (n - sum(film)) for f in film]
        t0 = t
        for j, k in enumerate(keys):
            hard = j == 0 and bt["fx"] in ("hit", "drop")
            shots.append(dict(key=k, t0=round(t0, 3), t1=round(t0 + durs[j], 3), beat=i,
                              hard=hard, n=len(shots)))
            t0 += durs[j]
        t = end
    total = round(t + 1.8, 3)
    # cenas: se a mesma chave se repete em seguida, une (continuidade de movimento)
    merged = []
    for s in shots:
        if merged and merged[-1]["key"] == s["key"] and not s["hard"] and not assets.get(s["key"]).get("film"):
            merged[-1]["t1"] = s["t1"]
        else:
            merged.append(dict(s))
    for k, s in enumerate(merged):
        s["n"] = k
    merged[-1]["t1"] = total
    return dict(beats=beats, shots=merged, total=total)


def check_film(tl, limit=3.05):
    bad = []
    for s in tl["shots"]:
        a = assets.get(s["key"])
        if a.get("film") and s["t1"] - s["t0"] > limit:
            bad.append((s["beat"], s["key"], round(s["t1"] - s["t0"], 2)))
    return bad


# ── imagens ───────────────────────────────────────────────────────────────────────────────────────
def _curve_lut():
    x = np.arange(256) / 255.0
    s = x + 0.10 * np.sin((x - 0.5) * 2 * np.pi) * -0.5 * 0 + 0.0
    s = np.clip((x - 0.5) * 1.08 + 0.5, 0, 1)                      # leve contraste
    b = np.clip(s * 0.93 + 0.055 * (1 - s) ** 2, 0, 1)            # sombras puxadas p/ azul-petróleo
    g = np.clip(s * 0.95 + 0.035 * (1 - s) ** 2, 0, 1)
    r = np.clip(s * 0.97 + 0.03 * s ** 3, 0, 1)                   # altas mais quentes
    return [(c * 255).astype(np.uint8) for c in (b, g, r)]


LUT_B, LUT_G, LUT_R = _curve_lut()
LUT3 = np.dstack([LUT_B, LUT_G, LUT_R]).reshape(1, 256, 3)


def grade_bgr(a, desat=0.18):
    g = cv2.cvtColor(a, cv2.COLOR_BGR2GRAY)
    g3 = cv2.cvtColor(g, cv2.COLOR_GRAY2BGR)
    a = cv2.addWeighted(a, 1 - desat, g3, desat, 0)
    return cv2.LUT(a, LUT3)


def duotone(gray, dark=(18, 24, 34), light=(236, 228, 206)):
    """cinza → azul-marinho escuro ... creme (look das thumbs do canal). gray uint8 HxW → BGR"""
    x = gray.astype(np.float32) / 255.0
    x = np.clip((x - 0.04) / 0.92, 0, 1) ** 1.12
    d = np.array(dark[::-1], np.float32)
    l = np.array(light[::-1], np.float32)
    out = d[None, None, :] * (1 - x[..., None]) + l[None, None, :] * x[..., None]
    return out.astype(np.uint8)


_PREP = {}


def prep_image(key, zmax=1.24):
    if key in _PREP:
        return _PREP[key]
    a = assets.get(key)
    im = Image.open(os.path.join(WORK, a["f"])).convert("RGB")
    if a.get("crop"):                                   # recorte fracionário (x0,y0,x1,y1)
        x0, y0, x1, y1 = a["crop"]
        iw, ih = im.size
        im = im.crop((int(x0 * iw), int(y0 * ih), int(x1 * iw), int(y1 * ih)))
    if a.get("keyw"):                                   # fundo branco de museu → escuro
        arr0 = np.asarray(im).copy()
        g = cv2.cvtColor(arr0, cv2.COLOR_RGB2GRAY)
        mask = np.zeros((g.shape[0] + 2, g.shape[1] + 2), np.uint8)
        flood = (g > 215).astype(np.uint8) * 255
        for sx, sy in [(0, 0), (g.shape[1] - 1, 0), (0, g.shape[0] - 1), (g.shape[1] - 1, g.shape[0] - 1)]:
            if flood[sy, sx]:
                cv2.floodFill(flood, mask, (sx, sy), 128)
        bg = cv2.GaussianBlur((flood == 128).astype(np.float32), (0, 0), 3)[..., None]
        arr0 = (arr0 * (1 - bg) + np.array([22, 26, 34], np.float32) * bg).astype(np.uint8)
        im = Image.fromarray(arr0)
    iw, ih = im.size
    fw, fh = (W, H) if SHORT is None else (1080, 1920)
    hsv0 = cv2.cvtColor(cv2.cvtColor(np.asarray(im.resize((256, 256))), cv2.COLOR_RGB2BGR), cv2.COLOR_BGR2HSV)
    is_duo = a.get("duo") or (a.get("duo") is None and hsv0[..., 1].mean() < 28)
    if a.get("fr"):
        # quadro emoldurado: fundo = a própria imagem ampliada, desfocada e escura; frente = imagem inteira nítida
        cw, ch = round(fw * zmax), round(fh * zmax)
        sb = max(cw / iw, ch / ih)
        bgim = im.resize((max(2, round(iw * sb)), max(2, round(ih * sb))), Image.BILINEAR)
        bx, by = (bgim.size[0] - cw) // 2, (bgim.size[1] - ch) // 2
        bgim = bgim.crop((bx, by, bx + cw, by + ch)).filter(ImageFilter.GaussianBlur(38 * zmax))
        bga = cv2.cvtColor(np.asarray(bgim), cv2.COLOR_RGB2BGR).astype(np.float32) * 0.32
        sf = min(ch * 0.74 / ih, cw * 0.80 / iw)
        if fh > fw:
            sf = min(ch * 0.55 / ih, cw * 0.84 / iw)
        fgim = im.resize((max(2, round(iw * sf)), max(2, round(ih * sf))), Image.LANCZOS)
        fga = cv2.cvtColor(np.asarray(fgim), cv2.COLOR_RGB2BGR)
        fh_, fw_ = fga.shape[:2]
        x0, y0 = (cw - fw_) // 2, round((ch - fh_) * (0.34 if fh <= fw else 0.5))   # sobe o quadro: a legenda fica livre embaixo
        sh = np.zeros((ch, cw), np.float32)
        sh[y0 + 14:y0 + fh_ + 14, x0 + 8:x0 + fw_ + 8] = 1
        sh = cv2.GaussianBlur(sh, (0, 0), 22)[..., None]
        bga = bga * (1 - 0.75 * sh)
        bga[y0 - 3:y0 + fh_ + 3, x0 - 3:x0 + fw_ + 3] = np.array(CREAM[::-1], np.float32) * 0.55
        bga[y0:y0 + fh_, x0:x0 + fw_] = fga
        arr = np.clip(bga, 0, 255).astype(np.uint8)
    else:
        s0 = max(fw / iw, fh / ih)
        s = s0 * zmax
        im = im.resize((max(2, round(iw * s)), max(2, round(ih * s))), Image.LANCZOS)
        arr = cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR)
    if a.get("gain"):
        arr = cv2.convertScaleAbs(arr, alpha=a["gain"], beta=4)
    if is_duo:
        arr = duotone(cv2.cvtColor(arr, cv2.COLOR_BGR2GRAY))
    else:
        arr = grade_bgr(arr, a.get("desat", 0.18))
    if a.get("blur", 0.7):
        arr = cv2.GaussianBlur(arr, (0, 0), a.get("blur", 0.7))   # evita cintilação de traços finos
    if len(_PREP) > 8:
        _PREP.pop(next(iter(_PREP)))
    _PREP[key] = (arr, zmax)
    return _PREP[key]


def motion_of(shot, a):
    m = a.get("m")
    if not m:
        opts = ["in", "out", "lr", "rl", "in", "up"]
        m = opts[int(hashlib.md5((shot["key"] + str(shot["n"])).encode()).hexdigest(), 16) % len(opts)]
    return m


def view(arr, ps, z, cx, cy, fw, fh):
    Ph, Pw = arr.shape[:2]
    vw, vh = fw * ps / z, fh * ps / z
    x0 = min(max(cx * Pw - vw / 2, 0), max(0, Pw - vw))
    y0 = min(max(cy * Ph - vh / 2, 0), max(0, Ph - vh))
    k = z / ps
    M = np.float32([[k, 0, -x0 * k], [0, k, -y0 * k]])
    return cv2.warpAffine(arr, M, (fw, fh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)


def ease(u):
    return u * u * (3 - 2 * u) * 0.35 + u * 0.65


def render_image_shot(shot, t, fw, fh):
    a = assets.get(shot["key"])
    arr, ps = prep_image(shot["key"])
    D = max(0.5, shot["t1"] - shot["t0"] + XF)
    u = ease(min(1.0, max(0.0, (t - shot["t0"]) / D)))
    fx, fy = a.get("fx", 0.5), a.get("fy", 0.5 if a.get("fr") else 0.45)
    m = a.get("m") or ("in" if a.get("fr") else motion_of(shot, a))
    zr = a.get("zr", (1.0, 1.09) if a.get("fr") else (1.0, 1.16))
    amp = a.get("amp", 0.07)
    if m == "in":
        z, cx, cy = zr[0] + (zr[1] - zr[0]) * u, fx, fy
    elif m == "out":
        z, cx, cy = zr[1] - (zr[1] - zr[0]) * u, fx, fy
    elif m == "lr":
        z, cx, cy = zr[1], fx - amp + 2 * amp * u, fy
    elif m == "rl":
        z, cx, cy = zr[1], fx + amp - 2 * amp * u, fy
    elif m == "up":
        z, cx, cy = zr[1] * 0.98, fx, fy + amp - 2 * amp * u
    else:  # down
        z, cx, cy = zr[1] * 0.98, fx, fy - amp + 2 * amp * u
    return view(arr, ps, z, cx, cy, fw, fh)


def frame_no(local):
    """quadro do clipe para um tempo local. floor (e não round): com meio quadro exato o round do Python repete e pula
    índices, e o leitor era reaberto a cada quadro."""
    return int(np.floor(local * FPS + 1e-4))


class VideoReader:
    def __init__(self, key, start_local, fw, fh):
        a = assets.get(key)
        self.a = a
        speed = a.get("speed", 1.0)
        ss = a.get("ss", 0.0) + start_local * speed
        dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                    os.path.join(WORK, a["f"])], capture_output=True, text=True).stdout.strip() or 10)
        if not a.get("film"):
            ss = ss % max(1.0, dur - 0.5)
        sw, sh = int(fw * 1.08) // 2 * 2, int(fh * 1.08) // 2 * 2
        vf = ""
        if a.get("vcrop"):
            x0, y0, x1, y1 = a["vcrop"]
            vf += f"crop=iw*{x1 - x0:.4f}:ih*{y1 - y0:.4f}:iw*{x0:.4f}:ih*{y0:.4f},"
        vf += (f"setpts={1 / speed:.4f}*PTS,fps={FPS},scale={sw}:{sh}:force_original_aspect_ratio=increase,"
               f"crop={sw}:{sh}")
        if a.get("gain"):
            vf += f",eq=brightness={0.04 * a['gain']:.3f}:contrast={a['gain']:.3f}"
        if a.get("hflip"):
            vf += ",hflip"
        self.size = (sw, sh)
        loop = [] if a.get("film") else ["-stream_loop", "-1"]
        if a.get("film"):
            ss = min(ss, max(0.0, dur - 0.2))
        self.p = subprocess.Popen(["ffmpeg", "-v", "error"] + loop + ["-ss", f"{ss:.3f}", "-i",
                                   os.path.join(WORK, a["f"]), "-vf", vf, "-an", "-f", "rawvideo", "-pix_fmt", "bgr24",
                                   "-"], stdout=subprocess.PIPE, bufsize=10 ** 8, stdin=subprocess.DEVNULL)
        self.idx = frame_no(start_local)
        self.last = None
        self.eof = False

    def read(self):
        sw, sh = self.size
        buf = self.p.stdout.read(sw * sh * 3)
        if len(buf) < sw * sh * 3:
            self.eof = True            # fim do arquivo: segura o último quadro
            return self.last
        self.last = np.frombuffer(buf, np.uint8).reshape(sh, sw, 3)
        self.idx += 1
        return self.last

    def close(self):
        try:
            self.p.kill()
            self.p.stdout.close()
            self.p.wait(timeout=5)
        except Exception:
            pass


_VR = {}


def render_video_shot(shot, t, fw, fh):
    local = t - shot["t0"] + XF
    fi = frame_no(local)
    vr = _VR.get(shot["n"])
    if vr is None or fi < vr.idx or fi > vr.idx + 3:
        if vr:
            vr.close()
        vr = VideoReader(shot["key"], max(0.0, local), fw, fh)
        _VR[shot["n"]] = vr
    fr = None
    while vr.idx <= fi and not vr.eof:
        fr = vr.read()
        if fr is None:
            break
    if fr is None:
        fr = vr.last if vr.last is not None else np.zeros((vr.size[1], vr.size[0], 3), np.uint8)
    a = vr.a
    D = max(0.5, shot["t1"] - shot["t0"] + XF)
    u = min(1.0, max(0.0, (t - shot["t0"] + XF) / D))
    z = 1.0 + 0.06 * u if a.get("m", "in") == "in" else 1.06 - 0.06 * u
    sw, sh = vr.size
    k = z * fw / sw * 1.0
    k = max(k, fh / sh * z)
    M = np.float32([[k, 0, (fw - sw * k) / 2], [0, k, (fh - sh * k) / 2]])
    out = cv2.warpAffine(fr, M, (fw, fh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if a.get("film"):
        return film_look(out, a, int(round(t * FPS)))
    return grade_bgr(out, a.get("desat", 0.25))


_GRAIN = {}


def film_look(img, a, n):
    """takes de filmes antigos: P&B → duotone do canal; Technicolor → cor contida; grão de película leve"""
    if a.get("color"):
        out = grade_bgr(img, a.get("desat", 0.30))
    else:
        g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        g = cv2.createCLAHE(clipLimit=1.6, tileGridSize=(8, 8)).apply(g)
        out = duotone(g)
    h, w = out.shape[:2]
    key = (w, h)
    if key not in _GRAIN:
        rng = np.random.default_rng(7)
        _GRAIN[key] = [cv2.GaussianBlur(rng.normal(0, 1, (h // 2, w // 2)).astype(np.float32), (0, 0), 0.6)
                       for _ in range(6)]
    gr = cv2.resize(_GRAIN[key][n % 6], (w, h), interpolation=cv2.INTER_LINEAR)
    out = np.clip(out.astype(np.float32) + gr[..., None] * a.get("grain", 7.0), 0, 255).astype(np.uint8)
    return out


def render_shot(shot, t, fw, fh):
    a = assets.get(shot["key"])
    if a["f"].endswith(".mp4"):
        return render_video_shot(shot, t, fw, fh)
    return render_image_shot(shot, t, fw, fh)


# ── overlays (cards) ──────────────────────────────────────────────────────────────────────────────
def wrap(draw, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        test = (cur + " " + w_).strip()
        if draw.textlength(test, font=f) <= maxw:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w_
    if cur:
        lines.append(cur)
    return lines


def wrap_bal(draw, text, f, maxw):
    lines = wrap(draw, text, f, maxw)
    if len(lines) < 2:
        return lines
    lo, hi = maxw * 0.4, maxw
    for _ in range(14):
        mid = (lo + hi) / 2
        if len(wrap(draw, text, f, mid)) > len(lines):
            lo = mid
        else:
            hi = mid
    return wrap(draw, text, f, hi)


def spaced(draw, xy, text, f, fill, sp=0.18, anchor="l"):
    x, y = xy
    total = sum(draw.textlength(c, font=f) for c in text) + sp * f.size * (len(text) - 1)
    if anchor == "m":
        x -= total / 2
    elif anchor == "r":
        x -= total
    for c in text:
        draw.text((x, y), c, font=f, fill=fill)
        x += draw.textlength(c, font=f) + sp * f.size
    return total


PAIR_GOLD = {"loved"}


def pool(im, sc, grow=80, alpha=205, blur=54):
    """poça escura e macia só atrás do texto: a imagem de fundo continua visível no resto da tela"""
    bb = im.getbbox()
    if not bb:
        return im
    k = 4                                                # desfoca em 1/4 do tamanho (bem mais rápido)
    w_, h_ = im.size[0] // k, im.size[1] // k
    sh = Image.new("L", (w_, h_), 0)
    g = grow * sc
    ImageDraw.Draw(sh).rounded_rectangle([(bb[0] - g) / k, (bb[1] - g * 0.7) / k, (bb[2] + g) / k, (bb[3] + g * 0.7) / k],
                                         radius=60 * sc / k, fill=alpha)
    sh = sh.filter(ImageFilter.GaussianBlur(blur * sc / k)).resize(im.size, Image.BILINEAR)
    base = Image.new("RGBA", im.size, (9, 9, 11, 0))
    base.putalpha(sh)
    return Image.alpha_composite(base, im)


def _terrain(n):
    """perfil do terreno olhando para o norte: templo à esquerda (oeste), Cedrom no meio, Oliveiras à direita (leste)"""
    x = np.linspace(0, 1, n)
    px = [0.0, 0.08, 0.14, 0.36, 0.42, 0.50, 0.58, 0.70, 0.80, 0.90, 1.0]
    py = [0.60, 0.56, 0.515, 0.515, 0.60, 0.775, 0.62, 0.45, 0.415, 0.47, 0.55]
    y = np.interp(x, px, py)
    k = np.hanning(max(3, n // 14))
    return np.convolve(np.pad(y, len(k) // 2, mode="edge"), k / k.sum(), mode="same")[len(k) // 2:len(k) // 2 + n]


def hill_layers(stage, fw, fh, dur):
    S = 2                                                # desenha em 2x e reduz (bordas lisas)
    gw, gh = fw * S, fh * S
    u = gw / 1920
    ter = _terrain(gw) * gh
    X = lambda f_: f_ * gw
    Y = lambda f_: float(ter[min(gw - 1, max(0, int(f_ * gw)))])
    night = stage == 2

    def blank():
        im_ = Image.new("RGBA", (gw, gh), (0, 0, 0, 0))
        return im_, ImageDraw.Draw(im_)

    def out(im_):
        return np.asarray(im_.resize((fw, fh), Image.LANCZOS))

    v = np.linspace(0, 1, gh)[:, None]
    stops = ([(0, (7, 11, 24)), (0.45, (16, 26, 50)), (0.8, (34, 48, 78)), (1, (34, 48, 78))] if night else
             [(0, (20, 15, 20)), (0.30, (58, 30, 26)), (0.52, (150, 76, 34)), (1, (170, 92, 40))])
    sky = np.stack([np.interp(v[:, 0], [a_ for a_, _ in stops], [c_[k_] for _, c_ in stops]) for k_ in range(3)], -1)
    base = np.repeat(sky[:, None, :], gw, 1).astype(np.uint8)
    im = Image.fromarray(np.dstack([base, np.full((gh, gw), 255, np.uint8)]), "RGBA")
    d = ImageDraw.Draw(im)
    if night:
        rng = np.random.default_rng(3)
        for _ in range(170):
            sx, sy, r_ = rng.uniform(0, gw), rng.uniform(0, gh * 0.42), rng.uniform(0.8, 2.2) * u
            d.ellipse([sx - r_, sy - r_, sx + r_, sy + r_], fill=(226, 232, 246, int(rng.uniform(90, 230))))
        glow, dg = blank()                               # Páscoa = lua cheia
        mx, my = X(0.515), gh * 0.20
        for r_, al in ((150, 26), (100, 40), (66, 70)):
            dg.ellipse([mx - r_ * u, my - r_ * u, mx + r_ * u, my + r_ * u], fill=(214, 224, 244, al))
        im = Image.alpha_composite(im, glow.filter(ImageFilter.GaussianBlur(26 * u)))
        d = ImageDraw.Draw(im)
        d.ellipse([mx - 40 * u, my - 40 * u, mx + 40 * u, my + 40 * u], fill=(236, 238, 240, 255))
    far = gh * 0.60 + np.sin(np.linspace(0, 9, gw)) * 14 * u + np.sin(np.linspace(0, 23, gw)) * 6 * u    # serra ao fundo
    d.polygon([(0, gh)] + [(i_, far[i_]) for i_ in range(0, gw, 6)] + [(gw, gh)], fill=(24, 34, 58, 255) if night else (104, 54, 32, 255))
    ink = (11, 15, 25, 255) if night else (28, 17, 15, 255)
    d.polygon([(0, gh)] + [(i_, ter[i_]) for i_ in range(0, gw, 3)] + [(gw, gh)], fill=ink)
    rim = (92, 110, 150, 255) if night else (214, 140, 66, 255)
    d.line([(i_, ter[i_]) for i_ in range(0, gw, 3)], fill=rim, width=int(3 * u))
    # templo: plataforma, casa, pórtico, colunas, porta acesa
    ty, tx = Y(0.25) + 2 * u, X(0.25)
    body = (52, 60, 84, 255) if night else (92, 58, 36, 255)
    d.rectangle([tx - 190 * u, ty - 16 * u, tx + 190 * u, ty + 6 * u], fill=body)
    d.rectangle([tx - 130 * u, ty - 118 * u, tx + 70 * u, ty - 14 * u], fill=body)
    d.rectangle([tx + 66 * u, ty - 158 * u, tx + 118 * u, ty - 14 * u], fill=body)
    for k_ in range(5):
        wx = tx - (112 - 38 * k_) * u
        d.rectangle([wx, ty - 98 * u, wx + 9 * u, ty - 74 * u], fill=GOLD + (255,))
    for px_ in (132, 152):
        d.rectangle([tx + px_ * u, ty - 92 * u, tx + (px_ + 9) * u, ty - 14 * u], fill=GOLD + (255,))
        d.rectangle([tx + (px_ - 3) * u, ty - 100 * u, tx + (px_ + 12) * u, ty - 90 * u], fill=GOLD + (255,))
    L = lambda s_: font("Oswald.ttf", int(s_ * u), "Medium")

    def label(d_, fx_, y_, big_, small_):
        spaced(d_, (X(fx_), y_), big_, L(30), CREAM + (255,), 0.30, "m")
        spaced(d_, (X(fx_), y_ + 46 * u), small_, font("Oswald.ttf", int(21 * u), "Regular"), GOLD + (255,), 0.30, "m")

    label(d, 0.25, gh * 0.245 if not night else gh * 0.27, "THE TEMPLE", "BUILT BY SOLOMON" if not night else "JERUSALEM")
    first = [(out(im), 0.0, 0.9)]
    im, d = blank()
    label(d, 0.50, gh * 0.635, "KIDRON", "VALLEY")
    valley = out(im)
    im, d = blank()
    if not night:
        for k_, fx_ in enumerate((0.735, 0.80, 0.865)):                      # três altares acesos
            ax, ay = X(fx_), Y(fx_) + 3 * u
            d.polygon([(ax - 30 * u, ay), (ax - 23 * u, ay - 44 * u), (ax + 23 * u, ay - 44 * u), (ax + 30 * u, ay)], fill=(74, 44, 30, 255))
            gl, dg = blank()
            dg.ellipse([ax - 74 * u, ay - 146 * u, ax + 74 * u, ay - 4 * u], fill=(255, 120, 30, 120))
            im = Image.alpha_composite(im, gl.filter(ImageFilter.GaussianBlur(26 * u)))
            d = ImageDraw.Draw(im)
            for w_, h_, c_ in ((21, 74, (232, 96, 24)), (13, 50, (255, 170, 50)), (6, 26, (255, 232, 160))):
                fl = [(ax + w_ * u * np.sin(a_) * (1 - max(0, -np.cos(a_ + np.pi)) * 0.0) * (1 if np.cos(a_) < 0 else 1 - np.cos(a_) ** 2 * 0.9),
                       ay - 46 * u - h_ * u * (0.32 + 0.0) - np.cos(a_) * h_ * u * (0.62 if np.cos(a_) > 0 else 0.32)) for a_ in np.linspace(0, 2 * np.pi, 48)]
                d.polygon(fl, fill=c_ + (255,))
        label(d, 0.80, gh * 0.175, "THE HILL", "“BEFORE JERUSALEM” · 1 KINGS 11:7")
    else:
        for fx_, sz in ((0.665, 0.8), (0.715, 1.0), (0.855, 1.05), (0.905, 0.8)):   # oliveiras
            ax, ay = X(fx_), Y(fx_) + 4 * u
            d.line([(ax, ay), (ax - 6 * u * sz, ay - 40 * u * sz), (ax + 4 * u * sz, ay - 70 * u * sz)], fill=(9, 14, 24, 255), width=int(15 * u * sz))
            for dx, dy, r_ in ((-46, -88, 26), (-20, -110, 30), (14, -118, 32), (46, -96, 28), (0, -86, 34)):
                d.ellipse([ax + (dx - r_) * u * sz, ay + (dy - r_ * 0.72) * u * sz, ax + (dx + r_) * u * sz, ay + (dy + r_ * 0.72) * u * sz], fill=(9, 14, 24, 255))
        ax, ay = X(0.785), Y(0.785)
        gl, dg = blank()
        dg.ellipse([ax - 110 * u, ay - 120 * u, ax + 110 * u, ay + 40 * u], fill=GOLD + (120,))
        im = Image.alpha_composite(im, gl.filter(ImageFilter.GaussianBlur(34 * u)))
        d = ImageDraw.Draw(im)
        d.ellipse([ax - 8 * u, ay - 24 * u, ax + 8 * u, ay - 8 * u], fill=(255, 236, 190, 255))
        label(d, 0.785, gh * 0.215, "MOUNT OF OLIVES", "LUKE 22:39")
    hill = out(im)
    im, d = blank()
    x0, y0, x1, y1 = X(0.715), Y(0.715) - 60 * u, X(0.25) + 130 * u, Y(0.25) - 130 * u                 # linha de visão
    nseg = 26
    for k_ in range(nseg):
        a_, b_ = k_ / nseg, (k_ + 0.5) / nseg
        d.line([(x0 + (x1 - x0) * a_, y0 + (y1 - y0) * a_), (x0 + (x1 - x0) * b_, y0 + (y1 - y0) * b_)], fill=CREAM + (230,), width=int(3 * u))
    sight = out(im)
    if night:                                            # o mapa do pôr do sol volta e anoitece diante do espectador
        day = hill_layers(1, fw, fh, 0.0)[:3]
        full = Image.alpha_composite(Image.alpha_composite(Image.fromarray(first[0][0], "RGBA"), Image.fromarray(valley, "RGBA")),
                                     Image.fromarray(hill, "RGBA"))
        return [(a_, 0.0, sc_) for a_, _, sc_ in day] + [(np.asarray(full), 1.15, 0.0)]
    return first + [(valley, dur * 0.20, 0.0), (hill, dur * 0.45, 0.0), (sight, dur * 0.68, 0.0)]


def card_layers(card, fw, fh, dur):
    """→ lista de (rgba np, appear_at_rel, scrim) ; rgba do tamanho do quadro"""
    typ = card[0]
    vertical = fh > fw
    layers = []
    sc = fw / 1920 if not vertical else 0.95

    def new():
        im = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
        return im, ImageDraw.Draw(im)

    if typ == "verse":
        _, text, ref = card
        im, d = new()
        n = len(text)
        size = int((64 if n < 70 else 56 if n < 120 else 50 if n < 170 else 45) * sc * (1.0 if not vertical else 1.15))
        f = font("CormorantGaramond-Italic.ttf", size, "Medium Italic")
        maxw = int(fw * (0.70 if not vertical else 0.84))
        lines = wrap_bal(d, "“" + text.strip("“”") + "”", f, maxw)
        lh = size * 1.22
        bh = lh * len(lines)
        y = fh * (0.68 if not vertical else 0.5) - bh / 2 + (20 * sc)          # terço inferior: o rosto fica livre
        fr = font("Oswald.ttf", int(28 * sc), "Medium")
        spaced(d, (fw / 2, y - 70 * sc), ref, fr, GOLD + (255,), 0.32, "m")
        d.line([(fw / 2 - 50 * sc, y - 22 * sc), (fw / 2 + 50 * sc, y - 22 * sc)], fill=GOLD + (230,), width=max(2, int(2 * sc)))
        for ln in lines:
            d.text((fw / 2, y), ln, font=f, fill=CREAM + (255,), anchor="ma")
            y += lh
        layers.append((np.asarray(pool(im, sc)), 0.0, 0.34))
    elif typ == "punch":
        im, d = new()
        txt = card[1]
        size = int((150 if len(txt) < 12 else 110 if len(txt) < 20 else 84) * sc)
        if vertical:
            size = int(size * 0.8)
        f = font("Oswald.ttf", size, "SemiBold")
        lines = wrap_bal(d, txt, f, fw * 0.86)
        y = fh / 2 - len(lines) * size * 0.62
        for ln in lines:
            d.text((fw / 2, y), ln, font=f, fill=CREAM + (255,), anchor="ma", stroke_width=0)
            y += size * 1.12
        layers.append((np.asarray(im), 0.0, 0.45))
    elif typ == "title":
        im, d = new()
        f = font("PlayfairDisplay.ttf", int(118 * sc), "Bold")
        lines = wrap(d, card[1], f, fw * 0.86)
        y = fh / 2 - len(lines) * 70 * sc
        for ln in lines:
            d.text((fw / 2, y), ln, font=f, fill=CREAM + (255,), anchor="ma")
            y += 132 * sc
        d.line([(fw / 2 - 70 * sc, y + 14 * sc), (fw / 2 + 70 * sc, y + 14 * sc)], fill=GOLD + (255,), width=max(2, int(3 * sc)))
        spaced(d, (fw / 2, y + 38 * sc), card[2], font("Oswald.ttf", int(34 * sc), "Medium"), GOLD + (255,), 0.35, "m")
        if vertical:
            spaced(d, (fw / 2, y + 150 * sc), "FULL STUDY ON THE CHANNEL", font("Oswald.ttf", int(30 * sc), "Regular"),
                   CREAM + (235,), 0.3, "m")
        layers.append((np.asarray(im), 0.0, 0.5))
    elif typ == "wave":                                  # só escurece; a onda é desenhada no Compositor
        layers.append((np.zeros((fh, fw, 4), np.uint8), 0.0, card[1] if len(card) > 1 else 0.72))
    elif typ == "pair":
        _, r1, t1_, r2, t2_ = card
        size = int(62 * sc)
        f = font("CormorantGaramond-Italic.ttf", size, "Medium Italic")
        fr = font("Oswald.ttf", int(28 * sc), "Medium")
        for j, (r_, tx) in enumerate(((r1, t1_), (r2, t2_))):
            im, d = new()
            cx = fw * (0.27 if j == 0 else 0.73) if not vertical else fw / 2
            top = fh * 0.34 if not vertical else fh * (0.28 if j == 0 else 0.52)
            spaced(d, (cx, top), r_, fr, GOLD + (255,), 0.32, "m")
            lines = wrap_bal(d, "“" + tx.replace("*", "") + "”", f, int(fw * (0.36 if not vertical else 0.84)))
            y = top + 72 * sc
            for ln in lines:
                x = cx - d.textlength(ln, font=f) / 2
                for w_ in ln.split():
                    g = w_.strip("“”….,") in PAIR_GOLD
                    d.text((x, y), w_, font=f, fill=(GOLD if g else CREAM) + (255,))
                    x += d.textlength(w_ + " ", font=f)
                y += size * 1.2
            if j == 1 and not vertical:
                d.line([(fw / 2, fh * 0.32), (fw / 2, fh * 0.62)], fill=GOLD + (170,), width=max(2, int(2 * sc)))
            layers.append((np.asarray(pool(im, sc, 60, 190)), 0.02 if j == 0 else dur * 0.46, 0.45))
        layers.insert(0, (np.zeros((fh, fw, 4), np.uint8), 0.0, 0.45))
    elif typ == "hill":
        layers += hill_layers(card[1], fw, fh, dur)
    elif typ == "word":
        _, heb, tl, gloss = card
        im, d = new()
        cx = fw * (0.70 if not vertical else 0.5)
        cy = fh * (0.44 if not vertical else 0.40)
        room = 2 * min(cx, fw - cx) * 0.90
        if any("\u0370" <= ch <= "\u03ff" or "\u1f00" <= ch <= "\u1fff" for ch in heb):   # grego
            size = int(128 * sc)
            while size > 40 and d.textlength(heb, font=font("FreeSerifBold.ttf", size)) > room:
                size -= 4
            d.text((cx, cy), heb, font=font("FreeSerifBold.ttf", size), fill=GOLD + (255,), anchor="mm")
        elif all(ord(ch) < 0x250 for ch in heb):                                       # latim
            size = int(118 * sc)
            while size > 40 and d.textlength(heb, font=font("PlayfairDisplay.ttf", size, "Bold")) > room:
                size -= 4
            d.text((cx, cy), heb, font=font("PlayfairDisplay.ttf", size, "Bold"), fill=GOLD + (255,), anchor="mm")
        else:
            fh_ = font("FrankRuhlLibre.ttf", int(150 * sc), "Bold")
            d.text((cx, cy), heb, font=fh_, fill=GOLD + (255,), anchor="mm", direction="rtl", language="he")
        d.text((cx, cy + 118 * sc), tl, font=font("CormorantGaramond-Italic.ttf", int(64 * sc), "Medium Italic"),
               fill=CREAM + (255,), anchor="mm")
        gs = int(28 * sc)
        while gs > 16 and d.textlength(gloss.upper(), font=font("Oswald.ttf", gs, "Regular")) * 1.28 > room:
            gs -= 2
        spaced(d, (cx, cy + 172 * sc), gloss.upper(), font("Oswald.ttf", gs, "Regular"), CREAM + (215,), 0.28, "m")
        layers.append((np.asarray(pool(im, sc, 95, 235, 60)), 0.0, 0.36))
    elif typ == "number":
        im, d = new()
        d.text((fw / 2, fh * 0.43), card[1], font=font("Oswald.ttf", int(270 * sc), "Bold"), fill=GOLD + (255,), anchor="mm")
        if card[2]:
            spaced(d, (fw / 2, fh * 0.43 + 165 * sc), card[2], font("Oswald.ttf", int(30 * sc), "Regular"), CREAM + (230,), 0.35, "m")
        layers.append((np.asarray(im), 0.0, 0.7))
    elif typ == "math":
        im, d = new()
        ms = int(130 * sc)
        while ms > 40 and d.textlength(card[1], font=font("Oswald.ttf", ms, "Medium")) > fw * 0.88:
            ms -= 4
        d.text((fw / 2, fh * 0.40), card[1], font=font("Oswald.ttf", ms, "Medium"), fill=CREAM + (255,), anchor="mm")
        layers.append((np.asarray(im), 0.0, 0.5))
        if card[2]:
            im2, d2 = new()
            d2.text((fw / 2, fh * 0.40 + 170 * sc), card[2], font=font("Oswald.ttf", int(170 * sc), "Bold"), fill=GOLD + (255,), anchor="mm")
            layers.append((np.asarray(im2), 0.45, 0.5))
    elif typ == "triad":
        words = card[1:]
        tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
        ts = int((108 if not vertical else 90) * sc)
        f = font("Oswald.ttf", ts, "SemiBold")
        if vertical:
            while ts > 36 and max(tmp.textlength(w_, font=f) for w_ in words) > fw * 0.88:
                ts -= 4
                f = font("Oswald.ttf", ts, "SemiBold")
        else:
            while ts > 36 and sum(tmp.textlength(w_, font=f) for w_ in words) + 90 * sc * (len(words) - 1) > fw * 0.88:
                ts -= 4
                f = font("Oswald.ttf", ts, "SemiBold")
        if vertical:
            for j, w_ in enumerate(words):
                im, d = new()
                d.text((fw / 2, fh * 0.32 + j * 190 * sc), w_, font=f, fill=(GOLD if j == len(words) - 1 else CREAM) + (255,), anchor="mm")
                layers.append((np.asarray(im), j * dur / (len(words) + 0.5), 0.5))
        else:
            gap = 90 * sc
            widths = [tmp.textlength(w_, font=f) for w_ in words]
            x = fw / 2 - (sum(widths) + gap * (len(words) - 1)) / 2
            for j, w_ in enumerate(words):
                im, d = new()
                d.text((x, fh / 2), w_, font=f, fill=(GOLD if j == len(words) - 1 else CREAM) + (255,), anchor="lm")
                if j:
                    d.ellipse([x - gap / 2 - 7, fh / 2 - 7, x - gap / 2 + 7, fh / 2 + 7], fill=GOLD + (255,))
                layers.append((np.asarray(im), j * dur / (len(words) + 0.5), 0.5))
                x += widths[j] + gap
    elif typ == "letters":
        _, a_, b_, sub = card
        im, d = new()
        fh_ = font("FrankRuhlLibre.ttf", int(190 * sc), "Bold")
        off = 300 * sc if not vertical else 230 * sc
        d.text((fw / 2 - off, fh * 0.42), a_, font=fh_, fill=CREAM + (255,), anchor="mm", direction="rtl", language="he")
        ax, ay, aw, lw = fw / 2, fh * 0.42, 70 * sc, max(3, int(4 * sc))
        for dy, dirn in ((-16 * sc, 1), (16 * sc, -1)):                 # setas ⇄ desenhadas
            d.line([(ax - aw, ay + dy), (ax + aw, ay + dy)], fill=GOLD + (255,), width=lw)
            tip = ax + aw * dirn
            d.polygon([(tip + 6 * sc * dirn, ay + dy), (tip - 16 * sc * dirn, ay + dy - 11 * sc),
                       (tip - 16 * sc * dirn, ay + dy + 11 * sc)], fill=GOLD + (255,))
        d.text((fw / 2 + off, fh * 0.42), b_, font=fh_, fill=GOLD + (255,), anchor="mm", direction="rtl", language="he")
        spaced(d, (fw / 2, fh * 0.42 + 170 * sc), sub, font("Oswald.ttf", int(32 * sc), "Regular"), CREAM + (230,), 0.35, "m")
        layers.append((np.asarray(im), 0.0, 0.55))
    elif typ == "chapter":
        _, roman, name = card
        im, d = new()
        x0 = 110 * sc if not vertical else 80 * sc
        y0 = fh * (0.60 if not vertical else 0.62)
        gx = np.linspace(1, 0, fw)[None, :] ** 1.4
        gy = np.exp(-((np.arange(fh)[:, None] - (y0 + 90 * sc)) / (190 * sc)) ** 2)
        grad = np.zeros((fh, fw, 4), np.uint8)
        grad[..., 3] = (gx * gy * 175).astype(np.uint8)
        im = Image.alpha_composite(Image.fromarray(grad, "RGBA"), im)
        d = ImageDraw.Draw(im)
        spaced(d, (x0, y0), "CHAPTER " + roman, font("Oswald.ttf", int(26 * sc), "Medium"), GOLD + (255,), 0.4)
        d.line([(x0, y0 + 46 * sc), (x0 + 90 * sc, y0 + 46 * sc)], fill=GOLD + (255,), width=max(2, int(3 * sc)))
        fn = font("PlayfairDisplay.ttf", int(64 * sc), "Bold")
        for j, ln in enumerate(wrap(d, name, fn, fw * 0.8)):
            d.text((x0, y0 + 66 * sc + j * 74 * sc), ln, font=fn, fill=CREAM + (255,))
        layers.append((np.asarray(im), 0.0, 0.55))
    elif typ == "ref":
        im, d = new()
        d.rectangle([0, 40 * sc, 760 * sc, 190 * sc], fill=(10, 14, 20, 190))      # fundo suave atrás da referência
        im = im.filter(ImageFilter.GaussianBlur(46 * sc))
        d = ImageDraw.Draw(im)
        spaced(d, (110 * sc, 90 * sc), card[1], font("Oswald.ttf", int(30 * sc), "Medium"), GOLD + (255,), 0.35)
        d.line([(110 * sc, 140 * sc), (190 * sc, 140 * sc)], fill=GOLD + (255,), width=3)
        layers.append((np.asarray(im), 0.0, 0.0))
    elif typ == "subscribe":
        im, d = new()
        f = font("Oswald.ttf", int(40 * sc), "SemiBold")
        label = "SUBSCRIBE"
        tw = d.textlength(label, font=f)
        bw, bh = tw + 150 * sc, 84 * sc
        x0 = fw / 2 - bw / 2
        y0 = fh * (0.78 if not vertical else 0.70)
        d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], radius=bh / 2, fill=(196, 32, 32, 245))
        d.polygon([(x0 + 38 * sc, y0 + 24 * sc), (x0 + 38 * sc, y0 + 60 * sc), (x0 + 68 * sc, y0 + 42 * sc)], fill=(255, 255, 255, 255))
        d.text((x0 + 92 * sc, y0 + bh / 2), label, font=f, fill=(255, 255, 255, 255), anchor="lm")
        layers.append((np.asarray(im), 0.0, 0.0))
    elif typ == "endscreen":
        im, d = new()
        if not vertical:
            # área do elemento "vídeo" da tela final do YouTube (à esquerda) + miniatura do estudo de Gênesis 6
            bw, bh = int(fw * 0.40), int(fw * 0.40 * 9 / 16)
            x0, y0 = int(fw * 0.08), int(fh * 0.30)
            spaced(d, (x0, y0 - 62 * sc), "WATCH NEXT", font("Oswald.ttf", int(34 * sc), "Medium"), GOLD + (255,), 0.4)
            th = os.path.join(WORK, "endscreen_thumb.png")
            if os.path.exists(th):
                t_im = Image.open(th).convert("RGBA").resize((bw, bh), Image.LANCZOS)
                im.paste(t_im, (x0, y0))
            d.rounded_rectangle([x0 - 3, y0 - 3, x0 + bw + 3, y0 + bh + 3], radius=8, outline=CREAM + (200,), width=3)
            cx2, cy2 = int(fw * 0.74), int(fh * 0.30 + bh / 2)
            r = int(150 * sc)
            d.ellipse([cx2 - r, cy2 - r, cx2 + r, cy2 + r], outline=CREAM + (200,), width=3)
            spaced(d, (cx2, cy2 + r + 30 * sc), "SUBSCRIBE", font("Oswald.ttf", int(34 * sc), "Medium"), GOLD + (255,), 0.4, "m")
        layers.append((np.asarray(im), 0.0, 0.55))
    elif typ == "challenge":
        refs = card[1]
        im, d = new()
        spaced(d, (fw / 2, fh * 0.24), "THIS WEEK", font("Oswald.ttf", int(32 * sc), "Medium"), GOLD + (255,), 0.4, "m")
        for j, r in enumerate(refs):
            im_j, d_j = new()
            d_j.text((fw / 2, fh * 0.36 + j * 120 * sc), r, font=font("PlayfairDisplay.ttf", int(76 * sc), "Bold"),
                     fill=CREAM + (255,), anchor="mm")
            layers.append((np.asarray(im_j), j * dur / 3.6, 0.55))
        layers.insert(0, (np.asarray(im), 0.0, 0.55))
    return layers


def caption_chunks(text):
    """texto com *kw* → lista de chunks [(palavras [(w, gold)], nchars)] com até ~7 palavras"""
    toks = []
    gold = False
    for raw in re.findall(r"\S+", text):
        w_ = raw
        start = w_.startswith("*") or w_.startswith("“*") or w_.startswith("(*")
        if start:
            gold = True
        clean = w_.replace("*", "")
        toks.append((clean, gold))
        if w_.rstrip(".,:;?!”)").endswith("*") or w_.endswith("*"):
            gold = False
        if "*" in w_ and w_.count("*") == 2:
            gold = False
    chunks, cur = [], []
    for tk in toks:
        cur.append(tk)
        end_sent = re.search(r"[.?!:;]”?$", tk[0])
        if len(cur) >= 7 or (end_sent and len(cur) >= 3) or (tk[0].endswith(",") and len(cur) >= 5):
            chunks.append(cur)
            cur = []
    if cur:
        if chunks and len(cur) <= 2:
            chunks[-1] += cur
        else:
            chunks.append(cur)
    return chunks


def caption_layer(words, fw, fh):
    vertical = fh > fw
    sc = fw / 1920 if not vertical else 1.0
    size = int(40 * sc) if not vertical else 54
    f = font("Montserrat.ttf", size, "SemiBold")
    im = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    text = " ".join(w_ for w_, _ in words)
    maxw = fw * (0.72 if not vertical else 0.86)
    lines = wrap_bal(d, text, f, maxw)
    # reconstrói destaque por palavra
    flat = list(words)
    y = fh * (0.865 if not vertical else 0.74) - (len(lines) - 1) * size * 1.25
    k = 0
    shadow = Image.new("RGBA", (fw, fh), (0, 0, 0, 0))
    ds = ImageDraw.Draw(shadow)
    for ln in lines:
        n = len(ln.split())
        seg = flat[k:k + n]
        k += n
        lw = d.textlength(ln, font=f)
        x = fw / 2 - lw / 2
        for w_, g in seg:
            ds.text((x + 2, y + 3), w_, font=f, fill=(0, 0, 0, 230), stroke_width=4, stroke_fill=(0, 0, 0, 200))
            d.text((x, y), w_, font=f, fill=(GOLD if g else (245, 240, 230)) + (255,), stroke_width=1,
                   stroke_fill=(20, 18, 16, 160))
            x += d.textlength(w_ + " ", font=f)
        y += size * 1.25
    shadow = shadow.filter(ImageFilter.GaussianBlur(4))
    out = Image.alpha_composite(shadow, im)
    return np.asarray(out)


def crop_rgba(arr):
    a = arr[..., 3]
    ys, xs = np.where(a > 0)
    if len(ys) == 0:
        return None
    y0, y1, x0, x1 = ys.min(), ys.max() + 1, xs.min(), xs.max() + 1
    sub = arr[y0:y1, x0:x1]
    rgb = cv2.cvtColor(np.ascontiguousarray(sub[..., :3]), cv2.COLOR_RGB2BGR).astype(np.float32)
    al = sub[..., 3:4].astype(np.float32) / 255.0
    return (x0, y0, rgb, al)


def blend(frame, ov, alpha):
    if ov is None or alpha <= 0.002:
        return
    x0, y0, rgb, al = ov
    h, w = al.shape[:2]
    reg = frame[y0:y0 + h, x0:x0 + w].astype(np.float32)
    a = al * alpha
    frame[y0:y0 + h, x0:x0 + w] = (reg * (1 - a) + rgb * a).astype(np.uint8)


NO_CAPTION = {"verse", "punch", "title", "triad", "math", "letters", "challenge", "pair"}


FULL = {"verse", "punch", "title", "triad", "word", "number", "pair", "challenge"}      # cards que ocupam o centro


def build_overlays(tl, fw, fh, near=None):
    ovs = []   # dict(t0, t1, ov, scrim, fade)
    for bt in tl["beats"]:
        if near is not None and not any(bt["start"] - 5 <= t_ <= bt["end"] + 5 for t_ in near):
            continue                                     # conferência de quadros: só monta o que aparece neles
        card = bt["card"]
        dur = bt["end"] - bt["start"]
        if card:
            typ = card[0]
            if typ == "chapter":
                t0, t1 = bt["start"] - 0.6, bt["start"] + 3.6
                nxt = [b2 for b2 in tl["beats"][bt["i"] + 1:bt["i"] + 4] if b2["card"]]
                if nxt:                                  # não sobrepor ao card seguinte (versículo etc.)
                    t1 = min(t1, nxt[0]["start"] - 0.45)
            elif typ == "ref":
                t0, t1 = bt["start"], bt["start"] + 3.5
            elif typ == "subscribe":
                t0, t1 = bt["start"] + 0.4, bt["end"] - 0.2
            elif typ == "endscreen":
                t0, t1 = bt["start"] + bt["adur"] - 0.5, tl["total"]
            else:
                t0, t1 = bt["start"] - 0.05, bt["end"] - 0.05
                nx = tl["beats"][bt["i"] + 1]["card"] if bt["i"] + 1 < len(tl["beats"]) else None
                pv = tl["beats"][bt["i"] - 1]["card"] if bt["i"] else None
                if nx and nx[0] in FULL:                 # dois cards seguidos: um sai antes de o outro entrar
                    t1 -= 0.30
                if pv and pv[0] in FULL:
                    t0 += 0.32
            for arr, rel, scrim in card_layers(card, fw, fh, dur):
                ovs.append(dict(t0=t0 + rel, t1=t1, ov=crop_rgba(arr), scrim=scrim if rel == 0 else 0.0,
                                fade=0.75 if typ == "hill" and rel > 0 else 0.35, beat=bt["i"]))
        if not card or card[0] not in NO_CAPTION:
            chunks = caption_chunks(bt["text"])
            total_c = sum(sum(len(w_) + 1 for w_, _ in c) for c in chunks)
            t = bt["start"]
            span = bt["adur"]
            for c in chunks:
                nc = sum(len(w_) + 1 for w_, _ in c)
                dt = span * nc / max(1, total_c)
                ovs.append(dict(t0=t + 0.04, t1=t + dt - 0.04, ov=crop_rgba(caption_layer(c, fw, fh)), scrim=0.0,
                                fade=0.04, beat=bt["i"], cap=True))
                t += dt
    return ovs


# ── composição ────────────────────────────────────────────────────────────────────────────────────
def vignette(fw, fh, strength=0.55):
    yy, xx = np.mgrid[0:fh, 0:fw].astype(np.float32)
    r = np.sqrt(((xx - fw / 2) / (fw / 2)) ** 2 * 0.9 + ((yy - fh / 2) / (fh / 2)) ** 2 * 1.0)
    m = 1 - strength * np.clip((r - 0.55) / 0.9, 0, 1) ** 1.6
    # base levemente escurecida para a legenda ler bem sobre imagens claras
    b = np.clip((yy / fh - 0.70) / 0.20, 0, 1)
    m = m * (1 - 0.42 * b * b * (3 - 2 * b))
    return cv2.merge([m, m, m]).astype(np.float32)


# cor por ato: (preto RGB, branco RGB, saturação)
MOODS = {"gold": ((11, 9, 8), (255, 246, 226), 1.0), "ember": ((24, 9, 5), (255, 212, 168), 0.72),
         "ash": ((12, 13, 15), (224, 224, 222), 0.30), "night": ((5, 11, 26), (204, 221, 247), 0.62),
         "dawn": ((12, 10, 8), (255, 243, 222), 0.95)}
CH_MOOD = {None: "ember", "I": "gold", "II": "gold", "III": "gold", "IV": "ember", "V": "ember", "VI": "ember",
           "VII": "ash", "VIII": "ash", "IX": "night", "X": "dawn"}
_LUMA = np.array([0.114, 0.587, 0.299], np.float32)


def tint(img, lo, hi, sat):
    M = np.eye(3, dtype=np.float32) * sat + (1 - sat) * np.repeat(_LUMA[None, :], 3, 0)
    x = np.arange(256, dtype=np.float32)[:, None] / 255.0
    lut = (np.array(lo[::-1], np.float32) * (1 - x) + np.array(hi[::-1], np.float32) * x).clip(0, 255).astype(np.uint8)
    return cv2.LUT(cv2.transform(img, M), lut.reshape(1, 256, 3))


def hearing_line(img, t, h, big=False, alpha=1.0):
    """onda dourada: h=1 viva, h=0 linha reta"""
    fh, fw = img.shape[:2]
    vertical = fh > fw
    n = 420
    x = np.linspace(0, 1, n)
    env = np.sin(np.pi * x) ** 1.3
    w_ = (0.50 * np.sin(2 * np.pi * (5.2 * x - 0.9 * t)) + 0.32 * np.sin(2 * np.pi * (11.7 * x + 1.3 * t) + 1.1)
          + 0.24 * np.sin(2 * np.pi * (23.0 * x - 1.9 * t) + 2.3))
    beat = 0.62 + 0.38 * np.sin(2 * np.pi * 0.31 * t) * np.sin(2 * np.pi * 0.83 * t + 0.7)
    amp = (0.17 if big else 0.026) * fh * h * beat
    y0 = fh * ((0.50 if big else 0.955) if not vertical else (0.42 if big else 0.90))
    pad = int(amp * 1.2 + (44 if big else 14))
    ya, yb = max(0, int(y0 - pad)), min(fh, int(y0 + pad))
    pts = np.stack([x * fw, y0 - ya + env * w_ * amp], -1)
    pts = np.round(pts * 16).astype(np.int32).reshape(-1, 1, 2)
    mask = np.zeros((yb - ya, fw), np.uint8)
    cv2.polylines(mask, [pts], False, 255, 4 if big else 2, cv2.LINE_AA, 4)
    m = mask.astype(np.float32) / 255.0
    if big:
        m = np.clip(m + cv2.GaussianBlur(m, (0, 0), 11) * 1.5, 0, 1)
    ends = np.clip(np.minimum(x, 1 - x) / 0.06, 0, 1)
    m *= np.interp(np.arange(fw), x * fw, ends)[None, :].astype(np.float32) * alpha * (0.95 if big else 0.62)
    reg = img[ya:yb].astype(np.float32)
    img[ya:yb] = (reg * (1 - m[..., None]) + np.array(GOLD[::-1], np.float32) * m[..., None]).astype(np.uint8)


class Compositor:
    def __init__(self, tl, fw, fh, near=None):
        self.hkeys, self.moods, last = [], [], 1.0
        for bt in tl["beats"]:
            if bt.get("h") is not None:
                # a linha que morre (h=0) espera a fala acabar: ela se achata dentro do silêncio
                self.hkeys.append((bt["start"] + (bt["adur"] - 0.2 if bt["h"] == 0 else 0.0), float(bt["h"])))
            c = bt["card"]
            if c and c[0] == "chapter":
                self.moods.append((bt["start"] - 0.6, CH_MOOD.get(c[1], "gold")))
        self.waves = [(bt["start"], bt["end"]) for bt in tl["beats"] if bt["card"] and bt["card"][0] == "wave"]
        self.t_line = next((b2["start"] for b2 in tl["beats"] if b2["card"] and b2["card"][0] == "title"), 0.0)
        self.t_noline = next((b2["start"] for b2 in tl["beats"] if b2["card"] and b2["card"][0] == "endscreen"), 1e9)
        self.tl, self.fw, self.fh = tl, fw, fh
        self.shots = tl["shots"]
        self.ovs = build_overlays(tl, fw, fh, near)
        self.vig = (vignette(fw, fh) * 255).astype(np.uint8)
        self.hits = [bt["start"] for bt in tl["beats"] if bt["fx"] == "hit"]
        self.si = 0

    def hearing(self, t):
        v = 1.0
        for (a, h) in self.hkeys:                         # desce/sobe em 1,4 s a partir do início da fala
            if t < a:
                break
            u = min(1.0, (t - a) / 1.4)
            v = v + (h - v) * u * u * (3 - 2 * u)
        return v

    def mood(self, t):
        cur = MOODS[CH_MOOD[None]]
        for (a, m) in self.moods:
            if t < a:
                break
            u = min(1.0, (t - a) / 2.0)
            nx = MOODS[m]
            cur = tuple(tuple(p + (q - p) * u for p, q in zip(cur[k], nx[k])) for k in (0, 1)) + (cur[2] + (nx[2] - cur[2]) * u,)
        return cur

    def shot_at(self, t):
        sh = self.shots
        lo, hi = 0, len(sh) - 1
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if sh[mid]["t0"] <= t:
                lo = mid
            else:
                hi = mid - 1
        return lo

    def frame(self, t):
        fw, fh = self.fw, self.fh
        k = self.shot_at(t)
        cur = self.shots[k]
        # fecha os leitores ffmpeg de cenas que já passaram (antes ficavam abertos e o render ficava sem memória)
        live = {self.shots[k]["n"]} | ({self.shots[k - 1]["n"]} if k > 0 else set())
        for n_ in [n_ for n_ in _VR if n_ not in live]:
            _VR.pop(n_).close()
        img = render_shot(cur, t, fw, fh)
        xf = LONG_XF.get((self.shots[k - 1]["key"], cur["key"]), XF) if k > 0 else XF
        if k > 0 and not cur["hard"] and t < cur["t0"] + xf:
            prev = self.shots[k - 1]
            a = (t - cur["t0"]) / xf
            a = a * a * (3 - 2 * a)
            pimg = render_shot(prev, t, fw, fh)
            img = cv2.addWeighted(pimg, 1 - a, img, a, 0)
        img = np.ascontiguousarray(tint(img, *self.mood(t)))
        # flash nos "hits"
        for h in self.hits:
            if 0 <= t - h < 0.35:
                g = (1 - (t - h) / 0.35) ** 2 * 55
                img = cv2.add(img, np.full_like(img, int(g)))
        # escurecimento p/ cards
        scrim = 0.0
        active = []
        for o in self.ovs:
            if o["t0"] - o["fade"] <= t <= o["t1"] + o["fade"]:
                if t < o["t0"]:
                    al = 1 - (o["t0"] - t) / o["fade"]
                elif t > o["t1"]:
                    al = 1 - (t - o["t1"]) / o["fade"]
                else:
                    al = 1.0
                al = max(0.0, min(1.0, al))
                active.append((o, al))
                scrim = max(scrim, o["scrim"] * al)
        if scrim > 0.01:
            img = cv2.convertScaleAbs(img, alpha=1 - scrim, beta=0)
        img = cv2.multiply(img, self.vig, scale=1 / 255.0)
        big = 0.0
        for a_, b_ in self.waves:
            if a_ - 0.4 <= t <= b_ + 0.4:
                big = max(big, min(1.0, (t - a_ + 0.4) / 0.6, (b_ + 0.4 - t) / 0.6))
        if t > self.t_line and t < self.t_noline:
            hv = self.hearing(t)
            if big < 1:
                hearing_line(img, t, hv, False, (1 - big) * min(1.0, (t - self.t_line) / 1.0))
            if big > 0:
                hearing_line(img, t, hv, True, big)
        for o, al in active:
            blend(img, o["ov"], al)
        # fade de entrada/saída
        T = self.tl["total"]
        if t < 0.5:
            img = cv2.convertScaleAbs(img, alpha=t / 0.5)
        elif t > T - 1.2:
            img = cv2.convertScaleAbs(img, alpha=max(0, (T - t) / 1.2))
        return img


_COMP = {}


def render_range(args):
    t0, t1, out, short, enc = args
    global SHORT
    SHORT = short
    fw, fh = (W, H) if short is None else (1080, 1920)
    if (fw, fh) not in _COMP:                      # um compositor por processo (montar as legendas leva ~30 s)
        _COMP[(fw, fh)] = Compositor(timeline(), fw, fh)
    comp = _COMP[(fw, fh)]
    n0, n1 = int(round(t0 * FPS)), int(round(t1 * FPS))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{fw}x{fh}",
                          "-r", str(FPS), "-i", "-"] + enc + ["-f", "mp4", out + ".tmp"], stdin=subprocess.PIPE)
    for n in range(n0, n1):
        fr = comp.frame(n / FPS)
        p.stdin.write(fr.tobytes())
        if (n - n0) % 300 == 0:
            print(f"[{out}] {n - n0}/{n1 - n0}", flush=True)
    p.stdin.close()
    if p.wait() != 0:
        raise RuntimeError(f"ffmpeg falhou em {out}")
    os.replace(out + ".tmp", out)                  # só aparece com o nome final quando está completo
    print(f"[{out}] pronto", flush=True)
    return out


def main():
    cmd = sys.argv[1]
    if cmd == "timeline":
        tl = timeline()
        json.dump(tl, open(os.path.join(WORK, "timeline.json"), "w"), indent=0)
        for bt in tl["beats"]:
            if bt["ch"]:
                print(f"{int(bt['start'] // 60)}:{int(bt['start'] % 60):02d} {bt['ch']}")
        print("total", tl["total"], "shots", len(tl["shots"]))
        for b_, k_, d_ in check_film(tl):
            print(f"  FILM > 3s: beat {b_} {k_} {d_}s")
    elif cmd == "frames":
        out = sys.argv[2]
        ts = [float(x) for x in sys.argv[3:] if not x.startswith("--")]
        global SHORT
        short = None
        if "--short" in sys.argv:
            SHORT = short = True
        tl = timeline()
        fw, fh = (W, H) if not short else (1080, 1920)
        comp = Compositor(tl, fw, fh, ts)
        ims = []
        for t in ts:
            fr = comp.frame(t)
            im = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB))
            im.thumbnail((640, 640))
            d = ImageDraw.Draw(im)
            d.text((6, 6), f"{t:.1f}s", fill=(255, 255, 0))
            ims.append(im)
        cols = 3 if not short else 5
        rows = (len(ims) + cols - 1) // cols
        cw, chh = ims[0].size
        sheet = Image.new("RGB", (cw * cols, chh * rows))
        for j, im in enumerate(ims):
            sheet.paste(im, ((j % cols) * cw, (j // cols) * chh))
        sheet.save(out, quality=88)
        print(out)
    elif cmd == "video":
        out = sys.argv[2]
        workers = 4
        if "--workers" in sys.argv:
            workers = int(sys.argv[sys.argv.index("--workers") + 1])
        short = None
        if "--short" in sys.argv:
            a, b = sys.argv[sys.argv.index("--short") + 1].split(":")
            short = (float(a), float(b))
        tl = timeline()
        t0, t1 = (0.0, tl["total"]) if short is None else short
        if "--range" in sys.argv:
            a_, b_ = sys.argv[sys.argv.index("--range") + 1].split(":")
            t0, t1 = float(a_), float(b_)
        enc = ["-c:v", "libx264", "-preset", os.environ.get("PRESET", "medium"), "-crf", os.environ.get("CRF", "20"), "-pix_fmt", "yuv420p",
               "-g", "60", "-bf", "2"]
        # blocos de 30 s: se o processo cair, rodar o mesmo comando de novo aproveita os blocos já prontos
        # (apague OUT.part*.mp4 antes de renderizar depois de mudar roteiro, imagens ou legendas)
        nb = max(workers, int(np.ceil((t1 - t0) / 30.0)))
        bounds = [t0 + (t1 - t0) * j / nb for j in range(nb + 1)]
        parts = [(bounds[j], bounds[j + 1], f"{out}.part{j:03d}.mp4", short, enc) for j in range(nb)]
        from multiprocessing import Pool
        with Pool(workers) as pool:
            pool.map(render_range, [p for p in parts if not os.path.exists(p[2])], chunksize=1)
        lst = out + ".txt"
        open(lst, "w").write("".join(f"file '{os.path.abspath(p[2])}'\n" for p in parts))
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out], check=True)
        os.remove(lst)
        if "--keep" not in sys.argv:               # --keep guarda os blocos para refazer só alguns depois
            for p in parts:
                os.remove(p[2])
        print("OK", out)


if __name__ == "__main__":
    main()
