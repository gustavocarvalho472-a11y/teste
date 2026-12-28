import sys; sys.path.insert(0,'/root/video-ilustracao')
import os,subprocess,numpy as np,synth as Y,soundfile as sf
from synth import *
from scipy.signal import butter,sosfilt,fftconvolve
import cenas as Z
SR=44100; T=Z.FIM; Y.setup(T); lg=Z.LANG; g=Z.TI
def A(i,en,pt,n=0): return g[i]+Z.w(i,en,pt,n)
rg=np.random.default_rng(5); N_=lambda d:rg.normal(0,1,int(d*SR)); tt=lambda d:np.arange(int(d*SR))/SR
def nm(x,k=1.): return x/(np.abs(x).max()+1e-9)*k
def ad(x,t,k,pan=0.): add(nm(x),t,k,pan)
# ── efeitos próprios
def boom(d=2.6,f0=88,f1=34): t=tt(d); f=f1+(f0-f1)*np.exp(-t*9); return np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*2.1)+lp(N_(d),220)*np.exp(-t*16)*1.1
def soco(): return nm(boom(1.5,120,42))+.55*nm(hp(lp(N_(1.5),5200),300)*np.exp(-tt(1.5)*34))
def papel(): t=tt(.55); return hp(lp(N_(.55),7600),900)*(np.exp(-((t-.09)/.05)**2)+.7*np.exp(-((t-.25)/.09)**2))*(1+.8*np.sin(t*190)*rg.random(len(t)))
def risco(d=.6): t=tt(d); return hp(lp(N_(d),4300),1300)*np.sin(np.pi*t/d)**.7*(1+.5*np.sin(2*np.pi*23*t))
def pedra(d=1.5): t=tt(d); return lp(hp(N_(d),110),900)*np.sin(np.pi*t/d)*(1+.9*lp(N_(d),26)*30)
def tique(f=2600): t=tt(.05); return np.sin(2*np.pi*f*t)*np.exp(-t*130)
def sobe(d=1.6): t=tt(d); x=N_(d); return (lp(x,900)+hp(x,1800)*.4*(t/d)**2)*(t/d)**2.6
def corte(): return whoosh(.55,True)
for i in (1,3,5,8,10,12): ad(corte(),Z.INI[i]-.32,.10,rg.uniform(-.5,.5))
def hit(t,k=.5): ad(soco(),t-.02,k)
hit(A(0,'angels','anjos'),.62); ad(sobe(1.3),A(0,'angels','anjos')-1.32,.16); t0=A(0,'who','que'); ad(np.sin(2*np.pi*np.cumsum(260*np.exp(-tt(1.5)*2.2)+30)/SR)*np.exp(-tt(1.5)*1.1),t0+.15,.24); ad(boom(),t0+1.15,.45)
hit(A(1,'women','mulheres'),.55); ad(strings([50,57,62,65],3.2,.4),A(1,'women','mulheres'),.20)
for k in range(24): ad(tique(1700+30*k),g[2]+k*.052,.035+.0012*k,(k%5-2)*.2)
hit(g[2]+1.28,.42); hit(A(2,'chosen','escolhida'),.55); hit(A(2,'taken','tomada'),.66)
for (a,b),m in zip((('angels','anjos'),('children','filhos')),(62,65)): ad(bell(m+12,3),A(3,a,b),.13); ad(boom(1.4),A(3,a,b),.28)
ad(risco(1.),A(4,'line','linha'),.07); ad(sobe(1.7),A(4,'wives','esposas')-1.7,.13); hit(A(4,'wives','esposas'),.58)
for k in (0,1): ad(papel(),A(5,'manuscripts','manuscritos')-.2+k*.3,.20,.3+.2*k); ad(risco(),A(5,'agree','concordam')-.35+k*.25,.09,.3)
hit(A(5,"don't",'não'),.45); hit(A(5,'terrible','terrível'),.68); ad(bowed(38,2.6,.9,.7),A(5,'terrible','terrível'),.2); ad(choir([62,66,69,74],3.4),A(5,'opposite','contrário')-.35,.16); ad(boom(2),A(5,'opposite','contrário'),.32)
ad(pedra(1.6),Z.INI[6],.13); ad(boom(4,70,28),Z.INI[6]+.02,.62); ad(sobe(2.),Z.INI[6]-2.,.16); ad(boom(3.5),A(6,'fallen','anjos'),.36)
hit(Z.INI[7],.5); ad(papel(),A(7,'genesis','genesis'),.09)
ad(papel(),Z.INI[8],.16)
for c_ in (('took','tomaram'),('chose','escolheram')): ad(risco(.3),A(8,*c_),.07)
for n,(a,b) in enumerate((('saw','viram'),('took','tomaram'),('chose','escolheram'))): hit(A(9,a,b),(.42,.56,.78)[n])
for n in range(3): ad(tique(300),g[10]+.3+n*.28,.10)
ad(whoosh(.6,False),A(10,'the','as',1 if lg=='en' else 0)-.3,.12)
hit(A(11,'men','homens'),.45); an=g[11]+(Z.VOZ[11]['words'][-1][0] if lg=='en' else Z.w(11,'x','disseram',1)+1.15); ad(sobe(1.4),an-1.5,.17); hit(an,.72); ad(choir([50,57,62,66,69],3.2),an,.24); ad(cymbal_swell(2),an-1.9,.07)
ad(papel(),Z.INI[12]+.1,.16); hit(A(12,'enoch','enoch'),.66)
for a in ((0,)): pass
for t_ in (g[13]+(Z.w(13,'the','a')),A(13,'but','mas'),A(13,'and','e')): ad(papel(),t_-.05,.17,.4); ad(bell(74,2.5),t_,.07)
for n in (0,1): ad(whoosh(.5,n==0),A(14,'when','quando',n)-.25,.11); hit(A(14,'when','quando',n)+.3,.34)
fx=(Y.L.copy(),Y.R.copy()); Y.setup(T)
# ── música: abertura tensa em ré menor → título → capítulo com pulso
def cama(t0,t1,seq,p,br=.35,k=1.):
    n=max(1,round((t1-t0)/p)); p=(t1-t0)/n
    for j in range(n): pc,q=seq[j%len(seq)]; x=pad_chord(pc,q,p+1.6,br); x*=env_ar(len(x),1.2,1.6); add(nm(x),t0+j*p,.17*k); 
    return n,p
