"""Where Was Jesus for Three Days?: the hours between the cross and the empty tomb.
English documentary script (KJV quotes). Same structure as the channel's Genesis 6 study:
cold-open puzzle -> promise ("the answer is in the Bible itself") -> establish the facts -> planted details
(two sentences from the cross, the "three nights" math, Jonah's "belly of hell") -> subscribe CTA -> three answers ->
Greek/Hebrew details -> comment CTA -> answer from the text -> payoffs -> Christ (the keys) -> challenge.

Each beat:
  t     on-screen caption / narration text (*word* = gold highlight)
  say   optional spoken override (pronunciation); default = t without asterisks
  v     visual keys (see assets.py); one shot per key, beat time split between them.
        Keys starting with "k_", "c_", "m_" are public-domain film takes (≤ 3 s on screen).
  card  optional overlay: ("verse", text, ref) | ("punch", word) | ("title", l1, l2) |
        ("word", original, translit, gloss) | ("number", n, sub) | ("triad", a, b, c) |
        ("math", line, result) | ("chapter", roman, name) | ("ref", label) | ("subscribe",) |
        ("challenge", [refs]) | ("endscreen",)
  p     pause after the beat, seconds (default 0.35)
  fx    optional sound cue at beat start: hit | whoosh | rise | heart | bell | drop (music cut)
"""

TITLE = "Where Was Jesus for Three Days?"

B = []


def b(t, v, card=None, p=0.35, say=None, fx=None, ch=None):
    B.append(dict(t=t, v=v if isinstance(v, list) else [v], card=card, p=p, say=say, fx=fx, ch=ch))


# ── COLD OPEN ─────────────────────────────────────────────────────────────────────────────────────
b("Friday. Three in the afternoon.", ["k_golgotha", "k_cross_sky"], ("ref", "FRIDAY · 3 PM"), p=0.4, fx="hit")
b("On a Roman cross outside Jerusalem, Jesus lifts His head and says:", ["k_cross_face", "gerome_shadows"], p=0.15)
b("“It is finished.”", "k_cross_face2",
  ("verse", "It is finished: and he bowed his head, and gave up the ghost.", "JOHN 19:30"), p=0.6,
  say="Itt is finished.")   # "It is finished." sozinho sai "Air is finished" (QA Whisper)
b("Then He bows His head. And dies.", "k_death", p=0.5, fx="drop")
b("Sunday. Before dawn.", ["k_tomb_dawn", "dawn_v"], ("ref", "SUNDAY · BEFORE DAWN"), p=0.3, fx="whoosh")
b("The stone has been rolled away. The tomb is *empty*.", ["k_tomb_open", "burnand_run"], p=0.4)
b("Between those two moments: less than forty hours. And not one Gospel tells us what *He* did in them.",
  ["hourglass_v", "holbein_dead"], ("number", "< 40", "HOURS OF SILENCE"), p=0.5)
b("*Where was He?*", "tomb_dark_v", ("punch", "WHERE WAS HE?"), p=0.6, fx="hit")
b("Every Sunday, millions of Christians stand up and recite an ancient creed that says:",
  ["church_v", "creed_ms"], p=0.15)
b("“He descended into *hell*.”", "dore_gate",
  ("verse", "He descended into hell.", "THE APOSTLES' CREED"), p=0.5)
b("*Hell?*", "dore_limbo", ("punch", "HELL?"), p=0.5, fx="hit")
b("But on the cross, Jesus promised a dying criminal: “To day shalt thou be with me in *paradise*.”",
  ["k_thieves", "tissot_thief"],
  ("verse", "To day shalt thou be with me in paradise.", "LUKE 23:43"), p=0.5)
b("*Paradise?*", "eden_paint", ("punch", "PARADISE?"), p=0.4, fx="hit")
b("And months before, Jesus had said He would be “three days and three nights in the *heart of the earth*.”",
  ["jonah_lastman", "sea_deep_v"],
  ("verse", "…so shall the Son of man be three days and three nights in the heart of the earth.", "MATTHEW 12:40"),
  p=0.4)
b("But from Friday afternoon to Sunday morning, there aren't three nights. There are *two*.", "candle_v",
  ("math", "FRIDAY 3 PM – SUNDAY DAWN", "39 HOURS"), p=0.5)
