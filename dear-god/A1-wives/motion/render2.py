import sys,subprocess
from base2 import *
import base2
CENAS={}
from cenasA import CA
for k,f in enumerate(CA): CENAS[15+k]=f
try:
    from cenasB import CB
    for k,f in enumerate(CB): CENAS[40+k]=f
except ModuleNotFoundError: pass
_ks=sorted(INI)
def frame(k,sf=None):
    t=k/FPS; i=max(j for j in _ks if INI[j]<=t+1e-6); fim=INI.get(i+1,FIM); sf=sf or skia.Surface(W,H); c=sf.getCanvas(); c.clear(col(INK)); (CENAS[i] if i>=15 else C1.CENAS[i])(c,t-INI[i],fim-INI[i])
    acabamento(c,t,k); u=t-INI[i]
    if i and u<.09: fill(c,'#FFD9A0',(.35 if i<15 else .22)*(1-u/.09))
    f=cl((FIM-t)/.7); f<1 and fill(c,INK,1-f); return sf
if __name__=='__main__':
    if sys.argv[1]=='q': # q saida cena[:frac]...  -> 3 quadros por cena
        from PIL import Image
        ts_=[]
        for a in sys.argv[3:]:
            i,_,fr=a.partition(':'); i=int(i); d=INI.get(i+1,FIM)-INI[i]; ts_+= [INI[i]+float(x)*(1 if 's' in a else d) for x in fr.strip('s').split(',')] if fr else [INI[i]+(n[1] if n is not None else 0)+0 for n in []]
        n=5; G=Image.new('RGB',(n*512,-(-len(ts_)//n)*288))
        for m,x in enumerate(ts_):
            a=frame(int(x*FPS)).makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]; G.paste(Image.fromarray(a).resize((512,288),Image.LANCZOS),(m%n*512,m//n*288))
        G.save(sys.argv[2])
    elif sys.argv[1]=='s': # folha por segmentos: s saida cena...
        from PIL import Image
        ts_=[INI[i]+min(te(i,n)+.02,INI.get(i+1,FIM)-INI[i]-.05) for i in map(int,sys.argv[3:]) for n in range(len(SEG[i]))]
        n=5; G=Image.new('RGB',(n*512,-(-len(ts_)//n)*288))
        for m,x in enumerate(ts_):
            a=frame(int(x*FPS)).makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]; G.paste(Image.fromarray(a).resize((512,288),Image.LANCZOS),(m%n*512,m//n*288))
        G.save(sys.argv[2]); print(len(ts_))
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','fast','-crf','18','-pix_fmt','yuv420p','-threads','2',o],stdin=subprocess.PIPE); sf=skia.Surface(W,H)
        for k in range(a,b): p.stdin.write(frame(k,sf).makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
        p.stdin.close(); p.wait()
