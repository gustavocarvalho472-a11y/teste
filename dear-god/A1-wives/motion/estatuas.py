import json,io,urllib.request as u,concurrent.futures as c,numpy as np
from PIL import Image,ImageFilter; Image.MAX_IMAGE_PIXELS=None
S='/tmp/claude-0/s/512832457736/scratchpad/'; cat=json.load(open(S+'esc/cat.json')); cm=json.load(open(S+'img/cat.json'))
E={'m_palmira':'MET_322367','m_palmira2':'MET_322379','m_rosto':'MET_253057','m_retrato':'MET_252919','m_velada':'MET_250655','m_ouro':'MET_254639','m_severa':'MET_256778','a_asas':'MET_468265','a_perfil':'MET_477221','a_cabelo':'MET_469927','a_manto':'MET_464371','g_barba':'MET_255420','g_colosso':'MET_251114','s_sereia':'MET_257513','m_chora':'MET_472319','m_pranto':'CMA_113887','m_erodida':'MET_257623'}
def f(k):
    i=E[k]; url=cat[i][3] if i in cat else cm[i][5]
    b=u.urlopen(u.Request(url.replace(' ','%20'),headers={'User-Agent':'Mozilla/5.0'}),timeout=90).read(); im=Image.open(io.BytesIO(b)).convert('RGB'); im.thumbnail((1900,1900)); return k,im
with c.ThreadPoolExecutor(8) as e: I=dict(e.map(f,E))
from rembg import new_session,remove
s=new_session('isnet-general-use',providers=['CPUExecutionProvider'])
st=np.array([[10,5,6],[74,28,16],[196,120,62],[246,214,164],[255,247,230]],float)
W=Image.new('RGB',(2000,1200),'#7A1420'); n=0
for k,im in I.items():
    m=remove(im,session=s,only_mask=True).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1)); a=np.asarray(im.filter(ImageFilter.UnsharpMask(3,70,2)),float); M=np.asarray(m,float)/255
    y=(a@[.299,.587,.114])/255; v=y[M>.8]; lo,hi=np.percentile(v,[1.5,99.2]); y=np.clip((y-lo)/(hi-lo),0,1)
    h,w=y.shape; xx=np.linspace(0,1,w)[None]; yy=np.linspace(0,1,h)[:,None]
    y=np.clip(y**1.35*(.52+.68*np.clip(1.15*(1-xx)+.25*(1-yy),0,1)),0,1)  # luz vinda da esquerda
    g=np.stack([np.interp(y,[0,.25,.58,.85,1],st[:,q]) for q in range(3)],-1); o=Image.fromarray(np.dstack([g,M*255]).astype(np.uint8)); o=o.crop(m.point(lambda v:255*(v>40)).getbbox()); o.save(S+f'cache/{k}.png',compress_level=1)
    t=o.copy(); t.thumbnail((215,390)); W.paste(t,(n%9*221,n//9*400),t); n+=1; print(k,o.size,flush=True)
W.save(S+'sheet_est.png')