b("Hell? The grave? Paradise?", ["dore_limbo", "holbein_dead", "eden_paint"],
  ("triad", "HELL?", "THE GRAVE?", "PARADISE?"), p=0.5, fx="whoosh")
b("Some preachers say He spent those days being *tortured* in hell. Others say He simply lay dead in a tomb.",
  ["dore_inferno", "k_entomb"])
b("The answer exists. And it's in the *Bible itself*.", "bible_v", p=0.4)
b("But to get there, we'll have to go down with a prophet into the *belly of hell*,", "jonah_dore", p=0.15)
b("watch graves open *by themselves*,", "tissot_dead_rise", p=0.15)
b("and follow a set of *keys*.", "keys_v", p=0.5)
b("Let's begin at the cross.", "title_bg", ("title", "WHERE WAS JESUS?", "FRIDAY · SATURDAY · SUNDAY"), p=1.2,
  fx="rise")

# ── I · FRIDAY, 3 PM ──────────────────────────────────────────────────────────────────────────────
b("To know where Jesus went, we first have to be sure of one thing: He really *died*.", "k_cross_wide",
  ("chapter", "I", "FRIDAY, 3 PM"), ch="Friday, 3 PM: did He really die?")
b("Not fainted. Not in a coma. *Dead*.", "holbein_dead", p=0.4)
b("Romans were professionals at killing. When the soldiers came to break the legs of the three men, John says they saw “that he was dead *already*.”",
  ["k_soldiers", "tissot_finished"],
  ("verse", "But when they came to Jesus, and saw that he was dead already, they brake not his legs.", "JOHN 19:33"))
b("So one of them made sure: “with a spear pierced his side, and forthwith came there out blood and water.”",
  "rubens_lance",
  ("verse", "But one of the soldiers with a spear pierced his side, and forthwith came there out blood and water.", "JOHN 19:34"),
  p=0.5)
b("Pilate was so surprised it had happened that fast, he called the centurion to *confirm* it.",
  ["k_pilate", "munkacsy_pilate"])
b("And before He died, Jesus said two sentences that will matter a lot for our answer.", "k_cross_face", p=0.3)
b("The first: “It is finished.”", "gerome_shadows", fx="hit")
b("In Greek, it's one word: *tetelestai*. Completed. Accomplished.", "codex_greek",
  ("word", "τετέλεσται", "tetelestai", "it is finished · accomplished"), say="In Greek, it's one word: teh-TEL-es-tie. Completed. Accomplished.")
b("John uses the same word two verses earlier: Jesus knew “that all things were now *accomplished*.”",
  "tissot_finished",
  ("verse", "After this, Jesus knowing that all things were now accomplished…", "JOHN 19:28"))
b("Not almost done. *Done.*", "k_death", p=0.5)
b("The second sentence is in Luke:", "crucifixion_zurb", p=0.15)
b("“Father, into thy hands I commend my spirit: and having said thus, he gave up the ghost.”",
  "velazquez_cross",
  ("verse", "Father, into thy hands I commend my spirit: and having said thus, he gave up the ghost.", "LUKE 23:46"),
  p=0.6, fx="bell")
b("Keep those two sentences. *It is finished.* *Into thy hands.* One popular theory about these three days has a serious problem with both of them.",
  "candle_v", ("triad", "IT IS FINISHED", "INTO THY HANDS"), p=0.5)
b("That evening, a rich man named Joseph of Arimathea asks Pilate for the body.", ["k_entomb", "tissot_joseph"],
  say="That evening, a rich man named Joseph of Arima-thee-uh asks Pilate for the body.")
b("He wraps it in clean linen, lays it in a new tomb cut into the rock, and rolls a great stone over the door.",
  ["ciseri_tomb", "k_stone", "caravaggio_entomb"])
b("Seven centuries earlier, Isaiah had written: “he made his grave with the wicked, and with the *rich* in his death.”",
  "isaiah_scroll",
  ("verse", "And he made his grave with the wicked, and with the rich in his death.", "ISAIAH 53:9"))
b("Executed between criminals. Buried by a *rich man*.", ["k_thieves", "tomb_rock_v"], p=0.5)
b("If you like studying the Bible with its history and its original languages, *subscribe* to the channel. It really helps a channel like this one grow.",
  ["bible_v", "bible_v2"], ("subscribe",), p=0.6)

