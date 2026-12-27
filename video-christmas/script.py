"""The Birthday That Split Time: from Isaiah to the manger, from the manger to the cross, and why it is 2026.
English documentary script (KJV quotes), Christmas special, 30+ minutes.

THESIS   The number you write every day counts from a birth, and the monk who chose it (Dionysius Exiguus, AD 525)
         said why: so that "the beginning of our hope" would be known, and "the passion of our Redeemer" would
         "shine forth more clearly". The calendar points at a cradle AND a cross. Isaiah had seen both 700 years before.
EMOTION  Christmas can feel empty, or like a party for other people. The child came for the ones who can't wash it off.
CURIOSITY Two emperors tried to own time. In 9 BC the province of Asia moved its new year to the birthday of Augustus
         and called him "savior" and "good tidings" (Priene inscription), the angel's words in Luke 2:10-11.
         Diocletian's reign was a year count; he had burned the Scriptures (AD 303); the monk erased his name from the count.

Each beat: t caption/narration (*word* = gold) | say spoken override | v visual keys | card overlay | p pause |
           fx sound cue | ch YouTube chapter | y year on the golden time line (negative = BC; None keeps the last)
Keys: "ai_" = AI scene of this video, "f_"/"k_"/"m_"/"b_" = silent film (public domain in the US, <= 3 s), "*_v" = footage.
"""

TITLE = "The Birthday That Split Time"

B = []


def b(t, v, card=None, p=0.35, say=None, fx=None, ch=None, y=None):
    B.append(dict(t=t, v=v if isinstance(v, list) else [v], card=card, p=p, say=say, fx=fx, ch=ch, y=y))


# ── COLD OPEN ─────────────────────────────────────────────────────────────────────────────────────
b("Every day of your life, you write down a number. And you almost never ask where it came *from*.", ["write_v", "calendar_v"], p=0.4, fx="hit")
b("It's on your phone. It's on your birth certificate. One day it will be on your *grave*.", ["phone_v", "cemetery_v"], p=0.4)
b("Two thousand and twenty-*six*.", "dark_v", ("bigyear", "2026"), p=0.6, fx="rise", say="Two thousand and twenty six.", y=2026)
b("Two thousand and twenty-six years… since *what*?", "ai_bethlehem", ("punch", "SINCE WHAT?"), p=0.9, fx="hit", say="Two thousand and twenty six years, since what?")
b("There was a time when the church's own calendar counted from the reign of an emperor. A man who burned Bibles, and killed the people who *read* them.",
  ["diocletian", "ai_burning", "ai_burning_fire"], y=303)
b("Then a monk in Rome picked up his pen. He looked at the emperor's name at the top of the calendar… and refused to *write* it.",
  ["ai_monk", "ai_monk_hand"], p=0.5, fx="drop", y=525)
b("He started the count again. From a *baby*.", ["ai_manger", "ai_baby_hand"], p=0.7, fx="bell", y=0)
b("We still have the letter where he explains why. And he gives two reasons. One of them is a *birth*.", ["ai_monk_face", "greek_ms"], p=0.3)
b("The other one, most people who write the date every morning have never *heard*. We'll open that letter before the end.", ["city_night_v", "ai_monk_hand"], p=0.5)
b("Because this story doesn't begin in a manger. It begins seven hundred years earlier, with a man who saw it all, and *wrote it down*.",
  ["ai_isaiah_star", "ai_isaiah_write"], y=-700)
b("The birth. The wounds. Even the *grave*.", ["ai_birth", "ai_thorns", "ai_linen"], p=0.6)
b("And if this time of year feels heavy, if there's an empty chair, or something you can't forgive yourself for… stay. This one was written for *you*.",
  ["ai_alone", "window_snow_v"], p=0.286)
b("This is the story of the birthday that split *time*.", "ai_bethlehem", ("title", "THE BIRTHDAY|THAT SPLIT TIME", "FROM ISAIAH TO THE EMPTY TOMB"), p=1.8, fx="rise", y=0)

# ── I · THE PROMISE ───────────────────────────────────────────────────────────────────────────────
b("To understand Christmas, you have to go back to the first bad *day*.", ["paradise", "expulsion"], ("chapter", "I", "THE PROMISE"), ch="The promise in the garden", y=-2000)
b("A garden. A man and a woman, hiding behind trees from the only One who ever loved them *perfectly*.", ["dore_fall", "eden_cole"], p=0.4)
b("They've broken the world. And death has just walked *in*.", ["expulsion_dark", "cain_abel"], p=0.5, fx="hit")
b("But before God sends them out, He turns to the serpent, and He makes a *promise*.", ["cranach_eden", "blake_eden"])
b("Someone is coming. Born of the woman. He will crush your head. And it will cost Him a *wound*.", "expulsion",
  ("verse", "…it shall bruise thy head, and thou shalt bruise his heel.", "GENESIS 3:15"), p=0.7)
b("That's the first Christmas verse in the Bible. And there's already *blood* in it.", "dark_v", ("ref", "GENESIS 3:15"), p=0.7, fx="heart")
b("From that day on, the promise gets *closer*. Like a light coming down a long road.", ["stars_v", "desert_v"], y=-2000)
b("First, a family. God tells an old man with no children to count the *stars*.", ["abraham_stars", "night_sky"], ("ref", "GENESIS 15:5"), y=-2000)
b("“In thy seed shall all the *nations* of the earth be blessed.”", "abraham_angels", ("verse", "And in thy seed shall all the nations of the earth be blessed…", "GENESIS 22:18"), p=0.4)
b("And when that old man climbs a mountain with his son, and the boy asks where the lamb is, Abraham says something bigger than he *knows*.",
  ["isaac_paint", "isaac_rembr"])
b("“God will provide *himself* a lamb.”", "isaac_close", ("verse", "My son, God will provide himself a lamb for a burnt offering…", "GENESIS 22:8"), p=0.8, fx="bell")
b("Then, a night in Egypt. Death is going from house to house. And the only thing that stops it is the blood of a lamb, on the *wood* of a door.",
  ["passover_door", "passover_paint"], ("verse", "…and when I see the blood, I will pass over you…", "EXODUS 12:13"), p=0.6, fx="heart", y=-1400)
b("A lamb. Blood. Wood. Remember those three *words*.", "candle_v", ("triad", "LAMB", "BLOOD", "WOOD"), p=0.7)
b("Then, a throne. God tells David that one of his sons will reign, and that this time it won't *end*.", ["david_head", "david_play"],
  ("verse", "…thy throne shall be established for ever.", "2 SAMUEL 7:16"), y=-1000)
b("And then, a town. Not the capital. A place so small it almost didn't make the *map*.", ["bethlehem_old", "map_judea"],
  ("verse", "But thou, Bethlehem Ephratah, though thou be little among the thousands of Judah, yet out of thee shall he come forth unto me that is to be ruler in Israel…", "MICAH 5:2"),
  say="And then, a town. Not the capital. A place so small it almost didn't make the map.", p=0.5, y=-700)
b("A woman's child. A lamb. A king. A village. Hundreds of years apart. And none of the writers could see the whole *picture*.",
  ["scribe", "torah_scroll", "ai_isaiah_star"])
b("And David, a thousand years before the cross, had written a song that begins with a scream. “They pierced my hands and my *feet*.”", ["david_play", "torah_macro"],
  ("verse", "…they pierced my hands and my feet.", "PSALM 22:16"), p=0.6, y=-1000)
b("One of them came *closer* than anyone.", "ai_isaiah_star", p=0.8, fx="drop")

# ── II · ISAIAH ───────────────────────────────────────────────────────────────────────────────────
b("Jerusalem, about seven hundred years before Christ. His name is *Isaiah*. In Hebrew, it means “the LORD saves.”", ["jerusalem_old", "dore_isaiah"],
  ("chapter", "II", "THE MAN WHO SAW IT"), ch="Isaiah, the man who saw it", y=-740)
