"""Chave de cena (usada em script.py) → arquivo + enquadramento.

f     caminho relativo a /root/mz (img/*.jpg, vid/*.mp4 ou vid/film/*.mp4)
crop  recorte fracionário (x0, y0, x1, y1) aplicado antes de tudo
fx,fy ponto de foco do Ken Burns (fração do quadro recortado)
m     movimento: in / out / lr / rl / up / down (sem m → escolhido por hash)
zr    faixa de zoom; amp amplitude do pan
fr    True → "quadro emoldurado": imagem nítida no centro sobre fundo desfocado (imagens de baixa resolução)
keyw  True → fundo branco do objeto (museu) vira escuro
duo   força (True) ou proíbe (False) o duotone azul-marinho/creme; None = automático (gravuras P&B)
vcrop recorte do vídeo (x0, y0, x1, y1); gain brilho extra do vídeo; ss início em s; speed

Takes de filme (film=True): The King of Kings (1927, C. B. DeMille) e Christus (1916), ambos em domínio
público. Cada arquivo em vid/film/ começa 1 s antes do ponto escolhido e dura 6 s; ss pula cortes internos.
P&B → duotone do canal; color=True → Technicolor original (sequência da ressurreição). Máximo de 2,8 s na tela.
"""

F = dict(film=True, speed=0.85)


def film(name, ss=1.0, color=False, **kw):
    d = dict(F, f=f"vid/film/{name}.mp4", ss=ss)
    if color:
        d.update(color=True, desat=0.30)
    d.update(kw)
    return d


