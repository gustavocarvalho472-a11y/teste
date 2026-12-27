"""sheet2.py out.jpg file.mp4 a b step [cols] : one decode pass, labelled frames"""
import sys,subprocess,numpy as np
from PIL import Image,ImageDraw
o,f,a,b,st=sys.argv[1],sys.argv[2],*map(float,sys.argv[3:6]); c=int(sys.argv[6]) if len(sys.argv)>6 else 8
W,H=240,136
r=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f,'-an','-vf',f'fps=1/{st}:start_time=0:round=down,scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
x=np.frombuffer(r,np.uint8).reshape(-1,H,W,3); n=len(x)
im=Image.new('RGB',(c*W,(n+c-1)//c*(H+13))); d=ImageDraw.Draw(im)
for i,p in enumerate(x):
    X,Y=i%c*W,i//c*(H+13); im.paste(Image.fromarray(p),(X,Y+13)); d.text((X+2,Y+1),f'{a+i*st:.1f}',fill='yellow')
im.save(o,quality=80); print(o,n)