b("One day in the temple he sees God on a throne, high and lifted up. And he doesn't feel special. He feels *dirty*.", ["isaiah_vision", "isaiah_lips"],
  ("verse", "Woe is me! for I am undone; because I am a man of unclean lips…", "ISAIAH 6:5"), p=0.5)
b("Then one of the seraphim touches his mouth with fire from the altar, and tells him his sin is *gone*. And God asks a question.", ["isaiah_coal", "embers_v"])
b("“Whom shall I send?” And Isaiah says, “Here am I; *send* me.”", "dore_isaiah", ("verse", "Whom shall I send, and who will go for us? Then said I, Here am I; send me.", "ISAIAH 6:8"), p=0.5, fx="bell")
b("Keep that in mind. The man who told the world about Jesus was a man who had been *forgiven* first.", "ai_isaiah_write", p=0.5)
b("Now, the king in those days was called Ahaz. Two armies were coming for him, and he was *terrified*.", ["assyrian", "army_engr"], say="Now, the king in those days was called Ay-haz. Two armies were coming for him, and he was terrified.")
b("God offers him a sign. Any sign he wants. And the king is too religious, or too scared, to *ask*.", ["ahaz_king", "ai_isaiah_star"], ("ref", "ISAIAH 7:10-12"))
b("So Isaiah says: then the Lord will choose the sign *Himself*.", "ai_isaiah_write", p=0.4, fx="drop")
b("“Behold, a *virgin* shall conceive, and bear a son, and shall call his name Immanuel.”", "isaiah_scroll",
  ("verse", "Behold, a virgin shall conceive, and bear a son, and shall call his name Immanuel.", "ISAIAH 7:14"), p=0.9, fx="hit")
b("Immanuel. God… *with us*.", "ai_isaiah_star", ("word", "עִמָּנוּ אֵל", "immanu el", "GOD WITH US"), p=0.9, say="Immanuel. God, with us.")
b("The king got a sign for his own day. But that sentence was too big for one king. The Hebrew word means a young, unmarried *woman*.", ["heb_bible", "scribe"], ("word", "עַלְמָה", "almah", "YOUNG WOMAN"))
b("And when Jewish scholars put it into Greek, long before Mary was born, they chose a word with no way *around* it. Parthenos. Virgin.",
  "greek_ms2", ("word", "παρθένος", "parthenos", "VIRGIN"), p=0.6,
  say="And when Jewish scholars put it into Greek, long before Mary was born, they chose a word with no way around it. Par-thenn-oss. Virgin.")
b("Then Isaiah looks further. And he sees people who live in the *dark*.", ["harbor_night", "candle_v"], ("verse", "The people that walked in darkness have seen a great light…", "ISAIAH 9:2"), p=0.4)
b("“For unto us a child is *born*, unto us a son is given.”", "nativity_latour", ("verse", "For unto us a child is born, unto us a son is given: and the government shall be upon his shoulder…", "ISAIAH 9:6"), p=0.4, fx="bell")
b("And listen to the names. For a *child*.", "ai_baby_hand", p=0.3)
b("Wonderful. Counsellor. The mighty *God*. The everlasting Father. The Prince of Peace.", ["ai_birth", "ai_bethlehem"],
  ("verse", "…and his name shall be called Wonderful, Counsellor, The mighty God, The everlasting Father, The Prince of Peace.", "ISAIAH 9:6"), p=0.8, fx="rise")
b("No one in Israel talked like that about a baby. You don't call a king “mighty God.” Not in *Israel*.", ["rabbi", "torah_macro"], p=0.4)
b("But then Isaiah writes a page nobody wanted at a party. The same child, grown up. And no one can look at His *face*.", ["ai_isaiah_write", "ecce_homo"], p=0.4, fx="drop")
b("“He is despised and rejected of men; a man of *sorrows*, and acquainted with grief.”", "man_sorrows",
  ("verse", "He is despised and rejected of men; a man of sorrows, and acquainted with grief…", "ISAIAH 53:3"), p=0.8)
b("And he tells you *why*.", "dark_v", p=0.4)
b("“All we like sheep have gone astray… and the LORD hath laid on him the iniquity of us *all*.”", "sheep_v",
  ("verse", "All we like sheep have gone astray; we have turned every one to his own way; and the LORD hath laid on him the iniquity of us all.", "ISAIAH 53:6"), p=0.6,
  say="All we like sheep have gone astray; and the Lord hath laid on him the iniquity of us all.")
b("“He was wounded for our transgressions, he was *bruised* for our iniquities.”", "isaiah_scroll2",
  ("verse", "But he was wounded for our transgressions, he was bruised for our iniquities: the chastisement of our peace was upon him; and with his stripes we are healed.", "ISAIAH 53:5"), p=1.0, fx="heart")
b("Look at the little words. He… *our*. He… *our*. He… *we*. Somebody is trading places with somebody.", "isaiah_scroll2", ("pair", "HE", "wounded, bruised, striped", "WE", "healed"), p=0.8,
  say="Look at the little words. He, our. He, our. He, we. Somebody is trading places with somebody.")
b("Isaiah doesn't call Him a victim. He calls Him a *lamb*. And seven centuries later, the lamb would walk in through the front door of Jerusalem, on purpose.", ["lamb_paint", "jerusalem_old"],
  ("verse", "…he is brought as a lamb to the slaughter…", "ISAIAH 53:7"), p=0.8)
b("Some people used to say Christians must have written that *later*. It sounds too much like Friday.", ["library_v", "latin_bible"], y=1947)
b("Then, in nineteen forty-seven, shepherds near the Dead Sea found clay jars in a cave. And with them, the whole book of *Isaiah*.", ["qumran", "dss_rolled"], y=1947,
  say="Then, in nineteen forty seven, shepherds near the Dead Sea found clay jars in a cave. And with them, the whole book of Isaiah.")
b("Twenty-four feet of leather. Copied around a hundred years *before* Jesus was born. And the page is there. The wounds. The stripes. The lamb.",
  ["isaiah_scroll", "isaiah_scroll2"], ("bigyear", "100 BC"), p=0.8, fx="hit", y=-100)
b("Nobody added it after the cross. It was sitting in the dark, *waiting* for Him.", "isaiah_scroll2", p=1.0)

# ── III · TWO EMPERORS ────────────────────────────────────────────────────────────────────────────
b("After the last prophet, the Bible goes *quiet*. About four hundred years.", ["desert_v", "malachi"], ("chapter", "III", "THE SILENCE, AND A STONE"), ch="400 years of silence", y=-430)
b("Empires come and go. Persia. Greece. *Rome*. Grandparents die still waiting, and teach their grandchildren to wait.", ["ruins", "old_man", "old_man2"], y=-200)
b("And then a man appears who really does change the world. Gaius Octavius. You know him as Caesar *Augustus*.", ["augustus", "augustus_face"], y=-9,
  say="And then a man appears who really does change the world. Guy-us Octavius. You know him as Caesar Augustus.")
b("He ended a hundred years of civil war. People were so grateful that in one part of the empire they did something *incredible*.", ["rome_forum", "augustus"])
b("They moved the *calendar*.", "ai_bethlehem", ("punch", "THEY MOVED THE CALENDAR"), p=0.6, fx="hit")
b("The year is nine B.C. The province of Asia decides that from now on, every year will begin on the emperor's *birthday*.", ["priene", "map_asia"], ("bigyear", "9 BC"), y=-9,
  say="The year is nine B C. The province of Asia decides that from now on, every year will begin on the emperor's birthday.")
b("They carved the reason in stone, and part of that stone still exists. It calls Augustus a *savior*.", "priene", p=0.3)
b("And it says that the birthday of this “god” was the beginning of the good *tidings* for the world.", "priene",
  ("quote", "…the birthday of the god Augustus was the beginning of the good tidings for the world…", "PRIENE INSCRIPTION, 9 BC"), p=0.7, fx="bell")
