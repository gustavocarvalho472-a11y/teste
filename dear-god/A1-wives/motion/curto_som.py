"""trilha circular do Short: tudo que passa do fim (caudas, eco) volta para o começo"""
import sys,os; sys.path.insert(0,'/root/video-ilustracao')
import json; lg=os.environ.get('VIDEO_LANG','en'); R_='/tmp/claude-0/s/512832457736/scratchpad/'; D=json.load(open(R_+f'voz/curto/{lg}_ok.json')); T=D['T']; w=D['w']
src=open('som.py').read(); src=src[:src.index('for i in (1,3,5')].replace('T=Z.FIM; Y.setup(T)','Y.setup(TT)').replace('import cenas as Z','class Z: TI={}; LANG=lg'); TT=T+6; exec(src)
def hit(t,k=.5): ad(soco(),t-.02 if t>.02 else t,k)
def forja_c(): x=np.zeros(int(1.1*SR)); [x.__setitem__(slice(k,k+2200),x[k:k+2200]+np.sin(2*np.pi*rg.uniform(2400,5200)*np.arange(2200)/SR)*np.exp(-np.arange(2200)/SR*70)) for k in rg.integers(0,int(1.*SR),26)]; return x
FR=[0]+[i+1 for i,x in enumerate(w) if x[2][-1] in '.?!:' and i+1<len(w)]; F=[w[k][0] for k in FR]
def q(en_,pt_,n=0): a=(en_ if lg=='en' else pt_).lower(); return [x[0] for x in w if x[2].lower().strip('.,?:').startswith(a)][n]
def selo_(t): ad(boom(.6,150,60),t+.02,.34); ad(hp(lp(N_(.12),5000),500)*np.exp(-tt(.12)*45),t+.02,.2)
hit(0.03,.72); ad(boom(3,80,30),0.03,.5); hit(q('women','mulheres'),.45); hit(q('fallen','anjos'),.6); ad(sobe(1.5),T-1.5,.22); ad(cymbal_swell(1.8),T-1.75,.09)
for i,k in enumerate((1,2,3,4,6,7,8,9,11,12,14,16)): ad(corte() if i%2 else papel(),F[k]-.32,.10,rg.uniform(-.4,.4))
c=q('chained','acorrentados'); hit(c,.55); ad(forja_c(),c-.05,.16); ad(forja_c(),c+.2,.12,.4); hit(q('killed','mataram'),.72); ad(boom(2),F[3],.4); hit(q('wives','esposas'),.45)
o_=q('one','uma'); ad(risco(.4),o_,.14); selo_(o_); s_=q('sirens','sereias'); ad(sobe(1.2),s_-1.25,.2); hit(s_,.85); ad(boom(3.2,64,28),s_,.5)
x_=F[7]-.72; ad(risco(.25),x_,.17); ad(risco(.25),x_+.13,.17); hit(x_+.13,.35)
for a in (q('woman','mulher'),q('bird','pássaro')): ad(bell(79,1.4),a,.08); ad(boom(.8),a,.28)
hit(q('monster','monstro'),.72); ad(bell(74,2.5),q('ethiopia','etiópia'),.09); hit(q('ethiopia','etiópia'),.3); hit(q('different','outra'),.4); hit(q('word','palavra'),.5)
pz=F[10]; ad(sobe(.9),pz-.95,.10); ad(bell(86,4),pz,.09); ad(bell(81,4),pz+.12,.08)
for n in range(17): ad(tique(1100+40*n),F[11]+n*.045,.06)
hit(q('few','poucas'),.42); hit(q('monsters','monstros'),.6); ad(whoosh(.6,True),F[13]-.35,.13); ad(bell(81,2.5),q('rest','descansem'),.09); ad(boom(1.2),q('rest','descansem'),.3)
for n in (0,1): selo_(q(('sirens','peaceful')[n],('sereias','pacíficas')[n],1))
ad(papel(),F[16]-.05,.16); hit(q('genesis','gênesis'),.42); hit(w[-1][0],.5)
fx=[Y.L.copy(),Y.R.copy()]; Y.setup(TT)
Bb,G_,A2,C_,F_,E_=10,7,9,0,5,4; D0=2
def pad(a,b,pc,ql,k=.17,br=.4): x=pad_chord(pc,ql,b-a+.5,br); x=x*env_ar(len(x),.12,.7); add(nm(x),a,k)
def ost(a,b,pc,ql,k=1.,vel=.85):
    st=T/round(T/.24); j=int(np.ceil(a/st-1e-6)); 
    while j*st<b-.05: s=[0,12,7,12,15 if ql=='m' else 16,12,7,12][j%8]; add(nm(bowed(36+pc+12+s-(12 if pc>7 else 0),st+.05,vel,.55,0)),j*st,.075*k*(1.3 if j%4==0 else .8),(-.3,.3)[j%2]); j+=1
