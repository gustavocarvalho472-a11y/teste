"""Chave de cena (usada em script.py) → arquivo + enquadramento.

f     caminho relativo a /root/wj (img/*.jpg, vid/*.mp4 ou vid/film/*.mp4)
crop  recorte fracionário (x0, y0, x1, y1) aplicado antes de tudo
fx,fy ponto de foco do Ken Burns (fração do quadro recortado)
m     movimento: in / out / lr / rl / up / down (sem m → escolhido por hash)
zr    faixa de zoom; amp amplitude do pan
fr    True → "quadro emoldurado": imagem nítida no centro sobre fundo desfocado (imagens de baixa resolução)
keyw  True → fundo branco do objeto (museu) vira escuro
duo   força (True) ou proíbe (False) o duotone azul-marinho/creme; None = automático (gravuras P&B)
vcrop recorte do vídeo (x0, y0, x1, y1); gain brilho extra do vídeo; ss início em s; speed

Takes de filme (film=True): The King of Kings (1927, C. B. DeMille), domínio público. Cada arquivo em vid/film/
começa 1 s antes do ponto escolhido e dura 6 s (pontos em /root/wj/takes.txt); ss pula cortes internos.
Máximo de 2,8 s na tela (render.FILM_MAX).
"""

F = dict(film=True, speed=0.85)


def film(name, ss=1.0, **kw):
    d = dict(F, f=f"vid/film/{name}.mp4", ss=ss)
    d.update(kw)
    return d


def img(name, **kw):
    return dict(f=f"img/{name}.jpg", **kw)


