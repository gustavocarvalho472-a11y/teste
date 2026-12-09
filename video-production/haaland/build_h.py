#!/usr/bin/env python3
"""Beyond Success — "Why Real Madrid Should Fear Haaland at Barcelona" (brief of 9 Dec 2026).
Explicit storyboard that follows the brief scene by scene (01–14). Visual languages, used where the brief asks:
 photo     full-bleed high-res photo, slow eased move toward the face
 parallax  cut-out subject over its own photo blurred/darkened (freeze-frame / depth look)
 plates    editorial compositions from kit_bs.js (headline, scrapbook, stats, splits, concept art, contract, quotes)
 tactics   animated boards (tactics.js) — every future scenario labelled HYPOTHETICAL
 video     interviews with original voices (Neville, Flick, Rodri), City's official contract film
Rules kept: no match broadcast footage, no FIFA/UEFA/PL feeds, no fabricated quotes, concept art always labelled.
Writes build/h/{timeline,gfx,tactics}.json. Render: KIT=./kit_bs.js node gfx2.js build/h && node tactics.js build/h/tactics.json
&& BUILD=build/h python3 assemble3.py"""
import json, os, re
import cv2
import camera, faces
ROOT = os.path.dirname(os.path.abspath(__file__)); FPS = 25; BH = f"{ROOT}/build/h"; os.makedirs(BH, exist_ok=True)
R = lambda n: f"{ROOT}/assets/real/{n}.mp4"; PHD = f"{ROOT}/assets/photos"
DUR = json.load(open(f"{ROOT}/assets/vo/durations.json"))
TEXT = {i: t for i, t in (l.strip().split("|", 1) for l in open(f"{ROOT}/lines.txt") if "|" in l)}
camera.MAXMAG = 1.9; camera.MAXMAG_PHOTO = 1.22
GAP = 0.22
NEV, FLK, ROD, CTV = "neville_stf159", "presser_c", "presser_b", "haaland_contract"
# City contract film: match inserts (PL/UCL broadcast) at 11-12.4, 16-18.4, 20.4-23.4, 29-30.9, 33-36.4, 43.4-47.4, 51.5-54.9 — never used
SAFE = {NEV: (0.86, 0.86, 0.12, 0.14), FLK: (0.86, 0.86, 0.07, 0.0)}      # show logo / AS TV bug cropped out

# ------------------------------------------------------------------ helpers
_meta = {}
FIX = {"cn_inside": None, "cn_inside2": None, "cn_aerial": None, "cn_night": None, "cn_facade": None, "bern_aerial": None, "bern_in": None,
       "bern_in2": None, "bern_night": None, "bern_street": None, "city_lift": [0.5, 0.25, 0.08], "ct_letter": None,
       # detector misses checked by eye (cx, cy, h)
       "bern_ext": None, "flick_coat": [0.53, 0.2, 0.1], "hal_wide": [0.57, 0.12, 0.06], "mbp_shot": [0.39, 0.44, 0.05], "mbp_trophy": [0.45, 0.53, 0.08],
       "mr_hand": [0.49, 0.13, 0.08], "mr_young": [0.45, 0.4, 0.15], "fcb_duo": [0.45, 0.33, 0.05], "mbp_goal": [0.42, 0.16, 0.06],
       "mr_clasico": [0.55, 0.2, 0.08], "mr_clasico2": [0.55, 0.36, 0.1], "mbp_rmcele": [0.58, 0.28, 0.06]}
def pmeta(n):
    if n not in _meta:
        f = f"{PHD}/p/{n}.jpg"; im = cv2.imread(f); h, w = im.shape[:2]
        face = FIX[n] if n in FIX else faces.face_box(f)
        _meta[n] = {"w": w, "h": h, "face": face}
    return _meta[n]
def obj_pos(n, pw, ph, ycen=0.36):
    m = pmeta(n); f = m["face"]
    if not f: return "50% 50%"
    s = max(pw / m["w"], ph / m["h"]); sw, sh = m["w"] * s, m["h"] * s
    px = 50 if sw - pw < 1 else max(0, min(100, (f[0] * sw - pw / 2) / (sw - pw) * 100))
    py = 50 if sh - ph < 1 else max(0, min(100, (f[1] * sh - ph * ycen) / (sh - ph) * 100))
    return f"{px:.0f}% {py:.0f}%"
ph = lambda n: f"p/{n}.jpg"
cut = lambda n: f"cut/{n}.png"
USED = {}
def use(k): USED[k] = USED.get(k, 0) + 1

GFX = []; _gid = [0]
def gfx(kind, comp, **p):
    _gid[0] += 1; gid = f"{kind[0]}{_gid[0]:03d}_{comp}"; GFX.append({"id": gid, "kind": kind, "comp": comp, "p": p})
    return f"{BH}/gfx/{gid}" + (".png" if kind == "ov" else ".jpg")
TACT = []

# ------------------------------------------------------------------ shot makers (frames, index) -> shot
CSSF = {"color": "contrast(1.05) saturate(.9)", "muted": "saturate(.45) sepia(.18) contrast(.98)", "bw": "grayscale(1) contrast(1.12)"}
_side = [0]
def mk_photo(n, grade="color", amp=0.08, move=None, face="auto"):
    def f(nf, i):
        use(n); m = pmeta(n); fc = m["face"] if face == "auto" else face
        if m["w"] < 1650:      # never blow a small photo up: frame it (vertical) or print it (landscape)
            if m["w"] / m["h"] >= 1.2:
                return mk_plate("print", photo=ph(n), pos=obj_pos(n, 1112, 690, 0.4), rot=[-1.1, 0.9][i % 2], filter=CSSF[grade], amp=0.05)(nf, i)
            _side[0] += 1; right = _side[0] % 2 == 0
            return mk_plate("side", photo=ph(n), pos=obj_pos(n, 830, 972, 0.34), right=right, filter=CSSF[grade], focus=(0.62 if right else 0.38, 0.45), amp=0.045)(nf, i)
        sh = {"kind": "photo", "src": f"{PHD}/p/{n}.jpg", "frames": nf, "face0": fc, "face1": fc, "grade": grade, "shot": "photo", "amp": amp}
        if move: sh["move"] = move
        if not fc: sh["focus"] = (0.5, 0.45)
        return camera.plan(sh, i)
    return f
