"""Chave de cena (usada em script.py) → arquivo + enquadramento. `python3 assets.py` lista as chaves sem imagem.

f     caminho relativo a /root/so (img/*.jpg, vid/*.mp4 ou vid/film/*.mp4)
crop  recorte fracionário (x0, y0, x1, y1); at(nome, cx, cy, w) calcula um recorte 16:9 centrado em cx, cy
fx,fy ponto de foco do Ken Burns; m movimento: in / out / lr / rl / up / down; zr faixa de zoom; amp amplitude
fr    True → "quadro emoldurado"; duo força (True) ou proíbe (False) o duotone; vcrop recorte do vídeo; gain brilho
film  True → filme mudo, no máximo 2,8 s na tela (render.FILM_MAX)
"""
import functools
import os

WORK = os.environ.get("G6", "/root/so")


@functools.lru_cache(None)
def _size(name):
    from PIL import Image
    with Image.open(f"{WORK}/img/{name}.jpg") as im:
        return im.size


def film(name, ss=0.0, y=0.10, **kw):
    """filme 4:3: recorta uma faixa 16:9 que começa na altura y"""
    d = dict(f=f"vid/film/{name}.mp4", film=True, speed=0.85, ss=ss, vcrop=(0.02, y, 0.98, y + 0.72))
    d.update(kw)
    return d


def img(name, **kw):
    return dict(f=f"img/{name}.jpg", **kw)


def at(name, cx, cy, w, **kw):
    """recorte 16:9 de largura w (fração) centrado em (cx, cy), sem sair da imagem"""
    iw, ih = _size(name)
    h = w * iw * 9 / 16 / ih
    if h > 1:
        w, h = w / h, 1.0
    x0, y0 = min(max(cx - w / 2, 0), 1 - w), min(max(cy - h / 2, 0), 1 - h)
    kw.setdefault("fx", 0.5)
    kw.setdefault("fy", 0.5)
    return dict(f=f"img/{name}.jpg", crop=(x0, y0, x0 + w, y0 + h), **kw)


def vid(name, **kw):
    return dict(f=f"vid/{name}.mp4", **kw)


