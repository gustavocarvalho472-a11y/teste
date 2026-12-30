# Voz e som

## Voz
**Inglês (a que vai ao ar), duas opções aprovadas:**
- **Kokoro, Michael** (`dg P kokoro en`), grátis. O usuário ouviu e escolheu para o B4. O motor já aplica corpo, presença e um pouco de sala. Citações em `bf_emma`; para trocar, `VOZ_EN = ('am_michael', 'bf_emma')` no `roteiro.py`. É o padrão quando não há créditos.
- **vidIQ, Brian** `nPczCjzI2devNBz1zQrb`, grave e calmo, usado no A1. Mais natural, mas gasta créditos: siga os passos abaixo.

**Com o Brian:** Citações na segunda voz: Lily `pFZP5JQG7iQjIQuC4Bku` (aceita `[whispers]`), Sarah `EXAVITQu4vr4xnSDxMaL`, Matilda `XrExE9yKIg1WjnnlVkGX`.

1. `dg P falas` grava `P/voz/dialogo.json` e mostra o custo.
2. **O modo `dialogue` é o mais barato:** 1 crédito por 100 caracteres. Um roteiro de 10 min sai por 85 a 95. Exige pelo menos duas vozes e aceita 100 falas por pedido; por isso as citações ficam em `OUTRA_VOZ`.
3. Veja o saldo (`vidiq_balance`, grátis) e peça o preço com `quoteOnly: true`. Com 20 créditos ou mais, escreva "Isso custa N créditos da vidIQ. Posso seguir?" e **espere**. Só chame depois do sim, com `maxCredits` igual ao preço.
4. Salve o JSON do resultado em arquivo e rode `dg P cortar resultado.json` (segundo lote: acrescente o número da primeira cena).
5. Sem crédito, ou se o usuário preferir: Michael, sem esperar.

**Cartesia (`sonic-3.6`), em teste no B1.** Host `api.cartesia.ai`; a chave fica guardada no ambiente e entra sozinha, sem cabeçalho nosso. Custa 1 crédito por caractere. Plano grátis: 20 mil créditos, 2 pedidos por vez e **sem uso comercial**; para publicar é preciso o Pro (US$ 5, 100 mil). As mais próximas do Brian entre 168 vozes, medindo timbre, altura e variação de tom:
- Romeo `f688c0a6-dddd-48ba-8246-c099d494a162`: altura, brilho e expressão mais perto dele.
- Connor `92c41dd4-04aa-45de-8504-a92b40cb8818`: firme, um pouco menos expressivo.
- Edric `921034a2-aace-4ef7-87b1-b9bc455c9a15`: timbre mais parecido na medida, porém mais escuro; numa das duas gravações a transcrição acusou "Moses" repetido.
Elas falam rápido (perto de 185 palavras por minuto contra 157 do Brian) e `speed: 0.85` quase não muda. O que funcionou foi `rubberband=tempo=0.93:formant=preserved` no ffmpeg. As amostras do catálogo baixam por `api.cartesia.ai/files/…`, não por `files.cartesia.ai`.

**Nomes na voz grátis:** o Kokoro lê nome bíblico em inglês pela regra comum e erra (dizia "Cál-eb" em vez de "Kêi-leb"). `NOMES_EN` em `toolkit/voz.py` já corrige Caleb, Canaan, Anak, Beth-peor, Zechariah, Nehushtan, Origen, Bashan, Rahab, Ahiman, Sheshai, Ramesses e Joshua. Em roteiro novo, imprima o som de cada nome e das palavras de duas leituras (live, read, lead, wound) com `voz.som_en(k, frase, 'en-us')` **antes de renderizar** e some as correções em `FALA_EN` no `roteiro.py`. A transcrição não acusa esse erro.

Pontue para o ouvido: vírgula respira, ponto derruba o tom, reticências seguram. Número por extenso. Nome estranho: teste a grafia numa fala curta.

**Português (conferência): Kokoro**, grátis, `pm_alex` e `pf_dora`. Uma palavra torta aqui não é problema.

`dg P alinhar LÍNGUA` descobre o tempo de cada palavra e coloca as pausas do `|`. Ele imprime as cenas em que ouviu algo diferente do roteiro: número e nome próprio são normais; palavra trocada é erro de voz, e a fala precisa ser refeita.

Se o texto mudar depois da voz, refaça a voz daquela cena e alinhe de novo. O motor para com um aviso quando os dois não batem.

## Som
`som.py` tem duas partes, separadas por `musica()`, e termina em `mixa()`. Endereços no tempo: `K(cena, k)` palavra-chave, `S(cena, n)` frase, `W(cena, en, pt)` palavra, `I[cena]` corte.

**Efeitos:** `hit(t, força)` impacto (.35 leve, .55 médio, .8 só na revelação) · `ad(sobe(1.5), t-1.5, .16)` cresce até o impacto · `ad(boom(), t, .4)` · `capitulo(i)` · `cortes(mudas={…})` · `ad(papel(), t, .15)` · `riscado(t)` · `carimbo(t)` · `tiques(t, n)` · `ad(corrente(), t, .12)` · `ad(forja(), t, .09)` · `ad(pedra(), t, .07)` · `ad(bell(81, 3), t, .09)` · `ad(ruido(dur, 120, 1700), t, .1)` mar; `(200, 1400)` vento; `(900, 6500)` fogo.

**Música:** `cama(a, b, acordes, seg)` · `ost(a, b, acordes)` cordas que andam · `cor(a, b)` coração · `pia(a, b, notas)` · `marcha(a, b)` · `coro(t, notas)` · `luz(t)` virada para o maior. Acorde = `(D, m_)`, `(Bb, M_)`…

Como o A1 usou, e funcionou:
- Um tom por capítulo; menor na tensão, **maior só na revelação e no consolo**. Se tudo for grandioso, nada é.
- Silêncio quase total antes da frase mais forte (cenas 50 e 58). Tirar a música é o efeito mais barato.
- Ostinato quando a história anda, coração na dúvida, piano sozinho na emoção.
- Impacto na palavra, nunca no corte: o corte leva um sopro.
- Na saída, a cama fica 6 a 12 dB abaixo da voz (`mixa` imprime). Acima disso, a voz perde.
- Short tem mais efeito por segundo, e a cama sobe sozinha. No Short, feche com `mixa(.72, .85, .72)` (abaixa mais sob a voz, música e efeitos menores): dá 4,5 a 5 dB abaixo da voz, a dosagem dos Shorts aprovados. Com `mixa()` puro, os dois do B1 ficaram a menos de 2,5 dB.
- Mudou só o som? `dg P/short som en` e `dg P/short junta en`, sem refazer a imagem. Confira só depois que o `junta` acabar.
- Volume final −14 LUFS, automático.
- **Antes de sintetizar, `dg P checa en` e `dg P checa pt`:** em segundos, apontam palavra que não existe na outra língua, frase fora do lugar e música curta demais.
- **Tema com letras (B1):** cada palavra-guia do hebraico tem uma nota (tsafan ré, peh mi, avar fá, yada lá). Ela toca toda vez que a palavra aparece, e as quatro só soam juntas na revelação.
- **Vídeo longo:** a mixagem anda em trechos de 1 min e as pistas ficam em `seg/pista_*.npy`. Para mudar só a dosagem, `dg P remixa en`; não precisa sintetizar de novo. A síntese de 30 min leva perto de 10 min por língua.

`exemplo/A1/som.py` mostra os 75 trechos ligados ao roteiro.