def mk_px(n, bg=None, fh=0.95, fx=0.62, bw=False, tint=None, dark=0.55, blur=10):
    def f(nf, i):
        use("cut:" + n); return {"kind": "parallax", "cut": f"{PHD}/cut/{n}.png", "photo": f"{PHD}/p/{bg or n}.jpg", "frames": nf, "fh": fh, "fx": fx,
                                  "bw": bw, "tint": tint, "dark": dark, "blur": blur}
    return f
def mk_video(src, ss, style="broll", slow=1.0, grade="color", move=None, face=True):
    def f(nf, i):
        use(f"{src}@{ss}")
        sh = {"kind": "video", "src": R(src), "ss": ss, "a": ss, "frames": nf, "safe": SAFE.get(src), "slow": slow, "grade": grade, "shot": style}
        if move: sh["move"] = move
        fc = faces.face_box(sh["src"], round(ss + nf / FPS / 2 / slow, 1), camera.safe_crop(sh)) if face else None
        sh["face0"] = sh["face1"] = fc if (fc and fc[2] >= 0.08) else None
        return camera.plan(sh, i)
    return f
def mk_plate(comp, states=None, focus=(0.5, 0.5), amp=0.05, move="in", **p):
    def f(nf, i):
        files = [(round(t, 2), gfx("plate", comp, **{**p, **ex})) for t, ex in (states or [(0.0, {})])]
        return camera.plan({"kind": "plate", "states": files, "frames": nf, "focus": focus, "amp": amp, "move": move, "grade": "none", "src": files[0][1]})
    return f
def mk_duo(names, caps=None, bw=False, k=None):
    def f(nf, i):
        n = len(names); w = (1920 - 10 * (n - 1)) / n
        for x in names: use(x)
        photos = [{"photo": ph(x), "pos": obj_pos(x, w, 1080), "bw": bw, **({"cap": caps[j]} if caps and caps[j] else {})} for j, x in enumerate(names)]
        return mk_plate("duo" if n == 2 else "trio", photos=photos, amp=0.035)(nf, i)
    return f
def mk_tac(spec):
    def f(nf, i):
        d = nf / FPS + 0.2; s = json.loads(json.dumps(spec)); s["dur"] = round(d, 2)
        for key in ("moves", "arrows", "circles", "zones", "texts"):
            for x in s.get(key, []):
                for tk in ("t0", "t1"):
                    if tk in x and x[tk] is not None: x[tk] = round(x[tk] * d, 2)
        for p in s["players"]:
            for tk in ("t0", "t1"):
                if p.get(tk): p[tk] = round(p[tk] * d, 2)
        TACT.append(s); use("tac:" + s["id"])
        return {"kind": "seq", "dir": f"{BH}/tactics/{s['id']}", "frames": nf}
    return f

# ------------------------------------------------------------------ DSL
def O(comp, a=0.3, b=None, **p): return (comp, p, a, b)
def part(w, mk, *ovs, sfx=None, fin=None, fout=None): return {"w": w, "mk": mk, "ovs": ovs, "sfx": sfx, "fin": fin, "fout": fout}
def P(w, n, *ovs, grade="color", amp=0.08, move=None, face="auto", **k): return part(w, mk_photo(n, grade, amp, move, face), *ovs, **k)
def PX(w, n, *ovs, bg=None, fh=0.95, fx=0.62, bw=False, tint=None, dark=0.55, sfx=None, **k): return part(w, mk_px(n, bg, fh, fx, bw, tint, dark), *ovs, sfx=sfx, **k)
def V(w, src, ss, *ovs, style="broll", slow=1.0, grade="color", move=None, face=True, **k): return part(w, mk_video(src, ss, style, slow, grade, move, face), *ovs, **k)
def PL(w, comp, *ovs, states=None, focus=(0.5, 0.5), amp=0.05, move="in", sfx=None, fin=None, fout=None, **p):
    return part(w, mk_plate(comp, states, focus, amp, move, **p), *ovs, sfx=sfx, fin=fin, fout=fout)
def DUO(w, names, *ovs, caps=None, bw=False, **k): return part(w, mk_duo(names, caps, bw), *ovs, **k)
def TAC(w, spec, *ovs, sfx="whoosh", **k): return part(w, mk_tac(spec), *ovs, sfx=sfx, **k)
def L(i, *parts, music=None): return {"line": i, "parts": parts, "music": music}
def SB(src, ss, d, subs, cuts=(), ovs=(), music=None, hud=None, who=None, monitor=None, fin=None, fout=None):
    return {"sb": True, "src": src, "ss": ss, "d": d, "subs": subs, "cuts": cuts, "ovs": ovs, "music": music, "hud": hud, "who": who, "monitor": monitor, "fin": fin, "fout": fout}
def CARD(d, p, music=None): return {"card": True, "d": d, "part": p, "music": music}

LAB_TRANSFER = "Illustration — hypothetical transfer"
LAB_SCEN = "Hypothetical scenario — illustration"
NOTE_MATCHES = "Different matches · conceptual association"

# ------------------------------------------------------------------ tactical boards (times are fractions of the board's length)
def pl(id, team, x, y, num="", name="", hypo=False, t0=None, t1=None, big=False):
    d = {"id": id, "team": team, "x": x, "y": y, "num": num, "name": name, "hypo": hypo, "big": big}
    if t0: d["t0"] = t0
    if t1: d["t1"] = t1
    return d
MAD4 = lambda X=88: [pl("lb", "rma", X - 1, 57), pl("cb1", "rma", X + 1, 40), pl("cb2", "rma", X + 1, 28), pl("rb", "rma", X - 1, 11)]
T1 = {"id": "t1_centrebacks", "title": "ONE STRIKER, TWO CENTRE-BACKS", "players": MAD4() + [
        pl("hal", "bar", 91, 34, "9", "HAALAND", hypo=True, big=True), pl("yam", "bar", 85, 60, "19", "YAMAL"), pl("rap", "bar", 85, 9, "11", "RAPHINHA")],
      "moves": [{"id": "cb1", "t0": .22, "t1": .5, "x": 90.5, "y": 36.5}, {"id": "cb2", "t0": .26, "t1": .54, "x": 90.5, "y": 31}],
      "circles": [{"at": "hal", "t0": .12, "r": 2.6}],
      "arrows": [{"from": [89, 40], "to": [90.6, 36.8], "t0": .22, "t1": .45, "col": "#F3F2EE", "dash": True},
                 {"from": [89, 28], "to": [90.6, 30.8], "t0": .26, "t1": .5, "col": "#F3F2EE", "dash": True}],
      "zones": [{"x": 82, "y": 42, "d": 9, "w": 12, "t0": .6}, {"x": 82, "y": 14, "d": 9, "w": 12, "t0": .65}],
      "texts": [{"x": 96, "y": 1010, "text": "HE PINS BOTH CENTRE-BACKS · THE CHANNELS OPEN", "t0": .62, "size": 30}]}
