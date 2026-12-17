"""Who Was Melchizedek? The priest with no father, no mother and no death.
English documentary script (KJV quotes). Same structure as the channel's Genesis 6 and Three Days studies:
cold-open puzzle -> promise ("the answer is in the Bible itself") -> the facts (Genesis 14) -> planted details
(bread and wine, the tithe, the oath of Psalm 110, Uzziah) -> subscribe CTA -> three answers -> comment CTA ->
Greek/Hebrew details -> answer from the text (Hebrews 7) -> payoffs (Levi tithed in Abraham, the Last Supper) ->
Christ (king and priest) -> challenge.

Each beat:
  t     on-screen caption / narration text (*word* = gold highlight)
  say   optional spoken override (pronunciation); default = t without asterisks
  v     visual keys (see assets.py); one shot per key, beat time split between them.
        Keys starting with "k_", "c_", "t_" are public-domain film takes (<= 3 s on screen).
  card  optional overlay: ("verse", text, ref) | ("punch", word) | ("title", l1, l2) |
        ("word", original, translit, gloss) | ("number", n, sub) | ("triad", a, b, c) |
        ("math", line, result) | ("chapter", roman, name) | ("ref", label) | ("subscribe",) |
        ("challenge", [refs]) | ("endscreen",)
  p     pause after the beat, seconds (default 0.35)
  fx    optional sound cue at beat start: hit | whoosh | rise | heart | bell | drop (music cut)
"""

TITLE = "Who Was Melchizedek?"

B = []


def b(t, v, card=None, p=0.35, say=None, fx=None, ch=None):
    B.append(dict(t=t, v=v if isinstance(v, list) else [v], card=card, p=p, say=say, fx=fx, ch=ch))


MZ = "Melchizedek"     # o Kokoro já pronuncia certo (teste com Whisper medium.en)

# ── COLD OPEN (gancho A) ──────────────────────────────────────────────────────────────────────────
b("Somewhere in Canaan, about four thousand years ago, a man walks into the Bible.", ["desert_v", "abram_journey"],
  ("ref", "GENESIS 14 · ABOUT 2000 BC"), p=0.4, fx="hit")
b("He has no father. No mother. No birthday. No *funeral*.", ["tissot_melchi", "candle_v"], p=0.5)
b("And Abraham, the man God chose to bless the whole world, receives his blessing and gives him a *tenth* of everything he brought back from war.",
  ["rubens_melchi", "bouts_melchi"])
b("Then he vanishes.", "desert_v2", p=0.6, fx="drop")
b("For a *thousand years*, nobody in the Bible says his name again.", "scroll_v",
  ("number", "1,000", "YEARS OF SILENCE"), p=0.4)
b("Until a king writes a song, where God *swears* that the Messiah will be a priest like him:", "david_harp", p=0.15)
b("“Thou art a priest for ever after the order of *Melchizedek*.”", "psalter_ms",
  ("verse", "The LORD hath sworn, and will not repent, Thou art a priest for ever after the order of Melchizedek.",
   "PSALM 110:4"), p=0.6, fx="bell",
  say=f"Thou art a priest for ever after the order of {MZ}.")
b("*Melchizedek.*", "tissot_melchi", ("punch", "MELCHIZEDEK"), p=0.6, fx="hit", say=f"{MZ}.")
b("Who was he? Some say he was Noah's son *Shem*, still alive after four hundred years.", ["t_ark", "noah_sons"])
b("Some say he was an *angel*.", "angel_dore", p=0.3)
b("And some say he was *Jesus Himself*, walking the earth two thousand years before Bethlehem.",
  ["k_jesus_face", "abraham_angels"])
b("Noah's son? An angel? God in person?", ["noah_sons", "angel_dore", "abraham_angels"],
  ("triad", "NOAH'S SON?", "AN ANGEL?", "JESUS HIMSELF?"), p=0.5, fx="whoosh")
b("Even the Bible admits this one is difficult. Hebrews says: “Of whom we have many things to say, and *hard to be uttered*.”",
  "p46",
  ("verse", "Of whom we have many things to say, and hard to be uttered, seeing ye are dull of hearing.", "HEBREWS 5:11"),
  p=0.4)
