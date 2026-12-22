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

| tv_bar26 | YouTube 3SaPwy_SGjw (Man City, Barcelona 2-1 City, 08/12/2026) | gol e comemorações do Haaland |
| tv_rma25 | YouTube -zstdRA01FA (Man City, City 2-3 Real, 11/02/2025) | 2 gols do Haaland, abraço do Mbappé |
| tv_ber25 | YouTube tFvJoamRBwY (Man City, Real 1-2 City, 10/12/2025) | pênalti do Haaland no Bernabéu |
| tv_eti26 | YouTube S6b91WjFYB4 (Man City, City 1-2 Real, 17/03/2026) | gol do Haaland, pênalti do Vini, abraço dos dois |
| tv_4x0 / tv_7x0 | YouTube AbP2_pXLkFE e 5B_ZXp-nil4 (Man City, 2023) | 4-0 no Real; 5 gols no Leipzig |
| tv_bvb | YouTube IHXXU4L6el8 (Borussia Dortmund, "Alle 86 Tore") | gols no Dortmund |
| fan_camp1 | YouTube YHgO6FeC09g (Vishwa, vídeos da arquibancada no Camp Nou) | gol do Haaland visto de perto |
| fan_ber25 | YouTube uQWNDGbr3rY (P. Wilan, arquibancada do Bernabéu) | só o som da torcida |

Fotos: Pinterest (`assets/pin`). O selo da FIFA foi retirado da camisa no recorte `haa_fist.png`. Nada de FIFA em vídeo.

## v3 (gols) e versão com áudio em português
- O dono liberou imagem de TV com **até 3 s por lance**. `build_full.py` tem `CLIPS` (recorte e janela de cada lance), `M(...)` coloca o lance e `seq()` recusa mais de 3 s. Os lances entram mudos; a torcida vem do vídeo de um torcedor (`crowd`).
- Material de jogo é 25/50 qps: a sequência é extraída a 25 qps e o componente `video` recebe `r=25` (a 30 qps o movimento engasga).
- `fine.py NOME a b`: folha com 5 quadros por segundo para achar os cortes (o detector de cena falha em gramado para gramado).
- `remap3.py ANTIGO.json QUADROS_ANTIGOS QUADROS_NOVOS` + `render_todo.sh QUADROS_NOVOS`: com a mesma duração, renderiza só os planos trocados (1.305 de 13.091 quadros, cerca de 1 min).
- `pt/`: `lines_pt.txt` (cada frase com o segundo em que a frase inglesa começa), `tts_pt.py` (pm_alex narra, pm_santa dubla as falas reais), `mix_pt.py` (fala original baixinha por baixo). A imagem é a mesma; os letreiros ficam em inglês.
```bash
python3 build_full.py && python3 remap3.py build/timeline_v2.json build/frames2 build/frames3 && ./render_todo.sh build/frames3
python3 mix_music.py && ./enc.sh          # inglês: out/haaland-bench-v3.mp4
python3 pt/tts_pt.py && python3 pt/mix_pt.py   # português: out/haaland-bench-v3-PT.mp4
```
