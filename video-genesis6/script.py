"""Genesis 6 — "The Forbidden Marriage That Flooded the World"
English documentary script (KJV quotes), modelled on the structure of the channel reference
"Cain: Who Did He Marry?" (cold-open puzzle -> promise -> back to the start -> planted number ->
three readings -> Hebrew details -> mid CTAs -> myth-busting -> answer -> payoff -> Christ -> invitation).

Each beat:
  t     on-screen caption / narration text (*word* = gold highlight)
  say   optional spoken override (pronunciation); default = t without asterisks
  v     visual keys (see assets.py); one shot per key, beat time split between them
  card  optional overlay: ("verse", text, ref) | ("punch", word) | ("title", l1, l2) |
        ("word", hebrew, translit, gloss) | ("number", n, sub) | ("triad", a, b, c) |
        ("math", line, result) | ("letters", a, b, sub) | ("chapter", roman, name)
  p     pause after the beat, seconds (default 0.35)
  fx    optional sound cue at beat start: hit | whoosh | rise | heart | bell | drop (music cut)
"""

TITLE = "The Forbidden Marriage That Flooded the World"

B = []


def b(t, v, card=None, p=0.35, say=None, fx=None, ch=None):
    B.append(dict(t=t, v=v if isinstance(v, list) else [v], card=card, p=p, say=say, fx=fx, ch=ch))


# ── COLD OPEN ─────────────────────────────────────────────────────────────────────────────────────
b("Genesis 6, verse 4.", "deluge_dore", ("ref", "GENESIS 6:4"), p=0.5, fx="hit")
b("The Bible has just spent an entire chapter on fathers, sons and *funerals*.", ["genealogy_ms", "candle_v"])
b("And then, without warning, it says this:", "scroll_v", p=0.2)
b("“There were giants in the earth in those days.”", "giants_engr",
  ("verse", "There were giants in the earth in those days.", "GENESIS 6:4"), p=0.6, fx="whoosh")
b("*Giants?*", "giants_engr2", ("punch", "GIANTS?"), p=0.6, fx="hit")
b("And it gets stranger.", "storm_v", p=0.15)
b("In the same verse, the text explains where they came from:", "sons_daughters")
b("“when the sons of God came in unto the daughters of men.”", "sons_daughters2",
  ("verse", "…when the sons of God came in unto the daughters of men.", "GENESIS 6:4"), p=0.6)
b("*Sons of God?*", "morning_stars", ("punch", "SONS OF GOD?"), p=0.3, fx="hit")
b("Who?", "fallen_bruegel", ("punch", "WHO?"), p=0.4)
b("Angels? Kings? Ordinary men?", ["rebel_angels_floris", "king_gilgamesh", "seth_line"],
  ("triad", "ANGELS?", "KINGS?", "MEN?"), p=0.5, fx="whoosh")
b("For more than two thousand years, Jews and Christians have argued over these *four verses*.",
  ["torah_scroll", "codex_greek"])
b("And whatever you decide, it changes how you read the *flood* itself.", "deluge_martin", fx="rise")
b("The answer exists. And it's in the *Bible itself*.", "bible_v", p=0.4)
b("But to reach it, we'll have to walk past a *forbidden marriage*,", "eve_fruit", p=0.15)
b("a countdown of *a hundred and twenty years*,", "hourglass_v", p=0.15)
b("and a *prison* that the apostle Peter mentions almost in passing.", "tartarus_titans", p=0.5)
b("Let's open Genesis 6.", "title_bg", ("title", "THE FORBIDDEN MARRIAGE", "GENESIS 6:1-8"), p=1.2,
  fx="rise")

# ── I · A CHAPTER OF FUNERALS ─────────────────────────────────────────────────────────────────────
b("To understand chapter six, we need to start one chapter *earlier*.", "genealogy_ms",
  ("chapter", "I", "A CHAPTER OF FUNERALS"), ch="A chapter of funerals")
b("Genesis 5 reads like a *cemetery*.", "cemetery_v")
b("Name after name, the same words close every life: “and he died.”", "genealogy_ms2",
  ("verse", "…and he died.", "GENESIS 5"), p=0.5)