b("But the answer exists. And it's in the *Bible itself*.", "bible_v", p=0.4)
b("To get there, we'll have to follow a war of *four kings*,", "battle_kings", p=0.15)
b("watch a king get struck with *leprosy* inside the temple,", "uzziah_rembrandt", p=0.15)
b("and sit at a table with *bread and wine*.", ["k_supper", "bread_wine_v"], p=0.5)
b("Let's begin in the valley of the kings.", "title_bg", ("title", "WHO WAS MELCHIZEDEK?", "THE PRIEST WITH NO BEGINNING"),
  p=1.2, fx="rise")

# ── I · THE KING OF SALEM ─────────────────────────────────────────────────────────────────────────
b("Genesis 14 reads like a war report.", "battle_kings", ("chapter", "I", "THE KING OF SALEM"),
  ch="Genesis 14: the war of the kings")
b("Four kings from the east march in, crush five local kings, and plunder the city of *Sodom*.",
  ["battle_kings2", "desert_v"])
b("Among the prisoners is Abraham's nephew, *Lot*.", "lot_captive")
b("And Abraham does something we almost never picture him doing. He goes to *war*.", "abram_arms", p=0.4, fx="hit")
b("“He armed his trained servants, born in his own house, three hundred and eighteen.”", "abram_rescue",
  ("verse", "…he armed his trained servants, born in his own house, three hundred and eighteen…", "GENESIS 14:14"))
b("Three hundred and eighteen men against four armies. A night attack. And he *wins*.", "night_v",
  ("number", "318", "MEN AGAINST FOUR ARMIES"), p=0.4)
b("He brings back Lot, the women, the people, and all the goods.", "abram_return")
b("And on the way home, *two* kings come out to meet him.", "kings_meet", p=0.3)
b("The first is the king of *Sodom*.", "sodom_king")
b("The second, nobody has ever heard of.", "tissot_melchi", p=0.3)
b("“And Melchizedek king of Salem brought forth *bread and wine*: and he was the priest of the most high God.”",
  ["rubens_melchi", "rubens_melchi_d"],
  ("verse", "And Melchizedek king of Salem brought forth bread and wine: and he was the priest of the most high God.",
   "GENESIS 14:18"), p=0.6, fx="bell",
  say=f"And {MZ} king of Salem brought forth bread and wine: and he was the priest of the most high God.")
b("Bread and wine. Keep those two words. They'll come back at the *end*.", "bread_wine_v", p=0.5)
b("Then he blesses Abraham: “Blessed be Abram of the most high God, possessor of heaven and earth.”",
  "bouts_melchi",
  ("verse", "Blessed be Abram of the most high God, possessor of heaven and earth…", "GENESIS 14:19"))
b("And Abraham's answer isn't a word. It's a gesture: “he gave him *tithes* of all.”", "hoet_melchi",
  ("verse", "And he gave him tithes of all.", "GENESIS 14:20"), p=0.5)
b("Look closely, because these three verses hide three *firsts*.", "bible_v2", p=0.3)
b("It's the first time the word *priest* appears in the Bible. In Hebrew, kohen.", "torah_scroll",
  ("word", "כֹּהֵן", "kohen", "priest · first used in Genesis 14:18"),
  say="It's the first time the word priest appears in the Bible. In Hebrew, KO-hen.")
b("It's the first time anyone gives a *tithe*.", "coins_v")
b("And it's the first time we see the city that will become *Jerusalem*. A psalm says it plainly: “In Salem also is his tabernacle, and his dwelling place in Zion.”",
  ["jerusalem_roberts", "jerusalem_old"],
  ("verse", "In Salem also is his tabernacle, and his dwelling place in Zion.", "PSALM 76:2"))
b("So the first priest in the Bible isn't a Levite. He isn't an Israelite. Israel doesn't even *exist* yet.",
  "tissot_melchi", p=0.3)
b("He's the king of a Canaanite city. And Abraham pays *him*.", "rubens_melchi", ("punch", "AND ABRAHAM PAYS HIM"),
  p=0.6, fx="hit")
b("Then the king of Sodom speaks: “Give me the persons, and take the *goods* to thyself.”", "sodom_king",
  ("verse", "Give me the persons, and take the goods to thyself.", "GENESIS 14:21"))
b("One king offers bread and wine. The other offers *riches*.", ["bread_wine_v", "coins_v"],
  ("triad", "BREAD AND WINE", "RICHES"), p=0.4)
b("And Abraham refuses the riches: “I will not take from a thread even to a *shoelatchet*.”", "abram_refuse",
  ("verse", "…I will not take from a thread even to a shoelatchet…", "GENESIS 14:23"))
