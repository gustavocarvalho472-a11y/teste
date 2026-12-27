"""motion.py a b step out.jpg : contact sheet of the encoded chunks (build/seg), every STEP seconds, to check motion and cuts"""
import sys,subprocess,numpy as np
from PIL import Image,ImageDraw
a,b,st,o=float(sys.argv[1]),float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; W,H,c=240,135,10; F=[]
t=a
while t<b:
    k=int(t*25)//400; r=subprocess.run(['ffmpeg','-v','error','-ss',f'{t-k*16:.2f}','-i',f'build/seg/{k:02d}.mp4','-frames:v','1','-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    if len(r)==W*H*3: F.append((t,Image.frombytes('RGB',(W,H),r)))
    t+=st
im=Image.new('RGB',(c*W,((len(F)-1)//c+1)*(H+12))); d=ImageDraw.Draw(im)
for i,(t,p) in enumerate(F): im.paste(p,((i%c)*W,(i//c)*(H+12)+12)); d.text(((i%c)*W+2,(i//c)*(H+12)),f'{t:.1f}',fill='yellow')
im.save(o,quality=84); print(len(F))
