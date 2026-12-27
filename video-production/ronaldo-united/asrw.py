"""asrw.py file a:b a:b ... : ASR of exact windows (base.en + small)"""
import sys, subprocess, numpy as np, sherpa_onnx
f=sys.argv[1]
M="/opt/asr/sherpa-onnx-whisper-base.en"; r1=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f"{M}/base.en-encoder.int8.onnx",decoder=f"{M}/base.en-decoder.int8.onnx",tokens=f"{M}/base.en-tokens.txt",task="transcribe",num_threads=2)
for w in sys.argv[2:]:
    a,b=map(float,w.split(':')); x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",f,"-vn","-ac","1","-ar","16000","-f","f32le","-"]),dtype=np.float32)
    x=np.concatenate([np.zeros(4800,np.float32),x,np.zeros(8000,np.float32)]); s=r1.create_stream(); s.accept_waveform(16000,x); r1.decode_stream(s); print(w,'|',s.result.text.strip(),flush=True)
