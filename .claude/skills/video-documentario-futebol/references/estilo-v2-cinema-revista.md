# Estilo v2 — "Cinema + Revista" (padrão do canal desde nov/2026)

O dono aprovou este estilo no vídeo "Arteta Tried To Save Vinicius" e pediu que ele seja o padrão dos próximos vídeos. Ele **substitui** a moldura "video wall" e os motion graphics estilo TV da v1 (`render.js`/`frame.js`), que ficaram só como legado.

## O que o dono pediu, nas palavras dele (nov/2026)
- "Trabalhar mais com as imagens e o motion ser secundário": menos motion, sem bordas e com menos letreiro.
- "Mais imagens do Vini": o personagem principal aparece o tempo todo.
- "Edição mais voltada para o público que quer assistir futebol, um público um pouco mais velho".
- "Aprender os ângulos da câmera, onde você dá o zoom nos takes, deixar mais no rosto dos personagens".
- "Quando não tiver take, trabalhar as animações com a foto: zoom in, zoom out, colocando algum elemento".
- Ele gostou da mistura de A (cinema/documentário) com B (revista/editorial) e pediu acabamento "no mais alto nível", com serifa e componentes de editorial.

## Correções do dono na v2 (24/nov/2026) — valem para todo vídeo
1. **Qualidade acima de movimento.** Take ruim (filmagem de torcida ampliada, coletiva recortada e esticada) não entra. Se o take está ruim, use **uma foto boa quase parada**.
2. **Nunca repetir take.** Ele notou o mesmo abraço da torcida 2–3 vezes. Cada janela de vídeo entra uma vez só. `build3.py` conta o uso global (`USED`) e sempre pega o item menos usado do pool.
3. **Mais fotos, vídeo curto.** Clipes de no máximo ~2,5 s, só de fontes limpas (coletiva 1080p, reportagem). O resto do tempo é foto.
4. **Nada tremido.** O zoom do ffmpeg (`scale`+`crop` inteiros) "anda aos saltos". Use `assemble3.py`, que move cada plano com warp afim em subpixel (OpenCV). As curvas de easing são: seno ease-in-out na câmera e ease-out cúbico no letreiro, que entra deslizando 10–18 px enquanto aparece.
5. **Movimento sutil.** Foto: até 8% de zoom. Plate: 3–6%. Ampliação máxima de 1,22× na foto e 1,9× no vídeo.
6. **Fonte de fotos.** O dono liberou usar **qualquer imagem** (Pinterest/Google), não só foto livre. O Commons responde 429 neste ambiente e o Google não está na rede liberada. O **Pinterest** (`www.pinterest.com`, `i.pinimg.com`) funciona:
   - ache painéis com WebSearch (`allowed_domains: pinterest.com`);
   - baixe a página pública com `curl`;
   - extraia os links `i.pinimg.com/.../<hash>.jpg` e baixe em `/originals/`.
   Monte folhas de contato e escolha: alta resolução, rosto visível, contexto certo (camisa do clube certo, época certa), sem marca d'água, montagem ou arte de fã. Não use a API interna do Pinterest.
7. **Tratamento automático da foto** (pelo tamanho do arquivo):
   - largura ≥ 1700 → tela cheia com movimento leve no rosto;
   - paisagem pequena → `print` (foto impressa sobre a mesa);
   - vertical pequena → `duo`/`trio` (2–3 fotos lado a lado, com o rosto centralizado em cada painel por `obj_pos`). As fotos da dupla/trio aparecem **juntas**: revelar uma de cada vez deixa meia tela preta, e isso parece erro.
   Confira o rosto de cada foto numa folha. O Haar erra em comemorações, costas e rosto coberto; corrija em `FIX`.

## Princípios
1. **A imagem manda.** Tela cheia, sem moldura e sem HUD. Quase todo plano é take real ou foto animada. Gráfico entra só quando informa algo que a imagem não mostra: data/local, nome, placar, citação ou matéria.
2. **Câmera motivada.** Todo plano tem um movimento lento e com intenção, sempre em direção ao rosto ou saindo dele. Nada de zoom aleatório no centro.
3. **Ritmo de documentário.** Planos de 4–5 s no corpo do vídeo e 3–3,5 s na abertura, que continua dinâmica pelo corte e pelo som, não por efeitos. Entre cenas, corte seco. Só capítulo, título e fim fazem fade (dip to black de 0,35–0,45 s).
4. **Pouco texto, bem desenhado.** No máximo um elemento gráfico por plano e nunca uma frase longa na tela. A legenda de fala (soundbite) é a exceção, e cada frase aparece sozinha.
5. **Cor de cinema.** Contraste +7%, saturação −18%, leve calor nos médios. Grão de filme temporal só na luminância e vinheta suave. P&B para passado, capítulos e citações.