T2 = {"id": "t2_nearpost", "title": "1 · THE NEAR POST", "players": [pl("cb1", "rma", 91, 40), pl("cb2", "rma", 91, 30), pl("rb", "rma", 89, 14),
        pl("hal", "bar", 89, 36, "9", "HAALAND", hypo=True), pl("yam", "bar", 99, 63, "19", "YAMAL"), pl("rap", "bar", 84, 18, "11", "RAPHINHA")],
      "moves": [{"id": "hal", "t0": .12, "t1": .42, "x": 100, "y": 42}, {"id": "cb1", "t0": .18, "t1": .48, "x": 99, "y": 44.5},
                {"id": "rap", "t0": .58, "t1": .86, "x": 95.5, "y": 31}],
      "arrows": [{"from": [89, 36], "to": [99.6, 41.6], "t0": .12, "t1": .4}, {"from": [91, 40], "to": [98.8, 44.2], "t0": .18, "t1": .46, "col": "#F3F2EE", "dash": True},
                 {"from": [84, 18], "to": [95, 30.5], "t0": .58, "t1": .84, "dash": True}],
      "zones": [{"x": 92, "y": 30, "d": 7, "w": 11, "t0": .5}], "circles": [{"at": "yam", "t0": .05, "r": 2}],
      "texts": [{"x": 96, "y": 1010, "text": "THE CENTRE-BACK FOLLOWS · SPACE OPENS BEHIND HIM", "t0": .52, "size": 30}]}
T3 = {"id": "t3_blindside", "title": "2 · BETWEEN THE CENTRE-BACKS", "players": [pl("lb", "rma", 89, 56), pl("cb1", "rma", 92, 40), pl("cb2", "rma", 92, 29), pl("rb", "rma", 93, 10),
        pl("hal", "bar", 91, 37, "9", "HAALAND", hypo=True), pl("rap", "bar", 96, 5, "11", "RAPHINHA")],
      "moves": [{"id": "hal", "t0": .25, "t1": .58, "x": 98, "y": 47}],
      "circles": [{"at": "rap", "t0": .05, "r": 2}, {"at": [92, 40], "t0": .12, "t1": .55, "r": 1.6, "col": "#F3F2EE"}, {"at": "hal", "t0": .78, "r": 2.6}],
      "arrows": [{"from": [91, 37], "to": [97.6, 46.6], "t0": .25, "t1": .56, "dash": True}, {"from": [96, 5], "to": [98, 46], "t0": .6, "t1": .78, "bend": .35}],
      "texts": [{"x": 96, "y": 1010, "text": "EYES ON THE CROSS · HAALAND ON THE BLIND SIDE", "t0": .3, "size": 30}]}
T4 = {"id": "t4_depth", "title": "3 · THE SPACE BEHIND", "players": [pl("lb", "rma", 82, 56), pl("cb1", "rma", 83, 41), pl("cb2", "rma", 83, 28), pl("rb", "rma", 82, 12),
        pl("hal", "bar", 81.5, 35, "9", "HAALAND", hypo=True), pl("ped", "bar2", 73.5, 42, "8", "MIDFIELD")],
      "moves": [{"id": "hal", "t0": .3, "t1": .7, "x": 99, "y": 37}],
      "zones": [{"x": 84.5, "y": 8, "d": 16, "w": 52, "t0": .1, "col": "rgba(201,165,76,.16)"}],
      "arrows": [{"from": [73.5, 42], "to": [97, 36.5], "t0": .34, "t1": .62, "dash": True}, {"from": [81.5, 35], "to": [98.5, 37], "t0": .3, "t1": .68}],
      "texts": [{"x": 96, "y": 1010, "text": "A HIGH LINE INVITES THE RUN IN BEHIND", "t0": .12, "size": 30}]}
T5 = {"id": "t5_decisions", "title": "THE DECISIONS HE FORCES", "players": MAD4(89) + [
        pl("hal", "bar", 92, 34, "9", "HAALAND", hypo=True), pl("rap", "bar", 84, 14, "11", "RAPHINHA"), pl("yam", "bar", 86, 58, "19", "YAMAL")],
      "moves": [{"id": "cb1", "t0": .08, "t1": .3, "x": 91, "y": 36.5}, {"id": "cb2", "t0": .08, "t1": .3, "x": 91, "y": 31.5},
                {"id": "rap", "t0": .38, "t1": .72, "x": 94, "y": 22}, {"id": "yam", "t0": .45, "t1": .78, "x": 92, "y": 46}],
      "circles": [{"at": "cb1", "t0": .18, "r": 1.8, "col": "#F3F2EE"}, {"at": "cb2", "t0": .2, "r": 1.8, "col": "#F3F2EE"}],
      "zones": [{"x": 90, "y": 18, "d": 8, "w": 9, "t0": .34}, {"x": 89, "y": 42, "d": 8, "w": 9, "t0": .4}],
      "arrows": [{"from": [84, 14], "to": [93.6, 21.6], "t0": .38, "t1": .7, "dash": True}, {"from": [86, 58], "to": [91.6, 46.4], "t0": .45, "t1": .76, "dash": True}],
      "texts": [{"x": 96, "y": 1010, "text": "TWO DEFENDERS ON ONE MAN · SPACE FOR EVERYONE ELSE", "t0": .5, "size": 30}]}
