"""The Missing Years: what was Jesus doing between 12 and 30?
English documentary script (KJV quotes). Same structure as the channel's earlier studies.

THESIS   The Father said "well pleased" (Matthew 3:17) before the first miracle (John 2:11). The eighteen
         hidden years were not empty: they are what heaven was looking at.
EMOTION  Feeling behind in life: working, caring, praying, and nobody notices.
CURIOSITY The head lama of Hemis answering Notovitch's 1894 book: "Lies, lies, lies, nothing but lies!";
         Sepphoris, burned and enslaved four miles from Nazareth and never named in the Gospels; Justin Martyr
         (c. 155) saying Jesus made "ploughs and yokes", next to "my yoke is easy"; the devil quoting the voice
         at the river and leaving out the word "beloved".

Each beat:
  t     on-screen caption / narration text (*word* = gold highlight)
  say   optional spoken override (pronunciation); default = t without asterisks
  v     visual keys (mapped in assets.py during production); beat time is split between them.
        Keys starting with "m_" = From the Manger to the Cross (1912), "k_" = The King of Kings (1927),
        both public domain, <= 3 s on screen.
  card  optional overlay: ("verse", text, ref) | ("punch", word) | ("title", l1, l2) |
        ("word", original, translit, gloss) | ("number", n, sub) | ("triad", a, b, c) |
        ("chapter", roman, name) | ("ref", label) | ("subscribe",) | ("challenge", [refs]) | ("endscreen",)
  p     pause after the beat, seconds (default 0.35)
  fx    optional sound cue at beat start: hit | whoosh | rise | heart | bell | drop (music cut)
"""

TITLE = "The Missing Years"

B = []


def b(t, v, card=None, p=0.35, say=None, fx=None, ch=None):
    B.append(dict(t=t, v=v if isinstance(v, list) else [v], card=card, p=p, say=say, fx=fx, ch=ch))


# ── COLD OPEN (hook A) ────────────────────────────────────────────────────────────────────────────
b("Jesus lived about thirty-three years. The Bible is silent about *eighteen* of them.", ["m_nazareth_road", "codex_page"],
  ("number", "18", "YEARS OF SILENCE"), p=0.4, fx="hit")
b("No miracle. No sermon. No *crowd*.", "desert_v", p=0.4)
b("He's twelve years old, sitting in the temple. You turn the page. And He's *thirty*.", ["m_temple_boy", "page_turn_v"], p=0.4)
b("He walks into a river. The heavens open. And a voice says:", ["river_v", "baptism"], fx="rise")
b("“This is my beloved Son, in whom I am well *pleased*.”", "baptism_verrocchio",
  ("verse", "This is my beloved Son, in whom I am well pleased.", "MATTHEW 3:17"), p=0.6)
b("Stop right there. He hasn't healed anyone. He hasn't called one disciple. He hasn't preached a single sermon that we know of.",
  ["k_healing", "k_disciples", "k_jesus_teach"], fx="drop")
b("So pleased with *what*?", "sky_rays_v", ("punch", "PLEASED WITH WHAT?"), p=0.7, fx="hit")
b("For centuries, people have tried to fill those years. Some sent Him to *India*. Some, to *England*.", ["himalaya", "england_green"])
b("The real answer is stranger. And it's in the *Bible*, in lines most of us read right past.", "bible_v", p=0.4)
b("To find it, we'll climb to a monastery in the *Himalayas*,", "hemis", p=0.15)
b("walk past a city that was burned to the ground, four miles from His *house*,", "embers_v", p=0.15)
b("and listen to the first thing the devil ever said to Him.", "temptation", p=0.5)
b("And if you've ever looked at your own life and felt *behind*, like the years go by and nobody sees, stay until the end.",
  ["window_v", "city_night_v"], p=0.4)
b("Because those eighteen years were never *empty*.", "title_bg", ("title", "THE MISSING YEARS", "JESUS · AGE 12 TO 30"), p=1.2, fx="rise")

# ── I · THE LAST TIME WE SEE HIM ──────────────────────────────────────────────────────────────────
b("The last time the Bible shows us Jesus as a boy, He's *lost*.", "m_caravan",
  ("chapter", "I", "THE LAST TIME WE SEE HIM"), ch="The boy in the temple")