b("Adam lived nine hundred and thirty years, and he died. Seth, and he died. Enosh, and he died.",
  ["adam_old", "seth_line", "cemetery_v2"], fx="bell")
b("*Eight times* the bell tolls in that chapter.", "candle_v", fx="bell")
b("Until one name *breaks* the pattern.", "enoch", p=0.3)
b("“And Enoch walked with God: and he was not; for God took him.”", "enoch2",
  ("verse", "And Enoch walked with God: and he was not; for God took him.", "GENESIS 5:24"), p=0.6)
b("One man in the whole chapter doesn't die. And look at who his son is.", "enoch2")
b("*Methuselah.*", "methuselah", ("punch", "METHUSELAH"), p=0.4, fx="hit")
b("Keep a number in mind: *nine hundred sixty-nine*.", "methuselah",
  ("number", "969", "KEEP THIS NUMBER IN MIND"), p=0.5)
b("That's how long Methuselah lived. The longest life in the Bible. That number will answer a question later in this story.",
  ["hourglass_v", "methuselah2"])
b("Then comes Lamech. Not Cain's Lamech, another one. And he names his son with a *sigh*.", "lamech2")
b("“And he called his name Noah, saying, This same shall comfort us concerning our work and toil of our hands, because of the ground which the LORD hath cursed.”",
  ["noah_portrait", "field_v"],
  ("verse", "And he called his name Noah, saying, This same shall comfort us concerning our work and toil of our hands, because of the ground which the LORD hath cursed.", "GENESIS 5:29"),
  say="And he called his name Noah, saying: This same shall comfort us concerning our work and toil of our hands, because of the ground which the Lord hath cursed.",
  p=0.6)
b("Remember that word: *toil*.", "field_v", ("word", "עִצָּבוֹן", "itstsavon", "toil · pain · grief"))
b("It comes from a Hebrew root, *atsav*: pain, grief. The same root God used in Eden when He spoke of the curse.",
  ["expulsion", "eve_fruit2"], say="It comes from a Hebrew root, ah-tsahv: pain, grief. The same root God used in Eden when He spoke of the curse.")
b("We'll see this word again. And when we do, it won't be describing *man's* pain.", "candle_v", p=0.6)
b("If you like studying the Bible with its history and its original language, *subscribe* to the channel. It really helps a channel like this one grow.",
  ["bible_v", "bible_v2"], ("subscribe",), p=0.6)

# ── II · THEY SAW. THEY TOOK. ─────────────────────────────────────────────────────────────────────
b("Now, chapter six.", "deluge_dore2", ("chapter", "II", "THEY SAW. THEY TOOK."), ch="They saw. They took.", fx="whoosh")
b("“And it came to pass, when men began to multiply on the face of the earth, and daughters were born unto them,”",
  "crowd_ancient",
  ("verse", "And it came to pass, when men began to multiply on the face of the earth, and daughters were born unto them,", "GENESIS 6:1"),
  p=0.2)
b("“that the sons of God saw the daughters of men that they were fair; and they took them wives of all which they chose.”",
  "sons_daughters",
  ("verse", "…that the sons of God saw the daughters of men that they were fair; and they took them wives of all which they chose.", "GENESIS 6:2"),
  p=0.6)
b("Read it slowly, because there's a detail almost nobody notices.", "codex_greek")
b("Three verbs. They *saw*. They were *good*: that's the Hebrew behind “fair.” They *took*.", "sons_daughters2",
  ("triad", "SAW", "GOOD", "TOOK"), fx="hit")
b("Now go back three chapters, to *Eden*.", "eden", fx="whoosh")
b("“And when the woman saw that the tree was good… she took of the fruit thereof.”", "eve_fruit",
  ("verse", "And when the woman saw that the tree was good… she took of the fruit thereof.", "GENESIS 3:6"), p=0.5)