b("A savior. Good tidings. A birthday that starts the world *over*.", "augustus_face", ("triad", "SAVIOR", "GOOD TIDINGS", "A BIRTHDAY"), p=0.5)
b("Right words. Wrong *baby*.", "dark_v", ("punch", "WRONG BABY"), p=1.1, fx="drop")
b("Because just a few years later, that same Augustus gives an order. A census. He wants to count his *subjects*.", ["census_brueghel", "roman_soldiers"],
  ("verse", "And it came to pass in those days, that there went out a decree from Caesar Augustus, that all the world should be taxed.", "LUKE 2:1"), y=-5)
b("And without knowing it, the most powerful man alive has just moved a carpenter and a pregnant girl… to the town Micah *named*.", ["ai_road", "map_judea"], p=0.9)
b("The Bible has a line for that *moment*.", "ai_bethlehem", p=0.3)
b("“But when the *fulness* of the time was come, God sent forth his Son, made of a woman.”", "stars_v",
  ("verse", "But when the fulness of the time was come, God sent forth his Son, made of a woman…", "GALATIANS 4:4"), p=0.8, fx="bell")

# ── IV · MARY ─────────────────────────────────────────────────────────────────────────────────────
b("But go back nine *months*.", "ai_mary_light", ("chapter", "IV", "THE GIRL WHO SAID YES"), ch="Mary: the girl who said yes", p=0.4, y=-6)
b("Nazareth. A village nobody visits on purpose. A young woman, engaged to a carpenter. Her name is *Mary*.", ["naz_well", "ai_mary_light", "naz_street"])
b("And the angel Gabriel walks into her ordinary *afternoon*.", ["annun_tanner", "annun_bott"], p=0.4, fx="rise")
b("“Hail, thou that art highly *favoured*, the Lord is with thee.”", "annun_tanner", ("verse", "Hail, thou that art highly favoured, the Lord is with thee: blessed art thou among women.", "LUKE 1:28"), p=0.4)
b("He tells her she'll have a son. That His kingdom will have no end. And she asks the most honest question in the Bible: *how*?", ["ai_mary_face", "annun_bott"],
  ("verse", "How shall this be, seeing I know not a man?", "LUKE 1:34"))
b("“The Holy Ghost shall come upon thee, and the power of the *Highest* shall overshadow thee.”", "sky_rays_v",
  ("verse", "The Holy Ghost shall come upon thee, and the power of the Highest shall overshadow thee…", "LUKE 1:35"), p=0.5)
b("Isaiah's sentence had been waiting for seven centuries. And it had just found its *girl*.", ["isaiah_scroll", "ai_mary_face"], p=0.5)
b("But stop there. Because we put this scene on Christmas cards, and we forget what it *cost*.", "annun_quiet", p=0.3)
b("She's engaged. She's pregnant. And the father isn't Joseph. In that world, a girl could lose her marriage, her family, even her *life*.", ["naz_street", "ai_mary_face"], ("ref", "DEUTERONOMY 22:23-24"), fx="heart")
b("The angel doesn't promise her it will be easy. He doesn't tell her about the *cross*. He just waits.", "ai_mary_light", p=0.7)
b("And heaven holds its breath, for the answer of a girl from *nowhere*.", "stars_v", p=1.0, fx="drop")
b("“Behold the handmaid of the Lord; be it unto me according to thy *word*.”", "ai_mary_face", ("verse", "Behold the handmaid of the Lord; be it unto me according to thy word.", "LUKE 1:38"), p=1.0, fx="bell")
b("In the first garden, a woman listened to a serpent, and death came in. In Nazareth, a woman listened to God, and life came *in*.", ["dore_fall", "annun_bott"],
  ("pair", "EDEN", "Death came in", "NAZARETH", "Life came in"), p=0.6)
b("Then there's Joseph. He loves her. And he's sure she has *betrayed* him.", ["ai_joseph", "tissot_joseph"], p=0.3)
b("He could have made her a public example. Instead, he decides to let her go quietly. He'd rather be hurt than be *cruel*.", "ai_joseph", ("ref", "MATTHEW 1:19"), p=0.4)
b("And that night, in a dream, an angel gives him the *name*.", ["joseph_dream", "night_sky"], p=0.3)
b("“Thou shalt call his name JESUS: for he shall *save* his people from their sins.”", "joseph_dream",
  ("verse", "And she shall bring forth a son, and thou shalt call his name JESUS: for he shall save his people from their sins.", "MATTHEW 1:21"), p=0.8, fx="rise")
b("Read that again. Not from Rome. Not from taxes. From their *sins*.", "dark_v", ("punch", "FROM THEIR SINS"), p=0.7, fx="hit")
b("Before He had a crib, He had a *mission*.", "ai_joseph", p=0.9)

# ── V · THE NIGHT ─────────────────────────────────────────────────────────────────────────────────
b("About ninety miles. On foot, maybe with a donkey. At the end of a *pregnancy*.", ["ai_road", "flight_road", "judea_hills"], ("chapter", "V", "THE NIGHT"), ch="The night in Bethlehem", y=-5)
b("The town that was waiting for a king is *full*. And nobody knows He's at the door.", ["ai_door", "census_brueghel"], p=0.5)
b("God is coming into the world He made. And there's no *room*.", ["ai_door", "ai_door"], ("verse", "…because there was no room for them in the inn.", "LUKE 2:7"), p=0.9, fx="drop")
b("So it happens where the animals eat. No crowd. No doctor. A girl, a carpenter, and a *lamp*.", ["ai_birth", "nativity_latour"], p=0.6)
b("And then, a *cry*.", "dark_v", p=1.6, fx="cry", y=0)
b("The One who put the stars where they are… is *cold*.", ["ai_birth", "stars_v"], p=0.6, say="The One who put the stars where they are, is cold.")
b("The Word that said “Let there be light” can't say *anything*. He can only cry.", ["ai_baby_hand", "nativity_light"], p=0.6)
b("“And the Word was made *flesh*, and dwelt among us.”", "nativity_paint", ("verse", "And the Word was made flesh, and dwelt among us…", "JOHN 1:14"), p=0.6, fx="bell")
b("Look at that hand. It closes around His mother's finger, the way every baby's hand *does*.", "ai_baby_hand", p=0.6)
b("Remember that *hand*.", "ai_baby_hand", p=1.1, fx="heart")
b("She wraps Him in strips of cloth, and lays Him in a *manger*. A feeding trough. Probably cut out of stone.", ["ai_manger", "nativity_light"],
  ("verse", "And she brought forth her firstborn son, and wrapped him in swaddling clothes, and laid him in a manger…", "LUKE 2:7"), p=0.6)
b("Cloth. Stone. A place that belonged to somebody *else*. Remember that, too.", "ai_manger", ("triad", "CLOTH", "STONE", "BORROWED"), p=0.8)
b("And who gets the news first? Not the emperor. Not the priests. Men who work the night shift, and *smell* like it.", ["ai_shepherds", "shep_print"], p=0.3)
b("“Fear not: for, behold, I bring you good *tidings* of great joy, which shall be to all people.”", ["shep_angel", "ai_shepherds"],
  ("verse", "Fear not: for, behold, I bring you good tidings of great joy, which shall be to all people.", "LUKE 2:10"), p=0.4, fx="choir")
b("“For unto you is born this day in the city of David a *Saviour*, which is Christ the Lord.”", "shep_angel",
  ("verse", "For unto you is born this day in the city of David a Saviour, which is Christ the Lord.", "LUKE 2:11"), p=0.7)
b("Good tidings. A Savior. A *birthday*. Do you hear it?", ["priene", "ai_shepherds"], p=0.5)
b("Those are the emperor's words. The words on the *stone*. And heaven has just taken them back.", "priene",
  ("pair", "PRIENE, 9 BC", "“…a savior… the beginning of the good tidings…”", "LUKE 2:10-11", "“…good tidings of great joy… a Saviour, which is Christ the Lord.”"), p=1.0, fx="hit")