T6 = {"id": "t6_yamal", "title": "THE YAMAL DILEMMA", "players": [pl("lb", "rma", 86, 57), pl("cb1", "rma", 90, 40), pl("cb2", "rma", 90, 29),
        pl("hal", "bar", 91, 35, "9", "HAALAND", hypo=True), pl("yam", "bar", 85, 61, "19", "YAMAL", big=True)],
      "moves": [{"id": "lb", "t0": .04, "t1": .18, "x": 85.5, "y": 58.5}, {"id": "cb1", "t0": .2, "t1": .4, "x": 88, "y": 52},
                {"id": "cb1", "t0": .56, "t1": .68, "x": 90, "y": 40, "fx": 88, "fy": 52}, {"id": "yam", "t0": .7, "t1": .92, "x": 89, "y": 46}],
      "arrows": [{"from": [90, 40], "to": [88.3, 51.3], "t0": .2, "t1": .38, "col": "#F3F2EE", "dash": True}, {"from": [85, 61], "to": [88.6, 46.6], "t0": .7, "t1": .9}],
      "zones": [{"x": 92, "y": 31, "d": 7, "w": 10, "t0": .42, "t1": .55}, {"x": 86, "y": 42, "d": 6, "w": 9, "t0": .74}],
      "circles": [{"at": "hal", "t0": .42, "t1": .56, "r": 2.6}],
      "texts": [{"x": 96, "y": 1010, "text": "IF THE CENTRE-BACK HELPS · HAALAND IS FREE", "t0": .2, "t1": .54, "size": 30},
                {"x": 96, "y": 1010, "text": "IF HE STAYS · YAMAL COMES INSIDE", "t0": .6, "size": 30}]}
T7 = {"id": "t7_front3", "title": "A FRONT THREE", "label": "HYPOTHETICAL FORMATION", "players": [
        pl("m1", "ghost", 74, 20, t0=.05), pl("m2", "ghost", 72, 34, t0=.05), pl("m3", "ghost", 74, 48, t0=.05),
        pl("rap", "bar", 87, 14, "11", "RAPHINHA", t0=.12, big=True), pl("hal", "bar", 91, 34, "9", "HAALAND", hypo=True, t0=.28, big=True),
        pl("yam", "bar", 87, 54, "19", "YAMAL", t0=.44, big=True)],
      "arrows": [{"from": [87, 14], "to": [95, 22], "t0": .62, "t1": .8, "dash": True}, {"from": [87, 54], "to": [93, 44], "t0": .66, "t1": .84, "dash": True}],
      "texts": [{"x": 96, "y": 1010, "text": "RAPHINHA — HAALAND — YAMAL", "t0": .55, "size": 44, "big": True}]}
T8 = {"id": "t8_circulation", "title": "FROM MIDFIELD TO THE BOX", "players": MAD4(88)[:3] + [pl("rb", "rma", 87, 12),
        pl("rod", "bar2", 71, 34, "", "RODRI", big=True), pl("yam", "bar", 85, 60, "19", "YAMAL"), pl("rap", "bar", 84, 9, "11", "RAPHINHA"),
        pl("hal", "bar", 90, 34, "9", "HAALAND", hypo=True)],
      "moves": [{"id": "hal", "t0": .3, "t1": .48, "x": 97, "y": 38}, {"id": "hal", "t0": .66, "t1": .82, "x": 96, "y": 31, "fx": 97, "fy": 38}],
      "arrows": [{"from": [71, 34], "to": [84.6, 59.4], "t0": .06, "t1": .24, "dash": True}, {"from": [85, 60], "to": [96.6, 38.2], "t0": .3, "t1": .46, "bend": -.25},
                 {"from": [71, 34], "to": [83.6, 9.8], "t0": .52, "t1": .66, "dash": True}, {"from": [84, 9], "to": [95.6, 30.6], "t0": .7, "t1": .84, "bend": .25}],
      "circles": [{"at": "rod", "t0": .02, "r": 2.2}],
      "texts": [{"x": 96, "y": 1010, "text": "CONTROL IN MIDFIELD · CHANCES FROM WIDE · A FINISHER IN THE MIDDLE", "t0": .5, "size": 28}]}
T9 = {"id": "t9_formations", "title": "RAPHINHA'S ROLE", "label": "HYPOTHETICAL FORMATIONS", "players": [
        pl("lw", "ghost", 87, 12, "", "LEFT WING", t1=.5), pl("rap", "bar", 90, 34, "11", "RAPHINHA", big=True), pl("yam", "bar", 87, 56, "19", "YAMAL"),
        pl("m1", "ghost", 74, 22), pl("m2", "ghost", 72, 34), pl("m3", "ghost", 74, 46), pl("hal", "bar", 91, 34, "9", "HAALAND", hypo=True, t0=.66, big=True)],
      "moves": [{"id": "rap", "t0": .5, "t1": .7, "x": 87, "y": 12}],
      "arrows": [{"from": [90, 34], "to": [87.4, 12.8], "t0": .5, "t1": .68, "dash": True, "bend": .2}],
      "texts": [{"x": 96, "y": 1010, "text": "FORMATION A — BARCELONA AS THEY ARE", "t0": .02, "t1": .46, "size": 34, "big": True},
                {"x": 96, "y": 1010, "text": "FORMATION B — WITH HAALAND (HYPOTHETICAL)", "t0": .54, "size": 34, "big": True}]}

# ------------------------------------------------------------------ soundbites (exact source times, checked by ASR)
NEV_A = (3597.30, 8.92, [(0.05, 1.85, "I don't think *Haaland's* going to be here.", None), (1.9, 4.25, "I think he'll be at *Real Madrid* in the next…", None),
                         (4.3, 7.35, "…maximum *eighteen months*,", None), (7.4, 8.9, "maybe even at the end of this year.", None)])
NEV_B = (3622.25, 3.40, [(0.05, 3.35, "I'm *absolutely certain* he'll be in a Real Madrid shirt in the next eighteen months.", None)])
FLK_Q = (595.60, 12.95, [(0.05, 3.5, "Earlier, Rodri said Haaland is a player who *would fit into any team.*", "Question (Spanish) · Culemanía"),
                         (3.6, 5.9, "Do you think the same?", "Question (Spanish) · Culemanía"),
                         (5.95, 9.75, "Can you imagine *coaching him one day?* He also said *Raphinha* is the most in-form player in the world…", "Question (Spanish) · Culemanía"),
                         (10.3, 12.9, "Do you agree with him? Thank you.", "Question (Spanish) · Culemanía")])