b("Saw. Good. Took. The *exact same* sequence.", "eve_fruit2", ("triad", "SAW", "GOOD", "TOOK"), p=0.4)
b("The narrator is telling us that Genesis 6 is the *fall*, happening again. Another boundary. Another hand reaching for what was never given.",
  ["expulsion", "hand_reach"])
b("Only this time, the hand doesn't reach for a fruit. It reaches for *people*.", "sons_daughters3", p=0.5)
b("So here's the question that has divided readers for two thousand years: *who* reached?", "storm_v", p=0.5)

# ── III · THREE ANSWERS ───────────────────────────────────────────────────────────────────────────
b("There are three main answers. And each one has serious defenders.", "codex_greek",
  ("chapter", "III", "THREE ANSWERS"), ch="Who were the sons of God? Three answers")
b("The first answer: *angels*.", "rebel_angels_floris", ("punch", "1 · ANGELS"), fx="hit")
b("It sounds like a legend, but it's the *oldest* reading we have.", "fallen_bruegel")
b("In Hebrew, “sons of God” is *bene ha-Elohim*. Outside Genesis 6, this exact phrase shows up only in the book of *Job*.",
  ["torah_scroll", "job"], ("word", "בְּנֵי הָאֱלֹהִים", "bene ha-Elohim", "“the sons of God”"),
  say="In Hebrew, sons of God is, bnay ha-Elohim. Outside Genesis 6, this exact phrase shows up only in the book of Job.")
b("“Now there was a day when the sons of God came to present themselves before the LORD, and Satan came also among them.”",
  "job_satan",
  ("verse", "Now there was a day when the sons of God came to present themselves before the LORD, and Satan came also among them.", "JOB 1:6"),
  say="Now there was a day when the sons of God came to present themselves before the Lord, and Satan came also among them.", p=0.5)
b("And in chapter 38, God asks Job where he was at creation, “when the morning stars sang together, and all the sons of God shouted for joy.”",
  "morning_stars",
  ("verse", "When the morning stars sang together, and all the sons of God shouted for joy.", "JOB 38:7"), p=0.5)
b("No human being was there when the earth was founded. In Job, the sons of God are *heavenly* beings.", "ancient_days")
b("And the ancient Jews read Genesis the same way. Some copies of the Greek translation of the Old Testament, made before Jesus was born, simply write: “the *angels* of God.”",
  ["codex_greek", "codex_greek2"])
b("The historian *Josephus*, in the first century, says it plainly: many angels of God united with women, and fathered sons who despised everything good.",
  "josephus")
b("And a Jewish book written centuries before Christ, the *Book of Enoch*, turns these verses into a full story:",
  "enoch_ms", p=0.2)
b("two hundred rebel angels, called the *Watchers*, descending on the summit of *Mount Hermon*.",
  ["hermon", "hermon2"], fx="rise")
b("Almost every Christian writer of the second century, Justin Martyr, Irenaeus, Tertullian, read it that way.",
  "church_fathers", p=0.5)
b("The second answer came later. The sons of God were the descendants of *Seth*.", "seth_line",
  ("punch", "2 · SETH'S LINE"), fx="hit")
b("Remember how Genesis 4 ends? “Then began men to call upon the name of the LORD.” A family that *prays*.",
  "prayer",
  ("verse", "…then began men to call upon the name of the LORD.", "GENESIS 4:26"),
  say="Remember how Genesis 4 ends? Then began men to call upon the name of the Lord. A family that prays.")
b("And on the other side, Cain's family: a city built by a fugitive, and a Lamech who took two wives and boasted of murder.",
  ["cain_dore", "lamech"])
b("In this reading, Genesis 6 is a *mixed marriage*. The faithful line chose by appearance, married into Cain's line, and faith was lost in a single generation.",
  ["wedding_ancient", "sons_daughters"])
b("That was the view of Julius Africanus in the third century. Then *Augustine*, in The City of God, made it the main reading of the Western church for centuries.",
  "augustine")
