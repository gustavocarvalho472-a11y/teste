import json,os
from PIL import Image,ImageDraw
O='/tmp/claude-0/s/512832457736/scratchpad/img/'; c=json.load(open(O+'cat.json'))
K=[k for k in c if os.path.exists(O+k+'.jpg')]
for s in range(0,len(K),80):
    W=Image.new('RGB',(2000,1760),'#222'); d=ImageDraw.Draw(W)
    for n,k in enumerate(K[s:s+80]):
        try: im=Image.open(O+k+'.jpg').convert('RGB'); im.thumbnail((196,186))
        except Exception: continue
        x,y=n%10*200,n//10*220; W.paste(im,(x,y)); d.text((x,y+188),k,fill='#fd0'); d.text((x,y+202),c[k][2][:32],fill='white')
    W.save(O+f'../sheet{s//80}.png')
print(len(K))
