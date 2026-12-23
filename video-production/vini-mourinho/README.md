# Mourinho Blamed Vinicius… Then He Became His Coach (Beyond Success, dez/2026)

Roteiro, falas e fatos: `roteiros/mourinho-vini-blamed.md`. Kit: `roteiros/mourinho-vini-blamed-publicacao.md`. Pipeline copiado de `../haaland-madrid/`; o que mudou:

- `cuts.py`: fontes e todos os cortes das falas reais (fica separado para conferir com `cw.py` sem montar o vídeo).
- `tts.py`: nomes em **fonemas** (`PH`), não em sílabas com hífen. "Mo-reen-yo" fazia a voz dizer "Mo-ri-en-yo" e "Kom-pany" virava "Kom-pei-ni" (o erro existe nos vídeos anteriores). Copie este dicionário para os próximos.
- `anchors.py` -> `anchors.json`: se uma narração for regravada, leva o início de cada frase do primeiro take para o novo; `build_full.py` usa isso para os cortes não saírem do lugar.
- `pinsearch.js CHAVE "busca"`: busca no Pinterest com Playwright (por curl volta vazio) e grava os links em `pinsrc/`; depois `pinterest_dl.py`.
- `st_some.sh i j k`: quadros (início e fim) só dos planos pedidos -> `build/some.jpg`.
- `chk_subs.py`: transcreve o áudio final dentro de cada legenda de fala real e mostra lado a lado.
- `comps.js`: `title5` (título à esquerda, dois rostos à direita); capítulos, `split` e `statement2` menos escuros; sombra no nome e na data para ler sobre painel de patrocinador; `word` aceita subtítulo com duas linhas.
- **Início de lance:** o primeiro quadro extraído pode ser do plano anterior. Depois do render, medir a diferença entre os 5 primeiros quadros de cada lance; aqui 6 lances começavam 2 a 4 quadros cedo demais. `remap3.py` + `render_todo.sh` refaz só os trocados.
- A torcida (`crowd`) entra sozinha sob os gols, nunca sob fala real.

```bash
SPEED=1.06 python3 tts.py && python3 pauses.py > build/pauses.txt && python3 anchors.py && python3 build_full.py && ./stills.sh
echo "0 13155" > build/todo.txt && ./render_todo.sh build/frames3     # 4 processos, ~10 min; enc.sh lê build/frames3
python3 mix_music.py && python3 make_srt.py && ./enc.sh
```

## Fontes (mídia fora do git)
| Arquivo | Origem | Uso / risco |
|---|---|---|
| feb_full / feb_kix | YouTube TPbAU7MO3lw (AS) e zr6G74aHQOQ | só áudio (painel da UEFA) |
| kompany | YouTube 1MnXwyFD4CQ (AS, imagem FCB.tv) | recorte tira legenda; depois de 82,8 s o vídeo mostra uma foto |
| vini_apr | YouTube CMKUWpn05aI (AS) | só áudio (painel da UEFA) |
| aug_chir | YouTube TvtWs0N9Xzw (El Chiringuito, 08/2026) | recorte tira faixa e tarja; cortes de câmera em `OK` |
| sep_prov / oct_treat / oct_8min | YouTube 7KEKNWuPk8U, 0vC0gygnI3k, o8vmbrpUvhw (AS) | coletivas em Valdebebas e no Bernabéu |
| dec_ars_es | YouTube 1Ww9gIo7nCI | só áudio (painel da UEFA) |
| dec_osa | YouTube tdclHG0ybLg (Europa Press) | recorte pequeno por causa das marcas d'água |
| dec_heart | YouTube BFCaymT2Y1c (AS) | coletiva em La Coruña |
| tv_lis / tv_ber / tv_osa / tv_dep / tv_ars | Real Madrid no YouTube: UKMBwOtpNvg, uvghsXibCvo, an9PI50Rtns, md9r57AJI7g, ijx6_HKCjB4 | lances de até 3 s, mudos; **risco de reivindicação** (UEFA e LALIGA) |
| tv_cla / tv_diom | LALIGA: VzRr1zWFl8U, kqJDaqsQ6Tc | lances de até 3 s, mudos; **risco de reivindicação** |
| vini_2032 / vini_back / rm_train | Real Madrid: zPTUrX1-yz4, oe26fmToNp0, EPrQsQ3uZ-s | arquivo do Vini e treinos |
| lisbon_inc | Nagawy Sports: muaPIYlk710 (arquibancada em Lisboa) | dança e confusão; recorte tira os escudos |
| tv_hair | Tekkerz Football: H0vdBzTyJiA (arquibancada) | puxão de cabelo |
| riazor | 20minutos (fotos em vídeo) | três fotos de La Coruña, tiradas nos instantes sem legenda |

Fotos: Pinterest (`assets/pin`). `vsad_21` é da coletiva de março de 2024 e está datada na tela. Nada de FIFA.
