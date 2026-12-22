"""What Did Solomon Lose?: the wisest man alive ends his life building a shrine to Molech.
English documentary script (KJV quotes). Same structure as the channel's earlier studies.

THESIS   Solomon never lost his wisdom (1 Kings 11:41). He lost his hearing. His first prayer asks for a
         lev shomea, a "hearing heart" (1 Kings 3:9). The same Hebrew verb, shama, marks every turn of the story:
         God "heard" his prayer (9:3), his son "hearkened not" (12:15), and it is on the last page of
         Ecclesiastes (12:13, nishma). Jesus is the King who hears to the end, on the same ridge.
EMOTION  Knowing the Bible, knowing what is right, and noticing that God's voice became background noise.
CURIOSITY The king had to write out his own copy of the Law (Deuteronomy 17:18); after God's second appearance the
         Bible records no answer, and the story moves on to a deal with Hiram (1 Kings 9:10-11); "Mount of Corruption" is a pun on
         "Mount of Anointing" (JPS note on 2 Kings 23:13; Mishnah Middot 2:4); Jedidiah appears once.

Each beat:
  t     on-screen caption / narration text (*word* = gold highlight)
  say   optional spoken override (pronunciation); default = t without asterisks
  v     visual keys (mapped in assets.py during production); beat time is split between them.
        "f_" = silent film, public domain in the US, <= 3 s on screen. "ai_" = image made with AI by the channel.
  card  optional overlay: ("verse", text, ref) | ("punch", word) | ("title", l1, l2) |
        ("word", original, translit, gloss) | ("number", n, sub) | ("triad", a, b, c) |
        ("pair", ref1, text1, ref2, text2) | ("hill", stage) | ("wave",) = the sound line, big |
        ("chapter", roman, name) | ("ref", label) | ("subscribe",) | ("challenge", [refs]) | ("endscreen",)
  p     pause after the beat, seconds (default 0.35)
  fx    optional sound cue at beat start: hit | whoosh | rise | heart | bell | drop (music cut) | muffle | clear
  h     "hearing line", 0 to 1: how alive the gold sound wave is (None = keep the last value)
"""

TITLE = "What Did Solomon Lose?"

B = []


def b(t, v, card=None, p=0.35, say=None, fx=None, ch=None, h=None):
    B.append(dict(t=t, v=v if isinstance(v, list) else [v], card=card, p=p, say=say, fx=fx, ch=ch, h=h))


# ── COLD OPEN (hook A) ────────────────────────────────────────────────────────────────────────────
b("At the end of his life, the wisest man on earth built a shrine to *Molech*.", ["ai_old_face", "f_moloch_face"],
  ("ref", "1 KINGS 11:7"), p=0.4, fx="hit",
  say="At the end of his life, the wisest man on earth built a shrine to Moe-leck.")
b("Molech. A god whose followers passed their own children through the *fire*.", ["f_altar_fire", "f_moloch_fire", "f_moloch_crowd"], p=0.4,
  say="Moe-leck. A god whose followers passed their own children through the fire.")
b("And he built it on the hill facing Jerusalem. From up there, you could see the temple he had built for *God*.", ["ai_hill_dusk", "ai_altar", "ai_temple_dusk"], p=0.4)
b("This is the same man who once saved a *baby* from the sword.", ["judg_dore", "judg_mother"], p=0.4)
b("So what happened to Solomon? Did he get old? Did he lose his mind? Did he lose his *wisdom*?", ["ai_old_king", "dore_solomon", "ai_old_king_mid"])
b("No. And that's the frightening part. When the Bible closes his story, it's still talking about his *wisdom*.", "ai_old_eyes",
  ("verse", "And the rest of the acts of Solomon, and all that he did, and his wisdom…", "1 KINGS 11:41"), p=0.5, fx="drop")
