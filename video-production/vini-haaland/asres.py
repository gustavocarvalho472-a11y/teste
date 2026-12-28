import sys,subprocess,numpy as np,sherpa_onnx
M="/opt/asr/sherpa-onnx-whisper-small"; r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f"{M}/small-encoder.int8.onnx",decoder=f"{M}/small-decoder.int8.onnx",tokens=f"{M}/small-tokens.txt",language='es',task="transcribe",num_threads=2)
for w in sys.argv[2:]:
    a,b=map(float,w.split(':')); x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",sys.argv[1],"-vn","-ac","1","-ar","16000","-f","f32le","-"]),dtype=np.float32)
    x=np.concatenate([np.zeros(4800,np.float32),x,np.zeros(8000,np.float32)]); s=r.create_stream(); s.accept_waveform(16000,x); r.decode_stream(s); print(w,'|',s.result.text.strip(),flush=True)
