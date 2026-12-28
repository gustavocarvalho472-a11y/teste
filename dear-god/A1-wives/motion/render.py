import sys,subprocess
from cenas import *
def frame(k, sf=None):
    t=k/FPS; i=max(j for j in INI if INI[j]<=t+1e-6); fim=INI.get(i+1,FIM); sf=sf or skia.Surface(W,H); c=sf.getCanvas(); c.clear(col(INK)); CENAS[i](c,t-INI[i],fim-INI[i])
    acabamento(c,t,k); u=t-INI[i]
    if i and u<.09: fill(c,'#FFD9A0',.35*(1-u/.09))         # clarão de corte
    f=cl((FIM-t)/.7); f<1 and fill(c,INK,1-f); return sf
if __name__=='__main__':
    if sys.argv[1]=='q':
        from PIL import Image
        ts=[float(x) for x in sys.argv[3:]]; n=4; G=Image.new('RGB',(n*640,-(-len(ts)//n)*360))
        for m,x in enumerate(ts):
            a=frame(int(x*FPS)).makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]; G.paste(Image.fromarray(a).resize((640,360),Image.LANCZOS),(m%n*640,m//n*360))
        G.save(sys.argv[2]); print(FIM,{k:round(v,1) for k,v in INI.items()})
    else:
        a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgra','-s','1920x1080','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','17','-pix_fmt','yuv420p','-threads','2',o],stdin=subprocess.PIPE); sf=skia.Surface(W,H)
        for k in range(a,b): p.stdin.write(frame(k,sf).makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType).tobytes())
        p.stdin.close(); p.wait()
