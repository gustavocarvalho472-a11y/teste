#!/usr/bin/env python3
"""Timeline for "Liverpool Fans Gave Up on Wirtz. Klopp Never Did." (v3 style: Cinema + Revista, photo-led, smooth camera).
Sources: DFB press conference (BILD upload), Liverpool press conference audio, Liverpool FC + Pinterest photos. No match footage.
Writes build/v3/timeline.json + gfx.json; render with node gfx2.js build/v3 and BUILD=build/v3 python3 assemble3.py."""
import json, os
import cv2
import camera, faces
ROOT = os.path.dirname(os.path.abspath(__file__)); FPS = 25; B3 = os.path.join(ROOT, os.environ.get("BUILD", "build/v3")); os.makedirs(B3, exist_ok=True)
R = lambda n: f"{ROOT}/assets/real/{n}.mp4"; PHD = f"{ROOT}/assets/photos"
DUR = json.load(open(f"{ROOT}/assets/vo/durations.json"))
TEXT = {i: t for i, t in (l.strip().split("|", 1) for l in open(f"{ROOT}/lines.txt") if "|" in l)}
camera.MAXMAG = 1.9
camera.MAXMAG_PHOTO = 1.22

_meta = {}
def pmeta(n):
    if n not in _meta:
        f = f"{PHD}/p/{n}.jpg"; im = cv2.imread(f); h, w = im.shape[:2]
        face = FIX.get(n, {}).get("face0", "auto")
        if face == "auto": face = faces.face_box(f)
        _meta[n] = {"w": w, "h": h, "face": face, "kind": "full" if w >= 1440 else ("print" if w / h >= 1.25 else "panel")}
    return _meta[n]
FIX = {"wl_cele8": {"face0": [0.51, 0.36, 0.07]}, "ger_point": {"face0": [0.53, 0.21, 0.2]}, "wl_train_oct": {"face0": [0.33, 0.32, 0.3]}}   # detector picks the stand roof
def obj_pos(n, pw, ph, ycen=0.36):
    """CSS background-position that puts the face at the centre of a pw x ph panel (eyes on the upper third)."""
    m = pmeta(n); f = m["face"]
    if not f: return "50% 50%"
    s = max(pw / m["w"], ph / m["h"]); sw, sh = m["w"] * s, m["h"] * s
    px = 50 if sw - pw < 1 else max(0, min(100, (f[0] * sw - pw / 2) / (sw - pw) * 100))
    yc = min(0.6, max(ycen, 0.8 * f[2] * sh / ph + 0.02))   # a big face sits lower, so the top of the head stays in frame
    py = 50 if sh - ph < 1 else max(0, min(100, (f[1] * sh - ph * yc) / (sh - ph) * 100))
    return f"{px:.0f}% {py:.0f}%"
def cover_face(n, want=(0.62, 0.4)):
    """background-position for a full-bleed 16:9 plate + where the face lands (px) — for callouts."""
    m = pmeta(n); f = m["face"]; s = max(1920 / m["w"], 1080 / m["h"]); sw, sh = m["w"] * s, m["h"] * s
    x0 = max(0, min(sw - 1920, f[0] * sw - want[0] * 1920)); y0 = max(0, min(sh - 1080, f[1] * sh - want[1] * 1080))
    pos = f"{(x0 / (sw - 1920) * 100) if sw > 1921 else 50:.0f}% {(y0 / (sh - 1080) * 100) if sh > 1081 else 50:.0f}%"
    return pos, round(f[0] * sw - x0), round(f[1] * sh - y0), round(f[2] * sh * 0.85)

def Ph(n): return {"kind": "pic", "name": n, "key": n}
def V(src, a, b): return {"kind": "video", "src": R(src), "a": a, "b": b, "safe": SAFE.get(src), "key": f"{src}@{a}"}
P = lambda *ns: [Ph(n) for n in ns]
POOLS = {}
USED = {}
def take(pool, kind=None):
    """least-used item of the pool (pool order breaks ties); kind='panel' asks for a vertical photo."""
    items = POOLS[pool] if not pool.startswith("@") else P(*pool[1:].split(","))
    if kind: items = [x for x in items if x["kind"] == "pic" and pmeta(x["name"])["kind"] == kind]
    if not items: return None
    best = min(items, key=lambda x: (USED.get(x["key"], 0), 0))
    USED[best["key"]] = USED.get(best["key"], 0) + 1
    return best

GFX = []; _gid = [0]
def gfx(kind, comp, **p):
    _gid[0] += 1; gid = f"{kind[0]}{_gid[0]:03d}_{comp}"; GFX.append({"id": gid, "kind": kind, "comp": comp, "p": p})
    return f"{B3}/gfx/{gid}" + (".png" if kind == "ov" else ".jpg")
