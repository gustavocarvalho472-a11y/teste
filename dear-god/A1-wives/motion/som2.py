"""trilha e mixagem do vídeo inteiro: reaproveita a abertura (som.py) e compõe os capítulos II-VII"""
src=open('som.py').read(); a_,b_=src.split('fx=(Y.L.copy(),Y.R.copy()); Y.setup(T)\n'); b_,FINAL=b_.split('mu=(Y.L.copy(),Y.R.copy())\n')
import base2 as BB
a_=a_.replace('T=Z.FIM; Y.setup(T)','T=BB.FIM; T0=Z.FIM; Y.setup(T)'); b_=b_.replace("cama(en,T-3.,","cama(en,BB.INI[15]-.6,").replace("; add(nm(pad_chord(D,'M',4.5,.5)),T-4.2,.24)","")
exec(a_)
K=lambda i,k=0: BB.INI[i]+BB.tk(i,k)
S=lambda i,n: BB.INI[i]+BB.ts(i,n)
W=lambda i,en_,pt_,n=0: BB.INI[i]+BB.kw(i,en_,pt_,n)
I=BB.INI
def forja(): t=tt(1.6); return sum(np.sin(2*np.pi*f*t)*np.exp(-t*d_)*a for f,d_,a in ((1180,5,1),(1893,7,.6),(2741,9,.5),(4120,14,.3)))+.8*hp(N_(1.6),2500)*np.exp(-t*60)
def corrente(): x=np.zeros(int(1.1*SR)); [x.__setitem__(slice(k,k+2200),x[k:k+2200]+np.sin(2*np.pi*rg.uniform(2400,5200)*np.arange(2200)/SR)*np.exp(-np.arange(2200)/SR*70)*rg.uniform(.4,1)) for k in rg.integers(0,int(1.*SR),22)]; return x
def ruido(d,lo,hi,onda=.12): t=tt(d); return hp(lp(N_(d),hi),lo)*(.6+.4*np.sin(2*np.pi*onda*t+1))*np.clip(np.minimum(t/.8,(d-t)/1.2),0,1)
def selo_(t): ad(boom(.6,150,60),t+.02,.34); ad(hp(lp(N_(.12),5000),500)*np.exp(-tt(.12)*45),t+.02,.20)
def riscado(t,d=.35,k=.11): ad(risco(d),t,k)
def capit(i): ad(sobe(1.4),I[i]-1.4,.13); ad(boom(3.2,74,30),I[i]+.03,.50); ad(pedra(1.1),I[i]+.05,.07); ad(papel(),I[i]+.25,.10)
# cortes entre cenas
mudos={18,28,40,47,50,51,58,60,61,62,66,67,70,71}
for i in range(16,75):
    if i not in mudos: ad(corte() if i%3 else papel(),I[i]-.28,.075,rg.uniform(-.5,.5))