A = {
    # ── takes de filme: sexta-feira (P&B) ──
    "k_golgotha": film("k_golgotha", 1.0),
    "k_cross_sky": film("k_cross_sky", 1.4),
    "k_cross_face": film("k_cross_face", 1.0),
    "k_cross_face2": film("k_cross_face2", 1.7),
    "k_death": film("k_death", 1.4, speed=0.9),
    "k_cross_wide": film("k_cross_wide", 1.2),
    "k_cross_dark": film("k_cross_dark", 1.2),
    "k_cross_light": film("k_cross_light", 0.6),
    "k_thieves": film("k_thieves", 1.0),
    "k_thief_good": film("k_thief_good", 1.0),
    "k_soldiers": film("k_soldiers", 1.0),
    "k_pilate": film("k_pilate", 1.6),
    "k_pilate2": film("k_pilate2", 1.35),
    "k_caiaphas": film("k_caiaphas", 1.25),
    "k_pharisees": film("k_pharisees", 1.0),
    "k_pharisees2": film("k_pharisees2", 3.9, speed=0.75),
    "k_jesus_teach": film("k_jesus_teach", 1.0),
    "k_jesus_face": film("k_jesus_face", 1.1),
    "k_quake": film("k_quake", 1.5),
    "k_quake2": film("k_quake2", 1.9),
    "k_veil": film("k_veil", 0.8, speed=1.0),
    "k_entomb": film("c_entomb", 1.0),
    "c_guards": film("c_guards", 1.0),
    "k_disciples": film("k_disciples", 1.0),
    "k_disciple_fear": film("k_risen", 0.8, speed=0.7),
    "k_risen": film("k_risen2", 0.7),
    # ── takes de filme: domingo (Technicolor) ──
    "k_tomb_dawn": film("k_tomb_dawn", 1.6, color=True),
    "k_tomb_jesus": film("k_tomb_dawn", 0.0, color=True, speed=0.55),
    "k_tomb_closed": film("k_tomb_closed", 1.0, color=True),
    "k_tomb_open": film("k_tomb_empty", 1.15, color=True),
    "k_women": film("k_tomb_open", 1.6, color=True),
    "k_guards": film("k_guards", 1.0, color=True),
    "k_seal": film("k_seal", 1.9, color=True),
    "k_stone": film("k_stone", 1.0, color=True),
    "k_resurrection": film("k_resurrection", 1.0, color=True),
    "k_resurrection2": film("k_resurrection2", 1.0, color=True),
    "k_magdalene": film("k_magdalene", 1.0, color=True),

    # ── sexta-feira: cruz, morte, sepultura ──
    "gerome_shadows": dict(f="img/gerome.jpg", fx=0.5, fy=0.5, m="lr", amp=0.10),
    "holbein_dead": dict(f="img/holbein.jpg", crop=(0.03, 0.41, 0.97, 0.86), fr=True),   # painel 4,5:1: mostrar o túmulo inteiro
    "holbein_face": dict(f="img/holbein_face.jpg", fx=0.35, fy=0.45, m="in"),
    "mantegna": dict(f="img/mantegna.jpg", fy=0.45, m="in"),
    "rubens_lance": dict(f="img/rubens_lance.jpg", crop=(0.0, 0.05, 1.0, 0.65), fy=0.4, m="up"),
    "lance_engr": dict(f="img/lance_engr.jpg", crop=(0.05, 0.08, 0.95, 0.62), fy=0.4, m="in"),
    "crucifixion_zurb": dict(f="img/crucifixion_gold.jpg", crop=(0.05, 0.05, 0.95, 0.62), fy=0.35, m="in"),
    "velazquez_cross": dict(f="img/crucifixion.jpg", crop=(0.0, 0.0, 1.0, 0.70), fr=True, duo=False),
    "crucifixion_crowd": dict(f="img/crucifixion_crowd.jpg", crop=(0.0, 0.25, 1.0, 0.85), m="lr"),
    "three_crosses": dict(f="img/three_crosses.jpg", crop=(0.05, 0.03, 0.95, 0.80), fy=0.3, m="in", duo=True),
    "three_crosses2": dict(f="img/three_crosses2.jpg", crop=(0.05, 0.03, 0.95, 0.75), fy=0.3, m="out", duo=True),
    "munkacsy_pilate": dict(f="img/pilate_engr.jpg", crop=(0.05, 0.10, 0.95, 0.70), fy=0.4, m="in"),
    "pilate_hands": dict(f="img/pilate_hands.jpg", fx=0.3, m="lr"),
    "tissot_joseph": dict(f="img/tissot_joseph.jpg", fx=0.4, fy=0.5, m="in"),
    "ciseri_tomb": dict(f="img/joseph_arimathea.jpg", fx=0.45, fy=0.5, m="lr"),
    "caravaggio_entomb": dict(f="img/lamentation_paint.jpg", crop=(0.0, 0.25, 1.0, 1.0), fy=0.6, m="rl"),
    "entomb_durer": dict(f="img/entomb_durer.jpg", crop=(0.05, 0.25, 0.95, 0.85), m="in"),
    "deposition_durer": dict(f="img/deposition_durer.jpg", crop=(0.05, 0.05, 0.95, 0.60), m="down"),
    "tissot_finished": dict(f="img/crucifixion2.jpg", crop=(0.15, 0.0, 0.85, 0.55), fy=0.35, m="in"),
    "isaiah_scroll": dict(f="img/dss_rolled.jpg", fr=True),
    "angels_christ": dict(f="img/angels_christ.jpg", crop=(0.0, 0.05, 1.0, 0.60), fy=0.4, m="in"),

    # ── o mundo dos mortos ──
    "dore_gate": dict(f="img/dore_gate.jpg", crop=(0.03, 0.04, 0.97, 0.90), fy=0.5, m="in", zr=(1.0, 1.15)),
    "dore_limbo": dict(f="img/dore_limbo.jpg", crop=(0.02, 0.03, 0.98, 0.95), fx=0.6, fy=0.6, m="rl"),
    "dore_limbo2": dict(f="img/dore_limbo2.jpg", crop=(0.05, 0.30, 0.95, 0.92), fy=0.6, m="in"),
    "dore_abyss": dict(f="img/dore_charon.jpg", crop=(0.08, 0.06, 0.92, 0.62), fy=0.5, m="in"),
    "dore_inferno": dict(f="img/dore_demons.jpg", crop=(0.03, 0.03, 0.97, 0.84), fy=0.45, m="lr"),
    "dore_inferno2": dict(f="img/dore_satan.jpg", crop=(0.03, 0.03, 0.97, 0.80), fy=0.4, m="in"),
    "bars_v": dict(f="img/dore_prison.jpg", crop=(0.10, 0.05, 0.90, 0.55), fy=0.3, m="down"),
    "lazarus_gate": dict(f="img/lazarus_rich.jpg", fx=0.25, fy=0.7, m="lr"),
    "lazarus_dives": dict(f="img/lazarus_dives.jpg", fx=0.6, m="rl"),
    "abraham_bosom": dict(f="img/lazarus_feast.jpg", fx=0.5, fy=0.4, m="in"),
    "gehenna_valley": dict(f="vid/embers_v.mp4", ss=3.0),

    # ── a descida / Anastasis ──
    "harrowing_durer": dict(f="img/harrowing.jpg", crop=(0.05, 0.05, 0.95, 0.65), fy=0.45, m="in"),
    "harrowing_angelico": dict(f="img/harrowing_mantegna.jpg", crop=(0.05, 0.08, 0.95, 0.70), fy=0.5, m="in"),
    "harrowing_duccio": dict(f="img/harrowing_small.jpg", crop=(0.05, 0.05, 0.95, 0.68), fy=0.45, m="up"),
    "christ_limbo_engr": dict(f="img/christ_limbo_engr.jpg", crop=(0.05, 0.05, 0.95, 0.65), fy=0.4, m="in"),
    "limbo_durer": dict(f="img/limbo_durer.jpg", crop=(0.05, 0.10, 0.95, 0.70), fy=0.45, m="in"),
    "anastasis": dict(f="img/anastasis_chora.jpg", crop=(0.10, 0.05, 0.90, 0.90), fy=0.45, m="in", duo=False),
    "anastasis_feet": dict(f="img/anastasis_chora.jpg", crop=(0.30, 0.45, 0.72, 0.92), fy=0.6, m="down", duo=False),
    "anastasis_hands": dict(f="img/anastasis_chora.jpg", crop=(0.12, 0.15, 0.88, 0.75), fx=0.5, fy=0.5, m="lr", duo=False),
    "anastasis2": dict(f="img/anastasis_arakos.jpg", crop=(0.20, 0.0, 0.80, 0.70), fy=0.4, m="in", duo=False),

    # ── Jonas ──
    "jonah_lastman": dict(f="img/lastman_jonah.jpg", fx=0.5, fy=0.5, m="in"),
    "jonah_dore": dict(f="img/jonah_cast_engr.jpg", crop=(0.10, 0.08, 0.90, 0.92), fx=0.45, m="in"),
    "jonah_dore2": dict(f="img/jonah_spit_engr.jpg", crop=(0.05, 0.05, 0.95, 0.70), fy=0.45, m="in"),
    "jonah_michelangelo": dict(f="img/jonah_cast_drawing.jpg", crop=(0.05, 0.10, 0.95, 0.90), m="lr"),
    "jonah_brueghel": dict(f="img/jonah_cast_drawing.jpg", crop=(0.25, 0.20, 0.95, 0.85), m="rl"),
    "catacomb_jonah": dict(f="img/catacomb_jonah.jpg", fr=True, duo=False),
    "catacomb_jonah2": dict(f="img/catacomb_jonah2.jpg", fr=True, duo=False),
    "catacomb_ceiling": dict(f="img/catacomb_ceiling.jpg", fy=0.5, m="in", duo=False),
    "sarcophagus_jonah": dict(f="img/jonah_marble_cast.jpg", crop=(0.05, 0.12, 0.95, 0.85), fy=0.45, m="in", keyw=True, duo=False),
    "jonah_marble": dict(f="img/jonah_swallowed.jpg", crop=(0.05, 0.10, 0.95, 0.85), fy=0.45, m="up", keyw=True, duo=False),
    "sea_deep_v": dict(f="vid/sea_v.mp4", ss=5.0, gain=0.8),

    # ── a conta dos três dias ──
    "esther_long": dict(f="img/esther_paint.jpg", fx=0.35, fy=0.5, m="lr"),
    "esther_tissot": dict(f="img/esther_engr.jpg", crop=(0.05, 0.05, 0.95, 0.90), fx=0.6, m="rl"),
    "esther_feast": dict(f="img/esther_paint.jpg", crop=(0.30, 0.10, 1.0, 0.85), fx=0.5, m="in"),
    "rabbi": dict(f="img/rabbi.jpg", crop=(0.08, 0.06, 0.92, 0.70), fy=0.35, m="in"),
    "talmud_page": dict(f="img/synagogue.jpg", fx=0.5, fy=0.45, m="in"),
    "torah_scroll": dict(f="img/synagogue.jpg", crop=(0.25, 0.10, 0.85, 0.75), m="lr"),
    "tissot_guard": dict(f="img/resurrection_paint.jpg", crop=(0.0, 0.55, 1.0, 1.0), fy=0.5, m="lr"),
    "zund_emmaus": dict(f="img/zund_emmaus.jpg", fx=0.6, fy=0.6, m="in"),
    "emmaus_paint": dict(f="img/emmaus_paint.jpg", fx=0.35, fy=0.45, m="lr"),

    # ── palavras e manuscritos ──
    "creed_ms": dict(f="img/hours_open.jpg", fx=0.5, fy=0.5, m="in"),
    "codex_latin": dict(f="img/hours_print.jpg", fx=0.65, fy=0.45, m="in"),
    "codex_greek": dict(f="img/greek_ms.jpg", crop=(0.1, 0.1, 0.9, 0.6), m="up"),
    "codex_greek2": dict(f="img/sinaiticus_open.jpg", fy=0.5, m="in", duo=False),
    "kjv_1611": dict(f="img/latin_bible.jpg", crop=(0.05, 0.05, 0.95, 0.55), m="up"),
    "jacob_mourning": dict(f="img/old_man.jpg", crop=(0.1, 0.05, 0.9, 0.6), fy=0.4, m="in"),
    "job": dict(f="img/blake_job1.jpg", crop=(0.15, 0.08, 0.85, 0.48), fy=0.5, m="in"),
    "herald": dict(f="img/angels_trumpets.jpg", crop=(0.05, 0.05, 0.95, 0.60), fy=0.4, m="in"),

    # ── paraíso ──
    "eden_paint": dict(f="img/eden_cole.jpg", fx=0.55, fy=0.45, m="in", duo=False),
    "eden_paint2": dict(f="img/paradise_garden.jpg", fx=0.5, fy=0.5, m="lr", duo=False),
    "persian_garden": dict(f="img/paradise_persian.jpg", crop=(0.10, 0.05, 0.90, 0.75), fy=0.4, m="down", duo=False),
    "expulsion_cole": dict(f="img/cole_expulsion.jpg", fx=0.4, fy=0.45, m="in", duo=False),
    "tissot_thief": dict(f="img/three_crosses2.jpg", crop=(0.25, 0.05, 0.80, 0.55), fy=0.4, m="in", duo=True),

    # ── Mateus 27: os mortos que andaram ──
    "tissot_dead_rise": dict(f="img/tissot_dead_temple.jpg", crop=(0.0, 0.0, 0.70, 1.0), fx=0.4, m="lr"),
    "tissot_dead_temple": dict(f="img/tissot_dead_temple.jpg", crop=(0.3, 0.0, 1.0, 1.0), fx=0.6, m="in"),

    # ── domingo e depois ──
    "burnand_run": dict(f="img/tanner_tomb.jpg", crop=(0.0, 0.05, 1.0, 0.72), fy=0.4, m="in"),
    "marys_tomb": dict(f="img/marys_tomb.jpg", crop=(0.05, 0.05, 0.95, 0.65), fy=0.45, m="in"),
    "noli_paint": dict(f="img/noli_paint.jpg", fx=0.5, fy=0.5, m="lr"),
    "grunewald_res": dict(f="img/grunewald.jpg", crop=(0.0, 0.0, 1.0, 0.60), fy=0.35, m="down", duo=False),
    "bloch_res": dict(f="img/resurrection_paint.jpg", crop=(0.0, 0.0, 1.0, 0.55), fy=0.35, m="in"),
    "resurrection_dark": dict(f="img/resurrection_dark.jpg", crop=(0.0, 0.0, 1.0, 0.60), fy=0.3, m="in"),
    "pentecost": dict(f="img/pentecost_paint.jpg", crop=(0.0, 0.0, 1.0, 0.60), fy=0.35, m="in"),
    "peter": dict(f="img/peter.jpg", crop=(0.0, 0.0, 1.0, 0.62), fx=0.45, fy=0.35, m="in"),
    "paul_rembrandt": dict(f="img/paul_athens.jpg", fx=0.4, fy=0.45, m="lr"),
    "nativity": dict(f="img/nativity.jpg", fx=0.45, fy=0.55, m="in"),
    "fallen_bruegel": dict(f="img/bruegel_angels.jpg", fy=0.42),
    "deluge_dore": dict(f="img/deluge_dore.jpg", fy=0.42, m="up", amp=0.10),
    "patmos_bosch": dict(f="img/patmos_engr.jpg", crop=(0.05, 0.25, 0.95, 0.85), fy=0.5, m="in"),
    "patmos_velazquez": dict(f="img/patmos_poussin.jpg", fx=0.6, fy=0.7, m="in"),
    "durer_candlesticks": dict(f="img/candlesticks_durer.jpg", crop=(0.05, 0.05, 0.95, 0.70), fy=0.4, m="in"),
    "durer_candlesticks2": dict(f="img/candlesticks_engr.jpg", crop=(0.08, 0.30, 0.92, 0.85), fy=0.5, m="in"),
    "keys_v": dict(f="img/keys.jpg", crop=(0.0, 0.08, 1.0, 0.62), fy=0.45, m="in"),
    "mater_dolorosa": dict(f="img/mater_dolorosa.jpg", crop=(0.0, 0.05, 1.0, 0.60), fy=0.4, m="in", duo=False),
    "mourning_sampler": dict(f="img/mourning_sampler.jpg", fy=0.5, m="in", duo=False),
    "sepulchre_church": dict(f="img/sepulchre_church.jpg", fx=0.4, fy=0.5, m="lr"),
    "title_bg": dict(f="img/dore_gate.jpg", crop=(0.03, 0.04, 0.97, 0.90), fy=0.5, m="in", zr=(1.05, 1.15)),
    "endscreen_bg": dict(f="vid/candle_v.mp4", ss=2.0, gain=0.7),

    # ── b-roll (Pexels, reaproveitado do Gênesis 6; substituível pelos clipes novos) ──
    "candle_v2": dict(f="vid/candle_v.mp4", ss=8.0),
    "bible_v2": dict(f="vid/bible2_v.mp4", ss=14.0),
    "cemetery_v2": dict(f="vid/cemetery_v.mp4", ss=10.0),
    "dawn_v": dict(f="vid/sky_rays_v.mp4", ss=8.0),
    "tomb_dark_v": dict(f="vid/candle_v.mp4", ss=4.0, gain=0.8),
    "church_v": dict(f="vid/candle_v.mp4", ss=12.0),
    "tomb_rock_v": dict(f="img/sepulchre_church.jpg", fx=0.4, fy=0.5, m="in"),
    "road_v": dict(f="vid/desert_v.mp4", ss=3.0),
    "tv_preacher_v": dict(f="vid/city_night_v.mp4", ss=2.0, gain=0.8),
    "patmos_sea_v": dict(f="vid/sea_v.mp4", ss=12.0),
}

VIDEO_KEYS = ["bible2_v", "bible_v", "candle_v", "cemetery_v", "city_night_v", "clouds_v", "desert_v", "embers_v",
              "field_v", "hourglass_v", "lightning_v", "rain_v", "sea_v", "sky_rays_v", "storm_v"]
for _k in VIDEO_KEYS:
    A.setdefault(_k, dict(f=f"vid/{_k}.mp4"))


def get(key):
    if key not in A:
        raise KeyError(f"asset sem mapeamento: {key}")
    return A[key]
