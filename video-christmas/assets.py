"""Chave de cena (usada em script.py) → arquivo + enquadramento. `python3 assets.py` lista o que falta.

f     caminho relativo a /root/xm (img/*.jpg, vid/*.mp4 ou vid/film/*.mp4)
crop  recorte fracionário (x0, y0, x1, y1); at(nome, cx, cy, w) calcula um recorte 16:9 centrado em cx, cy
fx,fy ponto de foco do Ken Burns; m movimento: in / out / lr / rl / up / down; zr faixa de zoom; amp amplitude
fr    True → "quadro emoldurado"; duo força (True) ou proíbe (False) o duotone; vcrop recorte do vídeo; gain brilho
film  True → filme mudo, no máximo 2,8 s na tela (render.FILM_MAX)
d3    câmera em profundidade (2,5D); px partículas (snow, dust, embers, rain)

Uma chave pode ter VÁRIOS enquadramentos (lista): a cada vez que ela volta no vídeo, usa o próximo.
Cenas ai_*: se existir img/<chave>.jpg (imagem de IA do Gustavo) usa ela; senão, usa a arte de reserva.
"""
import functools
import os

WORK = os.environ.get("G6", "/root/xm")


@functools.lru_cache(None)
def _size(name):
    from PIL import Image
    with Image.open(f"{WORK}/img/{name}.jpg") as im:
        return im.size


def film(name, ss=0.0, y=0.12, **kw):
    """filme 4:3: recorta uma faixa 16:9 que começa na altura y"""
    d = dict(f=f"vid/film/{name}.mp4", film=True, speed=0.85, ss=ss, vcrop=(0.03, y, 0.97, y + 0.705))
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


def raw(name, **kw):
    return vid("raw/" + name, **kw)


P3 = dict(d3=0.7, duo=False)          # pintura com profundidade
G = dict(d3=0.55, duo=True)           # gravura com profundidade


def ai(key, frames, fallback, **kw):
    """imagem de IA (com vários enquadramentos) ou a arte de reserva"""
    src = kw.pop("src", key)
    if os.path.exists(f"{WORK}/img/{src}.jpg"):
        base = dict(d3=1.0, duo=False, desat=0.04)
        base.update(kw)
        return [at(src, cx, cy, w, **{**base, **k}) for cx, cy, w, k in frames]
    return fallback


I_, O_, L_, R_, U_ = (dict(m=x) for x in ("in", "out", "lr", "rl", "up"))

