#!/usr/bin/env python3
"""British narration (Kokoro ONNX, bm_george, en-gb): one MP3 per beat from lines.txt. Usage: python3 tts.py [ids...]"""
import os, sys, subprocess, json
import soundfile as sf
from kokoro_onnx import Kokoro
ROOT = os.path.dirname(os.path.abspath(__file__)); OUT = f"{ROOT}/assets/vo"; os.makedirs(OUT, exist_ok=True)
SAY = {"Mbappé's": "Em-bappay's", "Mbappé": "Em-bappay", "Haaland's": "Hah-land's", "Haaland": "Hah-land", "Raphinha": "Rafeen-yah", "Yamal": "Yah-mal",
       "Lamine": "Lah-meen", "Bernabéu": "Bernabay-oo", "Clásicos": "Classicos", "Clásico": "Classico", "Camp Nou": "Camp Noo", "Mourinho's": "Mo-reen-yo's",
       "Mourinho": "Mo-reen-yo", "José": "Hozay", "Maresca": "Ma-ress-ka", "Rodri": "Rod-ree", "Flick's": "Flick's", "six-yard": "six yard",
       "Diomande's": "Dee-oh-mahn-day's", "Diomande": "Dee-oh-mahn-day", "Camavinga": "Kama-ving-ga", "Arteta's": "Ar-tetta's", "Vinicius": "Vinicius",
       "centre-backs": "centre backs", "full-backs": "full backs", "half-time": "half time", "2032": "twenty thirty-two", "2022": "twenty twenty-two", "2024": "twenty twenty-four", "2026": "twenty twenty-six"}
VOICE = os.environ.get("VOICE", "bm_george")
k = Kokoro("/opt/kokoro/kokoro-v1.0.onnx", "/opt/kokoro/voices-v1.0.bin")
only = sys.argv[1:]; durs = json.load(open(f"{OUT}/durations.json")) if os.path.exists(f"{OUT}/durations.json") else {}
for line in open(f"{ROOT}/lines.txt"):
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
