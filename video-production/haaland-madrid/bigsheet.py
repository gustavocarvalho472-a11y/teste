import sys
from PIL import Image,ImageDraw
out=sys.argv[1];ks=sys.argv[2:];W=380;H=480;c=6
im=Image.new('RGB',(c*W,((len(ks)+c-1)//c)*H));d=ImageDraw.Draw(im)
for i,k in enumerate(ks):
    p=Image.open(f'assets/pin/{k}.jpg').convert('RGB');w,h=p.size;p.thumbnail((W-6,H-26));im.paste(p,((i%c)*W+3,(i//c)*H+22));d.text(((i%c)*W+4,(i//c)*H+4),f'{k} {w}x{h}',fill='yellow')
im.save(out,quality=82)