A = {
    # ══════════ cenas de IA (com reserva) ══════════
    "ai_bethlehem": ai("ai_bethlehem", [(.5, .42, .92, I_), (.5, .40, .70, L_), (.5, .5, 1, O_)], [
        at("ai_hill_night", .5, .5, 1, m="in", px="dust", d3=1.0), at("arrival_beth", .5, .52, .9, m="lr", **P3),
        raw("stars2"), at("beth_gen", .5, .5, .86, m="in", gain=.72, d3=.6), at("ai_hill_night", .42, .5, .72, m="rl", d3=1.0),
        raw("starsdes")], src="ai_bethlehem" if os.path.exists(f"{WORK}/img/ai_bethlehem.jpg") else "ai_road", px="dust"),
    "ai_birth": ai("ai_birth", [(.5, .5, 1, I_), (.5, .55, .62, I_), (.5, .5, .85, O_), (.45, .5, .7, L_)], [
        at("shep_night", .56, .72, .86, m="in", **P3), film("m_birth", 0.6, .10), at("nativity", .55, .5, .8, m="in", **P3),
        at("cradle", .54, .40, .70, m="in", d3=.6), at("nativity_david", .5, .72, .82, m="in", **P3), at("shep_night", .55, .72, .60, m="out", **P3), at("shep_dark", .36, .62, .60, m="in", **P3)], px="dust"),
    "ai_manger": ai("ai_manger", [(.5, .5, 1, I_), (.5, .58, .60, I_), (.5, .5, .85, L_)], [
        at("shep_night", .58, .80, .62, m="in", **P3), at("nativity_cma", .5, .80, .80, m="in", **P3), at("shep_night", .55, .80, .46, m="in", **P3),
        at("nativity", .46, .62, .50, m="in", **P3)], px="dust"),
    "ai_manger_shadow": ai("ai_manger_shadow", [(.55, .40, .74, O_)], [at("cross_dark", .5, .30, .96, m="out", d3=.7)], src="ai_manger"),
    "ai_baby_hand": ai("ai_baby_hand", [(.5, .5, .96, I_), (.5, .5, .70, I_), (.5, .5, .84, O_)], [
        at("cradle", .66, .44, .40, m="in", d3=.6), vid("babykiss_v"), at("shep_night", .55, .80, .40, m="in", **P3), vid("baby_v"), at("nativity", .46, .62, .38, m="in", **P3), vid("babykiss_v", ss=4.0)], px="dust"),
    "ai_nail_hand": ai("ai_nail_hand", [(.5, .5, 1, I_), (.5, .5, .66, I_)], [
        at("cross_dark", .22, .13, .52, m="in", d3=.7, gain=1.15), at("nail4", .5, .5, .86, m="in", keyw=True, duo=False)], desat=.12),
    "ai_scar_hand": ai("ai_scar_hand", [(.5, .5, 1, I_), (.5, .5, .66, I_), (.5, .5, .8, O_)], [
        at("caravaggio_thomas", .42, .58, .46, m="in", d3=.8, duo=False), at("caravaggio_thomas", .48, .385, .48, m="in", d3=.8, duo=False),
        at("caravaggio_thomas", .42, .50, .66, m="out", d3=.8, duo=False), at("emmaus_cma", .36, .52, .60, m="in", gain=1.2, **P3)], px="dust"),
    "ai_crosses": ai("ai_crosses", [(.5, .5, 1, I_), (.5, .42, .66, I_), (.5, .5, .9, O_), (.42, .45, .7, L_)], [
        at("three_crosses2", .5, .42, .90, m="in", d3=.6, duo=True), at("cross_dark", .5, .27, .96, m="in", d3=.8, duo=False),
        at("three_crosses", .52, .36, .66, m="in", d3=.6, duo=True), at("crucifixion_crowd", .5, .02, .96, m="in", d3=.6, desat=.45),
        raw("cross_s", desat=.35), at("crucifixion2", .5, .17, 1, m="in", d3=.6, desat=.3, fy=.12)], desat=.10),
    "ai_dawn": ai("ai_dawn", [(.5, .5, 1, I_), (.5, .5, .72, I_), (.5, .5, .9, O_)], [
        raw("sunsnow"), film("k_tomb_dawn", 1.2, color=True), vid("sky_rays_v"), at("resurrection_dark", .5, .225, 1, m="lr", d3=.6, gain=1.25)], px="dust"),
    "ai_mary_light": ai("ai_mary_light", [(.5, .5, 1, I_), (.5, .45, .66, I_), (.5, .5, .86, O_)], [
        at("annun_dark", .52, .36, .92, m="in", gain=1.12, **P3), film("m_annun", 0.6, .26), at("annun_dark", .60, .52, .66, m="up", gain=1.15, **P3)], px="dust"),
    "ai_mary_face": ai("ai_mary_face", [(.5, .5, 1, I_), (.5, .42, .66, I_), (.5, .5, .84, O_), (.5, .45, .74, R_)], [
        at("annun_dark", .60, .47, .52, m="in", gain=1.18, **P3), at("annun_cma", .66, .46, .44, m="in", gain=1.1, **P3),
        at("mater_dolorosa", .52, .38, .84, m="in", **P3), at("annun_memling", .66, .32, .56, m="in", **P3), at("nativity_cma", .72, .50, .56, m="in", **P3)]),
    "ai_isaiah_star": ai("ai_isaiah_star", [(.5, .5, 1, I_), (.5, .42, .70, L_), (.5, .5, .86, O_)], [
        raw("starsdes"), at("dore_044", .52, .42, .92, m="in", gain=1.15, **G), raw("milky"), at("ai_hill_night", .36, .42, .66, m="in", d3=1.0),
        at("blake_stars", .5, .50, .66, m="in", duo=True)], px="dust"),
    "ai_isaiah_write": ai("ai_isaiah_write", [(.5, .5, 1, I_), (.5, .55, .62, I_), (.5, .5, .86, L_)], [
        at("isaiah_glass", .50, .40, .72, m="in", duo=False), at("isaiah_glass", .54, .36, .56, m="lr", duo=False), at("isaiah_print", .5, .32, .86, m="in", **G),
        at("isaiah_glass", .46, .34, .50, m="in", duo=False), at("scribe", .62, .42, .70, m="in", d3=.6)], px="dust"),
    "ai_monk": ai("ai_monk", [(.5, .5, 1, I_), (.5, .5, .86, L_), (.5, .5, .92, O_)], [
        at("ms_chron", .50, .48, .60, m="in"), at("byz_open", .60, .48, .60, m="in"), raw("candle1"), at("cal_ms2", .40, .33, .62, m="up"), raw("candle3")], px="dust"),
    "ai_monk_face": ai("ai_monk_face", [(.5, .36, .52, I_), (.5, .38, .60, O_)], [
        raw("candle3"), vid("candle_v"), raw("candle1")], src="ai_monk"),
    "ai_monk_hand": ai("ai_monk_hand", [(.5, .5, 1, I_), (.5, .5, .66, L_), (.5, .5, .84, O_)], [
        at("ms_latin", .36, .34, .46, m="up"), at("cal_ms", .40, .30, .56, m="in"), at("latin_bible", .5, .28, .80, m="up"), at("ms_chron", .46, .34, .36, m="in"),
        at("byz_open", .30, .50, .34, m="up")], px="dust"),
    "ai_thorns": ai("ai_thorns", [(.5, .5, 1, I_), (.5, .45, .66, I_)], [
        at("ecce_head", .5, .46, .92, m="in", d3=.6, duo=False), at("carry_greco", .40, .22, .80, m="in", **P3)], desat=.12),
    "ai_linen": ai("ai_linen", [(.5, .5, 1, I_), (.5, .5, .68, L_)], [
        vid("fabric_v", desat=.95, gain=1.25), at("entomb_cma", .5, .52, .92, m="in", **P3), at("lamentation_paint", .52, .60, .72, m="lr", **P3),
        vid("fabric_v", ss=5.0, desat=.95, gain=1.25)], px="dust"),
    "ai_shepherds": ai("ai_shepherds", [(.5, .5, 1, I_), (.5, .5, .72, L_), (.5, .4, .84, O_)], [
        at("shep_blue", .5, .5, .84, m="in", d3=.6, duo=False), at("shep_night", .66, .56, .60, m="in", **P3), film("m_shep", 1.0, .10)], px="dust"),
    "ai_road": ai("ai_road", [(.5, .5, 1, I_), (.5, .5, .75, L_)], [
        film("c_flight", 0.6, .16), at("flight_rest2", .5, .5, .92, m="lr", **P3), film("m_road_far", 0.6, .24)], px="dust"),
    "ai_door": ai("ai_door", [(.5, .5, 1, I_), (.5, .48, .66, I_)], [
        film("m_crowd", 0.6, .14), img("door_light", m="in", zr=(1.0, 1.20), duo=False)]),
    "ai_synagogue": ai("ai_synagogue", [(.5, .5, 1, I_), (.5, .5, .66, I_), (.5, .5, .84, O_)], [
        at("synagogue", .5, .56, .84, m="in", gain=1.5, d3=.6), at("tissot_unroll", .5, .58, .90, m="up", d3=.5), at("synagogue", .5, .50, .56, m="in", gain=1.5, d3=.6)], px="dust"),
    "ai_bread": ai("ai_bread", [(.5, .5, 1, I_), (.5, .5, .66, I_), (.5, .5, .84, O_)], [
        at("emmaus_vel", .40, .62, .62, m="in", **P3), at("emmaus_cma", .38, .55, .66, m="in", gain=1.2, **P3), at("emmaus_vel", .50, .55, .84, m="lr", **P3)], px="dust"),
    "ai_magi": ai("ai_magi", [(.5, .5, 1, I_), (.5, .42, .7, L_)], [
        film("c_caravan", 0.0, .16), at("magi_david", .5, .52, .90, m="up", **P3)], px="dust"),
    "ai_burning": ai("ai_burning", [(.5, .5, 1, I_), (.5, .5, .72, L_), (.5, .5, .88, O_)], [
        vid("fire_v"), vid("embers_v"), vid("campfire_v"), at("latin_bible", .5, .30, .74, m="in", px="embers", gain=.8)], px="embers"),
    "ai_burning_fire": ai("ai_burning_fire", [(.5, .62, .55, I_), (.42, .6, .6, L_)], [vid("flame_v"), vid("fire_v", ss=5.0)], src="ai_burning", px="embers"),
    "ai_alone": ai("ai_alone", [(.5, .5, 1, I_), (.5, .5, .66, I_), (.5, .5, .84, O_), (.45, .5, .74, L_)], [
        raw("window"), raw("window2"), raw("window", ss=5.0), raw("window2", ss=5.0)], px="snow"),
    "ai_joseph": ai("ai_joseph", [(.5, .5, 1, I_), (.5, .45, .66, I_), (.5, .5, .84, O_)], [
        at("latour", .5, .22, 1, m="in", gain=1.1, d3=.7, duo=False), at("latour", .64, .19, .66, m="in", gain=1.1, d3=.7, duo=False), at("joseph_dream", .50, .46, .86, m="in", duo=True)], px="dust"),
    # ══════════ Antigo Testamento ══════════
    "paradise": at("eden_cole", .5, .55, .94, m="in", **P3),
    "eden_cole": at("paradise_garden", .5, .55, .72, m="rl", duo=False),
    "expulsion": [at("cole_expulsion", .5, .55, .96, m="lr", **P3), at("expulsion_dark", .5, .37, .84, m="in", **P3), at("cole_expulsion", .40, .55, .60, m="in", **P3),
                  at("cole_expulsion", .72, .5, .54, m="rl", **P3)],
    "expulsion_dark": at("expulsion_dark", .50, .26, .92, m="in", **P3),
    "cain_abel": at("cain_abel", .5, .32, 1, m="in", gain=1.1, **G),
    "cranach_eden": at("cranach", .55, .16, .84, m="in", duo=False),
    "blake_eden": at("dore_fall", .5, .42, .94, m="in", d3=.5),
    "dore_fall": [at("cole_expulsion", .76, .58, .46, m="in", **P3), at("cranach", .60, .12, .56, m="in", duo=False), at("eden_cole", .5, .55, .80, m="lr", **P3)],
    "abraham_stars": at("abraham_covenant", .32, .46, .60, m="in", d3=.4),
    "abraham_angels": at("abraham_angels", .52, .45, .90, m="in", **P3),
    "isaac_paint": [at("isaac_piazz", .52, .30, .72, m="in", **P3), at("isaac_piazz", .45, .26, .52, m="lr", **P3)],
    "isaac_rembr": at("isaac_remb", .52, .55, .80, m="in", **G),
    "isaac_close": [at("isaac_sarto", .60, .17, .86, m="in", **P3), at("isaac_remb", .56, .52, .52, m="in", **G)],
    "passover_door": [at("passover_plaque", .5, .42, .92, m="in", duo=False), at("passover_plaque", .40, .35, .58, m="lr", duo=False), at("passover_plaque", .62, .40, .56, m="in", duo=False),
                      img("door_light", m="in", zr=(1.0, 1.20), duo=False), img("door_light", m="in", zr=(1.18, 1.40), duo=False, fy=.42)],
    "passover_paint": at("passover_plaque", .64, .46, .50, m="up", duo=False),
    "david_head": at("david_head", .5, .46, .92, m="in", d3=.5),
    "david_play": [at("david_ms", .52, .52, .56, m="in", duo=False), at("david_prayer", .48, .47, .46, m="in")],
    "torah_macro": [at("isaiah_scroll", .5, .30, .84, m="rl", gain=.86), at("isaiah_scroll", .52, .50, .56, m="up", gain=.86)],
    "torah_scroll": at("torah_scroll", .44, .38, .72, m="in"),
    "bethlehem_old": at("beth_market", .5, .52, .86, m="in", d3=.6),
    "map_judea": [at("map_tribes", .47, .60, .36, m="in"), at("map_tribes", .49, .52, .52, m="up"), at("map_tribes", .47, .56, .42, m="in")],
    "scribe": at("scribe", .62, .42, .70, m="in", d3=.6),
    "jerusalem_old": [at("roberts_jerusalem", .5, .52, .88, m="in", d3=.5), at("jer_gen", .5, .5, .86, m="lr", d3=.5)],
    "dore_isaiah": [at("dore_044", .52, .38, .92, m="in", gain=1.15, **G), at("dore_044", .52, .30, .56, m="in", gain=1.2, **G)],
    "isaiah_vision": vid("sky_rays_v"), "isaiah_lips": raw("candlegirl"), "isaiah_coal": vid("flame_v", ss=2.0), "embers_v": vid("embers_v", ss=3.0),
    "assyrian": at("assyrian", .5, .30, .94, m="up"), "army_engr": at("army_print", .5, .46, .84, m="lr", **G),
    "ahaz_king": at("assyrian", .60, .16, .66, m="in"),
    "isaiah_scroll": [at("isaiah_scroll", .52, .72, .84, m="up", gain=.86), at("isaiah_scroll", .5, .40, .70, m="in", gain=.86), at("isaiah_scroll", .5, .20, .60, m="rl", gain=.86),
                      at("isaiah_scroll", .45, .60, .52, m="lr", gain=.86), at("isaiah_scroll", .52, .50, .84, m="up", gain=.86)],
    "isaiah_scroll2": [at("isaiah_scroll", .56, .34, .50, m="up", gain=.84), at("isaiah_scroll", .44, .62, .60, m="rl", gain=.84), at("dss_rolled", .52, .5, .86, m="in"),
                       at("isaiah_scroll", .50, .78, .66, m="in", gain=.84), at("isaiah_scroll", .46, .24, .46, m="lr", gain=.84), at("isaiah_scroll", .5, .5, .84, m="in", gain=.84)],
    "heb_bible": at("heb_bible", .5, .5, .86, m="in"),
    "greek_ms": at("greek_ms", .5, .34, .80, m="up"), "greek_ms2": at("sinaiticus", .5, .54, .86, m="in"),
    "harbor_night": raw("clouds2"),
    "nativity_latour": [at("cradle", .54, .40, .70, m="in", d3=.6), at("nativity_david", .5, .58, .92, m="in", **P3)],
    "rabbi": at("rabbi", .5, .34, .86, m="in", d3=.5),
    "ecce_homo": [at("ecce_head", .5, .44, .84, m="in", d3=.5, duo=False), at("ecce_remb", .5, .40, .80, m="in", d3=.4)],
    "man_sorrows": at("sorrows_golt", .5, .40, .84, m="in", **G),
    "sheep_v": raw("sheep"), "lamb_paint": [at("agnus", .5, .33, .84, m="in", duo=False), at("agnus", .5, .325, .96, m="lr", duo=False)],
    "library_v": vid("library3_v", gain=.85), "latin_bible": at("latin_bible", .5, .30, .80, m="up"),
    "qumran": at("qumran", .5, .52, .92, m="in", d3=.5), "dss_rolled": at("dss_rolled", .52, .5, .92, m="in"),
    "malachi": at("torah_scroll", .44, .52, .60, m="up"),
    # ══════════ Roma ══════════
    "ruins": [at("forum6", .5, .5, .86, m="lr", d3=.5), at("forum1", .5, .45, .72, m="in", d3=.4), at("forum7", .5, .52, .86, m="rl", d3=.4)],
    "old_man": at("old_man", .5, .40, .80, m="in", d3=.5), "old_man2": at("old_man2", .5, .36, .62, m="in"),
    "augustus": [at("aug0", .5, .47, 1, m="in", d3=.6, duo=False), at("aug3", .5, .46, 1, m="in", d3=.6, duo=False)],
    "augustus_face": [at("aug1", .5, .46, .92, m="in", d3=.6, duo=False), at("aug0", .5, .47, .80, m="lr", d3=.6, duo=False), at("aug1", .5, .47, .74, m="in", d3=.6, duo=False)],
    "rome_forum": [at("forum0", .5, .48, .90, m="lr", d3=.4), at("forum4", .55, .5, .86, m="in", d3=.4)],
    "priene": [at("priene", .5, .5, .96, m="lr", duo=False), at("priene", .42, .28, .56, m="in", duo=False), at("priene", .5, .72, .62, m="rl", duo=False),
               at("priene", .52, .75, .50, m="in", duo=False), at("priene", .45, .35, .62, m="out", duo=False), at("priene", .5, .5, .84, m="in", duo=False)],
    "map_asia": at("aug3", .5, .46, .86, m="lr", d3=.6, duo=False),
    "census_brueghel": [film("c_census", 0.8, .10), at("arrival_beth", .5, .62, .70, m="lr", **P3), at("arrival_beth", .5, .5, .90, m="in", **P3)],
    "roman_soldiers": [at("army_print", .40, .42, .62, m="rl", **G), at("innocents_pr", .5, .44, .86, m="in", **G)],
    # ══════════ Maria e José ══════════
    "naz_well": film("m_well", 1.2, .16), "naz_street": [at("naz_street", .5, .62, .80, m="in", gain=1.15), at("naz_fount", .46, .55, .80, m="in", d3=.4)],
    "annun_tanner": [at("annun_dark", .46, .34, .92, m="in", gain=1.12, **P3), at("annun_dark", .38, .26, .78, m="in", gain=1.12, **P3)],
    "annun_bott": [at("annun_cma", .5, .42, .72, m="in", **P3), at("annun_memling", .60, .34, .66, m="in", **P3), at("annun_memling", .45, .32, .80, m="in", **P3)],
    "annun_quiet": at("annun_dark", .56, .48, .80, m="in", gain=1.12, **P3),
    "tissot_joseph": film("m_joseph", 2.4, .06), "joseph_dream": [film("m_jdream", 1.4, .28), at("joseph_dream", .5, .46, .86, m="in", duo=True), at("joseph_dream", .52, .40, .60, m="in", duo=True)],
    # ══════════ Belém ══════════
    "flight_road": [film("m_road_far", 0.6, .24), film("c_flight", 0.6, .16)], "judea_hills": at("judea_hills", .5, .5, .86, m="rl", gain=1.25),
    "nativity_light": [at("shep_night", .55, .72, .74, m="in", **P3), at("cradle", .64, .45, .56, m="out", d3=.6)],
    "nativity_paint": at("nativity_cma", .5, .56, .90, m="in", **P3),
    "shep_print": at("shep_paint", .62, .60, .72, m="lr", **P3),
    "shep_angel": [film("c_angels", 0.6, .02), at("shep_night", .5, .16, .92, m="in", **P3), film("c_angels", 2.0, .02)],
    "angels_host": film("c_angels", 3.0, .02),
    "magi_star": at("magi_road", .5, .5, .86, m="rl", d3=.5, duo=False), "flight_paint": at("flight_met", .5, .56, .92, m="in", **P3), "tomb_lament": at("entomb_cma", .5, .52, .92, m="in", **P3),
    "magi_print": film("m_magiroad", 1.2, .16), "magi_paint": [at("magi_bosch", .42, .62, .72, m="in", **P3), at("magi_david", .5, .58, .84, m="in", **P3)],
    "magi_gift": [at("magi_cma", .5, .60, .74, m="in", **P3), at("magi_bosch", .28, .66, .44, m="in", **P3)], "gold_v": vid("gold_v"),
    "herod_magi": [film("m_herod", 0.8, .14), film("c_herod", 0.2, .10)], "herod": film("c_herod", 0.2, .10),
    "flight_egypt": film("c_sphinx", 0.6, .06), "simeon": [at("simeon_cma", .42, .52, .90, m="in", **P3), at("simeon_remb", .64, .52, .80, m="in", d3=.5)],
    "hayez_temple": at("simeon_cma", .42, .56, .60, m="in", **P3),
    # ══════════ calendário e mundo ══════════
    "chrono354": at("cal_ms", .46, .40, .70, m="up"), "catacomb": at("catacomb_ceiling", .5, .5, .80, m="in", duo=False),
    "old_letter": [at("ms_latin", .40, .40, .60, m="up"), at("ms_chron", .52, .5, .56, m="in"), at("byz_open", .60, .50, .56, m="in")],
    "calendar_old": [at("cal_ms2", .5, .30, .84, m="up"), at("cal_ms", .55, .55, .60, m="in")],
    "caesar_death": at("caesar_death", .5, .56, .84, m="in", d3=.4), "truce1914": [raw("snow_pine"), raw("candles")], "truce_drawing": raw("snow_forest"),
    "easter_table": [at("ms_chron", .5, .52, .60, m="up"), at("cal_ms", .40, .24, .50, m="in")],
    "sinaiticus": at("sinaiticus", .36, .54, .50, m="up"),
    # ══════════ ministério ══════════
    "m_work1": film("m_work1", 1.0, .12), "m_work3": film("m_work3", 1.0, .12), "joseph_shop": at("zurb_naz", .5, .5, .94, m="in", **P3),
    "jordan_v": at("jordan", .5, .5, .86, m="lr", d3=.4), "john_points": [at("baptist_david", .26, .34, .46, m="in", **P3), at("baptist_david", .325, .475, .38, m="in", **P3)],
    "bapt_paint": at("bapt_wide", .55, .45, .90, m="in", gain=1.12, **P3),
    "tissot_unroll": [at("tissot_unroll", .5, .40, .90, m="down", d3=.4), at("tissot_unroll", .5, .66, .84, m="in", d3=.4)], "synagogue": at("synagogue", .5, .5, .90, m="lr", gain=1.45, d3=.5),
    "k_crowd": film("k_crowd", 1.0), "k_jesus_teach": film("k_jesus_teach", 1.0), "leper": at("leper_print", .5, .46, .84, m="in", **G), "k_healing": film("k_healing", 1.0),
    "blind_heal": at("blind_greco", .42, .52, .74, m="in", **P3), "k_healed": film("k_healed", 1.0), "matthew_call": at("call_dark", .5, .45, .92, m="in", gain=1.35, **P3),
    "adulteress": at("adult_cma", .55, .5, .80, m="lr", gain=1.25, **P3), "rembrandt_storm": at("rembrandt_storm", .5, .46, .96, m="in", gain=1.25, **P3), "sea_v": vid("sea_v"),
    "lazarus": at("laz_remb", .5, .48, .90, m="in", **G), "jesus_wept": film("k_jesus_face", 1.1), "k_jesus_face": film("k_jesus_face", 1.1),
    "nicodemus": [at("nico_draw", .5, .52, .84, m="in", duo=True), at("nico_draw", .5, .56, .66, m="in", duo=True)],
    "k_pharisees": film("k_pharisees", 1.0), "caiaphas": film("k_caiaphas", 1.25),
    # ══════════ última noite ══════════
    "supper_wide": at("supper_ugo", .5, .46, .92, m="lr", d3=.4, duo=False), "supper_paint": at("supper_durer2", .5, .50, .94, m="in", **G), "washing": at("feet_durer", .55, .64, .92, m="in", **G),
    "silver_v": raw("coins2", desat=.55, gain=.62), "supper_bread": at("supper_durer", .5, .48, .86, m="in", **G), "supper_cup": at("supper_ugo", .16, .46, .46, m="in", d3=.4, duo=False),
    "olive_night": at("jer_geth", .5, .5, .86, m="in", gain=.55, d3=.5), "geth_ai": [at("dore_084", .51, .58, .92, m="in", gain=1.45, **G), at("ai_hill_night", .62, .55, .66, m="in", d3=1.0),
                                                                                  at("geth_fall", .5, .66, .92, m="in", **G), at("geth_fall", .5, .62, .62, m="in", **G)],
    "geth_dore": [at("dore_083", .67, .62, .62, m="in", gain=1.35, **G), at("dore_083", .5, .70, .96, m="in", gain=1.35, **G)], "geth_paint": at("geth_fall", .5, .34, .94, m="up", **G),
    "betrayal": at("betrayal_cma", .55, .32, .84, m="in", gain=1.35, **P3), "k_arrest": film("k_arrest", 1.0),
    "peter_denial": [at("denial_carav", .5, .42, .90, m="in", gain=1.2, **P3), at("peter_ribera", .5, .30, .92, m="in", gain=1.1, **P3), at("peter_latour", .58, .20, .84, m="in", gain=1.15, **P3)],
    # ══════════ cruz ══════════
    "k_pilate": film("k_pilate", 1.6), "trial_paint": at("pilate_engr", .5, .40, .84, m="in", d3=.4), "scourging": at("scourge_golt", .5, .26, .92, m="in", **G), "scourge_print": at("scourge_durer", .5, .24, .90, m="in", **G),
    "thorns_paint": at("thorns_golt", .5, .32, .88, m="in", gain=1.15, **G), "k_crowd2": film("k_crowd2", 1.0), "carrying_cross": at("carry_greco", .52, .32, .96, m="in", **P3),
    "nails": at("nail2", .5, .5, .92, m="in", keyw=True, duo=False), "jeru_photo": at("jer_street", .5, .5, .84, m="in"), "k_golgotha": film("k_golgotha", 1.0), "dice": at("crucifixion_crowd", .5, .84, .92, m="lr", d3=.5, desat=.4),
    "k_soldiers": film("k_soldiers", 1.0), "three_crosses": [at("three_crosses2", .5, .40, .84, m="in", **G), at("three_crosses", .34, .40, .50, m="in", **G)],
    "k_pharisees2": film("k_pharisees2b", .35, speed=.75), "cross_crowd": at("cross_david", .5, .26, .92, m="in", d3=.5, desat=.3),
    "k_cross_face": film("k_cross_face", 1.0), "k_cross_face2": film("k_cross_face2", 1.7), "k_thieves": film("k_thieves", 1.0), "k_thief_good": film("k_thief_good", 1.0),
    "k_cross_light": film("k_cross_light", 0.6), "mater": at("mater_dolorosa", .5, .38, .96, m="in", **P3), "stabat": at("crucifixion2", .26, .44, .52, m="up", **P3), "k_cross_dark": film("k_cross_dark", 1.2),
    "crucifixion": [at("crucifixion", .5, .26, .96, m="in", d3=.6), at("crucifixion", .5, .30, .96, m="out", d3=.6), at("cross_dark", .5, .26, .90, m="in", d3=.7, duo=False)],
    "k_cross_sky": film("k_cross_sky", 1.4), "reflect_v": vid("reflect_v", ss=8.6, vcrop=(0, .13, 1, .45)), "k_death": film("k_death", 1.4, speed=.9), "k_veil": film("k_veil", .8, speed=1.0),
    "temple_model": at("temple_model", .5, .6, .86, m="in"),
    # ══════════ túmulo e ressurreição ══════════
    "deposition": at("deposition_durer", .5, .30, .92, m="down", **G), "joseph_arim": at("joseph_arimathea", .42, .42, .84, m="in", **P3), "entombment": at("entomb_met", .5, .48, .92, m="in", **P3),
    "k_tomb_closed": film("k_tomb_closed", 1.0, color=True), "k_tomb_dawn": film("k_tomb_dawn", 1.6, color=True), "women_tomb": at("women_draw", .5, .35, .84, m="lr", d3=.4),
    "k_tomb_open": film("k_tomb_empty", 1.15, color=True, gain=1.4), "marys_tomb": at("marys_tomb", .5, .34, .90, m="in", **G), "noli": [at("noli_durer", .5, .46, .92, m="in", **G), at("noli_paint", .5, .40, .84, m="lr", **P3)],
    "k_magdalene": film("k_magdalene", 1.0, color=True), "emmaus_road": at("zund_emmaus", .55, .58, .92, m="in", **P3), "emmaus_road2": [at("zund_emmaus", .55, .72, .56, m="in", **P3), at("zund_emmaus", .5, .55, .80, m="rl", **P3)],
    "emmaus_rembrandt": at("emmaus_vel", .5, .48, .92, m="in", **P3), "thomas": at("caravaggio_thomas", .5, .5, .98, m="in", d3=.8, duo=False),
    "great_commission": at("risen_remb", .5, .46, .88, m="in", d3=.4, duo=True), "gospel_open": [at("byz_open", .5, .46, .74, m="in"), at("mark_opening", .5, .34, .84, m="up", duo=False)],
    "ascension": [at("asc_print", .5, .30, .86, m="up", **G), at("asc_dark", .5, .215, .86, m="in", gain=1.2, d3=.5, duo=True), at("asc_paint", .5, .24, .88, m="up", **P3)],
    # ══════════ apóstolos ══════════
    "locked_door": img("door_light", m="in", zr=(1.0, 1.16), gain=.85, duo=False), "pentecost": at("pentecost_paint", .5, .30, .92, m="in", **P3), "peter_preach": at("peter", .52, .30, .92, m="in", **P3),
    "apostles_trial": film("k_sanhedrin", .9), "peter_prison": at("prison_print2", .5, .62, .84, m="in", **G), "paul_damascus": at("paul_rub", .52, .45, .84, m="in", **G),
    "paul_portrait": [at("rembrandt_paul", .5, .34, .96, m="in", gain=1.1, **P3), at("paul_gold", .5, .28, .90, m="in", duo=False)], "james_death": at("james_cran2", .5, .55, .90, m="in", **G),
    "peter_cross": at("petercross", .5, .55, .84, m="in", duo=True), "peter_old": at("peter_head", .5, .38, .94, m="in", duo=True), "gospel_matthew": at("matthew_sav", .46, .34, .86, m="in", gain=1.1, **P3),
    "gospel_mark": at("mark_met", .5, .28, .92, m="in", **P3), "gospel_luke": at("luke_cma2", .5, .48, .84, m="in", duo=False), "gospel_john": at("john_baldung", .62, .54, .74, m="in", **P3),
    "k_tomb_empty": film("k_tomb_empty", 1.15, color=True, gain=1.4), "philip_eth": [at("eunuch_remb", .5, .52, .88, m="in", **G), at("eunuch_remb", .60, .62, .54, m="in", **G), at("eunuch_remb", .60, .55, .66, m="out", **G)],
    "nero_torch": at("colos", .5, .45, .88, m="lr"), "gerome": at("gerome", .5, .5, .96, m="lr", d3=.4),
    "diocletian": [at("split_adam", .72, .42, .52, m="in", d3=.4), at("split_pal9", .5, .5, .84, m="up", d3=.4), at("split_adam", .5, .40, .90, m="in", d3=.4), at("split_pal10", .5, .4, .84, m="up", d3=.4)],
    "split_cathedral": at("split_pal10", .5, .55, .84, m="up", d3=.4), "augustus_tomb": at("aug3", .5, .46, .84, m="lr", d3=.6, duo=False),
    # ══════════ hoje ══════════
    "write_v": [raw("write2"), raw("write"), raw("write4"), raw("write", ss=5.0), raw("write4", ss=4.0), raw("write2", ss=5.0)], "calendar_v": [raw("calendar2", gain=.72), raw("calendar")],
    "phone_v": raw("phone"), "cemetery_v": raw("cemetery", gain=.8, desat=.4), "dark_v": [vid("smoke_v"), vid("smoke2_v"), vid("smoke_v", ss=6.0), vid("smoke2_v", ss=6.0)],
    "city_night_v": [raw("city_day"), raw("earthnight")], "window_snow_v": raw("snow"), "stars_v": [raw("starsdes"), raw("milky"), raw("stars2"), raw("milky", ss=5.0)], "desert_v": [vid("desert_v"), vid("arid_v")],
    "night_sky": img("night_sky", m="in", zr=(1.0, 1.10), desat=0.0, duo=False, blur=0.01), "candle_v": [raw("candle1"), vid("candle_v"), raw("candles"), raw("candle3")],
    "sky_rays_v": [vid("sky_rays_v", ss=3.0), vid("sky_rays_v")], "bible_v": [vid("bible_v"), vid("bible2_v"), vid("page_v"), vid("bible_v", ss=5.0)], "earth_v": [raw("earth"), raw("earth2"), raw("earthnight"), raw("earth", ss=5.0)],
    "plane_v": raw("plane"), "city_day_v": raw("city_day", ss=5.0), "washing_v": raw("washhands"), "gift_v": raw("gift"), "tree_v": [raw("tree"), raw("tree2")], "water_v": raw("river"),
    "chair_v": raw("table", gain=.8), "scarlet_v": vid("scarlet_v"), "snow_v": [raw("snow_forest"), raw("snow")], "snow_church_v": raw("snow_pine"), "family_v": raw("family"),
    "anastasis": at("anastasis_chora", .5, .52, .84, m="in", duo=False), "pantocrator": at("pantocrator", .5, .28, .96, m="in", duo=False),
}
A = {k: (v if isinstance(v, list) else [v]) for k, v in A.items()}


def get(key):
    """chave#n → n-ésimo enquadramento (sem #: o primeiro)"""
    k, _, n = key.partition("#")
    return A[k][int(n or 0)]


def variants(key):
    return len(A[key])


if __name__ == "__main__":
    import script
    need = {k_ for b_ in script.B for k_ in b_["v"]}
    print("sem imagem:", sorted(need - set(A)))
    print("sem uso:", sorted(set(A) - need))
    print("arquivos ausentes:", sorted({a["f"] for l_ in A.values() for a in l_ if not os.path.exists(os.path.join(WORK, a["f"]))}))
    print("imagens de IA presentes:", sorted(k_ for k_ in need if k_.startswith("ai_") and os.path.exists(f"{WORK}/img/{k_}.jpg")))