def plate_shot(comp, frames, states=None, focus=(0.5, 0.5), amp=0.04, **p):
    files = [(round(t, 2), gfx("plate", comp, **{**p, **ex})) for t, ex in (states or [(0.0, {})])]
    return camera.plan({"kind": "plate", "states": files, "frames": frames, "focus": focus, "amp": amp, "move": "in", "grade": "none", "src": files[0][1]})

_rot = [0]
def make_shot(it, frames, pool):
    """turn a pool item into a shot of `frames` frames (pictures choose their own treatment)."""
    d = frames / FPS
    if it["kind"] == "video":
        L = it["b"] - it["a"]; sh = {"kind": "video", "src": it["src"], "ss": it["a"], "a": it["a"], "frames": frames, "safe": it["safe"],
                                     "slow": round(min(1.25, max(1.0, d / L)), 3), "grade": "color"}
        sh["zcap"] = 1.5
        if PK in sh["src"]: sh["maxmag"] = 2.5   # 720p presser: allow a medium close-up (softer, graded + grain)
        f = faces.face_box(sh["src"], round(sh["ss"] + min(L, d) / 2, 1), camera.safe_crop(sh))
        sh["face0"] = sh["face1"] = f if (f and f[2] >= 0.12 and not any(k in sh["src"] for k in NOFACE)) else None
        return camera.plan(sh, len(USED))
    n = it["name"]; m = pmeta(n); _rot[0] += 1
    if m["kind"] == "full":
        sh = {"kind": "photo", "src": f"{PHD}/p/{n}.jpg", "frames": frames, "face0": m["face"], "face1": m["face"], "grade": "color", "shot": "photo", "amp": 0.08}
        return camera.plan(sh, _rot[0])
    if m["kind"] == "print":
        return plate_shot("print", frames, photo=f"p/{n}", caption="", pos=obj_pos(n, 1112, 690, 0.4), rot=[-1.2, 1.0, -0.6][_rot[0] % 3], amp=0.06)
    # vertical photo: pair it with one or two more verticals from the same pool
    k = 3 if d >= 4.4 else 2
    more = []
    for _ in range(k - 1):
        x = take(pool, "panel")
        if x and x["name"] != n and x["name"] not in [y["name"] for y in more]: more.append(x)
    names = [n] + [x["name"] for x in more]; k = len(names)
    if k == 1:   # nothing to pair with: centre panel on a dark frame
        return plate_shot("duo", frames, photos=[{"photo": f"p/{n}", "pos": obj_pos(n, 955, 1080)}, {"photo": f"p/{n}", "pos": obj_pos(n, 955, 1080), "bw": True}], amp=0.03)
    w = (1920 - 10 * (k - 1)) / k
    photos = [{"photo": f"p/{x}", "pos": obj_pos(x, w, 1080)} for x in names]
    return plate_shot("duo" if k == 2 else "trio", frames, photos=photos, amp=0.04)   # all panels at once: a half-black frame reads as an error