b("A blessing from one king. Not even a sandal strap from the other.", "desert_v", p=0.4)
b("And then Melchizedek is gone. No parents. No children. No death. Just *three verses*.", "desert_v2",
  ("number", "3", "VERSES"), p=0.6, fx="drop",
  say=f"And then {MZ} is gone. No parents. No children. No death. Just three verses.")
b("If you like studying the Bible with its history and its original languages, *subscribe* to the channel. It really helps a channel like this one grow.",
  ["bible_v", "candle_v"], ("subscribe",), p=0.6)

# ── II · A PRIEST FOR EVER ────────────────────────────────────────────────────────────────────────
b("A thousand years pass.", "scroll_v", ("chapter", "II", "A PRIEST FOR EVER"), ch="Psalm 110: a priest for ever",
  fx="whoosh")
b("Abraham's family becomes a nation. And God gives that nation a *priesthood*.", ["t_tabernacle", "tabernacle"])
b("Only one tribe can serve at the altar: *Levi*. And only one family can be high priest: the sons of *Aaron*.",
  ["t_aaron", "aaron_hp"], ("triad", "THE TRIBE OF LEVI", "THE SONS OF AARON"))
b("The kings come from a different tribe: *Judah*.", "david_king")
b("King and priest. Two offices. Two tribes. And a line *nobody* was allowed to cross.", "temple_model", p=0.5,
  fx="hit")
b("King Saul crossed it. Tired of waiting for the prophet Samuel, he offered the sacrifice himself. And Samuel told him: “thy kingdom shall *not continue*.”",
  ["saul_samuel", "altar_fire_v"],
  ("verse", "But now thy kingdom shall not continue…", "1 SAMUEL 13:14"))
b("Centuries later, King *Uzziah* tried too.", "uzziah_rembrandt", say="Centuries later, King Uzziah tried too.")
b("He was strong, rich, victorious. And the Bible says: “when he was strong, his heart was lifted up to his *destruction*.”",
  "uzziah_rembrandt_d",
  ("verse", "But when he was strong, his heart was lifted up to his destruction…", "2 CHRONICLES 26:16"))
b("He walked into the temple to burn incense on the golden altar.", ["incense_v", "altar_incense"])
b("Eighty priests went in after him, and said: “It appertaineth not unto thee, Uzziah, to burn incense unto the LORD.”",
  ["k_priests", "priests_engr"],
  ("verse", "It appertaineth not unto thee, Uzziah, to burn incense unto the LORD, but to the priests the sons of Aaron…",
   "2 CHRONICLES 26:18"),
  say="Eighty priests went in after him, and said: It appertaineth not unto thee, Uzziah, to burn incense unto the LORD.")
b("He was furious. And right there, with the censer still in his hand, “the leprosy even rose up in his *forehead*.”",
  "uzziah_rembrandt",
  ("verse", "…and while he was wroth with the priests, the leprosy even rose up in his forehead…", "2 CHRONICLES 26:19"),
  p=0.4, fx="hit")
b("“And Uzziah the king was a leper unto the day of his death.”", "uzziah_rembrandt_d",
  ("verse", "And Uzziah the king was a leper unto the day of his death…", "2 CHRONICLES 26:21"), p=0.5,
  say="And Uzziah the king was a leper unto the day of his death.")
b("In Israel, a king who reached for the priesthood lost his *crown*, or his skin.", "crown_v", p=0.5)
b("Now go back to the king who wrote Psalm 110. *David*. From the tribe of Judah.", "david_harp")
b("Listen to what he writes about the Messiah, his own descendant:", "psalter_ms", p=0.15)
b("“The LORD said unto my Lord, Sit thou at my right hand, until I make thine enemies thy *footstool*.”",
  ["throne_v", "christ_throne"],
  ("verse", "The LORD said unto my Lord, Sit thou at my right hand, until I make thine enemies thy footstool.",
   "PSALM 110:1"), p=0.4)
b("A *king*. On a throne, at God's right hand.", "christ_throne", p=0.3)
b("And three verses later: “The LORD hath sworn, and will not repent, Thou art a *priest* for ever after the order of Melchizedek.”",
  "psalter_ms",
  ("verse", "The LORD hath sworn, and will not repent, Thou art a priest for ever after the order of Melchizedek.",
   "PSALM 110:4"), p=0.5, fx="bell",
  say=f"And three verses later: The LORD hath sworn, and will not repent, Thou art a priest for ever after the order of {MZ}.")
