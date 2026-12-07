import sys,glob,os
from PIL import Image,ImageDraw
files=sorted(sum([glob.glob(g) for g in sys.argv[2:]],[])); out=sys.argv[1]
W,H,C=300,200,8; rows=(len(files)+C-1)//C
im=Image.new("RGB",(C*W,rows*(H+18)),"black"); d=ImageDraw.Draw(im)
for i,f in enumerate(files):
    try: p=Image.open(f).convert("RGB")
    except: continue
    w,h=p.size; p.thumbnail((W,H)); x=(i%C)*W; y=(i//C)*(H+18)
    im.paste(p,(x+(W-p.size[0])//2,y)); d.text((x+3,y+H+2),f"{os.path.basename(f)[:-4]} {w}x{h}",fill="yellow")
im.save(out,quality=80); print(out,len(files))
