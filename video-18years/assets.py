"""Chave de cena (usada em script.py) → arquivo + enquadramento.

f     caminho relativo a /root/y18 (img/*.jpg, vid/*.mp4 ou vid/film/*.mp4)
crop  recorte fracionário (x0, y0, x1, y1) aplicado antes de tudo
fx,fy ponto de foco do Ken Burns (fração do quadro recortado)
m     movimento: in / out / lr / rl / up / down (sem m → escolhido por hash)
zr    faixa de zoom; amp amplitude do pan
fr    True → "quadro emoldurado": imagem nítida no centro sobre fundo desfocado
duo   força (True) ou proíbe (False) o duotone; None = automático (gravuras P&B)
vcrop recorte do vídeo (x0, y0, x1, y1); gain brilho extra; ss início em s; speed

Takes de filme (film=True), domínio público, no máximo 2,8 s na tela (render.FILM_MAX):
  m_*  From the Manger to the Cross (1912), cópia sem marca d'água (tempos em /root/y18/takes.txt)
  k_*  The King of Kings (1927)
"""

F = dict(film=True, speed=0.85)


def film(name, ss=1.0, **kw):
    d = dict(F, f=f"vid/film/{name}.mp4", ss=ss)
    d.update(kw)
    return d


def man(name, y=0.16, ss=1.0, **kw):
    """take de 1912 (4:3): recorta uma faixa 16:9 que começa na altura y"""
    return film(name, ss, vcrop=(0.02, y, 0.98, y + 0.70), **kw)


def img(name, **kw):
    return dict(f=f"img/{name}.jpg", **kw)


def vid(name, ss=0.0, **kw):
    return dict(f=f"vid/{name}.mp4", ss=ss, **kw)


PC = (0.035, 0.045, 0.965, 0.955)     # tira a borda branca dos fotocromos