AI = dict(desat=0.0, blur=0.01)
A = {
    # ── cenas de IA geradas pelo Gustavo (ia/) ──
    "ai_old_face": at("ai_old_face", 0.5, 0.5, 1.0, fx=0.46, fy=0.40, m="in", zr=(1.0, 1.14), **AI),
    "ai_old_face2": at("ai_old_face", 0.5, 0.5, 1.0, fx=0.46, fy=0.36, m="in", zr=(1.02, 1.12), **AI),
    "ai_old_eyes": at("ai_old_face", 0.52, 0.34, 0.50, m="in", zr=(1.0, 1.12), **AI),
    "ai_old_ear": at("ai_old_face", 0.23, 0.44, 0.40, fx=0.50, m="in", zr=(1.0, 1.20), **AI),
    "ai_old_king": at("ai_old_king", 0.5, 0.5, 1.0, fx=0.66, fy=0.48, m="in", zr=(1.0, 1.24), **AI),
    "ai_old_king_mid": at("ai_old_king", 0.71, 0.50, 0.50, fx=0.55, m="in", zr=(1.0, 1.12), **AI),
    "ai_hall": at("ai_old_king", 0.5, 0.5, 1.0, fx=0.60, fy=0.48, m="out", zr=(1.0, 1.24), **AI),
    "ai_lamp": at("ai_old_king", 0.62, 0.52, 0.34, m="in", zr=(1.0, 1.14), **AI),
    "ai_young_face": at("ai_young_face", 0.5, 0.5, 1.0, fx=0.60, fy=0.42, m="in", zr=(1.0, 1.15), **AI),
    "ai_young_eyes": at("ai_young_face", 0.60, 0.32, 0.46, m="in", zr=(1.0, 1.12), **AI),
    "ai_young_ear": at("ai_young_face", 0.66, 0.56, 0.38, m="in", zr=(1.0, 1.18), **AI),
    "ai_king_writing": at("ai_king_writing", 0.5, 0.48, 0.96, fx=0.48, fy=0.52, m="in", zr=(1.0, 1.16), **AI),
    "ai_pen": at("ai_king_writing", 0.53, 0.52, 0.46, m="lr", amp=0.05, zr=(1.0, 1.12), **AI),
    "ai_blank_scroll": at("ai_blank_scroll", 0.45, 0.46, 0.88, m="in", zr=(1.0, 1.16), fx=0.42, fy=0.55, **AI),
    "ai_blank_pen": at("ai_blank_scroll", 0.46, 0.53, 0.42, m="rl", amp=0.05, zr=(1.0, 1.12), **AI),
    "ai_hill_dusk": at("ai_hill_dusk", 0.5, 0.5, 1.0, fx=0.52, fy=0.42, m="in", zr=(1.0, 1.13), **AI),
    "ai_altar": at("ai_hill_dusk", 0.72, 0.47, 0.42, m="in", zr=(1.0, 1.18), **AI),
    "ai_temple_dusk": at("ai_hill_dusk", 0.27, 0.39, 0.46, m="lr", amp=0.05, zr=(1.0, 1.14), **AI),
    "ai_hill_night": at("ai_hill_night", 0.5, 0.5, 1.0, fx=0.50, fy=0.50, m="in", zr=(1.0, 1.14), gain=1.12, **AI),
    "ai_hill_night2": at("ai_hill_night", 0.5, 0.5, 1.0, fx=0.52, fy=0.46, m="in", zr=(1.0, 1.13), gain=1.12, **AI),
    "ai_garden_man": at("ai_hill_night", 0.65, 0.76, 0.46, m="in", zr=(1.0, 1.16), gain=1.12, **AI),
    "ai_temple_night": at("ai_hill_night", 0.24, 0.34, 0.48, m="rl", amp=0.05, zr=(1.0, 1.14), gain=1.15, **AI),
    "door_light": img("door_light", m="in", fx=0.5, fy=0.48, zr=(1.0, 1.20), desat=0.0, duo=False),
    # ── cinema mudo: Cabiria (1914), Intolerance (1916), The Ten Commandments (1923), Ben-Hur (1925), King of Kings (1927) ──
    "f_moloch_face": film("f_moloch_idol", 0.4, 0.04),
    "f_moloch_fire": film("f_moloch_fire", 2.5, 0.0),
    "f_moloch_crowd": film("f_moloch_crowd", 0.2, 0.10),
    "f_altar_fire": film("f_altar_fire", 1.6, 0.20),
    "f_couch": film("i_couch", 0.9, 0.12),
    "f_feast": film("i_feast", 0.0, 0.14, speed=0.70),
    "f_incense": film("i_incense", 1.0, 0.14),
    "f_tiny": film("t_tiny", 1.6, 0.14, gain=1.35),
    "f_chariots": film("t_chariot", 1.6, 0.20),
    "f_chariot1": film("t_chariot1", 0.3, 0.14),
    "f_leave": film("t_leave", 0.8, 0.16),
    "f_leave2": film("t_leave2", 0.2, 0.06),
    "f_slaves": film("t_slaves", 0.8, 0.12),
    "f_slaves2": film("t_slaves2", 0.3, 0.14),
    "f_court": film("b_court", 0.95, 0.14),
    "f_soldiers": film("b_soldiers", 2.4, 0.22),
    "f_guards": film("b_guards", 0.3, 0.06),
    "f_exit": film("b_exit", 0.6, 0.16, gain=1.15),
    "k_jesus_teach": film("k_jesus_teach", 0.5, 0.04),
    "k_jesus_face": film("k_jesus_face", 0.4, 0.04),
    "k_crowd": film("k_crowd", 0.3, 0.08),
    "k_cross_wide": film("k_cross_wide", 0.4, 0.08),
    "k_cross_face": film("k_cross_face", 0.3, 0.04),
    # ── julgamento das duas mães ──
    "judg_dore": at("dore_037", 0.52, 0.42, 0.94, fx=0.55, fy=0.45, duo=True),
    "judg_baby": at("dore_037", 0.44, 0.72, 0.62, duo=True, m="in"),
    "judg_lean": at("dore_037", 0.44, 0.20, 0.66, duo=True, m="in"),
    "judg_poussin": at("judg_bramer", 0.60, 0.50, 0.72, gain=1.7, m="in"),
    "judg_rembr": at("judg_rembr", 0.68, 0.38, 0.56, m="lr"),
    "judg_women": at("judg_rembr", 0.30, 0.62, 0.52, m="in"),
    "judg_kneel": at("judg_rubens", 0.56, 0.62, 0.56, m="in"),
    "judg_rubens": at("judg_rubens", 0.50, 0.36, 0.92, m="in"),
    "judg_rubens2": at("judg_rubens", 0.28, 0.30, 0.46, m="in"),
    "judg_king": at("judg_wide", 0.50, 0.24, 0.52, m="in"),
    "judg_mother": at("judg_wide", 0.60, 0.70, 0.62, m="lr"),
    "judg_elders": at("judg_wide", 0.80, 0.30, 0.38, m="rl"),
    # ── Salomão ──
    "dore_solomon": at("dore_036", 0.50, 0.44, 0.92, duo=True, m="in"),
    "dore_solomon2": at("dore_036", 0.32, 0.62, 0.62, duo=True, m="lr"),
    "sol_glass": at("sol_glass", 0.50, 0.42, 0.62, m="in"),
    "sol_initial": at("sol_initial", 0.44, 0.36, 0.70, fy=0.42, m="in"),
    "throne_print": at("throne_print", 0.50, 0.40, 0.80, m="in"),
    "throne_print2": at("throne_print", 0.32, 0.72, 0.62, m="lr"),
    "david_head": at("david_head", 0.50, 0.38, 0.96, m="in"),
    "david_mourn": at("dore_035", 0.48, 0.38, 0.74, duo=True, m="in"),
    "david_prayer": at("david_prayer", 0.48, 0.47, 0.46, m="in"),
    "nathan_david": at("nathan_remb", 0.50, 0.50, 0.90, m="in"),
    "ruth_field": at("dore_029", 0.52, 0.36, 0.94, duo=True, m="in"),
    "ruth_face": at("dore_029", 0.58, 0.66, 0.60, duo=True, m="in"),
    # ── templo, sabá, reino ──
    "temple_ded": at("temple_color", 0.50, 0.55, 0.78, m="lr"),
    "temple_court": at("temple_w3", 0.50, 0.42, 0.88, m="in"),
    "temple_inner": at("temple_w5", 0.50, 0.50, 0.78, m="in"),
    "temple_ark": at("temple_w1", 0.50, 0.56, 0.70, m="in"),
    "temple_aerial": at("temple_aerial", 0.48, 0.36, 0.72, m="in"),
    "temple_build": at("temple_build", 0.40, 0.40, 0.84, m="in"),
    "temple_build2": at("temple_build", 0.62, 0.32, 0.62, m="rl"),
    "temple_burn": at("hayez_temple", 0.50, 0.50, 0.94, m="in"),
    "sheba_panel": at("sheba_panel", 0.62, 0.50, 0.50, m="rl", amp=0.05),
    "sheba_panel2": at("sheba_panel", 0.34, 0.50, 0.50, m="lr", amp=0.05),
    "sheba_print9": at("sheba_print9", 0.66, 0.36, 0.62, m="in"),
    "sheba_camel": at("sheba_camel", 0.42, 0.40, 0.80, m="up"),
    "chariot_egypt": at("chariot_egypt", 0.42, 0.50, 0.82, m="rl"),
    "cedars_dore": at("dore_038", 0.50, 0.62, 0.90, duo=True, m="in", gain=1.35),
    "cedars_photo": at("cedars_photo", 0.52, 0.44, 0.76, m="up"),
    "map_tribes": at("map_tribes", 0.50, 0.55, 0.52, m="in"),
    "map_tribes2": at("map_tribes", 0.47, 0.62, 0.34, m="up"),
    # ── ídolos ──
    "idol_leyden": at("idol_leyden", 0.62, 0.48, 0.74, m="in"),
    "idolatry_1": at("idol_master", 0.52, 0.30, 0.84, m="in"),
    "idolatry_2": at("idol_cma", 0.52, 0.28, 0.92, m="in"),
    "idol_worship": at("idol_worship0", 0.58, 0.46, 0.80, m="lr", gain=1.45),
    "josiah": at("josiah", 0.53, 0.46, 0.58, m="in"),
    "josiah2": at("josiah", 0.44, 0.58, 0.36, m="lr"),
    "josiah3": at("josiah", 0.67, 0.42, 0.34, m="in"),
    # ── manuscritos ──
    "torah_macro": at("isaiah_scroll", 0.50, 0.30, 0.84, m="rl", gain=0.86),
    "isaiah_scroll": at("isaiah_scroll", 0.52, 0.72, 0.84, m="up", gain=0.86),
    "torah_scroll": at("torah_scroll", 0.44, 0.38, 0.72, m="in"),
    "aleppo": at("aleppo_codex", 0.26, 0.40, 0.42, m="in", gain=0.9),
    "heb_bible": at("heb_bible", 0.50, 0.50, 0.86, m="in"),
    "heb_bible2": at("heb_bible", 0.66, 0.48, 0.30, m="in"),
    "scribe": at("scribe", 0.62, 0.42, 0.70, m="in"),
    "scribe2": at("scribe", 0.34, 0.56, 0.52, m="lr"),
    # ── lugares ──
    "gibeon": at("gibeon", 0.53, 0.42, 0.80, m="in"),
    "olives_old": at("olives_photo", 0.52, 0.44, 0.88, m="in"),
    "olives_night": at("olives_photo", 0.52, 0.44, 0.88, m="in", gain=0.62),
    "jerusalem_roberts": at("roberts_jerusalem", 0.50, 0.52, 0.88, m="in"),
    "kidron_photo": at("kidron_photo2", 0.50, 0.48, 0.88, m="lr"),
    "kidron_old": at("kidron_old", 0.50, 0.52, 0.84, m="lr", gain=1.15),
    "olive_tree": at("olive_tree", 0.62, 0.42, 0.66, m="in"),
    "olive_tree2": at("olive_tree2", 0.48, 0.62, 0.88, m="in"),
    "garden_paint": at("paradise_garden", 0.50, 0.50, 0.94, m="in"),
    # ── Jesus ──
    "entry_dore": at("dore_069", 0.50, 0.46, 0.94, duo=True, m="in"),
    "entry_dore2": at("dore_069", 0.46, 0.44, 0.60, duo=True, m="in"),
    "geth_close": at("dore_083", 0.67, 0.62, 0.62, duo=True, m="in", gain=1.35),
    "geth_angel": at("dore_083", 0.50, 0.66, 0.96, duo=True, fy=0.40, m="in", gain=1.35),
    "geth_far": at("dore_084", 0.51, 0.58, 0.92, duo=True, m="in", gain=1.5),
    "transf2": at("transf2", 0.50, 0.24, 0.94, m="in"),
    "transf_face": at("transf_print", 0.52, 0.17, 0.62, m="in"),
    "transfiguration": at("transf_print", 0.50, 0.26, 0.92, m="in"),
    "isaiah_dore": at("dore_044", 0.52, 0.38, 0.92, duo=True, m="in", gain=1.15),
    "cradle": at("cradle", 0.58, 0.42, 0.66, m="in"),
    "cradle2": at("cradle", 0.66, 0.44, 0.46, m="in"),
    "crucifixion": at("crucifixion", 0.50, 0.26, 0.96, m="in"),
    "prophet_dore": at("dore_035", 0.47, 0.345, 0.50, duo=True, m="in"),
    # ── b-roll livre (Mixkit Free License e Pexels) ──
    "dark_v": vid("smoke_v"), "smoke2_v": vid("smoke2_v"), "fabric_v": vid("fabric_v", gain=0.9), "flame_v": vid("flame_v"),
    "gold_v": vid("gold_v"), "gold2_v": vid("gold_v", ss=4.0), "ingot_v": vid("ingot_v", gain=0.85), "table_v": vid("table_v"),
    "friends_v": vid("friends_v"), "friends2_v": vid("friends_v", ss=6.5), "library_v": vid("library3_v", gain=0.85), "page_v": vid("page_v"),
    "babykiss_v": vid("babykiss_v"), "baby_v": vid("baby_v"), "altarpray_v": vid("altarpray_v"), "reflect_v": vid("reflect_v", ss=8.6, vcrop=(0, 0.13, 1, 0.45)),
    "sunset_v": vid("sunset_v"), "window_v": vid("windowsil_v"), "window2_v": vid("windowsil_v", ss=6.0), "church_v": vid("pew_v"),
    "city_night_v": vid("city_night_v"), "bible_v": vid("bible_v"), "sky_rays_v": vid("sky_rays_v"), "rays2_v": vid("sky_rays_v", ss=5.0),
    "storm_v": vid("storm_v"), "candle_v": vid("candle_v"),
    "desert_v": vid("arid_v"),
    "night_sky": img("night_sky", fx=0.5, fy=0.5, m="in", zr=(1.0, 1.10), desat=0.0, duo=False, blur=0.01),
    # ── fundos ──
    "title_bg": at("ai_hill_dusk", 0.5, 0.5, 1.0, fx=0.52, fy=0.42, m="in", zr=(1.06, 1.18), gain=0.62, **AI),
    "endscreen_bg": at("ai_hill_night", 0.5, 0.5, 1.0, fx=0.5, fy=0.42, m="in", zr=(1.02, 1.14), gain=0.60, **AI),
}


def get(key):
    return A[key]


if __name__ == "__main__":
    import script
    need = {k_ for b_ in script.B for k_ in b_["v"]}
    print("sem imagem:", sorted(need - set(A)))
    print("sem uso:", sorted(set(A) - need))
    print("arquivos ausentes:", sorted({a["f"] for a in A.values() if not os.path.exists(os.path.join(WORK, a["f"]))}))