b("He never lost it. So what did he *lose*?", "dark_v", ("punch", "SO WHAT DID HE LOSE?"), p=0.7, fx="hit")
b("The answer is one Hebrew word. It's hidden in the first prayer the Bible records from *him*.", ["torah_macro", "ai_young_face"])
b("We'll follow that word through his whole life: into the temple, into a palace with a thousand *women*,", ["temple_ded", "f_couch", "idol_leyden"], p=0.15)
b("and up that hill. Because a thousand years later, another Son of David climbed the same ridge, at night, to *pray*.",
  ["olives_old", "geth_far", "ai_hill_night"], p=0.5)
b("And if you know the Bible, if you know what's right, and lately you feel almost *nothing*… stay until the end.",
  ["window_v", "church_v"], p=0.4)
b("Because Solomon didn't fall in a day. And it didn't start with the *women*.", "title_bg",
  ("title", "WHAT DID SOLOMON LOSE?", "1 KINGS 3 TO 11"), p=1.2, fx="rise", h=1.0)

# ── I · ASK ANYTHING ──────────────────────────────────────────────────────────────────────────────
b("Go back about forty years. David is dead. And his son is sitting on a throne that feels too *big* for him.", ["david_head", "throne_print", "f_tiny"],
  ("chapter", "I", "ASK ANYTHING"), ch="Ask anything", h=1.0)
b("He goes up to a place called *Gibeon*. And that night, in a dream, God says the most dangerous sentence a young king could hear:",
  ["gibeon", "night_sky", "ai_young_face"], say="He goes up to a place called Gibby-un. And that night, in a dream, God says the most dangerous sentence a young king could hear:")
b("“Ask what I shall give *thee*.”", "sky_rays_v", ("verse", "Ask what I shall give thee.", "1 KINGS 3:5"), p=0.6, fx="rise")
b("Anything. Money. A long life. The death of his *enemies*.", ["gold_v", "f_soldiers"], p=0.4)
b("And Solomon says: “I am but a little *child*: I know not how to go out or come in.”", "ai_young_eyes",
  ("verse", "…I am but a little child: I know not how to go out or come in.", "1 KINGS 3:7"), p=0.4)
b("Then he asks. In the King James, it's “an *understanding* heart.”", "bible_v",
  ("verse", "Give therefore thy servant an understanding heart to judge thy people…", "1 KINGS 3:9"))
b("But open it in Hebrew. He asks for a *lev shomea*.", "torah_macro", ("word", "לֵב שֹׁמֵעַ", "lev shomea", "A HEARING HEART"), p=0.5,
  say="But open it in Hebrew. He asks for a layv show-may-ah.", fx="bell")
b("A *hearing* heart. A heart that listens.", "ai_young_ear", ("wave",), p=1.0, h=1.0)
b("It comes from the first word of the prayer Jewish children still learn today. *Shema*. “Hear, O Israel.”", ["scribe", "torah_scroll"],
  ("ref", "DEUTERONOMY 6:4"), say="It comes from the first word of the prayer Jewish children still learn today. Shuh-mah. Hear, O Israel.")
b("So the wisest man in the world didn't start by asking to *know*. He started by asking to *hear*.", ["ai_young_face", "sol_glass"], p=0.7)
b("God loved it. He gave him the wisdom. And then He threw in the riches, and the *honour*.", ["gold_v", "sheba_panel"])
b("Now watch that heart at work. Two women. Two newborns. And one of them is *dead*.", ["judg_poussin", "judg_rembr"], fx="heart")
b("They live in the same house. There are no witnesses. And they're both shouting the same thing: the living one is *mine*.", ["judg_rubens", "judg_women", "judg_mother"])
b("They're prostitutes. The kind of people a king doesn't have *time* for.", "judg_kneel", p=0.4)
b("But before he ever calls for the sword, Solomon does something we read right past. He *repeats* what they said. Almost word for word.",
  ["judg_king", "sol_glass"],
  ("verse", "The one saith, This is my son that liveth, and thy son is the dead: and the other saith, Nay; but thy son is the dead, and my son is the living.", "1 KINGS 3:23"),
  p=0.4)
