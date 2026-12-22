#!/usr/bin/env python3
"""British narration (Kokoro ONNX, bm_george, en-gb): one MP3 per beat from lines.txt. Usage: python3 tts.py [ids...]"""
import os, sys, subprocess, json
import soundfile as sf
from kokoro_onnx import Kokoro
ROOT = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get("OUTDIR", f"{ROOT}/assets/vo"); os.makedirs(OUT, exist_ok=True)
SAY = {"Haaland's": "Hah-land's", "Haaland": "Hah-land", "Mbappé": "Em-bappay", "Pérez": "Peh-rez", "Florentino": "Floren-teeno", "Vinícius Júnior": "Vin-ee-see-us Junior", "Vinícius": "Vin-ee-see-us", "Benzema": "Ben-zeh-ma",
       "Ancelotti": "An-cheh-lotti", "Joselu": "Hoh-seh-loo", "Riquelme": "Ree-kel-may", "Enrique": "En-ree-kay", "Carlos Carpio": "Carlos Car-pee-oh", "Olise": "Oh-lee-say", "Romano": "Roh-mah-no", "Fabrizio": "Fa-britsio", "Espanyol": "Espan-yol",
       "Copa del Rey": "Copa del Ray", "Ballon d'Or": "Ballon Dor", "Hansi": "Hann-see", "Figo": "Fee-go", "Deportivo": "Depor-teevo", "four nil": "four nil"}
VOICE = os.environ.get("VOICE", "bm_george")
k = Kokoro("/opt/kokoro/kokoro-v1.0.onnx", "/opt/kokoro/voices-v1.0.bin")
only = sys.argv[1:]; durs = json.load(open(f"{OUT}/durations.json")) if os.path.exists(f"{OUT}/durations.json") else {}
for line in open(os.environ.get("LINES", f"{ROOT}/lines.txt")):
    if "|" not in line: continue
    i, t = line.strip().split("|", 1)
    if only and i not in only: continue
    for a, b in SAY.items(): t = t.replace(a, b)
    s, sr = k.create(t, voice=VOICE, speed=float(os.environ.get("SPEED", 1.07)), lang="en-gb", sentence_pause=0.3)
    wav = f"{OUT}/{i}.wav"; sf.write(wav, s, sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-af", "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse", "-ar", "48000", "-b:a", "192k", f"{OUT}/{i}.mp3"], check=True)
    os.remove(wav)
    durs[i] = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{OUT}/{i}.mp3"]))
    print(i, round(durs[i], 2), flush=True)
json.dump(durs, open(f"{OUT}/durations.json", "w"), indent=1)
print("TOTAL", round(sum(durs.values()), 1))