def seg(a,b,seq,k=.17,br=.4,o=1.):
    n=len(seq)
    for i,(pc,ql) in enumerate(seq): x0,x1=a+(b-a)*i/n,a+(b-a)*(i+1)/n; pad(x0,x1,pc,ql,k,br); o and ost(x0,x1,pc,ql,o)
seg(0,F[3]-.1,[(D0,'m'),(Bb,'M')],.18,.5,1.15); add(nm(choir([50,57,62,65],2.6)),.03,.14)
for k in np.arange(F[3],F[5]-.6,.95): add(nm(heartbeat(1.)),k,.24)
pad(F[4]-.1,F[5]-.1,G_,'m',.12,.25); add(nm(bowed(38,s_-F[5]+.2,.6,.2)),F[5]-.1,.08)
add(nm(strings([50,57,62,65,74],2.6,.8)),s_,.25); add(nm(choir([62,65,69,74],2.6)),s_,.2)
seg(F[7]-.1,F[9]-.15,[(G_,'m'),(D0,'m'),(A2,'M')],.16,.4,1.05); seg(F[9]-.1,pz-.4,[(Bb,'M'),(F_,'M'),(C_,'M'),(A2,'M')],.14,.35,.7)
add(nm(pad_chord(D0,'M',3.2,.7)),pz,.27); add(nm(choir([62,66,69,74,78],3.)),pz,.24); [add(nm(piano(m,3,.55)),pz+.1+.22*i,.09,.2*(-1)**i) for i,m in enumerate((74,78,81,86,85,81))]
seg(F[11]+.4,F[12]-.1,[(11,'m')],.11,.25,.5); seg(F[12]-.1,F[13]-.1,[(E_,'m')],.17,.5,1.1); pad(F[13]-.1,F[14],G_,'M',.17,.4)
seg(F[14]-.1,F[16]-.1,[(11,'m'),(G_,'M')],.14,.35,.8); seg(F[16]-.1,T,[(E_,'m'),(A2,'M')],.17,.45,1.15); [add(nm(timpani(mtof(33),.9,.9)),T-1.92+.48*i,.10+.04*i) for i in range(4)]
mu=[Y.L.copy(),Y.R.copy()]; n=int(round(T*SR)); m_=int(TT*SR)
v,_=sf.read(R_+f'voz/curto/{lg}_ok.wav'); v=v[:n]; vz=np.zeros(m_); p=subprocess.run(['ffmpeg','-v','error','-f','f64le','-ar','44100','-ac','1','-i','-','-af','highpass=f=70,equalizer=f=190:t=q:w=1:g=1.5,equalizer=f=3400:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.6:attack=8:release=140:makeup=1','-f','f64le','-'],input=v.astype(np.float64).tobytes(),capture_output=True).stdout; a=np.frombuffer(p,np.float64); a=a/np.sqrt(np.mean(a[np.abs(a)>.01]**2))*.145; vz[:len(a)]=a[:m_]
ev=np.sqrt(lp(np.tile(vz[:n],1)**2,5).clip(0)); sp=lp(np.clip(ev/.05,0,1),3).clip(0,1)
cir=lambda x:(lambda y:(y.__iadd__(np.pad(x[n:2*n],(0,max(0,n-len(x[n:2*n])))))))(x[:n].copy())
ir=N_(1.1)*np.exp(-tt(1.1)*7); ir=hp(lp(ir,5000),250); ir/=np.sqrt((ir**2).sum()); out=[]
for ch in (0,1):
    I=nm(lp(N_(3.),5200))*np.exp(-tt(3.)*2.1); I/=np.sqrt((I**2).sum()); M,F1=mu[ch][:m_],fx[ch][:m_]
    out.append(cir(vz+fftconvolve(vz,ir)[:m_]*.05)+cir(M*.8+fftconvolve(M,I)[:m_]*.45)*(1-.62*sp)*1.0+cir(F1*.95+fftconvolve(F1,I)[:m_]*.25)*(1-.34*sp))
o=np.tanh(np.stack(out,1)*1.1)/1.1; sf.write(R_+f'cache/curto_{lg}.wav',o,SR); r=lambda x:20*np.log10(np.sqrt(np.mean(x**2))+1e-9); b_=o[:,0]-vz[:n]; print(lg,T,'voz',round(r(vz[:n][sp>.6]),1),'cama',round(r(b_[sp>.6]),1),'pico',round(np.abs(o).max(),2),'emenda',np.round(o[-3:,0],3),np.round(o[:3,0],3))
