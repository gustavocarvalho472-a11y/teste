# Storyboard source for build_e.py (build_e.py = helpers from vini_bench/build_v.py + this file + main()).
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
H1a = SB(CBS, 221.35, 2.05, [(0.0, 2.0, "Let him cook. *Let him play.*", HEN)], cuts=[(0.0, "tight")], music=("none", 1.0),
         ovs=[O("date", 0.0, None, text="NOVEMBER 2025 · CBS SPORTS")])
H2 = SB(CBS, 109.5, 7.4, [(0.0, 3.6, "A guy like that, *you have to let him paint.*", HEN), (3.7, 7.35, "You don't go to the house of the painter and tell him what to do. *Let him paint.*", HEN)],
        cuts=[(0.0, P(1, "th_smile", amp=0.06)), (3.7, P(1, "est_kiss", amp=0.07))])
H3 = SB(CBS, 177.5, 16.8, [(0.0, 6.8, "I do think so, because coaches are scared of transition, counter-attack, playing against a low block.", HEN),
                          (6.9, 11.8, "If you lose the ball too early, you're going to get done.", HEN), (11.9, 16.75, "But the first quality of the kid is to dribble. *Why are you going to take that away?*", HEN)],
        cuts=[(0.0, P(1, "th_burg", grade="bw", amp=0.05)), (1.4, "talk"), (6.9, P(1, "est_pray", amp=0.06)), (10.1, "tight"), (13.1, P(1, "est_bw41", grade="bw", amp=0.06))],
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
         cuts=[(0.0, P(1, "dou", amp=0.06)), (3.4, "talk"), (7.7, P(1, "est_scream", amp=0.06))])
A0 = SB(ALO, 528.5, 11.8, [(0.0, 7.6, "There's a bit of noise that, if Chelsea hadn't turned it around against Palace, your job might be in question?", "Question"),
                          (8.9, 11.75, "Probably that's more *paper talk than real talk.*", XA)], cuts=[(0.0, "talk"), (8.8, "tight")], ovs=[XAL])
A1 = SB(ALO, 163.0, 20.3, [(0.0, 9.6, "He can produce these *special moments, these magical moments*, to break through a moment that was needed against the low block.", XA),
                          (9.7, 20.25, "He's very good in short spaces and *he needs to keep working*, but he's getting closer and closer and he's getting more minutes.", XA)],
        cuts=[(0.0, "talk"), (9.7, "tight"), (15.0, "talk")], ovs=[XAL])
H7 = SB(CBS, 142.0, 9.5, [(0.0, 5.0, "That's why I think Ryan Giggs was one of the best: he's coming at you the whole game.", HEN),
                         (5.1, 9.45, "Whether he's having a good game or not, *he's trying to take you on.*", HEN)],
        cuts=[(0.0, P(1, "gig_young", amp=0.06)), (5.9, "talk")])
H1b = SB(CBS, 221.35, 4.4, [(0.0, 2.0, "Let him cook. *Let him play.*", HEN), (2.05, 4.35, "We need to enjoy this type of players.", HEN)], cuts=[(0.0, "talk")],
         music=("finale", 0.5), fout=1.6)

# ------------------------------------------------------------------ STORYBOARD
SEQ = [
 # COLD OPEN — Henry's line at second 0
 H1a,
 L("i01", P(.5, "est_barca", O("date", 0.2, None, text="CHELSEA 3–0 BARCELONA · 25.11.2025"), amp=0.08), P(.5, "est_ucl", amp=0.07), music=("drone", 0.9)),
 L("i02", P(.45, "est_fists", O("date", 0.2, None, text="2 DECEMBER 2026 · 90+6'"), amp=0.08), P(.55, "xa_dug", amp=0.06)),
 L("i03", P(.5, "th_cap", grade="bw", amp=0.06), P(.5, "est_close", amp=0.07)),
 L("i04", PL(.6, "numbers", sfx="hit", states=[(0.0, {"step": 0}), (1.6, {"step": 1})], **NUM1),
          P(.4, "est_back57", O("word", 0.2, None, text="LET HIM PLAY", size=170), amp=0.06)),
 L("cta", P(.55, "est_smile", O("cta", 0.4, None, main="Subscribe", small="Beyond Success"), amp=0.06), V(.45, CBS, 170.5, style="talk", face=True)),
 # CHAPTER ONE — the question
 L("n01", P(.5, "sb_night", CH("ONE", "THE QUESTION"), amp=0.05), P(.5, "est_ucl2", amp=0.07), music=("beat", 0.75)),
 L("n02", TAC(.62, T1), PL(.38, "scorecard", sfx="hit", photo=ph("est_cele10"), pos="50% 25%", kicker="UEFA Champions League · 25 November 2025 · Stamford Bridge",
                         home="Chelsea", score="3–0", away="Barcelona", c1="#034694", c2="#A3133F", scorers="Koundé (o.g.) · Estêvão 55' · Delap &nbsp;—&nbsp; Araújo sent off 44'")),
 L("n03", P(.5, "th_finger", grade="bw", amp=0.05), V(.5, CBS, 233.0, style="talk")),
 H2,
 L("n04", V(.5, CBS, 152.6, style="talk"), P(.5, "est_head", amp=0.07)),
 H3,
 L("n05", P(.34, "th_slide", grade="bw", amp=0.05), V(.33, CBS, 163.0, style="talk"), P(.33, "est_close6", amp=0.06)),
 H4, C1,
 L("n06", P(.5, "th_14", grade="bw", amp=0.05), V(.5, CBS, 241.0, style="talk")),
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
 L("n22", P(.25, "est_sq", amp=0.06), V(.25, CBS, 157.0, style="talk"), PX(.25, "est_head", bg="est_ball", fx=0.6, dark=0.5), P(.25, "est_ball", amp=0.05)),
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

