"""texturas sintéticas: 9 fundos com grão grosso (brasa, vinho, noite, areia, oxido, indigo, pedra, papel, vermelho) + grão de filme + fibra"""
import numpy as np
from PIL import Image,ImageFilter,ImageDraw
from scipy.ndimage import gaussian_filter as gf,map_coordinates
S=None; w,h=2304,1296; r=np.random.default_rng(7)
X,Y=np.meshgrid(np.linspace(0,1,w),np.linspace(0,1,h))
def nz(s,seed=0,ax=None):
    q=np.random.default_rng(seed); k=max(1,int(min(s if np.isscalar(s) else min(s),40)//4)); a=gf(q.normal(0,1,(h//k+1,w//k+1)),(np.array(s)/k) if not np.isscalar(s) else s/k)
    a=np.asarray(Image.fromarray(a.astype(np.float32)).resize((w,h),Image.BICUBIC),float); return (a-a.mean())/a.std()
def ramp(v,cs,pos=None):
    c=np.array([[int(x[i:i+2],16) for i in(1,3,5)] for x in cs],float); pos=pos or np.linspace(0,1,len(cs)); return np.stack([np.interp(v,pos,c[:,k]) for k in range(3)],-1)
def risc(n,seed,comp=(20,320)):  # arranhões e poeira
    q=np.random.default_rng(seed); im=Image.new('L',(w,h),0); d=ImageDraw.Draw(im)
    for _ in range(n):
        x,y=q.uniform(0,w),q.uniform(0,h); an=q.normal(.5,.7); l=q.uniform(*comp)*q.random(); p=[(x,y)]
        for _ in range(6): an+=q.normal(0,.16); x+=np.cos(an)*l/6; y+=np.sin(an)*l/6; p.append((x,y))
        d.line(p,fill=int(q.uniform(30,190)),width=1)
    for _ in range(n*3): x,y=q.uniform(0,w),q.uniform(0,h); z=q.exponential(.9); d.ellipse((x-z,y-z,x+z,y+z),fill=int(q.uniform(50,230)))
    return np.asarray(im.filter(ImageFilter.GaussianBlur(.6)),float)/255
def fim(n,a,grao=11,ri=0,seed=1,concreto=0,k=38):
    if concreto: a=a*(1+concreto*(.5*nz(22,seed+9)+.5*nz(5,seed+10)+.35*nz(1.4,seed+11))[...,None])
    if ri: a=a+risc(ri,seed)[...,None]*k*(.35+a/255)
    g=r.normal(0,1,(h,w))*.75+nz(1.0,seed+20)*.55; a=a+g[...,None]*grao*(.45+.75*np.clip(a.mean(-1,keepdims=True)/150,0,1))
    Image.fromarray(np.clip(a,0,255).astype(np.uint8)).save(S+n+'.png',compress_level=1)
sp=lambda x,y,s:np.exp(-(((X-x)*1.6)**2+(Y-y)**2)/s)
def tex():
    r=np.random.default_rng(3)
    for k in range(6):
        g=r.normal(0,1,(540,960)); f=np.asarray(Image.fromarray(((g-g.min())/(g.max()-g.min())*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6)).resize((1920,1080),Image.BICUBIC),float)
        f=(f-f.mean())/f.std(); v=np.clip(128+f*17,0,255).astype(np.uint8); Image.fromarray(v).save(S+f'grao{k}.png')
    # fibra de velino: ruído em várias escalas + riscos finos
    a=np.zeros((1080,1920))
    for s,w in((400,1),(120,.7),(40,.45),(9,.3)):
        n=r.random((1080//s+3,1920//s+3))*255; a+=w*np.asarray(Image.fromarray(n.astype(np.uint8)).resize((1920,1080),Image.BICUBIC),float)
    st=np.asarray(Image.fromarray((r.random((1080,60))*255).astype(np.uint8)).resize((1920,1080),Image.BICUBIC),float); a+=st*.22
    a=(a-a.mean())/a.std(); Image.fromarray(np.clip(128+a*20,0,255).astype(np.uint8)).save(S+'fibra.png')
def tudo(pasta):
    global S; S=pasta; tex()
    b=nz(170,1)*.05
    fim('f_brasa',ramp(np.clip(1.02*sp(.70,.42,.30)+.10*(1-X)*0+b+.05,0,1),['#2A060A','#6E1210','#C8401A','#F0812B']),10,420,1,.05)
    fim('f_vinho',ramp(np.clip(.95*sp(.22,.45,.16)+b*.9,0,1),['#160408','#3E0A10','#7E1716','#D2481C']),9,360,2,.06)
    fim('f_noite',ramp(np.clip(.9*sp(.42,.15,.28)+b*.8,0,1),['#0A0606','#1C0F0B','#4A2A17','#A06A35']),9,520,3,.09)
    s=nz((26,300),5); rot=map_coordinates(s,[np.clip((Y*h+(X-.5)*w*.42),0,h-1),np.clip(X*w-(Y-.5)*h*.3,0,w-1)],order=1)
    fim('f_areia',ramp(np.clip(1.08-Y*1.05+rot*.075+.12*(X<.4)*(.4-X),0,1),['#150C06','#5A2C10','#C27A2E','#EBCF9C','#F2E4C6']),17,0,4)
    ox=nz((420,60),6)*.13+nz(230,8)*.10
    fim('f_oxido',ramp(np.clip(X*.95+ox+.04,0,1),['#160A24','#42122C','#A62F17','#E8832C','#EFD596'],[0,.3,.58,.8,1]),16,620,5,.05)
    an=nz(200,12)*.18
    fim('f_indigo',ramp(np.clip(1.15*sp(.25,.1,.26)+an*.9,0,1),['#0A0912','#17143A','#3B3BC4','#B6A4EE','#F0D2D8']),21,0,6)
    fim('f_pedra',ramp(np.clip(.58+.16*nz(260,14)*.6+.30*(.55-X)*.9+.04*nz(14,15),0,1),['#2A170C','#7C4F2A','#C1935A','#E7C998','#F7E8C8']),9,900,7,.085,-60)
    fim('f_papel',ramp(np.clip(.80+.05*nz(260,16)-.35*((X-.5)**2+(Y-.5)**2),0,1),['#B98A54','#E2C392','#F5E6C8','#FCF4E2']),7,300,8,.02,-40)
    fim('f_vermelho',ramp(np.clip(.55+.10*nz(200,17)+.38*(sp(.5,.5,.3)-.5),0,1),['#7A0F0C','#C7270F','#EE4A1C','#FF7A35']),12,420,9,.06)