CUT = {"video": 2.4, "full": 3.8, "print": 3.8, "panel": 4.2}
def allocate(pools, nf, cut=None):
    names = pools.split("+"); out = []; left = nf; i = 0
    while left > 0:
        pool = names[i % len(names)]; it = take(pool); i += 1
        kind = "video" if it["kind"] == "video" else pmeta(it["name"])["kind"]
        tgt = round((cut if (cut and kind != "video") else CUT[kind]) * FPS)
        if kind == "video":
            tgt = min(tgt, round((it["b"] - it["a"]) * 1.2 * FPS)); mx = int((it["b"] - it["a"]) * 1.25 * FPS)
            fr = left if left <= mx else (tgt if left >= tgt + 20 else max(12, left // 2))
        else:
            fr = left if left < tgt * 1.5 else tgt
        out.append(make_shot(it, fr, pool)); left -= fr
    return out

# ------------------------------------------------------------------ DSL (same as v2)
def SL(text, a=0.4, b=-0.3): return ("slate", dict(text=text), a, b)
def L3(name, role, a=0.6, b=6.0): return ("l3", dict(name=name, role=role), a, b)
def SC(home, score, away, info, note="", a=0.4, b=-0.3): return ("score", dict(home=home, score=score, away=away, info=info, note=note), a, b)
def CTA(main, small="", icon="bell", a=0.8, b=-0.5): return ("cta", dict(main=main, small=small, icon=icon), a, b)
def F(w, pools, *ovs, cut=None, **o): return {"w": w, "pools": pools, "ovs": ovs, "cut": cut, "o": o}
def PLT(w, comp, states=None, focus=(0.5, 0.5), amp=0.05, sfx="whoosh", **p): return {"w": w, "plate": comp, "p": p, "states": states, "focus": focus, "amp": amp, "sfx": sfx}
def L(i, *parts, music=None, pad=0.0): return {"line": i, "parts": parts, "music": music, "pad": pad}
def SB(src, ss, d, phrases, l3=None, slate=None, visual=None, punch=True, tail=0.0, vcuts=(), broll=(), zcap=9.0, fo=0.35, safe=None, vcut=3.4, after=None, vmax=3.0):
    """tail: seconds of picture after the voice ends (L-cut, nat audio stops at d); vcuts: extra picture cuts (s) where the source itself cuts;
    broll: (t0, t1) ranges that are b-roll in the source (wider, gentler framing); zcap: max zoom for the whole bite"""
    return {"sb": True, "src": src, "ss": ss, "d": d, "phrases": phrases, "l3": l3, "slate": slate, "visual": visual, "punch": punch, "tail": tail,
            "vcuts": vcuts, "broll": broll, "zcap": zcap, "fo": fo, "safe": safe, "vcut": vcut, "after": after, "vmax": vmax}
def CARD(comp, d, sfx="boom", focus=(0.5, 0.5), amp=0.05, music=None, **p): return {"card": True, "comp": comp, "d": d, "p": p, "sfx": sfx, "focus": focus, "amp": amp, "music": music}
AMP = {"clipping": 0.12, "print": 0.08, "quote": 0.05, "impact": 0.06, "title": 0.05, "chapter": 0.04, "callout": 0.06, "end": 0.03}
FOCUS = {"clipping": (0.5, 0.46), "print": (0.5, 0.45)}
def ph(n): return f"p/{n}"
def chap(n, w=920): return obj_pos(n, w, 1080)
def bgfit(n, x=1000, w=920, ycen=0.40):
    """Photo behind a quote/impact plate: wide photo = full-bleed; anything narrower = a right-hand panel placed on the face.
    (cover on a 16:9 frame zooms a vertical photo ~2.5x and the head ends up cut — Mourinho's quote card, Dec 2026.)"""
    m = pmeta(n)
    if m["w"] / m["h"] >= 1.6: return {"photo": ph(n), "pos": cover_face(n, (0.66, 0.42))[0] if m["face"] else "60% 35%"}
    return {"photo": ph(n), "pos": obj_pos(n, w, 1080, ycen), "panel": {"x": x, "w": w}}



# ================================================================== Liverpool Fans Gave Up on Wirtz. Klopp Never Did.
PK, WPC, POD, CC = "klopp_pk_de", "wirtz_iraola_klopp", "carra_pod", "carra_commscam"
PKS = (0.80, 0.80, 0.06, 0.0)          # DFB presser (BILD upload): BILD bug at x 0.88-0.95 / y 0.03-0.15 -> crop the right side, keep the top (cap + head)
PODS = (0.85, 0.85, 0.15, 0.0)     # Sky podcast (360p): crop the monitor on the left that shows match pictures
CCS = (0.72, 0.72, 0.0, 0.0)       # Sky comms cam: score bug bottom-centre -> keep the top-left (Carragher)
SAFE = {PK: PKS, POD: PODS, CC: CCS}
BANNED = []                             # no match footage at all: PL / UEFA / Nations League broadcasts are photos only (channel rule)
NOFACE = ()
WEB = f"{ROOT}/assets/photos/web"

def Vk(a): return V(PK, a, a + 2.5)    # Klopp at the DFB desk (static camera, 720p): short windows only
POOLS = {
 "kl_dfb":  [Vk(t) for t in (30.0, 121.0, 252.0, 402.0, 452.0, 520.0, 642.0, 762.0, 851.0, 802.0, 182.0)],
 "kl_lfc":  P("kl_hood", "kl_wave", "kl_arms", "kl_jacket", "kl_red", "kl_cap", "kl_fist", "kl_cheer", "kl_smile40", "kl_laugh", "kl_heart", "kl_vvd", "kl_train", "kl_ball"),
 "wl_doubt": P("wl_walk_down", "ger_sad_face", "wl_face", "wl_back7", "wl_stairs", "ger_sit", "wl_red1", "wl_train", "wl_anfield", "wl_red0"),
 "wl_good": P("wl_cele8", "wl_cele7", "wl_cele1", "wl_cele5", "wl_cele6", "wl_cele13", "wl_cele19", "wl_cele20", "wl_run29", "wl_run46"),
 "lev":     P("lev_inv4", "lev_shout", "lev_shield", "lev_run", "lev_cele17", "lev_cele18", "lev_27", "lev_cele10", "lev_23", "lev_inv14"),
 "ger":     P("ger_fist", "ger_cele9", "ger_cele12", "ger_run3", "ger_slide", "ger_point", "ger_purple21", "ger_25", "ger_29", "ger_side7", "ger_walk18", "ger_back17"),
 **{f"kv{t}": [V(PK, float(t), t + 2.5)] for t in (30, 121, 252, 452, 520, 642, 182, 402, 762, 851)},   # one 2.5 s window each (rights: max ~3 s per take)
 "cc_a":    [V(CC, 5.0, 7.5), V(CC, 9.5, 12.0)],     # Carragher in the Anfield commentary box before kick-off (1080p)
 "cc_b":    [V(CC, 232.0, 234.5), V(CC, 236.0, 238.5)],
 "cc_pre":  [V(CC, 50.0, 52.6)],   # Carragher in the box seconds before the Wirtz goal; runs straight into the bite at 56.3
 "pod_b":   [V(POD, 240.0, 242.5), V(POD, 300.0, 302.5)],
 "car":     P("car_sky", "car_box2", "car_anf", "car_sky2", "car_box"),
}

SEQ = [
 # ---------------------------------------------------------------- cold open (owner, 03/12): Carragher's real interview first, then fast cuts
 SB(POD, 221.95, 8.7, [(0.0, 6.4, "The reason I worry is, I don't think Florian Wirtz is in poor form since he came to Liverpool.", "Jamie Carragher"),
                       (6.5, 8.65, "I actually think *what we're seeing is what he is.*", None)],
    l3=("Jamie Carragher", "The Jamie Carragher Podcast · Sky Sports · 20 September 2026"), safe=PODS, zcap=1.0, fo=0.15, after="@car_sky", vcut=12, punch=False),
 L("i01", F(.12, "cc_a"), F(.17, "@wl_stairs", cut=12), F(.12, "pod_b"), F(.17, "@wl_train_oct", cut=12), F(.12, "pod_b"),
      PLT(.28, "impact", big="£116M", label="British record fee · Liverpool, June 2025", **bgfit("lev_cele18"), size=300, sfx="hit", focus=(0.3, 0.35)), music="drone"),
 L("i02", F(.45, "@kl_red,kl_cap,kl_sit,kl_fist,kl_cry,kl_cap2", cut=3.3), F(.12, "kv30", L3("Jürgen Klopp", "Germany head coach · since July 2026", a=0.3, b=-0.1)),
      F(.31, "@kl_jacket,kl_arms,kl_suit,kl_train", cut=3.4), F(.12, "kv121")),
 L("i03", F(.32, "@kl_dfb_712", SL("16 · 11 · 2026 — Berlin", a=0.3, b=-0.2), cut=12),
      F(.36, "@ger_cele26", SC("GER", "5 – 0", "NED", "FT · Berlin · 16.11.2026", "Wirtz · two goals", a=0.3), cut=12), F(.32, "@ger_fist", cut=12)),
 SB(PK, 709.45, 9.45, [(0.0, 4.2, "But Flo will take *this confidence* from here back there,", "Jürgen Klopp · 16 November 2026"),
                       (4.25, 9.4, "and step by step he'll become *the player Liverpool signed.*", None)], safe=PKS, zcap=1.6, after="@kl_int52,kl_hand,kl_eye,kl_sit2", vcut=3.2, punch=False),
 L("i04a", F(.33, "cc_pre", SL("22 · 11 · 2026 — Anfield", a=0.3, b=-0.2)), F(.67, "@wl_mu_fans", cut=12)),
 SB(CC, 56.3, 3.0, [(0.0, 2.95, "And it's *Florian Wirtz!*", "Sky Sports commentary · Liverpool 4–0 Man Utd")], safe=CCS, punch=False, zcap=1.25, tail=0.0),
 L("i04b", F(.5, "@wl_cele5,wl_cele6", SL("25 · 11 · 2026 — Bruges", a=0.3, b=-0.2), cut=12), F(.5, "@anf_sign", cut=12)),
 CARD("title", 3.2, sfx="title", kicker="A football story", l1="Liverpool Fans Gave Up on Wirtz.", l2="<i>Klopp Never Did.</i>",
      sub="2025 · £116 million &nbsp;·&nbsp; 2026 · One hope", photo=ph("kl_bw"), pos="50% 30%"),
 # ---------------------------------------------------------------- 01 · the weight
 CARD("chapter", 2.9, num="01", date="Summer 2025 — Liverpool", title="The<br>Weight", synopsis="A British record fee, and a dressing room in mourning.", photo=ph("lev_head"), pos=chap("lev_head")),
 L("n05", F(.55, "@lev_inv4,lev_shout,lev_shield", SL("June 2025 — From Leverkusen to Liverpool", a=0.3, b=-0.2), cut=12), F(.45, "@lev_run,lev_cele17", cut=12)),
 L("n06", PLT(.55, "print", photo=ph("jota_up"), caption="Diogo Jota, 1996 – 2025.", meta="Liverpool FC", pos=obj_pos("jota_up", 1112, 690, 0.4), bw=True, rot=-0.8, amp=0.05, sfx=None),
      F(.45, "@jota_20,jota_heart", cut=12)),
 L("n07", F(1, "@wl_back7,wl_red1", SL("October 2025 — Three defeats in a row", a=0.3, b=-0.2), cut=12)),
 L("q02", PLT(1, "quote", text="A <em>once-in-a-century</em> talent. At some point he'll show that in every game again, just as he did at Leverkusen.",
               who="Jürgen Klopp on Florian Wirtz · German media · October 2025 · translated", **bgfit("kl_portrait"), size=70)),
 # ---------------------------------------------------------------- 02 · the doubt
 CARD("chapter", 2.9, num="02", date="August – September 2026", title="The<br>Doubt", synopsis="A Liverpool legend says what many fans are thinking.", photo=ph("ger_sad_face"), pos=chap("ger_sad_face")),
 L("n09", F(.32, "@iraola_crest", L3("Andoni Iraola", "Liverpool head coach · since June 2026", a=0.3, b=-0.1), cut=12), F(.26, "@ger_7", cut=12),
      F(.42, "@kl_dfb_300", SL("24 · 07 · 2026 — Germany head coach, until 2030", a=0.3, b=-0.2), cut=12)),
 L("n10", F(.55, "@wl_walk_down,wl_face", SC("NEW", "2 – 2", "LIV", "FT · St James' Park · 23.08.2026", "Wirtz · off after 63 minutes", a=0.3), cut=12),
      F(.45, "@car_box,car_sky2", L3("Jamie Carragher", "Sky Sports · Liverpool, 1996 – 2013", a=0.3, b=-0.1), cut=12)),
 L("q03", PLT(1, "quote", text="I don't see where he fits in at all. <em>You can't keep going with it.</em>", who="Jamie Carragher · Monday Night Football, Sky Sports · 24 August 2026", **bgfit("car_play"), size=88)),
 L("n11", F(1, "@kl_laugh50", cut=12)),
 L("q04", PLT(1, "quote", text="He is beyond any doubt. But Jamie Carragher, Gary Neville and so on are, of course, always <em>the first ones to get nervous</em> in England.",
               who="Jürgen Klopp · Sky Germany · August 2026 · translated", **bgfit("kl_laugh"), size=64)),
 L("n12", F(1, "@wl_anfield", SC("BOU", "0 – 1", "LIV", "FT · Vitality Stadium · 20.09.2026", "Wirtz · \"really poor again\"", a=0.3), cut=12)),
 L("q05", PLT(1, "quote", text="That was one of the poorest I've ever seen him in a Liverpool shirt. <em>Wirtz would not be in my Liverpool team.</em>",
               who="Jamie Carragher · The Jamie Carragher Podcast, Sky Sports · 20 September 2026", **bgfit("car_anf"), size=70)),
 L("n13", PLT(.62, "impact", big="One<br>hope", label="Carragher · Klopp is now the Germany manager", **bgfit("kl_hood2"), size=250, sfx="hit", focus=(0.3, 0.35)),
      F(.38, "@ger_sit,ger_pink17", cut=12)),
 # ---------------------------------------------------------------- 03 · the stubborn one
 CARD("chapter", 2.9, num="03", date="September – October 2026", title="The<br>Stubborn One", size=150, synopsis="Klopp defends his player, and loses.", photo=ph("kl_presser"), pos=chap("kl_presser"), music="beat"),
 L("n14", F(.85, "@ger_purple12,ger_25", SC("NED", "1 – 1", "GER", "FT · Amsterdam · September 2026", "Gakpo · stoppage time", a=0.3), cut=12), F(.15, "kv252")),
 L("q06", PLT(1, "quote", text="He came at the worst of all moments. To come in and <em>pull the chestnuts out of the fire</em> is impossible.",
               who="Jürgen Klopp on Florian Wirtz · before Germany v Greece · September 2026 · translated", **bgfit("kl_dark"), size=74)),
 L("n15", F(1, "@ger_sad_ground", SC("GER", "0 – 1", "GRE", "FT · Nations League · September 2026", "Wirtz · 25 minutes off the bench", a=0.3), cut=12)),
 L("n16", F(.45, "@ger_point", SL("01 · 10 · 2026 — Munich", a=0.3, b=-0.2), cut=12),
      F(.55, "@ger_cele9,ger_slide", SC("GER", "2 – 0", "SRB", "FT · Allianz Arena · 01.10.2026", "Wirtz 61' · Klopp's first win", a=0.3), cut=12)),
 L("n17", F(1, "@wl_red0,wl_shoot_ucl", SC("LIV", "0 – 3", "MCI", "FT · Anfield · 11.10.2026", "Wirtz · off after 66 minutes", a=0.3), cut=12)),
 L("q07", PLT(1, "quote", text="Liverpool have given him enough chances, and <em>he has to come out of the team.</em>", who="Jamie Carragher · Sky Sports · 11 October 2026", **bgfit("car_play2"), size=90)),
 L("n18", PLT(1, "impact", big="66'", label="Liverpool 0–3 Man City · Wirtz substituted", **bgfit("anf_crowd"), size=330, sfx="hit", focus=(0.3, 0.35))),
 # ---------------------------------------------------------------- 04 · the turn
 CARD("chapter", 2.9, num="04", date="November 2026", title="The<br>Turn", synopsis="Four games, two countries, one player who starts to smile.", photo=ph("ger_cele12"), pos=chap("ger_cele12")),
 L("n19", F(.5, "@wl_pal_clap", SC("CRY", "1 – 3", "LIV", "FT · Selhurst Park · 08.11.2026", "Wirtz · goal and assist", a=0.3), cut=12),
      F(.5, "@ger_run3,ger_warm", SC("SRB", "1 – 3", "GER", "FT · Belgrade · 13.11.2026", "Wirtz · goal", a=0.3), cut=12)),
 L("n20", F(.2, "kv452"), F(.8, "@ger_back17,ger_walk18", SC("GER", "5 – 0", "NED", "FT · Berlin · 16.11.2026", "Wirtz 60' 71' · Germany top the group", a=0.3), cut=12)),
 SB(PK, 611.15, 7.45, [(0.0, 2.6, "I only knew him from TV.", "Jürgen Klopp"), (2.65, 7.4, "The first time I saw him on the pitch, *I was shocked at how good he is.*", None)],
    l3=("Jürgen Klopp", "Germany head coach · 16 November 2026"), safe=PKS, zcap=1.6, after="@ger_03,ger_21", vcut=12, punch=False),
 L("n21", F(.18, "kv520"), F(.82, "@ger_studio", cut=12)),
 # ---------------------------------------------------------------- 05 · the proof
 CARD("chapter", 2.9, num="05", date="22 – 25 November 2026", title="The<br>Proof", synopsis="Six days after Berlin, Liverpool see it too.", photo=ph("wl_mu_run"), pos=chap("wl_mu_run")),
 L("n22", F(.5, "@wl_mu_wide", SL("22 · 11 · 2026 — Anfield", a=0.3, b=-0.2), cut=12), F(.5, "@wl_mu_keeper", cut=12)),
 L("n23", F(.32, "@wl_jump", SC("LIV", "4 – 0", "MUN", "FT · Anfield · 22.11.2026", "Yoro sent off, 8' · Wirtz 13'", a=0.3), cut=12), F(.26, "@wl_cele1,wl_cele13", cut=12),
      PLT(.42, "impact", big="10", label="Chances created · most in a PL game since David Silva, 2015 · Opta", **bgfit("wl_mu_hug"), size=340, sfx="hit", focus=(0.3, 0.35))),
 L("n24", F(1, "@bru_stadium", SL("24 · 11 · 2026 — Bruges", a=0.3, b=-0.2), cut=12)),
 SB(WPC, 15.55, 9.0, [(0.0, 3.4, "And yeah, I think you could say", "Florian Wirtz"), (3.45, 8.9, "that I'm in *the best form* since I arrived here.", None)],
    l3=("Florian Wirtz", "Liverpool press conference · 24 November 2026"), visual="@wl_pc_smile", vcut=12),   # UEFA backdrop: audio only, photo on screen
 L("n25", F(1, "@wl_hood,wl_cele19", cut=12)),
 SB(WPC, 475.45, 7.1, [(0.0, 2.6, "And I always believed in myself.", "Florian Wirtz"), (2.65, 7.0, "I knew my qualities, *and I know them now.*", None)], visual="@wl_cele8", vcut=12),
 L("n26", F(.36, "@wl_bru_shot", SC("BRU", "0 – 3", "LIV", "FT · Jan Breydel · 25.11.2026", "Wirtz 79' · goal of the day shortlist", a=0.3), cut=12),
      F(.24, "@wl_cele20,wl_run46", cut=12), PLT(.40, "impact", big="6", label="Goals in 18 days · five games · club and country", **bgfit("wl_cele7"), size=360, sfx="hit", focus=(0.3, 0.35))),
 # ---------------------------------------------------------------- 06 · the honest part
 CARD("chapter", 2.9, num="06", date="December 2026", title="The Honest<br>Part", size=150, synopsis="Klopp is not the only reason. And a month is not a season.", photo=ph("kl_hood"), pos=chap("kl_hood")),
 L("n27", F(.45, "@kl_dfb_640", cut=12), F(.55, "@iraola_pc", cut=12)),
 SB(WPC, 670.3, 12.75, [(0.0, 5.0, "Yeah, he's bringing me back", "Florian Wirtz on Andoni Iraola"), (5.05, 12.7, "in a place where *I was maybe two years ago.*", None)], visual="@wl_pc_iraola", vcut=12),
 L("n28", F(.55, "@wl_pal_team", cut=12), F(.45, "@wl_run29,iraola_lfc", cut=12)),
 # ---------------------------------------------------------------- verdict
 L("n29", F(.3, "@kl_smile40", cut=12), F(.3, "@kl_wave,kl_vvd", cut=12),
      PLT(.4, "impact", big="Never<br>did.", label="Jürgen Klopp · Florian Wirtz · 2025 → 2026", **bgfit("kl_heart"), size=250, sfx="hit", focus=(0.3, 0.35)), music="finale", pad=1.4),
 CARD("end", 7.0, sfx=None, title="Liverpool Fans Gave Up<br>on Wirtz. <i>Klopp<br>Never Did.</i>", next=ph("anf_night"),
      next_title="Mourinho Was Right About <i>Real Madrid.</i>",
      credits="Footage: DFB press conference (via BILD) · photos: Liverpool FC (liverpoolfc.com), press photography via Pinterest · quotes: Sky Sports, Sky Germany, German media — full credits in the description<br>Narration: AI voice · Music: AI-generated"),
]

ALT = os.environ.get("ALT_END") == "1"   # Real Madrid lose to Real Sociedad (2 Dec): the verdict cannot lean on the streak
if ALT: SEQ = [dict(x, line="n41b") if x.get("line") == "n41" else x for x in SEQ if x.get("line") != "n42"]

def main():
    scenes = []; vo = []; music = [{"track": "drone", "start": 0}]; t = 0.0; n = 0
    def add(d, sid, **k):
        nonlocal t; scenes.append({"id": sid, "start": t, "dur": d, **k}); t += d
    for it in SEQ:
        if it.get("card"):
            if it.get("music"): music.append({"track": it["music"], "start": t})
            add(it["d"], f"k{n:02d}", plate={"comp": it["comp"], "p": it["p"], "focus": it["focus"], "amp": it["amp"]}, sfx=it["sfx"], card=it["comp"]); n += 1; continue
        if it.get("sb"):
            add(it["d"] + it.get("tail", 0.0), f"c{n:02d}", sb=it, nat={"src": R(it["src"]), "ss": it["ss"], "d": it["d"], "fo": it.get("fo", 0.35)}); n += 1; continue
        if it.get("montage"):
            music.append({"track": it["music"], "start": t})
            add(sum(x[-1] for x in it["items"]), f"m{n:02d}", montage=it); n += 1; continue
        if it.get("music"): music.append({"track": it["music"], "start": t})
        d = DUR[it["line"]] + 0.2 + it.get("pad", 0.0); Wt = sum(p["w"] for p in it["parts"])
        vo.append({"file": it["line"] + ".mp3", "start": t + 0.12, "dur": DUR[it["line"]]})
        for k, p in enumerate(it["parts"]):
            add(d * p["w"] / Wt, f"n{n:02d}", part=p, **({"text": TEXT[it["line"]], "vo0": t + 0.12, "vod": DUR[it["line"]]} if k == 0 else {})); n += 1
    for s in scenes: s["f0"] = round(s["start"] * FPS)
    for a, b in zip(scenes, scenes[1:]): a["nf"] = b["f0"] - a["f0"]
    scenes[-1]["nf"] = round(scenes[-1]["dur"] * FPS)
    out = []
    for idx, s in enumerate(scenes):
        s["start"] = s["f0"] / FPS; s["dur"] = s["nf"] / FPS; D = s["dur"]; nf = s["nf"]
        sc = {k: s[k] for k in ("id", "f0", "nf", "start", "dur")}; sc.update({k: s[k] for k in ("text", "vo0", "vod", "nat") if k in s})
        ovs = []; sfx = []; shots = []
        def ov(comp, a, b, **p):
            a = a if a >= 0 else D + a; b = D if b is None else (b if b > 0 else D + b)
            ovs.append({"file": gfx("ov", comp, **p), "t0": round(a, 2), "t1": round(min(D, b), 2)})
        nxt = scenes[idx + 1] if idx + 1 < len(scenes) else None
        if "plate" in s or ("part" in s and "plate" in s["part"]):
            pl = s.get("plate") or {"comp": s["part"]["plate"], "p": s["part"]["p"], "focus": s["part"]["focus"], "amp": s["part"]["amp"]}
            amp = pl["amp"] if pl["amp"] != 0.05 else AMP.get(pl["comp"], 0.05)
            focus = pl["focus"] if tuple(pl["focus"]) != (0.5, 0.5) else FOCUS.get(pl["comp"], (0.5, 0.5))
            shots.append(plate_shot(pl["comp"], nf, states=(s.get("part") or {}).get("states"), focus=tuple(focus), amp=amp, **pl["p"]))
            snd = s.get("sfx") if "plate" in s else s["part"].get("sfx")
            if snd: sfx.append([snd, 0.0])
        elif "montage" in s:
            its = s["montage"]["items"]; fr = [round(x[-1] * FPS) for x in its]; fr[-1] += nf - sum(fr)
            for x, f in zip(its, fr):
                if x[0] == "duo":
                    shots.append(plate_shot("duo", f, photos=[{"photo": f"p/{n}", "pos": obj_pos(n, 955, 1080)} for n in x[1]], amp=0.03))
                else:
                    USED[x[0]["key"]] = USED.get(x[0]["key"], 0) + 1; shots.append(make_shot(x[0], f, None))
            ov("slate", 0.15, D - 0.2, text=s["montage"]["slate"])
        elif "sb" in s:
            sb = s["sb"]
            if sb.get("visual"): shots = allocate(sb["visual"], nf, sb.get("vcut", 3.4))
            elif False:
                shots = [{"kind": "video", "src": R(AR), "ss": sb["ss"], "frames": nf, "slow": 1.0, "pillar": "crop=iw:ih*0.80:0:0", "grade": "color"}]
            else:   # real sync soundbite: medium close-up, then a punch-in on the next phrase
                pc = ([round(t * FPS) for t in sb["punch"]] if isinstance(sb["punch"], (list, tuple)) else
                      [round(p[0] * FPS) - 1 for p in sb["phrases"][1:]] if sb["punch"] else [])   # punch: True (on each phrase), False, or explicit times
                vc = [round(v * FPS) for v in sb.get("vcuts", ())]
                nfv = min(nf, round(sb["vmax"] * FPS)) if sb.get("after") else nf   # video for the first vmax s only, then photos (rights: no take over ~3 s)
                cuts = sorted(set([0] + [c for c in pc + vc if c < nfv] + [nfv])); k = 0
                for j in range(len(cuts) - 1):
                    a, b = cuts[j], cuts[j + 1]
                    if a in pc: k += 1
                    br = any(round(r0 * FPS) <= a < round(r1 * FPS) for r0, r1 in sb.get("broll", ()))
                    sh = {"kind": "video", "src": R(sb["src"]), "ss": round(sb["ss"] + a / FPS, 2), "a": sb["ss"], "frames": b - a, "slow": 1.0,
                          "safe": sb.get("safe") or SAFE.get(sb["src"]), "grade": "color", "shot": "tight" if (k % 2 and not br) else "talk", "move": "in",
                          "zcap": min(sb.get("zcap", 9.0), (1.22 if br else 9.0))}
                    if PK in sh["src"]: sh["maxmag"] = 2.5
                    f = faces.face_box(sh["src"], round(sh["ss"] + (b - a) / FPS / 2, 1), camera.safe_crop(sh)); sh["face0"] = sh["face1"] = f
                    shots.append(camera.plan(sh))
                if nfv < nf: shots += allocate(sb["after"], nf - nfv, sb.get("vcut", 12))
            ov("shade", 0, None)
            for (a, b, txt, who) in sb["phrases"]: ov("sub", a, b, text=txt, **({"who": who} if who else {}))
            if sb.get("slate"): ov("slate", 0.2, 3.4, text=sb["slate"])
            if sb.get("l3"): ov("l3", 0.3, min(D - 0.2, 5.0), name=sb["l3"][0], role=sb["l3"][1], bottom=250, shade=False)
        else:
            p = s["part"]; shots = allocate(p["pools"], nf, p["cut"])
            for (comp, pp, a, b) in p["ovs"]:
                ov(comp, a, b, **pp)
                if comp in ("l3", "score"): sfx.append(["tick", max(0.0, a if a >= 0 else D + a)])
        if any(o["file"].endswith("_l3.png") for o in ovs):
            for x in shots:
                if x["kind"] in ("video", "photo") and x.get("face0"):
                    x["frx"] = 0.6; x.update(camera.plan({k: v for k, v in x.items() if k not in ("z0", "z1", "fx0", "fx1", "fy0", "fy1")}))
        sc.update(shots=shots, ovs=ovs, sfx=sfx)
        if s.get("card") in ("chapter", "title", "end"): sc["fin"] = 0.45
        if nxt and nxt.get("card") in ("chapter", "end"): sc["fout"] = 0.35
        out.append(sc)
    for sc in out:
        for x in sc["shots"]:
            if x["kind"] != "video": continue
            t0, t1 = x["ss"], x["ss"] + x["frames"] / FPS / x.get("slow", 1)
            for src, a, b in BANNED:
                assert not (x["src"] == R(src) and t0 < b and t1 > a), f"{sc['id']}: banned UEFA/PL archive {src} {a}-{b}"
    total = (scenes[-1]["f0"] + scenes[-1]["nf"]) / FPS
    json.dump({"fps": FPS, "total": total, "scenes": out, "vo": vo, "music": music, "name": "liverpool-fans-gave-up-on-wirtz-klopp-never-did-EN"}, open(f"{B3}/timeline.json", "w"), indent=1, ensure_ascii=False)
    json.dump(GFX, open(f"{B3}/gfx.json", "w"), indent=1, ensure_ascii=False); faces.save()
    sh = [x for s in out for x in s["shots"]]; tot = sum(x["frames"] for x in sh)
    kinds = {}
    for x in sh: kinds[x["kind"]] = kinds.get(x["kind"], 0) + x["frames"] / FPS
    print(f"{len(out)} scenes · {total / 60:.2f} min · {len(sh)} shots · avg {tot / FPS / len(sh):.2f}s · " + " · ".join(f"{k} {v:.0f}s" for k, v in kinds.items()))
    rep = {k: v for k, v in USED.items() if v > 1}
    print("reused:", sorted(rep.items(), key=lambda x: -x[1])[:20])
    print("photos never used:", [x["name"] for p in POOLS.values() for x in p if x["kind"] == "pic" and x["key"] not in USED][:30])
if __name__ == "__main__": main()