b("He had *listened*. And because he listened, he knew exactly what would make a mother speak.", ["ai_young_ear", "judg_rubens2"])
b("“O my lord, give her the living child, and in no wise *slay* it.”", "judg_dore",
  ("verse", "O my lord, give her the living child, and in no wise slay it.", "1 KINGS 3:26"), p=0.5, fx="hit")
b("That's a hearing heart. A king leans forward, and a baby goes home *alive*.", ["judg_lean", "babykiss_v"], p=0.6)
b("Hold on to that *baby*. We'll need him later.", "judg_baby", p=0.5)

# ── II · THE BOOK HE HAD TO COPY ──────────────────────────────────────────────────────────────────
b("But how do you keep a heart like that? God had already told the kings of Israel *how*.", ["desert_v", "heb_bible"],
  ("chapter", "II", "THE BOOK HE HAD TO COPY"), ch="The book every king had to copy", h=0.85)
b("And it's one of the strangest commands in the Law of Moses. When a man becomes king, he has to sit down… and *write*.",
  ["throne_print", "ai_king_writing"])
b("“He shall write him a copy of this law in a *book*.”", "ai_pen",
  ("verse", "…he shall write him a copy of this law in a book…", "DEUTERONOMY 17:18"), p=0.4)
b("His own copy. And then? “And he shall read therein all the days of his *life*.”", ["scribe2", "heb_bible"],
  ("verse", "And it shall be with him, and he shall read therein all the days of his life…", "DEUTERONOMY 17:19"), p=0.5)
b("Think about it. Nobody interrupts a king. So God gave him a book that *would*.", ["f_court", "ai_king_writing"], p=0.6)
b("And right above that command, there are three things a king must not pile up. Horses. Wives. And *gold*.", ["f_chariots", "f_couch", "gold2_v"],
  ("triad", "HORSES", "WIVES", "GOLD"), p=0.4, fx="hit")
b("Now read Solomon's *résumé*.", "sol_initial", p=0.3, say="Now read Solomon's rezz-oo-may.")
b("Twelve thousand horsemen, and horses brought out of *Egypt*.", ["f_chariot1", "chariot_egypt"], ("ref", "1 KINGS 10:26-28"))
b("Gold: six hundred and sixty-six talents, in a single *year*.", ["gold_v", "ingot_v"], ("number", "666", "TALENTS OF GOLD · 1 KINGS 10:14"))
b("And wives. We'll *get* to the wives.", "idol_worship", p=0.5)
b("The Bible never tells us whether Solomon wrote his copy. It never tells us he *read* it.", ["ai_blank_scroll", "ai_blank_pen"], p=0.5)
b("And notice something. None of this looked like *sin*. It looked like blessing. God Himself had promised him the riches.", ["sheba_camel", "sheba_print9", "throne_print2"])
b("That's what scares me about this story. Most people don't stop hearing God in the middle of a disaster. They stop when everything is going *well*.",
  ["table_v", "city_night_v", "window2_v"], p=0.7)
b("If you like studying the Bible with its history and its original languages, *subscribe* to the channel. It really helps this work go on.",
  ["page_v", "bible_v"], ("subscribe",))

# ── III · EIGHT TIMES ─────────────────────────────────────────────────────────────────────────────
b("Seven years of work. And the temple is *finished*.", "temple_build", ("chapter", "III", "EIGHT TIMES"), ch="Eight times: hear", h=0.9)
b("In front of the whole nation, the king goes down on his knees, spreads his hands toward heaven, and *prays*.", ["temple_court", "temple_ded"], ("ref", "1 KINGS 8:22, 54"))
b("And in that prayer there's one thing he can't stop *asking*.", "temple_inner")
b("“Hear thou in heaven.” “Hear thou in heaven.” “Hear thou in *heaven*.”", ["sky_rays_v", "night_sky"],
  ("number", "8×", "“HEAR THOU IN HEAVEN” · 1 KINGS 8:30-49"), p=0.4, fx="rise")
b("Eight times. And it's the same word from the dream. Shema. Shema. *Shema*.", ["torah_macro", "ai_young_ear"], p=0.5,
  say="Eight times. And it's the same word from the dream. Shuh-mah. Shuh-mah. Shuh-mah.")