b("A king who is also a priest. The very thing God struck Uzziah for. And here God doesn't just allow it. He *swears* it.",
  ["uzziah_rembrandt", "clouds_v"], p=0.5)
b("How could a son of Judah ever be a priest? Not through Aaron. Through an *older* order.",
  "tissot_melchi", ("triad", "NOT AARON", "MELCHIZEDEK"), p=0.4)
b("No passage of the Old Testament is quoted more often in the New. And Jesus Himself used it to silence His critics.",
  "k_jesus_teach")
b("He asked the Pharisees: “What think ye of Christ? whose son is he?” They said unto him, “The Son of *David*.”",
  ["k_pharisees", "pharisees_tissot"],
  ("verse", "What think ye of Christ? whose son is he? They say unto him, The Son of David.", "MATTHEW 22:42"))
b("So Jesus quoted Psalm 110. If David calls the Messiah “my Lord,” how can the Messiah be only his *son*?",
  "k_jesus_face")
b("“And no man was able to answer him a word.”", "k_pharisees2",
  ("verse", "And no man was able to answer him a word, neither durst any man from that day forth ask him any more questions.",
   "MATTHEW 22:46"), p=0.6, fx="hit")
b("Nobody could explain the king. And nobody even tried to explain the *priest*.", "candle_v", p=0.5)

# ── III · THREE ANSWERS ───────────────────────────────────────────────────────────────────────────
b("So who was Melchizedek? There are three answers you'll hear.", "codex_greek", ("chapter", "III", "THREE ANSWERS"),
  ch="Three answers you'll hear", say=f"So who was {MZ}? There are three answers you'll hear.")
b("The first, and the oldest: he was *Shem*, the son of Noah.", ["t_ark", "noah_sons"], ("punch", "1 · NOAH'S SON SHEM"),
  fx="hit")
b("It's in the Targums, the ancient Aramaic translations of the Bible, and in the Talmud.", ["targum_ms", "talmud_page"],
  say="It's in the Targums, the ancient Aramaic translations of the Bible, and in the Talmud.")
b("And the numbers in Genesis 11 make it possible.", "genealogy_scroll", p=0.2)
b("Shem lived six hundred years. Count the generations, and he was still alive when Abraham fought that war. More than *four hundred and fifty* years old.",
  "genealogy_scroll2", ("math", "SHEM · 600 YEARS · GENESIS 11", "STILL ALIVE IN GENESIS 14"))
b("The oldest man on earth, blessing the father of Israel. It's a beautiful theory.", "noah_sacrifice", p=0.4)
b("The second answer: Melchizedek was an *angel*.", "angel_dore", ("punch", "2 · AN ANGEL"), fx="hit",
  say=f"The second answer: {MZ} was an angel.")
b("In a cave by the Dead Sea, archaeologists found a scroll copied before Jesus was born.", ["qumran", "scroll_v"])
b("In it, Melchizedek is a heavenly judge, who comes at the end of days to proclaim *liberty* to the captives.",
  ["dss_scroll", "angel_dore2"], ("ref", "11QMELCHIZEDEK · DEAD SEA SCROLLS"),
  say=f"In it, {MZ} is a heavenly judge, who comes at the end of days to proclaim liberty to the captives.")
b("Centuries later, a sect went further and said he was a heavenly power *greater* than Christ.", "codex_greek2")
b("The third answer is the one you'll hear most online: Melchizedek was *Jesus Himself*.", "k_jesus_face",
  ("punch", "3 · JESUS HIMSELF"), fx="hit",
  say=f"The third answer is the one you'll hear most online: {MZ} was Jesus Himself.")
b("An appearance of Christ before Bethlehem. Like the visitor who ate with Abraham under the oaks. Or the man who wrestled Jacob until dawn.",
  ["abraham_angels", "jacob_wrestle"])
b("After all, who else is a king of righteousness, a king of peace, with no beginning and no end?",
  ["k_jesus_teach", "christ_throne"], p=0.4)
b("Before we test them: which one did you grow up hearing? Noah's son, an angel, or Jesus Himself? Tell me in the *comments*. I read them all.",
  ["noah_sons", "angel_dore", "abraham_angels"], ("triad", "NOAH'S SON", "AN ANGEL", "JESUS HIMSELF"), p=0.6)
b("Now let's put all three on trial. With the one chapter of the Bible written *entirely* about this man.", "p46",
  p=0.5, fx="whoosh")