ti=Z.INI[6]; c1=Z.INI[7]; v=Z.INI[8]; e=Z.INI[9]; q=Z.INI[11]; en=Z.INI[12]
cama(0,ti,[(D,'m'),(D,'m'),(Bb,'M'),(G,'m')],6.5,.22,.8)
x=.3
while x<ti-1.2: add(nm(heartbeat(1.)),x,.15); x+=1.25
for j,(m,t_) in enumerate(zip([74,72,69,65,74,77,76,69,70,69,65,62],np.linspace(1.0,ti-3,12))): add(nm(piano(m,4,.6)),t_,.085,.2*(-1)**j)
add(nm(pad_chord(D,'m',5.6,.6)),ti,.30); add(nm(choir([50,57,62,65,69],5.2)),ti,.17); add(nm(piano(38,5,.9)),ti,.18)
n,p=cama(c1,v,[(D,'m'),(Bb,'M')],4,.4); cama(v,e,[(F,'M'),(C,'M')],4,.25,.75)
for a,b,seq,k in ((c1,v,[(D,'m'),(Bb,'M')],1.),(e+4,q+4,[(D,'m')],1.),(en,Z.INI[14],[(D,'m'),(Bb,'M'),(F,'M'),(C,'M')],1.)):
    j=0; t_=a; 
    while t_<b-.3:
        pc,ql=seq[int((t_-a)//4)%len(seq)]; bs=36+pc; st=[0,12,7,12,15 if ql=='m' else 16,12,7,12][j%8]; add(nm(bowed(bs+12+st,.30,.8,.55,0)),t_,.075*k*(1.25 if j%8==0 else .8),(-.3,.3)[j%2]); t_+=.25; j+=1
cama(e+4.2,q+.5,[(D,'m'),(G,'m')],4,.3,.7); cama(q,an,[(G,'m'),(D,'m'),(A_:=9,'M')],4.6,.3,.9); cama(en,T-3.,[(D,'m'),(Bb,'M'),(F,'M'),(C,'M')],4,.42); add(nm(pad_chord(D,'M',4.5,.5)),T-4.2,.24)
mu=(Y.L.copy(),Y.R.copy())
# ── voz
n=int(T*SR); vz=np.zeros(n+SR)
for i in Z.VOZ:
    f=f"{Z.S}voz/{lg}/{i:03d}."+('mp3' if lg=='en' else 'wav'); a=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','44100','-af','highpass=f=70,equalizer=f=190:t=q:w=1:g=1.5,equalizer=f=3400:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.6:attack=8:release=140:makeup=1','-f','f32le','-']),np.float32).astype(float)
    a=a/(np.sqrt(np.mean(a[np.abs(a)>.01]**2))+1e-9)*.135; k=int(g[i]*SR); vz[k:k+len(a)]+=a[:len(vz)-k]
vz=vz[:n]; ev=np.sqrt(lp(vz**2,5).clip(0)); sp=np.clip(ev/.05,0,1); sp=lp(sp,3).clip(0,1); duck=1-.55*sp
ir=N_(1.1)*np.exp(-tt(1.1)*7); ir=hp(lp(ir,5000),250); ir/=np.sqrt((ir**2).sum()); IR=[nm(lp(N_(3.),5200))*np.exp(-tt(3.)*2.1) for _ in (0,1)]; out=[]
for c in (0,1):
    m=mu[c][:n]; w_=fftconvolve(m,IR[c]/np.sqrt((IR[c]**2).sum()))[:n]; f=fx[c][:n]; fw=fftconvolve(f,IR[c]/np.sqrt((IR[c]**2).sum()))[:n]
    out.append(vz+fftconvolve(vz,ir)[:n]*.06+(m*.8+w_*.5)*duck*1.05+(f*.95+fw*.28)*(1-.25*sp))
o=np.stack(out,1); fo=int(1.2*SR); o[-fo:]*=np.linspace(1,0,fo)[:,None]; o=np.tanh(o*1.1)/1.1; sf.write(f'{Z.S}cache/mix_{lg}.wav',o,SR); sf.write(f'{Z.S}cache/voz_{lg}.wav',vz,SR)
r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); s_=sp>.6; print(lg,'voz',round(r(vz[s_]),1),'cama sob a voz',round(r((o[:,0]-vz)[s_]),1),'pico',round(np.abs(o).max(),2),'dur',T)