b("And God appears to him a second time. And the first thing He says is *this*:", ["night_sky", "temple_ark"], p=0.3)
b("“I have *heard* thy prayer.”", "rays2_v", ("verse", "I have heard thy prayer and thy supplication, that thou hast made before me…", "1 KINGS 9:3"), p=0.8, fx="bell")
b("God *heard* him.", "temple_ark", p=0.5)
b("And then, clearly, God warns him. If you turn away, and serve other gods, this house, the one you just built, “will I cast out of my *sight*.”",
  ["temple_aerial", "temple_burn", "flame_v"],
  ("verse", "…and this house, which I have hallowed for my name, will I cast out of my sight…", "1 KINGS 9:7"), p=0.5)
b("Now, at Gibeon, when God spoke, Solomon *answered*. He asked. He prayed. They talked.", ["ai_young_eyes", "ai_young_face"],
  say="Now, at Gibby-un, when God spoke, Solomon answered. He asked. He prayed. They talked.")
b("And this time? The Bible doesn't record a single *word*.", "ai_hall", p=0.9, fx="drop", h=0.45)
b("God finishes speaking. And the very next thing we read about is a business *deal*.", ["cedars_dore", "cedars_photo"], ("ref", "1 KINGS 9:10-11"), p=0.6)

# ── IV · A THOUSAND VOICES ────────────────────────────────────────────────────────────────────────
b("And then come the *wives*.", "idol_worship", ("chapter", "IV", "A THOUSAND VOICES"), ch="A thousand voices", h=0.4)
b("“And he had seven hundred wives, princesses, and three hundred *concubines*.”", ["f_couch", "idolatry_2"],
  ("verse", "And he had seven hundred wives, princesses, and three hundred concubines: and his wives turned away his heart.", "1 KINGS 11:3"), p=0.4)
b("A thousand women. Many of those weddings were probably treaties. A princess for every *border*. It was brilliant politics.", ["map_tribes", "sheba_panel2", "sheba_camel"])
b("But the writer of Kings hides something here. You only see it if you put two verses side by *side*.", ["heb_bible", "torah_scroll"])
b("Chapter three: “And Solomon loved the *LORD*.” Chapter eleven: “But king Solomon loved many strange *women*.”", "aleppo",
  ("pair", "1 KINGS 3:3", "And Solomon loved the LORD…", "1 KINGS 11:1", "But king Solomon loved many strange women…"), p=0.6, fx="hit")
b("Same man. Same Hebrew verb. His love didn't run out. It *moved*.", ["sol_glass", "sol_initial"], p=0.7)
b("And “strange” just means foreign. But being foreign was never the *problem*. Ruth was foreign. She was his great-great-*grandmother*.",
  ["ruth_field", "ruth_face"], p=0.4)
b("The problem was whose *voice* he followed.", "idolatry_1", p=0.5)
b("And look at when it happens. “When Solomon was *old*.”", "ai_old_king",
  ("verse", "For it came to pass, when Solomon was old, that his wives turned away his heart after other gods…", "1 KINGS 11:4"), p=0.4)
b("Not at twenty. Not in one terrible night. One small *yes* at a time.", ["candle_v", "ai_lamp"])
b("A little incense, to keep the peace. A little altar, just for *her*.", ["f_incense", "idol_leyden"])
b("And he was brilliant. He could explain every *step*. That's the danger of being smart: you can always find a good *reason*.",
  ["dore_solomon", "ai_old_king_mid", "ai_old_eyes"], p=0.7)

# ── V · THE HILL ──────────────────────────────────────────────────────────────────────────────────
b("And then he built on the *hill*.", "ai_hill_dusk", ("chapter", "V", "THE HILL"), ch="The hill in front of the temple", h=0.25)
b("“Then did Solomon build an high place for Chemosh… in the hill that is before Jerusalem, and for *Molech*.”", ["ai_hill_dusk", "ai_altar"],
  ("verse", "Then did Solomon build an high place for Chemosh… in the hill that is before Jerusalem, and for Molech…", "1 KINGS 11:7"), p=0.4,
  say="Then did Solomon build an high place for Kee-mosh, in the hill that is before Jerusalem, and for Moe-leck.")
