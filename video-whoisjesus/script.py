"""Who Is Jesus? Prophet, Messiah or God — what Judaism, Islam and Christianity say, and what Jesus said.
English documentary script (KJV quotes). Same structure as the channel's Genesis 6 and Three Days studies.

THESIS   Jesus never left the "good teacher" option open: in the earliest Gospel He does what only God does,
         and His enemies understood it exactly — He was condemned for one answer: "I am".
EMOTION  Guilt and the need to be forgiven: a prophet can tell you about forgiveness; only the One who was
         wronged can give it (Mark 2, the man lowered through the roof by four friends).
CURIOSITY Jesus is named 25 times in the Quran, Muhammad 4; the Talmud calls His miracles sorcery; the
         "passed by" of Mark 6:48 echoes God passing by Moses; Daniel 7:14 "serve" = the word for worship;
         Paul applies Isaiah 45:23 (God about Himself) to Jesus; Pliny (AD 112) and the Alexamenos graffito
         show Christians worshiping Jesus as God long before Nicaea.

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

TITLE = "Who Is Jesus?"

B = []


def b(t, v, card=None, p=0.35, say=None, fx=None, ch=None):
    B.append(dict(t=t, v=v if isinstance(v, list) else [v], card=card, p=p, say=say, fx=fx, ch=ch))


# ── COLD OPEN (gancho C) ──────────────────────────────────────────────────────────────────────────
b("Jesus is named in the Quran twenty-five times. Muhammad, only *four*.", ["quran_ms", "quran_ms2"],
  ("number", "25", "TIMES JESUS IS NAMED IN THE QURAN"), p=0.4, fx="hit")
b("The Quran calls Him the *Messiah*. A Word from God. Born of a virgin.", ["nativity", "quran_ms3"])
b("And yet it says He was not God. And that He never died on a *cross*.", "k_cross_sky", p=0.5)
b("The Talmud admits He did things no one could explain. It just calls them *sorcery*.", "talmud_page", p=0.4)
b("And more than two billion Christians call Him *God*.", ["church_v", "k_jesus_face"], p=0.4)
b("Together, these three faiths are more than half of humanity. They all agree He was *real*.", "crowd_v",
  ("number", "4 BILLION+", "PEOPLE IN FAITHS THAT SPEAK OF JESUS"))
b("They disagree on one question: *who* was He?", "k_jesus_teach", p=0.4, fx="whoosh")
b("A prophet? The Messiah? Or *God*?", ["k_jesus_face", "christ_pantocrator"],
  ("triad", "A PROPHET?", "THE MESSIAH?", "GOD?"), p=0.5, fx="hit")
b("Many people today say Jesus never claimed to be God. That the Church *made* Him God, three hundred years later.",
  "nicaea_icon")
b("But the answer exists. It's in the Bible. And in the mouths of His *enemies*.", "bible_v", p=0.4)
b("To get there, we'll climb onto a roof with four friends,", "tissot_roof", p=0.15)
b("watch a crowd pick up *stones* inside the temple,", "k_stones", p=0.15)
b("and hear a high priest tear his own *robe*.", "k_caiaphas", p=0.5)
b("Let's start with what all three agree on.", "title_bg", ("title", "WHO IS JESUS?", "PROPHET · MESSIAH · GOD"),
  p=1.2, fx="rise")

# ── I · WHAT EVERYONE AGREES ON ──────────────────────────────────────────────────────────────────
b("Start with the historians. Not Christians. A Jew and a Roman.", "josephus",
  ("chapter", "I", "WHAT EVERYONE AGREES ON"), ch="What all three agree on")
b("Around the year 93, the Jewish historian Josephus mentions “the brother of Jesus, who was called *Christ*, whose name was James.”",
  ["josephus", "josephus_ms"],
  ("verse", "…the brother of Jesus, who was called Christ, whose name was James…", "JOSEPHUS · ANTIQUITIES 20.200"))
b("Twenty years later, the Roman historian Tacitus writes that Christ “suffered the extreme penalty during the reign of Tiberius, at the hands of one of our procurators, *Pontius Pilate*.”",
  ["tacitus_ms", "k_pilate"],
  ("verse", "Christus… suffered the extreme penalty during the reign of Tiberius at the hands of one of our procurators, Pontius Pilatus…",
   "TACITUS · ANNALS 15.44"))
b("So the man is real. But what did He *do*?", "k_jesus_teach", p=0.3)
b("Here's what surprises people: His enemies never said “He did nothing.”", "k_pharisees", p=0.3, fx="hit")
b("In the Gospels, they say: “by the prince of the devils casteth he out *devils*.”", "k_pharisees2",
  ("verse", "He hath Beelzebub, and by the prince of the devils casteth he out devils.", "MARK 3:22"))
b("And centuries later, in a passage many scholars connect with Jesus, the Talmud says that on the eve of *Passover* they hanged Yeshu, because he practiced sorcery and led Israel astray.",
  "talmud_page",
  ("verse", "On the eve of Passover they hanged Yeshu… because he practiced sorcery and led Israel astray.",
   "BABYLONIAN TALMUD · SANHEDRIN 43a"),
  say="And centuries later, in a passage many scholars connect with Jesus, the Talmud says that on the eve of Passover they hanged Yeh-shoo, because he practiced sorcery and led Israel astray.")
b("And the Quran itself records the same charge: those who disbelieved said, “This is naught else than mere *magic*.”",
  "quran_ms2", ("verse", "…and those of them who disbelieved exclaimed: This is naught else than mere magic.",
                "QURAN 5:110 · PICKTHALL"))
b("Sorcery. Magic. Not *fiction*. Even His critics admitted something was happening.", "candle_v", p=0.5)
b("Six centuries after Jesus, the Quran arrives. And it gives Him titles it gives to no other prophet.",
  ["quran_ms", "quran_ms2"])
b("“The Messiah, Jesus son of Mary.” A *word* from God. “A spirit from Him.”", "quran_ms3",
  ("ref", "QURAN 3:45 · 4:171"))
b("It teaches that He was born of a virgin, spoke as a baby in the cradle, healed the blind, and raised the *dead*.",
  ["nativity", "k_healing"])
b("It even tells a miracle the Bible doesn't: Jesus shapes a bird out of clay, breathes into it, and it *flies*.",
  "birds_v", ("ref", "QURAN 3:49 · 5:110"))
b("The same miracle, with the boy Jesus making sparrows of clay, appears in a second-century writing outside the Bible: the Infancy Gospel of Thomas.",
  "codex_greek", p=0.4)
b("So: a real man. Remarkable deeds. A unique title. In their own way, all three faiths *agree*.",
  ["josephus", "talmud_page", "quran_ms"], ("triad", "A REAL MAN", "REMARKABLE DEEDS", "A UNIQUE TITLE"), p=0.5)
b("If you like studying the Bible with its history and its original languages, *subscribe* to the channel. It really helps a channel like this one grow.",
  ["bible_v", "candle_v"], ("subscribe",), p=0.6)

# ── II · THREE ANSWERS ────────────────────────────────────────────────────────────────────────────
b("And here they split.", "crowd_v", ("chapter", "II", "THREE ANSWERS"), ch="Three answers", fx="whoosh")
b("Judaism: Jesus was a Jewish teacher. But *not* the Messiah.", "synagogue", ("punch", "1 · NOT THE MESSIAH"),
  fx="hit")
b("Because the Messiah would rebuild the temple, gather the exiles, and bring *peace* to the whole world. And the world after Jesus didn't look like that.",
  ["temple_destruction", "jerusalem_roberts"])
b("In the twelfth century, the great rabbi Maimonides wrote that Jesus was not the Messiah. But he added something surprising: that through Christianity and Islam, the words of the Scriptures had spread to the far islands, preparing the world for the *King Messiah*.",
  "maimonides", ("ref", "MAIMONIDES · MISHNEH TORAH, KINGS 11:4"))
b("Islam: Jesus was one of the greatest prophets. The Messiah, even. But *only* a prophet.", "quran_ms2",
  ("punch", "2 · ONLY A PROPHET"), fx="hit")
b("The Quran tells Christians: “say not ‘Three’.” And about the cross: “they slew him not nor crucified him, but it appeared so unto them.”",
  ["quran_ms3", "k_cross_wide"],
  ("verse", "…they slew him not nor crucified him, but it appeared so unto them…", "QURAN 4:157 · PICKTHALL"))
b("And it calls associating a partner with God the one sin God will *not* forgive.", "quran_ms", ("ref", "QURAN 4:48"),
  p=0.4)
b("Christianity: Jesus is a prophet, the Messiah, and more. God the Son, in *flesh*.", "christ_pantocrator",
  ("punch", "3 · GOD IN THE FLESH"), fx="hit")
b("“In the beginning was the Word, and the Word was with God, and the Word was God… And the Word was made *flesh*.”",
  ["john_ms", "nativity"],
  ("verse", "In the beginning was the Word, and the Word was with God, and the Word was God… And the Word was made flesh, and dwelt among us…",
   "JOHN 1:1, 14"), p=0.5)
b("And this is why the question is so serious. All three can't be *right*.", "candle_v2", p=0.4)
b("If Jesus is God, the other two are wrong about the most important person in history. If He isn't, two billion Christians are worshiping a *man*.",
  ["christ_pantocrator", "crowd_v"], ("triad", "GOD", "OR A MAN"), p=0.5, fx="hit")
b("Which one did you grow up hearing? A teacher, a prophet, or God? Tell me in the *comments*. I read them all.",
  ["synagogue", "quran_ms2", "christ_pantocrator"], ("triad", "A TEACHER", "A PROPHET", "GOD"), p=0.6)
b("But first we have to test the most popular answer online: that Jesus never *claimed* to be God.", "k_jesus_teach")
b("That He was a humble teacher, and at the Council of Nicaea, in the year 325, the Church voted Him into *divinity*.",
  "nicaea_icon", ("ref", "COUNCIL OF NICAEA · AD 325"))
b("To test that, let's open the *earliest* Gospel. The one many scholars say has the most human Jesus of all: *Mark*.",
  "mark_ms", p=0.5)

# ── III · THE ROOF ────────────────────────────────────────────────────────────────────────────────
b("Mark, chapter 2. A town on the shore of Galilee: *Capernaum*.", ["galilee_v", "capernaum"],
  ("chapter", "III", "THE ROOF"), ch="Mark 2: the roof")
b("Jesus is teaching inside a house. It's so packed, nobody can even get near the *door*.", ["k_crowd", "tissot_roof"])
b("Then four men arrive, carrying a friend on a mat. He's *paralyzed*.", "tissot_roof2",
  ("verse", "And they come unto him, bringing one sick of the palsy, which was borne of four.", "MARK 2:3"))
b("They can't get in. So they climb onto the roof, break through it, and lower him down, right in front of Jesus.",
  "tissot_roof",
  ("verse", "…they uncovered the roof where he was: and when they had broken it up, they let down the bed wherein the sick of the palsy lay.",
   "MARK 2:4"))
b("Picture it. Dust falling on everyone. The whole room looking up. A man coming down through the *ceiling*.",
  "dust_light_v", p=0.4)
b("Everyone knows what he needs. He needs to *walk*.", "tissot_roof2", p=0.3)
b("But Jesus looks at him and says something no one expected: “Son, thy sins be *forgiven* thee.”",
  ["k_jesus_face", "tissot_roof"],
  ("verse", "When Jesus saw their faith, he said unto the sick of the palsy, Son, thy sins be forgiven thee.",
   "MARK 2:5"), p=0.6, fx="bell")
b("Some scribes are sitting there. And they think: “Why doth this man thus speak blasphemies? who can forgive sins but *God* only?”",
  "k_pharisees2",
  ("verse", "Why doth this man thus speak blasphemies? who can forgive sins but God only?", "MARK 2:7"))
b("And here's the thing: the scribes are *right*.", "k_pharisees", p=0.6, fx="hit")
b("If you hurt me, I can forgive you. But I can't forgive you for what you did to *someone else*.", "candle_v")
b("Only the one who was wronged can forgive. And Jesus forgives sins this man committed against God, as if Jesus were the one who was *wronged*.",
  "k_jesus_face", p=0.5)
b("A prophet can say: “God forgives you.” Jesus says: “*I* forgive you.”", "candle_v2",
  ("triad", "A PROPHET ANNOUNCES", "JESUS FORGIVES"), p=0.5)
b("Then He asks them: “Whether is it easier to say… Thy sins be forgiven thee; or to say, Arise, and take up thy bed, and walk?”",
  "k_jesus_teach",
  ("verse", "Whether is it easier to say to the sick of the palsy, Thy sins be forgiven thee; or to say, Arise, and take up thy bed, and walk?",
   "MARK 2:9"))
b("Anyone can *say* “your sins are forgiven.” Nobody can check it. So Jesus does the thing everyone *can* see.",
  "tissot_roof2", p=0.3)
b("“That ye may know that the Son of man hath power on earth to forgive sins… I say unto thee, Arise, and take up thy *bed*.”",
  ["k_healing", "k_healed"],
  ("verse", "But that ye may know that the Son of man hath power on earth to forgive sins, (he saith to the sick of the palsy,) I say unto thee, Arise, and take up thy bed…",
   "MARK 2:10-11"), fx="bell")
b("And the man stands up. Rolls up his mat. And walks out through the crowd that wouldn't let him *in*.",
  ["tissot_healed", "k_crowd"], p=0.5, fx="heart")
b("They all said: “We never saw it on this *fashion*.”", "k_crowd",
  ("verse", "…insomuch that they were all amazed, and glorified God, saying, We never saw it on this fashion.",
   "MARK 2:12"), p=0.4)
b("Notice what Jesus did *first*. They brought Him a broken body. He went for the *heart*.", "candle_v", p=0.6)
b("And in that same chapter, Mark slips in two more details.", "mark_ms", p=0.2)
b("Jesus calls Himself the *bridegroom*. In the Old Testament, the bridegroom of Israel is God Himself: “as the bridegroom rejoiceth over the bride, so shall thy God rejoice over thee.”",
  ["wedding_paint", "isaiah_scroll"],
  ("verse", "…and as the bridegroom rejoiceth over the bride, so shall thy God rejoice over thee.", "ISAIAH 62:5"))
b("And He ends the chapter saying: “the Son of man is Lord also of the *sabbath*.” The day God made, and God commanded.",
  "torah_scroll",
  ("verse", "Therefore the Son of man is Lord also of the sabbath.", "MARK 2:28"), p=0.4)
b("And this is the Gospel with the *most human* Jesus.", "k_jesus_face", p=0.6)

# ── IV · WHAT ONLY GOD DOES ───────────────────────────────────────────────────────────────────────
b("Two chapters later, Jesus is asleep in a boat.", "rembrandt_storm", ("chapter", "IV", "WHAT ONLY GOD DOES"),
  ch="What only God does")
b("A storm hits the Sea of Galilee. The boat is filling with water. And the disciples wake Him: “Master, carest thou not that we *perish*?”",
  ["storm_v", "rembrandt_storm_d"],
  ("verse", "…Master, carest thou not that we perish?", "MARK 4:38"))
b("He stands up and says to the sea: “Peace, be still.” And “there was a great *calm*.”", ["calm_sea_v", "delacroix_boat"],
  ("verse", "And he arose, and rebuked the wind, and said unto the sea, Peace, be still. And the wind ceased, and there was a great calm.",
   "MARK 4:39"), p=0.5, fx="drop")
b("The disciples were Jews. They knew the Psalms by heart. And Psalm 107 says this about *God*: “He maketh the storm a calm, so that the waves thereof are still.”",
  ["psalter_ms", "calm_sea_v"],
  ("verse", "He maketh the storm a calm, so that the waves thereof are still.", "PSALM 107:29"))
b("That's why they weren't relieved. They were *terrified*: “What manner of man is this, that even the wind and the sea obey him?”",
  "rembrandt_storm_d",
  ("verse", "And they feared exceedingly, and said one to another, What manner of man is this, that even the wind and the sea obey him?",
   "MARK 4:41"), p=0.5, fx="hit")
b("Two chapters later, He walks to them on the water. And Mark adds a detail almost everyone skips: He “would have *passed by* them.”",
  ["sea_night_v", "aivazovsky_walk"],
  ("verse", "…he cometh unto them, walking upon the sea, and would have passed by them.", "MARK 6:48"))
b("Pass them by? Why would He *pass by*?", "sea_night_v", p=0.3)
b("Because in Exodus, when God shows His glory to Moses, He says: “while my glory *passeth by*… I will put thee in a clift of the rock.”",
  "moses_rock",
  ("verse", "And it shall come to pass, while my glory passeth by, that I will put thee in a clift of the rock, and will cover thee with my hand while I pass by.",
   "EXODUS 33:22"))
b("And Job says that God alone “treadeth upon the waves of the sea… he *passeth on* also.”", ["sea_v", "job"],
  ("verse", "Which alone spreadeth out the heavens, and treadeth upon the waves of the sea… he passeth on also…",
   "JOB 9:8, 11"))
b("Walking on the sea. Passing by. And then He says to them, in Greek: *egō eimi*. “It is I.” Literally: “*I am*.”",
  "codex_greek", ("word", "ἐγώ εἰμι", "egō eimi", "“it is I” · literally “I am”"),
  say="Walking on the sea. Passing by. And then He says to them, in Greek: ego eimi. It is I. Literally: I am.")
b("Mark never writes the sentence “Jesus is God.” He *shows* you, and lets you put it together.", "mark_ms", p=0.6)

# ── V · I AM ──────────────────────────────────────────────────────────────────────────────────────
b("And in the Gospel of John, Jesus says it out loud. In the temple.", ["k_temple", "temple_model"],
  ("chapter", "V", "I AM"), ch="Before Abraham was, I am")
b("The argument is about Abraham. Jesus says: “Your father Abraham rejoiced to see my day: and he saw it, and was glad.”",
  ["k_jesus_teach", "abraham_stars"],
  ("verse", "Your father Abraham rejoiced to see my day: and he saw it, and was glad.", "JOHN 8:56"))
b("They mock Him: “Thou art not yet fifty years old, and hast thou seen *Abraham*?”", "k_pharisees",
  ("verse", "Thou art not yet fifty years old, and hast thou seen Abraham?", "JOHN 8:57"))
b("And Jesus answers in five words: “Before Abraham was, *I am*.”", "k_jesus_face",
  ("verse", "Verily, verily, I say unto you, Before Abraham was, I am.", "JOHN 8:58"), p=0.8, fx="bell")
b("Not “I was.” *I am*.", "candle_v2", ("punch", "I AM"), p=0.6, fx="hit")
b("In Greek, Abraham “came to be.” Jesus simply *is*. The created and the eternal, in one sentence.", "codex_greek2",
  ("word", "πρὶν Ἀβραὰμ γενέσθαι ἐγὼ εἰμί", "prin Abraam genesthai egō eimi", "before Abraham came to be, I am"),
  say="In Greek, Abraham came to be. Jesus simply is. The created and the eternal, in one sentence.")
b("And every Jew in that temple knew where that name came from. A bush that burned, and was not *consumed*.",
  ["burning_bush", "embers_v"])
b("“And God said unto Moses, I AM THAT I AM… Thus shalt thou say unto the children of Israel, *I AM* hath sent me unto you.”",
  "burning_bush",
  ("verse", "And God said unto Moses, I AM THAT I AM: and he said, Thus shalt thou say unto the children of Israel, I AM hath sent me unto you.",
   "EXODUS 3:14"), p=0.6)
b("Now watch their reaction. It's the best commentary on this verse ever written:", "k_pharisees2", p=0.2)
b("“Then took they up *stones* to cast at him.”", ["k_stones", "stones_v"],
  ("verse", "Then took they up stones to cast at him: but Jesus hid himself, and went out of the temple…", "JOHN 8:59"),
  p=0.6, fx="hit")
b("The law of Moses had one penalty for blaspheming the name of God: “all the congregation shall certainly *stone* him.”",
  "torah_scroll",
  ("verse", "And he that blasphemeth the name of the LORD, he shall surely be put to death, and all the congregation shall certainly stone him…",
   "LEVITICUS 24:16"))
b("If Jesus had meant “I'm a good teacher,” nobody picks up a rock. They understood Him *perfectly*.", "stones_v",
  p=0.5)
b("Two chapters later, it happens again. Jesus says: “I and my Father are one.” And again, they pick up stones.",
  ["k_jesus_teach", "k_stones"],
  ("verse", "I and my Father are one. Then the Jews took up stones again to stone him.", "JOHN 10:30-31"))
b("He asks them why. And they answer: “For a good work we stone thee not; but for blasphemy; and because that thou, being a man, makest thyself *God*.”",
  "k_pharisees",
  ("verse", "For a good work we stone thee not; but for blasphemy; and because that thou, being a man, makest thyself God.",
   "JOHN 10:33"), p=0.5)
b("His enemies said it *for* Him.", "candle_v", p=0.8)

# ── VI · THE VERDICT ──────────────────────────────────────────────────────────────────────────────
b("Which brings us to the night He was arrested.", ["k_arrest", "night_v"], ("chapter", "VI", "THE VERDICT"),
  ch="The verdict", fx="whoosh")
b("He stands before the Sanhedrin, the supreme council of Israel. The witnesses contradict each other. And Jesus says *nothing*.",
  ["k_caiaphas", "tissot_caiaphas"])
b("So the high priest asks Him directly: “Art thou the Christ, the Son of the Blessed?”", "k_caiaphas",
  ("verse", "Again the high priest asked him, and said unto him, Art thou the Christ, the Son of the Blessed?",
   "MARK 14:61"))
b("One word could have saved His life. *No*.", "candle_v2", p=0.6, fx="drop")
b("“And Jesus said, *I am*: and ye shall see the Son of man sitting on the right hand of power, and coming in the clouds of heaven.”",
  ["k_jesus_face", "clouds_v"],
  ("verse", "And Jesus said, I am: and ye shall see the Son of man sitting on the right hand of power, and coming in the clouds of heaven.",
   "MARK 14:62"), p=0.6, fx="bell")
b("Every scholar in that room knew the passage He was quoting. *Daniel 7*.", "daniel_vision", p=0.2)
b("“One like the Son of man came with the clouds of heaven… And there was given him dominion, and glory, and a kingdom, that all people, nations, and languages, should *serve* him.”",
  ["daniel_vision", "clouds_v"],
  ("verse", "…one like the Son of man came with the clouds of heaven… And there was given him dominion, and glory, and a kingdom, that all people, nations, and languages, should serve him…",
   "DANIEL 7:13-14"))
b("And the Aramaic word for “serve” there is the same word Daniel uses for *worshiping* a god.", "daniel_ms",
  ("word", "פְּלַח", "pelach", "to serve · to worship (Daniel 3:28 · 7:14)"),
  say="And the Aramaic word for serve there is the same word Daniel uses for worshiping a god.")
b("Jesus didn't just say “I'm the Messiah.” He said: I'm the one who sits beside God, comes on the clouds, and receives the *worship* of every nation.",
  "christ_pantocrator", p=0.5)
b("“Then the high priest rent his clothes, and saith… Ye have heard the *blasphemy*.”",
  ["k_caiaphas2", "tissot_caiaphas"],
  ("verse", "Then the high priest rent his clothes, and saith, What need we any further witnesses? Ye have heard the blasphemy…",
   "MARK 14:63-64"), fx="hit")
b("“And they all condemned him to be guilty of *death*.”", "k_sanhedrin",
  ("verse", "…And they all condemned him to be guilty of death.", "MARK 14:64"), p=0.6)
b("Jesus wasn't condemned for healing. Not for teaching love. He was condemned for *who He said He was*.",
  ["k_cross_face", "gerome_shadows"], ("punch", "CONDEMNED FOR ONE ANSWER"), p=0.5, fx="hit")
b("And He could have stopped it with one word. He *didn't*.", "k_cross_sky", p=0.8)

# ── VII · THE FIRST WORSHIPERS ────────────────────────────────────────────────────────────────────
b("So what about Nicaea? Did the Church invent all this three hundred years later?", "nicaea_icon",
  ("chapter", "VII", "THE FIRST WORSHIPERS"), ch="Did the Church invent it?")
b("Go back to the very first days. A week after the resurrection, the disciple who doubted most, *Thomas*, sees the wounds.",
  ["k_risen", "caravaggio_thomas"])
b("And he says: “My Lord and my *God*.”", "caravaggio_thomas",
  ("verse", "And Thomas answered and said unto him, My Lord and my God.", "JOHN 20:28"), p=0.6, fx="bell")
b("A Jew, saying to a man: *my God*. And Jesus doesn't correct him.", "caravaggio_thomas_d", p=0.5)
b("About twenty-five years after the cross, Paul quotes what many scholars believe was an early Christian hymn:",
  "paul_rembrandt", p=0.15)
b("“That at the name of Jesus every knee should bow… And that every tongue should confess that Jesus Christ is *Lord*.”",
  ["kneel_v", "paul_rembrandt"],
  ("verse", "That at the name of Jesus every knee should bow… And that every tongue should confess that Jesus Christ is Lord, to the glory of God the Father.",
   "PHILIPPIANS 2:10-11"))
b("Now read the verse Paul is echoing. Isaiah 45. And notice who is speaking: “I am God, and there is none else… unto *me* every knee shall bow, every tongue shall swear.”",
  "isaiah_scroll",
  ("verse", "…for I am God, and there is none else. I have sworn by myself… That unto me every knee shall bow, every tongue shall swear.",
   "ISAIAH 45:22-23"), fx="hit")
b("Paul takes a sentence God says about *Himself*, and says it about Jesus.", "candle_v2", p=0.6)
b("Around the year 112, a Roman governor named Pliny writes to the emperor about the Christians he's been interrogating.",
  ["trajan_bust", "pliny_ms"])
b("He reports that they meet before dawn and sing a hymn “to Christ, as to a *god*.”", "pliny_ms",
  ("verse", "…they were accustomed to meet on a fixed day before dawn and sing a hymn to Christ, as to a god…",
   "PLINY THE YOUNGER · LETTERS 10.96"))
b("And on a wall in Rome, someone scratched a cartoon to mock a Christian: a man worshiping a crucified figure with the head of a *donkey*.",
  "alexamenos")
b("Underneath, in Greek: “Alexamenos worships his *god*.”", "alexamenos_d",
  ("word", "ΑΛΕΞΑΜΕΝΟΣ ΣΕΒΕΤΕ ΘΕΟΝ", "Alexamenos sebete theon", "“Alexamenos worships [his] god”"),
  say="Underneath, in Greek: Alexamenos worships his god.")
b("The mockers knew exactly what Christians believed. Long before *Nicaea*.", "alexamenos", p=0.4)
b("Nicaea didn't invent the divinity of Jesus. It *defended* what Christians had been singing for almost three hundred years.",
  ["nicaea_icon", "candle_v"], p=0.8, fx="heart")

# ── VIII · WHOM SAY YE? ───────────────────────────────────────────────────────────────────────────
b("So, who is Jesus?", "k_jesus_face", ("chapter", "VIII", "WHOM SAY YE?"), ch="Whom say ye that I am?", p=0.4)
b("Here's what the evidence leaves us with: Jesus never left the “good teacher” option *open*.", "k_jesus_teach",
  p=0.4)
b("C. S. Lewis put it this way: a man who said what Jesus said wouldn't be a great moral teacher. He'd be a liar, a lunatic, or *Lord*.",
  "candle_v", ("triad", "LIAR", "LUNATIC", "LORD"), p=0.5)
b("A liar doesn't die for a lie he could have escaped with one word. A lunatic doesn't give the world the Sermon on the Mount.",
  ["k_cross_face", "sermon_mount"], p=0.4)
b("And the Bible doesn't make you choose between prophet, Messiah, and God. It says He is *all three*.",
  "christ_pantocrator", ("triad", "THE PROPHET", "THE MESSIAH", "GOD WITH US"), p=0.5)
b("In the end, Jesus didn't ask the crowds what they thought. He asked His *friends*.", "k_disciples", p=0.3)
b("“But whom say ye that I am?”", "k_jesus_face",
  ("verse", "He saith unto them, But whom say ye that I am?", "MATTHEW 16:15"), p=0.8, fx="bell")
b("Remember the man on the roof? He came for his legs. Jesus gave him his legs. But first, He gave him something only *God* can give.",
  "tissot_roof", p=0.5)
b("If you're carrying something you've never been able to forgive yourself for, a prophet can tell you about forgiveness. Jesus can *give* it to you.",
  ["candle_v2", "dawn_v"], p=0.8, fx="heart")
b("And maybe you're one of the four friends. Someone you love can't get to Jesus on their own. Then do what they did. Carry them. Even if you have to break a *roof*.",
  "tissot_roof2", p=0.6)
b("Here's the invitation. This week, read the Gospel of Mark. Sixteen chapters. About two a day.",
  ["bible_v", "mark_ms"], ("challenge", ["The Gospel of Mark", "16 chapters", "About 2 a day"]))
b("Every time someone in the story asks “who is this?”, stop. And answer it *yourself*.", "candle_v", p=0.5)
b("If you're taking that challenge, comment the words “*I AM*.”", "candle_v2", ("punch", "COMMENT “I AM”"), p=0.4)
b("And if you want to know where Jesus was in the three days after the cross, that study is right here. *Subscribe*, and keep your Bible open.",
  "endscreen_bg", ("endscreen",), p=12.0, fx="bell")


# ── takes de filme: no máximo 2,8 s cada (render.FILM_MAX); onde o beat é longo, uma pintura completa o tempo ──
VIS = {
    2: ["k_cross_sky", "quran_ms3"],
    6: ["k_crowd2", "k_jesus_teach"],
    18: ["k_pharisees", "k_healing"],
    19: ["k_pharisees2", "tissot_annas"],
    20: ["talmud_munich", "talmud_page"],
    26: ["clay_birds"],
    27: ["codex_greek", "clay_birds_d"],
    33: ["maimonides", "maimonides_ms", "codex_greek2", "quran_ms"],
    42: ["crowd_v", "k_jesus_teach"],
    47: ["k_mats", "tissot_roof2"],
    52: ["k_pharisees2", "rabbi"],
    55: ["k_jesus_face", "vandyck_d"],
    57: ["k_jesus_teach", "tissot_roof"],
    59: ["k_healed", "k_mats", "vandyck_d"],
    61: ["k_crowd2", "capernaum"],
    66: ["k_jesus_face", "mark_portrait"],
    72: ["sea_night_v", "aivazovsky_walk"],
    73: ["walk_etching"],
    74: ["moses_rock", "torah_scroll"],
    80: ["k_pharisees", "abraham_stars"],
    81: ["k_temple", "k_jesus_face"],
    86: ["k_pharisees2", "temple_model"],
    89: ["stones_v", "tissot_annas"],
    90: ["k_jesus_teach", "temple_model", "k_stones"],
    91: ["k_pharisees", "rabbi"],
    95: ["k_caiaphas", "durer_caiaphas"],
    101: ["daniel_drost", "christ_pantocrator"],
    103: ["k_sanhedrin", "durer_caiaphas"],
    105: ["k_cross_sky", "k_cross_wide"],
    112: ["isaiah_scroll", "sky_rays_v"],
    116: ["alexamenos_photo", "alexamenos"],
    121: ["k_jesus_teach", "bible_v"],
    125: ["k_disciples", "galilee_v"],
    127: ["tissot_healed", "tissot_roof"],
    129: ["k_mats", "tissot_roof2"],
}
for _i, _v in VIS.items():
    B[_i]["v"] = _v
