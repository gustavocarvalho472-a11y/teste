#!/usr/bin/env python3
"""Beyond Success — "Is Real Madrid Better Without Vinicius?" (brief of 10 Dec 2026). Built on the Haaland engine.
Explicit storyboard that follows the brief scene by scene (01–14). Visual languages, used where the brief asks:
 photo     full-bleed high-res photo, slow eased move toward the face
 parallax  cut-out subject over its own photo blurred/darkened (freeze-frame / depth look)
 plates    editorial compositions from kit_bs.js (headline, scrapbook, stats, splits, concept art, contract, quotes)
 tactics   animated boards (tactics.js) — every future scenario labelled HYPOTHETICAL
 video     interviews with original voices (Neville, Flick, Rodri), City's official contract film
Rules kept: no match broadcast footage, no FIFA/UEFA/PL feeds, no fabricated quotes, concept art always labelled.
Writes build/h/{timeline,gfx,tactics}.json. Render: KIT=./kit_vj.js node gfx2.js build/h && node tactics.js build/h/tactics.json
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
MPF, MPR = "mou_post_full", "mou_pre"
SAFE = {MPF: (0.72, 0.72, 0.14, 0.10), MPR: (0.70, 0.70, 0.15, 0.17)}   # AS TV burned subtitles/logos and RNMJ/Conecta bugs cropped out

# ------------------------------------------------------------------ helpers
_meta = {}
FIX = {"cn_inside": None, "cn_inside2": None, "cn_aerial": None, "cn_night": None, "cn_facade": None, "bern_aerial": None, "bern_in": None,
       "bern_in2": None, "bern_night": None, "bern_street": None, "city_lift": [0.5, 0.25, 0.08], "ct_letter": None,
       # detector misses checked by eye (cx, cy, h)
       "bern_ext": None, "flick_coat": [0.53, 0.2, 0.1], "hal_wide": [0.57, 0.12, 0.06], "mbp_shot": [0.39, 0.44, 0.05], "mbp_trophy": [0.45, 0.53, 0.08],
       "mr_hand": [0.49, 0.13, 0.08], "mr_young": [0.45, 0.4, 0.15], "fcb_duo": [0.45, 0.33, 0.05], "mbp_goal": [0.42, 0.16, 0.06],
       "mr_clasico": [0.55, 0.2, 0.08], "mr_clasico2": [0.55, 0.36, 0.1], "mbp_rmcele": [0.58, 0.28, 0.06],
       # from the Vinicius film
       "vini_back_bw": [0.55, 0.12, 0.12], "vini_back_dark": [0.5, 0.45, 0.1], "vini_walk7": [0.42, 0.18, 0.08], "vini_walk7b": [0.5, 0.2, 0.08], "diom_25": [0.55, 0.2, 0.15], "diom_walk": [0.5, 0.55, 0.05], "bern_street": None, "bern_in": None, "bern_in2": None, "bern_aerial": None, "bern_night": None, "bern_night2": None, "art_stands": [0.42, 0.32, 0.15], "vini_barca": [0.6, 0.3, 0.05], "vini_atleti": [0.45, 0.3, 0.08], "vini_drib": [0.55, 0.38, 0.07], "vini_gala": [0.42, 0.22, 0.07], "vini_best2": [0.5, 0.3, 0.08], "vini_orange": [0.45, 0.24, 0.08], "vini_shirtless": [0.48, 0.22, 0.08], "vini_stand2": [0.45, 0.2, 0.05], "vini_dance2": [0.42, 0.17, 0.1], "vini_clap": [0.5, 0.28, 0.06], "vini_cover": [0.5, 0.28, 0.06], "vini_corner": [0.48, 0.27, 0.07], "vini_arms": [0.48, 0.3, 0.06], "vini_night": [0.55, 0.55, 0.04], "vini_liv": [0.62, 0.27, 0.07], "vini_land": [0.45, 0.25, 0.12], "vini_flag": [0.5, 0.32, 0.06], "vini_walkdark": [0.52, 0.45, 0.05], "vini_ucl": [0.38, 0.1, 0.06], "vini_triangle": [0.42, 0.32, 0.2], "vini_point": [0.45, 0.22, 0.1], "vini_eyes": [0.45, 0.25, 0.25], "vini_slide": [0.55, 0.45, 0.07], "diom_civ2": [0.32, 0.18, 0.06], "mou_rmpoint": [0.45, 0.15, 0.12], "xabi_jacket": [0.55, 0.3, 0.1],
       "vini_cele_wide": [0.6, 0.38, 0.05], "vini_lift24": [0.32, 0.45, 0.06], "cam_run": [0.36, 0.22, 0.05], "dio_drib": [0.5, 0.1, 0.06],
       "emi_night": None, "emi_ext": None, "emi_in": None, "emi_aerial": None, "bern_tifo": None}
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
        for x in s.get("arrows", []):
            if x.get("until"): x["until"] = round(x["until"] * d, 2)
        for im in s.get("imgs", []):
            for tk in ("t0", "t1"):
                if im.get(tk): im[tk] = round(im[tk] * d, 2)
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


# ------------------------------------------------------------------ labels, data
LAB_RECON = "Illustrative reconstruction"
LAB_HYPO = "Hypothetical scenario — illustration"
XI = [("1", "Courtois"), ("8", "Valverde"), ("16", "Konaté"), ("4", "Huijsen"), ("17", "Cucurella"), ("14", "Tchouaméni"), ("6", "Camavinga"),
      ("15", "Arda Güler"), ("25", "Yan Diomande"), ("10", "Mbappé"), ("5", "Bellingham")]
SUBS = [("13", "Lunin"), ("3", "Militão"), ("7", "Vini Jr."), ("9", "Endrick"), ("12", "Trent"), ("18", "Á. Carreras"), ("19", "C. Espí"), ("20", "Bernardo"),
        ("21", "Brahim"), ("22", "Rüdiger"), ("24", "Dumfries"), ("27", "Thiago")]
LINEUP = dict(kicker="Real Madrid · official starting XI", title="Arsenal v Real Madrid", meta="Champions League · matchday 6<br>Emirates Stadium · 09.12.2026",
              xi=XI, subs=SUBS, hi="Yan Diomande", miss="Vini Jr.", note="Did not play.", photo=ph("emi_night"))
SCORE = dict(photo=ph("mbp_goal"), pos="50% 30%", kicker="UEFA Champions League · 9 December 2026 · Emirates Stadium", home="Arsenal", score="2–4",
             away="Real Madrid", c1="#DB0007", c2="#F3F2EE", scorers="Mbappé 2', 18' · Diomande 4' · Bellingham 45+' &nbsp;—&nbsp; Ødegaard 13' · Gyökeres 38'")
NUMBERS = dict(a=ph("mbp_rmcele"), apos="60% 25%", b=ph("vini_bw"), bpos="50% 20%", n1="4", l1="GOALS", s1="Real Madrid · first half at the Emirates",
               n2="0", l2="MINUTES", s2="Vinícius Júnior")
CH = lambda n, t: O("date", 0.3, 4.6, text=f"CHAPTER {n} · {t}")

# ------------------------------------------------------------------ tactical boards (times are fractions of the board's length)
def pl(id, team, x, y, num="", name="", hypo=False, t0=None, t1=None, big=False):
    d = {"id": id, "team": team, "x": x, "y": y, "num": num, "name": name, "hypo": hypo, "big": big}
    if t0: d["t0"] = t0
    if t1: d["t1"] = t1
    return d
def cutimg(n, x, h, t0=0.02, t1=None, y=1080):
    im = cv2.imread(f"{PHD}/cut/{n}.png", cv2.IMREAD_UNCHANGED); ar = im.shape[1] / im.shape[0]
    d = {"src": f"file://{PHD}/cut/{n}.png", "x": x, "y": y, "h": h, "ar": round(ar, 3), "t0": t0}
    if t1: d["t1"] = t1
    return d
ARS4 = lambda X=93: [pl("a1", "ars", X, 14), pl("a2", "ars", X + 1, 28), pl("a3", "ars", X + 1, 40), pl("a4", "ars", X, 54)]
LOW = "rgba(229,50,45,.20)"
T1 = {"id": "t1_onechannel", "title": "TWO STARS, ONE SIDE", "label": "TACTICAL ILLUSTRATION", "players": ARS4() + [
        pl("vini", "rma", 86, 9, "7", "VINÍCIUS", big=True), pl("mbp", "rma", 88, 32, "10", "MBAPPÉ", big=True)],
      "moves": [{"id": "mbp", "t0": .35, "t1": .62, "x": 89, "y": 17}],
      "arrows": [{"from": [88, 32], "to": [89.2, 17.6], "t0": .35, "t1": .6, "dash": True}],
      "zones": [{"x": 83, "y": 2, "d": 16, "w": 21, "t0": .2}],
      "texts": [{"x": 300, "y": 300, "text": "LEFT CHANNEL", "t0": .22, "size": 34, "col": "#C6FF00"},
                {"x": 96, "y": 1010, "text": "TWO PLAYERS WHO WANT THE SAME SPACE", "t0": .55, "size": 30}],
      "imgs": [cutimg("vini_arms", 1540, 560, .05), cutimg("mbp_three", 1800, 600, .15)]}
T2 = {"id": "t2_leftchannel", "title": "LEFT CHANNEL", "players": ARS4() + [pl("vini", "rma", 85, 5, "7", "VINÍCIUS"), pl("mbp", "rma", 83, 19, "10", "MBAPPÉ")],
      "moves": [{"id": "vini", "t0": .08, "t1": .4, "x": 96, "y": 12}, {"id": "a1", "t0": .12, "t1": .38, "x": 95, "y": 11},
                {"id": "mbp", "t0": .55, "t1": .86, "x": 98, "y": 30, "fx": 83, "fy": 19}],
      "arrows": [{"from": [85, 5], "to": [95.6, 11.6], "t0": .08, "t1": .38, "bend": .3}, {"from": [83, 19], "to": [97.6, 29.6], "t0": .55, "t1": .84}],
      "texts": [{"x": 96, "y": 1010, "text": "VINÍCIUS · ATTACKS THE FULL-BACK FROM THE LEFT", "t0": .1, "t1": .5, "size": 30},
                {"x": 96, "y": 1010, "text": "MBAPPÉ · ACCELERATES FROM THE SAME SIDE TOWARDS GOAL", "t0": .55, "size": 30}]}
T3 = {"id": "t3_balance", "title": "THREE DECISIONS", "players": ARS4(92) + [
        pl("vini", "rma", 86, 3, "7", "WIDTH"), pl("mbp", "rma", 85, 25, "10", "DEPTH"), pl("bel", "rma", 80, 40, "5"), pl("m6", "rma", 72, 30, "6"),
        pl("ar1", "ars", 84, 16, t0=.66)],
      "moves": [{"id": "mbp", "t0": .36, "t1": .62, "x": 98, "y": 27}],
      "zones": [{"x": 82, "y": 0.5, "d": 18, "w": 8, "t0": .03, "t1": .33}, {"x": 93, "y": 18, "d": 11, "w": 22, "t0": .36, "t1": .64},
                {"x": 68, "y": 2, "d": 14, "w": 20, "t0": .68, "col": LOW, "stroke": "rgba(229,50,45,.8)"}],
      "arrows": [{"from": [85, 25], "to": [97.6, 26.8], "t0": .36, "t1": .6}, {"from": [84, 16], "to": [69, 10], "t0": .7, "t1": .9, "col": "#E5322D"}],
      "circles": [{"at": [84, 16], "t0": .66, "r": 1.6, "col": "#E5322D"}],
      "texts": [{"x": 96, "y": 1010, "text": "LEFT CHANNEL · WHO OCCUPIES THE WIDTH?", "t0": .03, "t1": .33, "size": 30},
                {"x": 96, "y": 1010, "text": "SPACE BEHIND · WHO ATTACKS IT?", "t0": .36, "t1": .64, "size": 30},
                {"x": 96, "y": 1010, "text": "DEFENSIVE BALANCE · WHO COVERS WHEN THE BALL IS LOST?", "t0": .68, "size": 30, "col": "#ffb3b0"}]}
T4 = {"id": "t4_press", "title": "ARSENAL'S PRESS", "label": "TACTICAL ILLUSTRATION", "players": [
        pl("d1", "ars", 71, 12), pl("d2", "ars", 72, 26), pl("d3", "ars", 72, 42), pl("d4", "ars", 71, 56),
        pl("r1", "rma", 69.5, 13, "25"), pl("r2", "rma", 70.5, 27, "10"), pl("r3", "rma", 70.5, 41, "5"), pl("r4", "rma", 69.5, 55, "15")],
      "moves": [{"id": "d1", "t0": .1, "t1": .4, "x": 70, "y": 12.5}, {"id": "d2", "t0": .1, "t1": .4, "x": 71, "y": 26.5},
                {"id": "d3", "t0": .1, "t1": .4, "x": 71, "y": 41.5}, {"id": "d4", "t0": .1, "t1": .4, "x": 70, "y": 55.5}],
      "zones": [{"x": 74, "y": 4, "d": 26, "w": 60, "t0": .5, "col": "rgba(198,255,0,.10)", "stroke": "rgba(198,255,0,.5)"}],
      "texts": [{"x": 96, "y": 1010, "text": "MAN-TO-MAN, HIGH UP THE PITCH", "t0": .12, "t1": .48, "size": 30},
                {"x": 96, "y": 1010, "text": "… AND A LOT OF GRASS BEHIND THE LAST LINE", "t0": .5, "size": 30},
                {"x": 760, "y": 420, "text": "SPACE BEHIND", "t0": .55, "size": 48, "big": True, "col": "#C6FF00"}]}
T5 = {"id": "t5_overthetop", "title": "BALLS OVER THE TOP", "label": "TACTICAL ILLUSTRATION", "players": [
        pl("d1", "ars", 71, 12), pl("d2", "ars", 72, 26), pl("d3", "ars", 72, 42), pl("d4", "ars", 71, 56),
        pl("r1", "rma", 69.5, 13, "25"), pl("r2", "rma", 70.5, 27, "10"), pl("r3", "rma", 70.5, 41, "5"), pl("r4", "rma", 69.5, 55, "15")],
      "moves": [{"id": "r2", "t0": .22, "t1": .62, "x": 92, "y": 30}, {"id": "d2", "t0": .3, "t1": .66, "x": 86, "y": 28}],
      "arrows": [{"from": [40, 48], "to": [91, 30.5], "t0": .2, "t1": .5, "dash": True, "bend": -.15}, {"from": [70.5, 27], "to": [91.6, 30], "t0": .22, "t1": .6}],
      "zones": [{"x": 74, "y": 4, "d": 26, "w": 60, "t0": .02, "col": "rgba(198,255,0,.10)", "stroke": "rgba(198,255,0,.5)"}],
      "texts": [{"x": 96, "y": 1010, "text": "DON'T PLAY THROUGH THE PRESS · PLAY OVER IT", "t0": .2, "size": 30}]}
T6 = {"id": "t6_goal2", "title": "4' · VALVERDE → CAMAVINGA → DIOMANDE", "label": LAB_RECON.upper(), "players": [
        pl("d1", "ars", 75, 16), pl("d2", "ars", 76, 30), pl("d3", "ars", 76, 44), pl("d4", "ars", 75, 58), pl("gk", "ars", 103, 34),
        pl("cam", "rma", 73, 46, "6", "CAMAVINGA"), pl("dio", "rma", 74, 20, "25", "DIOMANDE"), pl("mbp", "rma", 75, 33, "10")],
      "moves": [{"id": "cam", "t0": .3, "t1": .6, "x": 95, "y": 44}, {"id": "dio", "t0": .36, "t1": .72, "x": 99, "y": 31},
                {"id": "d3", "t0": .34, "t1": .62, "x": 90, "y": 42}, {"id": "d1", "t0": .36, "t1": .7, "x": 92, "y": 22}],
      "arrows": [{"from": [45, 62], "to": [94, 44.5], "t0": .08, "t1": .32, "dash": True, "bend": -.12}, {"from": [95, 44], "to": [99, 31.6], "t0": .64, "t1": .76},
                 {"from": [99, 31], "to": [105, 33], "t0": .8, "t1": .9}],
      "texts": [{"x": 1500, "y": 1010, "text": "VALVERDE ↗", "t0": .06, "size": 30, "col": "#C6FF00"},
                {"x": 96, "y": 1010, "text": "A LONG BALL · CAMAVINGA RUNS · DIOMANDE FINISHES", "t0": .4, "size": 30}],
      "circles": [{"at": "dio", "t0": .8, "r": 2.4}]}
T7 = {"id": "t7_goal3", "title": "18' · MBAPPÉ v KONSA", "label": LAB_RECON.upper(), "players": [
        pl("kon", "ars", 74, 24, "", "KONSA"), pl("d2", "ars", 76, 38), pl("d3", "ars", 75, 52), pl("gk", "ars", 103, 34), pl("mbp", "rma", 73, 21, "10", "MBAPPÉ", big=True)],
      "moves": [{"id": "mbp", "t0": .3, "t1": .66, "x": 94, "y": 26}, {"id": "kon", "t0": .32, "t1": .68, "x": 93, "y": 28.5},
                {"id": "mbp", "t0": .7, "t1": .78, "x": 95, "y": 30, "fx": 94, "fy": 26}],
      "arrows": [{"from": [30, 40], "to": [80, 22], "t0": .06, "t1": .3, "dash": True, "bend": .1}, {"from": [73, 21], "to": [93.6, 25.8], "t0": .3, "t1": .64},
                 {"from": [95, 30], "to": [105, 37.5], "t0": .82, "t1": .92}],
      "circles": [{"at": "mbp", "t0": .7, "t1": .8, "r": 2.2}],
      "texts": [{"x": 96, "y": 1010, "text": "ONE AGAINST ONE · ACCELERATION · FINISH ACROSS GOAL", "t0": .34, "size": 30},
                {"x": 1500, "y": 1010, "text": "VALVERDE ↗", "t0": .04, "t1": .34, "size": 30, "col": "#C6FF00"}]}
T8 = {"id": "t8_london", "title": "THE LEFT SIDE IN LONDON", "label": "BASED ON THE OFFICIAL XI · ILLUSTRATIVE", "players": [
        pl("dio", "rma", 88, 9, "25", "DIOMANDE", big=True), pl("mbp", "rma", 91, 30, "10", "MBAPPÉ"), pl("bel", "rma", 84, 41, "5", "BELLINGHAM"),
        pl("ard", "rma", 86, 58, "15", "GÜLER"), pl("cam", "rma", 74, 24, "6", "CAMAVINGA"), pl("tch", "rma", 72, 40, "14", "TCHOUAMÉNI"),
        pl("vini", "ghost", 70.5, 4, "7", "VINÍCIUS · BENCH", t0=.45)],
      "zones": [{"x": 82, "y": 2, "d": 14, "w": 16, "t0": .1}],
      "texts": [{"x": 96, "y": 1010, "text": "A DIFFERENT COMBINATION ON THE LEFT", "t0": .2, "size": 30}]}
T9 = {"id": "t9_highvslow", "title": "HIGH DEFENSIVE LINE  ·  LOW BLOCK", "label": LAB_HYPO.upper(), "players": [
        pl("a1", "ars", 79, 14), pl("a2", "ars", 80, 28), pl("a3", "ars", 80, 40), pl("a4", "ars", 79, 54),
        pl("m1", "ars", 90, 16, t0=.52), pl("m2", "ars", 91, 28, t0=.52), pl("m3", "ars", 91, 40, t0=.52), pl("m4", "ars", 90, 52, t0=.52),
        pl("mbp", "rma", 77, 30, "10", "MBAPPÉ")],
      "moves": [{"id": "mbp", "t0": .12, "t1": .38, "x": 97, "y": 32}, {"id": "mbp", "t0": .44, "t1": .5, "x": 86, "y": 30, "fx": 97, "fy": 32},
                {"id": "a1", "t0": .5, "t1": .66, "x": 97, "y": 14}, {"id": "a2", "t0": .5, "t1": .66, "x": 98, "y": 28},
                {"id": "a3", "t0": .5, "t1": .66, "x": 98, "y": 40}, {"id": "a4", "t0": .5, "t1": .66, "x": 97, "y": 54}],
      "zones": [{"x": 81, "y": 6, "d": 20, "w": 56, "t0": .02, "t1": .44}],
      "arrows": [{"from": [77, 30], "to": [96.6, 31.8], "t0": .12, "t1": .36, "until": .44}, {"from": [86, 30], "to": [95, 31], "t0": .72, "t1": .86, "col": "#E5322D", "dash": True}],
      "circles": [{"at": [93, 31], "t0": .86, "r": 2.2, "col": "#E5322D"}],
      "texts": [{"x": 96, "y": 1010, "text": "HIGH DEFENSIVE LINE · SPACE TO ATTACK", "t0": .04, "t1": .44, "size": 30},
                {"x": 96, "y": 1010, "text": "LOW BLOCK · NO SPACE BEHIND", "t0": .52, "size": 30, "col": "#ffb3b0"}]}
T10 = {"id": "t10_oneonone", "title": "LOW BLOCK · THE ONE-ON-ONE", "label": LAB_HYPO.upper(), "players": [
        pl("a1", "ars", 95, 10), pl("a2", "ars", 97, 24), pl("a3", "ars", 97, 38), pl("a4", "ars", 95, 52),
        pl("m1", "ars", 89, 14), pl("m2", "ars", 90, 26), pl("m3", "ars", 90, 38), pl("m4", "ars", 89, 50),
        pl("vini", "rma", 87, 5, "7", "VINÍCIUS", big=True), pl("mbp", "rma", 92, 30, "10"), pl("bel", "rma", 86, 36, "5")],
      "moves": [{"id": "a1", "t0": .1, "t1": .26, "x": 91, "y": 7}, {"id": "vini", "t0": .3, "t1": .56, "x": 97, "y": 13}, {"id": "a1", "t0": .32, "t1": .56, "x": 93, "y": 9},
                {"id": "mbp", "t0": .58, "t1": .78, "x": 99, "y": 27}],
      "arrows": [{"from": [87, 5], "to": [96.6, 12.6], "t0": .3, "t1": .54, "bend": .45}, {"from": [97, 13], "to": [99, 26.4], "t0": .62, "t1": .78}],
      "zones": [{"x": 93, "y": 11, "d": 8, "w": 10, "t0": .56}],
      "circles": [{"at": "a1", "t0": .1, "t1": .3, "r": 1.6, "col": "#E5322D"}],
      "texts": [{"x": 96, "y": 1010, "text": "ISOLATE THE FULL-BACK · BEAT HIM · CREATE THE SPACE", "t0": .3, "size": 30}]}

# ------------------------------------------------------------------ soundbites (exact source times, checked by ASR)
HUD5 = {"src": "PRESS CONFERENCE · EMIRATES STADIUM · 09.12.2026", "meta": "ISO 800 · 1/50 · F2.8"}
Q = "Question (Spanish press)"
MOU = "José Mourinho"
MON = dict(kicker="José Mourinho · press conference before Arsenal", meta="08.12.2026 · REC", name="José Mourinho", role="Spanish · English subtitles")

# ------------------------------------------------------------------ STORYBOARD
SEQ = [
 # 01 — the question, no intro
 SB(MPF, 519.61, 10.95, [(0.05, 3.6, "In both of those wins, Vinicius didn't play *a single minute.*", Q),
                         (3.95, 10.9, "Do you understand why Madrid fans might think that *Madrid are much better without Vinicius* than with him?", Q)],
    cuts=[(0.0, "talk")], music=("drone", 0.5),
    ovs=[O("date", 0.3, 4.2, text="DECEMBER 9, 2026"), O("lower", 4.4, 9.6, name="José Mourinho", role="After Arsenal 2–4 Real Madrid", col="#C6FF00")]),
 # 02 — contract, London, the line-up
 L("I02a", PL(.42, "contract", sfx="whoosh", photo=ph("vini_studio"), pos="50% 25%", kicker="Real Madrid · official statement · 6 August 2026", big="2032",
              title="Contract until 30 June 2032", body="“Real Madrid C. F. and Vinicius Jr. have agreed to extend our player's contract, which now runs until 30 June 2032.”",
              note="Official statement · translated from Spanish"),
         P(.28, "emi_ext", O("date", 0.2, None, text="LONDON · 9 DECEMBER 2026")), P(.3, "mou_rmtrack", amp=0.08), music=("drone", 1.0)),
 L("I02b", PL(1, "lineup", sfx="tick", focus=(0.55, 0.5), amp=0.04, states=[(0.0, {"step": 0}), (0.9, {"step": 1}), (2.3, {"step": 2})], **LINEUP)),
 # 03 — four goals, zero minutes
 L("I03a", PL(1, "scorecard", sfx="hit", **SCORE)),
 L("I03b", P(.28, "mbp_shot", amp=0.1), P(.28, "dio_cele", amp=0.08),
         PL(.44, "numbers", sfx="hit", states=[(0.0, {"step": 0}), (1.5, {"step": 1})], **NUMBERS)),
 # 04 — the question, the first word of the answer
 L("I04a", P(.5, "vini_back_bw", grade="bw", amp=0.06), P(.5, "vini_walkdark", amp=0.06)),
 SB(MPF, 530.75, 2.45, [(0.05, 2.4, "No, I don't think so.", MOU)], cuts=[(0.0, "tight")], music=("none", 1.0)),
 L("I04b", P(.45, "mou_rmwhite", amp=0.06), P(.55, "vini_cele_wide", amp=0.08), music=("finale", 0.75)),
 # CHAPTER ONE — warm, slower
 L("C1a", P(1, "vini_orange", CH("ONE", "THE PLAYER MADRID COULDN'T DO WITHOUT"), amp=0.07)),
 L("C1b", PL(.62, "place", photo=ph("vini_lift22"), pos="50% 88%", place="PARIS", year="2022", sub="Champions League final · Real Madrid 1–0 Liverpool · Vinícius 59'"),
         DUO(.38, ["vini_paris22", "vini_trophy"])),
 L("C1c", PL(1, "place", photo=ph("vini_ucl24"), pos="50% 30%", place="LONDON", year="2024", sub="Champions League final · Real Madrid 2–0 Borussia Dortmund · Vinícius 83'")),
 L("C1d", P(.5, "vini_lift24", amp=0.07), P(.5, "vini_drib", amp=0.08)),
 L("C1e", P(.5, "vini_atleti", amp=0.08), PX(.5, "vini_goal", bg="vini_barca", fx=0.6, dark=0.5)),
 L("C1f", P(.5, "vini_gala", O("date", 0.3, None, text="2024 · BEST MEN'S PLAYER IN THE WORLD"), amp=0.07),
         P(.5, "vini_smile2", O("date", 0.2, None, text="6 AUGUST 2026 · CONTRACT UNTIL 2032"), amp=0.05)),
 L("C1g", P(.36, "emi_aerial", amp=0.05), P(.32, "vini_back_dark", amp=0.06), P(.32, "vini_cele3", amp=0.07)),
 # CHAPTER TWO — the tactical problem
 L("C2a", P(.5, "mbp_tall", CH("TWO", "WHAT CHANGED?"), amp=0.08), DUO(.5, ["vini_point", "mbp_cross2"]), music=("beat", 0.85)),
 L("C2b", TAC(1, T1)),
 L("C2c", TAC(1, T2, sfx=None)),
 L("C2d", P(.4, "vini_stand2", amp=0.07), P(.3, "mbp_wide", amp=0.06), P(.3, "mou_suit", amp=0.06)),
 L("C2e", TAC(1, T3)),
 L("C2f", P(.34, "vini_angry", O("date", 0.2, None, text="NOVEMBER 2026"), amp=0.06), P(.3, "vini_walk7", amp=0.06), P(.36, "dio_pink", amp=0.07)),
 L("C2g", P(1, "mou_rmgreen", amp=0.06)),
 SB(MPR, 220.47, 10.04, [(0.05, 6.3, "I like him more in his natural position, which is on the left wing.", MOU), (6.4, 10.0, "*I see him working like never before.*", MOU)],
    monitor=MON, fin=0.25),
 SB(MPR, 256.64, 16.26, [(0.05, 9.6, "I'm very happy with his attitude, and his performance is improving.", MOU), (10.1, 16.2, "And I'm convinced *he can still be decisive for us.*", MOU)],
    monitor=MON),
 L("C2h", P(.5, "vini_black", amp=0.06), P(.5, "vini_track", amp=0.06)),
 # CHAPTER THREE — the plan in London (most dynamic)
 L("C3a", P(.5, "emi_night", CH("THREE", "MOURINHO'S PLAN IN LONDON"), amp=0.05), P(.5, "mou_rmpoint", amp=0.07), music=("beat", 1.0)),
 L("C3b", P(.4, "art_think", amp=0.07), TAC(.6, T4)),
 L("C3c", P(.35, "mou_old", amp=0.06), TAC(.65, T5)),
 L("C3d", P(.5, "mbp_three", amp=0.08), P(.5, "mbp_run", amp=0.07)),
 L("C3e", TAC(.66, T6), P(.34, "cam_run", amp=0.08)),
 L("C3f", TAC(1, T7)),
 L("C3g", P(.36, "mbp_back10", amp=0.07), DUO(.3, ["cam_dark", "diom_rm"]), P(.34, "mbp_trophy", amp=0.07)),
 L("C3h", P(1, "bel_rm", amp=0.06)),
 CARD(6.6, PL(1, "quote", photo=ph("bel_train"), pos="60% 25%", col="#C6FF00", size=64, qw=1300, top=280,
              text="He went through everything in the pre-match. It was a little bit of a longer meeting than normal. It's one of the things we spoke about with Kylian's pace.",
              who="Jude Bellingham · to TNT Sports · 9 December 2026")),
 L("C3i", PL(.38, "clip", sfx="whoosh", photo=ph("emi_in"), outlet="Sky Sports", date="9 December 2026", size=56,
             head="Arsenal 2-4 Real Madrid: Jose Mourinho says his team *exploited Arsenal's DNA* as Jude Bellingham praises manager masterclass"),
         PL(.34, "stat", sfx="tick", photo=ph("cam_studio"), pos="50% 20%", kicker="First half · Emirates Stadium", big="4", size=360, col="#C6FF00",
            label="The first team to score four first-half goals at Arsenal in more than 60 years (Sky Sports)", focus=(0.25, 0.5)),
         P(.28, "vini_bw", grade="bw", amp=0.06)),
 # CHAPTER FOUR — the other player on the left
 L("C4a", PX(.5, "dio_stand", CH("FOUR", "THE OTHER PLAYER ON THE LEFT"), bg="emi_in", fx=0.6, dark=0.5),
         PL(.5, "split", sfx="whoosh", a=cut("vini_angry"), abw=True, b=cut("dio_cele"), ah=880, bh=900, ax=200, bx=1150, title="",
            at="VINÍCIUS — BENCH", bt="DIOMANDE — XI", la="9 December 2026", lb="Emirates Stadium"), music=("beat", 1.0)),
 L("C4b", P(.34, "dio_point", amp=0.06), P(.33, "dio_back", amp=0.06), P(.33, "dio_drib", amp=0.07)),
 L("C4c", P(1, "vini_eyes", amp=0.05)),
 L("C4d", P(.5, "bern_tifo", amp=0.05), DUO(.5, ["vini_high5", "dio_pray"])),
 L("C4e", P(1, "vini_land", amp=0.06)),
 L("C4f", TAC(.58, T8), P(.42, "mou_desk", amp=0.06)),
 L("C4g", P(1, "mou_studio", amp=0.05)),
 # CHAPTER FIVE — what Mourinho really said (fewer cuts, music down, viewfinder)
 L("C5a", V(1, MPF, 497.0, CH("FIVE", "WHAT MOURINHO REALLY SAID"), style="talk"), music=("drone", 0.45)),
 SB(MPF, 530.75, 2.45, [(0.05, 2.4, "*No, I don't think so.*", MOU)], cuts=[(0.0, "talk")], hud={**HUD5, "tc": "00:08:50:19"}, music=("none", 1.0)),
 SB(MPF, 544.6, 9.35, [(0.05, 9.3, "It's not something I do often, but *I apologise to them* for not giving them minutes.", MOU)], cuts=[(0.0, "tight")], hud={**HUD5, "tc": "00:09:04:15"}),
 SB(MPF, 618.0, 9.4, [(0.05, 9.35, "If the game had gone a different way — a draw — *I would have brought on a fresh Vinicius.*", MOU)], cuts=[(0.0, "talk")], hud={**HUD5, "tc": "00:10:18:00"}),
 SB(MPF, 660.0, 14.45, [(0.05, 7.3, "But on Sunday, Bernardo plays, 100%. *On Sunday, Vinicius plays, 100%.*", MOU),
                        (7.9, 14.4, "I'm very happy with all of them, and *I am a defender of Vinicius.*", MOU)], cuts=[(0.0, "tight"), (7.9, "talk")], hud={**HUD5, "tc": "00:11:00:00"}),
 L("C5b", P(.5, "vini_run24", amp=0.06), P(.5, "mou_arms", amp=0.05), music=("drone", 0.45)),
 L("C5c", DUO(.36, ["vini_clap", "vini_dance2"]), P(.32, "cam_studio", amp=0.05), P(.32, "vini_cele4", amp=0.06)),
 L("C5d", PL(.45, "clip", photo=ph("vini_liv"), outlet="Cadena SER", date="10 December 2026", size=50, tag="Spanish press",
             head="Vinicius retrocede más de seis años con su suplencia en Londres: *“Está demostrando que no se merecía el contratazo que le dieron”*",
             dek="“Vinicius goes back more than six years with his place on the bench in London: ‘He is showing he didn't deserve the huge contract they gave him’”", mk="#ffb3b0"),
         P(.3, "vini_corner2", amp=0.05), P(.25, "vini_slide", amp=0.06)),
 L("C5e", P(.33, "mou_bbc", amp=0.05), P(.3, "mou_rmjacket", amp=0.05),
         PL(.37, "stat", sfx="tick", photo=ph("bern_ext"), pos="50% 40%", kicker="Real Madrid · Champions League 2026–27", big="18/18", size=300, col="#C6FF00",
            label="Six wins from six in the league phase", focus=(0.25, 0.5))),
 # CHAPTER SIX — what Madrid would lose
 L("C6a", P(1, "vini_dance", CH("SIX", "WHAT MADRID WOULD LOSE"), amp=0.07), music=("beat", 0.75)),
 L("C6b", TAC(.62, T9), P(.38, "mbp_serious", amp=0.06)),
 L("C6c", TAC(.56, T10, sfx=None), P(.44, "vini_barca", amp=0.08)),
 L("C6d", P(.5, "vini_cele_bar", amp=0.08), P(.5, "vini_kiss", amp=0.06)),
 L("C6e", PL(.6, "split", sfx="whoosh", a=cut("mbp_three"), b=cut("vini_point"), ah=860, bh=900, ax=160, bx=1130, title="", at="EXPLOIT SPACE", bt="CREATE SPACE",
             la="Mbappé", lb="Vinícius"), P(.4, "vini_kiss24", amp=0.07)),
 L("C6f", P(.5, "vini_cele", amp=0.06), P(.5, "vini_night", amp=0.06)),
 # FINAL — contrast, the two numbers, portrait, pause, fade
 L("F1a", PL(1, "gen", focus=(0.5, 0.45), amp=0.04, a=ph("vini_studio"), apos="50% 20%", b=ph("emi_ext"), bpos="50% 40%", title="FOUR MONTHS",
             kicker="6 August: contract until 2032 · 9 December: zero minutes in London"), music=("finale", 0.9)),
 L("F1b", P(.35, "vini_ballcup", amp=0.07), P(.3, "vini_shirt", amp=0.06), P(.35, "vini_flag", amp=0.07)),
 L("F1c", P(.5, "vini_shirtless", amp=0.06), P(.5, "vini_corner", amp=0.06)),
 L("F1d", P(.5, "vini_best", amp=0.05), P(.5, "vini_triangle", amp=0.05)),
 L("F1e", P(1, "vini_cover", amp=0.05)),
 L("F1f", P(1, "vini_walk7b", amp=0.05)),
 L("F1g", PL(1, "numbers", amp=0.03, **{**NUMBERS, "step": 0})),
 L("F1h", PL(1, "numbers", amp=0.03, **{**NUMBERS, "step": 1})),
 L("F1i", PL(1, "scorecard", amp=0.03, **SCORE)),
 L("F1j", P(1, "vini_ucl", amp=0.04, fout=2.2)),
 CARD(7.0, PL(1, "end", title="IS REAL MADRID BETTER WITHOUT VINICIUS?", amp=0.02, fin=0.8,
             credits="Original voice: José Mourinho, Real Madrid press conferences (08.12.2026 and 09.12.2026)<br>"
                     "Sources: Real Madrid official statements and match report · Sky Sports · Cadena SER · Photos: press photography<br>"
                     "Tactical boards are illustrations · Narration: AI voice")),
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
                shots = [{"kind": "video", "src": R(sb["src"]), "ss": sb["ss"], "frames": nf, "slow": 1.0, "grade": "color", "monitor": bg, "safe": SAFE.get(sb["src"])}]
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
    json.dump({"fps": FPS, "total": total, "scenes": out, "vo": vo, "music": music, "name": "is-real-madrid-better-without-vinicius-EN"},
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