# ── II · THE MATH THAT DOESN'T ADD UP ─────────────────────────────────────────────────────────────
b("Now, the problem everyone notices.", "jonah_lastman", ("chapter", "II", "THE MATH THAT DOESN'T ADD UP"),
  ch="Three days and three nights?", fx="whoosh")
b("The Pharisees asked Jesus for a sign. And He gave them only one: the sign of *Jonah*.", ["k_pharisees", "jonah_michelangelo"])
b("“For as Jonas was three days and three nights in the whale's belly; so shall the Son of man be three days and three nights in the heart of the earth.”",
  ["jonah_dore", "sea_deep_v"],
  ("verse", "For as Jonas was three days and three nights in the whale's belly; so shall the Son of man be three days and three nights in the heart of the earth.", "MATTHEW 12:40"),
  say="For as Jonah was three days and three nights in the whale's belly, so shall the Son of man be three days and three nights in the heart of the earth.",
  p=0.6)
b("Three days. Three *nights*. Now count: Friday night. Saturday night. That's it.", "candle_v2",
  ("math", "FRIDAY NIGHT + SATURDAY NIGHT", "= 2"), p=0.4)
b("This bothers people so much that some move the crucifixion to *Wednesday*, just to fit seventy-two hours.",
  "hourglass_v", ("number", "72", "HOURS?"))
b("But the Bible itself shows us how people counted days back then.", "torah_scroll", p=0.2)
b("Queen Esther asks the Jews to fast for her “three days, night or day.”", ["esther_long", "esther_tissot"],
  ("verse", "…and fast ye for me, and neither eat nor drink three days, night or day…", "ESTHER 4:16"))
b("And the next chapter begins: “Now it came to pass *on the third day*, that Esther put on her royal apparel.”",
  "esther_feast",
  ("verse", "Now it came to pass on the third day, that Esther put on her royal apparel…", "ESTHER 5:1"))
b("Three days and nights, and it ends *on* the third day. Not after it.", "esther_long", p=0.4)
b("Around the year 100, a rabbi named Eleazar ben Azariah put the rule in one sentence. The Talmud records it:",
  "rabbi", say="Around the year one hundred, a rabbi named El-ee-AY-zar ben Azar-EYE-ah put the rule in one sentence. The Talmud records it:",
  p=0.15)
b("“A day and a night are an onah, and part of an onah is as the *whole* of it.”", "talmud_page",
  ("verse", "A day and a night are an onah, and part of an onah is as the whole of it.", "JERUSALEM TALMUD · SHABBAT 9:3"),
  say="A day and a night are an oh-NAH, and part of an oh-NAH is as the whole of it.", p=0.5)
b("A piece of a day counts as the day. But the best proof doesn't come from a rabbi. It comes from Jesus' *enemies*.",
  ["k_caiaphas", "k_pharisees2"], fx="hit")
b("The day after the crucifixion, the chief priests go to Pilate and say: “Sir, we remember that that deceiver said, while he was yet alive, *After three days* I will rise again.”",
  ["k_pilate2", "munkacsy_pilate"],
  ("verse", "Sir, we remember that that deceiver said, while he was yet alive, After three days I will rise again.", "MATTHEW 27:63"))
b("And what do they ask for? “Command therefore that the sepulchre be made sure *until the third day*.”",
  ["k_guards", "tissot_guard"],
  ("verse", "Command therefore that the sepulchre be made sure until the third day…", "MATTHEW 27:64"), p=0.4)
b("They heard “after three days,” and understood “until the third day.” The men who wanted Him dead counted *exactly* like He did.",
  "k_seal", p=0.4)
b("And on Sunday, two disciples walking to Emmaus say: “to day is the *third day* since these things were done.”",
  ["zund_emmaus", "road_v"],
  ("verse", "…to day is the third day since these things were done.", "LUKE 24:21"))
b("Friday, one. Saturday, two. Sunday, *three*.", "dawn_v", ("triad", "FRIDAY", "SATURDAY", "SUNDAY"), p=0.5)
b("The math was never the real problem. The real question is in the *other* half of the verse:", "jonah_dore2", p=0.2)
b("*The heart of the earth.*", "sea_deep_v", ("punch", "THE HEART OF THE EARTH"), p=0.6, fx="drop")