A = {
    # ── From the Manger to the Cross (1912) ──
    "m_road_front": man("m_road_front", 0.20),
    "m_road_face": man("m_road_face", 0.16, 2.2),
    "m_road_back": man("m_road_back", 0.24, 0.6),
    "m_road_far": man("m_road_far", 0.24, 0.6),
    "m_work1": man("m_work1", 0.12),
    "m_work2": man("m_work2", 0.12),
    "m_work3": man("m_work3", 0.12),
    "m_water": man("m_water", 0.20, 2.0),
    "m_caravan1": man("m_caravan1", 0.12),
    "m_caravan2": man("m_caravan2", 0.12),
    "m_caravan3": man("m_caravan3", 0.12),
    "m_search1": man("m_search1", 0.24, 2.4),
    "m_gate": man("m_gate", 0.28, 1.2),
    "m_boy1": man("m_boy1", 0.14),
    "m_boy2": man("m_boy2", 0.20, 0.2),
    "m_boy3": man("m_boy3", 0.20, 0.0),
    "m_boy4": man("m_boy4", 0.20, 1.6),
    "m_steps1": man("m_steps1", 0.18, 1.2),
    "m_steps2": man("m_steps2", 0.18, 1.2),
    "m_beam1": man("m_beam1", 0.10, 2.2),
    "m_beam_shadow": film("m_beam_shadow", 0.95, speed=0.7),
    "m_pyr": man("m_pyr", 0.12),

    # ── The King of Kings (1927) ──
    "k_crowd": film("k_crowd"),
    "k_crowd2": film("k_crowd2"),
    "k_healing": film("k_healing"),
    "k_healed": film("k_healed"),
    "k_disciples": film("k_disciples", 1.0),
    "k_jesus_teach": film("k_jesus_teach", 1.0),
    "k_jesus_face": film("k_jesus_face", 1.1),
    "k_pharisees": film("k_pharisees", 1.0),
    "k_pharisees2": film("k_pharisees2b", 0.35, speed=0.75),
    "k_cross_sky": film("k_cross_sky", 1.4),
    "k_cross_face": film("k_cross_face", 1.0),
    "k_cross_wide": film("k_cross_wide", 1.2),

    # ── Nazaré, Jordão e Judeia (fotocromos e fotos, Library of Congress) ──
    "naz_east": img("naz_east", crop=PC, fx=0.6, fy=0.45, m="lr", amp=0.10),
    "naz_east_in": img("naz_east", crop=PC, fx=0.72, fy=0.38, m="in", zr=(1.02, 1.22)),
    "naz_cana": img("naz_cana", crop=PC, fx=0.55, fy=0.42, m="in"),
    "naz_cana_pan": img("naz_cana", crop=PC, fx=0.5, fy=0.42, m="rl", amp=0.12),
    "naz_well": img("naz_well", crop=PC, fx=0.5, fy=0.5, m="in"),
    "naz_well_d": img("naz_well", crop=(0.30, 0.42, 0.84, 0.94), fx=0.5, fy=0.5, m="lr"),
    "naz_street": img("naz_street", crop=(0.06, 0.18, 0.94, 0.86), fx=0.5, fy=0.62, m="up", gain=1.15),
    "jordan": img("jordan", crop=PC, fx=0.4, fy=0.55, m="lr", amp=0.10),
    "jordan_place": img("jordan_place", crop=PC, fx=0.55, fy=0.5, m="in"),
    "judea_hills": img("judea_hills", crop=(0.05, 0.06, 0.95, 0.90), fx=0.5, fy=0.5, m="rl", amp=0.10, gain=1.25),
    "mt_tempt": img("mt_tempt", crop=(0.10, 0.08, 0.92, 0.90), fx=0.5, fy=0.5, m="in"),
    "title_bg": img("naz_east", crop=PC, fx=0.65, fy=0.40, m="in", zr=(1.05, 1.16), gain=0.62),

    # ── o menino no templo ──
    "boy_doctors": img("boy_doctors", crop=(0.02, 0.03, 0.98, 0.93), fx=0.5, fy=0.45, m="lr", amp=0.08),
    "boy_face": img("boy_doctors", crop=(0.03, 0.06, 0.50, 0.60), fx=0.5, fy=0.45, m="in"),
    "hunt": img("hunt_temple", crop=(0.03, 0.05, 0.99, 0.97), fx=0.6, fy=0.45, m="in", duo=False),
    "hunt_d": img("hunt_temple", crop=(0.52, 0.16, 1.0, 0.86), fx=0.5, fy=0.4, m="up", duo=False),
    "hunt_face": img("hunt_temple", crop=(0.58, 0.18, 0.92, 0.58), fx=0.5, fy=0.4, m="in", duo=False),
    "tissot_found": img("tissot_found", crop=(0.03, 0.18, 0.97, 0.66), fx=0.5, fy=0.45, m="up"),
    "temple_model": img("temple_model", fx=0.5, fy=0.6, m="in"),
    "return_egypt": img("return_egypt", crop=(0.02, 0.04, 0.98, 0.62), fx=0.5, fy=0.45, m="up"),
    "jerusalem_roberts": img("roberts_jerusalem", crop=(0.02, 0.02, 0.98, 0.94), fx=0.5, fy=0.55, m="rl"),

    # ── a oficina ──
    "latour": img("latour", fr=True, duo=False),
    "latour_d": img("latour", crop=(0.05, 0.04, 0.98, 0.46), fx=0.5, fy=0.5, m="in", duo=False, gain=1.1),
    "latour_child": img("latour", crop=(0.52, 0.20, 0.99, 0.46), fx=0.5, fy=0.45, m="in", duo=False, gain=1.1),
    "millais": img("millais", fx=0.5, fy=0.45, m="in", duo=False),
    "millais_d": img("millais", crop=(0.24, 0.18, 0.76, 0.80), fx=0.5, fy=0.4, m="lr", duo=False),
    "lathe_v": vid("lathe_v", 2.0, speed=0.8),
    "lathe2_v": vid("lathe_v", 8.0, speed=0.7),
    "beam": img("beam", crop=(0.0, 0.0, 0.84, 0.84), fx=0.5, fy=0.5, m="lr", amp=0.08),
    "beam_in": img("beam", crop=(0.0, 0.0, 0.84, 0.84), fx=0.62, fy=0.62, m="in", zr=(1.05, 1.24)),

    # ── manuscritos ──
    "codex_page": img("greek_ms", crop=(0.1, 0.1, 0.9, 0.6), m="up"),
    "greek_ms": img("greek_ms", crop=(0.15, 0.30, 0.95, 0.75), m="rl"),
    "greek_ms2_dark": img("greek_ms2", crop=(0.12, 0.10, 0.92, 0.62), m="up", gain=0.5),
    "greek_ms2": img("greek_ms2", crop=(0.12, 0.10, 0.92, 0.62), m="up"),
    "codex_open": img("sinaiticus_open", fy=0.5, m="in", duo=False),
    "john_ms": img("p66", fx=0.5, fy=0.5, m="in", duo=False),
    "torah_scroll": img("torah_scroll", crop=(0.08, 0.04, 0.92, 0.66), m="up"),

    # ── Notovitch e Hemis ──
    "noto_portrait": img("notovitch", fr=True, duo=True),
    "noto_title": img("noto_title", crop=(0.07, 0.06, 0.88, 0.43), fr=True, duo=True),
    "noto_cover": img("noto_cover", crop=(0.055, 0.050, 0.945, 0.37), fx=0.5, fy=0.36, m="in", zr=(1.0, 1.07), duo=False, gain=1.9),
    "noto_march": img("noto_march", crop=(0.20, 0.21, 0.78, 0.735), fr=True, duo=True),
    "noto_march_d": img("noto_march", crop=(0.22, 0.24, 0.76, 0.50), fx=0.5, fy=0.5, m="up", duo=True),
    "noto_carriers": img("noto_carriers", crop=(0.28, 0.27, 0.75, 0.665), fr=True, duo=True),
    "noto_shrine": img("noto_shrine", crop=(0.20, 0.18, 0.82, 0.80), fr=True, duo=True),
    "hemis_engr": img("hemis_engr", crop=(0.205, 0.155, 0.775, 0.825), fr=True, duo=True),
    "hemis_engr_d": img("hemis_engr", crop=(0.21, 0.16, 0.77, 0.50), fx=0.5, fy=0.5, m="down", duo=True),
    "hemis_inscr": img("hemis_inscr", crop=(0.20, 0.155, 0.775, 0.45), fr=True, duo=True),
    "hemis_photo": img("hemis_photo", fx=0.45, fy=0.42, m="lr", amp=0.08, duo=False),
    "hemis_full": img("hemis_full", fx=0.45, fy=0.40, m="in"),
    "hemis_court": img("hemis_court", fx=0.75, fy=0.50, m="in", duo=False),
    "monastery_a": img("monastery_a", fx=0.6, fy=0.45, m="in"),
    "tib_leaf": img("tib_leaf", crop=(0.04, 0.06, 0.95, 0.92), fx=0.5, fy=0.5, m="in", duo=False),
    "tib_leaf2": img("tib_leaf2", crop=(0.05, 0.04, 0.95, 0.50), fx=0.5, fy=0.4, m="lr", duo=False),
    "lama_gilt": img("lama_gilt", fx=0.5, fy=0.5, m="in", duo=False),
    "lama_face": img("lama_gilt", crop=(0.28, 0.20, 0.72, 0.56), fx=0.5, fy=0.42, m="in", zr=(1.05, 1.24), duo=False),
    "monk_paint": img("monk_paint", crop=(0.06, 0.10, 0.94, 0.56), fx=0.5, fy=0.45, m="in", duo=False),
    "camels_v": vid("camels_v", 1.0),

    # ── Inglaterra, Tomé, Caná ──
    "england": img("england", crop=(0.02, 0.05, 0.98, 0.98), fx=0.5, fy=0.5, m="lr", amp=0.10, duo=False, gain=1.25),
    "mill": img("mill", crop=(0.03, 0.03, 0.97, 0.96), fx=0.35, fy=0.45, m="in"),
    "blake_page": img("blake_page", fr=True, duo=False),
    "blake_poem": img("blake_page", crop=(0.03, 0.44, 0.97, 0.93), fr=True, duo=False),
    "blake_portrait": img("blake_portrait", crop=(0.0, 0.04, 1.0, 0.60), fx=0.5, fy=0.4, m="in", duo=False, gain=1.2),
    "clay_birds": img("clay_birds", fr=True, duo=False),
    "clay_birds_d": img("clay_birds", crop=(0.0, 0.0, 1.0, 0.45), fx=0.5, fy=0.5, m="in", duo=False),
    "veronese": img("veronese_cana", fx=0.5, fy=0.55, m="in", duo=False),
    "veronese_d": img("veronese_cana", crop=(0.32, 0.42, 0.68, 0.82), fx=0.5, fy=0.5, m="in", duo=False),
    "cana": img("cana", crop=(0.04, 0.30, 0.96, 0.72), fx=0.5, fy=0.5, m="lr", duo=False),
    "cana_jars": img("cana", crop=(0.20, 0.55, 0.96, 0.95), fx=0.5, fy=0.5, m="rl", duo=False),

    # ── sinagoga ──
    "synagogue": img("synagogue", fx=0.5, fy=0.45, m="in", gain=1.45),
    "tissot_unroll": img("tissot_unroll", fr=True, duo=False),
    "rabbi": img("rabbi", crop=(0.08, 0.06, 0.92, 0.70), fy=0.35, m="in"),

    # ── Séforis e os jugos ──
    "seph_hill": img("seph_hill", crop=(0.0, 0.18, 1.0, 0.92), fx=0.5, fy=0.45, m="in", zr=(1.0, 1.22)),
    "seph_village": img("seph_village", crop=(0.01, 0.02, 0.99, 0.97), fx=0.6, fy=0.5, m="lr"),
    "seph_1859": img("seph_1859", crop=(0.02, 0.05, 0.98, 0.84), fx=0.5, fy=0.5, m="in", duo=True),
    "seph_ruins": img("seph_ruins", fx=0.5, fy=0.55, m="rl"),
    "seph_theatre": img("seph_theatre", fx=0.5, fy=0.45, m="in"),
    "mona_galilee": img("mona_galilee", fx=0.42, fy=0.45, m="in", duo=False),
    "dionysus": img("dionysus", crop=(0.05, 0.05, 0.62, 0.95), fx=0.5, fy=0.5, m="lr", duo=False),
    "justin": img("justin", fr=True, duo=False),
    "yoke_oxen": img("yoke_oxen", crop=(0.03, 0.36, 0.93, 0.82), fx=0.4, fy=0.5, m="in", gain=1.05),
    "yoke_plow": img("yoke_plow", crop=(0.04, 0.32, 0.96, 0.78), fx=0.4, fy=0.5, m="lr"),
    "oxen4": img("oxen4", crop=(0.03, 0.22, 0.97, 0.94), fx=0.55, fy=0.55, m="rl"),
    "oxen4_d": img("oxen4", crop=(0.38, 0.30, 0.86, 0.80), fx=0.5, fy=0.5, m="in"),
    "oxen_photo": img("oxen_photo", crop=(0.05, 0.25, 0.95, 0.88), fx=0.4, fy=0.5, m="lr"),
    "sermon_mount": img("bloch_sermon", crop=(0.0, 0.0, 1.0, 0.62), fx=0.6, fy=0.45, m="in", duo=False),

    # ── José ──
    "joseph_death": img("joseph_death", crop=(0.03, 0.22, 0.97, 0.82), fx=0.45, fy=0.45, m="in"),
    "joseph_death_d": img("joseph_death", crop=(0.05, 0.33, 0.66, 0.62), fx=0.5, fy=0.45, m="in"),
    "mater": img("mater_dolorosa", crop=(0.0, 0.03, 1.0, 0.62), fx=0.5, fy=0.4, m="in", duo=False),

    # ── trinta ──
    "tab_holman": img("tab_holman", fx=0.5, fy=0.5, m="in"),
    "tab_consec": img("tab_consec", crop=(0.03, 0.04, 0.97, 0.96), fx=0.5, fy=0.5, m="lr", duo=False),
    "jos_honor": img("jos_honor", crop=(0.02, 0.10, 0.98, 0.70), fx=0.5, fy=0.45, m="up"),
    "jos_prison": img("jos_prison", crop=(0.04, 0.05, 0.96, 0.92), fx=0.5, fy=0.5, m="in"),
    "david_head": img("david_head", crop=(0.05, 0.10, 0.95, 0.66), fx=0.5, fy=0.5, m="in", duo=False),
    "david_shep": img("david_shep", crop=(0.03, 0.05, 0.97, 0.84), fx=0.35, fy=0.55, m="in"),
    "moses_bush": img("moses_bush", crop=(0.10, 0.42, 0.90, 0.94), fx=0.45, fy=0.55, m="in", duo=False, gain=1.35),

    # ── batismo ──
    "verrocchio": img("verrocchio", crop=(0.02, 0.0, 0.98, 0.56), fx=0.5, fy=0.42, m="in", duo=False),
    "verrocchio_face": img("verrocchio", crop=(0.26, 0.14, 0.80, 0.46), fx=0.45, fy=0.45, m="in", duo=False),
    "verrocchio_dove": img("verrocchio", crop=(0.18, 0.0, 0.86, 0.36), fx=0.5, fy=0.3, m="down", duo=False),
    "bapt_wide": img("bapt_wide", fx=0.55, fy=0.45, m="in", duo=False, gain=1.12),
    "bapt_cranach": img("bapt_cranach", fx=0.5, fy=0.4, m="up", duo=False, gain=1.2),

    # ── tentação ──
    "tempt_engr": img("tempt_engr", crop=(0.03, 0.12, 0.97, 0.58), fx=0.55, fy=0.4, m="in"),
    "tempt_engr_d": img("tempt_engr", crop=(0.48, 0.16, 0.92, 0.38), fx=0.5, fy=0.45, m="in"),
    "tempt_schong": img("tempt_schong", crop=(0.04, 0.10, 0.96, 0.60), fx=0.5, fy=0.45, m="lr"),
    "scheffer": img("scheffer", crop=(0.0, 0.04, 1.0, 0.50), fx=0.5, fy=0.5, m="in", duo=False),
    "scheffer_d": img("scheffer", crop=(0.45, 0.16, 1.0, 0.50), fx=0.5, fy=0.45, m="in", duo=False),
    "tissot_tempt": img("tissot_tempt", fr=True, duo=False),
    "kramskoi": img("kramskoi", crop=(0.0, 0.08, 1.0, 0.86), fx=0.6, fy=0.40, m="in", zr=(1.0, 1.24), duo=False),

    # ── hoje ──
    "sadman_v": vid("sadman_v", 4.0),
    "sadman2_v": vid("sadman_v", 10.5),
    "window_v": vid("windowsil_v", 1.0),
    "window2_v": vid("windowsil_v", 9.0),
    "bread_v": vid("knead_v", 1.5),
    "bread2_v": vid("dough_v", 0.5),
    "flour_v": vid("flour_v", 0.3),
    "church_v": vid("pew_v", 1.0),
    "candle2_v": vid("candle_v", 8.0),
    "bible3_v": vid("bible_v", 9.0),
    "fire_v": vid("fire_v", 1.0),
    "campfire_v": vid("campfire_v", 5.0),
    "rays2_v": vid("sky_rays_v", 8.0),
    "three_crosses": img("three_crosses", crop=(0.03, 0.04, 0.97, 0.80), fx=0.55, fy=0.45, m="in"),
    "mother_v": vid("mother_v", 3.0),
    "city3_v": vid("city_night_v", 13.0),
    "city2_v": vid("city_night_v", 22.0),
    "field2_v": vid("field_v", 11.0),
    "rain2_v": vid("rain_v", 3.0, gain=1.5),
    "rain_v": vid("rain_v", 0.0, gain=1.5),
    "stars_v": vid("stars_v", 0.0, gain=1.35),
    "endscreen_bg": img("naz_cana", crop=PC, fx=0.5, fy=0.42, m="in", zr=(1.02, 1.16), gain=0.5),
}

VIDEO_KEYS = ["bible2_v", "bible_v", "candle_v", "city_night_v", "clouds_v", "desert_v", "embers_v", "field_v", "sea_v",
              "sky_rays_v", "stars_v", "storm_v", "rain_v", "hourglass_v", "river_v", "stream_v", "plateau_v",
              "arid_v", "arid2_v", "desplat_v"]
for _k in VIDEO_KEYS:
    A.setdefault(_k, dict(f=f"vid/{_k}.mp4"))


def get(key):
    if key not in A:
        raise KeyError(f"asset sem mapeamento: {key}")
    return A[key]
