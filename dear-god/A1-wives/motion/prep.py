# tratamento de cor (gradient map) das obras e dos vídeos: fica pronto em cache
import numpy as np,os,subprocess,sys,concurrent.futures as cf
from PIL import Image,ImageFilter
S='/tmp/claude-0/s/512832457736/scratchpad/'; H=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],float)
RAMP={ # sombras -> meios -> luzes
 'noite':['#070819','#1B2A8C','#FF7A3C','#FFE3B0'],
 'sangue':['#14040A','#7A1420','#F0471F','#FFD9A0'],
 'lapis':['#060818','#17257F','#4F74E8','#F3EBDA'],
 'ouro':['#120A08','#6B2A12','#E79A2B','#FFF0C8'],
 'velino':['#2A130C','#A8481F','#EBC98F','#FBF1DC'],
}
def gmap(a,r,g=1.0):
    y=(a@[.299,.587,.114])/255; lo,hi=np.percentile(y,[1,99]); y=np.clip((y-lo)/(hi-lo+1e-6),0,1)**g
    s=np.linspace(0,1,len(RAMP[r])); c=np.stack([H(x) for x in RAMP[r]]); return np.stack([np.interp(y,s,c[:,k]) for k in range(3)],-1).astype(np.uint8)
IM=[ # nome, arquivo, corte (x0,y0,x1,y1 em fração), rampa, gama
 ('queda','MET_340194',(.03,.03,.97,.97),'noite',1.25),('durer','CMA_104620',(.04,.03,.96,.97),'sangue',1.5),
 ('titulo','CMA_131789',(.05,.05,.95,.95),'sangue',1.35),('gigante','MET_334002',(.08,.06,.92,.88),'ouro',1.1),
 ('folha1','CMA_160940',(.06,.05,.94,.95),None,1),('folha2','MET_477148',(.06,.05,.94,.95),None,1),('evangelho','MET_317618',(.02,.02,.8,.98),None,1),
 ('noe','CMA_146416',(.01,.01,.99,.99),None,1),('martin','MET_355546',(.03,.03,.97,.97),'noite',1.2),
 ('alado','MET_375910',(.12,.26,.88,.74),'noite',1.3),('enoque','MET_426771',(.04,.05,.96,.93),'sangue',1.35),
 ('quatro','MET_388123',(.04,.03,.96,.97),'velino',1.3),('chora','MET_335048',(.03,.03,.97,.97),'lapis',1.2),('paraiso','MET_334091',(.13,.17,.87,.83),'lapis',1.0),
]
def im(a):
    n,f,b,r,g=a; i=Image.open(S+f'hi/{f}.jpg').convert('RGB'); w,h=i.size; i=i.crop((int(b[0]*w),int(b[1]*h),int(b[2]*w),int(b[3]*h))); i.thumbnail((2500,2500))
    if r: i=Image.fromarray(gmap(np.asarray(i,float),r,g))
    i.save(S+f'cache/{n}.png',compress_level=1)
VD=[('v_nuvem','nuvem1',6,5,'noite',1.1,1),('v_nuvem2','nuvem2',0,6,'noite',1.3,1),('v_mulher','mulher2',2,5,'sangue',.95,1),('v_mulher1','mulher1',1,6,'noite',1.1,1),('v_fogo','fogo1',1,5,None,1,1),('v_mar','mar1',3,6,'lapis',.9,1)]
def vd(a):
    n,f,ss,d,r,g,_=a; D=S+f'cache/{n}/'; os.makedirs(D,exist_ok=True)
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',str(ss),'-t',str(d),'-i',S+f'vid/{f}.mp4','-vf','fps=24,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); k=0; L=None
    while True:
        b=p.stdout.read(1920*1080*3)
        if len(b)<1920*1080*3: break
        A=np.frombuffer(b,np.uint8).reshape(1080,1920,3)
        if r:
            y=(A@np.array([.299,.587,.114],np.float32))/255
            if L is None: L=np.percentile(y,[1,99.5])
            y=np.clip((y-L[0])/(L[1]-L[0]),0,1)**g; s=np.linspace(0,1,4); C=np.stack([H(x) for x in RAMP[r]])
            lut=np.stack([np.interp(np.linspace(0,1,256),s,C[:,q]) for q in range(3)],-1).astype(np.uint8); A=lut[(y*255).astype(np.uint8)]
        Image.fromarray(A).save(D+f'{k:04d}.jpg',quality=92); k+=1
    return n,k
def tex():
    r=np.random.default_rng(3)
    for k in range(6):
        g=r.normal(0,1,(540,960)); f=np.asarray(Image.fromarray(((g-g.min())/(g.max()-g.min())*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.6)).resize((1920,1080),Image.BICUBIC),float)
        f=(f-f.mean())/f.std(); v=np.clip(128+f*17,0,255).astype(np.uint8); Image.fromarray(v).save(S+f'cache/grao{k}.png')
    # fibra de velino: ruído em várias escalas + riscos finos
    a=np.zeros((1080,1920))
    for s,w in((400,1),(120,.7),(40,.45),(9,.3)):
        n=r.random((1080//s+3,1920//s+3))*255; a+=w*np.asarray(Image.fromarray(n.astype(np.uint8)).resize((1920,1080),Image.BICUBIC),float)
    st=np.asarray(Image.fromarray((r.random((1080,60))*255).astype(np.uint8)).resize((1920,1080),Image.BICUBIC),float); a+=st*.22
    a=(a-a.mean())/a.std(); Image.fromarray(np.clip(128+a*20,0,255).astype(np.uint8)).save(S+'cache/fibra.png')
if __name__=='__main__':
    tex()
    with cf.ProcessPoolExecutor(4) as e: list(e.map(im,IM)); print(list(e.map(vd,VD)))