## Identidade (tokens) — `kitlib.js`
| Token | Valor | Uso |
|---|---|---|
| lime | `#C6FF00` | destaque: palavra-chave da fala, fio do lower third, ponto do slate, círculo do callout, número do capítulo |
| paper | `#ECE7DC` | recortes de jornal, etiquetas, placar |
| ink | `#111111` | texto sobre papel |
| dim | `#BDBAB2` | rótulos secundários |
| margem | 120 px | todo texto alinha a 120 px da borda |

Papéis de tipografia (fontes via `@fontsource`, todas grátis):
- **Playfair Display** (serifa): nomes, citações (itálico), títulos do filme, legendas de foto.
- **Barlow Condensed 800**: só palavras de impacto em caixa alta (título do capítulo, "4 GAMES. 4 WINS.", "72'").
- **IBM Plex Mono**: datas, locais, rótulos e fontes, sempre em caixa alta com espaçamento largo.
- **Inter 600**: legenda das falas.

## Componentes (`kitlib.js`) e quando usar
Overlays (PNG transparente sobre o take, com fade de 0,4 s; as legendas usam 0,12 s):
| Componente | Quando | Frequência |
|---|---|---|
| `slate` | data e local no canto superior esquerdo ("06 · 08 · 2026 — Renews until 2032") | ~1 a cada 40 s; substitui as cartelas de data |
| `l3` | nome em serifa e cargo em mono, na **primeira** vez que a pessoa aparece | 1 por personagem |
| `sub` + `shade` | legenda de fala real, uma frase por vez, com `*palavra*` em lime; `who` em mono quando quem fala não está na tela | todo soundbite |
| `score` | placar final (papel no meio) com nota em lime ("Vinicius · suspended") | só quando o resultado é a notícia |
| `cta` | pílula "Subscribe"/"Tell me in the comments" no canto inferior direito, com o take rodando por baixo | 3 por vídeo (após a intro, no meio e no fim) |

Plates (quadro cheio renderizado em 2×, 3840×2160, para a câmera passear sem perder nitidez):
| Componente | Quando | Movimento |
|---|---|---|
| `title` | título do filme logo após a abertura, sobre foto P&B escura com marcas de corte | push 6% + riser + boom |
| `chapter` | abertura de capítulo: foto P&B à esquerda (rosto centralizado via `panel_pos`), número em itálico lime, data mono, título condensado e sinopse em itálico | push 4% + boom, fade |
| `clipping` | matéria de jornal citada (AS, The Athletic, post): recorte de papel com clipe, borda rasgada e marca-texto lime; rodapé "Paraphrased · not a quote" | push 12% sobre a mesa + whoosh |
| `quote` | frase que não temos em vídeo: foto P&B escura, aspas lime, itálico serifado e atribuição mono | push 6% |
| `impact` | número que o vídeo vai lembrar ("72'", "4 GAMES. 4 WINS.") sobre foto P&B | push 7% + impacto |
| `results` | sequência de resultados; as linhas entram uma a uma, sincronizadas com a narração (`states`) | push 4% |
| `timeline` | resumo final em polaroids com a data acesa avançando (`states`) | push 4% |
| `print` | foto impressa com borda branca, girada, sobre papel escuro, com legenda em itálico e data | push 8% |
| `callout` | apresentar alguém numa foto: círculo lime no rosto, fio com cotovelo e etiqueta escura (nome em serifa, dados em mono) | push 8% em direção ao círculo |
| `end` | encerramento com pílula de inscrição e créditos curtos | push 3%, fade |

Frequência que funcionou (12 min): 1 título, 5 capítulos, 3 recortes, 5 citações, 2 impactos, 1 resultados, 1 linha do tempo, 2 prints, 1 callout. Plates ocupam ~22% do tempo. Takes de vídeo ~50% e fotos animadas ~28%.

