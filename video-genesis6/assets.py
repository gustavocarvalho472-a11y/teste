"""Chave de cena (usada em script.py) → arquivo + enquadramento.

f     caminho relativo a /root/g6 (img/*.jpg ou vid/*.mp4)
crop  recorte fracionário (x0, y0, x1, y1) aplicado antes de tudo (também usado p/ evitar nudez em pinturas)
fx,fy ponto de foco do Ken Burns (fração do quadro recortado)
m     movimento: in / out / lr / rl / up / down (sem m → escolhido por hash)
zr    faixa de zoom; amp amplitude do pan
fr    True → "quadro emoldurado": imagem nítida no centro sobre fundo desfocado (imagens de baixa resolução)
keyw  True → fundo branco do objeto (museu) vira escuro
duo   força (True) ou proíbe (False) o duotone azul-marinho/creme; None = automático (gravuras P&B)
vcrop recorte do vídeo (x0, y0, x1, y1); gain brilho extra do vídeo; ss início em s; speed
"""

A = {
    # ── dilúvio ──
    "deluge_dore": dict(f="img/deluge_dore.jpg", fy=0.42, m="up", amp=0.10),
    "deluge_dore2": dict(f="img/world_destroyed.jpg", fy=0.45, m="in"),
    "deluge_aivazovsky": dict(f="img/aivazovsky.jpg", fx=0.45, fy=0.5, m="lr"),
    "deluge_martin": dict(f="img/martin_deluge.jpg", crop=(0.15, 0.13, 0.85, 0.68), m="in", duo=True),
    "deluge_martin_eve": dict(f="img/linnell_eve.jpg", crop=(0.45, 0.25, 1.0, 1.0), fx=0.55, fy=0.6, m="rl"),
    "deluge_danby": dict(f="img/storm_paint.jpg", m="in", fy=0.4),
    "title_bg": dict(f="img/linnell_eve.jpg", fy=0.42, m="in", zr=(1.0, 1.10)),
    "battle_ancient": dict(f="img/lorck_deluge.jpg", crop=(0.0, 0.0, 0.62, 1.0), m="lr", duo=True),
    "ark_building": dict(f="img/ark_build.jpg", m="in", fx=0.55, fy=0.45),
    "ark_building2": dict(f="img/ark_print.jpg", fy=0.45, m="lr"),
    "ark_hicks": dict(f="img/ark_animals.jpg", fy=0.5, m="rl"),
    "ark_door": dict(f="img/dove_dore.jpg", fy=0.35, m="in"),
    "noah_portrait": dict(f="img/noah_command.jpg", crop=(0.0, 0.0, 1.0, 0.62), fx=0.45, fy=0.4, m="in"),
    "covenant": dict(f="img/covenant.jpg", fy=0.35, m="out"),
    # ── gigantes, anjos, quedas ──
    "giants_engr": dict(f="img/fall_giants.jpg", fy=0.35, m="up"),
    "giants_engr2": dict(f="img/jupiter_giants.jpg", fx=0.5, fy=0.4, m="in"),
    "tartarus_titans": dict(f="img/titans_head.jpg", fx=0.5, fy=0.42, m="in", zr=(1.0, 1.22)),
    "tartarus_titans2": dict(f="img/fall_lucifer.jpg", fy=0.45, m="down"),
    "fallen_bruegel": dict(f="img/bruegel_angels.jpg", fy=0.42),
    "rebel_angels_floris": dict(f="img/floris.jpg", crop=(0.0, 0.09, 1.0, 0.47), fy=0.45, m="in"),
    "fallen_floris2": dict(f="img/floris.jpg", crop=(0.0, 0.37, 0.70, 0.72), fy=0.5, m="lr"),
    "fallen_dore": dict(f="img/dore_fall.jpg", crop=(0.0, 0.05, 1.0, 0.80), fy=0.35, m="down"),
    "morning_stars": dict(f="img/blake_stars.jpg", crop=(0.19, 0.125, 0.81, 0.60), fy=0.35, m="in"),
    "job_satan": dict(f="img/blake_stars.jpg", crop=(0.19, 0.125, 0.81, 0.38), fy=0.5, m="lr"),
    "ancient_days": dict(f="img/blake_whirl.jpg", crop=(0.19, 0.215, 0.82, 0.66), fy=0.45, m="in"),
    "job": dict(f="img/blake_job1.jpg", crop=(0.21, 0.18, 0.79, 0.60), fy=0.45, m="in"),
    "prayer": dict(f="img/blake_pray.jpg", crop=(0.18, 0.10, 0.82, 0.62), fy=0.45, m="up"),
    "sons_daughters": dict(f="img/sons_god.jpg", crop=(0.36, 0.0, 1.0, 0.56), fx=0.45, fy=0.35, m="in", gain=1.45),
    "sons_daughters2": dict(f="img/sons_god.jpg", crop=(0.42, 0.06, 0.90, 0.40), fx=0.5, fy=0.5, m="in", gain=1.45),
    "sons_daughters3": dict(f="img/sons_god.jpg", crop=(0.05, 0.0, 0.47, 0.155), fx=0.5, fy=0.5, m="rl", gain=1.45),
    "abraham_stars": dict(f="img/abraham_angels.jpg", fx=0.5, fy=0.5, m="rl"),
    "hand_reach": dict(f="img/hands.jpg", crop=(0.0, 0.05, 1.0, 0.75), fy=0.45, m="in"),
    # ── Éden ──
    "eve_fruit": dict(f="img/cranach.jpg", crop=(0.14, 0.0, 0.96, 0.29), fx=0.5, fy=0.55, m="in"),
    "eve_fruit2": dict(f="img/expulsion_dark.jpg", crop=(0.0, 0.0, 0.80, 0.56), fx=0.5, fy=0.45, m="in"),
    "eden": dict(f="img/cranach2.jpg", crop=(0.0, 0.0, 1.0, 0.38), fy=0.4, m="down"),
    "expulsion": dict(f="img/cole_expulsion.jpg", fx=0.5, fy=0.5, m="lr"),
    "cain_dore": dict(f="img/cain_abel.jpg", crop=(0.0, 0.08, 1.0, 0.70), fy=0.4, m="in"),
    "lamech": dict(f="img/lamech_wives.jpg", crop=(0.0, 0.0, 1.0, 0.71), fr=True),
    # ── patriarcas ──
    "adam_death": dict(f="img/old_man2.jpg", crop=(0.14, 0.10, 0.86, 0.60), fy=0.45, m="in"),
    "adam_old": dict(f="img/old_man2.jpg", crop=(0.14, 0.10, 0.86, 0.60), fy=0.45, m="in"),
    "seth_line": dict(f="img/old_man.jpg", crop=(0.10, 0.10, 0.90, 0.62), fy=0.35, m="in"),
    "lamech2": dict(f="img/rabbi.jpg", crop=(0.05, 0.05, 0.95, 0.55), fy=0.4, m="in"),
    "methuselah": dict(f="img/methuselah_glass.jpg", crop=(0.0, 0.0, 1.0, 0.55), fr=True),
    "methuselah2": dict(f="img/old_man.jpg", crop=(0.25, 0.08, 0.80, 0.40), fy=0.5, m="out"),
    "rabbi": dict(f="img/rabbi.jpg", crop=(0.05, 0.05, 0.95, 0.60), fy=0.35, m="in"),
    "josephus": dict(f="img/josephus.jpg", fr=True),
    "augustine": dict(f="img/augustine.jpg", fr=True),
    "church_fathers": dict(f="img/greek_ms2.jpg", crop=(0.1, 0.1, 0.9, 0.7), fy=0.4, m="up"),
    # ── manuscritos ──
    "genealogy_ms": dict(f="img/latin_bible.jpg", crop=(0.05, 0.05, 0.95, 0.60), fy=0.3, m="up"),
    "genealogy_ms2": dict(f="img/greek_ms.jpg", crop=(0.05, 0.10, 0.95, 0.65), fy=0.4, m="down"),
    "codex_greek": dict(f="img/sinaiticus.jpg", fx=0.5, fy=0.5, m="in"),
    "codex_greek2": dict(f="img/greek_ms.jpg", crop=(0.1, 0.1, 0.9, 0.8), fy=0.45, m="lr"),
    "torah_scroll": dict(f="img/dss_genesis.jpg", crop=(0.0, 0.0, 0.52, 1.0), fr=True, duo=False),
    "dss_scroll": dict(f="img/dss_rolled.jpg", fr=True),
    "qumran": dict(f="img/qumran.jpg", fy=0.5, m="lr"),
    "enoch_ms": dict(f="img/enoch_ms.jpg", fr=True, duo=False),
    "ethiopic_ms": dict(f="img/ethiopian.jpg", crop=(0.05, 0.05, 0.95, 0.75), fy=0.35, m="in"),
    # ── reis / Mesopotâmia ──
    "king_gilgamesh": dict(f="img/assyrian.jpg", crop=(0.0, 0.0, 1.0, 0.55), fy=0.35, m="in"),
    "king_gilgamesh2": dict(f="img/hero_lion.jpg", crop=(0.0, 0.0, 1.0, 0.62), fr=True),
    "gilgamesh_tablet": dict(f="img/gilgamesh_v.jpg", fy=0.5, m="in"),
    "gilgamesh_tablet2": dict(f="img/gilgamesh_dream.jpg", fr=True, keyw=True),
    "nimrod": dict(f="img/king_plate.jpg", crop=(0.15, 0.08, 0.85, 0.88), m="in"),
    "ziggurat": dict(f="img/babel_small.jpg", fy=0.45, m="in"),
    "babel": dict(f="img/babel.jpg", fy=0.42, m="lr"),
    "babel2": dict(f="img/babel_small.jpg", crop=(0.15, 0.05, 0.95, 0.75), fy=0.4, m="up"),
    "crowd_ancient": dict(f="img/babel.jpg", crop=(0.0, 0.55, 0.6, 1.0), fy=0.5, m="lr"),
    "wedding_ancient": dict(f="img/wedding_feast.jpg", crop=(0.0, 0.1, 1.0, 0.85), fy=0.5, m="rl"),
    "wedding_feast": dict(f="img/wedding_feast.jpg", fy=0.5, m="in"),
    # ── Números / Canaã ──
    "spies_grapes": dict(f="img/spies.jpg", crop=(0.0, 0.05, 1.0, 0.70), fy=0.5, m="in"),
    "spies_grapes2": dict(f="img/spies.jpg", crop=(0.0, 0.25, 1.0, 0.80), fy=0.5, m="lr"),
    "goliath": dict(f="img/goliath.jpg", fx=0.4, fy=0.45, m="in"),
    "goliath2": dict(f="img/goliath2.jpg", fr=True),
    "excavation": dict(f="img/excavation.jpg", crop=(0.0, 0.1, 1.0, 0.8), fy=0.45, m="in"),
    "excavation2": dict(f="img/excavation2.jpg", crop=(0.0, 0.1, 1.0, 0.8), fy=0.45, m="out"),
    "moses": dict(f="vid/desert_v.mp4"),
    # ── NT ──
    "jesus_teaching": dict(f="img/sermon.jpg", crop=(0.04, 0.04, 0.96, 0.88), fx=0.6, fy=0.45, m="in"),
    "jesus_teaching2": dict(f="img/sermon.jpg", crop=(0.40, 0.10, 0.96, 0.70), fx=0.5, fy=0.5, m="rl"),
    "peter": dict(f="img/peter.jpg", crop=(0.0, 0.0, 1.0, 0.62), fx=0.45, fy=0.35, m="in"),
    "jude": dict(f="img/jude.jpg", fr=True),
    "paul_athens": dict(f="img/paul_athens.jpg", fr=True),
    "sodom": dict(f="img/martin_sodom.jpg", crop=(0.15, 0.12, 0.85, 0.66), m="in", duo=True),
    "sodom2": dict(f="img/martin_sodom.jpg", crop=(0.15, 0.12, 0.60, 0.66), m="rl", duo=True),
    "harrowing": dict(f="img/harrowing.jpg", crop=(0.05, 0.05, 0.95, 0.65), fy=0.45, m="in"),
    "harrowing2": dict(f="img/anastasis.jpg", fx=0.5, fy=0.45, m="in"),
    "nativity": dict(f="img/nativity.jpg", fx=0.45, fy=0.55, m="in"),
    "nativity_night": dict(f="img/nativity2.jpg", crop=(0.0, 0.25, 1.0, 0.95), fy=0.5, m="up"),
    "crucifixion": dict(f="img/crucifixion.jpg", crop=(0.0, 0.0, 1.0, 0.7), fr=True, duo=False),
    "crucifixion2": dict(f="img/crucifixion2.jpg", crop=(0.0, 0.0, 1.0, 0.62), fy=0.35, m="in"),
    "keys_perugino": dict(f="img/keys.jpg", crop=(0.0, 0.08, 1.0, 0.62), fy=0.45, m="in"),
    "hermon": dict(f="img/hermon.jpg", fy=0.5, m="lr", duo=False),
    "hermon2": dict(f="img/hermon2.jpg", fy=0.55, m="rl", duo=False),
    "banias": dict(f="img/banias.jpg", fr=True),
    "banias2": dict(f="img/hermon.jpg", crop=(0.0, 0.25, 0.7, 0.9), fy=0.5, m="in", duo=False),
    # ── b-roll ──
    "scroll_v": dict(f="vid/bible2_v.mp4", ss=6.0),
    "rainbow_v": dict(f="vid/rainbow_v.mp4", vcrop=(0.38, 0.0, 0.92, 0.50)),
    "stars_v": dict(f="vid/stars_v.mp4", gain=1.9),
    "enoch": dict(f="vid/sky_rays_v.mp4", ss=4.0),
    "enoch2": dict(f="vid/clouds_v.mp4", ss=10.0),
    "candle_v2": dict(f="vid/candle_v.mp4", ss=8.0),
    "bible_v2": dict(f="vid/bible2_v.mp4", ss=14.0),
}

VIDEO_KEYS = ["bible2_v", "bible_v", "candle_v", "cemetery_v", "city_night_v", "clouds_v", "desert_v", "embers_v",
              "field_v", "hourglass_v", "lightning_v", "rain_v", "sea_v", "sky_rays_v", "storm_v"]
for _k in VIDEO_KEYS:
    A.setdefault(_k, dict(f=f"vid/{_k}.mp4"))


def get(key):
    if key not in A:
        raise KeyError(f"asset sem mapeamento: {key}")
    return A[key]
A["cemetery_v2"] = dict(f="vid/cemetery_v.mp4", ss=10.0)
A["sky_fall"] = dict(f="img/dore_fall.jpg", crop=(0.0, 0.0, 1.0, 0.5), fy=0.4, m="in")