FLK_A = (612.25, 6.30, [(0.1, 4.6, "Yes, yes, yes. *Three times, yes.*", "Hansi Flick")])
ROD_1 = (691.90, 11.00, [(0.05, 5.5, "I've shared a dressing room with Erling for many years. Nobody needs me to tell them what kind of player he is.", "Rodri (Spanish)"),
                         (5.55, 10.95, "He's a *goal machine.* Practically everything he touches in the box goes in.", "Rodri (Spanish)")])
ROD_2 = (706.00, 5.45, [(0.05, 5.4, "Of course, *Erling would fit into any team in the world.*", "Rodri (Spanish)")])
HUD_FLK = {"src": "PRESS CONFERENCE · 07.12.2026", "meta": "ISO 800 · 1/50 · F2.8", "tc": "00:09:55:15"}

# ------------------------------------------------------------------ STORYBOARD
SEQ = [
 # 01 — THE PREDICTION (cold open: Neville, no logo, no intro)
 SB(NEV, NEV_A[0], NEV_A[1], NEV_A[2], music=("drone", 0.55),
    cuts=[(0.0, "talk"), (3.55, P(1, "hal_cele_tall", amp=0.1)), (4.85, P(1, "bern_ext", amp=0.06)), (6.0, P(1, "mbp_goal", amp=0.08)), (7.25, P(1, "flo_stadium", amp=0.06))],
    ovs=[O("date", 0.35, 3.4, text="NOVEMBER 26, 2026")]),
 SB(NEV, NEV_B[0], NEV_B[1], NEV_B[2], cuts=[(0.0, "tight")], ovs=[O("lower", 0.2, None, name="Gary Neville", role="Stick to Football · Episode 159", col="#C9A54C")]),
 # 02 — THE OTHER POSSIBILITY (headline: white page, then Barça colours; Neville -> Flick match cut)
 L("S02a", PL(.62, "headline", sfx="whoosh", focus=(0.45, 0.45), mast="Beyond Success · File 01", date="26 November 2026", side=ph("nev_close"), sidepos="40% 30%",
              sidecap="Gary Neville · Stick to Football, episode 159", kicker="The prediction", cut=cut("hal_portrait"), cutr=10, cuth=900, size=118,
              dek="“I'm absolutely certain he'll be in a Real Madrid shirt in the next 18 months.”",
              states=[(0.0, {"title": ""}), (0.7, {"title": "Haaland<br>to Real<br>Madrid?"})]),
         PX(.38, "mbp_arms", bg="bern_in2", fx=0.6, tint=(243, 242, 238), dark=0.5), music=("drone", 1.0)),
 L("S02b", PL(.42, "headline", focus=(0.45, 0.45), bg="bar", mast="Beyond Success · File 01", date="7 December 2026", side=ph("flick_close"), sidepos="50% 30%",
              sidecap="Hansi Flick · Barcelona", kicker="Eleven days later", title="Another<br>answer", cut=cut("flick_serious"), cutr=10, cuth=940, size=150,
              dek="A press-conference question about the Norwegian."),
         V(.33, FLK, 0.6, O("date", 0.2, None, text="BARCELONA · 7 DECEMBER 2026"), style="broll", face=False),
         V(.25, FLK, 25.0, style="talk")),
 # 03 — FLICK ANSWERS (original voice, camera viewfinder, no music)
 SB(FLK, FLK_Q[0], FLK_Q[1], FLK_Q[2], cuts=[(0.0, "talk")], hud=HUD_FLK, music=("none", 1.0),
    ovs=[O("lower", 0.3, 5.2, name="Hansi Flick", role="Barcelona press conference · 7 December 2026", col="#A3133F")]),
 SB(FLK, FLK_A[0], FLK_A[1], FLK_A[2], cuts=[(0.0, "tight")], hud={**HUD_FLK, "tc": "00:10:12:06"}),
 # 04 — THE FIRST PROVOCATION
 L("S04a", P(.2, "cn_inside", O("date", 0.2, None, text="8 DECEMBER 2026 · CAMP NOU"), amp=0.06, move="in"),
         PX(.2, "hal_walk", bg="cn_inside2", fx=0.55, dark=0.5),
         PL(.32, "stat", sfx="tick", photo=ph("hal_ucl_slide"), pos="50% 40%", kicker="UEFA Champions League · Erling Haaland", big="60+", size=330,
            label="goals — almost one in every game he has played", col="#7DB8E3", focus=(0.25, 0.5)),
         PL(.28, "scorecard", sfx="hit", photo=ph("fcb_duo"), pos="50% 30%", kicker="UEFA Champions League · 8 December 2026 · Camp Nou",
            home="Barcelona", score="2–1", away="Man City", c1="#A3133F", c2="#7DB8E3", scorers="Haaland equalised · Raphinha won it five minutes later"), music=("drone", 1.0)),
 L("S04b", P(.42, "hal_back9", amp=0.1), PL(.58, "whatif", sfx="boom", cut=cut("hal_close"), bw=True, cuth=1000, cutr=140, label=LAB_TRANSFER, focus=(0.6, 0.45))),
 L("S04c", PX(.27, "mbp_shout", bg="bern_night", fx=0.6, dark=0.5), P(.23, "mou_rmtrack", amp=0.1), P(.22, "bern_tifo", amp=0.06),
         PL(.28, "title", sfx="boom", fout=0.35, title="EL CLÁSICO", kicker="Barcelona · Real Madrid", sub="The fixture that has defined Spanish football for decades", photo=ph("cn_night"), bw=True)),
 # 05 — THE FUTURE FOOTBALL IMAGINED (archive look, slower)
 L("S05a", P(.5, "mr_young", O("cta", 0.6, 4.8, main="Subscribe", small="Beyond Success · football stories"), grade="muted", amp=0.07),
         P(.5, "mr_hand", O("date", 0.3, None, text="REAL MADRID · BARCELONA · 2009 – 2018"), grade="muted", amp=0.07), music=("finale", 0.8)),
 L("S05b", PL(.55, "scrap", focus=(0.5, 0.45), amp=0.06, items=[
                 {"photo": ph("mr_duel"), "x": 120, "y": 150, "w": 560, "h": 560, "r": -3, "bw": True, "cap": "El Clásico · archive"},
                 {"photo": ph("mr_stand"), "x": 720, "y": 120, "w": 480, "h": 600, "r": 2, "bw": True},
                 {"photo": ph("messi_ucl"), "x": 1260, "y": 170, "w": 480, "h": 640, "r": -1.5, "bw": True}],
              words=[{"text": "NINE SEASONS", "x": 140, "y": 820, "size": 150}], stamps=[{"text": "2009 — 2018", "x": 1300, "y": 880, "r": -2, "col": "#A3133F"}]),
         P(.45, "mr_clasico", grade="muted", amp=0.07)),
 L("S05c", PL(.6, "gen", sfx="whoosh", focus=(0.5, 0.45), amp=0.04,
              states=[(0.0, {"a": ph("mr_clasico2"), "apos": "12% 24%", "asz": "205% auto", "abw": True, "b": ph("mr_clasico2"), "bpos": "92% 24%", "bsz": "205% auto", "bbw": True, "title": "MESSI / RONALDO", "kicker": "The previous generation"}),
                      (3.4, {"a": ph("hal_three"), "apos": obj_pos("hal_three", 960, 1080), "asz": "cover", "bsz": "cover", "abw": False, "b": ph("mbp_three"), "bpos": obj_pos("mbp_three", 960, 1080), "bbw": False,
                             "title": "HAALAND / MBAPPÉ", "kicker": "The comparison that followed"})]),
         DUO(.4, ["hal_back_maroon", "mbp_backarms"])),
 L("S05d", P(.3, "mbp_monaco", amp=0.08), DUO(.34, ["mbp_psg", "hal_bvb"], caps=["Paris Saint-Germain", "Borussia Dortmund"]),
         PL(.36, "scrap", focus=(0.5, 0.5), amp=0.05, items=[
                 {"photo": ph("mbp_psg2"), "x": 160, "y": 140, "w": 500, "h": 600, "r": -2, "cap": "Monaco · PSG · Real Madrid"},
                 {"photo": ph("hal_bvb2"), "x": 1240, "y": 140, "w": 500, "h": 600, "r": 2, "cap": "Salzburg · Dortmund · Man City"}],
              words=[{"text": "NEVER IN<br>THE SAME<br>LEAGUE", "x": 720, "y": 250, "size": 120}])),
 L("S05e", DUO(.45, ["cn_aerial", "bern_street"], caps=["Barcelona", "Madrid"]), P(.55, "cn_inside2", amp=0.06, move="in")),
 # 06 — THE WARNING OF THE LAST CLÁSICO
 L("S06a", P(.55, "mou_rmgreen", O("date", 0.3, None, text="25 OCTOBER 2026 · CAMP NOU"), amp=0.09), P(.45, "rap_tall", amp=0.08), music=("beat", 1.0)),
 L("S06b", PL(.36, "scorecard", sfx="hit", photo=ph("mbp_trophy"), pos="50% 30%", kicker="LaLiga · 25 October 2026 · Camp Nou", home="Barcelona", score="1–2",
              away="Real Madrid", c1="#A3133F", c2="#F3F2EE", scorers="Mbappé 2 · Raphinha"),
         PX(.32, "mbp_cross", bg="mbp_wide", fx=0.6, dark=0.5), PX(.32, "rap_cele", bg="rap_dark", fx=0.58, dark=0.5)),
 L("S06c", P(.36, "mou_rmwhite", amp=0.1), P(.32, "mbp_tall", amp=0.08), P(.32, "mbp_shot", amp=0.1, move="out")),
 L("S06d", P(.3, "mbp_back10", amp=0.08), TAC(.7, T1)),
 # 07 — A DIFFERENT PROBLEM FOR MOURINHO
 L("S07a", PX(1, "hal_arms", bg="hal_wide2", fx=0.6, dark=0.45)),
 L("S07b", TAC(.36, T2), TAC(.31, T3, sfx=None), TAC(.33, T4, sfx=None)),
 L("S07c", P(.34, "bern_in", O("date", 0.3, None, text="DECEMBER 2025 · SANTIAGO BERNABÉU"), amp=0.06), P(.33, "hal_roar", amp=0.1),
         P(.33, "hal_kick", O("date", 0.3, None, text="MARCH 2026 · MANCHESTER"), amp=0.08)),
 L("S07d", P(.45, "anc_ucl", amp=0.08), PX(.55, "mou_rmpoint", bg="bern_night", fx=0.6, dark=0.5)),
 L("S07e", TAC(1, T5)),
 # 08 — WHAT YAMAL COULD DO WITH HAALAND
 L("S08a", P(.5, "yam_tall", amp=0.1), PX(.5, "yam_cross", bg="cn_night", fx=0.6, dark=0.5)),
 L("S08b", P(.5, "yam_run", O("label", 0.3, None, text=NOTE_MATCHES, pos="left:96px;bottom:92px"), amp=0.1),
         P(.5, "hal_point", O("label", 0.0, None, text=NOTE_MATCHES, pos="left:96px;bottom:92px"), amp=0.1)),
 L("S08c", TAC(1, T6)),
 L("S08d", P(.35, "rap_black", amp=0.08), PX(.35, "rap_point", bg="cn_inside", fx=0.6, dark=0.5), P(.3, "flick_coat", amp=0.08)),
 L("S08e", TAC(1, T7)),
 # 09 — THE PIECE MADRID CANNOT IGNORE
 L("S09a", P(1, "rod_hal", amp=0.06)),
 L("S09b", DUO(.4, ["rod_pl", "rod_trophy"]), P(.3, "hal_kdb_trophy", amp=0.07), P(.3, "hal_trophy", amp=0.08)),
 L("S09c", P(.5, "rod_bar2", amp=0.08), P(.5, "rod_bar", amp=0.08)),
 SB(ROD, ROD_1[0], ROD_1[1], ROD_1[2], monitor=dict(kicker="Rodri · Barcelona press conference", meta="07.12.2026 · REC", name="Rodri", role="Spanish · English subtitles"), fin=0.3),
 SB(ROD, ROD_2[0], ROD_2[1], ROD_2[2], monitor=dict(kicker="Rodri · Barcelona press conference", meta="07.12.2026 · REC", name="Rodri", role="Spanish · English subtitles")),
 L("S09d", TAC(.62, T8), P(.38, "hal_smile", amp=0.1)),
 # 10 — THE MBAPPÉ PROBLEM
 L("S10a", DUO(.5, ["hal_ball", "mbp_cross2"]),
         PL(.5, "split", sfx="whoosh", a=cut("hal_shout"), abw=True, b=cut("mbp_studio"), ah=900, bh=940, ax=150, bx=1120, title="", la="Conceptual — Barcelona", lb="Real Madrid")),
 L("S10b", PL(1, "split", focus=(0.5, 0.3), a=cut("hal_dark"), abw=True, b=cut("mbp_backarms"), ah=800, bh=820, ax=140, bx=1100, title="ONE LEAGUE.", sub="TWO GENERATIONAL TALENTS.",
              la="Conceptual — Barcelona", lb="Real Madrid", top=50, size=110)),
 L("S10c", P(.35, "mbp_run", amp=0.08), P(.3, "hal_wide", amp=0.1), P(.35, "hal_wide2", amp=0.08, move="out")),
 L("S10d", P(.35, "bern_in2", amp=0.06), P(.3, "mbp_rmcele", amp=0.08), P(.35, "cn_night", amp=0.06)),
 L("S10e", P(.5, "hal_slide", amp=0.1), P(.5, "mbp_trophy", amp=0.08)),
 # 11 — RAPHINHA: FLICK'S DILEMMA
 L("S11a", P(.6, "hal_shout", amp=0.1), P(.4, "rap_dark", O("word", 0.2, None, text="RAPHINHA.", size=200), amp=0.06), music=("beat", 1.0)),
 L("S11b", PL(.4, "stat", sfx="tick", photo=ph("rap_cele"), pos="50% 25%", kicker="Barcelona 2–1 Man City · 8 December 2026", big="+5'", size=300, col="#C9A54C",
              label="Haaland equalises. Five minutes later, Raphinha wins it.", focus=(0.25, 0.5)), P(.3, "rap_back11", amp=0.1), PX(.3, "rap_tall", bg="cn_aerial", fx=0.6, dark=0.5)),
 L("S11c", P(.3, "flick_dark", amp=0.08), TAC(.7, T9)),
 L("S11d", PX(.35, "flick_point", bg="flick_bench", fx=0.6, dark=0.5), DUO(.3, ["rap_clap", "yam_smile"]), P(.35, "mou_studio", amp=0.08)),
 # 12 — THE CONTRACT THAT CHANGES EVERYTHING (music down)
 L("S12a", V(.55, CTV, 2.0, style="broll", face=False), V(.45, CTV, 36.5, style="broll"), music=("drone", 0.6)),
 L("S12b", PL(.42, "contract", photo=ph("ct_desk"), pos="50% 40%", kicker="Manchester City · official · January 2025", big="2034", title="Contract until summer 2034",
              body="Erling Haaland signs a new deal running until the summer of 2034.", note="Document: illustrative · dates from the official announcement"),
         V(.2, CTV, 55.0, style="broll", slow=1.4, face=False),
         PL(.38, "quote", photo=ph("ct_smile"), pos="50% 30%", col="#7DB8E3", size=54, qw=1400, top=250,
            text="Personally I think if you ask any owner or any fans in the world, they would like Erling to join their club, so I don't think it's just about Barcelona.",
            who="Enzo Maresca · Manchester City manager · December 2026", note="Maresca also said Haaland is “very happy to stay” (as reported by SI)")),
 L("S12c", V(.35, CTV, 64.0, style="broll", face=False), P(.3, "flick_arms", amp=0.06), P(.35, "flick_bench2", amp=0.06)),
 L("S12d", PL(.34, "title", title="NO CONFIRMED<br>AGREEMENT", size=150, kicker="As of December 2026"), V(.33, NEV, 3612.5, style="talk"),
         DUO(.33, ["cn_facade", "bern_aerial"], O("label", 0.3, None, text="Both possibilities remain hypothetical", pos="left:50%;top:92px;transform:translateX(-50%)"), bw=True)),
 # 13 — THE CHOICE THAT COULD CHANGE THE CLÁSICO
 L("S13a", P(.5, "hal_ucl_slide", amp=0.08), DUO(.5, ["hal_clap", "hal_close"]), music=("finale", 1.0)),
 L("S13b", V(.5, CTV, 24.0, style="broll"), V(.5, CTV, 40.0, style="broll", slow=1.35)),
 L("S13c", PL(1, "gen", focus=(0.5, 0.45), amp=0.04, a=ph("cn_inside"), apos="50% 60%", b=ph("bern_ext"), bpos="50% 45%", title="ONE DECISION", kicker="Barcelona or Real Madrid?")),
 L("S13d", PL(.5, "whatif", sfx="whoosh", bgcss="linear-gradient(90deg,#f6f5f1,#d9d8d3)", title="SCENARIO<br>A", tcol="#0E0E0E", kicker="Hypothetical", kcol="#A3133F",
              size=190, sub="Team-mates at Real Madrid", subtop=560, cut=cut("mbp_cross2"), cuth=960, cutr=60, cut2=cut("hal_clap"), cut2bw=True, cut2l=760, cut2h=980,
              label=LAB_SCEN),
         PL(.5, "split", sfx="whoosh", a=cut("hal_point"), abw=True, b=cut("mbp_tall"), ah=840, bh=860, ax=200, bx=1150, bflip=True, title="SCENARIO B",
            sub="RIVALS IN EL CLÁSICO", la="Hypothetical — Barcelona", lb="Real Madrid", top=40, size=100)),
 L("S13e", DUO(.5, ["hal_run", "mbp_shout"]),
         DUO(.5, ["mr_duel2", "mr_manutd"], bw=True)),
 L("S13f", P(1, "mr_clasico2", grade="bw", amp=0.06, move="in")),
 # 14 — ENDING (no subscribe interruption; let the last line breathe; fade to black)
 L("S14a", V(.5, NEV, 3590.5, style="talk"), P(.5, "mbp_three", amp=0.06)),
 L("S14b", V(.3, FLK, 632.0, style="talk"), PX(.35, "hal_smile", bg="cn_inside", fx=0.58, dark=0.45), P(.35, "fcb_duo", amp=0.06)),
 L("S14c", V(1, CTV, 58.0, style="broll")),
 L("S14d", P(.3, "mr_clasico", grade="bw", amp=0.05, move="out"),
         P(.35, "bern_ext", amp=0.05, move="out"), P(.35, "cn_inside", amp=0.05, move="out")),
 L("S14e", PL(1, "split", sfx="title", focus=(0.5, 0.35), amp=0.04, a=cut("hal_three"), abw=True, b=cut("mbp_arms"), ah=860, bh=860, ax=210, bx=1110, title="A NEW ERA?",
              la="Concept — face to face", lb="Real Madrid", top=40, size=150, fout=2.2)),
 CARD(5.0, PL(1, "end", title="WHY REAL MADRID SHOULD FEAR HAALAND AT BARCELONA", amp=0.02,
             credits="Original voices: Stick to Football ep. 159 (26.11.2026) · Barcelona press conference (07.12.2026)<br>"
                     "Contract film: Manchester City · Photos: press photography — full credits in the description<br>"
                     "Concept compositions and tactical boards are illustrations of hypothetical scenarios · Narration: AI voice", fin=0.6)),
]

