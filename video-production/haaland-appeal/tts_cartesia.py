#!/usr/bin/env python3
"""Cartesia (sonic-3, voice Benedict, British) narration: one MP3 per line of lines.txt. Usage: python3 tts_cartesia.py [ids...]
The API key is injected by the session's network proxy for api.cartesia.ai (never stored here)."""
import os, sys, json, subprocess
ROOT = os.path.dirname(os.path.abspath(__file__)); OUT = f"{ROOT}/assets/vo_c"; os.makedirs(OUT, exist_ok=True)
VOICE = "3c0f09d6-e0d7-499c-a594-70c5b7b93048"   # Benedict - Measured Mediator
only = sys.argv[1:]; dp = f"{OUT}/durations.json"; durs = json.load(open(dp)) if os.path.exists(dp) else {}
for line in open(f"{ROOT}/lines.txt"):
    if "|" not in line: continue
    i, t = line.strip().split("|", 1)
    if only and i not in only: continue
    body = {"model_id": "sonic-3", "transcript": t, "voice": {"mode": "id", "id": VOICE}, "language": "en", "generation_config": {"speed": float(os.environ.get("SPEED", "1.0"))},
            "output_format": {"container": "wav", "encoding": "pcm_s16le", "sample_rate": 44100}}
    raw = f"{OUT}/{i}_raw.wav"
    r = subprocess.run(["curl", "-s", "-f", "-X", "POST", "https://api.cartesia.ai/tts/bytes", "-H", "Cartesia-Version: 2025-04-16",
                        "-H", "Content-Type: application/json", "--data-binary", json.dumps(body), "-o", raw])
    if r.returncode: print(i, "FAILED", flush=True); continue
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", raw, "-af", "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse",
                    "-ar", "48000", "-b:a", "192k", f"{OUT}/{i}.mp3"], check=True)
    os.remove(raw)
    durs[i] = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{OUT}/{i}.mp3"]))
    print(i, round(durs[i], 2), flush=True)
    json.dump(durs, open(dp, "w"), indent=1)
print("TOTAL", round(sum(durs.values()), 1))
