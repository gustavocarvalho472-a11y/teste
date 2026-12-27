#!/usr/bin/env python3
"""British narration (Kokoro ONNX, bm_george, en-gb): one MP3 per beat from lines.txt. Usage: python3 tts.py [ids...]"""
import os, sys, subprocess, json
import soundfile as sf
from kokoro_onnx import Kokoro
ROOT = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get("OUTDIR", f"{ROOT}/assets/vo"); os.makedirs(OUT, exist_ok=True)
# names are given straight in phonemes (respelling them with hyphens made the voice say "Mo-ree-en-yo" and "Kom-pay-nee")
PH = {"Rasmus Højlund": "ɹˈasməs hˈɔɪlənd", "Højlund": "hˈɔɪlənd", "Benjamin Šeško": "bˈɛndʒəmɪn ʃˈɛʃkəʊ", "Šeško": "ʃˈɛʃkəʊ", "Wout Weghorst": "vˈaʊt vˈɛɡhɔːst", "Weghorst": "vˈɛɡhɔːst", "Joshua Zirkzee": "dʒˈɒʃjuːə zˈɜːkziː", "Zirkzee": "zˈɜːkziː", "Erik ten Hag": "ˈɛɹɪk tɛn hˈɑːɡ", "Ten Hag": "tɛn hˈɑːɡ", "van Nistelrooy": "van nˈɪstəlɹɔɪ", "Siu": "siːˈuː", "Patrice Evra": "patɹˈiːs ˈɛvɹə", "Evra": "ˈɛvɹə", "Mauricio Pochettino": "maʊɹˈiːsiəʊ pˌɒtʃɛtˈiːnəʊ", "Georgina": "dʒɔːdʒˈiːnə", "Al Nassr": "al nˈasə", "Rio Ferdinand": "ɹˈiːəʊ fˈɜːdɪnand", "Bruno Fernandes": "bɹˈuːnəʊ fəˈnandɛz", "Ruud": "ɹˈuːd", "Arteta's": "ɑːtˈɛtəz", "Arteta": "ɑːtˈɛtə", "Haaland": "hˈɔːlənd", "Dembélé": "dɛmbɛlˈeɪ", "Magalhães": "mˌaɡəljˈaɪʃ", "Tuchel's": "tˈuːkəlz", "Tuchel": "tˈuːkəl",
      "Lamine Yamal": "lɐmˈiːn jəmˈal", "Kylian Mbappé": "kˈɪliən ɛmbapˈeɪ", "Rúben Amorim": "ɹˈuːbən ˌaməɹˈiːm", "Xabi Alonso": "ʃˈabi ɐlˈɒnsəʊ", "Ferran Torres": "fɛɹˈan tˈɒɹɛs",
      "Paris Saint-Germain": "pˈaɹi sˌaŋ ʒɜːmˈaŋ", "Salah's": "sˈɑːləz", "Salah": "sˈɑːlə", "Kai Havertz": "kˈaɪ hˈɑːvəts", "Ousmane": "ˈuːsmɑːn", "Ballon d'Or": "bˈalɒn dˈɔː", "Bernabéu": "bˌɜːnɐbˈeɪuː", "José Mourinho": "ʒəʊzˈeɪ mɔːɹˈiːnjəʊ", "Mourinho": "mɔːɹˈiːnjəʊ", "Napoli": "nˈapəli", "De Bruyne": "də bɹˈɔɪnə", "Maresca": "maɹˈɛskə", "Enzo Fernández": "ˈɛnzəʊ fɜːnˈandɛz"}
import re
def phon(k, t):
    out = []
    for p in re.split("(" + "|".join(map(re.escape, PH)) + ")", t):
        if p in PH: out.append(PH[p])
        elif p.strip(): x = k.tokenizer.phonemize(p, "en-gb"); out.append(("" if re.match(r"[.,?!']", p) else " ") + x + " ")
    return re.sub(r"\s+([.,?!])", r"\1", re.sub(r"\s+", " ", "".join(out))).strip()
VOICE = os.environ.get("VOICE", "bm_george")
k = Kokoro("/opt/kokoro/kokoro-v1.0.onnx", "/opt/kokoro/voices-v1.0.bin")
only = sys.argv[1:]; durs = json.load(open(f"{OUT}/durations.json")) if os.path.exists(f"{OUT}/durations.json") else {}
for line in open(os.environ.get("LINES", f"{ROOT}/lines.txt")):
    if "|" not in line: continue
    i, t = line.strip().split("|", 1)
    if only and i not in only: continue
    s, sr = k.create(phon(k, t), is_phonemes=True, voice=VOICE, speed=float(os.environ.get("SPEED", 1.07)), lang="en-gb", sentence_pause=0.3)
    wav = f"{OUT}/{i}.wav"; sf.write(wav, s, sr)
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", wav, "-af", "silenceremove=start_periods=1:start_threshold=-50dB,areverse,silenceremove=start_periods=1:start_threshold=-50dB,areverse", "-ar", "48000", "-b:a", "192k", f"{OUT}/{i}.mp3"], check=True)
    os.remove(wav)
    durs[i] = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{OUT}/{i}.mp3"]))
    print(i, round(durs[i], 2), flush=True)
json.dump(durs, open(f"{OUT}/durations.json", "w"), indent=1)
print("TOTAL", round(sum(durs.values()), 1))
