# video-whoisjesus: "Who Is Jesus? Prophet, Messiah or God?"

Estudo bíblico em inglês (14 min 51 s). O tema veio de um reel do Instagram, e o vídeo é uma adaptação longa para o YouTube.
Ele parte do que o judaísmo, o islamismo e o cristianismo dizem sobre Jesus. Depois testa a afirmação "Jesus nunca disse
que era Deus" em três lugares:
- o Evangelho mais antigo: Marcos 2, a tempestade de Marcos 4 e o "passar adiante" de Marcos 6;
- João 8:58 e 10:30-33, com as pedras no templo;
- o julgamento diante do Sinédrio (Marcos 14:62, citando Daniel 7).

Fecha com as provas anteriores a Niceia (Tomé, Filipenses 2, Plínio, o grafite de Alexâmeno) e com Mateus 16:15.
É o terceiro vídeo concluído da série, depois de `video-genesis6/` e `video-3days/`. Usa o mesmo pipeline do
`video-3days/`, com estas mudanças:

- **Mais takes de filme**: além dos 11 takes de The King of Kings (1927) reaproveitados do vídeo dos 3 dias, há 11 cortes novos.
  - Cenas novas: multidão em Cafarnaum, macas, curas, o templo, as pedras, a prisão, Caifás e o Sinédrio.
  - Os tempos estão em `/root/wj/takes.txt`.
  - O helper `film()` em `assets.py` define o início (`ss`) e a velocidade (0.85×) de cada take.
- **Manuscritos e fontes não cristãs**: o Corão Azul, o Corão de Birmingham e fólios de Cleveland, o Talmude de Munique,
  Maimônides, Josefo e Tácito. Cinco fotos têm licença CC BY/BY-SA: `credits_md.py` gera os créditos e a descrição já os traz.
- **Textos citados** ganharam uma seção própria em `CREDITOS.md` (KJV, Pickthall, Josefo, Tácito, Talmude, Plínio, Lewis).
- **Trilha** reescrita para o arco do roteiro (`music.py`). `idx()` acha o beat pelo texto, para os pontos de virada
  (coro em "Son, thy sins be…", silêncio antes de "Peace, be still" e de "I am").
- **Tela final** com a miniatura do vídeo dos 3 dias (`/root/wj/endscreen_thumb.png`).
- `download.py` aceita miniaturas de TIFF da Wikimedia (`lossy-page1-500px-`).

O kit para postar está em `postar/LEIA_E_POSTE.md`. O roteiro legível, com os 3 ganchos propostos, está em `ROTEIRO.md`;
foi escolhido o gancho C.

## Pipeline

Os arquivos de trabalho (imagens, filmes, narração, áudio, renders) ficam em `/root/wj`, fora do repositório.

| passo | comando | saída |
|---|---|---|
| roteiro | `script.py` (134 falas; `VIS` no fim troca as imagens por beat) | — |
| narração | `python3 narrate.py [--only 68,73]` (Kokoro `am_michael`, 0.96×) | `/root/wj/narr/NNN.wav`, `timing.json` |
| QA de voz | `python3 qa_voice.py [--only 2,63]` (small.en; confirme suspeitas com medium.en) | `narr/qa.json` |
| filmes | `vid/film/*.mp4`, cortes de 6 s de archive.org (`the-king-of-kings_1927.ia.mp4`; tempo do arquivo = tempo da cópia de baixa resolução + 2 s; use `ffmpeg -nostdin` dentro de laços) | — |
| busca de imagens | `commons.py`, `museums.py`, `sheet.py` (folhas de contato) | candidatos |
| escolha e download | `pick.json` → `python3 download.py` (fontes `C`/`C2`/`C3` = Commons, `M` = museus) | `/root/wj/img/*.jpg`, `credits.json` |
| mapa visual | `assets.py` | — |
| timeline | `python3 render.py timeline` | `/root/wj/timeline.json` e capítulos |
| conferência | `python3 render.py frames grade.jpg 10 60 120 …` | grade de quadros |
| trilha | `python3 music.py` | `music.wav`, `sfx.wav`, `mix.wav` |
| vídeo | `nohup python3 render.py video /root/wj/out/whoisjesus_raw.mp4 --workers 4 &` (cerca de 2 h) | mp4 sem áudio |
| final | `bash finalize.sh audio hq preview` (áudio −15 LUFS, HQ <100 MB, preview <30 MB; Short opcional: `T0=0 T1=57.9 bash finalize.sh short`) | `postar/` |
| legendas | `python3 srt.py postar/whoisjesus_en.srt [t0:t1]` | `.srt` |
| créditos | `python3 credits_md.py` | `postar/CREDITOS.md` |
| thumbnail | `python3 thumb.py` | `/root/wj/thumb.png` |

Wikimedia: buscas longas costumam voltar vazias por limite de pedidos. Use termos curtos ou consulte o arquivo direto
(`titles=File:…`), com pausa entre os pedidos. O Art Institute of Chicago passou a recusar a API (403); o Cleveland Museum of Art segue funcionando.
