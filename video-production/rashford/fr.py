"""fr.py out.jpg W name:t1,t2,… [name:a:b:step] : frames straight from assets/real, tiled"""
import sys,subprocess
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
o,W=sys.argv[1],int(sys.argv[2]); H=W*9//16; J=[]
for a in sys.argv[3:]:
    p=a.split(':')
    if len(p)==2: J+=[(p[0],float(t)) for t in p[1].split(',')]
    else:
        t=float(p[1])
        while t<=float(p[2]): J.append((p[0],round(t,2))); t+=float(p[3])
def g(j):
    r=subprocess.run(['ffmpeg','-v','error','-threads','1','-ss',str(j[1]),'-i',f'assets/real/{j[0]}.mp4','-frames:v','1','-vf',f'scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return Image.frombytes('RGB',(W,H),r) if len(r)==W*H*3 else Image.new('RGB',(W,H))
with ThreadPoolExecutor(4) as e: R=list(e.map(g,J))
c=max(1,2400//W); im=Image.new('RGB',(c*W,((len(J)-1)//c+1)*(H+13))); d=ImageDraw.Draw(im)
for i,(j,p) in enumerate(zip(J,R)): im.paste(p,((i%c)*W,(i//c)*(H+13)+13)); d.text(((i%c)*W+3,(i//c)*(H+13)),f'{j[0]} {j[1]}',fill='yellow')
im.save(o,quality=84); print(o,im.size)