b("Picture it. Here's the temple. Here's a narrow valley, the *Kidron*. And here, on the other side, is the hill. Stand on one, and you're looking straight at the *other*.",
  "kidron_photo", ("hill", 1), p=0.5,
  say="Picture it. Here's the temple. Here's a narrow valley, the Kid-ron. And here, on the other side, is the hill. Stand on one, and you're looking straight at the other.")
b("God had said it in plain words: do not let your children “pass through the fire to *Molech*.”", ["f_moloch_fire", "f_moloch_crowd"],
  ("ref", "LEVITICUS 18:21"), say="God had said it in plain words: do not let your children pass through the fire to Moe-leck.")
b("The Bible doesn't say Solomon ever burned a child there. But that's the god he gave a hill *to*.", ["sol_initial", "idolatry_1", "ai_altar"], p=0.6)
b("Now remember the *baby*.", "judg_baby", p=0.9, fx="drop")
b("When this man listened, he heard a prostitute's voice, and a child *lived*. When he stopped listening, he built a shrine to a god who wanted *children*.",
  ["judg_dore", "judg_lean", "f_altar_fire", "ai_altar"], p=0.8, fx="hit")
b("And those altars outlived him. They stood there for about three hundred *years*, until a king named Josiah tore them down.", ["josiah", "josiah2"],
  ("ref", "2 KINGS 23:13"))
b("There's even a wound in the *name*. Jewish tradition calls it the mountain of *mishchah*, the anointing oil.", ["olive_tree", "olive_tree2"],
  ("word", "מִשְׁחָה", "mishchah", "ANOINTING OIL"), say="There's even a wound in the name. Jewish tradition calls it the mountain of mish-hah, the anointing oil.")
b("The Bible twists the sound. *Mashchit*. The Mount of *Corruption*.", "josiah3", ("word", "מַשְׁחִית", "mashchit", "CORRUPTION"), p=0.6,
  say="The Bible twists the sound. Mash-heet. The Mount of Corruption.", fx="hit")
b("Remember that hill. We're coming *back* to it.", "olives_old", p=0.5)

# ── VI · WARNED TWICE ─────────────────────────────────────────────────────────────────────────────
b("So God is angry. But read *why*.", "storm_v", ("chapter", "VI", "WARNED TWICE"), ch="Warned twice", h=0.15)
b("“…because his heart was turned from the LORD God of Israel, which had appeared unto him *twice*.”", "ai_old_face",
  ("verse", "…because his heart was turned from the LORD God of Israel, which had appeared unto him twice…", "1 KINGS 11:9"), p=0.6)
b("*Twice*. The Bible keeps count. Nobody can say he wasn't told.", "ai_old_ear", p=0.5)
b("When his father David sinned, a prophet stood in front of him and said, “Thou art the *man*.” And David broke: “I have sinned against the *LORD*.”",
  ["nathan_david", "david_prayer", "david_mourn"], ("ref", "2 SAMUEL 12:7, 13"), p=0.5)
b("Now God tells David's son that the kingdom will be torn out of his family's *hands*. And Solomon says…", ["f_tiny", "ai_old_king"], ("wave", 0.55), p=3.0, fx="drop", h=0.0)
b("*Nothing*. No prayer. No tears. If he said a word, the Bible doesn't record it.", "ai_hall", p=0.6)
b("Then a prophet takes a new cloak, rips it into twelve pieces, and hands ten of them to a young man named *Jeroboam*. Ten tribes. They're yours.",
  ["prophet_dore", "fabric_v", "map_tribes2"], say="Then a prophet takes a new cloak, rips it into twelve pieces, and hands ten of them to a young man named Jerra-bo-um. Ten tribes. They're yours.")
