"""cuts.py NAME… : hard cuts of a proxy (build/px/NAME.mp4) by frame difference -> build/sc_NAME.json"""
import sys,subprocess,json,numpy as np
from concurrent.futures import ThreadPoolExecutor
def g(n):
    r=subprocess.run(['ffmpeg','-v','error','-i',f'build/px/{n}.mp4','-an','-vf','fps=25,scale=48:27','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    x=np.frombuffer(r,np.uint8).reshape(-1,27*48*3).astype(np.int16); d=np.abs(np.diff(x,axis=0)).mean(1); c=[]
    for i in range(len(d)):
        w=np.r_[d[max(0,i-6):i],d[i+1:i+7]]; m=np.median(w) if len(w) else 0
        if d[i]>7 and d[i]>2.6*m+3 and d[i]>=d[max(0,i-3):i+4].max(): c.append(round((i+1)/25,2))
    json.dump(dict(cuts=c,dur=len(x)/25),open(f'build/sc_{n}.json','w')); return n,len(c)
with ThreadPoolExecutor(3) as e: print(list(e.map(g,sys.argv[1:])))
