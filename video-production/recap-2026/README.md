# Nobody Predicted Football in 2026 (Beyond Success, dez/2026)

Roteiro e checagem: `roteiros/football-2026-nothing-is-eternal.md`. Kit: `roteiros/football-2026-nothing-is-eternal-publicacao.md`. Pipeline copiado de `../vini-mourinho/`; o que mudou:

- `sc.py NOME`: cortes de cena de cada fonte -> `build/sc_NOME.json`; `build_full.py` monta as janelas de plano único sozinho a partir deles (dissolves de SLS, UPF e FER foram conferidos no olho).
- `seg.py arquivo a b`: trechos de fala entre pausas, para achar o ponto de corte das falas reais (conferir sempre com `cw.py`).
- `CHECK=1 python3 build_full.py`: lista todos os erros de janela, lance de TV acima de 3 s e take repetido de uma vez, sem extrair quadros.
- **Folhas de `fine.py` com passo grande ficam adiantadas meio passo** (o quadro do rótulo T é, na verdade, T + passo/2). Escolha o segundo exato numa folha de passo pequeno ou confira na foto do plano (`stills.sh`).
- `comps.js`: `title2` aceita `t1`/`t2`.
- `node_modules` é link para `../kdb/node_modules` (fontes Inter/Barlow).

```bash
SPEED=1.06 python3 tts.py && python3 pauses.py > build/pauses.txt && python3 build_full.py && ./stills.sh
echo "0 14596" > build/todo.txt && ./render_todo.sh build/frames3     # ~12 min
python3 mix_music.py && python3 make_srt.py && ./enc.sh
```

## Fontes (mídia fora do git, importadas pelo vidIQ)
| Chave | Arquivo | YouTube | Uso / risco |
|---|---|---|---|
| PEM | pep_message | JfPyCmvsWqc (Man City) | "Nothing is eternal"; legenda queimada cortada |
| PES | pep_speech_etihad | ZZExbUUKI5M (Premier League) | até 3 s, mudo |
| ART | arteta_trophy | bXt8HljRkIQ (Sky Sports) | fala de 3 s |
| AUC | arteta_ucl_final | XET-foCSrTE (HaytersTV, painel UEFA) | só áudio |
| CAR | carrick_forest | iGxoRmbJsdw (Man United) | coletiva |
| SAL | salah_inside | 7_l0JsC_4EA (Liverpool FC, 360p) | só áudio |
| SLS | salah_salutes | Ev5eZenx6G0 (Liverpool FC) | até 3 s, mudo |
| PBE | poch_belgium | aHgMiXJ5xgo (AS, coletiva FIFA) | só áudio |
| POA | poch_post_arsenal | 0UilGRlkTKA (Man United) | coletiva |
| KBD | kane_bdo_bayern | 407tY1wz-w0 (FC Bayern) | até 3 s, mudo |
| KBL | kane_bundesliga | 6XKIFLNOKgY (Bundesliga) | até 3 s, mudo |
| BOU | bou_city_hl | zcKqgfJYsz0 (Man City) | até 3 s, mudo |
| AMU | ars_mu_hl | Fj83CVU-wnY (Arsenal) | até 3 s, mudo |
| ARR | ars_players_react | eOHBav3NyXw (Arsenal) | festa dos jogadores |
| LIFT | ars_lift | Wm8SicWsKMI (Arsenal) | até 3 s, mudo |
| UPF | ucl_pens_fan | uSZmHwZfyF4 (torcedor, Budapeste) | som próprio baixo |
| THO | ucl_final_thogden | X-P2r93cR0w (vlog, 360p) | placar do vlog cortado |
| FER | ferran_goal_fan | fc0lXaUFdwg (torcedor, MetLife) | som próprio baixo |
| AFP | spain_fans_afp | CjDboHKiSMk (AFP) | logo cortado |

Fotos: Pinterest (`assets/pin`); `st_upf118` e `st_lift657` são quadros dos próprios vídeos.