b("Every year, His family goes up to Jerusalem for Passover. This time, He's *twelve*.", ["m_nazareth_road", "jerusalem_roberts"])
b("The feast ends. The caravan leaves. And a full day down the road, Mary and Joseph realize He isn't *there*.", ["m_caravan", "m_search"])
b("They turn back. They search for *three days*.", "m_search", p=0.4)
b("And they find Him in the temple, “sitting in the midst of the doctors, both hearing them, and asking them *questions*.”",
  ["m_temple_boy", "hofmann_temple"],
  ("verse", "…they found him in the temple, sitting in the midst of the doctors, both hearing them, and asking them questions.", "LUKE 2:46"))
b("His mother says what any mother would: “Son, why hast thou thus *dealt* with us?”", "hunt_temple", p=0.4)
b("And His answer is the earliest thing we ever hear Jesus say, in the whole Bible:", "m_temple_boy", fx="rise")
b("“How is it that ye sought me? wist ye not that I must be about my Father's *business*?”", "hofmann_temple",
  ("verse", "How is it that ye sought me? wist ye not that I must be about my Father's business?", "LUKE 2:49"), p=0.5)
b("At twelve years old, He already *knows*. He knows whose Son He is.", "hofmann_face", p=0.4)
b("So you'd expect the story to start right there. In the temple. With the greatest teachers in Israel leaning *in*.", "temple_model")
b("Now read the next line slowly. “And he went down with them, and came to Nazareth, and was *subject* unto them.”",
  ["m_nazareth_road", "nazareth_old"],
  ("verse", "And he went down with them, and came to Nazareth, and was subject unto them…", "LUKE 2:51"), p=0.5)
b("He knows He's the Son of God. And He goes *home*. And He obeys a carpenter.", ["m_workshop", "latour_joseph"], p=0.5)
b("Then Luke gives us one sentence. One, for eighteen *years*:", "greek_ms", fx="drop")
b("“And Jesus increased in wisdom and stature, and in favour with God and *man*.”", "latour_joseph",
  ("verse", "And Jesus increased in wisdom and stature, and in favour with God and man.", "LUKE 2:52"), p=0.6)
b("And that's *all*. The next time He opens His mouth, He's a grown man, standing in a river.", ["page_turn_v", "river_v"], p=0.5)

# ── II · INDIA, ENGLAND AND THE CLAY BIRDS ────────────────────────────────────────────────────────
b("A silence that long doesn't stay empty. People *fill* it.", "manuscript_blank",
  ("chapter", "II", "THE THEORIES"), ch="India, England and the clay birds")
b("In 1894, a Russian traveler named Nicolas *Notovitch* published a book in Paris: The Unknown Life of Jesus Christ.",
  ["notovitch_portrait", "notovitch_book"],
  say="In eighteen ninety-four, a Russian traveler named Nicolas Noh-toh-vitch published a book in Paris: The Unknown Life of Jesus Christ.")
b("He said he had broken his leg in the Himalayas, and been taken in by the monks of *Hemis*.", ["himalaya", "hemis"],
  say="He said he had broken his leg in the Himalayas, and been taken in by the monks of Hemmis.")
b("And there, he said, a lama read him an ancient manuscript: as a teenager, Jesus had slipped away with a caravan of merchants, and studied in *India*.",
  ["tibetan_ms", "m_caravan"])
b("The book was a sensation. By one report, *eleven* editions.", "notovitch_book", p=0.4)
b("So the next year, a professor named Archibald *Douglas* traveled to the same monastery. He sat down with the chief lama. And he read him the book.",
  ["himalaya", "hemis"])
b("The lama had been a monk for forty-two years. He had never heard of any such *manuscript*.", "tibetan_monk", p=0.4)
b("And while Douglas was still reading, the old man burst *out*:", "hemis", fx="rise", p=0.3)
b("“Lies, lies, lies, nothing but *lies*!”", "tibetan_monk",
  ("verse", "Lies, lies, lies, nothing but lies!", "THE CHIEF LAMA OF HEMIS · JUNE 1895"), p=0.7, fx="hit")
b("Then there's *England*. You may know the hymn: “And did those feet in ancient time walk upon England's mountains *green*?”",
  ["england_green", "blake_jerusalem"], ("ref", "WILLIAM BLAKE · c. 1804"))
