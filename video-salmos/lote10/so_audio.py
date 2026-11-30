"""Refaz só o áudio dos vídeos prontos (sem a chuva sintetizada) e troca a faixa nas cópias, sem
re-codificar a imagem. Mesma mixagem do 03_edit (voz + trilha só no fim, loudnorm -14 LUFS).

uso: python lote10/so_audio.py r01 r02 ...
"""
import importlib.util, json, os, shutil, subprocess, sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
sp = importlib.util.spec_from_file_location("ed", "03_edit.py"); ed = importlib.util.module_from_spec(sp); sp.loader.exec_module(ed)
ed.FINAL_SUAVE, ed.MUSICA_DB, ed.CHUVA_DB = 8, -90, -90  # o mesmo que a fila usou (--final-suave 8 --musica-db -90), sem chuva

def dur(f, s="v"):
    return float(subprocess.run(["ffprobe", "-v", "error", "-select_streams", f"{s}:0", "-show_entries", "stream=duration",
                                 "-of", "csv=p=0", f], capture_output=True, text=True).stdout.strip())

for V in sys.argv[1:]:
    shutil.copy(f"work/{V}/narracao.wav", "audio/narracao.wav")
    total = json.load(open(f"lote10/timeline_{V}.json"))["duracao_total"]
    wav = f"work/audio_limpo_{V}.wav"
    if os.path.exists(wav): os.remove(wav)
    ed.mixar_audio(total, total, wav)
    for nome, kbps in (("envio", "192k"), ("720p", "128k")):
        arq = f"out/{V}/oracao_{V}_{nome}.mp4"; tmp = arq + ".tmp.mp4"
        subprocess.run(["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-i", arq, "-i", wav,
                        "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", kbps, "-ar", "48000",
                        "-t", f"{dur(arq):.3f}", "-movflags", "+faststart", tmp], check=True)
        os.replace(tmp, arq)
    os.remove(wav)
    ln = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", f"out/{V}/oracao_{V}_envio.mp4", "-af", "ebur128",
                         "-f", "null", "-"], capture_output=True, text=True).stderr
    i = [l for l in ln.splitlines() if l.strip().startswith("I:")][-1].split()[1]
    print(f"{V} ok | vídeo {dur(f'out/{V}/oracao_{V}_envio.mp4'):.2f} s, áudio {dur(f'out/{V}/oracao_{V}_envio.mp4', 'a'):.2f} s | {i} LUFS", flush=True)