b("Then the sky *opens*.", "angels_host", ("verse", "Glory to God in the highest, and on earth peace, good will toward men.", "LUKE 2:14"), p=1.6, fx="choir")
b("And far to the east, men who read the stars see one they've never seen before. They load their camels, and they *go*.", ["ai_magi", "magi_print", "magi_star"], ("verse", "…we have seen his star in the east, and are come to worship him.", "MATTHEW 2:2"))
b("They bring gold, for a king. Frankincense, for God. And *myrrh*.", ["magi_paint", "gold_v", "magi_gift"], ("verse", "…they presented unto him gifts; gold, and frankincense, and myrrh.", "MATTHEW 2:11"), p=0.5)
b("Myrrh is what you put on the *dead*.", "magi_gift", p=1.1, fx="drop")
b("Imagine it. A mother opens a gift for her baby, and it smells like a *funeral*.", ["ai_mary_face", "magi_paint"], p=0.7)
b("And in Jerusalem, a king named Herod hears that a king has been born. He doesn't bring a gift. He sends *soldiers*.", ["herod_magi", "roman_soldiers"], ("ref", "MATTHEW 2:16"), p=0.5, fx="heart")
b("He was days old in this world, and the world was already trying to *kill* Him. Joseph wakes up in the dark, takes them both, and runs to Egypt.", ["flight_road", "flight_paint", "flight_egypt"], ("ref", "MATTHEW 2:13-14"), p=0.8)
b("An old man in the temple had already told her. He took the child in his arms, and then he looked at *her*.", ["simeon", "hayez_temple"], p=0.3)
b("“Yea, a *sword* shall pierce through thy own soul also.”", "simeon", ("verse", "Yea, a sword shall pierce through thy own soul also…", "LUKE 2:35"), p=1.1, fx="heart")

# ── VI · WHAT DAY WAS IT? ─────────────────────────────────────────────────────────────────────────
b("So what day *was* it?", "calendar_v", ("chapter", "VI", "WHAT DAY WAS IT?"), ch="Was Jesus born on December 25?", p=0.6, y=0)
b("Here's the honest answer. The Bible doesn't *say*. No day. No month.", ["bible_v", "sinaiticus"], p=0.4)
b("The oldest clear record we have of December twenty-fifth is a Roman calendar, from the year three hundred and fifty-*four*.", "chrono354", ("bigyear", "AD 354"), y=354,
  say="The oldest clear record we have of December twenty fifth is a Roman calendar, from the year three hundred and fifty four.")
b("Before that, Christians guessed. Some said spring. Some said January. And for a long time, many didn't celebrate it at *all*.", ["catacomb", "candle_v"], p=0.4)
b("And even the year is a little off. King Herod was still alive when Jesus was born, and most historians say Herod died in four B.C.", ["herod", "jerusalem_old", "herod_magi"], y=-4,
  say="And even the year is a little off. King Herod was still alive when Jesus was born, and most historians say Herod died in four B C.")
b("So the monk missed by a few *years*. Which means Jesus was probably born before… Christ.", ["ai_monk", "ai_monk_hand"], p=0.6, say="So the monk missed by a few years. Which means Jesus was probably born, before Christ.")
b("Does that shake your faith? It shouldn't. If God wanted you to have the date, He would have *given* it to you.", ["ai_bethlehem", "bible_v"], p=0.4)
b("He left out the day. And He wrote down the *reason*.", "bible_v", ("verse", "…Christ Jesus came into the world to save sinners; of whom I am chief.", "1 TIMOTHY 1:15"), p=0.8, fx="bell")
b("The date is a guess. The birth is *not*.", "ai_manger", ("punch", "THE BIRTH IS NOT A GUESS"), p=0.7, fx="hit")
b("And look what that night did to the *world*.", "earth_v", p=0.4, fx="rise", y=1000)
b("People began to count from Him. First a few monks. Then an English monk named Bede wrote a whole history that way. And then, century by century, *kingdoms*.", ["old_letter", "ai_monk"], p=0.5, y=731,
  say="People began to count from Him. First a few monks. Then an English monk named Beed wrote a whole history that way. And then, century by century, kingdoms.")
b("There are other calendars. The Jewish year. The Islamic year. The Chinese year. People love them, and *keep* them.", ["calendar_old", "city_night_v"], p=0.3)
b("But when nations sign a treaty, when a plane takes off, when money crosses an ocean, almost everyone on earth writes the same *number*.", ["plane_v", "city_day_v", "write_v"], y=2026)
b("Some changed the letters. They took out “Before Christ,” and wrote “Before the Common *Era*.”", "calendar_old", p=0.3)
b("They changed the letters. They couldn't change the *number*.", "dark_v", ("bigyear", "2026"), p=0.9, fx="hit", say="They changed the letters. They couldn't change the number.")
b("Try to say when Julius Caesar died without mentioning Jesus. You can't. Forty-four years *before* Him.", ["caesar_death", "rome_forum"], ("bigyear", "44 BC"), p=0.7, y=-44)
b("Even the people who came first are measured by how long they had to wait for *Him*.", ["ruins", "stars_v"], p=0.8)
b("In nineteen fourteen, in the middle of a world war, men on both sides climbed out of the trenches on Christmas, and shook hands with the people they'd been *shooting* at.",
  ["truce1914", "truce_drawing"], ("bigyear", "1914"), p=0.7, y=1914)
b("One birthday did that. A baby born in a stable, two thousand years *before* them.", ["truce1914", "ai_birth"], p=0.6)
b("But a birthday doesn't split time. Millions of babies were born under Augustus. So what did this one *do*?", ["census_brueghel", "ai_bethlehem"], p=1.0, fx="drop", y=0)

# ── VII · THE LIFE ────────────────────────────────────────────────────────────────────────────────
b("For thirty years, almost *nothing*. A workshop. Sawdust. A mother who keeps it all in her heart.", ["m_work1", "joseph_shop", "ai_mary_face"], ("chapter", "VII", "THE LAMB"), ch="The Lamb of God", y=30)
b("Then one day He puts down His tools, and walks to a *river*.", ["m_work3", "jordan_v"], p=0.3)
b("And John the Baptist sees Him in the crowd. He could have said teacher. He could have said king. He says *lamb*.", ["john_points", "bapt_paint"])
b("“Behold the Lamb of God, which taketh away the sin of the *world*.”", "john_points", ("verse", "Behold the Lamb of God, which taketh away the sin of the world.", "JOHN 1:29"), p=0.9, fx="bell")
b("Do you remember what Abraham told his *son*?", "isaac_close", ("verse", "God will provide himself a lamb…", "GENESIS 22:8"), p=0.7)
b("Then He goes home, to Nazareth, and walks into the synagogue. They hand Him a scroll. And out of all the books, it's *Isaiah*.", ["ai_synagogue", "tissot_unroll"], p=0.4)
b("“The Spirit of the Lord is upon me, because he hath anointed me to preach the gospel to the *poor*.”", "ai_synagogue",
  ("verse", "The Spirit of the Lord is upon me, because he hath anointed me to preach the gospel to the poor; he hath sent me to heal the brokenhearted…", "LUKE 4:18"), p=0.4)