b("It's a beautiful poem. But that's what it is. A *poem*.", "blake_jerusalem", p=0.4)
b("And in the second century, someone wrote a book about Jesus as a little boy: the Infancy Gospel of *Thomas*.", ["codex_page", "clay_birds"])
b("In it, the child Jesus makes clay sparrows fly. And when another boy bumps into Him, He strikes him *dead*.", ["clay_birds", "clay_birds_d"], p=0.5, fx="hit")
b("The Church never accepted that book. And John shuts the door on it with a single *verse*.", "john_ms", p=0.4)
b("When Jesus turns water into wine, as a grown man, John writes: “This *beginning* of miracles did Jesus in Cana of Galilee.”",
  ["wedding_paint", "wedding_detail"],
  ("verse", "This beginning of miracles did Jesus in Cana of Galilee, and manifested forth his glory…", "JOHN 2:11"), p=0.4)
b("The *beginning*. So in all those years in between, He didn't do a single miracle. He just… *lived*.", ["m_workshop", "nazareth_old"], p=0.5)
b("If you like studying the Bible with its history and its original languages, *subscribe* to the channel. It really helps this work go on.",
  "bible_v", ("subscribe",))

# ── III · ASK THE NEIGHBORS ───────────────────────────────────────────────────────────────────────
b("But was He away, somewhere? There's a simple way to test it. Ask the *neighbors*.", "nazareth_well",
  ("chapter", "III", "ASK THE NEIGHBORS"), ch="Ask the neighbors")
b("When Jesus comes back to Nazareth to preach, the whole town is stunned. And listen to what they *say*:", ["synagogue", "tissot_synagogue"])
b("“Is not this the carpenter, the son of Mary, the brother of James, and Joses, and of Juda, and Simon? and are not his sisters here with *us*?”",
  "tissot_synagogue",
  ("verse", "Is not this the carpenter, the son of Mary, the brother of James, and Joses, and of Juda, and Simon? and are not his sisters here with us?", "MARK 6:3"),
  p=0.5)
b("Nobody says, “Welcome back from the *East*.” They know His trade. They know His mother. They can name His *brothers*.", ["k_crowd", "nazareth_well"])
b("In Jerusalem, people wonder too: “How knoweth this man letters, having never *learned*?”", "k_pharisees",
  ("verse", "How knoweth this man letters, having never learned?", "JOHN 7:15"))
b("It would have been the perfect accusation: “He got it from foreign *masters*.” His enemies called Him a drunkard, a deceiver, a man possessed. They never said *that*.",
  ["k_pharisees2", "k_crowd2"], p=0.4)
b("And Luke slips in one more detail. On the sabbath, He went into the synagogue “as his *custom* was.”", "synagogue",
  ("verse", "…and, as his custom was, he went into the synagogue on the sabbath day…", "LUKE 4:16"))
b("You don't build a custom in a week. He'd been there the whole *time*.", "nazareth_old", p=0.5)
b("That's the answer nobody puts on a book cover, because it isn't exotic. For eighteen years, the Son of God was in *Nazareth*.",
  ["m_nazareth_road", "nazareth_old"], p=0.5, fx="hit")
b("A village so small that people joked about it: “Can there any good thing come out of *Nazareth*?”", "nazareth_well",
  ("verse", "Can there any good thing come out of Nazareth?", "JOHN 1:46"))
b("And here's what I can't get over. Nobody *noticed*.", "stars_v", p=0.5, fx="drop")
b("“For neither did his brethren believe in *him*.”", "m_workshop",
  ("verse", "For neither did his brethren believe in him.", "JOHN 7:5"), p=0.5)
b("They ate at the same table, year after year. And they never suspected who was passing them the *bread*.", ["bread_v", "candle_v"], p=0.6)
b("Would you have noticed? Be honest, and tell me in the *comments*.", "candle_v", p=0.4)

# ── IV · THE CARPENTER ────────────────────────────────────────────────────────────────────────────
b("So what was He *doing* there?", "m_workshop", ("chapter", "IV", "THE CARPENTER"), ch="The carpenter and the burned city")
b("Mark uses one word: *tektōn*. We say “carpenter,” but the word is wider. A builder. A man who makes things with his *hands*.",
  ["greek_ms2", "wood_v"], ("word", "τέκτων", "tektōn", "CARPENTER · BUILDER · CRAFTSMAN"),
  say="Mark uses one word: teck-tone. We say carpenter, but the word is wider. A builder. A man who makes things with his hands.")