## Linguagem de câmera (`camera.py`)
O editor decide a câmera pelo rosto. A regra é automática, com correção manual onde o detector erra:
- **Fala (`talk`)**: plano médio fechado, rosto com ~40% da altura do quadro e olhos no terço superior (o centro do rosto fica a 42% da altura). Respira 3–5% para dentro.
- **Punch-in (`tight`)**: na segunda frase de um soundbite, corte para um plano mais fechado do mesmo take (rosto ~52%, mínimo de 1,14×). É o "jump zoom" de documentário, que esconde o corte e dá energia sem efeito.
- **B-roll (`broll`)**: rosto com ~30% da altura. Alterna **push-in** (do plano aberto para o rosto) e **pull-out** (do rosto para o contexto). Se o rosto se mexe, o foco vai da posição inicial à final ("tracking").
- **Foto (`photo`)**: Ken Burns mais forte (12–22%), sempre entrando ou saindo do rosto. Foto sem rosto (estádio, ônibus) faz drift lateral (`move: "pan"`) ou push no ponto de interesse (`focus`).
- **Texto do lado esquerdo** (lower third): o rosto vai para o terço direito (`frx = 0.6`).
- **Limites**: nunca ampliar a fonte mais que 2,45× (vídeo) ou 2,0× (foto). Nunca mostrar fora da área limpa (`safe`): logos de emissora, relógio, tarjas "MADRID" e legendas queimadas ficam sempre fora.
- Movimento com easing seno (entra e sai devagar). Ele é implementado com `scale=…:eval=frame` + `crop` com expressões em `t`, o que dá zoom sub-pixel suave (o `zoompan` treme).

Detecção de rosto: `faces.py` usa cascatas Haar do OpenCV. **Instale `pip install "opencv-python-headless<5"`**, porque a versão 5 não traz as cascatas e o download do YuNet no GitHub dá 403. Em coletivas o detector acerta quase sempre. Em imagem de torcida ele trava em torcedores, então o Vini precisa de foco manual (`VFIX` por janela e `FIX` por foto). A caixa Haar cobre da testa ao queixo, então a altura dela é a altura do rosto.

- **Jogador correndo** (filmagem da arquibancada): use `zcap` de 1,3× e comece a janela onde o foco manual foi medido (`ss0`). Com zoom maior, ele sai do quadro.
- **Foto congelada**: confira se a cabeça está inteira. O recorte que tira a logo do canal pode decapitar o jogador; nesse caso, recorte de novo só aquele quadro com outra área limpa.

**Conferência obrigatória antes do render**: `python3 camsheet.py` gera `build/v2/camera_*.jpg`, com um quadro por plano, a caixa branca (enquadramento inicial), a caixa lime (final) e um ponto vermelho no rosto detectado. Procure três coisas: caixa no torcedor em vez do jogador, cabeça cortada pela área limpa e plano estático demais. Corrija `FIX`/`VFIX` e gere de novo.

## Som (`assemble2.py`)
- Música mais baixa que na v1: base 0,085 RMS, que cai para 15% sob a voz e sobe para 60% nas pausas. O público é mais velho e quer ouvir a história.
- Efeitos só onde a imagem muda de natureza: boom grave no capítulo, riser + boom no título, impacto no `impact`, whoosh suave ao entrar em recorte/print/citação e tick discreto no lower third e no placar. Nenhum efeito por corte.
- Áudio original (`nat`) em todo soundbite. Sai em −14 LUFS.

## Pipeline v2 (arquivos em `scripts/v2/`, modelo em `exemplo/build_vinicius_v2.py`)
```bash
cd video-production/<slug>
cp <skill>/scripts/v2/* . && cp <skill>/exemplo/build_vinicius_v2.py build2.py
npm i --silent @fontsource/playfair-display @fontsource/barlow-condensed @fontsource/ibm-plex-mono @fontsource/inter
pip install -q "opencv-python-headless<5"
python3 build2.py        # timeline + lista de gráficos (detecta rostos; cache em build/faces.json)
python3 camsheet.py      # CONFERIR o enquadramento
node gfx2.js             # overlays e plates (cache por conteúdo e pela data das fotos)
JOBS=4 python3 assemble2.py c00 n03 k15  # testar algumas cenas e olhar quadros
JOBS=4 nohup python3 assemble2.py > build/v2/assemble.log 2>&1 &   # tudo (~2× o tempo do vídeo)
```
No `build2.py`, a DSL é:
- `SB(...)`: soundbite com punch-in automático.
- `L("B07", F(.55, "xabi", L3(...)), PLT(.45, "quote", ...))`: um beat de narração dividido em partes, sendo `F` takes de um pool e `PLT` um plate.
- `CARD(...)`: título, capítulo, citação ou fim.
- `SL` / `L3` / `SC` / `CTA`: overlays.