# ── III · THE BELLY OF HELL ───────────────────────────────────────────────────────────────────────
b("Jesus compared His three days to Jonah's. So let's go back to Jonah. Inside the fish.", "jonah_brueghel",
  ("chapter", "III", "THE BELLY OF HELL"), ch="Jonah and the belly of hell")
b("Jonah prays from in there. And listen to *where* he says he is:", "sea_deep_v", p=0.2)
b("“Out of the belly of *hell* cried I, and thou heardest my voice.”", "jonah_dore",
  ("verse", "…out of the belly of hell cried I, and thou heardest my voice.", "JONAH 2:2"), p=0.6, fx="hit")
b("Not the belly of the fish. The belly of hell. In Hebrew: *Sheol*.", "dore_limbo",
  ("word", "שְׁאוֹל", "Sheol", "the realm of the dead"), say="Not the belly of the fish. The belly of hell. In Hebrew: Sheh-OLE.")
b("A few verses later: “I went down to the bottoms of the mountains; the earth with her *bars* was about me for ever: yet hast thou brought up my life from corruption.”",
  ["sea_deep_v", "jonah_lastman"],
  ("verse", "I went down to the bottoms of the mountains; the earth with her bars was about me for ever: yet hast thou brought up my life from corruption…", "JONAH 2:6"),
  p=0.5, say="A few verses later: I went down to the bottoms of the mountains; the earth with her bars was about me for ever: yet hass thou brought up my life from corruption.")
b("Bars. A *prison* under the earth. Jonah describes his three days as a trip down to the realm of the dead. And back.",
  ["bars_v", "catacomb_jonah"])
b("That's why the first Christians painted Jonah on their *tombs*, in the catacombs of Rome, more than almost any other Old Testament story.",
  ["catacomb_jonah", "sarcophagus_jonah"])
b("So when Jesus says “like Jonah… in the heart of the earth,” He isn't only talking about a tomb. He's talking about *Sheol*.",
  "dore_gate", p=0.5)
b("And here we need to clear up a word.", "bible_v2", p=0.15)
b("In the Old Testament, Sheol is simply where the dead go. *All* of them. Jacob says he will go down to Sheol mourning his son. Job prays to be hidden there.",
  ["jacob_mourning", "job"], say="In the Old Testament, Sheh-OLE is simply where the dead go. All of them. Jacob says he will go down to Sheh-OLE mourning his son. Job prays to be hidden there.")
b("In the Greek of the New Testament, the same place has another name: *Hades*.", "codex_greek2",
  ("word", "ᾅδης", "Hadēs", "the unseen place · the dead"), say="In the Greek of the New Testament, the same place has another name: Hay-deez.")
b("And the King James Bible translates both, again and again, with a single English word: *hell*.", "kjv_1611",
  ("number", "31×", "SHEOL TRANSLATED AS “HELL” IN THE KJV"))
b("But when Jesus speaks of the fire of judgment, He uses a different word: *Gehenna*. And Gehenna is never where the Bible places Jesus after His death.",
  ["embers_v", "gehenna_valley"], ("word", "γέεννα", "Gehenna", "the place of judgment"),
  say="But when Jesus speaks of the fire of judgment, He uses a different word: Gheh-henna. And Gheh-henna is never where the Bible places Jesus after His death.")
b("So when the creed says “He descended into hell,” its Latin says *ad inferos*: to those below. To the *dead*.",
  "creed_ms", ("word", "ad inferos", "descendit ad inferos", "“he descended to those below”"))
b("By the way, that line isn't in the oldest form of the creed. It was added later, in the fourth century.",
  "codex_latin")
b("And Jesus Himself once pulled back the curtain on Sheol.", "k_jesus_teach", p=0.2)
b("In Luke 16, a rich man and a poor beggar named Lazarus both die.", ["lazarus_gate", "lazarus_dives"])
b("The beggar is “carried by the angels into *Abraham's bosom*.” The rich man, in Hades, is “in torments.”",
  "abraham_bosom",
  ("verse", "…the beggar died, and was carried by the angels into Abraham's bosom: the rich man also died, and was buried; and in hell he lift up his eyes, being in torments…", "LUKE 16:22-23"),
  p=0.4)
b("And between them, Abraham says, “there is a great *gulf* fixed.”", "dore_abyss",
  ("verse", "…between us and you there is a great gulf fixed…", "LUKE 16:26"), p=0.4, fx="hit")