b("And about four miles from His door, there was a city with a *scar*.", "sepphoris_hill", p=0.4)
b("*Sepphoris*. Around the time Jesus was born, a man broke into its royal armory, armed his followers, and set out to become *king*.",
  ["sepphoris_hill", "embers_v"], ("ref", "JOSEPHUS · ANTIQUITIES 17.271-272"),
  say="Sepphoris. Around the time Jesus was born, a man broke into its royal armory, armed his followers, and set out to become king.")
b("Rome answered. The city was burned. And its people were made *slaves*.", "embers_v",
  ("verse", "…took Sepphoris, and made its inhabitants slaves, and burnt the city.", "JOSEPHUS · ANTIQUITIES 17.289"), p=0.5, fx="hit")
b("So while Jesus was growing up, everyone around Him knew exactly what happens to a man in Galilee who says he's a *king*.", ["k_cross_wide", "nazareth_well"], p=0.5)
b("Then Herod Antipas rebuilt it, as his capital. Walls, streets, houses. Years of work, an hour's walk or so from *Nazareth*.",
  ["sepphoris_mosaic", "stone_v"])
b("Did Joseph and Jesus work there? Many scholars think it's possible. But we don't *know*.", "wood_v")
b("What we do know is strange enough: the biggest city near His home is never mentioned in the Gospels. Not *once*.", ["sepphoris_hill", "codex_page"], p=0.5)
b("And there's one more clue. Around the year 155, a Christian named *Justin*, born just south of Galilee, writes down what Jesus used to make.",
  "justin_martyr")
b("“He was in the habit of working as a carpenter when among men, making ploughs and *yokes*.”", ["wood_v", "yoke_oxen"],
  ("verse", "…He was in the habit of working as a carpenter when among men, making ploughs and yokes…", "JUSTIN MARTYR · DIALOGUE WITH TRYPHO 88"), p=0.4)
b("Yokes. The wooden beam that joins two oxen, so that neither one pulls *alone*.", "yoke_oxen")
b("Make it badly, and it cuts into the animal's neck. Make it well, and it can work all day without a *wound*.", ["yoke_detail", "ploughing_v"], p=0.5)
b("Now hear Him, years *later*:", "k_jesus_face", fx="rise", p=0.3)
b("“Come unto me, all ye that labour and are heavy laden, and I will give you rest. Take my *yoke* upon you… For my yoke is easy, and my burden is *light*.”",
  ["k_jesus_teach", "yoke_oxen"],
  ("verse", "Come unto me, all ye that labour and are heavy laden, and I will give you rest. Take my yoke upon you… For my yoke is easy, and my burden is light.", "MATTHEW 11:28-30"),
  p=0.6)
b("If Justin is right, He didn't get that picture from a book. He got it from His own *workbench*.", ["wood_v", "m_workshop"], p=0.6)

# ── V · THE MAN OF THE HOUSE ──────────────────────────────────────────────────────────────────────
b("And there's another silence in this house. *Joseph*.", "latour_joseph", ("chapter", "V", "THE EMPTY CHAIR"), ch="What happened to Joseph?")
b("After that trip to Jerusalem, he never appears again. He isn't at the wedding in Cana. He isn't at the *cross*.", ["wedding_paint", "k_cross_wide"])
b("And from the cross, Jesus hands His mother over to a disciple: “Behold thy *mother*!”", "k_cross_face",
  ("verse", "Then saith he to the disciple, Behold thy mother!", "JOHN 19:27"), p=0.4)
b("The Bible doesn't tell us what happened. But most readers have come to the same conclusion: by then, Joseph was *gone*.", "joseph_death", p=0.6, fx="bell")
b("If they're right, think about what those hidden years *held*.", "candle_v", p=0.3)
b("He was the firstborn. There was a house to keep standing. Bread to earn. A mother to look *after*.", ["m_workshop", "bread_v"])
b("Before He carried the sins of the world, He may have carried a *family*.", ["m_beam", "m_beam_shadow"], p=0.6)
b("Before He wept at the tomb of Lazarus, He may have stood at *Joseph's*.", "joseph_death", p=0.6)
b("So if you're the one who works so everybody else can eat… if you buried someone you love, and had to be back at work on *Monday*…", ["hands_work_v", "city_night_v"])
b("He isn't looking at you from far away. He's been *there*.", "k_jesus_face", p=0.6)