# ── IV · WITHOUT FATHER, WITHOUT MOTHER ───────────────────────────────────────────────────────────
b("Hebrews, chapter 7.", "p46_2", ("chapter", "IV", "WITHOUT FATHER, WITHOUT MOTHER"), ch="Hebrews 7: the answer")
b("It begins by translating his name. In Hebrew, Melchizedek is *Malki-tsedeq*: king of righteousness.",
  "torah_scroll", ("word", "מַלְכִּי־צֶדֶק", "Malki-tsedeq", "king of righteousness"),
  say=f"It begins by translating his name. In Hebrew, {MZ} is Malki-tsedek: king of righteousness.")
b("And Salem comes from the same root as *shalom*. King of peace.", "jerusalem_roberts",
  ("word", "שָׁלֵם", "Shalem", "peace · whole · complete"),
  say="And Salem comes from the same root as shalom. King of peace.")
b("Then comes the sentence that started all the theories:", "p46", p=0.15)
b("“Without father, without mother, without descent, having neither beginning of days, nor end of life; but made like unto the Son of God; abideth a priest *continually*.”",
  ["tissot_melchi", "stars_v"],
  ("verse", "Without father, without mother, without descent, having neither beginning of days, nor end of life; but made like unto the Son of God; abideth a priest continually.",
   "HEBREWS 7:3"), p=0.6, fx="bell")
b("Read like that, it sounds like he *fell from the sky*.", "stars_v", p=0.3)
b("But look at the third phrase: “without descent.” In Greek, it's one word: *agenealogētos*. Without a genealogy.",
  "codex_greek", ("word", "ἀγενεαλόγητος", "agenealogētos", "without a recorded genealogy"),
  say="But look at the third phrase: without descent. In Greek, it's one word: a-genealo-gaytos. Without a genealogy.")
b("It's not about his *body*. It's about his *record*.", "scroll_v", p=0.4)
b("And think about where his story appears: in *Genesis*. The book of family trees.", "genealogy_scroll")
b("Genesis tells you who fathered whom, at what age, and how long each man lived. Again and again: “and he *died*.” “And he died.” “And he died.”",
  ["genesis5_ms", "genealogy_scroll2"])
b("Every important person gets a family tree. Every one. Except *him*.", "tissot_melchi", p=0.6, fx="hit")
b("No father named. No mother. No birth. No death. The silence is not an accident. It's the *message*.",
  "rubens_melchi_d", p=0.5)
b("Hebrews even says it a few verses later: “he whose descent is not *counted* from them.” He had a family. Just not one on record, and not from Levi.",
  "p46_2",
  ("verse", "But he whose descent is not counted from them received tithes of Abraham, and blessed him that had the promises.",
   "HEBREWS 7:6"))
b("And now the three answers start to fall.", "candle_v", p=0.3, fx="whoosh")
b("*Shem?* Shem has one of the best-known genealogies in the Bible. His father, his sons, how long he lived. Everything Melchizedek *doesn't* have.",
  ["noah_sons", "genealogy_scroll"],
  say=f"Shem? Shem has one of the best-known genealogies in the Bible. His father, his sons, how long he lived. Everything {MZ} doesn't have.")
b("*An angel?* Hebrews spends two chapters proving Jesus is greater than the angels. And it says a priest must be “made like unto his *brethren*”: human, like the people he represents.",
  ["angel_dore", "p46"],
  ("verse", "Wherefore in all things it behoved him to be made like unto his brethren, that he might be a merciful and faithful high priest…",
   "HEBREWS 2:17"))
b("*Jesus Himself?* Read the verse again: “made like unto the Son of God.”", "k_jesus_face", p=0.2)
b("*Made like.* In Greek: *aphōmoiōmenos*. Made to resemble. Copied after.", "codex_greek2",
  ("word", "ἀφωμοιωμένος", "aphōmoiōmenos", "made to resemble · a likeness"),
  say="Made like. In Greek: apho-moy-o-menos. Made to resemble. Copied after.")
b("You can't be made to resemble yourself. A portrait is not the *person*.", "rubens_melchi", p=0.3)
b("And verse 15 says it outright: “after the similitude of Melchisedec there ariseth *another* priest.”", "p46_2",
  ("verse", "…for that after the similitude of Melchisedec there ariseth another priest…", "HEBREWS 7:15"),
  say=f"And verse 15 says it outright: after the similitude of {MZ} there ariseth another priest.")