b("The same realm of the dead. Two very different places. One of *comfort*. One of torment.", "lazarus_dives",
  ("triad", "COMFORT", "THE GULF", "TORMENT"), p=0.5)
b("Hold on to that gulf. Because now we're ready for the three answers.", "dore_abyss", p=0.5)

# ── IV · THREE ANSWERS ────────────────────────────────────────────────────────────────────────────
b("There are three answers you'll hear about those three days.", "codex_greek",
  ("chapter", "IV", "THREE ANSWERS"), ch="Three answers you'll hear")
b("The first: Jesus went to hell to *suffer*.", "dore_inferno", ("punch", "1 · HE SUFFERED IN HELL"), fx="hit")
b("It's preached on television to millions: the payment wasn't complete on the cross, so Jesus went down to the place of torment, was tortured by demons for three days, and was “born again” in hell.",
  ["tv_preacher_v", "dore_inferno2"])
b("It's dramatic. And it crashes into both of the sentences we kept.", "candle_v", p=0.3)
b("If the payment still had to be made in hell, why did He say “*It is finished*” before He died?",
  "k_cross_face2")
b("And if He was handed over to demons, why did He say “Father, into *thy* hands”?", "velazquez_cross", p=0.4)
b("The New Testament puts the payment in one place. Paul says God took our debt “out of the way, nailing it to his cross.” Peter says Jesus “bare our sins in his own body on the *tree*.”",
  ["crucifixion_zurb", "k_cross_sky"],
  ("verse", "Who his own self bare our sins in his own body on the tree…", "1 PETER 2:24"))
b("Not below the earth. On the *tree*.", "gerome_shadows", p=0.5)
b("The second answer: He *didn't go anywhere*.", "holbein_dead", ("punch", "2 · HE WENT NOWHERE"), fx="hit")
b("His body lay in the tomb, and that's all there is. Some believe the dead simply sleep until the resurrection. Others say His spirit went straight up to the Father.",
  ["k_tomb_closed", "clouds_v"])
b("This answer takes “It is finished” seriously. That's its strength.", "tissot_finished", p=0.2)
b("But it has to explain a verse it usually skips.", "bible_v", p=0.2)
b("On the day of Pentecost, Peter quotes Psalm 16 about Jesus and says: “his soul was *not left* in hell, neither his flesh did see corruption.”",
  ["pentecost", "peter"],
  ("verse", "…his soul was not left in hell, neither his flesh did see corruption.", "ACTS 2:31"), p=0.4)
b("*Not left* there. To not be left somewhere, you have to *be* there. Peter puts the body of Jesus in the tomb, and His soul in *Hades*.",
  "dore_limbo", ("triad", "BODY · TOMB", "SOUL · HADES"), p=0.4)
b("The third answer is the oldest one: Jesus went down to the realm of the dead as a *conqueror*.", "harrowing_durer",
  ("punch", "3 · HE WENT DOWN AS A CONQUEROR"), fx="hit")
b("It's one of the oldest Christian beliefs. In the Middle Ages it got a name: the *harrowing of hell*.",
  ["harrowing_angelico", "harrowing_duccio"])
b("In the Eastern church, its icon is the image of Easter itself.", "anastasis", p=0.2)
b("Christ standing on the broken doors of Hades. Locks and keys scattered under His feet. And His hands pulling *Adam and Eve* out of their tombs.",
  ["anastasis_feet", "anastasis_hands"])
b("Beautiful. But is it in the Bible, or only in the icons?", "anastasis", p=0.4)
b("Before we find out: which of these did you grow up hearing? Hell, the tomb, or the conqueror? Tell me in the *comments*. I read them all.",
  ["dore_inferno", "holbein_dead", "anastasis"], ("triad", "HELL", "THE TOMB", "THE CONQUEROR"), p=0.6)

# ── V · TODAY, IN PARADISE ────────────────────────────────────────────────────────────────────────
b("Let's go back to the cross. To the criminal.", "k_thieves", ("chapter", "V", "TODAY, IN PARADISE"),
  ch="Today, in paradise", fx="whoosh")
b("Two men were crucified with Jesus. One mocks Him. The other says: “Lord, remember me when thou comest into thy kingdom.”",
  ["k_thief_good", "tissot_thief"],
  ("verse", "Lord, remember me when thou comest into thy kingdom.", "LUKE 23:42"))
