#!/usr/bin/env python3
"""British narration (Kokoro ONNX, bm_george, en-gb): one MP3 per beat from lines.txt. Usage: python3 tts.py [ids...]"""
import os, sys, subprocess, json
import soundfile as sf
from kokoro_onnx import Kokoro
ROOT = os.path.dirname(os.path.abspath(__file__)); OUT = os.environ.get("OUTDIR", f"{ROOT}/assets/vo"); os.makedirs(OUT, exist_ok=True)
# names are given straight in phonemes (respelling them with hyphens made the voice say "Mo-ree-en-yo" and "Kom-pay-nee")
PH = {"Mauricio Pochettino": "maʊɹˈɪsiəʊ pˌɒtʃɛtˈiːnəʊ", "Benjamin Šeško": "bˈɛnjəmˌiːn ʃˈɛʃkəʊ", "Micah Richards": "mˈaɪkə ɹˈɪtʃədz", "Bruno Fernandes": "bɹˈuːnəʊ fənˈændɛz", "Rúben Amorim": "ɹˈuːbən ˌamɔːɹˈiːm", "Amorim's": "ˌamɔːɹˈiːmz", "Amorim": "ˌamɔːɹˈiːm", "Vital": "viːtˈɑːl", "Bayern Munich": "bˈaɪən mjˈuːnɪk", "Pochettino": "pˌɒtʃɛtˈiːnəʊ", "Tielemans": "tˈiːləmənz", "Lineker": "lˈɪnɪkə", "Florentino Pérez": "flˌɒɹɛntˈiːnəʊ pˈɛɹɛθ", "Florentino's": "flˌɒɹɛntˈiːnəʊz", "Pérez": "pˈɛɹɛθ", "Haaland's": "hˈɔːləndz", "Haaland": "hˈɔːlənd", "Michael Olise": "mˈaɪkəl əʊlˈiːseɪ", "Raphinha": "ɹafˈiːnjə", "Lamine Yamal": "lamˈiːn jɐmˈɑːl", "Osasuna": "ˌɒsɐsˈuːnə", "Camp Nou": "kˈamp nˈuː", "Defensa Central": "dɛfˈɛnsə θɛntɹˈɑːl", "Diario Sport": "diˈɑːɹiəʊ spˈɔːt", "ESPN's": "ˌiːˌɛspˌiːˈɛnz", "ESPN": "ˌiːˌɛspˌiːˈɛn", "Vinícius Júnior": "vˌɪnˈiːsiːʌs dʒˈuːnjə", "Vinícius's": "vˌɪnˈiːsiːʌsɪz", "Vinícius": "vˌɪnˈiːsiːʌs", "José Mourinho": "ʒəʊzˈeɪ mɔːɹˈiːnjəʊ", "Mourinho's": "mɔːɹˈiːnjəʊz", "Mourinho": "mɔːɹˈiːnjəʊ", "Yan Diomande": "jˈan diːəʊmˈɑːndeɪ", "Diomande's": "diːəʊmˈɑːndeɪz", "Diomande": "diːəʊmˈɑːndeɪ", "Villarreal": "vˌiːjɐɹeɪˈal", "Bernabéu": "bˌɜːnɐbˈeɪuː", "Arda Güler": "ˈɑːdə ɡˈuːlə", "Güler": "ɡˈuːlə", "Mbappé": "ɛmbapˈeɪ", "Real Sociedad": "ɹeɪˈal sˌɒsiədˈad", "Valverde": "valvˈɛədeɪ", "Arteta's": "ɑːtˈɛtəz", "COPE": "kˈəʊpeɪ", "Fabrizio Romano": "fabɹˈiːtsiəʊ ɹəmˈɑːnəʊ", "Bernardo Silva": "bənˈɑːdəʊ sˈɪlvə", "VAR": "vˌiːˌeɪˈɑː"}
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