Cada pool mistura janelas de vídeo (`V`/`span`) e fotos (`Ph`), e `SAFE` define a área limpa de cada fonte.

## Fotos
- Antes de usar qualquer quadro congelado como foto, olhe-o grande. Já apareceram relógio de TV, tarja de canal e etiqueta "MADRID" da NBC. Recorte para 16:9 limpo (`assets/photos/orig/` guarda o original).
- Quando o Commons funcionar, prefira fotos livres e credite na descrição. Quando der 429, use quadros das fontes (sem crédito de foto, mas com crédito da fonte).

## Lições do vídeo do Haaland (Beyond Success, dez/2026) — briefing de cliente com storyboard próprio
- **Briefing com storyboard cena a cena**: em vez de pools aleatórios, escreva o storyboard explícito (`haaland/build_h.py`): cada beat de narração tem partes com peso, cada parte é UMA linguagem (foto, parallax, prancha, tática, vídeo). Assim cada foto aparece uma vez; o build imprime as repetições.
- **Foto pequena nunca em tela cheia** (largura < 1650 px): vertical vira painel emoldurado sobre a própria foto desfocada (`side`), horizontal vira foto impressa (`print`). Só foto ≥ 1650 px ocupa a tela toda.
- **Estádios em alta**: os painéis "ideas" do Pinterest (ex.: `pinterest.com/ideas/new-santiago-bernabeu/...`) trazem fotos de 2300–2700 px; busca simples de pins traz pouco. Para achar painéis, `WebSearch` com `allowed_domains: ["pinterest.com"]` e depois `curl` do painel.
- **Filmes oficiais de clube escondem lances de jogo** (o vídeo do contrato do City tinha inserts de Premier League/Champions a cada poucos segundos). Antes de usar, gere uma folha de contato a 2 qps (`fps=2,tile=12x12`) e use só as janelas limpas; anote-as no build.
- **Parallax** (recorte rembg sobre a própria foto desfocada, fundo recua e sujeito avança) e **pranchas táticas** (`tactics.js`, tempos em fração da duração, rótulo HYPOTHETICAL) entram no `assemble3.py` como `kind: parallax` e `kind: seq`.
- **Entrevista em baixa resolução** (360p): dentro de um "monitor" editorial (`monitor` no kit, composto pelo ffmpeg), nunca em tela cheia.
- **Visor de câmera (HUD)** só nas falas-chave; o timecode corre de verdade (drawtext `timecode=` no assembler).
- **Thumbnail com camisa conceitual**: `thumb/recolor.py` repinta a camisa azul-clara de um recorte em listras planas (sem escudo nem patrocinador) — ilustração óbvia, sem gastar crédito de IA.
- **Duração**: o roteiro do cliente veio fixo; com Kokoro a 1.12 a narração de 1.645 palavras dá ~10:35 + falas ≈ 11:40. Avise antes se o briefing pede 9–11 min.

## Lições do vídeo "Is Real Madrid Better Without Vinicius?" (dez/2026)
- **Projeto novo a partir de um anterior**: copie o motor do projeto anterior (`asr.py faces.py camera.py gfx2.js assemble2.py assemble3.py cutout.py tactics.js tts.py scan.py`), crie um kit próprio (`kit_vj.js`, identidade verde-limão) e um `build_*.py` com storyboard explícito. Links de música são relativos a `assets/music` (`../../../vinicius/assets/music/x.wav`).
- **Coletiva com voz original**: confira o idioma antes de cortar (detecção automática do Whisper). Uploads "oficiais" podem ter intérprete em inglês por cima; a versão integral costuma ter a voz original. Uploads de TV (AS TV) trazem legendas e logos queimados: recorte o quadro (`SAFE`), nunca cubra por cima.
- **Fatos**: as páginas do realmadrid.com dão erro no WebFetch, mas o `curl` simples traz o texto no JSON `"articleBody"` (escalação, crônica, coletiva, comunicados). A Sky Sports e a Cadena SER também abrem com `curl` (título exato em `og:title`, data em `datePublished`).
- **Gols sem imagem de jogo**: reconstrução tática com rótulo "ILLUSTRATIVE RECONSTRUCTION", fiel à crônica oficial (quem lançou, quem correu, quem finalizou).
- **Pranchetas com recortes de jogadores**: `imgs` no `tactics.js` (PNG do rembg sobre o campo escuro); setas podem sumir (`until`).
- **Fotos com logos da FIFA** (painel The Best, backdrop do Mundial de Clubes): evite, mesmo sendo foto.

