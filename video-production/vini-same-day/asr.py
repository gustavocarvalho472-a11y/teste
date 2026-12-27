"""asr.py lang file : windowed transcript with timestamps (cut at quiet points)"""
import sys,subprocess,numpy as np,sherpa_onnx
lang,f=sys.argv[1:3]
if lang=='en':
    M="/opt/asr/sherpa-onnx-whisper-base.en"; r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f"{M}/base.en-encoder.int8.onnx",decoder=f"{M}/base.en-decoder.int8.onnx",tokens=f"{M}/base.en-tokens.txt",task="transcribe",num_threads=1)
else:
    M="/opt/asr/sherpa-onnx-whisper-small"; r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f"{M}/small-encoder.int8.onnx",decoder=f"{M}/small-decoder.int8.onnx",tokens=f"{M}/small-tokens.txt",language=lang,task="transcribe",num_threads=1)
x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f,"-vn","-ac","1","-ar","16000","-f","f32le","-"]),dtype=np.float32)
n=len(x)/16000; t=0
while t<n-.5:
    e=min(n,t+14)
    if e<n:
        s=x[int((t+8)*16000):int(e*16000)]; k=len(s)//1600; en=np.sqrt(np.mean(s[:k*1600].reshape(k,1600)**2,1)); e=t+8+(int(np.argmin(en))+.5)*.1
    y=np.concatenate([np.zeros(3200,np.float32),x[int(t*16000):int(e*16000)],np.zeros(8000,np.float32)]); s=r.create_stream(); s.accept_waveform(16000,y); r.decode_stream(s)
    print(f'{t:.1f}-{e:.1f}| {s.result.text.strip()}',flush=True); t=e