b("And Jesus answers: “Verily I say unto thee, To day shalt thou be with me in *paradise*.”", "k_cross_face",
  ("verse", "Verily I say unto thee, To day shalt thou be with me in paradise.", "LUKE 23:43"), p=0.6, fx="bell")
b("Paradise. Jesus could have said heaven. He chose a word with a *history*.", "eden_paint",
  ("word", "παράδεισος", "paradeisos", "a walled garden"), say="Paradise. Jesus could have said heaven. He chose a word with a history.")
b("It comes from old Persian: a *walled garden*. And when the Jews translated Genesis into Greek, centuries before Christ, they used this exact word for the garden of *Eden*.",
  ["persian_garden", "eden_paint2"], ("word", "παράδεισον ἐν Ἐδέμ", "paradeison en Edem", "GENESIS 2:8 · GREEK OLD TESTAMENT"))
b("The first garden had a gate that closed behind Adam. And cherubim with a flaming sword to *guard* it.",
  "expulsion_cole")
b("On the cross, the last Adam promises to open that gate again. Not to a priest. To a *thief*. That same day.",
  ["k_thief_good", "k_cross_sky"], p=0.6)
b("So where was Jesus on Friday? With that thief, in paradise. In the hands of the *Father*.", "sky_rays_v")
b("Not in torment. On the *comfort* side of the gulf.", "abraham_bosom", p=0.4)
b("Some Christians read paradise here as heaven itself. Paul uses the word that way. Others read it as Abraham's bosom, the place of rest among the dead. Either way, the answer is the same: He was not among the *damned*.",
  ["clouds_v", "abraham_bosom"])
b("But Peter tells us something else happened in those hours.", "peter", p=0.2, fx="whoosh")
b("Christ was “put to death in the flesh, but quickened by the Spirit: by which also he went and preached unto the *spirits in prison*.”",
  "harrowing_durer",
  ("verse", "…being put to death in the flesh, but quickened by the Spirit: by which also he went and preached unto the spirits in prison.", "1 PETER 3:18-19"),
  p=0.4)
b("In our study on Genesis 6, we saw who those spirits were: the rebels from the days of *Noah*.",
  ["fallen_bruegel", "deluge_dore"])
b("And Peter doesn't use the word he uses elsewhere in this letter for preaching the gospel. He uses *kēryssō*: to proclaim, like a royal herald.",
  "herald", ("word", "ἐκήρυξεν", "ekēryxen", "he proclaimed · as a herald"),
  say="And Peter doesn't use the word he uses elsewhere in this letter for preaching the gospel. He uses, kay-RUSS-oh: to proclaim, like a royal herald.")
b("Not a second chance. A *victory* announcement, in the deepest prison there is.", "dore_abyss", p=0.5)
b("And there's one more verse that almost nobody reads on Good Friday.", "candle_v2", p=0.2)
b("The moment Jesus died, Matthew says: “the earth did quake, and the rocks rent; and the graves were *opened*.”",
  ["k_quake", "k_quake2", "k_veil"],
  ("verse", "…and the earth did quake, and the rocks rent; and the graves were opened…", "MATTHEW 27:51-52"),
  p=0.3, fx="drop")
b("“And many bodies of the saints which slept arose, and came out of the graves *after his resurrection*, and went into the holy city, and appeared unto many.”",
  ["tissot_dead_rise", "tissot_dead_temple"],
  ("verse", "And many bodies of the saints which slept arose, and came out of the graves after his resurrection, and went into the holy city, and appeared unto many.", "MATTHEW 27:52-53"),
  p=0.5)
b("Only Matthew tells it. It's one of the strangest sentences in the Gospels.", "tissot_dead_temple")
b("But look at the timing. The graves *open* when He dies. The dead *walk out* when He rises.", "tomb_rock_v",
  ("triad", "HE DIES · GRAVES OPEN", "HE RISES · THE DEAD WALK"))
b("As if the doors of death broke the moment Jesus went *in*.", "anastasis_feet", p=0.8, fx="heart")

# ── VI · THE ANSWER ───────────────────────────────────────────────────────────────────────────────
b("So, where was Jesus for three days?", "k_tomb_closed", ("chapter", "VI", "THE ANSWER"), ch="The answer",
  fx="hit")