b("*Another.* Not the same one.", "candle_v2", ("punch", "ANOTHER PRIEST"), p=0.5, fx="hit")
b("So who was Melchizedek? A real man. A king and priest of ancient Jerusalem, who worshiped the true God, “the most high God, possessor of heaven and earth.”",
  ["jerusalem_old", "bouts_melchi"], say=f"So who was {MZ}? A real man. A king and priest of ancient Jerusalem, who worshiped the true God, the most high God, possessor of heaven and earth.")
b("Centuries later, Jerusalem still had a king named *Adoni-zedek*: “my lord is righteousness.” Same city. Same kind of name.",
  "jerusalem_roberts", ("ref", "JOSHUA 10:1"),
  say="Centuries later, Jerusalem still had a king named Adoni-zedek: my lord is righteousness. Same city. Same kind of name.")
b("But God wrote his story with blanks on purpose. Like a *sketch*, drawn before the painting.", "sketch_drawing",
  p=0.4)
b("And notice the direction. Melchizedek is made like the Son. Not the Son like Melchizedek. Jesus is the *original*. Melchizedek is the *copy*.",
  ["tissot_melchi", "k_jesus_face"], ("triad", "THE COPY", "THE ORIGINAL"), p=0.6, fx="heart",
  say=f"And notice the direction. {MZ} is made like the Son. Not the Son like {MZ}. Jesus is the original. {MZ} is the copy.")
b("Two thousand years before Bethlehem, God drew a portrait of His Son. And He hung it in *Jerusalem*.",
  "jerusalem_old", p=0.8)

# ── V · GREATER THAN ABRAHAM ──────────────────────────────────────────────────────────────────────
b("Then Hebrews makes an argument that sounds strange at first.", "p46", ("chapter", "V", "GREATER THAN ABRAHAM"),
  ch="Greater than Abraham", fx="whoosh")
b("“Now consider how great this man was, unto whom even the patriarch Abraham gave the tenth of the spoils.”",
  ["hoet_melchi", "rubens_melchi"],
  ("verse", "Now consider how great this man was, unto whom even the patriarch Abraham gave the tenth of the spoils.",
   "HEBREWS 7:4"))
b("Abraham. The father of Israel. The friend of God. And he's the one who *pays*.", "abram_journey", p=0.3)
b("“And without all contradiction the less is blessed of the *better*.”", "bouts_melchi",
  ("verse", "And without all contradiction the less is blessed of the better.", "HEBREWS 7:7"), p=0.4)
b("Then comes the twist: “Levi also, who receiveth tithes, payed tithes in Abraham. For he was yet in the loins of his father, when Melchisedec met him.”",
  ["t_aaron", "aaron_hp"],
  ("verse", "And as I may so say, Levi also, who receiveth tithes, payed tithes in Abraham. For he was yet in the loins of his father, when Melchisedec met him.",
   "HEBREWS 7:9-10"), fx="hit",
  say=f"Then comes the twist: Levi also, who receiveth tithes, payed tithes in Abraham. For he was yet in the loins of his father, when {MZ} met him.")
b("Levi wasn't born yet. Not even his grandfather was born. But in Abraham, the whole priesthood of Israel bowed to Melchizedek *before it existed*.",
  ["t_tabernacle", "tabernacle"], p=0.6,
  say=f"Levi wasn't born yet. Not even his grandfather was born. But in Abraham, the whole priesthood of Israel bowed to {MZ} before it existed.")
b("And there's one more difference. The Levitical priests *died*.", "cemetery_v", p=0.3)
b("Aaron died on Mount Hor, and his son put on his robes. Then the next son. Then the next. For more than a thousand years, priest after priest. Funeral after funeral.",
  ["aaron_death", "candle_v"])
b("Hebrews says: “they were not suffered to continue by reason of *death*.”", "cemetery_v2",
  ("verse", "And they truly were many priests, because they were not suffered to continue by reason of death.",
   "HEBREWS 7:23"), p=0.4)
b("But of Melchizedek, Genesis never records a death. Hebrews says: “of whom it is witnessed that he *liveth*.”",
  "tissot_melchi",
  ("verse", "And here men that die receive tithes; but there he receiveth them, of whom it is witnessed that he liveth.",
   "HEBREWS 7:8"),
  say=f"But of {MZ}, Genesis never records a death. Hebrews says: of whom it is witnessed that he liveth.")