# ── VI · WHY THIRTY? ──────────────────────────────────────────────────────────────────────────────
b("But why so *long*? Why wait until He was thirty?", "sand_v", ("chapter", "VI", "WHY THIRTY?"), ch="Why thirty?")
b("Luke gives us the age: “And Jesus himself began to be about *thirty* years of age.”", "greek_ms",
  ("verse", "And Jesus himself began to be about thirty years of age…", "LUKE 3:23"))
b("In the law of Moses, thirty was the age when a man entered the service of the *tabernacle*.", "tabernacle", ("ref", "NUMBERS 4:3"))
b("Joseph was thirty when he stood before *Pharaoh*. David was thirty when he began to *reign*.", ["joseph_pharaoh", "david_king"],
  ("ref", "GENESIS 41:46 · 2 SAMUEL 5:4"))
b("And look at what came *before*.", "stars_v", p=0.3)
b("Joseph: a slave, and then a prisoner. David: anointed by a prophet, and then back with the *sheep*.", ["joseph_prison", "david_shepherd"])
b("Moses: forty years in the desert, looking after somebody else's *flock*.", "moses_flock", p=0.4)
b("It happens again and again. Before God uses a life in the open, He works on it in the *dark*.", ["desert_v", "stars_v"], p=0.5)
b("We call those years wasted. God never *does*.", "seed_v", p=0.7)

# ── VII · THE VOICE ───────────────────────────────────────────────────────────────────────────────
b("And now we can go back to the *river*.", "river_v", ("chapter", "VII", "THE VOICE"), p=0.5, ch="Pleased with what?")
b("Jesus is standing in line with sinners. John tries to stop Him. And He goes down into the water *anyway*.", ["baptism", "k_crowd"])
b("“And, lo, the heavens were opened unto him…”", "sky_rays_v", ("ref", "MATTHEW 3:16"), p=0.4, fx="rise")
b("“And lo a voice from heaven, saying, This is my beloved Son, in whom I am well *pleased*.”", "baptism_verrocchio",
  ("verse", "And lo a voice from heaven, saying, This is my beloved Son, in whom I am well pleased.", "MATTHEW 3:17"), p=0.8)
b("Pleased with *what*? Not the miracles. They hadn't *begun*. Not the sermons. Not the crowds. Nobody was *following* Him yet.",
  ["wedding_detail", "k_jesus_teach", "k_crowd2"], fx="drop")
b("First, with who He *is*. “My beloved Son.” Love comes before the *work*.", "baptism_face", p=0.5)
b("And then, with the life He had lived. Every early morning. Every table He finished. Every time He came home tired, and was *kind*.",
  ["m_workshop", "wood_v", "candle_v"])
b("Nazareth saw a carpenter. Heaven saw *all of it*.", ["nazareth_old", "stars_v"], p=0.7, fx="hit")

# ── VIII · THE MISSING WORD ───────────────────────────────────────────────────────────────────────
b("And that is exactly where the enemy *strikes*.", "storm_v", ("chapter", "VIII", "THE MISSING WORD"), ch="The word the devil left out")
b("Right after the river, the desert. Forty days without food. And the first words the devil says to Him in the Gospels are *these*:", ["desert_v", "temptation"])
b("“If thou be the Son of *God*, command that these stones be made bread.”", "temptation",
  ("verse", "If thou be the Son of God, command that these stones be made bread.", "MATTHEW 4:3"), p=0.5, fx="hit")
b("Did you catch it? He's quoting the voice at the river. But one word is *missing*.", "temptation_detail", p=0.4)
b("God said: my *beloved* Son. The devil just says: if you're the Son… *prove* it.", ["baptism_verrocchio", "temptation"],
  ("punch", "BELOVED"), p=0.6)
b("And Jesus doesn't perform. He has nothing to prove. He had already heard the *voice*.", ["kramskoi_desert", "k_jesus_face"], p=0.6)
b("You know that whisper. If God really loved you, you'd have more to *show* for your life. If you mattered, somebody would have *noticed* by now.",
  ["window_v", "city_night_v"], p=0.7)

