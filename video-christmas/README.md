# video-christmas: "Why Is It 2026? The Birthday That Split Time in Two"

Especial de Natal em inglês, 30 min 27 s. É o sexto vídeo da série, depois de `video-solomon/`, e usa o mesmo pipeline.

A tese: o número que o mundo escreve todo dia conta a partir de um nascimento, e o monge que criou essa conta (Dionísio,
o Pequeno, 525) explicou por quê: para que "o começo da nossa esperança" fosse conhecido e "a paixão do nosso Redentor"
brilhasse com mais clareza. O calendário aponta para o berço **e** para a cruz. Isaías tinha visto os dois 700 anos antes.

O que mudou em relação ao vídeo anterior:

- **Linha do tempo dourada** na base da tela: a estrela no centro é o nascimento, e o marcador viaja até a época da cena
  (campo `y` do roteiro; `year_x`, `year_label` e `time_line` em `render.py`).
- **Câmera com profundidade**: `depths.py` calcula um mapa de profundidade por imagem, e a câmera move o fundo e a frente
  em velocidades diferentes, com poeira e brasas. Rode `depths.py` depois de mudar qualquer recorte e **antes** do render.
- **Enquadramentos em rodízio**: cada chave de `assets.py` pode ter uma lista de variantes; `timeline()` conta os usos e
  gera `chave#n`, para a mesma obra nunca aparecer duas vezes do mesmo jeito.
- **Sem cenas de IA** (decisão do Gustavo, 27/12): os 24 lugares reservados a elas usam filmes mudos em domínio público
  (com destaque para a natividade em Technicolor de *Ben-Hur*, 1925), vídeos do Pexels e pinturas. As chaves continuam se
  chamando `ai_*` no roteiro. A única imagem de IA é a vista noturna de Jerusalém (`ai_hill_night`).
- **Trilha com hinos de Natal** em domínio público: Veni Emmanuel, Silent Night, O Sacred Head, Gloria, We Three Kings, Joy to the World.
- **Pedra de Priene**: desenhada em código (`stone.py`) com a tradução em inglês. É ilustração, e isso está dito na descrição.
- **Memória**: o compositor agora monta só as legendas do bloco. Cada processo usa cerca de 0,6 GB, em vez de 2,5 GB.

O kit está em `postar/LEIA_E_POSTE.md`. O roteiro legível está em `ROTEIRO.md`.

## Pipeline

Arquivos de trabalho em `/root/xm`, fora do repositório.

| passo | comando |
|---|---|
| roteiro e conferência da KJV | `script.py`, `python3 check_kjv.py`, `python3 roteiro_md.py` |
| narração e QA de voz | `python3 narrate.py [--only 30,63]`, `python3 qa_voice.py [--only …]` |
| cenas | `python3 assets.py` (lista chaves sem imagem), `python3 render.py timeline`, `python3 depths.py` |
| conferência visual | `python3 prev.py folha.jpg 0 18` |
| trilha, efeitos e mixagem | `python3 music.py [music|sfx|mix]` |
| vídeo | `python3 render.py video /root/xm/out/christmas_raw.mp4 --workers 4 --keep` (apague um `.partNNN.mp4` para refazer só ele) |
| final | `bash finalize.sh audio hq preview` (AV1 1080p abaixo de 100 MB e prévia em 540p) |
| legendas, créditos e thumbnails | `python3 srt.py postar/christmas_en.srt`, `python3 credits_md.py`, `python3 thumb.py [saida.png] [--b]` |