b("And this side has a strong argument. Jesus Himself said:", "jesus_teaching", p=0.2)
b("“in the resurrection they neither marry, nor are given in marriage, but are as the angels of God in heaven.”",
  "jesus_teaching2",
  ("verse", "…in the resurrection they neither marry, nor are given in marriage, but are as the angels of God in heaven.", "MATTHEW 22:30"),
  p=0.4)
b("If angels don't marry, how could they take *wives*?", "morning_stars", p=0.4)
b("But notice what Jesus said: the angels… *in heaven*. The angels of Genesis 6, if that's who they were, were no longer in heaven. That's the whole point of the story.",
  ["fallen_dore", "fallen_bruegel"], p=0.5)
b("The third answer comes from the rabbis. The sons of God were *kings*.", "king_gilgamesh",
  ("punch", "3 · KINGS"), fx="hit")
b("The ancient Aramaic paraphrase of the Torah translates the phrase as “the sons of the *great ones*.”",
  "codex_greek2")
b("And one second-century rabbi, Shimon bar Yochai, went further: he *cursed* anyone who called them sons of God.",
  "rabbi", say="And one second-century rabbi, Shimon bar Yo-khai, went further: he cursed anyone who called them sons of God.")
b("In the ancient world, kings called themselves sons of the gods. And one of the oldest stories ever written, the *Epic of Gilgamesh*,",
  ["ziggurat", "gilgamesh_tablet"], p=0.15)
b("describes a king who is two-thirds god, and who claims the right to take any bride in his city before her own husband.",
  "king_gilgamesh2")
b("“Of all which they chose.” That's exactly what *tyrants* do.", "king_gilgamesh", p=0.3)
b("And here's what's remarkable: Gilgamesh's story also contains a great *flood*.", "gilgamesh_tablet2", fx="rise")
b("Three readings: angels, Seth, kings. Hold on to them. Because verse three makes things even stranger.",
  "storm_v", ("triad", "ANGELS", "SETH", "KINGS"), p=0.6)

# ── IV · THE COUNTDOWN ────────────────────────────────────────────────────────────────────────────
b("“And the LORD said, My spirit shall not always strive with man, for that he also is flesh: yet his days shall be an hundred and twenty years.”",
  ["clouds_v", "deluge_danby"],
  ("verse", "And the LORD said, My spirit shall not always strive with man, for that he also is flesh: yet his days shall be an hundred and twenty years.", "GENESIS 6:3"),
  say="And the Lord said: My spirit shall not always strive with man, for that he also is flesh. Yet his days shall be an hundred and twenty years.",
  ch="The 120-year countdown", p=0.6)
b("A hundred and twenty years. Some read it as a new limit on human life. And in fact, after the flood, lifespans start to fall, until *Moses* dies at exactly one hundred and twenty.",
  ["hourglass_v", "moses"], ("number", "120", "YEARS"))
b("But many others read it as a *countdown*. God announces the flood, and gives the world a hundred and twenty years to turn around.",
  ["ark_building", "storm_v"])
b("Peter will confirm this second reading. But first, verse 4.", "deluge_dore", p=0.5)

# ── V · THE FALLEN ONES ───────────────────────────────────────────────────────────────────────────
b("“There were giants in the earth in those days.”", "giants_engr",
  ("chapter", "IV", "THE FALLEN ONES"), ch="The Nephilim: the fallen ones", fx="whoosh")
b("The word “giants” is not in the Hebrew. It came from the Greek translation, *gigantes*, and the English simply followed it.",
  "codex_greek2")
b("The Hebrew word is *Nephilim*. And it most likely comes from the verb *naphal*: to fall.", "fallen_dore",
  ("word", "נְפִלִים", "Nephilim", "“the fallen ones”"),
  say="The Hebrew word is Nephilim. And it most likely comes from the verb, nah-fahl: to fall.", fx="hit")
b("The *fallen ones*. Or, as some translate it, the ones who fall upon others. *Attackers*.",
  ["fallen_bruegel", "battle_ancient"])
b("Then the text gives them a second name: “mighty men which were of old, men of renown.”", "giants_engr2",
  ("verse", "…the same became mighty men which were of old, men of renown.", "GENESIS 6:4"))