# ── IX · YOUR NAZARETH ────────────────────────────────────────────────────────────────────────────
b("So let me talk to the one who feels *behind*.", "window_v", ("chapter", "IX", "YOUR NAZARETH"), ch="If you feel behind")
b("The one raising children, and nobody claps. The one taking care of a sick parent, and nobody asks. The one who prays, and sees *nothing* move.",
  ["hands_work_v", "candle_v", "window_v"], p=0.5)
b("I can't promise you a stage. The Bible *doesn't*. Not every hidden year ends in applause.", "church_v", p=0.5)
b("But hidden is not the same as *wasted*. Jesus Himself speaks of “thy Father which seeth in *secret*.”", "stars_v",
  ("verse", "…thy Father which seeth in secret…", "MATTHEW 6:4"), p=0.5)
b("And here is the best part. You and I are not the beloved Son. We both have years we'd rather heaven *hadn't* seen.", ["rain_v", "kneel_v"])
b("That's why He *came*. He lived the life we didn't live. He died the death that was ours.", ["m_workshop", "k_cross_sky"], p=0.5)
b("And Paul says that God, by His grace, “hath made us accepted in the *beloved*.”", "k_cross_face",
  ("verse", "To the praise of the glory of his grace, wherein he hath made us accepted in the beloved.", "EPHESIANS 1:6"), p=0.7, fx="bell")
b("There it is. The *word* the devil left out. If you are in Christ, it's yours.", "sky_rays_v", p=0.8, fx="rise")

# ── CHALLENGE + END ───────────────────────────────────────────────────────────────────────────────
b("So here's this week's challenge. Do one good thing that nobody will ever *know* about. Don't post it. Don't tell anyone.", ["hands_work_v", "door_v"],
  ("challenge", ["ONE HIDDEN ACT OF KINDNESS", "LUKE 2:40 – 4:30"]))
b("Leave it between you and the Father who sees in *secret*.", "candle_v", p=0.4)
b("And read Luke, from chapter two, verse forty, to chapter four, verse *thirty*. It takes about ten minutes.", "bible_v",
  ("challenge", ["ONE HIDDEN ACT OF KINDNESS", "LUKE 2:40 – 4:30"]))
b("When you've done it, don't tell us what it was. Just comment one word: “*BELOVED*.”", "bible_v", ("punch", "BELOVED"), p=0.5)
b("And if you want to know what happened when He finally said out loud who He was, that study is right here. *Subscribe*, and keep your Bible open.",
  "endscreen_bg", ("endscreen",), p=11.0)