b("His *body* was in the tomb of a rich man, sealed and guarded by Rome.", ["k_guards", "tissot_guard"])
b("And He Himself went where every human soul goes at death: into the realm of the *dead*.", "dore_limbo")
b("But not as a prisoner. He went to the side of *comfort*, in His Father's hands, with a forgiven thief.",
  "abraham_bosom")
b("And from there, as a *king*, He announced to the rebels of the old world that their war was over.",
  "harrowing_angelico", p=0.4)
b("Paul sums it up with a line from Psalm 68: “When he ascended up on high, he *led captivity captive*.”",
  "paul_rembrandt",
  ("verse", "When he ascended up on high, he led captivity captive, and gave gifts unto men.", "EPHESIANS 4:8"))
b("And he adds: “he also descended first into the *lower parts of the earth*.”", "dore_abyss",
  ("verse", "…he also descended first into the lower parts of the earth.", "EPHESIANS 4:9"))
b("Some read that as His coming down from heaven to earth. Either way, Paul's point is the same: the One who went *lowest* now fills all things.",
  ["nativity", "sky_rays_v"])
b("And on the third day, before dawn, the stone *moved*.", ["k_resurrection", "grunewald_res"], p=0.4, fx="rise")
b("On Pentecost, Peter explains why: “because it was not possible that he should be *holden* of it.”",
  ["bloch_res", "pentecost"],
  ("verse", "Whom God hath raised up, having loosed the pains of death: because it was not possible that he should be holden of it.", "ACTS 2:24"),
  p=0.5)
b("Death got Him. And death couldn't *hold* Him.", ["k_tomb_open", "burnand_run"], ("punch", "DEATH COULDN'T HOLD HIM"),
  p=0.9, fx="bell")

# ── VII · THE KEYS ────────────────────────────────────────────────────────────────────────────────
b("Now let's jump to the last book of the Bible.", "patmos_bosch", ("chapter", "VII", "THE KEYS"),
  ch="The keys", fx="whoosh")
b("Some sixty years later, John is an old man, exiled on an island called *Patmos*.", ["patmos_sea_v", "patmos_velazquez"])
b("He sees the risen Jesus, and falls at His feet “as dead.”", "durer_candlesticks")
b("And Jesus lays His right hand on him and says:", "durer_candlesticks2", p=0.2)
b("“Fear not; I am the first and the last: I am he that liveth, and was dead; and, behold, I am alive for evermore, Amen; and have the *keys of hell and of death*.”",
  ["k_risen", "durer_candlesticks"],
  ("verse", "Fear not; I am the first and the last: I am he that liveth, and was dead; and, behold, I am alive for evermore, Amen; and have the keys of hell and of death.", "REVELATION 1:17-18"),
  p=0.7, fx="bell")
b("The *keys*. Remember the icon? The broken locks under His feet?", ["keys_v", "anastasis_feet"])
b("Jesus didn't go *around* death. He went *through* it. Into its house. And He came out holding the keys.",
  ["k_resurrection2", "grunewald_res"], p=0.6)
b("That's why Hebrews says He died “that through death he might destroy him that had the power of death… and deliver them who through fear of death were all their lifetime subject to bondage.”",
  ["bloch_res", "cemetery_v"],
  ("verse", "…that through death he might destroy him that had the power of death… and deliver them who through fear of death were all their lifetime subject to bondage.", "HEBREWS 2:14-15"),
  p=0.5)
b("*Fear of death.* The oldest prison in the world. Older than Rome. Older than Sheol.", "cemetery_v2",
  p=0.4)
b("And if you have buried someone you love, this is what those three days mean for you:", "candle_v", p=0.3)
b("The place where they went is not unknown territory to Jesus. He has *been* there. And He holds the keys.",
  ["k_magdalene", "dawn_v"], p=0.8, fx="heart")
b("That's why Paul can mock death itself: “O death, where is thy sting? O grave, where is thy *victory*?”",
  "sky_rays_v",
  ("verse", "O death, where is thy sting? O grave, where is thy victory?", "1 CORINTHIANS 15:55"), p=0.6, fx="hit")
b("And the first person Jesus took with Him through the open gate of paradise wasn't an apostle. It was a *thief* who asked to be remembered.",
  ["tissot_thief", "eden_paint2"], p=1.0)

