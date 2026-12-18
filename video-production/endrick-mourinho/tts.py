#!/usr/bin/env python3
"""British narration (Kokoro ONNX, bm_george, en-gb): one MP3 per beat from lines.txt. Usage: python3 tts.py [ids...]"""
import os, sys, subprocess, json
import soundfile as sf
from kokoro_onnx import Kokoro
ROOT = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get("OUTDIR", f"{ROOT}/assets/vo"); os.makedirs(OUT, exist_ok=True)
SAY = {"Vinícius": "Vin-ee-see-us", "Ávila": "Ah-vee-la", "Rüdiger": "Roo-diger", "Xabi": "Shah-bee", "Lyon": "Lee-on", "Olimpico": "Oh-limpico", "Stadio": "Stah-dio", "Copa del Rey": "Copa del Ray", "three-one": "three one", "Four-three": "Four three", "One-nil": "One nil", "Mbappé's": "Em-bappay's", "Mbappé": "Em-bappay", "Haaland's": "Hah-land's", "Haaland": "Hah-land", "Raphinha": "Rafeen-yah", "Yamal": "Yah-mal",
       "Lamine": "Lah-meen", "Bernabéu": "Bernabay-oo", "Clásicos": "Classicos", "Clásico": "Classico", "Camp Nou": "Camp Noo", "Mourinho's": "Mo-reen-yo's",
       "Mourinho": "Mo-reen-yo", "José": "Hozay", "Maresca": "Ma-ress-ka", "Rodri": "Rod-ree", "Flick's": "Flick's", "six-yard": "six yard", "2025": "twenty twenty-five", "2034": "twenty thirty-four", "2027": "twenty twenty-seven", "2023": "twenty twenty-three", "958-page": "nine-hundred-and-fifty-eight-page", "114 of the 115": "a hundred and fourteen of the hundred and fifteen", "114": "a hundred and fourteen", "Khusanov": "Hoo-sah-nov", "Laporta": "La-porta", "1937": "nineteen thirty-seven", "Pochettino": "Potchettino", "Keane": "Keen", "De Bruyne's": "De Broyna's", "De Bruyne": "De Broyna", "Courtois": "Cor-twah", "Genk": "Ghenk", "Lijnen": "Lie-nen", "Wilmots": "Vill-mots", "Agüero": "Agwairo", "Jürgen": "Yur-gen", "Drongen": "Drong-en", "Bosz": "Boss", "Etihad": "Etti-had", "Gündogan": "Gun-doh-gan"}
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