b("Mighty men is *gibborim*. It's the same word Genesis uses a few chapters later for *Nimrod*, “a mighty one in the earth,” the king behind Babel.",
  ["nimrod", "babel"], say="Mighty men is, ghee-bo-reem. It's the same word Genesis uses a few chapters later for Nimrod, a mighty one in the earth, the king behind Babel.")
b("And “men of renown,” in Hebrew, is literally “men of the *name*.”", "babel2",
  ("word", "אַנְשֵׁי הַשֵּׁם", "anshei ha-shem", "“men of the name”"))
b("At Babel, men will say: “let us make us a name.” And in the very next chapter, God tells Abraham: “I will make thy name great.”",
  ["babel", "abraham_stars"])
b("From the beginning, the question is the same: will you *make* a name for yourself, or *receive* one from God?",
  "clouds_v", p=0.6)
b("But verse 4 has one more phrase that causes trouble: “and also *after that*.”", "deluge_dore2")
b("If the flood wiped out everyone except Noah's family, how do the Nephilim show up *again*?", "deluge_aivazovsky", p=0.3)
b("Because they do. Once. In the book of Numbers, the twelve spies come back from Canaan and say:", "spies_grapes", p=0.15)
b("“there we saw the giants, the sons of Anak, which come of the giants: and we were in our own sight as grasshoppers.”",
  "spies_grapes2",
  ("verse", "…there we saw the giants, the sons of Anak, which come of the giants: and we were in our own sight as grasshoppers.", "NUMBERS 13:33"),
  p=0.5)
b("But read the verse right before it. The Bible calls that report “an *evil report*.” A slander.", "spies_grapes",
  ("verse", "And they brought up an evil report of the land…", "NUMBERS 13:32"))
b("The men who saw Nephilim were the same men who convinced Israel *not to trust God*.", "desert_v", p=0.4)
b("There were tall warriors in Canaan, yes: the Anakim, Og of Bashan with his iron bed, and later, *Goliath*.",
  ["goliath", "goliath2"])
b("And by the way: in the oldest Hebrew copy of Samuel ever found, among the Dead Sea Scrolls, Goliath is four cubits and a span. About *six foot nine*. Huge, but human.",
  ["qumran", "dss_scroll"], ("number", "6′9″", "4QSAMUEL · FOUR CUBITS AND A SPAN"))
b("And you? Which reading did you grow up with? Angels, Seth, or kings? Tell me in the *comments*. I read them all.",
  ["rebel_angels_floris", "seth_line", "king_gilgamesh"], ("triad", "ANGELS", "SETH", "KINGS"), p=0.6)

# ── VI · HOW THIS STORY GOT HIJACKED ──────────────────────────────────────────────────────────────
b("Because now comes the part where this story got *hijacked*.", "storm_v",
  ("chapter", "V", "HOW THIS STORY GOT HIJACKED"), ch="How the story got hijacked", fx="drop")
b("Search for Nephilim online, and you'll find photos of giant skeletons being dug up by archaeologists.",
  "excavation")
b("They're *fake*. The famous ones came out of a 2002 photo-editing contest. And the news story that goes with them never existed.",
  "rain_v", ("punch", "FAKE"), fx="hit")
b("You'll find people saying the Nephilim were *aliens*, or that their bloodlines still rule the world.",
  "sky_fall")
b("The text says none of that.", "bible_v", p=0.5)
b("And you'll hear that the Book of Enoch is a book the church *banned* and hid.", "enoch_ms")
b("Not true either. The Ethiopian church kept it in its Bible for centuries. Fragments of it were found among the *Dead Sea Scrolls*.",
  ["ethiopic_ms", "qumran"])
b("And the letter of Jude, in the New Testament, quotes it openly: “Enoch also, the seventh from Adam, prophesied of these.”",
  "jude",
  ("verse", "And Enoch also, the seventh from Adam, prophesied of these…", "JUDE 14"))
b("But quoting a book doesn't make every page of it Scripture. Paul quotes *Greek poets* in Athens. That doesn't make their poems the Bible.",
  "paul_athens")
