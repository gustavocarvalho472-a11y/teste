#!/usr/bin/env python3
"""Timeline for 'Mourinho Called Real Madrid Spoiled. And He Was Right.' (v3 style: Cinema + Revista, photo-led, smooth camera).
Sources: Real Madrid official site (press conference, interviews, presentation, training, photo galleries) + Pinterest photos.
Writes build/v3/timeline.json + build/v3/gfx.json; render with node gfx2.js build/v3 and BUILD=build/v3 python3 assemble3.py."""
import json, os
import cv2
import camera, faces
ROOT = os.path.dirname(os.path.abspath(__file__)); FPS = 25; B3 = os.path.join(ROOT, os.environ.get("BUILD", "build/v3")); os.makedirs(B3, exist_ok=True)
R = lambda n: f"{ROOT}/assets/real/{n}.mp4"; PHD = f"{ROOT}/assets/photos"
DUR = json.load(open(f"{ROOT}/assets/vo/durations.json"))
TEXT = {i: t for i, t in (l.strip().split("|", 1) for l in open(f"{ROOT}/lines.txt") if "|" in l)}
camera.MAXMAG = 1.9
camera.MAXMAG_PHOTO = 1.22

NFT, NFS, RT1, RT2 = "netflix_trailer_a", "nf_c3", "rmtv_0710", "rmtv_1908"
BET, DER, ALA, MBA, TRN, PRV = "mou_betis", "mou_derby", "mou_alaves", "mbappe_rdp", "training_nov27", "mou_previa_alaves"
D13, C13 = "mou_diego_lopez_2013", "mou_copa_final_2013"   # 2013 archive (Radio Marca feed of the 7 May presser; audio of the 17 May Copa final presser): audio only, photos on screen
RMTV = (0.80, 0.80, 0.02, 0.0)   # Realmadrid.tv crest bug sits at x 0.83-0.89, y 0.03-0.17: crop the right side, keep the top (heads)
NFLX = (0.78, 0.78, 0.03, 0.155)   # Netflix trailers: letterboxed 60px top/bottom, NETFLIX bug at x 0.85-0.95, y 0.10-0.15
SAFE = {**{k: RMTV for k in (RT1, BET, DER, ALA, MBA, TRN, PRV)}, NFT: NFLX, NFS: NFLX, RT2: (0.86, 0.86, 0.02, 0.0)}   # RT2 bug at x 0.90-0.94
WEB = f"{ROOT}/assets/photos/web"
BANNED = [(NFT, 31.0, 32.5), (NFT, 39.4, 41.0), (NFT, 80.8, 83.5), (NFT, 89.8, 90.85), (NFT, 114.0, 115.2), (NFT, 125.4, 127.5)]
_meta = {}
def pmeta(n):
    if n not in _meta:
        f = f"{PHD}/p/{n}.jpg"; im = cv2.imread(f); h, w = im.shape[:2]
        face = FIX.get(n, {}).get("face0", "auto")
        if face == "auto": face = faces.face_box(f)
        _meta[n] = {"w": w, "h": h, "face": face, "kind": "full" if w >= 1440 else ("print" if w / h >= 1.25 else "panel")}
    return _meta[n]
