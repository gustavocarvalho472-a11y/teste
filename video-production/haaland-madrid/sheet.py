import sys,glob,os
from PIL import Image,ImageDraw
key=sys.argv[1]; fs=sorted(glob.glob(f"assets/pin/{key}_*.jpg"))
W=260;H=200;cols=8;rows=(len(fs)+cols-1)//cols
im=Image.new("RGB",(cols*W,rows*H),"black");d=ImageDraw.Draw(im)
for i,f in enumerate(fs):
    try: p=Image.open(f).convert("RGB")
    except: continue
    w,h=p.size;p.thumbnail((W-6,H-26))
    x=(i%cols)*W;y=(i//cols)*H;im.paste(p,(x+3,y+22))
    d.text((x+4,y+4),f"{os.path.basename(f)[:-4]} {w}x{h}",fill="yellow")
im.save(sys.argv[2],quality=80)