## Lições do vídeo "Chelsea Are Making a Dangerous Mistake With Estevao" (dez/2026)
- **Estúdio de TV com marca da UEFA (CBS Golazo)**: só os closes servem; os planos abertos mostram a bancada da Champions e placares. Faça detecção de corte (`select='gt(scene,0.2)'`), uma folha com o quadro do meio de cada plano e marque close × aberto. Nos soundbites, cubra os planos abertos com foto (`cuts=[(t, P(...))]`). Nas inserções sem fala (`V(...)`), confira que `ss + duração` termina antes do próximo plano aberto: a duração vem do peso da parte e estoura a janela sem aviso.
- **Fala sobre lance de jogo** (Henry "let him paint" por cima do replay da UEFA): só áudio, com fotos (`cuts` só com `P`), e `assert` impedindo vídeo antes do tempo proibido.
- **Pinterest**: a busca `search/pins` não traz pins no HTML; use páginas `ideas/...` e painéis achados por WebSearch, e páginas de pin (trazem 2 imagens). Descarte foto com marca d'água (Getty) e arte de fã com texto.
- **Thumbnail por código**: HTML em arquivo local (`page.goto('file://…')`, não `setContent`, senão fontes e imagens locais não carregam) com recortes rembg; evite camisa com o selo grande da FIFA no peito.

## Lições do vídeo "Could Man City's Punishment Send Haaland to Barcelona?" (dez/2026) — briefing com manual visual do dono
- **Manual visual do dono** (`roteiros/referencias/Beyond_Success_Manual_Visual_Editor.pdf`): paleta INK #101317 / PAPER #F1EDE3 / CITY #86BFE8 / BARÇA #8C2444 / RISK #D94342 / LIME #C7F53B, Barlow Condensed + Inter, margens 96/54. Gate: 6 composições + prévia dos 30 s antes de editar.
- **Motor novo, sem ffmpeg por cena**: `haaland-appeal/stage_full.html` + `comps.js` (componentes: video, photo com painel para foto vertical, chapter, quote, statement, calendar, doc, scenarios, table, split, cards, list, minutes, contract, number, end) + `build_full.py` (storyboard em beats → `timeline.js` e `build/audio.json`) + `render_stage.js` (Chromium quadro a quadro, 3 processos em paralelo; ~1 qps por processo com 4 núcleos, ~2 h para 12 min). Takes de vídeo viram sequências JPEG recortadas (`assets/seq/auto_*`), e o build recusa janelas fora da lista limpa e take repetido.
- **O dono exige takes reais das entrevistas** ("tem que ter isso"): a prévia v1 só com fotos + áudio do Flick foi recusada. Coletiva da Champions entra em close (sem púlpito nem logo da emissora), com o risco anotado no kit de publicação.
- **Abrir com a fala do protagonista** (Haaland na City TV: "I look forward to staying there for a long time") resolveu a regra do segundo 0 sem trair o storyboard do briefing; a pergunta central precisa ser ouvida antes de 0:30 (reordenar frases, não acelerar a voz).
- **Fato do briefing corrigido**: "114 financial breaches" → 114 de 115 acusações (80 financeiras + 34 de cooperação). O "three times, yes" do Flick respondia a uma pergunta tripla: mostrar a pergunta na tela.
- **Cartesia** pode estar sem créditos (402): a narração caiu para Kokoro bm_george 1.12 (abertura aprovada a 1.22, mantida).
- **Mix**: `mix_full.py` (≈80 entradas num `-filter_complex_script`, música por atmosfera com `sidechaincompress` sob a voz, boom sintetizado nos capítulos, −15 LUFS).