b("He rolls it up. He gives it back. He sits down. And every eye in the room is on *Him*.", ["tissot_unroll", "synagogue"], ("ref", "LUKE 4:20"), p=0.8, fx="drop")
b("“This day is this scripture fulfilled in your *ears*.”", "ai_synagogue", ("verse", "This day is this scripture fulfilled in your ears.", "LUKE 4:21"), p=1.0, fx="hit")
b("And then He goes out and *lives* it.", ["k_crowd", "k_jesus_teach"], p=0.3)
b("He touches a man with leprosy. Everyone else had stopped touching him *years* ago.", ["leper", "k_healing"], ("ref", "MARK 1:41"))
b("He stops for a blind beggar everyone was telling to shut *up*.", ["blind_heal", "k_healed"], ("ref", "MARK 10:46-52"))
b("He eats with people nobody else would invite. He kneels in the dust next to a woman who's about to be *killed*, and she walks away alive.", ["matthew_call", "adulteress"], ("ref", "JOHN 8:3-11"))
b("He tells a storm to be quiet. And it *listens*.", ["rembrandt_storm", "sea_v"], ("ref", "MARK 4:39"), p=0.5)
b("He stands in front of a friend's grave, and before He raises him, He *cries*.", ["lazarus", "jesus_wept"], ("verse", "Jesus wept.", "JOHN 11:35"), p=0.9)
b("And one night, a teacher comes to Him in secret, with a question. And Jesus gives him the whole Bible in one *sentence*.", ["nicodemus", "candle_v"], p=0.4)
b("“For God so loved the world, that he *gave* his only begotten Son…", "nicodemus", ("verse", "For God so loved the world, that he gave his only begotten Son…", "JOHN 3:16"), p=0.4, say="For God so loved the world, that he gave his only begotten Son,")
b("…that whosoever believeth in him should not *perish*, but have everlasting life.”", "sky_rays_v", ("verse", "…that whosoever believeth in him should not perish, but have everlasting life.", "JOHN 3:16"), p=0.9, fx="bell", say="that whosoever believeth in him should not perish, but have everlasting life.")
b("He didn't say He'd send advice. He said He'd *give*. That's the first Christmas gift. And it was already wrapped.", ["ai_manger", "ai_baby_hand"], p=0.8)
b("Immanuel. God with us. Not a God who watches from a *distance*.", ["k_jesus_face", "stars_v"], p=0.6)
b("And the closer He came to people, the more some of them wanted Him *dead*.", ["k_pharisees", "caiaphas"], p=0.7, fx="drop")

# ── VIII · THE NIGHT BEFORE ───────────────────────────────────────────────────────────────────────
b("It's Passover. The night they remember the lamb, and the blood on the *door*.", ["passover_door", "supper_wide"], ("chapter", "VIII", "THE CUP"), ch="The last supper and the garden", y=33)
b("Thirteen men at a table. He knows which one has the *silver* in his pocket. And He washes his feet anyway.", ["supper_paint", "washing", "silver_v"], ("ref", "JOHN 13:5"), p=0.5)
b("Then He takes the *bread*.", "ai_bread", p=0.5)
b("Bethlehem, in Hebrew, means house of *bread*. And they had laid Him where the animals eat.", ["ai_bread", "ai_manger"], ("word", "בֵּית לֶחֶם", "beit lechem", "HOUSE OF BREAD"), p=0.7)
b("He breaks it, and gives it to them. And then He takes the *cup*.", ["supper_bread", "ai_bread"], p=0.3)
b("“For this is my *blood* of the new testament, which is shed for many for the remission of sins.”", "supper_cup",
  ("verse", "For this is my blood of the new testament, which is shed for many for the remission of sins.", "MATTHEW 26:28"), p=0.9, fx="heart")
b("After supper they walk out, into the dark, to a garden of olive *trees*.", ["olive_night", "geth_ai"], p=0.3)
b("And there, the one they called mighty God falls on His *face*.", ["geth_ai", "geth_dore"], p=0.5)
b("Luke says His sweat was like great drops of blood, falling to the *ground*. Nobody has touched Him yet.", "geth_paint", ("ref", "LUKE 22:44"), p=0.6, fx="heart")
b("He knows exactly what's coming. He's read *Isaiah*.", "isaiah_scroll2", p=0.8)
b("“O my Father, if it be possible, let this cup *pass* from me.”", "geth_dore",
  ("verse", "O my Father, if it be possible, let this cup pass from me: nevertheless not as I will, but as thou wilt.", "MATTHEW 26:39"), p=0.7)
b("“Nevertheless not as I will, but as *thou* wilt.”", "geth_ai", p=1.0, fx="bell")
b("Do you hear His *mother* in that? “Be it unto me according to thy word.” She'd said yes in Nazareth. He says yes in Gethsemane.", ["ai_mary_face", "geth_ai"],
  ("pair", "MARY", "“…be it unto me according to thy word.”", "JESUS", "“…not as I will, but as thou wilt.”"), p=0.8)
b("Then come the torches. A kiss. And every one of His friends *runs*.", ["betrayal", "k_arrest", "peter_denial"], ("ref", "MARK 14:50"), p=0.9, fx="hit")

# ── IX · THE CROSS ────────────────────────────────────────────────────────────────────────────────
b("From here on, open Isaiah next to the Gospels. And go line by *line*.", ["isaiah_scroll2", "bible_v"], ("chapter", "IX", "LINE BY LINE"), ch="The cross, line by line with Isaiah", p=0.5, y=33)
b("They accuse Him. They lie about Him. And He doesn't *answer*.", ["k_pilate", "trial_paint"],
  ("pair", "ISAIAH 53:7", "“…he opened not his mouth…”", "MATTHEW 27:14", "“And he answered him to never a word…”"), p=0.7, fx="drop")
b("They tie Him to a post, and the whip opens His *back*.", ["scourging", "scourge_print"], ("pair", "ISAIAH 53:5", "“…with his stripes we are healed.”", "JOHN 19:1", "“Then Pilate therefore took Jesus, and scourged him.”"), p=0.8, fx="heart")
b("They push a crown of thorns onto the head that Mary used to *kiss*.", ["ai_thorns", "thorns_paint"], ("ref", "MATTHEW 27:29"), p=0.9)
b("The crowd is given a choice: Jesus, or a murderer. And they choose the *murderer*.", ["k_crowd2", "ecce_homo"], ("pair", "ISAIAH 53:3", "“He is despised and rejected of men…”", "JOHN 18:40", "“Not this man, but Barabbas.”"), p=0.7)
b("They put the wood on His *back*. Remember the boy on the mountain, carrying the wood for his own sacrifice?", ["carrying_cross", "isaac_paint"], ("ref", "GENESIS 22:6 · JOHN 19:17"), p=0.7)
b("In nineteen sixty-eight, in Jerusalem, they found the heel bone of a man who'd been crucified. The nail was still *in* it.", ["nails", "jeru_photo"], ("bigyear", "1968"), p=0.8, fx="hit", y=1968,
  say="In nineteen sixty eight, in Jerusalem, they found the heel bone of a man who had been crucified. The nail was still in it.")
b("This is not a *symbol*. This is what they did.", "ai_crosses", p=0.6, y=33)
b("The Romans had designed it to be slow. To take a breath, you had to push up on the nails. And then come back *down*. And then do it again.", ["ai_crosses", "k_golgotha"], p=0.9, fx="heart")
b("And that hand. The one that held on to His mother's *finger*…", ["ai_baby_hand", "ai_nail_hand"], p=0.8, say="And that hand. The one that held on to His mother's finger.")
b("They *opened* it. And they put a nail through it.", "ai_nail_hand", ("verse", "…they pierced my hands and my feet.", "PSALM 22:16"), p=1.4, fx="nail")
b("And while He hangs there, the soldiers sit on the ground and gamble for His *clothes*.", ["dice", "k_soldiers"],
  ("pair", "PSALM 22:18", "“They part my garments among them, and cast lots upon my vesture.”", "JOHN 19:24", "“…They parted my raiment among them…”"), p=0.7)
b("Two criminals, one on each *side*.", ["ai_crosses", "three_crosses"], ("pair", "ISAIAH 53:12", "“…and he was numbered with the transgressors…”", "LUKE 23:33", "“…and the malefactors, one on the right hand, and the other on the left.”"), p=0.6)
b("People walk by and laugh. If you're the Son of God, come *down*.", ["k_pharisees2", "cross_crowd"], ("ref", "MATTHEW 27:40"), p=0.4)
b("He could have. That's what we have to understand. The nails were not what *held* Him there.", ["k_cross_face", "crucifixion"], p=0.9)
b("And with the breath He has left, He doesn't curse them. He *prays* for them.", "ai_thorns", p=0.4)
b("“Father, *forgive* them; for they know not what they do.”", ["k_cross_face2", "ai_nail_hand"],
  ("pair", "ISAIAH 53:12", "“…and made intercession for the transgressors.”", "LUKE 23:34", "“Father, forgive them; for they know not what they do.”"), p=1.2, fx="bell")