b("That's what the portrait was pointing to. A priest who never has to be *replaced*.", "sky_rays_v", p=0.5)
b("And there's the *oath*. The sons of Aaron became priests by birth, without any oath. But for this priest, God swore: “The Lord sware and will not repent, Thou art a priest for ever.”",
  ["psalter_ms", "clouds_v"],
  ("verse", "For those priests were made without an oath; but this with an oath by him that said unto him, The Lord sware and will not repent, Thou art a priest for ever…",
   "HEBREWS 7:21"))
b("God doesn't swear about *temporary* things.", "candle_v2", p=0.8, fx="bell")

# ── VI · BREAD AND WINE ───────────────────────────────────────────────────────────────────────────
b("Which brings us back to the man from Judah.", "k_jesus_face", ("chapter", "VI", "BREAD AND WINE"),
  ch="Bread and wine")
b("Hebrews says it plainly: “our Lord sprang out of Juda; of which tribe Moses spake nothing concerning priesthood.”",
  ["k_jesus_teach", "p46_2"],
  ("verse", "For it is evident that our Lord sprang out of Juda; of which tribe Moses spake nothing concerning priesthood.",
   "HEBREWS 7:14"))
b("Under the law, Jesus could never be a priest. Wrong tribe. Just like *Uzziah*.", "uzziah_rembrandt_d", p=0.3,
  say="Under the law, Jesus could never be a priest. Wrong tribe. Just like Uzziah.")
b("That's why He needed an order older than the law. Older than Levi. Older than Aaron. The order of *Melchizedek*.",
  "tissot_melchi", p=0.4,
  say=f"That's why He needed an order older than the law. Older than Levi. Older than Aaron. The order of {MZ}.")
b("Five centuries before Christ, the prophet Zechariah saw it: “he shall sit and rule upon his throne; and he shall be a *priest* upon his throne.”",
  ["zechariah", "christ_throne"],
  ("verse", "…and shall sit and rule upon his throne; and he shall be a priest upon his throne…", "ZECHARIAH 6:13"))
b("A throne and an altar. In the *same* man.", "christ_throne", p=0.5)
b("Now go to Jerusalem. The same city. About two thousand years after Abraham.", ["jerusalem_old", "k_jerusalem"],
  fx="whoosh")
b("It's the night before the cross. Jesus is at a table with twelve men.", ["k_supper", "k_supper2"])
b("“And he took bread, and gave thanks, and brake it, and gave unto them, saying, This is my *body* which is given for you.”",
  ["k_bread", "bread_wine_v"],
  ("verse", "And he took bread, and gave thanks, and brake it, and gave unto them, saying, This is my body which is given for you…",
   "LUKE 22:19"))
b("“Likewise also the cup after supper, saying, This cup is the new testament in my *blood*.”",
  ["k_cup", "wine_v"],
  ("verse", "Likewise also the cup after supper, saying, This cup is the new testament in my blood, which is shed for you.",
   "LUKE 22:20"), p=0.5, fx="bell")
b("*Bread and wine.* In the city of *Salem*.", "bread_wine_v", ("punch", "BREAD AND WINE"), p=0.8, fx="heart")
b("In 1464, a painter in Leuven named Dieric Bouts was asked to paint the Last Supper. On the panel beside it, he painted *Melchizedek*, bringing bread and wine to Abraham.",
  ["bouts_altar", "bouts_melchi"],
  say=f"In 1464, a painter in Leuven named Deer-ick Bowts was asked to paint the Last Supper. On the panel beside it, he painted {MZ}, bringing bread and wine to Abraham.")
b("Christians had seen it for centuries. The portrait and the *original*, side by side.", "bouts_altar", p=0.4)
b("The next day, the king of righteousness was crowned. With *thorns*.", "k_cross_face", p=0.4, fx="hit")
b("Above His head, Pilate put a title: “JESUS OF NAZARETH THE *KING* OF THE JEWS.”", ["k_cross_sky", "inri"],
  ("verse", "And Pilate wrote a title, and put it on the cross. And the writing was JESUS OF NAZARETH THE KING OF THE JEWS.",
   "JOHN 19:19"))
b("A king on a cross. And at the same time, a priest offering a sacrifice. Not a lamb. *Himself*.",
  ["velazquez_cross", "k_death"])
b("Hebrews says: “this he did *once*, when he offered up himself.”", "gerome_shadows",
  ("verse", "Who needeth not daily, as those high priests, to offer up sacrifice… for this he did once, when he offered up himself.",
   "HEBREWS 7:27"), p=0.4)
