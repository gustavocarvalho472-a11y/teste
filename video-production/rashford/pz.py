"""pz.py file a b : speech islands (start end) between pauses"""
import sys,subprocess,numpy as np
f,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",f,"-vn","-ac","1","-ar","16000","-af","highpass=f=90","-f","f32le","-"]),dtype=np.float32)
n=len(x)//160; e=np.sqrt(np.mean(x[:n*160].reshape(n,160)**2,1)); e=np.convolve(e,np.ones(5)/5,'same'); th=np.percentile(e,20)+.10*(np.percentile(e,95)-np.percentile(e,20)); on=e>th
isl=[];s=None
for i,v in enumerate(on):
    if v and s is None: s=i
    if not v and s is not None:
        if isl and s-isl[-1][1]<14: isl[-1][1]=i
        else: isl.append([s,i])
        s=None
if s is not None: isl.append([s,n])
print(f.split('/')[-1],' '.join(f'{a+p/100:.2f}-{a+q/100:.2f}' for p,q in isl if q-p>6))
