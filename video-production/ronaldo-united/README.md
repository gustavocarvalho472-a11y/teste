# Ronaldo / Man United — "I Added Up Every Goal by the Strikers Who Replaced Ronaldo"

Base: motor do Top 10 de 2026. Mídia (assets/, build/, out/) fora do git.

1. `lines.txt` → `SPEED=1.06 python3 tts.py` (Kokoro bm_george) → `python3 align.py` (início de cada frase)
2. `cuts.py`: as 8 falas reais, com os segundos da fonte
3. `./proxy.sh NOME` para cada vídeo em `assets/real/` (proxy + cortes) → `python3 sheet2.py folha.jpg build/px/NOME.mp4 a b passo`
4. `CHECK=1 python3 build_ron.py` (plano) → `python3 build_ron.py` (extrai os takes, escreve `timeline.js` e `build/audio.json`)
5. `./stills2.sh .04 video` e `./stills2.sh .8 all`: conferir início e fim de cada plano
6. `bash render_todo.sh build/frames` → `python3 mix_music.py` → `python3 make_srt.py` → `./enc.sh`

Gráficos próprios em `comps.js`: `seats` (gols como cadeiras), `suspects`, `managers`, `cta`, `end2` e o placar do canto (`SBHTML`, desenhado em `stage_full.html`).