b("And now, finally, Solomon *does* something.", "ai_old_eyes", p=0.4)
b("“Solomon sought therefore to *kill* Jeroboam.”", ["f_guards", "ai_old_king_mid"], ("verse", "Solomon sought therefore to kill Jeroboam.", "1 KINGS 11:40"), p=0.6, fx="hit",
  say="Solomon sought therefore to kill Jerra-bo-um.")
b("That's the last thing First Kings tells us he ever *did*.", ["f_exit", "ai_hall"], p=0.5)
b("The young man who asked God for a heart that hears… ends up hunting the man God *chose*.", ["ai_young_face", "ai_old_face2"], p=0.8)

# ── VII · THE SON ─────────────────────────────────────────────────────────────────────────────────
b("Forty years on the throne, and Solomon dies. His son *Rehoboam* inherits everything. The crown. The gold. And something *else*.",
  ["candle_v", "throne_print", "gold2_v"], ("chapter", "VII", "WHAT HIS SON INHERITED"), ch="What his son inherited",
  say="Forty years on the throne, and Solomon dies. His son Ree-huh-bo-um inherits everything. The crown. The gold. And something else.")
b("The people come to him with one request. Your father put a heavy yoke on us. Make it *lighter*.", ["f_slaves", "temple_build2", "f_slaves2"], ("ref", "1 KINGS 12:4"))
b("The old men tell him: speak kindly to them, and they'll serve you for*ever*. His friends tell him: show them who's in *charge*.", ["judg_elders", "f_feast", "f_court"])
b("And then the Bible writes one sentence, and a kingdom *breaks*.", "fabric_v", p=0.3)
b("“Wherefore the king *hearkened not* unto the people.”", "throne_print2",
  ("verse", "Wherefore the king hearkened not unto the people…", "1 KINGS 12:15"), p=0.4, fx="hit")
b("Hearkened not. In Hebrew, *lo shama*. He did not *hear*.", "torah_macro", ("word", "לֹא שָׁמַע", "lo shama", "HE DID NOT HEAR"), p=0.6,
  say="Hearkened not. In Hebrew, low shah-mah. He did not hear.")
b("It's the same *word*. The father had prayed for a heart that hears. One generation later, the son wouldn't. And ten tribes walked *away*.", ["ai_young_ear", "map_tribes", "f_leave", "f_leave2"], p=0.6)
b("That's what Solomon lost. Not his wisdom. His *hearing*.", "ai_old_ear", ("punch", "HIS HEARING"), p=1.0, fx="drop")
b("And the worst part is, he *knew*. He had written it down himself:", "dore_solomon", p=0.3)
b("“Hear counsel, and receive instruction, that thou mayest be wise in thy latter *end*.”", "heb_bible",
  ("verse", "Hear counsel, and receive instruction, that thou mayest be wise in thy latter end.", "PROVERBS 19:20"), p=0.5)
b("He wrote the prescription. He just stopped taking the *medicine*.", ["candle_v", "smoke2_v"], p=0.8)

# ── VIII · THE LAST PAGE ──────────────────────────────────────────────────────────────────────────
b("Did he ever come *back*? People have argued about that for centuries. First Kings doesn't answer.", ["sol_initial", "ai_old_king_mid"],
  ("chapter", "VIII", "THE LAST PAGE"), ch="Did Solomon come back?", h=0.1)
b("But there's another book. *Ecclesiastes*. It speaks as “the son of David, king in Jerusalem,” and for most of history, readers have heard an old Solomon *in* it.",
  ["aleppo", "dore_solomon2", "heb_bible"], ("ref", "ECCLESIASTES 1:1"))
b("Many scholars today think it was written later. But whoever holds the pen, he knows how this story *feels*.", ["ai_pen", "scribe2"], p=0.4)
b("He tried everything. Wine. Gardens. Gold. Music. And he says: “also my wisdom *remained* with me.”", ["f_feast", "garden_paint", "gold_v"],
  ("verse", "…also my wisdom remained with me.", "ECCLESIASTES 2:9"), p=0.5)
