#!/usr/bin/env python3
"""Timeline for "Wenger Was Right About Arteta All Along" (v3 style: Cinema + Revista, photo-led, smooth camera).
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
FIX = {"ar_sorry": {"face0": [0.52, 0.18, 0.2]}, "kid_13": {"face0": [0.5, 0.3, 0.2]}}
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



# ================================================================== Wenger Was Right About Arteta All Along
AFTV, SORRY, MSG, RET, STAT, VA, WALK = "wenger_aftv", "arteta_sorry", "wenger_message", "wenger_return", "wenger_statue", "wenger_vaplus", "wenger_walker"
PK = "__no_presser__"
AFTVS = (0.62, 0.62, 0.38, 0.08)      # AFTV: logo top-left, burned subtitles at the bottom -> keep Wenger (right) from the chest up
STATS = (0.90, 0.90, 0.10, 0.10)      # Arsenal crest bug top-left
VAS = (0.82, 0.82, 0.0, 0.0)           # VA Plus (360p): logo top-right
WALKS = (0.42, 0.42, 0.50, 0.30)      # book-tour stage, phone UI on the right
SAFE = {AFTV: AFTVS, STAT: STATS, VA: VAS, WALK: WALKS}
BANNED = []                           # no match / flash-interview pictures at all: BT Sport interview is audio only (channel rule)
NOFACE = (RET, WALK)
def Vs(a, b): return V(STAT, a, b)
POOLS = {
 "st_a": [Vs(0.2, 2.6)], "st_b": [Vs(3.0, 5.6)], "st_c": [Vs(9.4, 11.9)], "st_d": [Vs(14.6, 17.1)],
 "ret_a": [V(RET, 19.0, 21.5)],
 **{f"va{i}": [V(VA, t, t + 2.5)] for i, t in ((1, 300.0), (2, 620.0), (3, 1100.0), (4, 1900.0), (5, 1500.0))},
 "walk": [V(WALK, 200.0, 202.5)],
}
Q = lambda n: bgfit(n)

SEQ = [
 # ---------------------------------------------------------------- cold open (v2): Wenger in colour, October 2020, the sentence revealed word by word
 L("c00", F(.34, "va1", ("bigquote", dict(text="I genuinely", rest=" believe yes."), 0.25, None)),
      F(.30, "@wg_close14", ("bigquote", dict(text="I genuinely believe", rest=" yes."), 0.0, None), cut=12),
      F(.36, "va5", ("bigquote", dict(text="I genuinely believe *yes.*", who="ARSÈNE WENGER · ASKED IF ARTETA CAN WIN THE LEAGUE · OCTOBER 2020"), 0.0, None)), music="drone"),
 L("i01", F(.12, "@wg_clasp", SL("October 2020 — Arsène Wenger", a=0.2, b=-0.1), cut=12), F(.13, "va2"), F(.12, "@wg_15", SL("October 2020 — his book tour", a=0.2, b=-0.1), cut=12),
      PLT(.22, "clipping", bg=ph("wg_arms38"), source="SKY SPORTS", date="13 October 2020", text="Arsène Wenger says Arsenal can *win the Premier League* under Mikel Arteta",
          note="Headline · skysports.com", size=56, sfx="paper"),
      F(.12, "va3"), F(.13, "@ar_jacket", cut=12), F(.16, "@ar_coat", cut=12)),
 L("i02", F(.16, "@ar_down", cut=12), F(.15, "@ar_serious", cut=12),
      PLT(.22, "impact", big="15th", label="Premier League · Christmas 2020 · 14 points from 14 games", **Q("ar_walk_down"), size=330, sfx="hit", focus=(0.3, 0.35)),
      F(.15, "@ar_dark2", cut=12), F(.16, "@ar_10", cut=12), F(.16, "@ar_mj", cut=12), pad=0.3),
 L("i03", F(.14, "@ar_17", cut=12), F(.14, "@ar_tunnel", cut=12),
      PLT(.2, "impact", big="20th", label="Premier League · 28 August 2021 · after Man City 5–0 Arsenal", **Q("ar_14"), size=330, sfx="hit", focus=(0.3, 0.35)),
      F(.18, "@ar_w8", SL("2011 — Wenger and his new midfielder", a=0.2, b=-0.1), cut=12), F(.17, "@wg_think", cut=12), F(.17, "@ar_pl_red", cut=12), pad=0.3),
 L("i04", PLT(.55, "timeline", title="THREE SEASONS · THREE TIMES SECOND", sfx="whoosh",
          states=[(0.0, dict(hi=0)), (2.4, dict(hi=1)), (4.8, dict(hi=2))],
          items=[[ph("city23"), "2022/23 · 2nd", "City champions after 248 days of Arsenal on top"], [ph("pep_fist"), "2023/24 · 2nd", "89 points · two short of City"],
                 [ph("liv25"), "2024/25 · 2nd", "Liverpool champions"]], hi=0),
      F(.45, "@ar_hands,ar_think,ar_14b,ar_crest", cut=3.1)),
 CARD("quote", 3.2, sfx="hit", text="<em>Handbrake on.</em>", who="Gary Neville &amp; Jamie Carragher on Arteta's Arsenal · Sky Sports · after Arsenal 1–1 Man City, 21 September 2025",
      **Q("gn_carra"), size=150),
 L("i05", F(.45, "va4"), F(.55, "@wg_point,wg_walk", cut=12), pad=0.4),
 L("i06", F(.12, "@t26_room", SL("19 · 05 · 2026", a=0.2, b=-0.1), cut=12), F(.12, "@t26_02,t26_p4", cut=12), F(.12, "@t26_kiss,t26_13", cut=12),
      PLT(.16, "impact", big="22<br>years", label="Arsenal · champions of England · 2025/26", **Q("t26_lift5"), size=230, sfx="hit", focus=(0.3, 0.35)),
      F(.12, "@wg_build", cut=12), F(.16, "@ar_fa_bus", cut=12), F(.2, "@ar_pl_red2", SL("2011 — Arsenal", a=0.2, b=-0.1), cut=12)),
 CARD("title", 3.4, sfx="title", kicker="A football story", l1="Wenger Was Right", l2="<i>About Arteta All Along.</i>",
      sub="2020 · \"I genuinely believe yes\" &nbsp;·&nbsp; 2026 · Champions", photo=ph("wg_close"), pos="50% 30%"),
 # ---------------------------------------------------------------- 01 · the man Wenger chose
 CARD("chapter", 2.9, num="01", date="2011 — 2019", title="The Man<br>Wenger Chose", size=150, synopsis="A midfielder nobody wanted, a captain, a coach in waiting.", photo=ph("ar_pl_puma"), pos=chap("ar_pl_puma")),
 L("n01", F(.5, "@wg_09,wg_16", SL("31 · 08 · 2011 — Deadline day", a=0.3, b=-0.2), cut=12), F(.5, "@ar_pl_cele,ar_pl_jump", cut=12)),
 L("n02", F(1, "@ar_cap_fa", SL("2014 — Arsenal captain", a=0.3, b=-0.2), cut=12)),
 CARD("quote", 6.2, sfx=None, text="100 per cent… he was <em>a different level of inspiration</em> on how I looked at the game.",
      who="Mikel Arteta, asked if Wenger is the reason he became a manager · November 2021", **Q("ar_portrait"), size=70),
 L("n03", F(.35, "@ar_city", SL("2016 — Manchester City · assistant to Pep Guardiola", a=0.3, b=-0.2), cut=12), F(.3, "@ar_pep_hug", cut=12),
      F(.35, "@wg_corr", SL("2018 — Wenger's last season", a=0.3, b=-0.2), cut=12)),
 L("n04", F(.5, "@emery", L3("Unai Emery", "Arsenal head coach · 2018 – 2019", a=0.3, b=-0.1), cut=12), F(.5, "@ar_02,ar_portrait2", cut=12)),
 # ---------------------------------------------------------------- 02 · the Arsenal Wenger left behind
 CARD("chapter", 2.9, num="02", date="December 2019 — October 2020", title="The Arsenal<br>He Left Behind", size=140, synopsis="Five days on the wrong bench, then the job.", photo=ph("ar_studio"), pos=chap("ar_studio")),
 L("n05", F(.5, "@ar_city2", SC("ARS", "0 – 3", "MCI", "FT · Emirates · 15.12.2019", "Three goals before half-time", a=0.3), cut=12), F(.5, "@emi_aerial", cut=12)),
 L("n06", F(.4, "@ar_sign", SL("20 · 12 · 2019 — Arsenal head coach", a=0.3, b=-0.2), cut=12),
      F(.6, "@ar_shield", SC("ARS", "2 – 1", "CHE", "FA Cup final · Wembley · 01.08.2020", "Semi-final: Arsenal 2–0 Man City", a=0.3), cut=12)),
 L("n07", F(.5, "@wg_stand", cut=12), F(.5, "@ar_touch", cut=12)),
 # ---------------------------------------------------------------- 03 · the cost of believing
 CARD("chapter", 2.9, num="03", date="December 2020 — May 2022", title="The Cost<br>of Believing", size=150, synopsis="Fifteenth, then bottom. And the club still believes.", photo=ph("ar_dark"), pos=chap("ar_dark"), music="beat"),
 L("n08", F(.5, "@ar_point", cut=12), F(.5, "@gn_sky", L3("Gary Neville", "Sky Sports · December 2020", a=0.3, b=-0.1), cut=12)),
 CARD("quote", 4.2, sfx="hit", text="<em>Arsenal look bored.</em>", who="Gary Neville · Sky Sports · 22 December 2020", **Q("gn_sky2"), size=130),
 L("n09", F(1, "@ar_shh,ar_fa20", cut=12)),
 L("n10", F(.3, "@kid_17,kid_01", SL("26 · 12 · 2020 — Boxing Day", a=0.3, b=-0.2), cut=12), F(.4, "@kid_06,kid_12", cut=3.2),
      F(.3, "@kid_10", SC("ARS", "3 – 1", "CHE", "FT · Emirates · 26.12.2020", "Seven league games unbeaten", a=0.3), cut=12)),
 L("n11", F(.6, "@ar_down2", SC("MCI", "5 – 0", "ARS", "FT · Etihad · 28.08.2021", "Three games · no goals · bottom", a=0.3), cut=12),
      PLT(.4, "impact", big="Trust the<br>process", label="August 2021 · the slogan becomes a joke", **Q("ar_cross"), size=170, sfx="hit", focus=(0.3, 0.35))),
 SB(SORRY, 150.9, 4.6, [(0.0, 4.55, "I'm sorry we cannot give the result right now, and *we have to fix it.*", "Mikel Arteta · 28 August 2021")], visual="@ar_sorry", vcut=12),
 L("n12", F(.35, "@kid_13", cut=12), F(.3, "@kid_02,ar_clap15", cut=12),
      PLT(.35, "impact", big="5th", label="2021/22 · bottom in August, fifth in May", **Q("ar_smile"), size=330, sfx="hit", focus=(0.3, 0.35))),
 # ---------------------------------------------------------------- 04 · the night Wenger came home
 CARD("chapter", 2.9, num="04", date="26 December 2022", title="The Night<br>Wenger Came Home", size=140, synopsis="First place, and a name sung again at the Emirates.", photo=ph("wg_emi"), pos=chap("wg_emi")),
 L("n13", F(.4, "@wg_pitch", SL("26 · 12 · 2022 — Emirates Stadium", a=0.3, b=-0.2), cut=12), F(.43, "@emi_night", cut=12), F(.17, "ret_a")),
 L("n14", F(1, "@wg_clap", SC("ARS", "3 – 1", "WHU", "FT · Emirates · 26.12.2022", "Saka · Martinelli · Nketiah", a=0.3), cut=12)),
 SB(RET, 14.0, 2.9, [], slate="Arsenal supporters · Emirates · 26 December 2022", zcap=1.0, punch=False, fo=0.5),
 L("n15", F(.5, "@wg_00,wg_coat", cut=12), F(.5, "@ar_clap,ar_train", cut=12)),
 # ---------------------------------------------------------------- 05 · three seasons
 CARD("chapter", 2.9, num="05", date="2023 — 2025", title="Three Seasons<br>Of Second", size=140, synopsis="The team is ready. The doubt changes shape.", photo=ph("ar_arms"), pos=chap("ar_arms")),
 L("n16", F(.3, "@pep_ucl,pep_11,pep_pl", SL("2022/23 — 248 days on top · second", a=0.3, b=-0.2), cut=12), F(.3, "@haal_pl,city_b", cut=3.0),
      PLT(.4, "impact", big="89", label="Arsenal points in 2023/24 · Manchester City 91", **Q("t26_flag"), size=360, sfx="hit", focus=(0.3, 0.35))),
 L("n17", F(.24, "@ar_arms2", cut=12), F(.3, "@raya_01", cut=12), F(.16, "@raya_00", cut=12),
      PLT(.3, "impact", big="3", label="Golden Gloves in a row · David Raya · 2024 – 2026", **Q("raya_08"), size=380, sfx="hit", focus=(0.3, 0.35))),
 L("n19", F(1, "@wg_old19", cut=12)),
 SB(AFTV, 24.9, 9.3, [(0.0, 2.6, "Honestly, *I'm very confident.*", "Arsène Wenger"), (2.7, 5.4, "Maybe because I'm not involved, but…", None),
                      (5.6, 9.25, "I'm very confident *we will do that.*", None)],
    l3=("Arsène Wenger", "to AFTV · January 2026"), safe=AFTVS, zcap=1.5, after="@wg_close08,wg_16", vcut=12, punch=False, vmax=3.0),
 # ---------------------------------------------------------------- 06 · twenty-two years
 CARD("chapter", 2.9, num="06", date="May 2026", title="Twenty-Two<br>Years", size=150, synopsis="One draw in Bournemouth, and a wait is over.", photo=ph("t26_conf"), pos=chap("t26_conf"), music="finale"),
 L("n20", F(.4, "@t26_team", SC("ARS", "1 – 0", "BUR", "FT · Emirates · 18.05.2026", "Then: Bournemouth 1–1 Man City", a=0.3), cut=12), F(.3, "@t26_sel,t26_35", cut=12),
      PLT(.3, "impact", big="Champions", label="First league title since the Invincibles, 2004", **Q("t26_14"), size=190, sfx="hit", focus=(0.3, 0.35)), pad=0.6),
 L("n21", F(.33, "@ar_jacket2", SL("Christmas 2020 — 15th", a=0.2, b=-0.1), cut=12), F(.33, "@ar_17b", SL("August 2021 — 20th", a=0.2, b=-0.1), cut=12),
      F(.34, "@ar_think2", SL("May 2025 — 2nd, again", a=0.2, b=-0.1), cut=12)),
 L("n22", F(.5, "@inv_0304", cut=12), F(.5, "@t26_tifo", cut=12)),
 SB(MSG, 4.2, 7.4, [(0.0, 1.5, "*You did it.*", "Arsène Wenger"), (1.6, 4.8, "Champions go on when others stop.", None), (5.9, 7.35, "*This is your time.*", None)],
    l3=("Arsène Wenger", "Message to the Arsenal players · 19 May 2026"), pillar="crop=iw:ih*0.58:0:ih*0.08", after="@t26_room2,t26_p11", vcut=12, vmax=3.0, punch=False),
 L("n23", F(.5, "@t26_15", cut=12), F(.5, "@t26_parade,t26_bus", cut=12)),
 # ---------------------------------------------------------------- final · the trophy that waited in the dark
 CARD("chapter", 2.9, num="07", date="2023 — 2026", title="The Trophy That<br>Waited in the Dark", size=120, synopsis="A statue outside. A silhouette inside.", photo=ph("tr_dark"), pos=chap("tr_dark")),
 L("n24", F(.26, "st_b", SL("Emirates Stadium — the Wenger statue, unveiled October 2023", a=0.3, b=-0.2)), F(.24, "@statue_head", cut=12), F(.22, "st_a"), F(.28, "@wg_troph03", cut=12)),
 L("n25", PLT(.6, "impact", big="Unlit", label="Arsenal training ground · a trophy silhouette, dark until the title", **Q("tr_dark3"), size=300, sfx=None, focus=(0.3, 0.35)),
      F(.4, "@t26_19", cut=12)),
 L("n26", F(.37, "@wg_inv", SL("2004 — the last title, until now", a=0.3, b=-0.2), cut=12), F(.18, "st_c"), F(.45, "@ar_bw_troph,wg_close08b", cut=12)),
 CARD("quote", 4.6, sfx=None, text="I genuinely believe <em>yes.</em>", who="Arsène Wenger on Mikel Arteta · October 2020", **Q("wg_bench"), size=120),
 L("n27", F(.45, "@wg_lift11,wg_inv2", cut=12),
      PLT(.55, "impact", big="He<br>knew.", label="Arsène Wenger · Mikel Arteta · 2011 → 2026", **Q("t26_lift"), size=260, sfx="hit", focus=(0.3, 0.35)), pad=1.4),
 CARD("end", 7.0, sfx=None, title="Wenger Was Right About<br><i>Arteta All Along.</i>", next=ph("emi_night2"),
      next_title="Liverpool Fans Gave Up on Wirtz. <i>Klopp Never Did.</i>",
      credits="Footage: AFTV, Arsenal FC, supporters' video · interview audio: BT Sport · photos: press photography via Pinterest · quotes: Sky Sports, AFTV, Arsenal FC — full credits in the description<br>Narration: AI voice · Music: AI-generated"),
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
        if s["start"] < 105:
            for x in shots:
                if x["kind"] in ("photo", "video") and not x.get("pillar"): x["punch"] = 0.045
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
    json.dump({"fps": FPS, "total": total, "scenes": out, "vo": vo, "music": music, "name": "wenger-was-right-about-arteta-all-along-EN"}, open(f"{B3}/timeline.json", "w"), indent=1, ensure_ascii=False)
    json.dump(GFX, open(f"{B3}/gfx.json", "w"), indent=1, ensure_ascii=False); faces.save()
    sh = [x for s in out for x in s["shots"]]; tot = sum(x["frames"] for x in sh)
    kinds = {}
    for x in sh: kinds[x["kind"]] = kinds.get(x["kind"], 0) + x["frames"] / FPS
    print(f"{len(out)} scenes · {total / 60:.2f} min · {len(sh)} shots · avg {tot / FPS / len(sh):.2f}s · " + " · ".join(f"{k} {v:.0f}s" for k, v in kinds.items()))
    rep = {k: v for k, v in USED.items() if v > 1}
    print("reused:", sorted(rep.items(), key=lambda x: -x[1])[:20])
    print("photos never used:", [x["name"] for p in POOLS.values() for x in p if x["kind"] == "pic" and x["key"] not in USED][:30])
if __name__ == "__main__": main()
