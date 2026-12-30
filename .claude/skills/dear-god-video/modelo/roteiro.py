# Uma linha por cena: (capítulo, EN, PT, ideia de imagem, tipo de cena, som[, [(hebraico, como se lê, en, pt)]])
# |  = troca de frase na tela    || = pausa    *x* = palavra-chave (cresce na tela, 1 ou 2 por cena, marcada nas DUAS línguas)
NOME = 'modelo'
FLUI = True   # a voz lê a frase inteira; '|' só troca o texto na tela, '||' é pausa
CAPITULOS = {0: ('The question', 'A pergunta'), 1: ('Chapter One: After That', 'Capítulo Um: Depois Disso'), 9: ('Next', 'A seguir')}
OUTRA_VOZ = {4}          # cenas de citação, lidas pela segunda voz
PAUSA = {2: 1.6, 5: 12.}  # respiro em segundos depois da cena, quando a imagem precisa de tempo (a última = tela final)
R = [
    (0, 'The *flood* should have ended them. ||', 'O *dilúvio* devia ter acabado com eles. ||', 'mar escuro, gravura do dilúvio', 'imagem cheia', 'grave longo'),
    (0, 'So why, centuries later, are there still *giants*? ||', 'Então por que, séculos depois, ainda existem *gigantes*? ||', 'cabeça colossal entrando de baixo', 'palavra atrás da estátua', 'golpe'),
    (1, 'Genesis answers in *four words*.', 'Gênesis responde em *quatro palavras*.', 'cartela de capítulo', 'capítulo', 'abertura de capítulo'),
    (1, 'Twelve spies walk into Canaan. | Ten come back *shaking*.', 'Doze espiões entram em Canaã. | Dez voltam *tremendo*.', '12 pontos, 10 apagam', 'número', 'tiques'),
    (1, '"And we were in our own sight as *grasshoppers*." ||', '"E éramos aos nossos olhos como *gafanhotos*." ||', 'Números 13:33 em papel', 'citação', 'coração'),
    (9, "So who let them back *in*? | That's the *next one*.", 'Então quem deixou eles *voltarem*? | Esse é o *próximo*.', 'tela final', 'tela final', 'trilha abre'),
]
HEB = {i: r[6] for i, r in enumerate(R) if len(r) > 6}; R = [r[:6] for r in R]   # hebraico de cada cena, para o ROTEIRO.html