for i in (15,30,40,47,61): capit(i)
# II
hit(K(15),.4); ad(ruido(7,200,1400),I[16],.05); hit(K(16),.42); ad(sobe(2),K(17)-2,.10); hit(K(17),.42)
hit(K(18),.40); ad(boom(2),S(18,1),.34)
for n in range(20): ad(tique(1500+40*n),S(20,0)+.3+n*.075,.04,(n%5-2)*.2)
hit(K(20),.45); [hit(S(20,n),.36+.08*n) for n in (1,2)]; 
for n,k in ((1,.34),(2,.34)): n<len(BB.SEG[21])-1 and ad(boom(1.2),S(21,n),k*.7)
hit(K(21),.5)
for n in range(1,len(BB.SEG[21])): ad(papel(),S(21,n)-.05,.06)
for n in range(1,len(BB.SEG[21])-1): selo_(S(21,n)+.25)
ad(ruido(I[23]-I[22]+1,300,5200,.5),I[22],.09); hit(K(22),.55)
for n in range(1,6): ad(forja(),S(23,n)-.02,.085,(-.4,0,.4)[n%3]); ad(boom(.9),S(23,n)-.02,.24)
ad(ruido(I[25]-I[24]+1.4,900,6500,1.3),I[24],.022); ad(ruido(1.1,400,3000,1),S(25,1)-.7,.10)
hit(S(25,2),.4); hit(K(26),.5); ad(sobe(2.4),S(26,1),.14); ad(boom(4,60,26),I[27]-.2,.46)
for n,x in enumerate((S(27,0),S(27,1),S(27,3))): hit(x,.36+.12*n)
hit(K(28),.5); hit(S(28,1),.30); hit(S(28,2),.34); hit(W(28,'disaster','catástrofe') if 0 else S(28,3)+.8,.5)
ad(tique(1900),S(29,1)+1.2,.10); ad(tique(1500),S(29,1)+1.26,.08); ad(pedra(1.3),S(29,2),.09)
# III
for i,n in ((31,.42),(32,.45),(33,.42),(34,.45)): hit(K(i),n)
for n in range(4): ad(corte(),S(30,1)+n*.12,.05,(n-1.5)*.4)
ad(ruido(3,60,900,.3),S(31,1),.10); hit(S(31,2),.55); ad(corrente(),S(32,1)+.1,.12); ad(corrente(),S(32,1)+.35,.10,.3); hit(S(32,1),.4); ad(boom(3),S(32,2),.32)
for n in range(16): ad(boom(.5,150+rg.random()*70,50),S(32,3)+.25+n*.15,.13+.05*rg.random(),rg.uniform(-.5,.5))
ad(sobe(.9),S(33,1)-.2,.12); hit(S(33,1)+.7,.6); ad(boom(3),W(33,'none','nenhum'),.30)
for n in range(24): ad(pedra(.09),S(34,1)+n*.1,.05)
hit(W(34,'seventy','setenta'),.5); hit(S(34,3)+.2,.5)
for n in range(4): ad(boom(.8),S(35,1)+n*.16,.18)
ad(sobe(1.2),K(35)-1.2,.12); hit(K(35),.5)
for n in (0,1,2): selo_(S(36,n)+.75)
hit(S(36,3),.45); ad(pedra(.9),S(36,4),.07); ad(corrente(),K(37)-.05,.10); hit(K(37,1),.35)
hit(S(38,1),.42); ad(boom(3),S(38,1)+.4,.3); hit(S(38,2),.42); ad(ruido(5.5,120,1700,.16),K(38)-.8,.18); hit(K(38),.6)
for n in range(8): ad(bell(74+(0,2,5,7,9,12,14,17)[n],1.2),S(39,0)+.4+n*.09,.03)
hit(S(39,3),.5)
# IV
hit(K(40),.45); selo_(S(41,1)+.1); hit(K(41),.55)
for n in (1,2,3): hit(S(42,n),.30+.07*n)
hit(K(42),.5); riscado(BB.INI[43]+BB.te(43,1)-.28,.4,.16)
ad(boom(4,64,28),K(44),.45)
for n in range(3): hit(S(45,n),.46+.13*n)
hit(K(46),.55)
# V
ad(ruido(I[49]-I[48],40,420,.2),I[48],.15)
for n in range(1,5): riscado(S(48,n)+.12); ad(boom(.8),S(48,n)+.1,.2)
hit(K(48),.62); ad(corrente(),K(48)+.15,.10); hit(W(49,'uriel','uriel'),.34); hit(K(49),.4)
ad(sobe(1.8),S(51,1)-1.9,.20); hit(S(51,1),.80); ad(boom(4,60,26),S(51,1),.5)
hit(K(52),.4); ad(risco(1.3),S(52,1)+.1,.06); hit(S(52,2),.55); riscado(S(52,2),.25,.15); riscado(S(52,2)+.18,.25,.15)
for x in (W(53,'woman','mulher'),K(53,0)): ad(bell(79,1.5),x,.07); ad(boom(.8),x,.22)
ad(ruido(I[55]-I[53]-BB.ts(53,1),150,2200,.14),S(53,1),.13); hit(K(54),.6); ad(sobe(.3)[::-1],S(54,2)-.05,.12)
ad(pedra(1.),W(55,'greek','grego'),.07); ad(bell(74,3),K(55),.09); ad(ruido(I[57]-I[56],250,1100,.18),I[56],.07); ad(boom(2),K(56,1),.36)
riscado(W(58,'singing','cantando')+.3,.35,.13); hit(S(60,2)+.4,.3); 
for n in range(6): ad(boom(.5,130,55),K(60)+.9+n*.09,.16,(n-2.5)*.2)
hit(K(60),.42)
# VI
ad(papel(),S(61,1)-.15,.13); hit(K(61),.36); ad(sobe(2.2),S(62,2)-2.2,.10); ad(bell(86,4),S(62,2)+.05,.08); ad(bell(81,4),S(62,2)+.2,.07)
hit(K(63,0),.5); ad(bell(81,2.5),K(63,1),.11); ad(boom(1.4),K(63,1),.25)
for n in (2,3,4): selo_(S(63,n))
for n in range(17): ad(tique(1100+40*n),S(64,1)+.2+n*.06,.045)
ad(bell(74,2),K(64,0),.08); ad(bell(78,2),K(64,1),.08); ad(whoosh(.7,True),S(64,3)+.45,.12); ad(boom(1.),S(64,3)+1.25,.30); hit(S(64,4),.38)
hit(K(65,0),.34); selo_(K(65,1)); 
for n in range(30): ad(bell(int(rg.choice([74,78,81,86,90])),1.6),S(66,1)+n*.09,.016,rg.uniform(-.7,.7))
# fim
ad(boom(4,66,28),I[67]+.05,.48); ad(pedra(1.4),I[67]+.1,.09)
for x in (K(68,0),S(68,1)+1.1,K(68,1)+.5): selo_(x)
ad(boom(2),S(69,2),.30); ad(ruido(I[70]-I[69],300,1500,.15),I[69],.045); ad(boom(2),K(70),.26); ad(bell(81,3),K(70),.09)
ad(boom(1.4),K(72,0),.26); ad(boom(1.4),K(72,1),.26); [ad(papel(),W(72,x,y)-.35,.11) for x,y in (('six','seis'),('sixteen','dezesseis'))]
hit(K(73),.66); ad(ruido(3.4,60,1500,.25),I[74],.16); ad(sobe(1.4),S(74,1)-1.4,.18); hit(S(74,1),.85); ad(boom(4.5,58,25),S(74,1),.55)
fx=(Y.L.copy(),Y.R.copy()); Y.setup(T)
exec(b_)
C_,E_,A2=0,4,9; F_=5; G_=7
def ost(a,b,seq,k=1.,st=.25,comp=4,vel=.8,oit=12):
    j=0; t_=a
    while t_<b-.3:
        pc,ql=seq[int((t_-a)//comp)%len(seq)]; s_=[0,12,7,12,15 if ql=='m' else 16,12,7,12][j%8]; add(nm(bowed(36+pc%12+oit+s_-(12 if pc%12>7 else 0),st+.05,vel,.5,0)),t_,.068*k*(1.25 if j%8==0 else .8),(-.3,.3)[j%2]); t_+=st; j+=1
def cor(a,b,k=.13,p=1.25):
    while a<b-1: add(nm(heartbeat(1.)),a,k); a+=p
def pia(a,b,ns,k=.09,vel=.55,d=4.):
    for j,(m,t_) in enumerate(zip(ns,np.linspace(a,b,len(ns),endpoint=False))): add(nm(piano(m,d,vel)),t_,k,.22*(-1)**j)
def mar(a,b,m=38,k=.17,p=2.):
    while a<b-1: add(nm(timpani(mtof(m),1.8,.9)),a,k); add(nm(bowed(m,1.7,.8,.35)),a,.10); a+=p
m_,M_='m','M'
# II casa: Hermom misterioso → juramento → forja → lamparina → gigantes
cama(I[15],I[18],[(D,m_),(Bb,M_),(G,m_),(D,m_)],5,.3); ost(I[16],I[17]+4,[(D,m_),(Bb,M_)],.7)
cor(I[18],I[20],.15); cama(I[18],I[20],[(G,m_),(A2,M_)],5,.25,.8)
cama(I[20],I[21],[(D,m_),(Bb,M_),(G,m_)],4,.45); ost(I[20],K(20)+1.2,[(D,m_),(Bb,M_),(G,m_)],1.1)
pia(I[21],I[22],[62,65,64,57,62,60],.08); cama(I[21],I[22],[(D,m_),(F_,M_)],4,.2,.6)
cama(I[22],I[24]-.3,[(D,m_),(F_,M_),(C_,M_),(G,m_)],4,.45,.95); ost(I[22],I[24]-.4,[(D,m_),(F_,M_),(C_,M_),(G,m_)],1.); mar(I[23],I[24]-.4,38,.13)
cama(I[24],S(25,1)-.4,[(Bb,M_),(F_,M_),(C_,M_)],4,.18,.6); pia(I[24]+.3,S(25,1)-1,[70,74,77,72,69,65,72],.10)
cor(S(25,1),I[26],.16); cama(I[26],I[28],[(C_,m_),(8,M_),(F_,m_)],4,.45,1.05); ost(S(26,1),I[28],[(C_,m_),(8,M_),(F_,m_)],1.15); mar(S(26,1),I[28],36,.17)
cama(I[28],S(28,4)-.3,[(F_,m_),(C_,m_)],4,.35,.9); pia(S(28,5)+.35,I[29]+.2,[72,67,63],.12,.45,5)
cama(I[29],I[30],[(D,m_),(Bb,M_)],4,.3,.8); ost(I[29]+.2,I[30]-.8,[(D,m_)],.5,.5)
# III sentença: marcha
cama(I[30],S(34,3)-.6,[(G,m_),(G,m_),(3,M_),(D,m_)],5,.38); mar(I[30]+.1,I[34]+8,43-12,.17); ost(I[31],S(34,2)-.5,[(G,m_),(G,m_),(3,M_),(D,m_)],.8,.25,5)
add(nm(choir([50,55,58,62],4.6)),S(34,3),.16)
cor(I[35],I[36]+6.5,.15); cama(I[35],I[37],[(D,m_),(G,m_)],6,.2,.7); pia(I[36]+.4,I[37]-1,[62,57,58,53,55,50],.07)
cama(I[37],I[39],[(D,m_),(Bb,M_),(G,m_),(A2,m_)],5,.25,.8); add(nm(choir([57,62,65,69],6)),I[38],.12); pia(I[38],K(38)-1,[69,65,64,62,57],.08)
cama(I[39],I[40]-.8,[(F_,M_),(C_,M_),(D,m_)],4,.25,.75); pia(I[39]+.5,I[40]-1.6,[72,69,65,67,64,62],.08)
# IV culpa
cama(I[40],I[43],[(C_,m_),(8,M_),(F_,m_),(G,M_)],5,.32); ost(I[42],S(42,4),[(C_,m_),(8,M_)],.9); cor(I[41],I[42],.12); mar(S(42,1),S(42,4),36,.13)
cama(I[43],I[44]-.2,[(8,M_),(G,m_)],4,.25,.7); add(nm(bowed(36,5.4,.8,.25)),I[44],.13)
cama(I[45],S(46,1)-.4,[(C_,m_),(8,M_)],4,.5,1.1); mar(I[45],S(46,1)-1,36,.18,1.6); ost(I[45],S(46,1)-.7,[(C_,m_),(8,M_)],1.1)
cama(S(46,1)-.3,I[47]-.5,[(8,M_),(3,M_)],4,.25,.75); pia(S(46,1),I[47]-1.6,[72,75,79,77,75,70],.10)
# V uma linha
cama(I[47],I[50]-.3,[(E_,m_),(C_,M_),(A2,m_),(E_,m_)],5,.3,.95); ost(I[48],K(48)-.2,[(E_,m_),(C_,M_)],.75); cor(I[49],I[50]-.6,.14)
add(nm(bowed(40,I[51]-I[50]+3.5,.6,.15)),I[50],.05)
add(nm(strings([52,55,59,64,67],4.4,.7)),S(51,1),.26); add(nm(choir([64,67,71,76],4.6)),S(51,1),.24)
cama(I[52],I[53],[(E_,m_)],6,.3,.7); cama(I[53],S(54,2)-.1,[(A2,m_),(E_,m_),(F_,M_)],5,.32,.95)
for j,m in enumerate([76,79,83,81,79,76,74,71]): add(nm(choir([m],2.4)),S(53,1)+j*1.15,.055,.3*(-1)**j)
cama(I[55],I[58],[(A2,m_),(F_,M_),(C_,M_),(E_,m_)],5,.22,.8); pia(I[55]+.3,I[57],[69,72,76,74,72,69,71,67],.085,.5); pia(S(57,1)+.3,I[58],[72,71,69],.07,.4)
cama(K(58)-.4,S(59,2)-.2,[(F_,M_),(D,m_),(A2,m_)],5,.2,.7); add(nm(strings([69,72,77],4,.35)),K(58),.10)
for j,(m,d_) in enumerate(((76,1.5),(77,1.1),(76,1.2),(72,1.6),(71,2.4))): add(nm(choir([m],d_+1.2)),S(59,2)+j*1.05,.15,.15*(-1)**j)
add(nm(pad_chord(A2,m_,5.5,.2)),S(59,2),.15); cama(S(60,1)-.1,I[61]-.2,[(E_,m_)],4,.4,.9); ost(S(60,1),K(60)+.7,[(E_,m_)],.8)
# VI dois finais → luz em ré maior
cama(I[61],S(62,1)-.3,[(A2,m_),(F_,M_),(G_,M_),(A2,M_)],4,.28,.85); ost(I[61]+.2,S(61,1),[(A2,m_),(F_,M_)],.6)
lz=S(62,2); add(nm(pad_chord(D,M_,6.5,.7)),lz,.30); add(nm(choir([62,66,69,74,78],6)),lz,.24); pia(lz+.2,lz+3.6,[74,78,81,86,85,81],.09,.5)
cama(I[63]+.2,I[64],[(G_,M_),(A2,M_)],4,.35,.8); cor(I[64],S(64,3),.11); cama(I[64],I[65],[(11,m_),(G_,M_),(D,M_)],5,.22,.7); ost(S(64,1),S(64,4),[(11,m_),(G_,M_),(D,M_)],.55,.5,5)
cama(I[65],I[66],[(E_,m_),(A2,M_)],3.5,.25,.75); cama(I[66],K(66)-.2,[(G_,M_),(D,M_),(11,m_),(A2,M_)],3.5,.25,.85); pia(I[66]+.4,K(66)-.5,[74,71,69,66,67,69,71,73],.09); add(nm(choir([62,66,69,74],4)),K(66)-.1,.18); add(nm(pad_chord(D,M_,4.2,.4)),K(66)-.1,.22)
# fim: tema da cartela, Agar, luz, gancho
add(nm(pad_chord(D,m_,5,.6)),I[67],.26); add(nm(choir([50,57,62,65,69],4.6)),I[67],.14); cama(I[68]+.3,I[69],[(Bb,M_),(G,m_),(A2,M_)],4,.25,.75)
cama(I[69],S(70,3)-.4,[(D,m_),(Bb,M_),(F_,M_),(C_,M_)],4.5,.22,.85); pia(I[69]+.3,I[70],[69,74,72,69,65,67,64,65,62,64,57],.10); pia(I[70]+.2,S(70,3)-.8,[65,69,72,74,77,76],.10,.6); add(nm(strings([53,60,65,69],5,.45)),K(70)-.1,.15)
lz=K(70,1)-.1; add(nm(pad_chord(D,M_,6,.75)),lz,.32); add(nm(choir([57,62,66,69,74,78],5.8)),lz,.26); add(nm(strings([62,66,69,74,81],5.6,.6)),lz,.16); add(nm(piano(38,5,.8)),lz,.16)
cama(I[71],I[72],[(G_,M_),(D,M_)],3.6,.25,.8); pia(I[71]+.2,I[72]-1.5,[71,74,78,81,78],.09)
cama(I[72],I[73],[(11,m_),(G_,M_),(A2,M_)],3.2,.35,.85); ost(I[72],I[73]-.4,[(11,m_),(G_,M_),(A2,M_)],.6,.25,3.2)
cor(I[73],K(73),.16); cama(I[73],I[74],[(D,m_),(Bb,M_)],5,.3,.9); cama(I[74],S(74,1)-.1,[(G,m_),(A2,M_)],2.5,.4,.9)
ff=S(74,2)-.2; cama(ff,T-2.2,[(D,m_),(Bb,M_),(F_,M_),(C_,M_)],4,.45,1.2); ost(ff,T-2.4,[(D,m_),(Bb,M_),(F_,M_),(C_,M_)],1.25); mar(ff,T-2.6,38,.17); add(nm(choir([50,57,62,65],5)),S(74,1),.22)
FINAL=FINAL.replace('''f=f"{Z.S}voz/{lg}/{i:03d}."+('mp3' if lg=='en' else 'wav')''','''f=f"{Z.S}voz/{lg}2/{i:03d}.flac" if i>=15 else f"{Z.S}voz/{lg}/{i:03d}."+('mp3' if lg=='en' else 'wav')''').replace('int(g[i]*SR)','int(BB.TI[i]*SR)').replace('mix_{lg}','mix2_{lg}').replace('voz_{lg}','voz2_{lg}').replace('A1_','A1_')
assert 'voz/{lg}2/' in FINAL and 'BB.TI' in FINAL
mu=(Y.L.copy(),Y.R.copy()); np.savez(f'{Z.S}cache/stems_{lg}.npz',fx=np.array(fx,np.float32),mu=np.array(mu,np.float32)); open(f'{Z.S}cache/final.py','w').write(FINAL); exec(FINAL)
B0=lp(np.abs(o[:,0]-vz),2)
print('cama por trecho (dB):',' '.join(f"{i}:{20*np.log10(np.sqrt(np.mean((o[int(I[i]*SR):int(BB.INI.get(i+1,T)*SR),0]-vz[int(I[i]*SR):int(BB.INI.get(i+1,T)*SR)])**2))+1e-9):.0f}" for i in range(75)))
