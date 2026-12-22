# video-18years: "The Missing Years" (Jesus dos 12 aos 30)

Estudo bíblico em inglês, 12 min 38 s, com o gancho A ("Pleased with *what*?"). É o quarto vídeo da série, depois de
`video-genesis6/`, `video-3days/` e `video-whoisjesus/`, e usa o mesmo pipeline.

A tese: Deus diz que se agrada de Jesus antes do primeiro milagre. Os dezoito anos em Nazaré não foram um vazio, e a
palavra que o diabo deixa de fora na tentação (BELOVED) é a que o vídeo devolve a quem se sente atrasado na vida.

O que mudou em relação ao vídeo anterior:

- **Filme de 1912**: 21 takes de *From the Manger to the Cross*, filmado no Egito e na Palestina (tempos em
  `/root/y18/takes.txt`), mais 11 de *The King of Kings* (1927). `man()` em `assets.py` recorta o 4:3 para 16:9.
  Em 8:25 a sombra do menino com a viga lembra uma cruz no chão; esse take fica emoldurado para a sombra não ser cortada.
- **Lugares reais**: Nazaré e o Jordão em fotocromos dos anos 1890 (Library of Congress), Hemis, Séforis e as gravuras
  do livro de Notovitch.
- **Trilha com tema**: `nazareth()` em `music.py` nasce em Lucas 2:51 e volta em cada cena da vida escondida.
  Os silêncios ficam em "So pleased with what?", "Lies, lies, lies", "Nobody noticed" e "one word is missing".
- **render.py**: base da imagem escurecida para a legenda ler sobre fundo claro; quadros emoldurados mais altos, fora da
  legenda; fundo suave atrás das referências; `frame_no()` corrige um arredondamento que reabria o clipe a cada quadro
  e deixava o render lento; `PRESET` escolhe a velocidade do x264.
- **Render retomável**: `render.py video` trabalha em blocos de 30 s (`OUT.partNNN.mp4`); se cair, o mesmo comando continua.
- **The Chosen**: nenhuma cena da série está no vídeo. Faltam a autorização por escrito e os arquivos. Os pontos de troca
  estão em `postar/LEIA_E_POSTE.md`; para trocar, crie a chave em `assets.py` e mude o beat em `VIS` (fim de `script.py`).

O kit está em `postar/LEIA_E_POSTE.md`. O roteiro legível, com os 3 ganchos e as fontes, está em `ROTEIRO.md`.

## Pipeline

Arquivos de trabalho em `/root/y18`, fora do repositório.

| passo | comando |
|---|---|
| roteiro e conferência da KJV | `script.py`, `python3 check_kjv.py`, `python3 roteiro_md.py` |
| narração e QA de voz | `python3 narrate.py [--only 30,63]`, `python3 qa_voice.py [--only …]` |
| timeline | `python3 render.py timeline` (acusa take de filme acima de 3 s) |
| conferência visual | `python3 render.py frames grade.jpg 10 60 120 …` |
| trilha, efeitos e mixagem | `python3 music.py [music|sfx|mix]` |
| vídeo | `PRESET=veryfast CRF=15 OMP_NUM_THREADS=1 nohup python3 render.py video /root/y18/out/18years_raw.mp4 --workers 4 &` |
| final | `bash finalize.sh audio hq preview` |
| legendas, créditos e thumbnail | `python3 srt.py postar/18years_en.srt`, `python3 credits_md.py`, `python3 thumb.py` |
