# video-3days: "Where Was Jesus for Three Days?"

Documentário bíblico em inglês (15 min 20 s) sobre onde Jesus esteve entre a cruz e o túmulo vazio:
"He descended into hell", o paraíso do ladrão, os "três dias e três noites", Jonas, Sheol/Hades/Geena,
as três respostas mais comuns, 1 Pedro 3:19, Mateus 27:52-53 e as chaves de Apocalipse 1:18.
É o segundo vídeo da série depois de `video-genesis6/` e usa o mesmo pipeline, com estas mudanças:

- **Cenas de filme em domínio público**: The King of Kings (1927) e Christus (1916). São 37 cortes de 6 s (32 usados) em
  `vid/film/`, e na tela cada take fica no máximo 2,8 s (`render.FILM_MAX`; a timeline dá a sobra do beat à imagem
  seguinte, e `render.py timeline` avisa se um take passar de 3 s). As cenas P&B ganham o duotone do canal com granulação
  de película (`film_look`); a sequência em Technicolor da ressurreição fica em cor (`color=True` em `assets.py`).
- **QA de pronúncia antes do render**: `python3 qa_voice.py` transcreve cada fala com faster-whisper e lista as
  palavras trocadas. Os consertos ficam no `say=` de cada beat em `script.py` (ex.: "Itt is finished", "hass thou",
  "Gheh-henna").
- **Cards que se ajustam à largura** (tríade, conta, palavra grega/latina) e palavra latina renderizada em LTR.
- **Tela final** (`("endscreen",)`): "WATCH NEXT" com a miniatura do Gênesis 6 (`/root/j3/endscreen_thumb.png`) e o
  círculo de inscrição, nos últimos 14 s.
- **Trilha** reescrita para o arco deste roteiro (`music.py`).

O kit para postar está em `postar/LEIA_E_POSTE.md`; o roteiro legível, com os 3 ganchos propostos, em `ROTEIRO.md`
(foi escolhido o gancho A).

## Pipeline

Os arquivos de trabalho (imagens, filmes, narração, áudio, renders) ficam em `/root/j3`, fora do repositório.

| passo | comando | saída |
|---|---|---|
| roteiro | `script.py` (151 falas; `VIS` no fim troca as imagens por beat) | — |
| narração | `python3 narrate.py` (Kokoro `am_michael`, 0.96×) | `/root/j3/narr/NNN.wav`, `timing.json` |
| QA de voz | `python3 qa_voice.py [--only 2,63]` | `narr/qa.json` |
| filmes | `vid/film/*.mp4`, cortados de archive.org (`the-king-of-kings_1927.ia.mp4`; tempo do arquivo = tempo da cópia de baixa resolução + 2 s) | — |
| busca de imagens | `commons.py`, `museums.py`, `sheet.py` (folhas de contato) | candidatos |
| escolha e download | `pick.json` → `python3 download.py` (fontes `C2`/`C3` = Commons, `M`/`M2` = museus) | `/root/j3/img/*.jpg`, `credits.json` |
| mapa visual | `assets.py` | — |
| timeline | `python3 render.py timeline` | `/root/j3/timeline.json` |
| conferência | `python3 render.py frames grade.jpg 10 60 120 …` (`--short` para 9:16) | grade de quadros |
| trilha | `python3 music.py` | `music.wav`, `sfx.wav`, `mix.wav` |
| vídeo | `nohup python3 render.py video /root/j3/out/threedays_raw.mp4 --workers 4 &` | mp4 sem áudio |
| final | `bash finalize.sh` (áudio −15 LUFS, HQ <100 MB, preview <30 MB, Short opcional: `T0=0 T1=66.9 bash finalize.sh short`) | `postar/` |
| legendas | `python3 srt.py postar/threedays_en.srt [t0:t1]` | `.srt` |
| créditos | `python3 credits_md.py` | `postar/CREDITOS.md` |
| thumbnail | `python3 thumb.py` | `/root/j3/thumb.png` |

Wikimedia: as buscas e downloads precisam de um User-Agent com contato (o de `commons.py`) e de pausa entre pedidos.
Os arquivos originais costumam dar 429; `download.py` baixa a maior miniatura padrão (3840/1920/1280/960 px).
