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

## Como a frase corre (o que mais importa para a voz)
O primeiro roteiro de Moisés foi recusado por estar "travado, com cara de IA": frase curta, ponto, frase curta, ponto. Na narração isso vira soluço. A régua agora são três roteiros do "Abra a Bíblia!", medidos palavra por palavra:

| | Ele | Recusado | Refeito |
|---|---|---|---|
| Palavras por frase, em média | 10 a 12 | 7,6 | 14 |
| Frases de até 4 palavras | 9 a 15% | 25% | 5 a 7% |
| Frases de 15 ou mais | 19 a 28% | 7% | 40% |

- **Uma ideia puxa a outra dentro da frase:** porque, só que, mas, então, aí, até que, e. "He goes up on his own two feet, knowing he's not coming down, because God had already told him."
- **Conte, não anuncie.** Quem fez o quê, onde, em ordem, como numa conversa. Nada de manchete atrás de manchete, "It's not X. It's Y." em série, nem efeito dramático em toda linha.
- **A frase curta é rara**, e por isso pesa: uma depois de um trecho longo, nunca três seguidas.
- **Versículo e explicação juntos:** apresenta em meia frase, lê, e diz na hora o que aquilo quer dizer.
- **Leia só o português, sem parar.** Se tropeçar ou soar como legenda de post, junte as frases. `dg P falas` mostra os números acima.

### Estrutura dele, para seguir com as nossas palavras
1. **Entra direto numa página da Bíblia** e conta três ou quatro fatos ligados, até a contradição aparecer sozinha. A pergunta do título fecha o primeiro minuto.
2. **Diz por onde a resposta passa** com três coisas concretas (uma rocha, um livro, uma cobra), sem entregar.
3. **Volta ao começo:** "para entender o túmulo, a gente precisa voltar um pouco".
4. **"Guarde isso", e minutos depois "lembra do…?"** Três ou quatro vezes por vídeo. É o gancho principal dele.
5. **Primeiro pedido de inscrição entre 1:00 e 3:15**, em uma frase: quem é a pessoa que gosta disto + inscreva-se. Volta para a história na mesma respiração, com um motivo para ficar.
6. **Pergunta para os comentários entre 40% e 75%**, sobre o que ele acabou de contar, e emenda na parte mais forte.
7. **Fecho:** repete a pergunta e responde com honestidade, diz o que fica para a vida, convida a abrir a Bíblia em dois ou três capítulos, pede inscrição e sininho, e abre o próximo vídeo.

Siga a estrutura, nunca as frases dele: repetir texto de outro canal põe a monetização em risco.

## O que segura
- **Promessa que volta.** Plante 3 ou 4 coisas cedo e pague cada uma minutos depois. Anote o par "plantou em / pagou em".
- **Trocar a pergunta no meio.** Quando a primeira já está respondida, nasce uma melhor: não "o que houve", mas "por que ninguém perguntou".
- **Defender o outro lado** com nome e fonte antes de responder. Quem discorda continua assistindo.
- **Imagem simples para ideia difícil:** duas palavras gregas a poucas letras de distância.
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
(capítulo, EN, PT, ideia de imagem, tipo de cena, som[, hebraico])
```
- Uma linha = uma cena, de 5 a 15 s. Um vídeo de 15 min tem perto de 85.
- `FLUI = True` (padrão): `|` troca a frase **na tela** e a voz segue sem parar; `||` é a única pausa. Use `|` à vontade para o texto acompanhar a fala. Sem `FLUI`, a voz corta a cada `|`, como no A1 e no B4.
- `*palavra*` é o que cresce na tela e puxa o impacto do som. Uma por cena, duas no máximo, **as mesmas nas duas línguas e no mesmo número de frases**: as cenas usam "frase 2" e "palavra-chave 0" para as duas.
- As colunas 4 a 6 decidem a direção antes de programar. Varie o tipo: nunca duas cenas seguidas com a mesma solução.
- `PAUSA = {cena: segundos}` dá tempo à imagem depois da fala. A última cena leva 12 a 13 s de tela final.
- `CAPITULOS` vira a lista da descrição (`dg P capitulos en`).
- `OUTRA_VOZ` = cenas de citação, lidas pela segunda voz. `FALA_PT = {'Enoque': 'Enóqui'}` ensina pronúncia ao Kokoro.
- O português é adaptado para soar falado, não traduzido palavra por palavra.

Antes de mostrar ao usuário, rode `dg P falas` (tamanho, custo e ritmo) e `dg P leitura` (página com o texto corrido para ele ler no celular). Mande junto uma prova em áudio dos primeiros 2 ou 3 minutos nas duas línguas (`dg P kokoro en 0 16`): travado se descobre ouvindo. Confira: cada promessa foi paga? a resposta do título está lá, com fonte? dá para cortar 10%?

## Hebraico no roteiro (B1)
- Escolha 3 ou 4 palavras-guia que atravessam a história e voltam com outro sentido. É isso que segura meia hora; palavra solta é curiosidade.
- Confira a forma exata no texto massorético (npm `morphhb`, CC-BY, com lema por palavra) antes de dizer "só aparece aqui" ou "é a mesma palavra". Se os dicionários separam duas raízes parecidas, diga isso na narração.
- No `roteiro.py`, a 7ª coluna opcional é o hebraico daquela cena: `[(palavra, como se lê, en, pt)]`. Ela vira `HEB` e aparece como cartão no `ROTEIRO.html`.
- Pronúncia: a voz inglesa lê hebraico errado. Liste o som que ela daria com `k.tokenizer.phonemize` e corrija em `FALA_EN` (exemplos no B1).
- Duração: 4.700 palavras em inglês com o Michael dão perto de 30 minutos.
