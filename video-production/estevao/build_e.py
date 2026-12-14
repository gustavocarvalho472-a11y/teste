#!/usr/bin/env python3
"""Beyond Success — "Chelsea Are Making a Dangerous Mistake With Estevao" (brief of 10 Dec 2026). Built on the Haaland/Vinicius engine.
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
CBS, ALO = "cbs_a", "alonso_dec4"
SAFE = {CBS: (0.84, 0.84, 0.08, 0.04), ALO: (0.80, 0.80, 0.04, 0.18)}   # Paramount+ bug (bottom right) and Mighty Blues News logo (top right) cropped out

# ------------------------------------------------------------------ helpers
_meta = {}
FIX = {}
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
        if m["w"] < 1300:      # never blow a small photo up: frame it (vertical) or print it (landscape)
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
def mk_video(src, ss, style="broll", slow=1.0, grade="color", move=None, face=True, safe=None):
    def f(nf, i):
        use(f"{src}@{ss}")
        sh = {"kind": "video", "src": R(src), "ss": ss, "a": ss, "frames": nf, "safe": safe or SAFE.get(src), "slow": slow, "grade": grade, "shot": style}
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
def V(w, src, ss, *ovs, style="broll", slow=1.0, grade="color", move=None, face=True, safe=None, **k): return part(w, mk_video(src, ss, style, slow, grade, move, face, safe), *ovs, **k)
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
CH = lambda n, t: O("date", 0.3, 4.6, text=f"CHAPTER {n} · {t}")
HEN = "Thierry Henry"; CAR = "Jamie Carragher"; XA = "Xabi Alonso"
HENL = O("lower", 0.4, 4.6, name="Thierry Henry", role="CBS Sports Golazo · 25 November 2025", col="#C6FF00")
CARL = O("lower", 0.4, 4.6, name="Jamie Carragher", role="CBS Sports Golazo · 25 November 2025", col="#C6FF00")
XAL = O("lower", 0.4, 4.6, name="Xabi Alonso", role="Chelsea press conference · 4 December 2026", col="#C6FF00")
NUM1 = dict(a=ph("est_back41"), apos="50% 20%", b=ph("xa_dug"), bpos="50% 20%", n1="2", l1="STARTS", s1="Premier League 2026–27 · 14 games",
            n2="278", l2="MINUTES", s2="Source: Chelsea FC · December 2026")
NUM2 = dict(a=ph("est_blue2"), apos="50% 20%", b=ph("est_bw41"), bpos="50% 15%", n1="2", l1="GOALS", s1="From the bench · in three days",
            n2="2", l2="STARTS", s2="All season")
ROWS = [("18 SEP", "Brentford", "3–0", "Chelsea", "L"), ("24 OCT", "Chelsea", "0–2", "Tottenham", "L"), ("8 NOV", "Sunderland", "1–0", "Chelsea", "L"),
        ("21 NOV", "Chelsea", "1–4", "Leeds", "L"), ("27 NOV", "Nott'm Forest", "3–2", "Chelsea", "L")]
RES = dict(photo=ph("xa_pens"), kicker="Chelsea · Premier League 2026–27", title="BEFORE PALACE", rows=ROWS, note="Selected defeats · source: Premier League results")

# ------------------------------------------------------------------ tactical boards (fractions of the board's length)
def pl(id, team, x, y, num="", name="", hypo=False, t0=None, t1=None, big=False):
    d = {"id": id, "team": team, "x": x, "y": y, "num": num, "name": name, "hypo": hypo, "big": big}
    if t0: d["t0"] = t0
    if t1: d["t1"] = t1
    return d
T1 = {"id": "t1_balde", "title": "55' · CHELSEA 2–0 BARCELONA", "label": LAB_RECON.upper(), "players": [
        pl("est", "key", 76, 62, "41", "ESTÊVÃO", big=True), pl("bal", "bar", 86, 56, "3", "BALDE"), pl("cb1", "bar", 95, 40), pl("cb2", "bar", 95, 28),
        pl("gk", "bar", 104, 34), pl("ch9", "bar2", 92, 33)],
      "moves": [{"id": "est", "t0": .18, "t1": .52, "x": 90, "y": 51}, {"id": "bal", "t0": .24, "t1": .56, "x": 88, "y": 55},
                {"id": "est", "t0": .54, "t1": .7, "x": 96, "y": 45, "fx": 90, "fy": 51}, {"id": "cb1", "t0": .5, "t1": .72, "x": 97, "y": 42}],
      "arrows": [{"from": [76, 62], "to": [89.6, 51.4], "t0": .18, "t1": .5, "bend": .25}, {"from": [96, 45], "to": [105, 37.5], "t0": .76, "t1": .86}],
      "circles": [{"at": "est", "t0": .7, "t1": .86, "r": 2.2}],
      "texts": [{"x": 96, "y": 1010, "text": "RECEIVES ON THE RIGHT", "t0": .04, "t1": .3, "size": 30},
                {"x": 96, "y": 1010, "text": "GOES PAST BALDE · INTO THE BOX", "t0": .32, "t1": .7, "size": 30},
                {"x": 96, "y": 1010, "text": "FINISH FROM A TIGHT ANGLE", "t0": .72, "size": 30, "col": "#C6FF00"}]}
T2 = {"id": "t2_legs", "title": "TIRED LEGS  ·  FRESH LEGS", "label": LAB_HYPO.upper(), "players": [
        pl("est", "key", 82, 60, "41", "ESTÊVÃO", big=True), pl("fb", "ghost", 87, 57, "", "FULL-BACK"), pl("cb", "ghost", 96, 42),
        pl("cm", "ghost", 89, 50, t0=.52)],
      "moves": [{"id": "est", "t0": .1, "t1": .38, "x": 95, "y": 50}, {"id": "fb", "t0": .16, "t1": .44, "x": 90, "y": 56},
                {"id": "est", "t0": .52, "t1": .66, "x": 86, "y": 58, "fx": 82, "fy": 60}, {"id": "fb", "t0": .52, "t1": .62, "x": 86.5, "y": 56.5, "fx": 87, "fy": 57},
                {"id": "cm", "t0": .56, "t1": .72, "x": 88, "y": 55}],
      "arrows": [{"from": [82, 60], "to": [94.6, 50.4], "t0": .1, "t1": .36, "until": .48, "bend": .2}],
      "zones": [{"x": 90, "y": 44, "d": 9, "w": 14, "t0": .3, "t1": .48}],
      "circles": [{"at": "est", "t0": .7, "r": 2.2, "col": "#E5322D"}],
      "texts": [{"x": 96, "y": 1010, "text": "FROM THE BENCH · 85' · A TIRED FULL-BACK, SPACE TO ATTACK", "t0": .06, "t1": .48, "size": 30},
                {"x": 96, "y": 1010, "text": "FROM THE START · A FRESH FULL-BACK, COVER, NO SPACE", "t0": .52, "size": 30, "col": "#ffb3b0"}]}

# ------------------------------------------------------------------ soundbite cut lists (source times checked by ASR + shot detection)
# CBS close-ups only: wide studio shots (UEFA desk/scoreboards) and match footage are covered with photos.
H1a = SB(CBS, 221.30, 3.65, [(0.05, 1.7, "Let him cook. *Let him play.*", HEN), (1.75, 3.6, "We need to enjoy this type of players.", HEN)], cuts=[(0.0, "tight"), (3.15, P(1, "hen_freeze", amp=0.0, face=[0.5, 0.3, 0.3]))], music=("none", 1.0),
         ovs=[O("date", 0.0, None, text="NOVEMBER 2025 · CBS SPORTS")])
H2 = SB(CBS, 109.5, 7.4, [(0.0, 3.6, "A guy like that, *you have to let him paint.*", HEN), (3.7, 7.35, "You don't go to the house of the painter and tell him what to do. *Let him paint.*", HEN)],
        cuts=[(0.0, P(1, "th_smile", amp=0.06)), (3.7, P(1, "est_kiss", amp=0.07))])
H3 = SB(CBS, 177.5, 16.8, [(0.0, 6.8, "I do think so, because coaches are scared of transition, counter-attack, playing against a low block.", HEN),
                          (6.9, 11.8, "If you lose the ball too early, you're going to get done.", HEN), (11.9, 16.75, "But the first quality of the kid is to dribble. *Why are you going to take that away?*", HEN)],
        cuts=[(0.0, "talk"), (6.9, P(1, "est_pray", amp=0.06)), (10.1, "tight"), (13.1, P(1, "est_pal2", amp=0.06))],
        ovs=[O("lower", 1.5, 6.6, name="Thierry Henry", role="CBS Sports Golazo · 25 November 2025", col="#C6FF00")])
H4 = SB(CBS, 204.4, 16.5, [(0.0, 5.6, "If I don't go at you five, six, seven times… how am I going to have the eighth time?", HEN),
                          (5.7, 9.6, "The ninth time, he doesn't want me any more.", HEN), (9.7, 16.45, "If I pass the ball all the time, *it's an easy job for you* as a right-back or a left-back.", HEN)],
        cuts=[(0.0, P(1, "est_run", amp=0.07)), (3.4, "talk"), (9.8, P(1, "th_pires", grade="bw", amp=0.05)), (11.8, "tight")])
C1 = SB(CBS, 289.0, 17.5, [(0.0, 5.0, "I think the most difficult thing in football… is dribbling.", CAR), (5.1, 11.0, "Even great teams, they'll only have one player who can really dribble.", CAR),
                          (11.1, 17.45, "When you've got someone who can do it, *that's why we love Maradona.*", CAR)],
        cuts=[(0.0, P(1, "car_mic", amp=0.06)), (3.4, "talk"), (7.8, P(1, "est_wings", amp=0.06)), (10.4, "talk"), (14.6, P(1, "car_lfc", grade="bw", amp=0.06))],
        ovs=[O("lower", 3.6, 7.6, name="Jamie Carragher", role="CBS Sports Golazo · 25 November 2025", col="#C6FF00")])
H5a = SB(CBS, 256.0, 7.6, [(0.0, 3.4, "I said: you come on, whenever you have the ball…", HEN), (3.5, 7.55, "*one v one, do what you have to do.*", HEN)], cuts=[(0.0, "talk")],
         ovs=[O("date", 0.2, None, text="PARIS OLYMPICS · SEMI-FINAL · FRANCE v EGYPT")])
H5b = SB(CBS, 272.0, 10.2, [(0.0, 4.6, "Next thing you know: yellow, second yellow, right-back sent off. We won the game.", HEN),
                           (4.7, 10.15, "What made you arrive there? *Dribbling.*", HEN)],
         cuts=[(0.0, P(1, "th_14", grade="bw", amp=0.06)), (3.4, "talk"), (7.7, P(1, "est_scream", amp=0.06))])
A0 = SB(ALO, 528.5, 11.8, [(0.0, 7.6, "There's a bit of noise that, if Chelsea hadn't turned it around against Palace, your job might be in question?", "Question"),
                          (8.9, 11.75, "Probably that's more *paper talk than real talk.*", XA)], cuts=[(0.0, "talk"), (8.8, "tight")], ovs=[XAL])
A1 = SB(ALO, 163.0, 13.0, [(0.0, 9.6, "He can produce these *special moments, these magical moments*, to break through a moment that was needed against the low block.", XA),
                          (9.7, 12.95, "He's very good in short spaces…", XA)],
        cuts=[(0.0, "talk"), (9.7, "tight")], ovs=[XAL])
AT = SB(ALO, 178.45, 4.85, [(0.0, 4.8, "…but he's getting *closer and closer* and he's getting *more minutes.*", XA)], cuts=[(0.0, "tight")],
        ovs=[O("lower", 0.3, 4.5, name="Xabi Alonso", role="Chelsea press conference · 4 December 2026", col="#C6FF00")])
KQ = SB(CBS, 161.4, 10.5, [(0.0, 5.3, "Is the worry that, because he's young and he's playing a bit free…", "Kate Scott · CBS Sports"),
                          (5.4, 10.45, "…the longer he's with coaches, *it ends up getting coached out of him* a little bit?", "Kate Scott · CBS Sports")],
        cuts=[(0.0, P(1, "est_pal3", amp=0.06)), (1.1, "talk"), (4.9, P(1, "th_burg", grade="bw", amp=0.05)), (8.6, "talk")])
H7 = SB(CBS, 142.0, 9.5, [(0.0, 5.0, "That's why I think Ryan Giggs was one of the best: he's coming at you the whole game.", HEN),
                         (5.1, 9.45, "Whether he's having a good game or not, *he's trying to take you on.*", HEN)],
        cuts=[(0.0, P(1, "gig_young", amp=0.06)), (5.9, "talk")])
H1b = SB(CBS, 221.30, 3.65, [(0.05, 1.7, "Let him cook. *Let him play.*", HEN), (1.75, 3.6, "We need to enjoy this type of players.", HEN)], cuts=[(0.0, "talk"), (3.15, P(1, "hen_freeze", amp=0.0, face=[0.5, 0.3, 0.3]))],
         music=("finale", 0.5), fout=1.6)

# ------------------------------------------------------------------ STORYBOARD
SEQ = [
 # COLD OPEN (Goalato structure): Henry's full sentence at second 0 → the recent scene in present tense → real voice → title line → planted number
 H1a,
 L("o01", PL(.38, "scorecard", sfx="hit", photo=ph("sb_stand"), kicker="Premier League · 2 December 2026 · Stamford Bridge", home="Chelsea", score="0–1", away="Palace",
             c1="#034694", c2="#C41E3A", scorers="Three league defeats in a row"), P(.31, "xa_dug", amp=0.07), P(.31, "est_bw41", grade="bw", amp=0.07), music=("drone", 1.0)),
 L("o02", PL(.3, "clock", sfx="tick", photo=ph("sb_wide"), states=[(0.0, dict(kicker="Chelsea v Crystal Palace", big="90+4'", label="Colwill · 1–1")),
                                                                     (1.3, dict(kicker="Chelsea v Crystal Palace", big="90+6'", label="Estêvão · 2–1", col="#C6FF00"))]),
          V(.5, "pal_fan3", 1.6, O("date", 0.1, None, text="FILMED FROM THE STANDS · 2 DECEMBER 2026"), face=False, move="in", safe=(1.0, 0.317, 0.0, 0.2)), P(.2, "est_fists", amp=0.09)),
 L("o03", P(.5, "est_smile", O("date", 0.2, None, text="5 DECEMBER · CHELSEA 3–0 LIVERPOOL"), amp=0.08), V(.5, ALO, 200.0, style="talk")),
 AT,
 L("o04", P(.5, "th_cap", grade="bw", amp=0.07), P(.5, "est_close", O("word", 0.3, None, text="LET HIM PLAY", size=170), amp=0.07), music=("beat", 0.85)),
 L("o05", PL(.66, "numbers", sfx="hit", states=[(0.0, {"step": 0}), (3.2, {"step": 1})], **NUM1), P(.34, "est_back57", amp=0.07)),
 L("o06", V(.3, CBS, 228.5, style="talk"), P(.7, "est_barca", amp=0.07)),
 # CHAPTER ONE — the question
 L("n01", V(.5, "bar_unseen", 74.0, CH("ONE", "THE QUESTION"), face=False, move="in"), V(.5, "bar_unseen", 25.5, face=False, move="in"), music=("beat", 0.75)),
 L("n02", V(.42, "bar_unseen", 259.0, O("date", 0.1, None, text="55' · ESTÊVÃO PAST BALDE · FILMED FROM THE STANDS"), face=False, move="in", safe=(0.72, 0.72, 0.2, 0.0)), V(.24, "bar_unseen", 264.8, face=False), PL(.34, "scorecard", sfx="hit", photo=ph("est_cele10"), pos="50% 25%", kicker="UEFA Champions League · 25 November 2025 · Stamford Bridge",
                         home="Chelsea", score="3–0", away="Barcelona", c1="#034694", c2="#A3133F", scorers="Koundé (o.g.) · Estêvão 55' · Delap &nbsp;—&nbsp; Araújo sent off 44'")),
 L("n03", V(.55, CBS, 172.2, style="talk"), P(.45, "est_ucl2", amp=0.07)),
 H2,
 L("n04", V(.45, CBS, 152.6, style="talk"), P(.55, "est_head", amp=0.07)),
 KQ, H3,
 L("n05", V(.17, CBS, 251.3, style="talk"), P(.33, "est_close6", amp=0.06), V(.25, CBS, 137.6, style="talk"), V(.25, "bar_unseen", 54.2, face=False, move="in")),
 H4, C1,
 L("n06", P(.6, "dou", O("date", 0.2, None, text="PARIS 2024 · FRANCE U23 · HENRY AS HEAD COACH"), amp=0.06), V(.4, CBS, 241.0, style="talk")),
 H5a, H5b,
 L("n07", P(.5, "est_palbw", grade="bw", amp=0.06), P(.5, "xa_close", O("date", 0.3, None, text="JULY 2026 · CHELSEA"), amp=0.06)),
 # CHAPTER TWO — the warning before the warning (Madrid)
 L("n08", P(.5, "xa_shield", CH("TWO", "THE WARNING BEFORE THE WARNING"), amp=0.06), P(.5, "xa_meister", O("date", 0.2, None, text="LEVERKUSEN · 2023–24 · UNBEATEN"), amp=0.06), music=("drone", 0.85)),
 L("n09", P(.45, "xa_rmpres", O("date", 0.2, None, text="REAL MADRID · 2025"), amp=0.05), P(.55, "vin_cele", amp=0.07)),
 L("n10", P(.28, "vin_serious", O("date", 0.2, None, text="EL CLÁSICO · OCTOBER 2025"), amp=0.06), PX(.24, "vin_serious", bg="vin_bw", fx=0.6, dark=0.5),
          PL(.48, "clip", sfx="whoosh", photo=ph("xa_rmtrain"), outlet="Sports Illustrated", date="January 2026", size=56,
             head="The Three Real Madrid Stars Who Were *‘Unconvinced’ by Xabi Alonso*", dek="Vinícius Júnior, Jude Bellingham and Federico Valverde — as reported by The Athletic")),
 L("n11", PL(.55, "stat", sfx="hit", photo=ph("xa_rmtrain"), pos="50% 20%", kicker="Real Madrid · 12 January 2026", big="7", size=320, col="#C6FF00",
             label="months — gone after the Supercopa final defeat to Barcelona", focus=(0.3, 0.5)),
          PL(.45, "clip", photo=ph("xa_rmpres"), outlet="Al Jazeera", date="13 January 2026", size=54, head="Why was Alonso sacked by Real Madrid, and *who’s their new manager Arbeloa?*")),
 L("n12", DUO(1, ["xa_vini", "vin_bw"], caps=["Alonso & Vinícius · 2025", None])),
 L("cta", P(1, "est_wings", O("cta", 0.4, None, main="Subscribe", small="Beyond Success"), amp=0.06) if False else P(1, "est_pal", O("cta", 0.4, None, main="Subscribe", small="Beyond Success"), amp=0.06)),
 # CHAPTER THREE — the number
 L("n13", P(.5, "xa_cfc", CH("THREE", "THE NUMBER"), amp=0.05), P(.5, "xa_cross", amp=0.06), music=("beat", 0.9)),
 L("n14", PL(.45, "numbers", amp=0.03, **{**NUM1, "step": 1}), P(.3, "xa_shield2", grade="bw", amp=0.06), P(.25, "est_kid", amp=0.06)),
 L("n15", PL(.72, "results", sfx="tick", states=[(0.0, {"step": 0}), (2.6, {"step": 1}), (4.5, {"step": 2}), (6.6, {"step": 4}), (12.2, {"step": 5})], **RES),
          P(.28, "xa_serious", amp=0.05)),
 L("n16", P(1, "xa_dark", amp=0.05)),
 A0,
 L("n17", V(.2, ALO, 40.0, style="talk"), P(.2, "est_kneel", amp=0.06), P(.2, "est_white", amp=0.06), V(.2, ALO, 300.0, style="talk"), P(.2, "xa_side", amp=0.05)),
 # CHAPTER FOUR — six minutes
 L("n18", P(.5, "sb_aerial", CH("FOUR", "SIX MINUTES"), amp=0.05),
          PL(.5, "scorecard", sfx="hit", photo=ph("sb_stand"), kicker="Premier League · 2 December 2026 · Stamford Bridge", home="Chelsea", score="0–1", away="Palace",
             c1="#034694", c2="#C41E3A", scorers="Mateta 49'"), music=("drone", 0.9)),
 L("n19", V(.5, ALO, 92.0, style="talk"), P(.5, "est_pray", amp=0.06) if False else P(.5, "est_white2", amp=0.06)),
 L("n20", PL(1, "clock", sfx="tick", photo=ph("sb_wide"), states=[(0.0, dict(kicker="Chelsea v Crystal Palace", big="90+4'", label="Colwill · 1–1")),
                                                                 (5.2, dict(kicker="Chelsea v Crystal Palace", big="90+6'", label="Estêvão · 2–1", col="#C6FF00"))])),
 CARD(2.6, P(1, "est_slide", amp=0.08), music=("finale", 1.0)),
 L("n21", P(.4, "est_cele52", amp=0.07),
          PL(.6, "stat", sfx="hit", photo=ph("est_ball"), pos="50% 25%", kicker="Premier League history", big="3RD", size=300, col="#C6FF00",
             label="teenager with two winning goals in the 90th minute or later — after Wayne Rooney and Kelechi Iheanacho (via GOAL)", focus=(0.3, 0.5))),
 L("n22", P(.25, "est_sq", amp=0.06), P(.25, "est_back41", amp=0.06), PX(.25, "est_head", bg="est_ball", fx=0.6, dark=0.5), P(.25, "est_ball", amp=0.05)),
 CARD(6.2, PL(1, "quote", photo=ph("est_white2"), pos="50% 25%", col="#C6FF00", size=70, qw=1250,
              text="He's a wonderkid. He's labelled that for a reason. He can always create magical moments out of nothing.", who="Levi Colwill · after Chelsea 2–1 Crystal Palace")),
 # CHAPTER FIVE — the promise
 L("n23", P(1, "xa_press", CH("FIVE", "THE PROMISE"), amp=0.05), music=("beat", 0.75)),
 A1,
 L("n24", PL(1, "quote", photo=ph("xa_side"), pos="50% 25%", col="#C6FF00", size=78, text="He needs to keep working… he's getting closer and closer… he's getting more minutes.",
             who="Xabi Alonso · 4 December 2026")),
 L("n25", PL(.4, "scorecard", sfx="hit", photo=ph("est_blue2"), pos="50% 20%", kicker="Premier League · 5 December 2026 · Stamford Bridge", home="Chelsea", score="3–0",
             away="Liverpool", c1="#034694", c2="#C8102E", scorers="Caicedo 17' · Emegha 82' · Estêvão 87' &nbsp;—&nbsp; Barcola sent off 60'"),
          P(.3, "est_blue2", amp=0.07), V(.3, ALO, 120.0, style="talk")),
 L("n26", PL(1, "numbers", sfx="hit", states=[(0.0, {"step": 0}), (2.4, {"step": 1})], **NUM2)),
 # FINAL CHAPTER — let him play
 L("n27", P(.3, "est_arms", CH("SIX", "LET HIM PLAY"), amp=0.06), TAC(.7, T2), music=("drone", 0.7)),
 H7,
 L("n28", P(.5, "vin_slide", grade="bw", amp=0.05), P(.5, "xa_mic", amp=0.05)),
 L("n29", P(.5, "est_cele10", amp=0.06) if False else P(.5, "xa_clap", amp=0.05), PX(.5, "est_back57", bg="sb_night", fx=0.6, dark=0.5), music=("finale", 0.9)),
 L("n30", P(.5, "th_hips", amp=0.05), P(.5, "est_cele10", amp=0.05)),
 H1b,
 CARD(7.0, PL(1, "end", title="CHELSEA ARE MAKING A DANGEROUS MISTAKE WITH ESTÊVÃO", amp=0.02, fin=0.8,
             credits="Original voices: Thierry Henry & Jamie Carragher, CBS Sports Golazo (25.11.2025) · Xabi Alonso, Chelsea press conference (04.12.2026)<br>"
                     "Sources: Chelsea FC · Sky Sports · ESPN · GOAL · Sports Illustrated · Al Jazeera · Photos: press photography<br>"
                     "Tactical boards are illustrations · Narration: AI voice (Cartesia) · Music: AI-generated")),
]
BANNED = [(CBS, 100.0, 137.0)]   # match footage + wide UEFA studio shots at the top of the CBS clip
for it in SEQ:
    if isinstance(it, dict) and it.get("sb") and it["src"] == CBS:
        assert not (it["ss"] < 137.0 and any(isinstance(sp, str) for _, sp in it["cuts"])), "CBS video before 137 s is match footage — audio only"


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
    json.dump({"fps": FPS, "total": total, "scenes": out, "vo": vo, "music": music, "name": "chelsea-dangerous-mistake-estevao-EN"},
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
