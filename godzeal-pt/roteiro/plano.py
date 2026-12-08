# Plano de cenas do vídeo "Se você caiu de novo."
# Cada bloco: (texto, destaque, tipo, cena em PT, busca no Pexels em EN)
#   destaque: palavra(s) em serifa itálica ("" = sem destaque; usar em ~1 a cada 3 blocos)
#   tipo: "banco" (Pexels, grátis) | "ia" (só clipes já gerados; não gerar novos)
#
# Família visual: DOCUMENTAL + PELÍCULA (a do vídeo de 714 mil views do GODZEAL).
# Cenas de vida real como metáfora, nunca literais: gente comum, rua, trabalho manual,
# animais, mãos, idosos, crianças, barcos, campo. Rostos podem aparecer.
# Luz quente de fim de tarde ou manhã; noite só nos momentos de culpa.

BLOCOS = [
 # --- gancho: a madrugada depois da queda
 ("São três da manhã e você está olhando para o teto.", "", "ia", "jovem deitado no escuro com o celular", "man lying awake in bed at night"),
 ("A tela já apagou. A vergonha, não.", "vergonha", "banco", "celular virado na cama, quarto escuro", "phone on bed dark room night"),
 ("Você conhece bem esse silêncio.", "", "banco", "rua vazia à noite com um poste", "empty street at night street lamp"),
 ("É o silêncio de quem fez de novo aquilo que jurou abandonar.", "de novo", "ia", "jovem solta o celular e põe a cabeça nas mãos", "man head in hands dark room"),
 ("E agora vem a pergunta que dói mais do que a queda:", "", "banco", "chuva escorrendo na janela, luzes da cidade", "rain on window city lights night"),
 ("\"Será que Deus ainda me quer?\"", "ainda me quer?", "banco", "idoso sentado sozinho à beira d'água no fim de tarde", "old man sitting alone by the water sunset"),
 ("Você foge da oração. Foge da Bíblia. Foge até do culto no domingo.", "", "banco", "porta de igreja fechada", "old church door closed"),
 ("Não porque deixou de crer.", "", "banco", "vela acesa numa igreja", "candle burning church"),
 ("Mas porque não sabe como olhar para Ele depois disso.", "olhar", "banco", "homem olhando para baixo no meio da multidão", "man walking alone in crowd looking down"),
 # --- virada
 ("Escuta o que eu vou te dizer.", "", "banco", "nascer do sol sobre telhados", "sunrise over rooftops"),
 ("Essa voz que diz que você não tem mais volta não vem de Deus.", "não vem de Deus", "banco", "gari varrendo a rua de manhã cedo", "street sweeper early morning"),
 ("O inimigo é quem te tenta antes da queda e te acusa depois dela.", "acusa", "banco", "nuvens de tempestade se aproximando", "storm clouds approaching"),
 ("Antes, ele diz: \"é só mais uma vez.\"", "", "banco", "luzes de neon numa rua à noite", "neon lights street night"),
 ("Depois, ele diz: \"olha só quem você é.\"", "quem você é", "banco", "reflexo numa poça d'água", "reflection in puddle street"),
 ("Ele quer que a sua culpa te afaste do único lugar onde existe cura.", "cura", "banco", "homem caminhando sozinho por uma estrada", "man walking alone on country road"),
 # --- versículo
 ("Romanos 8:1 diz: \"Portanto, agora nenhuma condenação há para os que estão em Cristo Jesus.\"", "nenhuma condenação", "banco", "páginas de uma Bíblia antiga", "old bible pages close up"),
 ("Lê de novo. Devagar.", "", "banco", "mãos segurando a Bíblia aberta", "hands holding open bible"),
 ("Não está escrito \"para quem nunca caiu\".", "", "banco", "criança caindo enquanto aprende a andar de bicicleta", "child learning to ride bicycle falls"),
 ("Está escrito \"para os que estão em Cristo\".", "em Cristo", "banco", "pai segurando a mão do filho pequeno", "father holding child hand walking"),
 ("A sua segurança nunca esteve no seu desempenho. Ela está na cruz.", "cruz", "banco", "cruz no alto de uma igreja ao pôr do sol", "church cross sunset"),
 # --- Pedro
 ("Pensa em Pedro.", "Pedro", "banco", "pescadores num barco de madeira de manhã", "fishermen wooden boat morning"),
 ("Ele jurou que morreria por Jesus.", "", "banco", "pescador puxando a rede", "fisherman pulling net"),
 ("E, na mesma noite, negou três vezes que o conhecia.", "três vezes", "banco", "pessoas aquecendo as mãos numa fogueira à noite", "people warming hands fire night"),
 ("Quando o galo cantou, Jesus se virou e olhou para ele.", "", "banco", "galo cantando ao amanhecer", "rooster crowing morning"),
 ("Não foi um olhar de desprezo. Foi o olhar de quem já sabia, e amava mesmo assim.", "amava", "banco", "avô abraçando o neto", "grandfather hugging grandson"),
 ("Depois da ressurreição, Jesus não foi atrás de outro discípulo.", "", "banco", "sol nascendo sobre o mar", "sunrise over the sea"),
 ("Ele foi atrás de Pedro.", "Pedro", "banco", "homem caminhando na beira da praia ao amanhecer", "man walking on beach shore dawn"),
 ("Perguntou três vezes: \"Tu me amas?\"", "Tu me amas?", "banco", "dois amigos sentados juntos olhando a água", "two friends sitting together by the water"),
 ("Uma pergunta para cada negação.", "", "banco", "ondas chegando na areia", "waves on sand shore"),
 ("Deus não estava apagando Pedro da história. Estava restaurando.", "restaurando", "banco", "mãos de artesão consertando madeira", "carpenter hands restoring wood"),
 # --- graça sem licença
 ("Provérbios 24:16 diz: \"Sete vezes cairá o justo, e se levantará.\"", "se levantará", "banco", "Bíblia aberta à luz de vela", "open bible candle light"),
 ("O justo não é quem nunca cai. É quem se levanta.", "", "banco", "criança se levantando depois de cair", "child gets up after falling"),
 ("Mas entenda: a graça que te perdoa é a mesma que te tira de lá.", "te tira de lá", "banco", "mão estendida ajudando alguém a levantar", "helping hand pulling someone up"),
 ("Cair no meio da luta é diferente de desistir dela.", "", "banco", "homem subindo uma ladeira correndo", "man running uphill"),
 ("Se ainda dói ter caído, é porque o Espírito Santo ainda está falando com você.", "Espírito Santo", "banco", "vento no capim alto", "wind blowing tall grass"),
 # --- passos práticos
 ("Então não se esconda Dele. A vergonha cresce no escondido.", "", "banco", "pessoa saindo da sombra para a luz numa porta", "person stepping out of doorway into sunlight"),
 ("Não espere se sentir digno para orar. Ninguém nunca foi.", "digno", "banco", "homem simples orando de olhos fechados", "old man praying eyes closed"),
 ("Confesse. Pelo nome. Sem desculpa.", "", "banco", "mãos juntas em oração", "praying hands close up"),
 ("1 João 1:9 diz: \"Se confessarmos os nossos pecados, ele é fiel e justo para nos perdoar.\"", "fiel e justo", "banco", "Bíblia aberta numa mesa de madeira", "open bible wooden table"),
 ("Depois, corte o caminho que te levou até lá.", "", "banco", "porta se fechando", "door closing"),
 ("Apague o que precisa ser apagado. Conte para alguém de confiança.", "alguém", "banco", "dois amigos conversando num banco", "two friends talking on bench"),
 ("Não ande sozinho no escuro onde você sempre cai.", "", "banco", "estrada com postes à noite", "road street lights night"),
 # --- fechamento
 ("E amanhã cedo, quando a vergonha tentar acordar antes de você,", "", "banco", "luz da manhã entrando no quarto", "morning light bedroom window"),
 ("lembre: as misericórdias Dele se renovam a cada manhã.", "a cada manhã", "banco", "abrindo a janela para o sol", "opening window morning sun"),
 ("Você não é o seu pior dia.", "", "banco", "idoso sorrindo na luz do sol", "old man smiling sunlight"),
 ("O pai do filho pródigo não esperou ele chegar. Ele correu.", "correu", "banco", "pai correndo para abraçar o filho", "father running to hug son"),
 ("E Ele está correndo na sua direção agora.", "", "banco", "pessoa correndo pelo campo em direção à câmera", "person running toward camera field"),
 ("Levanta. Volta para casa.", "casa", "banco", "casa com luz acesa ao entardecer", "house with warm lights at dusk"),
]