def main():
    scenes = []; vo = []; music = []; t = 0.0
    def add(d, **k):
        nonlocal t; scenes.append({"start": t, "dur": d, **k}); t += d
    for it in SEQ:
        if it.get("music"): music.append({"track": it["music"][0], "gain": it["music"][1], "start": t})
        if it.get("card"): add(it["d"], part=it["part"]); continue
        if it.get("sb"): add(it["d"], sb=it, nat={"src": R(it["src"]), "ss": it["ss"]}); continue
        d = DUR[it["line"]] + GAP; Wt = sum(p["w"] for p in it["parts"])
        vo.append({"file": it["line"] + ".mp3", "start": t + 0.1, "dur": d - GAP})
        for k, p in enumerate(it["parts"]):
            add(d * p["w"] / Wt, part=p, **({"text": TEXT[it["line"]], "vo0": t + 0.1, "vod": d - GAP} if k == 0 else {}))
    for s in scenes: s["f0"] = round(s["start"] * FPS)
    for a, b in zip(scenes, scenes[1:]): a["nf"] = b["f0"] - a["f0"]
    scenes[-1]["nf"] = round(scenes[-1]["dur"] * FPS)
    out = []
    for idx, s in enumerate(scenes):
        s["start"] = s["f0"] / FPS; s["dur"] = s["nf"] / FPS; D = s["dur"]; nf = s["nf"]
        sc = {"id": f"s{idx:03d}", "f0": s["f0"], "nf": nf, "start": s["start"], "dur": D}
        sc.update({k: s[k] for k in ("text", "vo0", "vod", "nat") if k in s})
        ovs = []; sfx = []; shots = []
        def ov(comp, a, b, extra=None, **p):
            a = a if a >= 0 else D + a; b = D if b is None else (b if b > 0 else D + b)
            o = {"file": gfx("ov", comp, **p), "t0": round(a, 2), "t1": round(min(D, b), 2)}
            if extra: o.update(extra)
            ovs.append(o)
        if "part" in s:
            p = s["part"]; shots = [p["mk"](nf, idx)]
            for (comp, pp, a, b) in p["ovs"]: ov(comp, a, b, **pp)
            if p["sfx"]: sfx.append([p["sfx"], 0.0])
            if p.get("fin"): sc["fin"] = p["fin"]
            if p.get("fout"): sc["fout"] = p["fout"]
        else:
            sb = s["sb"]; cuts = list(sb["cuts"]) or [(0.0, "talk")]
            if sb.get("monitor"):
                bg = gfx("plate", "monitor", **sb["monitor"]); use(f"{sb['src']}@{sb['ss']}")
                shots = [{"kind": "video", "src": R(sb["src"]), "ss": sb["ss"], "frames": nf, "slow": 1.0, "grade": "color", "monitor": bg, "safe": (0.76, 0.76, 0.14, 0.0)}]   # crop the uploader's banner
            else:
                for j, (ta, spec) in enumerate(cuts):
                    a = round(ta * FPS); b = round(cuts[j + 1][0] * FPS) if j + 1 < len(cuts) else nf
                    if isinstance(spec, str):
                        shots.append(mk_video(sb["src"], round(sb["ss"] + a / FPS, 2), style=spec, move="in")(b - a, j))
                    else:
                        shots.append(spec["mk"](b - a, j))
            ov("shade", 0, None)
            for (a, b, txt, who) in sb["subs"]: ov("sub", a, b, text=txt, **({"who": who} if who else {}))
            sc["subs"] = [(round(a, 2), round(b, 2), re.sub(r"\*", "", txt)) for (a, b, txt, who) in sb["subs"]]
            for (comp, pp, a, b) in sb["ovs"]: ov(comp, a, b, **pp)
            if sb.get("hud"):
                h = sb["hud"]; ov("hud", 0, None, extra={"tc": h["tc"]}, src=h["src"], meta=h["meta"])
            if sb.get("fin"): sc["fin"] = sb["fin"]
            if sb.get("fout"): sc["fout"] = sb["fout"]
        sc.update(shots=shots, ovs=ovs, sfx=sfx)
        out.append(sc)
    total = (scenes[-1]["f0"] + scenes[-1]["nf"]) / FPS
    json.dump({"fps": FPS, "total": total, "scenes": out, "vo": vo, "music": music, "name": "why-real-madrid-should-fear-haaland-at-barcelona-EN"},
              open(f"{BH}/timeline.json", "w"), indent=1, ensure_ascii=False)
    json.dump(GFX, open(f"{BH}/gfx.json", "w"), indent=1, ensure_ascii=False)
    json.dump(TACT, open(f"{BH}/tactics.json", "w"), indent=1, ensure_ascii=False); faces.save()
    sh = [x for s in out for x in s["shots"]]; kinds = {}
    for x in sh: kinds[x["kind"]] = kinds.get(x["kind"], 0) + x["frames"] / FPS
    print(f"{len(out)} scenes · {total / 60:.2f} min · {len(sh)} shots · avg {total / len(sh):.2f}s · " + " · ".join(f"{k} {v:.0f}s" for k, v in kinds.items()))
    print("reused:", sorted([(k, v) for k, v in USED.items() if v > 1], key=lambda x: -x[1]))
    lib = sorted(f[:-4] for f in os.listdir(f"{PHD}/p")); print("photos never used:", [n for n in lib if n not in USED])
    print("music:", [(m["track"], round(m["start"], 1)) for m in music])
if __name__ == "__main__": main()
