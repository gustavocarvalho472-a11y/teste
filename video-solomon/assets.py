"""Chave de cena (usada em script.py) → arquivo + enquadramento. RASCUNHO: só as cenas do quadro de estilo.
As chaves que ainda não têm imagem caem em DRAFT e são listadas por `python3 assets.py`.

f     caminho relativo a /root/so (img/*.jpg, vid/*.mp4 ou vid/film/*.mp4)
crop  recorte fracionário (x0, y0, x1, y1) aplicado antes de tudo
fx,fy ponto de foco do Ken Burns; m movimento: in / out / lr / rl / up / down; zr faixa de zoom; amp amplitude
fr    True → "quadro emoldurado"; duo força (True) ou proíbe (False) o duotone; vcrop recorte do vídeo; gain brilho
film  True → filme mudo, no máximo 2,8 s na tela (render.FILM_MAX)
"""


def film(name, ss=0.0, y=0.10, **kw):
    """filme 4:3: recorta uma faixa 16:9 que começa na altura y"""
    d = dict(f=f"vid/film/{name}.mp4", film=True, speed=0.85, ss=ss, vcrop=(0.02, y, 0.98, y + 0.72))
    d.update(kw)
    return d


def img(name, **kw):
    return dict(f=f"img/{name}.jpg", **kw)


A = {
    # ── Cabiria (1914): só o ídolo, o fogo e a multidão; nada das cenas com crianças ──
    "f_moloch_face": film("f_moloch_idol", 0.4, 0.04),
    "f_moloch_fire": film("f_moloch_fire", 0.4, 0.02),
    "f_moloch_crowd": film("f_moloch_crowd", 0.2, 0.10),
    "f_altar_fire": film("f_altar_fire", 1.6, 0.20),
    # ── gravuras e pinturas em domínio público ──
    "dore_solomon": img("dore_036", crop=(0.10, 0.20, 0.95, 0.76), fx=0.50, fy=0.40, duo=True),
    "judg_dore": img("dore_037", crop=(0.06, 0.06, 0.97, 0.72), fx=0.55, fy=0.45, duo=True),
    "judg_rubens": img("judg_rubens", crop=(0.02, 0.05, 0.98, 0.80), fx=0.55, fy=0.45),
    "judg_king": img("judg_wide", crop=(0.28, 0.02, 0.82, 0.50), fx=0.50, fy=0.40),
    "judg_mother": img("judg_wide", crop=(0.22, 0.42, 0.92, 0.97), fx=0.50, fy=0.55),
    "judg_poussin": img("judg_bramer", crop=(0.05, 0.10, 0.98, 0.95), gain=1.35, fx=0.60, fy=0.45),
    "judg_detail_women": img("judg_rembr", crop=(0.04, 0.10, 0.75, 0.85), fx=0.35, fy=0.45),
    "idolatry_1": img("idol_master", crop=(0.10, 0.20, 0.95, 0.80), fx=0.45, fy=0.45),
    "idolatry_2": img("idol_cma", crop=(0.05, 0.02, 0.95, 0.60), fx=0.45, fy=0.40),
    "temple_model": img("temple_aerial", crop=(0.03, 0.06, 0.97, 0.95), fx=0.5, fy=0.40),
    "temple_ded": img("temple_color", crop=(0.05, 0.10, 0.95, 0.90), fx=0.5, fy=0.45),
    "sheba_poynter": img("sheba_prints", crop=(0.03, 0.05, 0.97, 0.92), fx=0.4, fy=0.35),
    "nathan_david": img("nathan_remb", crop=(0.03, 0.05, 0.97, 0.95), fx=0.45, fy=0.5),
    "olives_old": img("olives_photo", crop=(0.04, 0.06, 0.96, 0.94)),
    "jerusalem_roberts": img("jeru_photo", crop=(0.04, 0.06, 0.96, 0.94)),
    "geth_close": img("dore_083", crop=(0.36, 0.42, 0.98, 0.86), duo=True, fx=0.50, fy=0.42, gain=1.35),
    "geth_angel": img("dore_083", crop=(0.02, 0.45, 0.98, 0.87), duo=True, fx=0.55, fy=0.30, gain=1.35, m="in"),
    "geth_far": img("dore_084", crop=(0.05, 0.30, 0.97, 0.88), duo=True, fx=0.60, fy=0.45, gain=1.5),
    "transfiguration": img("transf_print", crop=(0.04, 0.03, 0.96, 0.52), fx=0.5, fy=0.40),
    "torah_macro": img("isaiah_scroll", crop=(0.10, 0.30, 0.90, 0.75), gain=0.9, fx=0.45, fy=0.5, zr=(1.05, 1.18)),
    "torah_scroll": img("torah_scroll", fx=0.5, fy=0.5, zr=(1.05, 1.20)),
    "aleppo": img("aleppo_codex", crop=(0.08, 0.15, 0.92, 0.60), fx=0.5, fy=0.4, zr=(1.05, 1.18)),
    # ── reserva até as imagens de IA chegarem (PROMPT_IMAGENS.md) ──
    "ai_young_face": img("judg_wide", crop=(0.42, 0.04, 0.70, 0.30), fx=0.5, fy=0.45),
}
DRAFT = img("dore_036", crop=(0.10, 0.20, 0.95, 0.76), duo=True, gain=0.6)


def get(key):
    return A.get(key, DRAFT)


if __name__ == "__main__":
    import script
    ks = []
    for b_ in script.B:
        for k_ in b_["v"]:
            if k_ not in A and k_ not in ks:
                ks.append(k_)
    print(len(ks), "chaves sem imagem:", ", ".join(ks))
