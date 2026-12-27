"""removes AS TV's audio bars from the VAR footage (40-60 s): thin white bars over grass, inpainted frame by frame -> assets/real/var_clean.mp4 (starts at 40 s of the source)"""
import subprocess,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor
S='assets/real/var_vil.mp4'; W,H=1920,1080; Y0,Y1=480,1080; YC=int(.782*H)
raw=subprocess.run(['ffmpeg','-v','error','-ss','40','-t','20.2','-i',S,'-an','-vf',f'scale={W}:{H},fps=25','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
F=np.frombuffer(raw,np.uint8).reshape(-1,H,W,3).copy()
def fix(i):
    r=F[i,Y0:Y1]; lo=r.min(2)>205; c=YC-Y0; m=np.zeros(lo.shape,np.uint8)
    core=lo[c-6:c+7].mean(0)>.7
    n,lab=cv2.connectedComponents(core.astype(np.uint8)[None],connectivity=4); lab=lab[0]
    for k in range(1,n):
        xs=np.where(lab==k)[0]; a,b=xs[0],xs[-1]+1
        if b-a>34: continue
        col=lo[:,a:b].mean(1)>.6; t=c
        while t>0 and col[t-1]: t-=1
        u=c
        while u<len(col)-1 and col[u+1]: u+=1
        m[max(0,t-8):u+9,max(0,a-5):b+5]=255
    F[i,Y0:Y1]=cv2.inpaint(r,m,5,cv2.INPAINT_TELEA)
with ThreadPoolExecutor(4) as e: list(e.map(fix,range(len(F))))
subprocess.run(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','25','-i','-','-c:v','libx264','-crf','14','-preset','veryfast','-pix_fmt','yuv420p','assets/real/var_clean.mp4'],input=F.tobytes()); print(len(F))
for j,t in enumerate((.5,5,18)): cv2.imwrite(f'build/uc{j}.jpg',cv2.resize(F[int(t*25)],(960,540)))