b("One of the criminals has been listening. He has no time left to fix anything. No baptism. No good works. Just a *sentence*.", ["k_thieves", "ai_crosses"], p=0.4)
b("“Lord, *remember* me when thou comest into thy kingdom.”", ["k_thief_good", "three_crosses"], ("verse", "Lord, remember me when thou comest into thy kingdom.", "LUKE 23:42"), p=0.8)
b("“To day shalt thou be with me in *paradise*.”", ["k_cross_light", "paradise"], ("verse", "Verily I say unto thee, To day shalt thou be with me in paradise.", "LUKE 23:43"), p=1.0, fx="bell", say="Today shalt thou be with me in paradise.")
b("The gate that closed in Genesis just opened. And the first one we see go in is a *thief*.", ["expulsion", "three_crosses"], p=0.9)
b("His mother is there. *Standing*. The sword Simeon talked about has finally come.", ["mater", "stabat"], ("ref", "JOHN 19:25"), p=0.9, fx="heart", say="His mother is there. Standing. The sword Simmy-un talked about has finally come.")
b("At noon, the sky goes *black*. On the night He was born, the night was full of light. On the day He dies, the day is full of night.", ["ai_crosses", "shep_angel", "k_cross_dark"],
  ("pair", "BETHLEHEM", "Light at midnight", "CALVARY", "Darkness at noon", 3.4, 6.15), p=0.9, fx="drop")
b("And out of that dark comes the loneliest sentence ever *spoken*.", "dark_v", p=0.4)
b("“My God, my God, why hast thou *forsaken* me?”", "crucifixion", ("verse", "My God, my God, why hast thou forsaken me?", "MATTHEW 27:46"), p=1.3)
b("He was left alone, so that you would never have to be. That's what love looks like when it's not a *feeling*.", ["crucifixion", "ai_alone"], p=0.7)
b("Six hours. From nine in the morning until three in the afternoon. The One who made the oceans says, “I *thirst*.”", ["k_cross_sky", "sea_v"], ("verse", "…I thirst.", "JOHN 19:28"), p=0.9, fx="heart")
b("“But God commendeth his love toward us, in that, while we were yet *sinners*, Christ died for us.”", ["k_cross_light", "crucifixion"],
  ("verse", "But God commendeth his love toward us, in that, while we were yet sinners, Christ died for us.", "ROMANS 5:8"), p=0.7)
b("Not when we got better. Not when we said sorry. *While*.", "ai_crosses", ("punch", "WHILE"), p=0.8, fx="hit")
b("If you've ever wondered what you're worth to God, don't look in the *mirror*. Look at the price.", ["reflect_v", "k_cross_light"], p=0.5)
b("“Not redeemed with corruptible things, as silver and gold… but with the precious blood of Christ, as of a *lamb* without blemish.”", "lamb_paint",
  ("verse", "…ye were not redeemed with corruptible things, as silver and gold… But with the precious blood of Christ, as of a lamb without blemish and without spot", "1 PETER 1:18-19"), p=0.9, fx="heart",
  say="Not redeemed with corruptible things, as silver and gold, but with the precious blood of Christ, as of a lamb without blemish.")
b("And then, one last *word*. In Greek, it's only one.", "dark_v", p=0.5, fx="drop")
b("Tetelestai. “It is *finished*.”", "crucifixion", ("word", "τετέλεσται", "tetelestai", "IT IS FINISHED"), p=1.8, fx="bell", say="Teh-teh-less-tie. It is finished.")
b("He didn't say, I am finished. He said, *it* is finished. The thing He came to do. The name the angel gave Him. “He shall save his people from their sins.”", ["k_death", "joseph_dream"], ("ref", "JOHN 19:30"), p=0.6)
b("And in the temple, the curtain that kept people away from God is torn in two. From the *top*.", ["k_veil", "temple_model"], ("verse", "…the veil of the temple was rent in twain from the top to the bottom…", "MATTHEW 27:51"), p=1.0, fx="tear")

# ── X · THE THIRD DAY ─────────────────────────────────────────────────────────────────────────────
b("They take Him *down*. And a rich man gives Him his own tomb.", ["deposition", "joseph_arim"], ("chapter", "X", "THE THIRD DAY"), ch="The third day", y=33, p=0.5)
b("Isaiah had seen that, too.", "isaiah_scroll2", ("pair", "ISAIAH 53:9", "“And he made his grave with the wicked, and with the rich in his death…”", "MATTHEW 27:57-60", "Joseph, a rich man, laid him in his own new tomb."), p=0.7)
b("They bring myrrh. They wrap Him in linen *cloth*. They lay Him on stone, in a place that belongs to somebody else.", ["entombment", "ai_linen"], ("ref", "JOHN 19:39-40"), p=0.5)
b("Cloth. Stone. Borrowed. *Myrrh*. You've seen this scene before.", ["ai_manger", "ai_linen"], ("pair", "THE MANGER", "Wrapped in cloth, laid on stone", "THE TOMB", "Wrapped in cloth, laid on stone"), p=1.1, fx="bell")
b("Bethlehem was the rehearsal. And everybody thought the story ended the way it *began*: a silent night.", ["k_tomb_closed", "tomb_lament"], p=0.9)
b("Friday night. *Saturday*. Nothing.", "dark_v", p=1.8, fx="drop")
b("And then, on Sunday, before the sun is up, some women walk to the tomb with *spices*. They're going to finish a funeral.", ["k_tomb_dawn", "women_tomb"], p=0.4)
b("The stone is *gone*.", ["k_tomb_open", "ai_dawn"], p=0.8, fx="rise")
b("“Why seek ye the living among the *dead*? He is not here, but is risen.”", "marys_tomb", ("verse", "Why seek ye the living among the dead? He is not here, but is risen…", "LUKE 24:5-6"), p=1.2, fx="joy")
b("The cloths are still there. He doesn't need them *anymore*.", "ai_linen", ("ref", "JOHN 20:6-7"), p=0.7)
b("A woman is crying in the garden. She thinks He's the gardener. And He says one word. Her *name*.", ["noli", "k_magdalene"], ("verse", "Jesus saith unto her, Mary.", "JOHN 20:16"), p=0.9)
b("The Bible began in a garden, with people hiding from God. And here is God, in a garden, looking for *people*.", ["expulsion", "noli"], ("pair", "EDEN", "“…Where art thou?”", "THE GARDEN TOMB", "“Mary.”"), p=0.8)
b("That same day, two friends are walking home. They've given up. And a stranger joins them on the *road*.", ["emmaus_road", "emmaus_road2"], ("ref", "LUKE 24:13-32"))
b("And do you know what He talks about? The *promise*. From the beginning.", ["emmaus_road2", "torah_scroll"],
  ("verse", "And beginning at Moses and all the prophets, he expounded unto them in all the scriptures the things concerning himself.", "LUKE 24:27"), p=0.6)
b("The garden. The lamb. The door. The child. The *wounds*. All of it, one story, and He was in every page.", ["dore_fall", "passover_door", "isaiah_scroll", "ai_birth"], p=0.6)
b("Then He breaks the bread. And they see His *hands*.", ["emmaus_rembrandt", "ai_scar_hand"], p=1.3, fx="joy")
b("Thomas said he wouldn't believe it until he could touch the holes. And Jesus walks up to him, and holds them *out*.", ["thomas", "ai_scar_hand"], ("verse", "My Lord and my God.", "JOHN 20:28"), p=0.8)
b("The same hand. He's God. He could have healed it. He *kept* the scar.", "ai_scar_hand", p=0.6)
b("“I have graven thee upon the palms of my *hands*.” Isaiah. Seven hundred years before.", "ai_scar_hand",
  ("verse", "Behold, I have graven thee upon the palms of my hands…", "ISAIAH 49:16"), p=1.3, fx="bell")
