# Mourinho Called Real Madrid Spoiled. He Was Right. (EN, 8:59, estilo v3 Cinema + Revista)

Roteiro aprovado pelo dono: doc "Roteiro — Mourinho Called Real Madrid Spoiled. And He Was Right." (Claude Docs, v2).
Narração final em `lines.txt` (Kokoro `am_michael`, pronúncias em `tts_kokoro_onnx.py`). Roteiro com correções: `roteiros/mourinho-spoiled-he-was-right.md`.
Publicação (títulos, descrição, tags, comentário): `roteiros/mourinho-spoiled-publicacao.md`.

## Fontes de vídeo
| Arquivo | Conteúdo | Uso | Risco |
|---|---|---|---|
| netflix_trailer_a | Trailer oficial de MOURINHO (Netflix), 151 s, letterbox de 60 px e logo NETFLIX em x 0,85–0,95 | fala 74,9–80,75 ("There are things that I don't accept…") + planos únicos medidos quadro a quadro | **Médio**: material da Netflix (trailer público). Zlatan, Lampard, Terry, Drogba e outros entrevistados NÃO usados. Arquivo de jogos da UEFA e da Premier League (Old Trafford 2004, taça do Chelsea, Camp Nou 2010, final europeia, jogos no Bernabéu, banco) **proibido**: lista `BANNED` + `assert` no `build.py` |
| nf_c3 | Teaser da sala de troféus (Netflix), 90 s | planos de b-roll do Mourinho hoje | Médio (Netflix) |
| rmtv_0710 | Entrevista Realmadrid TV (10/07) | fala 4,2–12,05 ("Palabras no son suficientes…") + b-roll de Valdebebas (só planos sem fala) | Baixo |
| rmtv_1908 | Entrevista Realmadrid TV na sala das Champions (19/08) | falas 65,45–73,35 ("La primera vez, en 2010, llegué pensando en mí", cap. 1), 301,95–308,0 ("Es una plantilla… muy, muy, muy buenos", cap. 2; recorte mais justo por causa da legenda "La plantilla del Real Madrid") e 135,6–158,1 ("…vengo con sentido común", cap. 4, L-cut de 0,75 s no b-roll do treino) | Baixo |
| mou_diego_lopez_2013 | Coletiva de 07/05/2013 em Valdebebas, pelo feed da Radio Marca (YouTube lyAdm7uprRw, 528×320) | **só áudio** 87,7–96,6 ("Para mí, Diego López me gusta más como portero que Iker Casillas. Es simple."), fotos na tela | Baixo/médio |
| mou_copa_final_2013 | Coletiva pós-final da Copa do Rei, 17/05/2013 (YouTube J4gS-4SeRIQ, só áudio com imagem fixa) | **só áudio** 114,45–119,7 ("Esta es la peor temporada de mi carrera."), foto na tela | Médio (evento da RFEF) |
| mou_betis | Coletiva pós-Betis 1–0 (04/09) | fala 186,75–194,25 ("son puros, son naif") + b-roll | Médio: painel LaLiga ao fundo |
| mou_derby | Coletiva pós-derby 2–1 (20/09) | falas 27,2–39,35 (folhas impressas visíveis) e 529,25–544,55 | Médio: painel LaLiga ao fundo |
| mou_alaves | Coletiva pós-Alavés 1–2 (28/11) | falas 495,85–503,75 e 760,45–765,35 | Baixo (fundo do clube) |
| mou_previa_alaves | Coletiva antes do Alavés | b-roll | Baixo |
| mbappe_rdp | Coletiva do Mbappé (realmadrid.com, 07/09), painel da Champions | **só áudio** 502,3–520,5 ("Es un tío que sabe ganar…"); na tela, fotos oficiais do Mbappé (Barça e PSV) | Médio (áudio); imagem não usada, como no vídeo do Espí |
| training_nov27 | Treino 27/11 (link do projeto espi) | b-roll | Baixo |

Recortes de segurança (`build.py`):
- Netflix: `NFLX = (0.78, 0.78, 0.03, 0.155)`, que tira o letterbox e o logo.
- Realmadrid TV: `RMTV = (0.80, 0.80, 0.02, 0.0)`. O escudo fica em x 0,83–0,89 e y 0,03–0,17; o recorte antigo cortava o topo da cabeça.

## Fotos
- **Galerias oficiais do Real Madrid** (`assets/rm/` → `assets/photos/p/`): Betis, derby, Barcelona, PSV e Alavés de 2026.
- **Pinterest** (`assets/pin/` → `assets/photos/p/`): era 2010–13 (camisa bwin = Real 2007–13), Casillas, Bale, Tchouaméni e Mourinho 2026.
- **Stills dos vídeos acima**, com o mesmo recorte de segurança:
  - `nf_int` (trailer, 63,6 s);
  - `nf_close` (teaser, 63 s);
  - `rt2_still`;
  - `der_still`.
- **Fechamento** `mou_portrait`: retrato de estúdio (Pinterest `mouD_35`) composto à direita de um quadro preto 16:9.
- **Prints reais** (`web_print.js`, Playwright, marca-texto aplicado na página):
  - `assets/photos/web/gr_top.png` e `gr_body.png` (Gamereactor, 12/08/2026);
  - `espn_comp.png` (ESPN, 25/09/2026).
- **Tela final**: `assets/photos/web/next_espi.jpg`, a thumb do vídeo do Espí, no espaço do elemento "vídeo sugerido" do YouTube.

## Checagem feita
- **Nenhum take repetido**: `PHOTO repeats: {}`. Sem sobreposição de janelas de vídeo, contando fundos de citações, prints e recortes.
- **Toda janela de vídeo é um plano único**: cortes medidos com `select=gt(scene,…)` e histograma; tiras de 5 quadros por plano.
- **Nenhum logo e nenhuma tarja preta**: conferido nos stills e nas tiras.
- **Falas**: cortes conferidos por ASR.

## Comandos
```bash
python3 build.py && node gfx2.js build/v3 && BUILD=build/v3 python3 camsheet.py
BUILD=build/v3 JOBS=4 python3 assemble3.py      # render completo (~27 min)
# depois de uma mudança: reaproveita só os segmentos idênticos (os ids das cenas mudam quando entra ou sai uma parte)
python3 reuse_map.py snapshot  # ANTES de editar o build.py
python3 build.py && node gfx2.js build/v3 && python3 reuse_map.py apply && BUILD=build/v3 JOBS=4 python3 assemble3.py --reuse
```
Saída: `out/mourinho-called-real-madrid-spoiled-EN.mp4` + `.srt` (fora do git).

Final alternativo (se o Real perder para a Real Sociedad em 02/12): `ALT_END=1` troca n41 + n42 por n41b. Usa uma build própria e reaproveita os segmentos da principal:
```bash
python3 reuse_map.py snapshot                                   # snapshot da build principal já renderizada
ALT_END=1 BUILD=build/v3alt python3 build.py && node gfx2.js build/v3alt
BUILD=build/v3alt python3 reuse_map.py apply build/v3 && BUILD=build/v3alt JOBS=4 python3 assemble3.py --reuse
```
Saída: `out/mourinho-called-real-madrid-spoiled-EN_alt-ending.mp4` + `.srt`.