b("It was all still *there*. And it wasn't enough.", "ai_old_king", p=0.6)
b("Then comes this line, like a man catching himself in a *mirror*:", "reflect_v", p=0.3)
b("“Better is a poor and a wise child than an old and foolish king, who will no more be *admonished*.”", "ai_old_eyes",
  ("verse", "Better is a poor and a wise child than an old and foolish king, who will no more be admonished.", "ECCLESIASTES 4:13"), p=0.6)
b("An old king nobody can *warn* anymore. And a child. “I am but a little *child*.” Do you remember who said that?", ["ai_old_face", "ai_young_eyes"], p=0.7)
b("And then, the last page: “Let us *hear* the conclusion of the whole matter: Fear God, and keep his commandments.”", "torah_scroll",
  ("verse", "Let us hear the conclusion of the whole matter: Fear God, and keep his commandments: for this is the whole duty of man.", "ECCLESIASTES 12:13"), p=0.4)
b("Guess which word that is, in *Hebrew*.", "aleppo", p=0.5, fx="rise")
b("*Nishma*. It's shema again. The word from his very first prayer is there, on the last *page*.", "heb_bible2",
  ("word", "נִשְׁמָע", "nishma", "HEARD"), p=0.7, say="Neesh-mah. It's shuh-mah again. The word from his very first prayer is there, on the last page.", fx="bell", h=0.3)
b("Maybe that's an old man who finally heard. The Bible lets the question *hang*. What do you think: did Solomon come back? Tell me in the *comments*.",
  ["dore_solomon", "sunset_v", "ai_lamp"], p=0.5)

# ── IX · THE SAME HILL ────────────────────────────────────────────────────────────────────────────
b("About a thousand years go by. And another Son of David walks into *Jerusalem*.", ["jerusalem_roberts", "entry_dore"],
  ("chapter", "IX", "THE SAME HILL"), ch="The same hill", h=0.5)
b("One day He reminds the crowd of the queen who crossed the world just “to *hear* the wisdom of Solomon.” And then He says:", ["sheba_camel", "k_jesus_teach", "k_crowd"], p=0.3)
b("“And, behold, a greater than Solomon is *here*.”", ["entry_dore2", "k_jesus_face"], ("verse", "…and, behold, a greater than Solomon is here.", "MATTHEW 12:42"), p=0.6, fx="rise")
b("And on the night before He dies, He walks out of the city, crosses the *Kidron*, and starts to climb.", ["ai_temple_night", "kidron_old", "geth_far"], ("ref", "JOHN 18:1 · LUKE 22:39"),
  p=0.4, say="And on the night before He dies, He walks out of the city, crosses the Kid-ron, and starts to climb.")
b("You know this *hill*.", "olives_night", ("hill", 2), p=2.4, fx="hit")
b("The Mount of Olives. The same ridge where Solomon had built altars to other *gods*.", ["ai_hill_dusk", "ai_hill_night2"], p=0.5)
b("And there, on His face in the dark, Jesus listens to His *Father*.", "ai_garden_man", p=0.5)
b("He asks if there's another way. “Remove this cup from *me*.”", "geth_close", ("ref", "LUKE 22:42"), p=0.4)
b("“Nevertheless not my will, but *thine*, be done.”", "geth_angel", ("verse", "…nevertheless not my will, but thine, be done.", "LUKE 22:42"), p=0.9, fx="bell", h=1.0)
b("Solomon asked for a hearing heart. Jesus *had* one.", ["ai_young_ear", "ai_garden_man"], ("wave",), p=0.9)
b("Isaiah had written it centuries before, and Christians have always heard Jesus in these words:", ["isaiah_dore", "torah_macro"], p=0.3)
b("“The Lord GOD hath opened mine *ear*, and I was not rebellious, neither turned away back.”", "isaiah_scroll",
  ("verse", "The Lord GOD hath opened mine ear, and I was not rebellious, neither turned away back.", "ISAIAH 50:5"), p=0.6)