b("The question isn't what the Book of Enoch says. It's what the *Bible* says. And the New Testament does say something.",
  "bible_v", p=0.6)

# ── VII · WHAT PETER AND JUDE KNEW ────────────────────────────────────────────────────────────────
b("Peter writes:", "peter", ("chapter", "VI", "WHAT PETER AND JUDE KNEW"), ch="What Peter and Jude knew", p=0.15)
b("“For if God spared not the angels that sinned, but cast them down to hell, and delivered them into chains of darkness…”",
  "fallen_dore",
  ("verse", "For if God spared not the angels that sinned, but cast them down to hell, and delivered them into chains of darkness…", "2 PETER 2:4"),
  p=0.5)
b("The word translated “hell” there appears nowhere else in the New Testament: *Tartarus*.", "tartarus_titans",
  ("word", "ταρταρώσας", "tartarōsas", "“cast into Tartarus”"))
b("In Greek stories, Tartarus was the deepest prison, where the rebels against heaven were *chained*.",
  ["tartarus_titans2", "embers_v"])
b("And in the very next verse, without changing the subject, Peter writes: “and spared not the old world, but saved *Noah*.”",
  "ark_hicks",
  ("verse", "And spared not the old world, but saved Noah…", "2 PETER 2:5"))
b("Jude says the same thing in more detail: “the angels which kept not their first estate, but left their own habitation.”",
  "fallen_floris2",
  ("verse", "And the angels which kept not their first estate, but left their own habitation…", "JUDE 6"))
b("And then he adds: “even as Sodom and Gomorrha… in like manner… going after strange flesh.”", "sodom",
  ("verse", "Even as Sodom and Gomorrha… in like manner… going after strange flesh…", "JUDE 7"),
  say="And then he adds: even as Sodom and Gomorrah, in like manner, going after strange flesh.")
b("*In like manner.* Like Sodom. A sin that crosses the boundary of the *flesh*.", "sodom2", p=0.5)
b("And in his first letter, Peter says that Christ “went and preached unto the spirits in prison;",
  "harrowing", p=0.1)
b("which sometime were disobedient, when once the longsuffering of God waited in the days of Noah, while the ark was a preparing.”",
  "ark_building",
  ("verse", "…the spirits in prison; which sometime were disobedient, when once the longsuffering of God waited in the days of Noah, while the ark was a preparing.", "1 PETER 3:19-20"),
  p=0.5)
b("*Spirits.* In prison. Disobedient in the days of Noah.", "embers_v", p=0.5)
b("And notice the phrase: “the longsuffering of God *waited*.” There are the hundred and twenty years. It wasn't a threat. It was *patience*.",
  ["clouds_v", "ark_building2"], p=0.6)

# ── VIII · THE ANSWER ─────────────────────────────────────────────────────────────────────────────
b("So, who were the sons of God?", "morning_stars", ("chapter", "VII", "THE ANSWER"), ch="The answer", fx="hit")
b("The oldest Jewish readers, the first Christians, and apparently Peter and Jude themselves, read it the same way:",
  ["codex_greek", "peter"], p=0.15)
b("rebellious heavenly beings who abandoned their place and crossed a line God had drawn.", "fallen_bruegel")
b("Many faithful Christians since Augustine read Seth's line. The rabbis read tyrant kings. The text leaves room for *humility*.",
  ["augustine", "rabbi"])
b("But all three readings agree on one thing. Genesis 6 is the story of someone *grabbing* what was never theirs to take.",
  "hand_reach")
b("Heaven grabbing at earth. The strong grabbing the weak. Men grabbing a *name*.",
  ["fallen_floris2", "battle_ancient", "babel"], p=0.4)
b("And the result is verse 5: “GOD saw that the wickedness of man was great in the earth, and that every imagination of the thoughts of his heart was only evil continually.”",
  ["deluge_martin_eve", "battle_ancient"],
  ("verse", "And GOD saw that the wickedness of man was great in the earth, and that every imagination of the thoughts of his heart was only evil continually.", "GENESIS 6:5"),
  say="And the result is verse 5: God saw that the wickedness of man was great in the earth, and that every imagination of the thoughts of his heart was only evil continually.",
  p=0.6)