FIX = {"mba_gk": {"face0": [0.355, 0.13, 0.07]},       # detector picks the goalkeeper; frame Mbappé
       "mou10_cr7": {"face0": [0.64, 0.16, 0.08]},    # detector picks a knee; Mourinho is top right
       "mou26_point": {"face0": [0.50, 0.18, 0.13]}}  # detector picks the hand/folder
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
POOLS = {
 # Netflix (trailer NFT / trophy-room teaser NFS): each window is ONE clean shot of Mourinho, cut points measured frame by frame
 "nf_doc":  [V(NFS, 16.35, 19.3), V(NFT, 0.12, 2.42), V(NFS, 20.95, 24.6), V(NFS, 46.4, 51.5), V(NFT, 72.55, 74.52), V(NFS, 51.7, 54.75),
             V(NFT, 134.4, 135.95), V(NFS, 28.4, 31.3), V(NFT, 2.6, 3.86), V(NFS, 5.8, 9.7), V(NFT, 20.48, 22.45), V(NFT, 64.2, 65.7)],
 "leave":   [V(NFT, 131.98, 134.28), V(NFS, 0.15, 3.45)],                       # from behind, walking away
 # the trailer's archive shots of UEFA / Premier League matches are banned (channel rule) -> see BANNED below; old moments come from photos
 "old_b":   [V(NFT, 11.7, 13.68)],                                            # tunnel from behind (Netflix crew)
 "old_rm":  [V(NFT, 97.45, 99.28)],                                           # the 2012 Liga title toss (San Mamés, LaLiga archive)
 "nf_cas":  [V(NFT, 90.9, 91.97), V(NFT, 88.96, 89.78)],                       # Casillas in the series, Casillas in goal (Spanair era)
 "rt1_v":   [V(RT1, 23.8, 26.3), V(RT1, 26.5, 28.65), V(RT1, 43.9, 46.2), V(RT1, 46.4, 48.55), V(RT1, 48.75, 51.6), V(RT1, 77.4, 79.9),
             V(RT1, 83.55, 86.2), V(RT1, 141.0, 143.5), V(RT1, 136.0, 138.5), V(RT1, 112.9, 115.7)],
 "train_v": [V(TRN, 15.5, 18.0), V(TRN, 18.5, 21.0), V(TRN, 23.0, 25.5), V(TRN, 32.0, 34.5), V(TRN, 35.0, 37.5), 
             V(TRN, 27.1, 29.5), V(TRN, 43.3, 45.5), V(TRN, 53.7, 56.2), V(TRN, 2.75, 5.3), V(TRN, 37.6, 39.6)],
 "mou_v":   [V(ALA, 560.0, 562.5), V(BET, 300.0, 302.5), V(DER, 600.0, 602.5), V(ALA, 640.0, 642.5), V(BET, 420.0, 422.5),
             V(PRV, 30.0, 32.5), V(PRV, 120.0, 122.5), V(PRV, 240.0, 242.5), V(PRV, 400.0, 402.5), V(PRV, 600.0, 602.5), V(PRV, 800.0, 802.5),
             V(ALA, 100.0, 102.5), V(ALA, 300.0, 302.5), V(DER, 100.0, 102.5), V(DER, 300.0, 302.5), V(BET, 60.0, 62.5), V(BET, 500.0, 502.5),
             V(PRV, 200.0, 202.5), V(PRV, 300.0, 302.5), V(PRV, 500.0, 502.5), V(PRV, 700.0, 702.5), V(PRV, 900.0, 902.5), V(PRV, 1000.0, 1002.5), V(PRV, 1100.0, 1102.5), V(PRV, 1200.0, 1202.5),
             V(ALA, 50.0, 52.5), V(ALA, 200.0, 202.5), V(ALA, 400.0, 402.5), V(ALA, 700.0, 702.5), V(DER, 200.0, 202.5), V(DER, 400.0, 402.5), V(BET, 100.0, 102.5), V(BET, 250.0, 252.5), V(BET, 550.0, 552.5)],
 "wins":    P("barca_wall", "barca_slide", "psv_cele1", "barca_cele_v", "psv_huddle", "barca_cele2", "psv_duel", "barca_hug2", "psv_mbappe", "psv_arm"),
}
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
        if it["src"] in (R(NFT), R(NFS)): sh["zcap"] = 1.15   # Netflix: the letterbox/bug crop already enlarges 1.28x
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
def SB(src, ss, d, phrases, l3=None, slate=None, visual=None, punch=True, tail=0.0, vcuts=(), broll=(), zcap=9.0, fo=0.35, safe=None, vcut=3.4):
    """tail: seconds of picture after the voice ends (L-cut, nat audio stops at d); vcuts: extra picture cuts (s) where the source itself cuts;
    broll: (t0, t1) ranges that are b-roll in the source (wider, gentler framing); zcap: max zoom for the whole bite"""
    return {"sb": True, "src": src, "ss": ss, "d": d, "phrases": phrases, "l3": l3, "slate": slate, "visual": visual, "punch": punch, "tail": tail,
            "vcuts": vcuts, "broll": broll, "zcap": zcap, "fo": fo, "safe": safe, "vcut": vcut}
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


REQ = [["01", "More holidays", "for the national team players"], ["02", "Training one hour later", "because of the traffic in Madrid"], ["03", "No team hotel", "meet on matchday, go straight to the stadium"]]

