import sys,subprocess,numpy as np
f,a,b=sys.argv[1],float(sys.argv[2]),float(sys.argv[3])
x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-ss",str(a),"-i",f,"-t",str(b-a),"-ac","1","-ar","16000","-f","f32le","-"]),dtype=np.float32)
n=1600;r=[20*np.log10(np.sqrt(np.mean(x[i:i+n]**2))+1e-9) for i in range(0,len(x)-n,n)]
print(" ".join(f"{a+i*.1:.1f}:{int(v)}" for i,v in enumerate(r)))