b("And then verse 6. The word we planted at the beginning.", "candle_v", p=0.3, fx="drop")
b("“And it repented the LORD that he had made man on the earth, and it grieved him at his heart.”",
  "ancient_days",
  ("verse", "And it repented the LORD that he had made man on the earth, and it grieved him at his heart.", "GENESIS 6:6"),
  say="And it repented the Lord that he had made man on the earth, and it grieved him at his heart.", p=0.6)
b("*Grieved.* Atsav. The same root as Lamech's toil. The same root as the curse in Eden.", "expulsion",
  ("word", "וַיִּתְעַצֵּב", "vayit'atsev", "“and it grieved him”"),
  say="Grieved. Ah-tsahv. The same root as Lamech's toil. The same root as the curse in Eden.")
b("The pain that man felt in the ground, God now feels in *His heart*.", "field_v", p=0.5)
b("Before the flood is a judgment, it is a *grief*.", "rain_v", p=1.0, fx="heart")
b("And then, in the middle of all that darkness, one sentence:", "sea_v", p=0.2)
b("“But Noah found grace in the eyes of the LORD.”", "noah_portrait",
  ("verse", "But Noah found grace in the eyes of the LORD.", "GENESIS 6:8"),
  say="But Noah found grace in the eyes of the Lord.", p=0.8, fx="bell")
b("It's the first time the word *grace* appears in the Bible.", "sky_rays_v")
b("And look at the Hebrew. Noah is *Noach*: N, Ch. Grace is *chen*: Ch, N. The same two letters, reversed.",
  "torah_scroll", ("letters", "נֹחַ", "חֵן", "NOACH · CHEN"),
  say="And look at the Hebrew. Noah is, No-akh: N, kh. Grace is, khen: kh, N. The same two letters, reversed.", p=0.4)
b("Noah's name, read in a mirror, is *grace*.", "sky_rays_v", p=0.8)
b("And remember the nine hundred sixty-nine?", "methuselah2", ("number", "969", ""), fx="hit")
b("Methuselah fathered Lamech at 187. Lamech fathered Noah at 182. And the flood came when Noah was 600.",
  ["genealogy_ms2", "deluge_danby"], ("math", "187 + 182 + 600", ""),
  say="Methuselah fathered Lamech at a hundred eighty-seven. Lamech fathered Noah at a hundred eighty-two. And the flood came when Noah was six hundred.")
b("Add them up, and you get nine hundred sixty-nine.", "methuselah", ("math", "187 + 182 + 600", "= 969"), p=0.4)
b("Methuselah died in the very year of the *flood*.", "deluge_aivazovsky", p=0.5, fx="hit")
b("Some say his name means “when he dies, it will be sent.” The Hebrew is debated. But you don't need the name. The *math* says it.",
  "methuselah2")
b("The longest life in the Bible was the length of God's *patience*. As long as that old man was breathing, the rain held back.",
  ["hourglass_v", "rain_v"], p=1.0)

# ── IX · HEAVEN CAME DOWN AGAIN ───────────────────────────────────────────────────────────────────
b("And this is where Genesis 6 points to *Jesus*.", "nativity",
  ("chapter", "VIII", "HEAVEN CAME DOWN AGAIN"), ch="Heaven came down again", fx="rise")
b("In Genesis 6, beings from heaven came down and took human flesh that wasn't theirs to take. And they brought corruption, violence, and a flood.",
  ["fallen_floris2", "deluge_martin"])
b("Thousands of years later, heaven came down *again*.", "nativity_night", p=0.5)
b("The true Son of God. Not *a* son of God. *The* Son.", "nativity", p=0.3)
b("And He took on flesh the right way: “made of a woman,” as Paul says. The promised seed of Eve.",
  "nativity_night",
  ("verse", "God sent forth his Son, made of a woman…", "GALATIANS 4:4"))
