#!/usr/bin/env python3
"""Timeline for "Ian Wright Was Right About Bruno Fernandes" (v3 style: Cinema + Revista, photo-led, smooth camera).
Sources: AFTV interview, Arsenal club videos, fan-phone clip, post-match interview audio, Pinterest photos. No match footage.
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
FIX = {}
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
    if m["kind"] == "print": m = {**m, "kind": "full"}   # owner, Dec 2026: no framed prints, every photo full-bleed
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
    if k == 1:   # nothing to pair with: full-bleed, framed on the face
        sh = {"kind": "photo", "src": f"{PHD}/p/{n}.jpg", "frames": frames, "face0": m["face"], "face1": m["face"], "grade": "color", "shot": "photo", "amp": 0.08}
        return camera.plan(sh, _rot[0])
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
def SB(src, ss, d, phrases, l3=None, slate=None, visual=None, punch=True, tail=0.0, vcuts=(), broll=(), zcap=9.0, fo=0.35, safe=None, vcut=3.4, after=None, vmax=3.0, pillar=None):
    """tail: seconds of picture after the voice ends (L-cut, nat audio stops at d); vcuts: extra picture cuts (s) where the source itself cuts;
    broll: (t0, t1) ranges that are b-roll in the source (wider, gentler framing); zcap: max zoom for the whole bite"""
    return {"sb": True, "src": src, "ss": ss, "d": d, "phrases": phrases, "l3": l3, "slate": slate, "visual": visual, "punch": punch, "tail": tail,
            "vcuts": vcuts, "broll": broll, "zcap": zcap, "fo": fo, "safe": safe, "vcut": vcut, "after": after, "vmax": vmax, "pillar": pillar}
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



# ================================================================== Ian Wright Was Right About Bruno Fernandes
STF, STF2, DOAC = "stf72", "stf132", "doac"
PK = "__no_presser__"
STFS = (0.88, 0.88, 0.12, 0.10)       # Stick to Football: show logo + Sky Bet top-left -> crop it out
SAFE = {STF: STFS, STF2: STFS}
BANNED = []                           # no match footage (Everton, Brighton, Coventry): photos + our graphics only
NOFACE = ()
POOLS = {
 "doac_a": [V(DOAC, 1500.0, 1502.5)], "doac_b": [V(DOAC, 3000.0, 3002.5)], "doac_c": [V(DOAC, 2400.0, 2402.5)],
 "stf2_a": [V(STF2, 4300.0, 4302.5)], "stf_a": [V(STF, 3640.0, 3642.5)],
}
Q = lambda n: bgfit(n)

SEQ = [
 # ---------------------------------------------------------------- cold open: the argument, in its real order (Wright asks, Keane answers)
 SB(STF, 3700.3, 3.1, [(0.0, 3.05, "…brought them back into the game? *Who's bringing you guys back into the game?*", "Ian Wright")],
    l3=("Ian Wright", "Stick to Football · 27 February 2025"), safe=STFS, zcap=1.4, punch=False, fo=0.12),
 SB(STF, 3725.4, 2.3, [(0.0, 2.25, "I said *talent is not enough.*", "Roy Keane")], visual="@k_pundit", vcut=12, fo=0.15, tail=0.3),
 L("i01", F(.2, "@w_back8", SL("Ian Wright · Arsenal, 1991 – 1998", a=0.3, b=-0.2), cut=12), F(.2, "@k_capt", SL("Roy Keane · Manchester United captain, 1997 – 2005", a=0.3, b=-0.2), cut=12),
      F(.2, "@b_back8,b_back8b", cut=12), F(.2, "@w_ears,w_jvc", cut=12), F(.2, "@k_point,k_arm", cut=12), music="drone"),
 L("i02", PLT(1, "timeline", title="MOST ASSISTS IN A PREMIER LEAGUE SEASON", sfx="whoosh",
          states=[(0.0, dict(hi=0)), (2.6, dict(hi=1)), (5.2, dict(hi=2))],
          items=[[ph("h_00"), "HENRY · 20", "Arsenal · 2002/03"], [ph("kdb_04"), "DE BRUYNE · 20", "Manchester City · 2019/20"],
                 [ph("b_cele07"), "FERNANDES · 21", "Manchester United · 2025/26"]], hi=0)),
 L("i03", F(.5, "@b_jacket,b_dark", cut=12), F(.5, "@k_beard,k_play", cut=12)),
 L("i04", F(.25, "@u_dejected", cut=12), F(.25, "@p_22", cut=12),
      PLT(.25, "impact", big="11", label="Premier League games without a win · worst run since 1989/90", **Q("p_23"), size=380, sfx="hit", focus=(0.3, 0.35)),
      F(.25, "@ot_aerial,ot_aerial2", SL("Goodison Park — February 2025", a=0.6, b=-0.2), cut=12)),
 CARD("title", 3.4, sfx="title", kicker="A football story", l1="Ian Wright Was Right", l2="<i>About Bruno Fernandes.</i>",
      sub="2025 · \"Who's bringing you back?\" &nbsp;·&nbsp; 2026 · 21 assists", photo=ph("b_roar"), pos="50% 30%"),
 # ---------------------------------------------------------------- 01
 CARD("chapter", 2.9, num="01", date="22 – 27 February 2025", title="Two Men,<br>One Game", synopsis="A draw at Everton, and an argument on a sofa.", photo=ph("k_hood"), pos=chap("k_hood")),
 L("n01", F(.5, "@b_fk,b_31", SC("EVE", "2 – 2", "MUN", "FT · Goodison Park · 22.02.2025", "Fernandes free-kick · Ugarte late on", a=0.3), cut=12), F(.5, "@b_shoot", cut=12)),
 L("n02", F(.5, "@k_portrait,k_19", cut=12), F(.5, "@w_mod2", SL("Stick to Football · 27 February 2025", a=0.3, b=-0.2), cut=12)),
 SB(STF, 3677.4, 3.9, [(0.0, 2.4, "I see these boys, I think you're *imposters.*", "Roy Keane"), (2.5, 3.85, "No, bro. *Not Bruno.*", "Ian Wright")], safe=STFS, zcap=1.6, punch=False, fo=0.15, after="@k_suit,k_troph4", vcut=12),
 L("n03", F(.35, "@k_troph", cut=12), F(.35, "@k_giggs", cut=12), F(.3, "@k_ron", cut=12)),
 L("n04", F(.25, "@w_mod1", cut=12), F(.25, "@b_head,b_down", cut=12), F(.25, "@w_hat", cut=12), F(.25, "@b_bw", cut=12)),
 # ---------------------------------------------------------------- 02
 CARD("chapter", 2.9, num="02", date="2020 — 2023", title="The Weight<br>of the Armband", size=140, synopsis="A creator who takes every risk, and a captain who shows every frustration.", photo=ph("b_armshout"), pos=chap("b_armshout"), music="beat"),
 L("n05", F(.2, "@b_sporting", SL("January 2020 — from Sporting", a=0.3, b=-0.2), cut=12), F(.27, "@b20_cele,b20_ears", cut=12), F(.27, "@b20_drib,b20_slide", cut=12), F(.26, "@b20_kneel,b20_back", cut=12)),
 L("n06", F(.5, "@b_20,b_fist", cut=12), F(.5, "@k_22", cut=12)),
 CARD("quote", 6.0, sfx="hit", text="The first thing I would do after today is <em>take the captaincy off him.</em>", who="Roy Keane · Sky Sports · after Man Utd 0–3 Man City, 29 October 2023", **Q("k_suit2"), size=74),
 L("n07", F(.45, "doac_a", L3("Bruno Fernandes", "The Diary of a CEO · 25 May 2026", a=0.2, b=-0.1)), F(.55, "@b_clap,b_clap29", cut=12)),
 SB(DOAC, 3685.2, 8.0, [(0.0, 3.9, "Something that I've never dreamed about… you can have many dreams,", "Bruno Fernandes"), (4.0, 7.95, "but you don't dream about *being the captain of your club.*", None)],
    zcap=1.5, punch=False, after="@b20_corner,b_ron", vcut=12),
 L("n08", F(.5, "@w_jvc2", cut=12), F(.5, "@b_run,b_10", cut=12)),
 # ---------------------------------------------------------------- 03
 CARD("chapter", 2.9, num="03", date="2025 / 26", title="The Record<br>Nobody Could Argue With", size=110, synopsis="Twenty assists had been the ceiling for twenty years.", photo=ph("b_cele15"), pos=chap("b_cele15")),
 L("n09", F(.25, "@h_pray,h_shout", cut=12), F(.25, "@h_07", cut=12), F(.25, "@kdb_09,kdb_15", cut=12), F(.25, "@kdb_troph,kdb_03", cut=12)),
 L("n10", F(.5, "@m_06,m_04", SC("LIV", "1 – 2", "MUN", "FT · Anfield · 19.10.2025", "Fernandes → Maguire · his first assist", a=0.3), cut=12), F(.5, "@b_kdb", cut=12)),
 L("n11", F(.5, "@a_down,a_crouch", cut=12), F(.5, "@u_cele", cut=12)),
 L("n12", F(1, "@b_roar2", SL("May 2026 — FWA Footballer of the Year · Premier League Player of the Season", a=0.3, b=-0.2), cut=12)),
 L("n13", F(.45, "@b_corner,b_kneel26", SL("24 · 05 · 2026 — Brighton, final day", a=0.3, b=-0.2), cut=12),
      PLT(.55, "impact", big="21", label="Assists · new Premier League record · 2025/26", **Q("b_slide"), size=400, sfx="hit", focus=(0.3, 0.35)), pad=1.2),
 L("n14", F(.5, "@b_slide24,b_cele07b", cut=12), F(.5, "@k_pundit2,k_70b", cut=12)),
 # ---------------------------------------------------------------- 04
 CARD("chapter", 2.9, num="04", date="May – June 2026", title="When Bruno<br>Finally Spoke", size=140, synopsis="A podcast, a phone number, a call.", photo=ph("b_dark2"), pos=chap("b_dark2")),
 L("n15", F(.2, "stf_a"), F(.3, "@k_clap,k_troph3", cut=12), F(.2, "doac_b", L3("Bruno Fernandes", "The Diary of a CEO · 25 May 2026", a=0.2, b=-0.1)), F(.3, "@b_studio,b_studio2", cut=12)),
 SB(DOAC, 4052.0, 8.0, [(0.0, 3.4, "What I don't like is when people *lie about things.*", "Bruno Fernandes"), (3.5, 7.95, "And in this case… basically, *what he said is a lie.*", None)],
    zcap=1.5, punch=False, after="@b_fans,b_jacket2", vcut=12),
 L("n16", F(1, "@b_31b", cut=12)),
 SB(DOAC, 4141.4, 4.2, [(0.0, 4.15, "I even asked *Ole* his number, to text him… to have a word with him.", "Bruno Fernandes")], zcap=1.5, punch=False, after="@b_jacket3", vcut=12),
 L("n17", F(.35, "stf2_a", SL("10 · 06 · 2026 — Stick to Football", a=0.2, b=-0.1)), F(.65, "@k_ron2", cut=12)),
 SB(STF2, 4398.0, 11.5, [(0.0, 3.3, "There was a reaction to what we said on the pod a few weeks ago,", "Roy Keane"), (3.4, 6.9, "and he reached out to me, *he wanted a chat.*", None),
                         (7.0, 11.45, "And you know what I did? I called him. *Lovely chat.*", None)], safe=STFS, zcap=1.6, punch=False, after="@k_beard2,k_70c", vcut=12),
 L("n18", F(.5, "@b_clap3", cut=12), F(.5, "@k_point2", cut=12)),
 # ---------------------------------------------------------------- 05
 CARD("chapter", 2.9, num="05", date="2026 / 27", title="When United<br>Fell Apart Again", size=130, synopsis="A new manager, a relegation fight, and a verdict online.", photo=ph("p_24"), pos=chap("p_24")),
 L("n19", F(.35, "@p_23b", cut=12), F(.3, "@u_dejected2", cut=12), F(.35, "@b_head2,b_down2", cut=12)),
 L("n20", F(.5, "@k_pundit3,k_70d", cut=12), F(.5, "@gn_sky", L3("Gary Neville", "Manchester United, 1992 – 2011", a=0.3, b=-0.1), cut=12)),
 SB(STF2, 4696.8, 3.6, [(0.0, 3.55, "I don't think Bruno's the problem, actually. *He's not the problem.*", "Gary Neville")], l3=("Gary Neville", "Stick to Football · 10 June 2026"), safe=STFS, zcap=1.6, punch=False, fo=0.12, after="@gn_sky2", vcut=12),
 CARD("impact", 3.4, sfx="hit", focus=(0.3, 0.35), big="11", label="Games without a win · Manchester United in the relegation zone", **Q("u_dejected3"), size=380),
 # ---------------------------------------------------------------- 06
 CARD("chapter", 2.9, num="06", date="5 December 2026", title="Saturday", synopsis="Ninety-five minutes late, thirty minutes to change everything.", photo=ph("c_bruno"), pos=chap("c_bruno"), music="finale"),
 L("n21", F(1, "@u_line", SL("05 · 12 · 2026 — Old Trafford · kick-off 95 minutes late", a=0.3, b=-0.2), cut=12)),
 L("n22", F(1, "@c_red,c_19", SC("MUN", "1 – 0", "COV", "8' · Cunha · assist Fernandes", "", a=0.3), cut=12)),
 L("n23", F(.5, "@c_cele", cut=12), F(.5, "@b_roar3", SC("MUN", "3 – 0", "COV", "30' · Fernandes · his 3rd goal involvement", "", a=0.3), cut=12)),
 L("n24", PLT(1, "results", tag="75+ PREMIER LEAGUE GOALS AND 75+ ASSISTS", foot="Bruno Fernandes · 76 goals · 76 assists · the eighth",
          rows=[["Wayne Rooney", "", ""], ["Ryan Giggs", "", ""], ["Steven Gerrard", "", ""], ["Frank Lampard", "", ""], ["Mohamed Salah", "", ""],
                ["Dennis Bergkamp", "", ""], ["Teddy Sheringham", "", ""], ["Bruno Fernandes", "", ""]], photo=ph("b_cele15b"), pos="60% 30%",
          states=[(0.0, dict(n=0)), (6.0, dict(n=1)), (7.0, dict(n=2)), (8.0, dict(n=3)), (9.0, dict(n=4)), (10.0, dict(n=5)), (11.0, dict(n=6)), (12.0, dict(n=7)), (14.5, dict(n=8))], sfx="whoosh")),
 L("n25", F(.5, "@w_bike", cut=12), F(.5, "@b_fans2", cut=12)),
 # ---------------------------------------------------------------- final
 CARD("chapter", 2.9, num="07", date="2025 → 2026", title="What Ian Wright<br>Saw", size=140, synopsis="Same player, two readings, one answer.", photo=ph("w_cap"), pos=chap("w_cap")),
 L("n26", F(.5, "@k_troph2", cut=12), F(.5, "@w_crowd", cut=12)),
 L("n27", F(.35, "@w_troph", cut=12), F(.35, "@b_dark3", cut=12), F(.3, "@b_35", cut=12)),
 SB(STF, 3704.5, 5.5, [(0.0, 3.0, "When we're talking about somebody who can actually do something,", "Ian Wright"), (3.1, 5.45, "to save you lot… *it's Bruno.*", None)],
    safe=STFS, zcap=1.4, punch=False, after="@b_white,b_42a", vcut=12, fo=0.4),
 L("n28", PLT(1, "impact", big="Where<br>would they be?", label="Ian Wright · Roy Keane · Bruno Fernandes · 2025 → 2026", **Q("b_fans3"), size=180, sfx="hit", focus=(0.3, 0.35)), music=None, pad=1.6),
 CARD("end", 7.0, sfx=None, title="Ian Wright Was Right<br><i>About Bruno Fernandes.</i>", next=ph("ot_aerial4"),
      next_title="Wenger Was Right About <i>Arteta All Along.</i>",
      credits="Footage: Stick to Football (The Overlap), The Diary of a CEO · photos: press photography via Pinterest · quotes: Sky Sports, The Overlap, The Diary of a CEO — full credits in the description<br>Narration: AI voice (Cartesia) · Music: AI-generated"),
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
            elif sb.get("pillar"):
                nfv = min(nf, round(sb["vmax"] * FPS))
                shots = [{"kind": "video", "src": R(sb["src"]), "ss": sb["ss"], "frames": nfv, "slow": 1.0, "pillar": sb["pillar"], "grade": "color"}]
                if nfv < nf: shots += allocate(sb["after"], nf - nfv, sb.get("vcut", 12))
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
        if any(x["kind"] == "plate" and "_impact" in str(x.get("states")) for x in shots): sc["flash"] = True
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
    json.dump({"fps": FPS, "total": total, "scenes": out, "vo": vo, "music": music, "name": "ian-wright-was-right-about-bruno-fernandes-EN"}, open(f"{B3}/timeline.json", "w"), indent=1, ensure_ascii=False)
    json.dump(GFX, open(f"{B3}/gfx.json", "w"), indent=1, ensure_ascii=False); faces.save()
    sh = [x for s in out for x in s["shots"]]; tot = sum(x["frames"] for x in sh)
    kinds = {}
    for x in sh: kinds[x["kind"]] = kinds.get(x["kind"], 0) + x["frames"] / FPS
    print(f"{len(out)} scenes · {total / 60:.2f} min · {len(sh)} shots · avg {tot / FPS / len(sh):.2f}s · " + " · ".join(f"{k} {v:.0f}s" for k, v in kinds.items()))
    rep = {k: v for k, v in USED.items() if v > 1}
    print("reused:", sorted(rep.items(), key=lambda x: -x[1])[:20])
    print("photos never used:", [x["name"] for p in POOLS.values() for x in p if x["kind"] == "pic" and x["key"] not in USED][:30])
if __name__ == "__main__": main()
