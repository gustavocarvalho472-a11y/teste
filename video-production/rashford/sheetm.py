"""sheetm.py out.jpg step name:a:b [name:a:b ...] : several ranges on one labelled sheet (exact frames, from the proxies)"""
import sys,subprocess,numpy as np
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
o,st=sys.argv[1],float(sys.argv[2]); W,H,c=176,100,15
def g(j):
    n,a,b=j.split(':'); a,b=float(a),float(b); k=round(st*25)
    r=subprocess.run(['ffmpeg','-v','error','-ss',str(a),'-t',str(b-a),'-i',f'build/px/{n}.mp4','-an','-vf',f"select='not(mod(n\\,{k}))',scale={W}:{H}:force_original_aspect_ratio=decrease,pad={W}:{H}:(ow-iw)/2:(oh-ih)/2",'-fps_mode','passthrough','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    x=np.frombuffer(r,np.uint8).reshape(-1,H,W,3); return n,[(a+i*k/25,p) for i,p in enumerate(x)]
with ThreadPoolExecutor(4) as e: R=list(e.map(g,sys.argv[3:]))
rows=[]
for n,f in R:
    for i in range(0,len(f),c): rows.append((n if i==0 else '',f[i:i+c]))
im=Image.new('RGB',(c*W,len(rows)*(H+12))); d=ImageDraw.Draw(im)
for y,(n,f) in enumerate(rows):
    for x,(t,p) in enumerate(f): im.paste(Image.fromarray(p),(x*W,y*(H+12)+12)); d.text((x*W+2,y*(H+12)),(n+' ' if x==0 else '')+f'{t:.1f}',fill='yellow')
im.save(o,quality=82); print(o,len(rows))