NOFACE = (TRN,)
SEQ = [
 # ---------------------------------------------------------------- cold open: the authority's own voice
 SB(NFT, 74.9, 5.85, [(0.0, 5.8, "There are things that *I don't accept,* and I will never accept.", "José Mourinho")], punch=False),
 L("n01", PLT(1, "quote", text="In a short period of time, I realised they were <em>spoiled.</em>", who="José Mourinho on Real Madrid · MOURINHO (Netflix) · August 2026", **bgfit("mou10_bw"), size=96), music="drone"),
 L("n02", F(.42, "nf_doc", cut=2.4), PLT(.58, "web", tag="Gamereactor · 12 August 2026", url="gamereactor.eu/mourinho-talks-about-casillas-in-the-netflix-documentary-i-realised-theyre-spoiled", shot=WEB + "/gr_top.png", bg=ph("mou26_walk"), h=800, focus=(0.42, 0.28), amp=0.07)),
 L("n03", F(1, "wins", SL("Aug – Nov 2026 — Ten wins in a row", a=0.3, b=-0.2), cut=1.4)),
 L("n04", F(.13, "@mou05_shout", cut=12), F(.13, "@mou10_campnou,mou_binoc", cut=12), F(.12, "@mou11_pep", cut=12), F(.22, "nf_doc"), PLT(.40, "print", photo=ph("mou10_party"), caption="Real Madrid, 2010–13.", meta="Mourinho and his players", pos="50% 30%", rot=-1.0)),
 CARD("title", 4.4, sfx="title", kicker="A football story", l1="Mourinho Called Real Madrid", l2="<i>Spoiled.</i> He Was Right.", sub="2010 · Three requests &nbsp;·&nbsp; 2026 · One rule", photo=ph("mou10_desk"), pos="50% 22%"),
 # ---------------------------------------------------------------- 01 · 2010
 CARD("chapter", 3.2, num="01", date="Summer 2010 — Madrid", title="Three<br>Requests", synopsis="The captain's first three conversations with his new coach.", photo=ph("cas10_wc"), pos=chap("cas10_wc")),
 L("n05", F(1, "@mou10_inter,cas10_goal", SL("Summer 2010 — From Inter, with the treble", a=0.3, b=3.4), L3("Iker Casillas", "Real Madrid captain · World champion, 2010", a=3.6, b=-0.1), cut=12)),
 SB(RT2, 65.45, 7.9, [(0.0, 7.8, "The first time, in 2010, I came *thinking about myself.*", None)], l3=("José Mourinho", "Real Madrid TV · 19 August 2026"), punch=False, vcuts=(5.95,), broll=((5.95, 99),)),   # 2nd shot is the wide trophy-room angle: keep it wide
 L("n06", PLT(1, "list3", tag="Iker Casillas · three requests · 2010", photo=ph("nf_close"), rows=REQ, n=1, sfx="tick")),
 L("n07", PLT(1, "list3", tag="Iker Casillas · three requests · 2010", photo=ph("nf_close"), rows=REQ, n=2, sfx="tick")),
 L("n08", PLT(1, "list3", tag="Iker Casillas · three requests · 2010", photo=ph("nf_close"), rows=REQ, n=3, sfx="tick")),
 L("n09", PLT(.56, "web", tag="Gamereactor · 12 August 2026", url="gamereactor.eu/mourinho-talks-about-casillas-in-the-netflix-documentary-i-realised-theyre-spoiled", shot=WEB + "/gr_body.png", bg=ph("mou10_office"), h=328, top=330, focus=(0.5, 0.45), amp=0.06), F(.44, "@rm10_team")),
 L("n10", PLT(1, "quote", text="Mentally, they were in a <em>very bad place.</em>", who="José Mourinho on the Real Madrid of 2010 · MOURINHO (Netflix)", **bgfit("mou10_white"), size=100)),
 # ---------------------------------------------------------------- 02 · 2026
 CARD("chapter", 3.2, num="02", date="Spring 2026 — Madrid", title="Same<br>Symptom", synopsis="Two seasons without a major trophy, two coaches gone, and a fight at Valdebebas.", photo=ph("tch_dark"), pos=chap("tch_dark")),
 L("n11", F(.34, "@psv_stadium2", SL("2024 – 2026 — No league, no Champions League", a=0.3), cut=12), F(.24, "train_v"),
      PLT(.42, "clipping", source="Report · Al Jazeera", date="7 May 2026", bg=ph("alaves_head"), text="Valverde is *taken to hospital* after a training-ground clash with Tchouaméni.", note="Paraphrased from the report · not a quote")),
 L("n12", F(1, "@tch_port,tch_kit", cut=12)),
 L("n13", F(.4, "@bale_rm,bale_medal", cut=12), PLT(.6, "quote", text="At a big club like Madrid, you don't really need to coach. You need to <em>manage egos.</em>", who="Gareth Bale · The Athletic · June 2026", **bgfit("bale_clap"), size=76)),
 SB(RT2, 301.95, 6.05, [(0.0, 1.9, "It's a squad with good players,", None), (2.0, 6.0, "very good players. *Very, very, very good.*", None)], slate="19 · 08 · 2026 — Real Madrid TV", punch=False, safe=(0.78, 0.78, 0.02, 0.0), zcap=1.2),   # tighter crop: RMTV caption bottom-right
 # ---------------------------------------------------------------- 03 · the war
 CARD("chapter", 3.2, num="03", date="2010 – 2013", title="This Is<br>War", synopsis="The first cure: fight everyone, including his own dressing room.", photo=ph("mou10_ronaldo"), pos=chap("mou10_ronaldo")),
 L("n14", F(.34, "@cas_spain"), PLT(.66, "quote", text="When you go to the national team, you can kiss each other. But not now. <em>This is war.</em>", who="José Mourinho, recalling what he told Casillas · MOURINHO (Netflix)", photo=ph("nf_int"), pos="50% 40%", size=72)),
 L("n15", F(.45, "@r12_title", SL("2011–12 — Real Madrid, champions of Spain", a=0.3), cut=12), PLT(.55, "impact", big="100", label="Points · La Liga 2011–12 · a first in history", **bgfit("mou10_vest"), size=330, sfx="hit", focus=(0.3, 0.35))),
 L("n16", F(.58, "old_b"), F(.42, "@mou_dugout", cut=12)),
 L("n17", F(.2, "nf_cas"), PLT(.8, "clipping", source="Iker Casillas · MOURINHO (Netflix)", date="August 2026", bg=ph("cas_now"), text="The relationship was *very cold.* In the end, *the rope broke.*", note="As reported by Sports Illustrated · translated · not verbatim quote")),
 SB(D13, 87.7, 8.9, [(0.0, 7.4, "For me, I like Diego López *more as a goalkeeper* than Iker Casillas.", None), (7.5, 8.8, "*It's simple.*", None)], l3=("José Mourinho", "Real Madrid press conference · 7 May 2013"), visual="@mou13_presser,cas12_green", vcut=12),
 L("n18a", F(1, "@mou10_presser,mou10_portrait", cut=12)),
 SB(C13, 114.45, 5.25, [(0.0, 5.1, "This is the *worst season* of my career.", None)], l3=("José Mourinho", "After the Copa del Rey final · 17 May 2013"), visual="@mou_thoughtful", vcut=12),
 L("n18b", F(1, "leave")),
 # ---------------------------------------------------------------- 04 · the mission
 CARD("chapter", 3.2, num="04", date="Summer 2026 — Valdebebas", title="The<br>Mission", synopsis="Thirteen years later, the same man comes back with one rule for everybody.", photo=ph("mou26_white"), pos=chap("mou26_white"), music="beat"),
 L("n19", F(.5, "@mou26_green,mou26_smile", cut=12), F(.5, "rt1_v")),
 SB(RT1, 4.2, 8.53, [(0.0, 3.3, "Words are *not enough,*", None), (3.4, 8.3, "because this is *like a mission.*", None)], l3=("José Mourinho", "Real Madrid TV · 10 July 2026"), punch=False, fo=0.2),
 SB(RT2, 135.6, 22.5, [(0.0, 7.2, "People think I come here with a feeling of…", None), (7.3, 15.6, "how do you say it… of *disciplining.* No.", None), (15.7, 22.4, "It's not that. I come with *common sense.*", None)], slate="19 · 08 · 2026 — Real Madrid TV", punch=[15.7], tail=0.75, vcuts=(1.12, 6.56, 21.92), broll=((0, 6.56), (21.92, 99))),   # b-roll + the wide trophy-room shot stay wide
 L("n20", F(1, "rt1_v")),
 L("n21", PLT(.62, "web", tag="ESPN · 25 September 2026", url="espn.com/soccer/story/_/id/50026378/jose-mourinho-nonnegotiable-rules-real-madrid-follow-dont-betray-me", shot=WEB + "/espn_comp.png", bg=ph("rt2_still"), h=811, top=120, focus=(0.42, 0.45), amp=0.06), F(.38, "mou_v")),
 L("n22", F(.5, "train_v"), F(.5, "train_v")),
 SB(MBA, 502.3, 2.0, [(0.0, 1.9, "He's a guy who *knows how to win,*", None)], l3=("Kylian Mbappé", "Real Madrid press conference"), visual="@mba_cele", vcut=12, fo=0.08, punch=False),
 SB(MBA, 511.62, 8.92, [(0.0, 8.8, "and who knows how to motivate a whole club, his whole group, *to go in the same direction* and win games.", None)], visual="@mba_group,mba_gk,mba_drib,mba_smile", punch=False),   # UEFA backdrop: audio only, official photos on screen
 # ---------------------------------------------------------------- 05 · like 2013
 CARD("chapter", 3.2, num="05", date="September 2026", title="Like<br>2013", synopsis="A defeat in Seville, a lost derby, and the old fights are back.", photo=ph("mou_touchline"), pos=chap("mou_touchline")),
 L("n24", F(1, "@betis_run", cut=12)),
 L("n25", F(.55, "@betis_pen", SC("BET", "1 – 0", "RMA", "FT · La Cartuja · 04.09.2026", "Mbappé · penalty saved in stoppage time", a=0.3), cut=12), F(.45, "mou_v")),
 SB(BET, 186.75, 7.5, [(0.0, 3.7, "In that sense, they're *smarter* than Real Madrid's players.", None), (3.8, 7.4, "Real Madrid's are pure. *They're naïve.*", None)], l3=("José Mourinho", "After Betis 1–0 Real Madrid · 4 September 2026")),
 L("n26", F(.55, "@derby_fouls", SC("ATM", "2 – 1", "RMA", "FT · Metropolitano · 20.09.2026", "Huijsen · sent off", a=0.3), cut=12), F(.45, "mou_v")),
 SB(DER, 27.2, 12.15, [(0.0, 6.6, "We can save the press conference, because *the story of the match is here.*", None), (6.7, 12.1, "Two *clear red cards.*", None)], punch=False, zcap=1.12),
 L("n27", PLT(.56, "clipping", source="Spanish & Catalan press", date="September 2026", bg=ph("der_still"), text="The second Mourinho era looks *as rocky as the first.* What was the point of bringing him back?", note="Summary of press coverage · not a quote"), F(.44, "mou_v")),
 L("n28", F(1, "mou_v")),
 L("n29", PLT(1, "print", photo=ph("mou10_cr7"), caption="Mourinho and Cristiano Ronaldo.", meta="Real Madrid · 2010–13", pos=obj_pos("mou10_cr7", 1112, 690, 0.4), rot=-0.8, amp=0.07)),
 SB(DER, 529.25, 16.06, [(0.0, 4.4, "But I liked the *pride.* I liked the *determination.*", None), (4.5, 16.0, "It's a good feeling for me *not to be disappointed with my players,* to have nothing to reproach them for.", None)], fo=0.1),
 L("n30", F(1, "mou_v")),
 L("n31", F(.5, "@barca_hug", cut=12), F(.5, "@psv_vini", cut=12)),
 L("n32", PLT(1, "versus", cols=[["2010", "War with the<br>dressing room"], ["2026", "Hard inside.<br>A shield outside."]], amp=0.03, sfx="whoosh")),
 # ---------------------------------------------------------------- 06 · the proof
 CARD("chapter", 3.2, num="06", date="October – November 2026", title="The<br>Proof", synopsis="The team that was supposed to collapse stops losing.", photo=ph("barca_bench"), pos=chap("barca_bench")),
 L("n33", F(1, "@psv_stadium", cut=12)),
 L("n34", F(1, "@espi_roma", SC("ROM", "3 – 4", "RMA", "FT · Rome · 14.10.2026", "3–1 down in the 80th minute", a=0.3), cut=12)),
 L("n35", F(1, "@barca_mbappe", SC("BAR", "1 – 2", "RMA", "FT · Camp Nou · 25.10.2026", "Mbappé · two goals", a=0.3), cut=12)),
 L("n36", F(.4, "mou_v", SL("09 · 11 · 2026 — La Liga Manager of the Month", a=0.3)), PLT(.6, "impact", big="77%", label="Best win rate in La Liga history · Opta", **bgfit("mou26_point"), size=300, sfx="hit", focus=(0.3, 0.35))),
 L("n37", F(1, "@psv_cele", SC("RMA", "5 – 1", "PSV", "FT · Bernabéu · 24.11.2026", "0–1 at half-time · ten wins in a row", a=0.3), cut=12)),
 # ---------------------------------------------------------------- the test
 L("n38", F(.5, "@alaves_dark", SC("RMA", "1 – 2", "ALA", "FT · Bernabéu · 28.11.2026", "Bellingham · sent off", a=0.3), cut=12), F(.5, "mou_v")),
 L("n39", F(.5, "@alaves_mou", cut=12), F(.5, "mou_v")),
 SB(ALA, 495.85, 7.9, [(0.0, 2.6, "I didn't like the referee's work *at all.*", None), (2.7, 7.8, "But I repeat: it's not because of the referee. *We lost because of ourselves.*", None)], l3=("José Mourinho", "After Real Madrid 1–2 Alavés · 28 November 2026")),
 SB(ALA, 760.45, 4.9, [(0.0, 4.8, "And obviously, *the coach is the one responsible.* There's no other story.", None)], punch=False),
 L("n40", F(.35, "nf_doc"), F(.65, "mou_v")),
 L("n41", F(.18, "@mou11_smile,mou_think", cut=12), F(.17, "old_rm"), F(.3, "nf_doc"), F(.35, "rt1_v"), music="finale"),
 L("n42", F(1, "rt1_v")),
 L("n43", PLT(1, "impact", big="He was<br>right.", label="José Mourinho · Real Madrid · 2010 → 2026", photo=ph("mou_portrait"), pos="50% 50%", size=250, sfx="hit", focus=(0.3, 0.35)), pad=1.6),
 CARD("end", 8.0, sfx=None, title="Mourinho Called<br>Real Madrid <i>Spoiled.</i><br>He Was Right.", next=WEB + "/next_espi.jpg",
      next_title="Nobody Understood Why Mourinho Signed <i>Espí.</i>",
      credits="Footage and photos: Real Madrid C.F. (realmadrid.com) · MOURINHO (Netflix) official trailer · press photography via Pinterest · articles: Gamereactor, ESPN — full credits in the description<br>Narration: AI voice · Music: AI-generated"),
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
        d = DUR[it["line"]] + 0.3 + it.get("pad", 0.0); Wt = sum(p["w"] for p in it["parts"])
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
                cuts = sorted(set([0] + pc + vc + [nf])); k = 0
                for j in range(len(cuts) - 1):
                    a, b = cuts[j], cuts[j + 1]
                    if a in pc: k += 1
                    br = any(round(r0 * FPS) <= a < round(r1 * FPS) for r0, r1 in sb.get("broll", ()))
                    sh = {"kind": "video", "src": R(sb["src"]), "ss": round(sb["ss"] + a / FPS, 2), "a": sb["ss"], "frames": b - a, "slow": 1.0,
                          "safe": sb.get("safe") or SAFE.get(sb["src"]), "grade": "color", "shot": "tight" if (k % 2 and not br) else "talk", "move": "in",
                          "zcap": min(sb.get("zcap", 9.0), 1.12 if sb["src"] in (NFT, NFS) else (1.22 if br else 9.0))}
                    f = faces.face_box(sh["src"], round(sh["ss"] + (b - a) / FPS / 2, 1), camera.safe_crop(sh)); sh["face0"] = sh["face1"] = f
                    shots.append(camera.plan(sh))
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
    json.dump({"fps": FPS, "total": total, "scenes": out, "vo": vo, "music": music, "name": "mourinho-called-real-madrid-spoiled-EN" + ("_alt-ending" if ALT else "")}, open(f"{B3}/timeline.json", "w"), indent=1, ensure_ascii=False)
    json.dump(GFX, open(f"{B3}/gfx.json", "w"), indent=1, ensure_ascii=False); faces.save()
    sh = [x for s in out for x in s["shots"]]; tot = sum(x["frames"] for x in sh)
    kinds = {}
    for x in sh: kinds[x["kind"]] = kinds.get(x["kind"], 0) + x["frames"] / FPS
    print(f"{len(out)} scenes · {total / 60:.2f} min · {len(sh)} shots · avg {tot / FPS / len(sh):.2f}s · " + " · ".join(f"{k} {v:.0f}s" for k, v in kinds.items()))
    rep = {k: v for k, v in USED.items() if v > 1}
    print("reused:", sorted(rep.items(), key=lambda x: -x[1])[:20])
    print("photos never used:", [x["name"] for p in POOLS.values() for x in p if x["kind"] == "pic" and x["key"] not in USED][:30])
if __name__ == "__main__": main()
