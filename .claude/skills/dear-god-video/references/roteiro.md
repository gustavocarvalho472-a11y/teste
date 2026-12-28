# Roteiro

Duração: 10 a 16 minutos, 1.500 a 2.400 palavras em inglês (a voz faz perto de 150 por minuto). Mais importante que o tamanho é não ter trecho que só enche.

## Espinha (foi a do A1)
| Trecho | Função | No A1 |
|---|---|---|
| 0:00 a 0:10 | Contraste em duas frases, sem saudação nem nome do canal | "Everyone talks about the angels who fell. Almost no one asks about the women." |
| até 0:40 | Prova de que a resposta existe **e** de que há um problema nela | "in a single line… but the manuscripts don't agree on how it ends" |
| título | A pergunta do título, falada | |
| cap. I | A base que todos conhecem, lida com atenção aos verbos | Gênesis 6 |
| cap. II a IV | Fatos, um por cena; cada capítulo fecha uma dúvida e abre outra maior | casa, sentença, culpa |
| virada, perto de 60% | A leitura óbvia é defendida de verdade e depois desmontada | "Plenty of videos stop right there." |
| cap. VI | A resposta, com a prova na tela | grego x etíope |
| volta | Repete a pergunta e responde em uma frase honesta | "The Bible doesn't say." |
| emoção | Outra história da Bíblia que responde ao que doeu | Agar: "God doesn't forget." |
| pergunta | Pede uma palavra no comentário: A ou B | "Sirens, or peaceful?" |
| gancho | Abre o próximo vídeo e deixa 12 s de tela final | "The flood should have ended them. It didn't." |

## O que segura
- **Promessa que volta.** Plante 3 ou 4 coisas cedo e pague cada uma minutos depois. Anote o par "plantou em / pagou em".
- **Trocar a pergunta no meio.** Quando a primeira já está respondida, nasce uma melhor: não "o que houve", mas "por que ninguém perguntou".
- **Defender o outro lado** com nome e fonte antes de responder. Quem discorda continua assistindo.
- **Curta depois de longa.** "Two hundred women walk into the story, and it doesn't tell us one name." Ponto. "Not one."
- **Imagem simples para ideia difícil:** duas palavras gregas a poucas letras de distância.
- **Pedido de inscrição** uma vez, perto de 40%, logo antes de uma virada, e ligado ao motivo de quem assiste.
- **Outro vídeo citado** só quando a dúvida nasce dele, e sempre entendível para quem chegou agora.

## Vetos
"What if I told you", "in this video we will", saudação, resumo do que virá, adjetivo sem fato, "scholars say" sem nome, três perguntas seguidas, conclusão que promete mais do que a fonte dá. Leia em voz alta: se parece texto de blog, reescreva como fala.

## Honestidade
- Bíblia: referência exata, KJV entre aspas. Se resumir, não use aspas.
- Enoque e outros: diga que não são Escritura para a maioria das igrejas e que a Igreja Etíope guarda Enoque no cânon.
- Reconstrução ou imaginação: "that part is my imagination".
- Sua opinião: "that's what I find most likely", com o motivo.

## Formato do arquivo
```python
(capítulo, EN, PT, ideia de imagem, tipo de cena, som)
```
- Uma linha = uma cena, de 3 a 10 s. Um vídeo de 10 min tem perto de 75.
- `|` pausa e quebra de frase. `||` pausa longa, para a frase pesar.
- `*palavra*` é o que cresce na tela e puxa o impacto do som. Uma por cena, duas no máximo, **as mesmas nas duas línguas e no mesmo número de frases**: as cenas usam "frase 2" e "palavra-chave 0" para as duas.
- As colunas 4 a 6 decidem a direção antes de programar. Varie o tipo: nunca duas cenas seguidas com a mesma solução.
- `PAUSA = {cena: segundos}` dá tempo à imagem depois da fala. A última cena leva 12 a 13 s de tela final.
- `CAPITULOS` vira a lista da descrição (`dg P capitulos en`).
- `OUTRA_VOZ` = cenas de citação, lidas pela segunda voz. `FALA_PT = {'Enoque': 'Enóqui'}` ensina pronúncia ao Kokoro.
- O português é adaptado para soar falado, não traduzido palavra por palavra.

Antes de mostrar ao usuário, rode `dg P falas` (tamanho e custo) e confira: cada promessa foi paga? a resposta do título está lá, com fonte? dá para cortar 10%?