## Lições do vídeo "Liverpool Are Making the Same Mistake With Van Dijk" (dez/2026) — edição no ritmo do GOALATO
- **Estrutura pedida pelo dono**: a notícia principal primeiro (o jogador pode sair e o clube repete um erro), depois o porquê, o que já causou e o que pode causar. Jornalistas e podcasts falando da possível saída entram como takes.
- **Cortar no segundo exato**: meça as pausas do MP3 (silêncio ≥ 0,16 s a −42 dB) e entre com cada plano no começo da frase dele. `B(id, [(segundo, plano), ...])` em `vandijk-gundogan/build_full.py`.
- **Revisar um quadro por plano antes de renderizar** (`stills.sh`, ~20 s): pegou 20 problemas em 127 planos (rosto coberto por texto, cabeça cortada, título estourando a tela).
- **Texto e rosto não disputam o mesmo lado**: em citação e palavra grande, a foto fica nos 62–64% da direita e o texto sobre preto liso à esquerda (`tquote`, `word`).
- **Foto vertical alta**: em vez de cortar, desça a câmera (`pan`), do troféu ao rosto, das costas à mala.
- **Fonte**: não chame uma família de `Serif`; o CSS entende a palavra-chave genérica e usa Times. O nome é `InstSerif`.
- **Era da foto**: camisa, número e patch dizem o ano. No vídeo do Endrick uma foto da Copa de 2026 saiu com a legenda "17 years old"; confira a legenda contra a camisa.
- **Duas telas lado a lado**: a que ainda não foi citada fica visível em P&B escuro, nunca preta.

## Lições do vídeo "Real Madrid Said Haaland Would Sit on the Bench" (dez/2026)
- **Critérios do mentor do dono**: (1) jogador ou clube na notícia da semana; (2) nome com torcida gigante; (3) fala real antiga de alguém próximo, logo no segundo 0; o título tem de ser a conclusão do vídeo.
- **A melhor fala costuma estar em upload de jornal espanhol** (AS, laSexta, CGTN): a busca `"<técnico> <jogador A> <jogador B> rueda de prensa"` achou a pergunta de 2022 ao Ancelotti, que virou a virada do capítulo 1.
- **Áudio bom, imagem ruim**: use o áudio original com quadros parados da MESMA entrevista em cópia limpa (`flo_ivan`) e fotos do que está sendo dito. Nunca encaixe os lábios de outro trecho.
- **Confirme quem fala**: numa coletiva, a frase "viendo cómo está Karim hoy" era da repórter, não do técnico. Compare o tom (f0) e a boca nos quadros antes de pôr aspas.
- **Ordem dos fatos**: em 04/06/2023 o Haaland ainda não tinha ganho a Champions (foi em 10/06). Confira a data de cada "by then".
- **ASR em português/espanhol**: `asr_p.py` roda o Whisper small em 4 processos; janelas de 8–14 s; não rode junto com o render.
- **Foto vertical**: `object-position` com y de 0 a 10% mostra a cabeça inteira; com 20–30% quase sempre corta a testa.
- **Marca d'água discreta** (site no meio da foto, perfil de fã no pé): só aparece no quadro grande; olhe a folha de contato antes do render.
- **Roteiro aprovado é para seguir**: na montagem eu acrescentei uma fala e uma foto do Benzema na abertura sem perguntar, e o dono reclamou. Qualquer mudança na abertura, no título ou nas falas depois da aprovação passa por ele antes do render.
- **Trocar só a abertura**: faça a nova abertura diferir por um número inteiro de quadros e use `remap_shift.py`, que reaproveita os quadros prontos.

## Gols na abertura (pedido do dono, 22/12/2026)
- Ele comparou com os outros canais: a abertura precisa de **lances de gol do personagem**, não só entrevista e foto. Colocar um gol já nos primeiros 2 s, dentro da frase-chave, e outros a cada menção do nome dele.
- Imagem de TV liberada com **até 3 s por lance**, muda. Preferir replay fechado (jogador grande no quadro) a plano aberto, e cortar placar, tarja e botão de inscrição do canal de origem.
- O lance deve combinar com a frase: "para ficar no banco" com gol dele no próprio Real; "vai ser um Barcelona" com gol no Camp Nou.
- Fontes boas em Full HD: melhores momentos do canal do clube, que traz replay sem placar. Vídeo de torcedor (arquibancada) serve de reforço e para o som da torcida.
- Na entrega, mandar também uma **versão com áudio em português** quando ele pedir para entender o vídeo: mesma imagem, `pt/` do projeto Haaland.
