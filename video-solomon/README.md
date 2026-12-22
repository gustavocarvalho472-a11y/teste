# video-solomon: "What Did Solomon Lose?"

Estudo bíblico em inglês, 14 min 29 s. É o quinto vídeo da série, depois de `video-genesis6/`, `video-3days/`,
`video-whoisjesus/` e `video-18years/`, e usa o mesmo pipeline.

A tese: Salomão nunca perdeu a sabedoria (1 Reis 11:41); perdeu a audição. O vídeo segue a palavra *shema* do primeiro
pedido dele (*lev shomea*, 1 Reis 3:9) até a última página de Eclesiastes (*nishma*, 12:13).

O que mudou em relação ao vídeo anterior:

- **Cenas de IA**: 7 imagens geradas pelo Gustavo (`ia/`, prompt em `PROMPT_IMAGENS.md`). `at()` em `assets.py` tira
  closes delas (olhos, orelha, lamparina, altar). Na cena da noite, minarete e cúpula foram removidos; na das mãos, o texto
  inventado virou Deuteronômio 6:4 em paleo-hebraico. Por isso o YouTube pede a marcação "conteúdo alterado ou sintético".
- **Linha da audição**: a onda dourada na base da tela acompanha o campo `h` do roteiro (1 ouve, 0 linha reta).
  `music.py` usa a mesma curva para abafar a trilha (`hearing_curve()` em `mix()`), que volta limpa no Getsêmani.
- **Transformações**: `LONG_XF` em `render.py` define dissolves longos (Salomão jovem → velho; colina de dia → de noite).
- **Cor por capítulo**: `MOODS` e `CH_MOOD` em `render.py`.
- **Filmes**: 23 takes de *Cabiria*, *Intolerance*, *The Ten Commandments*, *Ben-Hur* e *The King of Kings*.
  Antes de fechar, confira o último quadro de cada take: o do banquete terminava em um letreiro do filme.
- **`prev.py`**: folha com um quadro de cada tomada (`python3 prev.py folha.jpg 0 18`), para revisar antes do render.

O kit está em `postar/LEIA_E_POSTE.md`. O roteiro legível está em `ROTEIRO.md`.

## Pipeline

Arquivos de trabalho em `/root/so`, fora do repositório.

| passo | comando |
|---|---|
| roteiro e conferência da KJV | `script.py`, `python3 check_kjv.py`, `python3 roteiro_md.py` |
| narração e QA de voz | `python3 narrate.py [--only 30,63]`, `python3 qa_voice.py [--only …]` |
| cenas | `python3 assets.py` (lista chaves sem imagem), `python3 render.py timeline` |
| conferência visual | `python3 prev.py folha.jpg 0 18` |
| trilha, efeitos e mixagem | `python3 music.py [music|sfx|mix]` |
| vídeo | `python3 render.py video /root/so/out/solomon_raw.mp4 --workers 4 --keep` (apague um `.partNNN.mp4` para refazer só ele) |
| final | `bash finalize.sh audio hq preview` |
| legendas, créditos e thumbnails | `python3 srt.py postar/solomon_en.srt`, `python3 credits_md.py`, `python3 thumb.py [saida.png] [--b]` |