# ── MAPA VISUAL ───────────────────────────────────────────────────────────────────────────────────
# Imagens definitivas de cada fala (índice → chaves de assets.py); substitui o rascunho de `v` acima.
VIS = {
    0: ["m_road_back", "codex_page"], 1: ["arid_v"], 2: ["m_boy1", "bible_v"], 3: ["river_v", "jordan"],
    4: ["verrocchio"], 5: ["k_healing", "k_disciples", "k_jesus_teach"], 6: ["sky_rays_v"],
    7: ["noto_march_d", "england"], 8: ["bible2_v", "greek_ms"], 9: ["hemis_photo"], 10: ["embers_v"],
    11: ["tempt_engr"], 12: ["sadman_v", "window_v", "city_night_v"], 13: ["title_bg"],
    14: ["m_caravan2", "m_search1"], 15: ["m_road_face", "jerusalem_roberts"],
    16: ["m_caravan1", "judea_hills", "m_caravan3"], 17: ["m_gate"], 18: ["m_boy2", "boy_doctors"],
    19: ["hunt", "hunt_d"], 20: ["m_boy3", "tissot_found"], 21: ["boy_face"], 22: ["hunt_face"],
    23: ["temple_model", "m_boy4"], 24: ["m_steps1", "return_egypt"], 25: ["m_work1", "latour"], 26: ["greek_ms"],
    27: ["millais"], 28: ["bible3_v", "jordan_place"],
    29: ["hourglass_v"], 30: ["noto_portrait", "noto_cover"], 31: ["noto_march", "hemis_engr"],
    32: ["tib_leaf", "hemis_inscr", "camels_v"], 33: ["noto_title"], 34: ["noto_carriers", "hemis_full", "hemis_photo"],
    35: ["monk_paint", "tib_leaf2"], 36: ["hemis_engr_d"], 37: ["lama_face"], 38: ["england", "blake_portrait"],
    39: ["blake_poem"], 40: ["codex_page", "clay_birds"], 41: ["clay_birds_d", "storm_v"], 42: ["john_ms"],
    43: ["veronese", "veronese_d", "cana_jars"], 44: ["cana", "m_work3", "beam"], 45: ["bible2_v", "codex_open"],
    46: ["naz_well"], 47: ["naz_street", "tissot_unroll"], 48: ["synagogue", "m_water", "millais_d"],
    49: ["k_crowd", "naz_well_d"], 50: ["k_pharisees", "rabbi"],
    51: ["k_pharisees2", "monastery_a", "cana_jars", "naz_street"], 52: ["torah_scroll", "synagogue"], 53: ["naz_east"],
    54: ["m_road_far", "naz_cana", "naz_east_in"], 55: ["naz_well", "naz_cana_pan"], 56: ["stars_v"],
    57: ["m_beam1"], 58: ["bread_v", "bread2_v", "candle_v"], 59: ["candle2_v"],
    60: ["lathe_v"], 61: ["greek_ms2_dark", "millais_d", "beam_in"], 62: ["seph_hill"],
    63: ["seph_village", "seph_1859", "campfire_v"], 64: ["fire_v"], 65: ["m_road_front", "seph_village", "k_cross_wide"],
    66: ["mona_galilee", "seph_theatre", "seph_ruins"], 67: ["latour_d", "seph_1859"],
    68: ["seph_hill", "dionysus", "codex_open"], 69: ["justin", "greek_ms2", "lathe_v"], 70: ["yoke_plow"],
    71: ["yoke_oxen"], 72: ["oxen4_d", "oxen_photo"], 73: ["k_jesus_face"],
    74: ["k_jesus_teach", "sermon_mount", "oxen4"], 75: ["beam_in", "m_work2"],
    76: ["latour_d"], 77: ["m_steps2", "cana", "k_cross_wide"], 78: ["k_cross_face", "mater"], 79: ["joseph_death"],
    80: ["candle_v"], 81: ["m_work1", "flour_v", "m_water"], 82: ["m_beam1", "m_beam_shadow"], 83: ["joseph_death_d"],
    84: ["bread2_v", "rain_v", "city3_v"], 85: ["kramskoi"],
    86: ["hourglass_v"], 87: ["greek_ms", "jordan"], 88: ["tab_holman", "tab_consec"], 89: ["jos_honor", "david_head"],
    90: ["desplat_v"], 91: ["jos_prison", "david_shep"], 92: ["moses_bush"], 93: ["arid2_v", "stars_v"],
    94: ["field_v"],
    95: ["river_v"], 96: ["k_crowd", "bapt_wide"], 97: ["sky_rays_v"], 98: ["bapt_cranach", "verrocchio_dove"],
    99: ["veronese_d", "k_jesus_teach", "k_crowd2"], 100: ["verrocchio_face"],
    101: ["m_work3", "lathe_v", "bread_v", "candle_v"], 102: ["m_beam1", "sky_rays_v"],
    103: ["storm_v"], 104: ["mt_tempt", "desert_v", "tempt_schong"], 105: ["tempt_engr"], 106: ["scheffer_d"],
    107: ["verrocchio", "tempt_schong"], 108: ["kramskoi", "k_jesus_face"], 109: ["window2_v", "city2_v", "sadman2_v"],
    110: ["window_v"], 111: ["mother_v", "sadman2_v", "church_v"], 112: ["plateau_v", "candle2_v"], 113: ["field2_v"],
    114: ["naz_east_in", "rain2_v"], 115: ["m_work2", "latour_child", "k_cross_sky"], 116: ["k_cross_face", "three_crosses"],
    117: ["rays2_v"], 118: ["bread_v", "latour_child"], 119: ["candle_v"], 120: ["bible_v"], 121: ["bible2_v"],
    122: ["endscreen_bg"],
}
for _i, _v in VIS.items():
    B[_i]["v"] = _v
