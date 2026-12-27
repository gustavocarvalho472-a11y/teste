# Vinícius e o substituto no mesmo dia
Roteiro: `roteiros/vini-same-day.md`. Mídia fora do git. `fonts` e `node_modules` são atalhos para `../ronaldo-united/`.
- `quote.js`: linguagem da thumb do dono (`slash`, `quote`, `brush`), para reaproveitar no filme inteiro.
- `opening.html`: abertura de 33 s só com falas reais. `STAGE=opening.html node render_stage.js frames build/fr 25 0 839` (dividir em 4 faixas) + `python3 op_audio.py` → ffmpeg.
- `asres.py arquivo a:b …`: confere fala em espanhol; `pz.py arquivo a b`: pausas para cortar.
- `thumb/dono_fix.html`: correção de texto na thumb do dono.