b("Hebrews says it with surgical precision:", "bible_v", p=0.15)
b("“For verily he took not on him the nature of angels; but he took on him the seed of Abraham.”",
  "crucifixion",
  ("verse", "For verily he took not on him the nature of angels; but he took on him the seed of Abraham.", "HEBREWS 2:16"),
  p=0.7, fx="bell")
b("The rebels took flesh to *corrupt* it. Jesus took flesh to *redeem* it.", "crucifixion2", p=0.8)
b("And remember the spirits in prison? Peter says that after the cross, Christ went and *proclaimed* to them.",
  "harrowing")
b("Not a second chance. A herald's announcement. And he finishes: “angels and authorities and powers being made subject unto him.”",
  "harrowing2",
  ("verse", "…angels and authorities and powers being made subject unto him.", "1 PETER 3:22"), p=0.5)
b("One more detail. In Matthew 16, Jesus takes His disciples to Caesarea Philippi, at the foot of *Mount Hermon*. The mountain where the Book of Enoch says the rebellion began.",
  ["hermon", "banias"])
b("There, next to a cave the pagans linked to the underworld, Jesus says:", "banias2", p=0.15)
b("“upon this rock I will build my church; and the gates of hell shall not prevail against it.”",
  "keys_perugino",
  ("verse", "…upon this rock I will build my church; and the gates of hell shall not prevail against it.", "MATTHEW 16:18"),
  p=0.6, fx="hit")
b("At the foot of the mountain of the fallen ones, He announces who *wins*.", "hermon2", p=1.0)

# ── CLOSE ─────────────────────────────────────────────────────────────────────────────────────────
b("So, what's left?", "candle_v", ("chapter", "IX", "WHAT IS LEFT"), ch="What Genesis 6 is really about", p=0.4)
b("The question of this video has an answer. The sons of God were most likely rebels from heaven, and the Nephilim were the violence they left behind.",
  ["fallen_bruegel", "giants_engr"])
b("But when Jesus spoke about the days of Noah, He didn't mention giants. Or angels.", "jesus_teaching", p=0.3)
b("He said: “they were eating and drinking, marrying and giving in marriage, until the day that Noe entered into the ark, and knew not until the flood came.”",
  ["wedding_feast", "ark_hicks"],
  ("verse", "…they were eating and drinking, marrying and giving in marriage, until the day that Noe entered into the ark, and knew not until the flood came…", "MATTHEW 24:38-39"),
  say="He said: they were eating and drinking, marrying and giving in marriage, until the day that Noah entered into the ark, and knew not until the flood came.",
  p=0.6)
b("The danger of Noah's days wasn't that they were *strange*. It was that they felt *normal*.", "city_night_v", p=0.8)
b("The point of Genesis 6 was never the giants. The point is the sentence that interrupts the chapter:", "deluge_dore2", p=0.2)
b("*But Noah found grace.*", "sky_rays_v", ("punch", "BUT NOAH FOUND GRACE"), p=0.6, fx="bell")
b("And that same grace still has a *door* open.", "ark_door", p=0.8)
b("Here's the invitation. This week, open Genesis 6 and read verses 1 to 8 in one sitting. Then read 1 Peter 3, verses 18 to 22. And finish in Hebrews 2, verse 16.",
  ["bible_v", "candle_v"], ("challenge", ["Genesis 6:1-8", "1 Peter 3:18-22", "Hebrews 2:16"]),
  say="Here's the invitation. This week, open Genesis 6 and read verses 1 to 8 in one sitting. Then read First Peter 3, verses 18 to 22. And finish in Hebrews 2, verse 16.")
b("Count how many times *heaven comes down*.", "sky_rays_v", p=0.4)
b("If you're taking that challenge, comment “I'm in.”", "bible_v2", ("punch", "COMMENT “I'M IN”"), p=0.3)
b("And if this study helped you, *subscribe*, turn on notifications, and keep your Bible open.",
  ["covenant", "rainbow_v"], ("subscribe",), p=2.0, fx="bell")