b("And before He goes back to His Father, He takes them up a mountain, and gives them the whole *world*. “Go ye therefore, and teach all nations.”", ["great_commission", "earth_v"], ("ref", "MATTHEW 28:19"), p=0.4)
b("Now look at something. On the first page of Matthew, the angel's name for the baby is Immanuel. God *with* us.", ["ai_birth", "gospel_open"], ("ref", "MATTHEW 1:23"), p=0.4)
b("And these are the last words of the same *book*.", "ascension", p=0.4, fx="drop")
b("“And, lo, I am *with* you alway, even unto the end of the world.”", "ascension",
  ("pair", "MATTHEW, FIRST PAGE", "“…they shall call his name Emmanuel, which being interpreted is, God with us.”", "MATTHEW, LAST LINE", "“…and, lo, I am with you alway, even unto the end of the world.”"), p=1.0, fx="bell")
b("He came at Christmas. And He never *left*.", ["ascension", "ai_alone"], p=1.2)

# ── XI · THE ONES WHO SAW ─────────────────────────────────────────────────────────────────────────
b("Now watch the men who *ran*.", ["peter_denial", "locked_door"], ("chapter", "XI", "THE ONES WHO SAW"), ch="The apostles who wouldn't take it back", p=0.5, y=33)
b("That night, Peter was so afraid of a servant girl that he swore he'd never met Him. About fifty days later, he's standing in the middle of Jerusalem, *shouting*.", ["peter_denial", "pentecost", "peter_preach"], ("ref", "ACTS 2"), p=0.4)
b("They arrest them. They beat them. They tell them to stop. And they *can't*.", ["apostles_trial", "peter_prison"],
  ("verse", "For we cannot but speak the things which we have seen and heard.", "ACTS 4:20"), p=0.5)
b("Paul had spent his life hunting Christians. Then he met the One he was hunting. And he wrote that more than five hundred people had seen Him *alive*, most of them still around to ask.", ["paul_damascus", "paul_portrait"], ("ref", "1 CORINTHIANS 15:6"), p=0.6, y=55)
b("James is killed with a sword. The early church says Peter was crucified, and Paul lost his *head* in Rome.", ["james_death", "peter_cross", "paul_portrait"], ("ref", "ACTS 12:2"), p=0.6, fx="heart", y=65)
b("People will die for something they believe. But who lets himself be killed for something he knows he *made up*?", ["ai_burning", "peter_old"], p=0.7)
b("And they wrote it down. Matthew, who used to collect taxes. Mark. Luke, who says he checked everything with the *eyewitnesses*.", ["gospel_matthew", "gospel_mark", "gospel_luke"], ("ref", "LUKE 1:1-4"), y=70)
b("Four men. Four different voices. One cross. One empty *tomb*.", ["gospel_open", "k_tomb_empty"], p=0.5)
b("And John, who was standing at the *cross*.", "gospel_john", ("ref", "JOHN 19:35"), p=0.4)
b("Then one day, on a desert road, a man from Ethiopia is sitting in his chariot, reading out *loud*. Guess which book.", ["philip_eth", "desert_v"], ("ref", "ACTS 8:26-35"), p=0.6)
b("“He was led as a sheep to the slaughter.” And he asks the question the whole world has been asking: who is he *talking* about?", ["philip_eth", "isaiah_scroll2"],
  ("verse", "I pray thee, of whom speaketh the prophet this? of himself, or of some other man?", "ACTS 8:34"), p=0.5)
b("“Then Philip opened his mouth, and began at the same scripture, and preached unto him *Jesus*.”", "philip_eth",
  ("verse", "Then Philip opened his mouth, and began at the same scripture, and preached unto him Jesus.", "ACTS 8:35"), p=0.8, fx="bell")
b("Rome tried to stop it. For almost three hundred years, on and off. And the worst of them all was *Diocletian*.", ["nero_torch", "gerome", "diocletian"], y=303, p=0.4,
  say="Rome tried to stop it. For almost three hundred years, on and off. And the worst of them all was Die-oh-clee-shun.")
b("In the year three hundred and three, he orders the churches torn down, and the Scriptures *burned*.", ["ai_burning", "ai_burning_fire"], ("bigyear", "AD 303"), p=0.6, fx="fire", say="In the year three hundred and three, he orders the churches torn down, and the Scriptures burned.")
b("He wanted to erase the name of *Jesus*. And in Egypt, the years themselves were counted from Diocletian's reign.", ["diocletian", "ai_burning"], p=0.5,
  say="He wanted to erase the name of Jesus. And in Egypt, the years themselves were counted from Die-oh-clee-shun's reign.")
b("Even the churches used his calendar to work out the date of *Easter*. Think about that. They celebrated the resurrection… in the year of the man who burned their Bibles.", ["easter_table", "ai_monk"], p=0.8,
  say="Even the churches used his calendar to work out the date of Easter. Think about that. They celebrated the resurrection, in the year of the man who burned their Bibles.")

# ── XII · THE LETTER ──────────────────────────────────────────────────────────────────────────────
b("Two hundred years later, in Rome, a monk sits down to write the new Easter table. His name is *Dionysius*. He signs himself “the Small.”", ["ai_monk", "ai_monk_face"],
  ("chapter", "XII", "THE LETTER"), ch="The monk who changed the calendar", y=525,
  say="Two hundred years later, in Rome, a monk sits down to write the new Easter table. His name is Die-oh-nish-us. He signs himself, the Small.")
b("The old table ends at the year two hundred and forty-seven of Diocletian. All he has to do is write two hundred and forty-*eight*.", ["easter_table", "ai_monk_hand"], ("bigyear", "248"),
  say="The old table ends at the year two hundred and forty seven of Die-oh-clee-shun. All he has to do is write two hundred and forty eight.", p=0.6)
b("And he *stops*.", "ai_monk_hand", p=1.4, fx="drop")
b("He writes to a bishop that he does not want to keep alive the memory of an impious man, and a *persecutor*.", "ai_monk_face", ("ref", "LETTER TO PETRONIUS, AD 525"), p=0.4)
b("Here is what he chose instead. And here are the two *reasons*.", "ai_monk", p=0.6, fx="rise")
b("He'd count the years from the incarnation of our Lord Jesus Christ, “so that the beginning of our *hope*” would be better known.", "ai_birth",
  ("quote", "…so that the beginning of our hope will appear better known to us…", "DIONYSIUS EXIGUUS, AD 525"), p=0.9, fx="bell")
b("That's the birth. That's *Christmas*. And everybody knows that one.", "ai_manger", p=0.6)
b("But the sentence isn't *over*.", "ai_monk_hand", p=0.8, fx="drop")
b("“And the cause of the restoration of mankind, that is, the *passion* of our Redeemer, may shine forth more clearly.”", "ai_crosses",
  ("quote", "…and the cause of the restoration of mankind, i.e. the passion of our Redeemer, may shine forth more clearly.", "DIONYSIUS EXIGUUS, AD 525"), p=1.5, fx="hit")
b("The *cross*.", "ai_crosses", ("punch", "THE CROSS"), p=1.2)
b("He put the cradle at the center of time, so that you would see the *cross* behind it.", ["ai_manger", "ai_manger_shadow"], p=1.0, fx="bell", y=0)
b("Two thousand and twenty-six is not just how long ago He was born. It's an arrow. And it's pointing at the day He died for *you*.", ["dark_v", "ai_crosses"], ("bigyear", "2026"), p=1.0, fx="rise", y=2026,
  say="Two thousand and twenty six is not just how long ago He was born. It's an arrow. And it's pointing at the day He died for you.")
b("One emperor had the calendar moved to his birthday. Another one had the years counted from his *throne*.", ["augustus_face", "diocletian"], p=0.4)
b("Today you need a museum to read one of them, and a history book to remember the *other*.", ["priene", "ruins"], p=0.5)
b("And this morning, a cashier in Seoul, a nurse in Lagos, and a soldier who doesn't believe in anything… all wrote the year of a *carpenter's son*.", ["city_night_v", "write_v", "earth_v"], p=0.9, fx="joy")

