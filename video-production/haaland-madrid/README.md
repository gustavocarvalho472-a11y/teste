# Real Madrid Said Haaland Would Sit on the Bench… Now They Want Him (Beyond Success, dez/2026)

Roteiro aprovado: `roteiros/haaland-madrid-bench.md`. Pipeline copiado de `../vandijk-gundogan/`; o que mudou:

- `asr_p.py` (Whisper small multilíngue em 4 processos), `asr_e.py` (inglês em paralelo), `w.py` e `cw.py` (conferem palavra por palavra uma janela da fonte ou o corte final), `env2.py` (pausas da fonte), `pauses.py` (início de cada frase na narração), `shots.py` (cortes de câmera + um quadro por segundo).
- `pin.sh CHAVE N URL`: baixa um painel do Pinterest direto para `assets/pin/`.
- `comps.js`: `title4` aceita `t3pre` e `t1s`; `exits` aceita `bdy` (altura da faixa).
- `thumb/thumb.html` + `shot.js`: capa BENCH / HIM? por código.

```bash
SPEED=1.06 python3 tts.py && python3 pauses.py && python3 build_full.py && ./stills.sh
for i in 0 1 2 3; do STAGE=stage_full.html node render_stage.js frames build/frames 25 $((i*3292)) $(((i+1)*3292)) & done; wait
python3 mix_music.py && python3 make_srt.py
ffmpeg -framerate 25 -i build/frames/%05d.jpg -i build/final_audio.wav -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart out/haaland-bench.mp4
```

## Fontes (mídia fora do git)
| Arquivo | Origem | Uso / risco |
|---|---|---|
| flo_2022 | YouTube 8_40wt8CB7I (El Chiringuito, 15/06/2022) | só o áudio da frase do banco; imagem inútil |
| flo_ivan | YouTube 8Iifu03hJQ0 (mesma entrevista, 1080p) | b-roll mudo e quadros parados |
| espn_dec | YouTube Rvn3S_j9De8 (ESPN FC, 12/2026) | Alex Kirkland, 2 falas; recorte tira a tarja |
| rio_22 | YouTube 9kCeqFls-dU (Rio Ferdinand Presents, 03/2022) | Romano; quadro 860 px ampliado |
| anc_as22 | YouTube QBG8_Bi-R7E (AS, 04/2022) | só áudio (painel da UEFA) |
| anc_surp | YouTube Y3SJemQC2Fc (CGTN, 04/06/2023) | Ancelotti; recorte tira legenda e nome |
| jos_pres | YouTube s_rKMsNzjAM (AS, 06/2023) | Florentino apresenta Joselu |
| benz_bye | YouTube If1ER5MZPyg (Guardian, 06/2023) | b-roll da despedida do Benzema |
| flo_26 | YouTube nH8Twsg-thk (laSexta, 13/05/2026) | "Cuando hay uno bueno, voy a por él" |
| riq_dec / riq_horm | YouTube 24wVV4L_8Is e hYoNepZ8fM8 (El Hormiguero, 03/06/2026) | promessa do Riquelme; trecho curto |
| riq_prom | YouTube lsnfSbPpxSk (Europa Press) | b-roll da campanha |
| talk_jun | YouTube z7v67bubwc0 (talkSPORT, 06/2026) | Simon Jordan |
| haa_hayters | YouTube tndFfQYCHos (01/2025) | só áudio (painel da UEFA) |
| sky_dec | YouTube RQoeYTeMHhI (Sky Sports News, 09/12/2026) | Jamie O'Hara |

Fotos: Pinterest (`assets/pin`). O selo da FIFA foi retirado da camisa no recorte `haa_fist.png`. Nada de FIFA, Premier League ou UEFA em vídeo.