b("And the moment He died, “the veil of the temple was rent in twain from the top to the *bottom*.”",
  ["k_quake", "k_veil"],
  ("verse", "And, behold, the veil of the temple was rent in twain from the top to the bottom…", "MATTHEW 27:51"),
  p=0.3, fx="drop")
b("The curtain only the high priest could pass, once a year. Torn open by the *King*.", "k_veil", p=0.5)
b("Three days later, He rose. Forty days later, He went where Psalm 110 said He would: to the *right hand* of God.",
  ["k_risen", "ascension"])
b("And that's where Paul places Him: “Christ… who is even at the right hand of God, who also maketh *intercession* for us.”",
  ["christ_throne", "sky_rays_v"],
  ("verse", "It is Christ that died, yea rather, that is risen again, who is even at the right hand of God, who also maketh intercession for us.",
   "ROMANS 8:34"), p=0.5, fx="bell")
b("Seated like a king. Interceding like a priest. Both halves of Psalm 110, *fulfilled*.", "christ_throne",
  ("triad", "SIT AT MY RIGHT HAND", "A PRIEST FOR EVER"), p=0.8)

# ── CLOSE ─────────────────────────────────────────────────────────────────────────────────────────
b("So, who was Melchizedek?", "tissot_melchi", ("chapter", "VII", "HE EVER LIVETH"), ch="He ever liveth", p=0.4,
  say=f"So, who was {MZ}?")
b("Not Noah's son. Not an angel. Not Jesus in disguise.", ["noah_sons", "angel_dore", "abraham_angels"], p=0.3)
b("A real king of Jerusalem, whose story God wrote with blanks, so that one day, *Someone* would fill them.",
  "rubens_melchi_d", p=0.6)
b("And here's why that matters to you today.", "candle_v", p=0.3)
b("Every priest in Israel eventually died. And the people who pray for you today will one day be gone too.",
  ["cemetery_v", "candle_v2"], p=0.4)
b("But Hebrews says this about Jesus: “he is able also to save them to the uttermost that come unto God by him, seeing he ever liveth to make *intercession* for them.”",
  ["christ_throne", "sky_rays_v"],
  ("verse", "Wherefore he is able also to save them to the uttermost that come unto God by him, seeing he ever liveth to make intercession for them.",
   "HEBREWS 7:25"), p=0.6, fx="bell")
b("He ever liveth. On the days you can't pray, there is a Priest praying for you. By *name*.", ["k_risen", "dawn_v"],
  p=0.8, fx="heart")
b("Uzziah was struck for trying to be a king and a priest. But Peter tells everyone who belongs to Jesus: “ye are a chosen generation, a *royal priesthood*.”",
  ["uzziah_rembrandt", "pentecost"],
  ("verse", "But ye are a chosen generation, a royal priesthood, an holy nation, a peculiar people…", "1 PETER 2:9"),
  say="Uzziah was struck for trying to be a king and a priest. But Peter tells everyone who belongs to Jesus: ye are a chosen generation, a royal priesthood.")
b("What God refused to a king of Israel, He gives to you, in His *Son*.", "sky_rays_v", p=0.6)
b("Here's the invitation. This week, read three chapters: Genesis 14, Psalm 110, and Hebrews 7. In that order.",
  ["bible_v", "candle_v"], ("challenge", ["Genesis 14", "Psalm 110", "Hebrews 7"]))
b("First the portrait. Then the promise. Then the *original*.", ["rubens_melchi", "psalter_ms", "k_jesus_face"],
  ("triad", "THE PORTRAIT", "THE PROMISE", "THE ORIGINAL"), p=0.5)
b("And when you pray this week, don't come like someone who doesn't belong. Come “boldly unto the throne of grace.” A throne, because He is King. *Grace*, because He is Priest.",
  ["christ_throne", "candle_v2"],
  ("verse", "Let us therefore come boldly unto the throne of grace, that we may obtain mercy, and find grace to help in time of need.",
   "HEBREWS 4:16"), p=0.6)
b("If you're taking that challenge, comment the word “*FOREVER*.”", "candle_v", ("punch", "COMMENT “FOREVER”"),
  p=0.4)
b("And if you want to know where Jesus was in the three days after the cross, that study is right here. *Subscribe*, and keep your Bible open.",
  "endscreen_bg", ("endscreen",), p=12.0, fx="bell")


# ── takes de filme: no máximo 2,8 s cada (render.FILM_MAX); onde o beat é longo, uma pintura completa o tempo ──
VIS = {}
for _i, _v in VIS.items():
    B[_i]["v"] = _v
