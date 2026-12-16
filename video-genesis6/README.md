# video-genesis6: "The Forbidden Marriage That Flooded the World"

Documentário bíblico em inglês (~17 min) sobre Gênesis 6:1-8 (filhos de Deus, Nefilins, dilúvio), feito a partir
da estrutura de roteiro do 2º vídeo mais visto do canal de referência ("Com quem Caim se casou?"), com tema novo.
A edição segue o estilo do canal de referência: pinturas e gravuras clássicas com Ken Burns, duotone
azul-marinho e creme nas gravuras, cards de versículo, palavras hebraicas e b-roll real (Pexels).

O kit para postar está em `postar/LEIA_E_POSTE.md`.

## Pipeline

Os arquivos de trabalho (imagens, clipes, narração, áudio, renders) ficam em `/root/g6` (`G6`), fora do repositório.

| passo | comando | saída |
|---|---|---|
| roteiro | `script.py` (168 falas, cards e chaves visuais) | — |
| narração | `python3 narrate.py` (Kokoro `am_michael`, 0.96×) | `/root/g6/narr/NNN.wav`, `timing.json` |
| busca de imagens | `commons.py`, `museums.py` (Wikimedia, Cleveland Museum of Art, Art Institute of Chicago), `sheet.py` (folhas de contato) | candidatos |
| escolha e download | `pick.json` → `python3 download.py` | `/root/g6/img/*.jpg`, `credits.json` |
| b-roll | clipes Pexels (via vidIQ b-roll) em `/root/g6/vid/` | — |
| mapa visual | `assets.py` (recortes, foco, movimento, modo emoldurado) | — |
| timeline | `python3 render.py timeline` | `/root/g6/timeline.json` |
| conferência | `python3 render.py frames grade.jpg 10 60 120 …` (`--short` para 9:16) | grade de quadros |
| trilha | `python3 music.py` (trilha, efeitos e mixagem com ducking) | `music.wav`, `sfx.wav`, `mix.wav` |
| vídeo | `nohup python3 render.py video out.mp4 --workers 4 &` (`--short 0:56.3`, `--range a:b`) | mp4 sem áudio |
| legendas | `python3 srt.py postar/x.srt [t0:t1]` | `.srt` |
| thumbnail | `python3 thumb.py` | `thumb.png` |

O render completo leva cerca de 20 min em 4 núcleos.
