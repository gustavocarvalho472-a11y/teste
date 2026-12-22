# Liverpool Are Making the Same Mistake With Van Dijk (Beyond Success, dez/2026)

Roteiro aprovado: `roteiros/vandijk-same-mistake.md`. Pipeline copiado de `../endrick-mourinho/`; o que mudou:

- `build_full.py`: `B()` recebe o **segundo exato** dentro da narração em que cada plano entra (pausas medidas no MP3), e `SB()` faz o mesmo nas falas reais. `cut()` iguala o volume das falas ao da narração e junta trechos com pausa curta. Recusa take repetido e plano que passe do fim da câmera.
- `comps.js`: `cutout` (recorte com fundo em paralaxe), `tquote` (citação que aparece palavra a palavra, foto à direita), `offers` (as duas propostas, 1+1 x 2+1), `nums` (números gigantes trocando ao lado do recorte), `exits` (colunas de jogadores com carimbo FREE/valor), `games`, `doors` (os três finais), `title4`, e `pan` em `photo` (câmera desce a foto vertical).
- `matte.py`: recorte com isnet (`/opt/matte/isnet.onnx`) direto no onnxruntime. `stills.sh`: um quadro por plano + folhas de contato em ~20 s.
- `mix_music.py`: trilha por capítulo; `assets/sfx` (boom, whoosh, hit) sintetizado em numpy.
- **Fonte:** a família `Serif` batia com a palavra-chave genérica `serif` do CSS e caía em Times. Virou `InstSerif`.

```bash
SPEED=1.06 python3 tts.py && python3 build_full.py && ./stills.sh
for i in 0 1 2 3; do STAGE=stage_full.html node render_stage.js frames build/frames 25 $((i*2951)) $(((i+1)*2951)) & done; wait
python3 mix_music.py && python3 make_srt.py
ffmpeg -framerate 25 -i build/frames/%05d.jpg -i build/final_audio.wav -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart out/vandijk-same-mistake.mp4
```

## Fontes (mídia fora do git)
| Arquivo | Origem | Uso / risco |
|---|---|---|
| gerrard | YouTube bcXV_-_AgEg (The Overlap, 14/12/2026) | 3 falas; recorte tira logo e placas de aposta |
| vvd_talk | YouTube zncvkYcHstg (talkSPORT, 11/2026) | debate "um ano ou dois"; recorte tira a tarja |
| barca_es | YouTube ZnYgmcZyvQY (Más que Pelotas, 12/2026) | oferta ao Barça e "gratis não é barato" |
| gun_pep_sad | YouTube kNMab42VudU (Gündogan, 07/2023) | Pep "kind of a sad way"; recorte tira legenda e logo |
| gun_first | vídeo do Gündogan para os torcedores do Barça (06/2023) | "Hola, culers"; recorte acima da legenda |
| pep_return | YouTube c1rdaUj-II4 (23/08/2024) | "He called me… yes, immediately" e "It wasn't expected" |
| vvd_2026 | YouTube OT6P9u9IRn4 (Beast Mode On, 2026) | Van Dijk sobre o dia do título + b-roll |
| iraola | YouTube p2hJ2WGM2mk (coletiva do Liverpool, 12/2026) | só b-roll |
| araujo_future | YouTube V7yXq4N46U8 | só áudio (voz do intérprete, painel da UEFA) |

Fotos: Pinterest (`assets/pin`). Brasões: upload.wikimedia.org. Nada de FIFA, Premier League ou UEFA em vídeo.
