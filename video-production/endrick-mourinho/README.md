# Mourinho Is Making the Same Mistake With Endrick (Beyond Success, dez/2026)

Pipeline copiado de `../kdb/` (stage_full.html + comps.js + render_stage.js + build_full.py).
Novos: `vpanel` (vídeo vertical de celular) e `title3` em `comps.js`; `asr_ml.py` (Whisper small multilíngue); `env.py` (envelope de áudio para cravar cortes); `mix_music.py` (voz + trilha com sidechain, −15 LUFS).

```bash
SPEED=1.06 python3 tts.py            # narração Kokoro bm_george (lines.txt)
python3 build_full.py                # timeline.js + build/audio.json (recusa take repetido)
for i in 0 1 2 3; do STAGE=stage_full.html node render_stage.js frames build/frames 25 $((i*3579)) $(((i+1)*3579)) & done
python3 mix_music.py && python3 make_srt.py
ffmpeg -framerate 25 -i build/frames/%05d.jpg -i build/final_audio.wav -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest out/endrick-same-mistake.mp4
```

## Fontes (mídia fora do git)
| Arquivo | Origem | Uso / risco |
|---|---|---|
| marca_salir | YouTube UjfXShyMfp8 (MARCA, zona mista 17/12/2026) | fala completa de abertura; vídeo vertical, recortado sem a marca MARCA |
| mou_1612 | YouTube 3S4VEONXjSs (RNMJ TV, coletiva 16/12/2026) | 3 falas; recorte tira o bug RNMJ e o relógio. Fundo do clube (risco médio) |
| lyon_pres | YouTube 78Xtc02rHsk (OLPLAY, apresentação 05/01/2026) | conselho do Ancelotti (20:29–21:16); recorte tira OLPLAY |
| lyon_first | YouTube IwKa4ghnDU8 (OL, 1ª entrevista) | só b-roll de treino/CT; recorte tira legenda FR; jogos da Ligue 1 não usados |
| nov_as | YouTube Kyrf9ppjp4c (AS TV, coletiva da seleção 10/11/2026) | só áudio (14:26) |
| obione | YouTube DSmbrA9z6zI (The Obi One Podcast) | só áudio (360p): 29:36–30:07, 30:16–30:32, 31:20–31:31 |
| eng_bra | YouTube MKgdwf65-FM (England, Inglaterra 0–1 Brasil 2024) | gol de Wembley; amistoso, transmissão da FA (risco médio) |
Fotos: Pinterest (`assets/pin` → `assets/photos`). Brasões: upload.wikimedia.org.
Nada de FIFA, Premier League ou UEFA em vídeo (Roma x Real e títulos de De Bruyne/Salah só em foto).