A = {
    # ── takes de filme (King of Kings, 1927) ──
    "k_crowd": film("k_crowd"),                 # multidão diante da casa (o filme cita Marcos 2:1-2)
    "k_mats": film("k_mats"),                   # doentes trazidos em macas
    "k_crowd2": film("k_crowd2"),               # multidão com palmas
    "k_healing": film("k_healing"),             # a menina cega começa a ver
    "k_healed": film("k_healed"),               # Jesus visto na luz (o olhar de quem foi curado)
    "k_temple": film("k_temple", 0.5),          # pátio do templo (corte interno em ~3 s)
    "k_stones": film("k_stones"),               # fariseu com a pedra na mão
    "k_stones2": film("k_stones2"),             # Jesus no meio da multidão, pedras no chão
    "k_arrest": film("k_arrest"),               # prisão no Getsêmani
    "k_caiaphas2": film("k_caiaphas2"),         # Jesus diante do sumo sacerdote e da guarda
    "k_sanhedrin": film("k_sanhedrin", 0.9),    # Jesus de pé no meio do conselho
    "k_cross_sky": film("k_cross_sky", 1.4),
    "k_cross_face": film("k_cross_face", 1.0),
    "k_cross_wide": film("k_cross_wide", 1.2),
    "k_pilate": film("k_pilate", 1.6),
    "k_caiaphas": film("k_caiaphas", 1.25),
    "k_pharisees": film("k_pharisees", 1.0),
    "k_pharisees2": film("k_pharisees2b", 0.35, speed=0.75),   # recorte mais longo: a cena vai de 0.2 a 4.5 s
    "k_jesus_teach": film("k_jesus_teach", 1.0),
    "k_jesus_face": film("k_jesus_face", 1.1),
    "k_disciples": film("k_disciples", 1.0),
    "k_risen": film("k_risen2", 0.7),
    "stones_v": film("k_stones2", 1.6),

    # ── abertura / Corão / Talmude ──
    "quran_ms": img("quran_blue", fx=0.5, fy=0.5, m="lr", amp=0.10),
    "quran_ms2": img("quran_birmingham", fx=0.3, fy=0.5, m="in"),
    "quran_ms3": img("quran_gold", fx=0.5, fy=0.5, m="in", duo=False),
    "quran_folio": img("quran_folio", crop=(0.08, 0.10, 0.92, 0.70), m="up", duo=False),
    "nativity": img("nativity", fx=0.45, fy=0.55, m="in"),
    "nativity_kneel": img("nativity", crop=(0.25, 0.25, 0.95, 0.95), fx=0.5, fy=0.5, m="lr"),
    "talmud_page": img("talmud_vilna", crop=(0.0, 0.10, 1.0, 0.70), m="up"),
    "talmud_munich": img("talmud_munich", crop=(0.05, 0.05, 0.95, 0.60), m="down"),
    "christ_pantocrator": img("pantocrator", crop=(0.0, 0.03, 1.0, 0.52), fx=0.5, fy=0.42, m="in", duo=False),
    "pantocrator_full": img("pantocrator", fr=True, duo=False),
    "nicaea_icon": img("nicaea_icon", fr=True, duo=False),
    "title_bg": img("pantocrator", crop=(0.05, 0.03, 0.95, 0.50), fy=0.45, m="in", zr=(1.05, 1.15), gain=0.75,
                    duo=False),
    "endscreen_bg": dict(f="vid/candle_v.mp4", ss=2.0, gain=0.7),

    # ── I · historiadores ──
    "josephus": img("josephus", crop=(0.06, 0.03, 0.94, 0.66), fy=0.4, m="in"),
    "josephus_ms": img("josephus_ms", crop=(0.05, 0.04, 0.95, 0.50), m="up"),
    "tacitus_ms": img("tacitus_ms", crop=(0.02, 0.02, 0.98, 0.65), m="up"),
    "tacitus_chrestianos": img("tacitus_chrestianos", fr=True),
    "clay_birds": img("clay_birds", fr=True, duo=False),
    "clay_birds_d": img("clay_birds", crop=(0.0, 0.0, 1.0, 0.45), fx=0.5, fy=0.5, m="in", duo=False),
    "codex_greek": img("greek_ms", crop=(0.1, 0.1, 0.9, 0.6), m="up"),
    "codex_greek2": img("sinaiticus_open", fy=0.5, m="in", duo=False),

    # ── II · três respostas ──
    "synagogue": img("synagogue", fx=0.5, fy=0.45, m="in"),
    "temple_destruction": img("hayez_temple", fx=0.5, fy=0.5, m="lr", amp=0.10),
    "jerusalem_roberts": img("roberts_jerusalem", fx=0.5, fy=0.55, m="rl"),
    "maimonides": img("maimonides", fx=0.5, fy=0.5, m="in"),
    "maimonides_ms": img("maimonides_ms", crop=(0.04, 0.04, 0.96, 0.62), m="up", duo=False),
    "john_ms": img("p66", fx=0.5, fy=0.5, m="in", duo=False),
    "mark_ms": img("mark_opening", fr=True, duo=False),
    "mark_portrait": img("mark_portrait", fr=True, duo=False),
    "candle_v2": dict(f="vid/candle_v.mp4", ss=8.0),
    "church_v": dict(f="vid/candle_v.mp4", ss=12.0),
    "crowd_v": dict(f="vid/city_night_v.mp4", ss=2.0, gain=0.85),

    # ── III · o telhado ──
    "capernaum": img("capernaum", fx=0.5, fy=0.5, m="lr"),
    "galilee_v": img("galilee_shore", fx=0.4, fy=0.5, m="lr", amp=0.12),
    "tissot_roof": img("tissot_roof", fr=True, duo=False),
    "tissot_roof2": img("vandyck_paralytic", fx=0.45, fy=0.35, m="in"),
    "vandyck_d": img("vandyck_paralytic", crop=(0.25, 0.0, 0.85, 0.55), fx=0.5, fy=0.4, m="in"),
    "tissot_healed": img("paralytic_bed", crop=(0.0, 0.0, 1.0, 0.80), fx=0.5, fy=0.35, m="up"),
    "paralytic_bed_d": img("paralytic_bed", crop=(0.10, 0.02, 0.90, 0.50), fx=0.5, fy=0.5, m="in"),
    "dust_light_v": dict(f="vid/sky_rays_v.mp4", ss=4.0),
    "wedding_paint": img("israels_wedding", fx=0.55, fy=0.45, m="in", gain=1.4),
    "isaiah_scroll": img("isaiah_scroll", fx=0.5, fy=0.4, m="up"),
    "torah_scroll": img("torah_scroll", crop=(0.08, 0.04, 0.92, 0.66), m="up"),

    # ── IV · o que só Deus faz ──
    "rembrandt_storm": img("rembrandt_storm", crop=(0.0, 0.0, 1.0, 0.80), fx=0.5, fy=0.4, m="in", duo=False, gain=1.3),
    "rembrandt_storm_d": img("rembrandt_storm", crop=(0.30, 0.42, 1.0, 0.82), fx=0.5, fy=0.5, m="lr", duo=False, gain=1.35),
    "delacroix_boat": img("delacroix_boat", fx=0.45, fy=0.55, m="in"),
    "calm_sea_v": dict(f="vid/sea_v.mp4", ss=2.0, gain=0.9),
    "psalter_ms": img("hours_open", fx=0.5, fy=0.5, m="in"),
    "sea_night_v": img("galilee_night", crop=(0.07, 0.13, 0.93, 0.70), fx=0.6, fy=0.5, m="lr", amp=0.10),
    "aivazovsky_walk": img("aivazovsky_walk", fr=True, duo=False),
    "walk_etching": img("walk_etching", fx=0.5, fy=0.5, m="rl"),
    "moses_rock": dict(f="vid/desert_v.mp4", ss=3.0),
    "job": img("blake_job1", crop=(0.15, 0.08, 0.85, 0.48), fy=0.5, m="in"),

    # ── V · EU SOU ──
    "temple_model": img("temple_model", fx=0.5, fy=0.6, m="in"),
    "abraham_stars": img("abraham_covenant", crop=(0.0, 0.0, 1.0, 0.88), fx=0.35, fy=0.45, m="in"),
    "burning_bush": img("burning_bush", crop=(0.0, 0.0, 1.0, 0.80), fx=0.6, fy=0.35, m="in", duo=False),

    # ── VI · o veredito ──
    "tissot_caiaphas": img("tissot_judgment", fr=True, duo=False),
    "tissot_annas": img("tissot_annas", fr=True, duo=False),
    "durer_caiaphas": img("durer_caiaphas", crop=(0.04, 0.03, 0.96, 0.62), fx=0.5, fy=0.4, m="in"),
    "night_v": dict(f="vid/stars_v.mp4", ss=2.0),
    "daniel_vision": img("daniel_engr", fx=0.5, fy=0.4, m="in"),
    "daniel_drost": img("daniel_drost", fr=True, duo=False),
    "daniel_ms": img("aleppo_codex", crop=(0.03, 0.03, 0.97, 0.90), fx=0.5, fy=0.5, m="in", duo=False),
    "rabbi": img("rabbi", crop=(0.08, 0.06, 0.92, 0.70), fy=0.35, m="in"),
    "gerome_shadows": img("gerome", fx=0.5, fy=0.5, m="lr", amp=0.10),

    # ── VII · os primeiros adoradores ──
    "caravaggio_thomas": img("caravaggio_thomas", fx=0.45, fy=0.5, m="in", duo=False),
    "caravaggio_thomas_d": img("caravaggio_thomas", crop=(0.20, 0.25, 0.70, 0.80), fx=0.5, fy=0.5, m="in",
                               duo=False),
    "paul_rembrandt": img("rembrandt_paul", crop=(0.0, 0.0, 1.0, 0.75), fx=0.5, fy=0.35, m="in", duo=False),
    "kneel_v": img("nativity", crop=(0.25, 0.25, 0.95, 0.95), fx=0.5, fy=0.5, m="lr", gain=1.3),
    "trajan_bust": img("trajan", crop=(0.0, 0.02, 1.0, 0.92), fr=True),
    "pliny_ms": img("pliny_statue", crop=(0.15, 0.18, 0.85, 0.75), fx=0.5, fy=0.5, m="in"),
    "alexamenos": img("alexamenos_drawing", fr=True, duo=True),
    "alexamenos_d": img("alexamenos_drawing", crop=(0.0, 0.40, 1.0, 1.0), fx=0.5, fy=0.5, m="lr", duo=True),
    "alexamenos_photo": img("alexamenos_photo", crop=(0.05, 0.05, 0.95, 0.75), fx=0.5, fy=0.4, m="in",
                            gain=1.35, duo=True),

    # ── VIII · quem dizeis ──
    "sermon_mount": img("bloch_sermon", crop=(0.0, 0.0, 1.0, 0.75), fx=0.6, fy=0.35, m="in", duo=False),
    "dawn_v": dict(f="vid/sky_rays_v.mp4", ss=8.0),
    "storm_v": dict(f="vid/storm_v.mp4", gain=1.25),
    "clouds_v": dict(f="vid/clouds_v.mp4", gain=1.2),
}

VIDEO_KEYS = ["bible2_v", "bible_v", "candle_v", "city_night_v", "clouds_v", "desert_v", "embers_v",
              "field_v", "sea_v", "sky_rays_v", "stars_v", "storm_v"]
for _k in VIDEO_KEYS:
    A.setdefault(_k, dict(f=f"vid/{_k}.mp4"))


def get(key):
    if key not in A:
        raise KeyError(f"asset sem mapeamento: {key}")
    return A[key]
