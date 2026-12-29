"""asr_en.py win file[:a:b] … : fast English transcript (base.en, 3 processes) with start times"""
import sys,subprocess,numpy as np
from concurrent.futures import ProcessPoolExecutor
M="/opt/asr/sherpa-onnx-whisper-base.en"; rec=None
def one(j):
    global rec
    f,a,w=j
    if rec is None:
        import sherpa_onnx; rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f"{M}/base.en-encoder.int8.onnx",decoder=f"{M}/base.en-decoder.int8.onnx",tokens=f"{M}/base.en-tokens.txt",task="transcribe",num_threads=1)
    x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-ss",str(a),"-t",str(w),"-i",f"assets/real/{f}.mp4","-vn","-ac","1","-ar","16000","-f","f32le","-"]),dtype=np.float32); s=rec.create_stream(); s.accept_waveform(16000,x); rec.decode_stream(s); return f,a,s.result.text.strip()
if __name__=="__main__":
    w=float(sys.argv[1]); J=[]
    for z in sys.argv[2:]:
        f,*r=z.split(':'); d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"assets/real/{f}.mp4"])); a,b=(float(r[0]),min(d,float(r[1]))) if r else (0,d)
        while a<b-.5: J.append((f,round(a,1),w)); a+=w
    with ProcessPoolExecutor(3) as e:
        for f,a,t in e.map(one,J): print(f"{f} [{a:6.1f}] {t}",flush=True)