# ── CLOSE ─────────────────────────────────────────────────────────────────────────────────────────
b("So, where was Jesus for three days?", "k_tomb_dawn", ("chapter", "VIII", "REMEMBER ME"),
  ch="Remember me", p=0.4)
b("Doing what He came to do. Going down to the lowest place there is, to bring us *up*.", ["harrowing_duccio", "anastasis_hands"],
  p=0.6)
b("Here's the invitation. This week, read Luke 23, from verse 39, to Luke 24, verse 12, in one sitting. Then Acts 2, verses 22 to 32. And finish in Revelation 1, verses 17 and 18.",
  ["bible_v", "candle_v"], ("challenge", ["Luke 23:39 – 24:12", "Acts 2:22-32", "Revelation 1:17-18"]),
  say="Here's the invitation. This week, read Luke 23, from verse 39, to Luke 24, verse 12, in one sitting. Then Acts 2, verses 22 to 32. And finish in Revelation 1, verses 17 and 18.")
b("And when you reach the thief's words, “*remember me*,” read them as your own prayer.", "tissot_thief", p=0.5)
b("If you're taking that challenge, comment the word “*KEYS*.”", "keys_v", ("punch", "COMMENT “KEYS”"), p=0.4)
b("And if you want to know who the spirits in prison were, our study on Genesis 6 is right here. *Subscribe*, and keep your Bible open.",
  "endscreen_bg", ("endscreen",), p=12.0, fx="bell")


# ── takes de filme: no máximo 2,8 s cada (render.FILM_MAX); onde o beat é longo, uma pintura completa o tempo ──
VIS = {
    3: ["k_death", "k_cross_light"],
    4: ["k_tomb_dawn"],
    11: ["k_thief_good", "k_thieves", "tissot_thief"],
    16: ["dore_inferno", "k_entomb", "mantegna"],
    18: ["jonah_dore", "sea_deep_v"],
    19: ["k_quake"],
    22: ["k_cross_wide", "mantegna"],
    24: ["k_soldiers", "lance_engr", "k_cross_face2"],
    26: ["k_pilate", "munkacsy_pilate"],
    27: ["k_cross_face", "crucifixion_crowd"],
    35: ["k_entomb", "tissot_joseph"],
    36: ["ciseri_tomb", "k_stone", "entomb_durer"],
    38: ["k_thieves", "caravaggio_entomb"],
    41: ["k_pharisees", "jonah_michelangelo"],
    51: ["k_caiaphas", "rabbi", "k_pharisees2"],
    52: ["k_pilate2", "munkacsy_pilate", "pilate_hands"],
    53: ["k_guards", "k_seal"],
    54: ["k_stone", "tissot_guard", "k_tomb_closed"],
    55: ["zund_emmaus", "emmaus_paint"],
    63: ["sea_deep_v", "jonah_lastman", "jonah_marble"],
    74: ["k_jesus_teach", "k_jesus_face"],
    82: ["tv_preacher_v", "dore_inferno2", "dore_inferno"],
    84: ["k_cross_face2", "velazquez_cross"],
    86: ["crucifixion_zurb", "k_cross_sky", "three_crosses"],
    89: ["k_tomb_closed", "clouds_v", "holbein_face"],
    101: ["k_thief_good", "three_crosses2", "tissot_thief"],
    102: ["k_cross_face", "eden_paint"],
    106: ["k_thief_good", "expulsion_cole", "k_cross_sky"],
    109: ["clouds_v", "abraham_bosom", "lazarus_gate"],
    116: ["k_quake", "k_quake2", "k_veil"],
    122: ["k_guards", "k_tomb_closed", "sepulchre_church"],
    129: ["k_resurrection", "grunewald_res"],
    131: ["k_tomb_open", "k_women", "burnand_run"],
    136: ["k_risen", "durer_candlesticks", "patmos_velazquez"],
    138: ["k_resurrection2", "k_tomb_jesus", "grunewald_res"],
    139: ["bloch_res", "anastasis2", "cemetery_v"],
    141: ["candle_v", "mater_dolorosa"],
    142: ["k_magdalene", "noli_paint"],
    146: ["harrowing_duccio", "anastasis_hands"],
}
for _i, _v in VIS.items():
    B[_i]["v"] = _v