b("And on another mountain, the Father had already told three fishermen what to do with this *Man*:", ["transf2", "transfiguration"], p=0.3)
b("“This is my beloved Son, in whom I am well pleased; *hear ye him*.”", "transf_face",
  ("verse", "This is my beloved Son, in whom I am well pleased; hear ye him.", "MATTHEW 17:5"), p=0.9, fx="rise")

# ── X · YOUR OTHER NAME ───────────────────────────────────────────────────────────────────────────
b("And there's one last thing almost nobody knows about Solomon. He had another *name*.", ["ai_old_king", "cradle"],
  ("chapter", "X", "THE OTHER NAME"), ch="Solomon's other name", h=0.7)
b("When he was a newborn, God sent a prophet to the house with a name from *heaven*.", ["nathan_david", "baby_v"])
b("*Jedidiah*. It means: beloved of the *LORD*.", "cradle2", ("word", "יְדִידְיָהּ", "Yedidyah", "BELOVED OF THE LORD"), p=0.6,
  say="Jed-ih-die-ah. It means: beloved of the Lord.", fx="bell")
b("Before the throne. Before the temple. Before one wise *word*.", ["ai_hall", "ai_temple_dusk", "heb_bible"], p=0.4)
b("The Bible calls him by that name once. And never *again*.", "torah_scroll", ("ref", "2 SAMUEL 12:25"), p=0.7)
b("He became the wisest. The richest. The most *married*. And it's as if he forgot the first thing God ever *called* him.", ["gold_v", "idol_worship", "ai_old_king_mid"], p=0.7)
b("So let me ask *you*. When did God's voice become background noise?", "window2_v", p=0.7, fx="drop")
b("You know the verses. You can explain them to other people. You still go to *church*. But it's been a long time since something He said made you *stop*.",
  ["bible_v", "church_v", "city_night_v"], p=0.6)
b("Maybe you have a good reason for every step. So did *he*.", "ai_old_eyes", p=0.6)
b("And more information won't fix it. Solomon had all the information in the *world*.", "library_v", p=0.5)
b("So bring that heart to the King who never stopped listening, and who went to the cross for people who *did*.", ["k_cross_wide", "crucifixion", "k_cross_face"], p=0.6)
b("And He isn't silent. To a church that was rich, and thought it needed *nothing*, He said:", ["ingot_v", "door_light"], ("ref", "REVELATION 3:17"), p=0.3)
b("“Behold, I stand at the door, and knock: if any man *hear* my voice, and open the door, I will come in to him.”", "door_light",
  ("verse", "Behold, I stand at the door, and knock: if any man hear my voice, and open the door, I will come in to him…", "REVELATION 3:20"), p=0.7, fx="bell")
b("You're not too far gone. You're not too *old*. And the prayer is short. A scared young king prayed it once.", ["ai_young_face", "altarpray_v"], p=0.4)
b("Lord, give me a hearing *heart*.", "sky_rays_v", ("wave",), p=1.4, fx="rise", h=1.0)

# ── CHALLENGE + END ───────────────────────────────────────────────────────────────────────────────
b("So here's this week's challenge. Go to someone who loves you enough to tell you the *truth*, and ask one question:", "friends_v",
  ("challenge", ["“WHAT AM I NOT HEARING?”", "1 KINGS 3 + 1 KINGS 11"]))
b("“What have you been trying to tell me, that I'm not *hearing*?”", "window_v", p=0.5)
b("And then don't explain. Don't defend yourself. Just *listen*.", "friends2_v", p=0.5)
b("And read First Kings, chapter three and chapter eleven, back to *back*. It takes about ten minutes.", "bible_v",
  ("challenge", ["“WHAT AM I NOT HEARING?”", "1 KINGS 3 + 1 KINGS 11"]))
b("If you're in, comment one word: “*LISTENING*.”", "ai_young_ear", ("punch", "LISTENING"), p=0.5)
b("And that voice, “This is my beloved Son”? The first time it spoke, Jesus hadn't done a single miracle. So what was the Father so *pleased* with? That study is right here. Subscribe, and keep your Bible open.",
  "endscreen_bg", ("endscreen",), p=11.0)
