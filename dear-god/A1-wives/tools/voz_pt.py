import sys,os,re
sys.path[:0]=['/root/video-ilustracao','/tmp/claude-0/s/512832457736/scratchpad']
os.environ['VIDEO_VOICE']='pm_alex'; os.environ['VIDEO_VOICE_SPEED']='0.94'
import numpy as np,soundfile as sf,narracao
from kokoro_onnx import Kokoro
from roteiro import R
tts=Kokoro('/root/tts/kokoro-v1.0.onnx','/root/tts/voices-v1.0.bin'); a,b=int(sys.argv[1]),int(sys.argv[2])
for i in range(a,b):
    t=R[i][2].replace('*','').rstrip('| '); out=[]
    for s in [x.strip() for x in t.split('|') if x.strip()]:
        w,sr=narracao.speak(tts,s); nz=np.where(abs(w)>.01)[0]; w=w[max(0,nz[0]-1200):nz[-1]+2400]
        out+= [w,np.zeros(int(.42*sr))]
    sf.write(f'/tmp/claude-0/s/512832457736/scratchpad/voz/pt/{i:03d}.wav',np.concatenate(out[:-1]),sr); print(i,round(sum(map(len,out))/sr,1))
