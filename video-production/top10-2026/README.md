# The 10 Moments That Defined Football in 2026 (Top 10, 8:40)

Countdown from 10 to 1, built on the recap-2026 pipeline (`../recap-2026`), with the media linked from there. The MP4 is delivered in the chat, not in git.

## Pipeline
1. `lines.txt` → `tts.py` (Kokoro bm_george, SPEED 1.06) → `assets/vo/*.mp3` + `durations.json`
2. `cuts.py` cuts the real soundbites (`MOU1`, the Mourinho line from Diario AS, is new; the rest come from the recap).
3. `CHECK=1 python3 build_top10.py` reports window, repeat and 3-second errors. Then `python3 build_top10.py` writes `timeline.js` and `build/audio.json`.
4. `bash stills.sh` builds contact sheets of one still per shot (`build/st_N.jpg`) for review.
5. `echo "0 13015" > build/todo.txt; bash render_todo.sh build/frames3` renders the frames. Then `python3 mix_music.py`, `python3 make_srt.py` and `bash enc.sh`.

## New components
- `top10` board (`comps.js`): 10 at the top, 1 at the bottom, hidden (`hide1`) until the reveal (`reveal`). The current item is lit (`lit`), and the photo of the lit item sits on the right.
- `rank` overlay (`stage_full.html`): a big lime number and a serif title over the real footage of each reveal.

## Sources added for the Top 10
| Key | File | Use |
|---|---|---|
| SCF | sc_final_fcb | FC Barcelona highlights, Super Cup final (TV, ≤3 s) |
| MOP | mou_presentation | Diario AS, Mourinho presentation (interview + MOU1) |
| KVC | kdb_vs_city | CityzensHD De Bruyne cam (TV, ≤3 s) |
| CNH / CVH / LBH / MFH | club highlights | City–Napoli, City–Villa, Liverpool–Brentford, United–Forest (TV, ≤3 s) |
| KSG | kane_season_goals | Bundesliga, Kane's goals (TV, ≤3 s, counter cropped) |
| R26 | ../kdb/assets/real/kdb_returns_2026 | fan footage at the Etihad, chant |
| WCA / FR2 / ARS / BOX / BEL | fan footage | MetLife anthems, Ferran goal, Atlanta semi, Boxpark, Herzele |

## Lessons
- Coarse `fine.py` sheets are offset by half a step. `msheet.py` grabs exact-time frames instead.
- Club highlight packages put their bugs in different places: top-left score, bottom full-time bar, top-right subscribe button. Check each take on the stills.
- `salah_salutes` 37 s is a dissolve, so use 198 s and 205 s.