# ── XIII · WHITE AS SNOW ──────────────────────────────────────────────────────────────────────────
b("But let me ask you something. What good is it to have His birthday on your calendar… if His blood was never on your *door*?", ["passover_door", "ai_alone"],
  ("chapter", "XIII", "WHITE AS SNOW"), ch="What the blood did", p=1.0, fx="drop", y=2026)
b("Because the angel didn't say He came to give us a *holiday*.", "tree_v", p=0.4)
b("You know what sin is. I don't have to explain it. It's the thing you thought of when I *said* it.", ["ai_alone", "reflect_v"], p=0.9)
b("And you've tried. You've tried to forget it. You've tried to be good enough to *balance* it. And it doesn't come off.", ["washing_v", "ai_alone"], p=0.6)
b("“For the wages of sin is death; but the gift of God is eternal *life* through Jesus Christ our Lord.”", ["gift_v", "tree_v"],
  ("verse", "For the wages of sin is death; but the gift of God is eternal life through Jesus Christ our Lord.", "ROMANS 6:23"), p=0.7, fx="bell")
b("Wages are what you earn. A gift is what somebody *else* paid for.", "gift_v", p=0.8)
b("Death came to your door. And there was blood on the *wood*.", ["passover_door", "ai_crosses"], ("triad", "LAMB", "BLOOD", "WOOD"), p=1.0, fx="heart")
b("“The blood of Jesus Christ his Son cleanseth us from *all* sin.”", ["k_cross_light", "ai_crosses"], ("verse", "…the blood of Jesus Christ his Son cleanseth us from all sin.", "1 JOHN 1:7"), p=0.7)
b("*All*. Not the small ones. Not only the old ones. The one you've never told *anyone*.", "ai_alone", ("punch", "ALL"), p=0.9, fx="hit")
b("“Unto him that loved us, and *washed* us from our sins in his own blood.”", "water_v", ("verse", "…Unto him that loved us, and washed us from our sins in his own blood…", "REVELATION 1:5"), p=0.8, fx="bell")
b("Loved, and then washed. In that order. He didn't clean you up so that He could love *you*.", "ai_scar_hand", p=0.9)
b("And that's why death isn't the end of this story. He went into it, and He came out the *other side*.", ["ai_dawn", "anastasis"],
  ("verse", "I am the resurrection, and the life: he that believeth in me, though he were dead, yet shall he live.", "JOHN 11:25"), p=0.7)
b("He took the worst thing the world could do, and He turned it into a *door*.", ["k_tomb_open", "ai_dawn"], p=0.8)
b("“O death, where is thy *sting*? O grave, where is thy victory?”", ["k_tomb_empty", "ai_dawn"], ("verse", "O death, where is thy sting? O grave, where is thy victory?", "1 CORINTHIANS 15:55"), p=0.8, fx="joy")
b("So that empty chair at your table this year, if they were in Christ, is not a *goodbye*.", ["chair_v", "ai_alone"], p=0.9)
b("There's one more thing Isaiah *wrote*. It's in the first chapter. And I think it's the most beautiful Christmas verse nobody reads at Christmas.", ["ai_isaiah_write", "isaiah_scroll"], p=0.6, y=-740)
b("“Come now, and let us reason together, saith the LORD: though your sins be as *scarlet*…", "scarlet_v",
  ("verse", "Come now, and let us reason together, saith the LORD: though your sins be as scarlet…", "ISAIAH 1:18"), p=0.8, say="Come now, and let us reason together, saith the Lord: though your sins be as scarlet,")
b("…they shall be as white as *snow*.”", "snow_v", ("verse", "…they shall be as white as snow…", "ISAIAH 1:18"), p=2.2, fx="joy", say="they shall be as white as snow.")
b("Look at the snow on every Christmas card in the *world*. God put the gospel on it seven hundred years before the first Christmas.", ["snow_v", "snow_church_v"], p=0.9)

# ── XIV · WHOSE YEAR IS IT? ───────────────────────────────────────────────────────────────────────
b("So whose *world* is this?", "earth_v", ("chapter", "XIV", "WHOSE YEAR IS IT?"), ch="Whose year is it?", p=0.5, y=2026)
b("Not Augustus's. He has a mausoleum in Rome that tourists walk past. Not Diocletian's. His own tomb was turned into a *church*.", ["augustus_tomb", "split_cathedral"], p=0.9, fx="hit",
  say="Not Augustus's. He has a mausoleum in Rome that tourists walk past. Not Die-oh-clee-shun's. His own tomb was turned into a church.")
b("“The earth is the LORD'S, and the fulness thereof; the world, and they that dwell *therein*.”", "earth_v",
  ("verse", "The earth is the LORD's, and the fulness thereof; the world, and they that dwell therein.", "PSALM 24:1"), p=0.5)
b("One day, Paul says, every knee will bow at the name of *Jesus*. The knees of emperors, too.", ["ai_magi", "pantocrator"],
  ("verse", "That at the name of Jesus every knee should bow, of things in heaven, and things in earth, and things under the earth;", "PHILIPPIANS 2:10"), p=0.8)
b("They used to write it in full, at the top of every letter. *Anno Domini*. “In the year of our Lord.”", ["old_letter", "ai_monk_hand"], ("word", "Anno Domini", "A.D.", "IN THE YEAR OF OUR LORD"), p=0.7, say="They used to write it in full, at the top of every letter. Ah-no Dom-in-ee. In the year of our Lord.")
b("The world has already signed it. Without *knowing*. The only signature missing… is yours.", ["write_v", "ai_scar_hand"], p=1.2, fx="drop", say="The world has already signed it. Without knowing. The only signature missing, is yours.")
b("If you've never asked Him, ask Him *now*. Not when you're better. While. Say it with me, wherever you are.", ["ai_alone", "candle_v"], p=0.8)
b("Jesus, I believe You were born for me. I believe You died for me, and that You're *alive*.", "ai_scar_hand", p=0.9)
b("Wash me. Forgive me. This year, and every year I have left, is *Yours*.", "ai_dawn", p=1.6, fx="joy")
b("And here's this week's *challenge*. Before the year changes, read two pages out loud. Luke two. And Isaiah fifty-three.", ["family_v", "bible_v"], ("challenge", ["LUKE 2:1-20", "ISAIAH 53"]), p=0.4,
  say="And here's this week's challenge. Before the year changes, read two pages out loud. Luke two. And Isaiah fifty three.")
b("The cradle, and the cross. Then take a piece of paper, and write today's date the *old* way. In the year of our Lord. And then the *number*.", ["write_v", "candle_v"], p=0.4,
  say="The cradle, and the cross. Then take a piece of paper, and write today's date the old way. In the year of our Lord. And then the number.")
b("And under it, write the thing you want to leave at the *cross*.", ["write_v", "ai_crosses"], p=0.8)
b("If you prayed with me, or if you're going to read those two pages, leave one word in the comments: *Immanuel*. And when you see somebody else's, pray for them.", "ai_bethlehem", ("punch", "IMMANUEL"), p=0.6)
b("Send this to someone who's counting the days alone. And *subscribe*, because there's a lot more in this book than they told us.", ["tree_v", "ai_bethlehem"], ("subscribe",), p=0.5)
b("Every day of your life, you write down a number. Now you know where it came *from*.", ["write_v", "ai_manger"], p=0.8, y=0)
b("The number will change. The One it counts from never *will*. In the year of our *Lord*.", ["earth_v", "ai_bethlehem"], p=1.6, fx="bell")
b("And if you want to know what happened between the manger and the river, those eighteen years the Bible barely mentions… I'll see you right *here*.", "ai_bethlehem",
  ("endscreen",), p=10.715, say="And if you want to know what happened between the manger and the river, those eighteen years the Bible barely mentions, I'll see you right here.")
