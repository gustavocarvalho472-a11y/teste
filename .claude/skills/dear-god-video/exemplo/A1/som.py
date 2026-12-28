"""A1 · som do vídeo inteiro. Leia junto com o roteiro: cada linha prende um efeito ou um acorde a uma palavra."""
from somlib import *
import tempo as BB
selo_, capit, mar, g, VOZ = carimbo, capitulo, marcha, BB.TI, BB.VOZ
def A(i, en, pt, n=0): return W(i, en, pt, n)
# ── EFEITOS · abertura, título e capítulo I
for i in (1,3,5,8,10,12): ad(corte(),I[i]-.32,.10,rg.uniform(-.5,.5))
hit(A(0,'angels','anjos'),.62); ad(sobe(1.3),A(0,'angels','anjos')-1.32,.16); t0=A(0,'who','que'); ad(np.sin(2*np.pi*np.cumsum(260*np.exp(-tt(1.5)*2.2)+30)/SR)*np.exp(-tt(1.5)*1.1),t0+.15,.24); ad(boom(),t0+1.15,.45)
hit(A(1,'women','mulheres'),.55); ad(strings([50,57,62,65],3.2,.4),A(1,'women','mulheres'),.20)
for k in range(24): ad(tique(1700+30*k),g[2]+k*.052,.035+.0012*k,(k%5-2)*.2)
hit(g[2]+1.28,.42); hit(A(2,'chosen','escolhida'),.55); hit(A(2,'taken','tomada'),.66)
for (a,b),m in zip((('angels','anjos'),('children','filhos')),(62,65)): ad(bell(m+12,3),A(3,a,b),.13); ad(boom(1.4),A(3,a,b),.28)
ad(risco(1.),A(4,'line','linha'),.07); ad(sobe(1.7),A(4,'wives','esposas')-1.7,.13); hit(A(4,'wives','esposas'),.58)
for k in (0,1): ad(papel(),A(5,'manuscripts','manuscritos')-.2+k*.3,.20,.3+.2*k); ad(risco(),A(5,'agree','concordam')-.35+k*.25,.09,.3)
hit(A(5,"don't",'não'),.45); hit(A(5,'terrible','terrível'),.68); ad(bowed(38,2.6,.9,.7),A(5,'terrible','terrível'),.2); ad(choir([62,66,69,74],3.4),A(5,'opposite','contrário')-.35,.16); ad(boom(2),A(5,'opposite','contrário'),.32)
ad(pedra(1.6),I[6],.13); ad(boom(4,70,28),I[6]+.02,.62); ad(sobe(2.),I[6]-2.,.16); ad(boom(3.5),A(6,'fallen','anjos'),.36)
hit(I[7],.5); ad(papel(),A(7,'genesis','genesis'),.09)
ad(papel(),I[8],.16)
for c_ in (('took','tomaram'),('chose','escolheram')): ad(risco(.3),A(8,*c_),.07)
for n,(a,b) in enumerate((('saw','viram'),('took','tomaram'),('chose','escolheram'))): hit(A(9,a,b),(.42,.56,.78)[n])
for n in range(3): ad(tique(300),g[10]+.3+n*.28,.10)
ad(whoosh(.6,False),A(10,'the','as',1 if lg=='en' else 0)-.3,.12)
hit(A(11,'men','homens'),.45); an=g[11]+(VOZ[11]['words'][-1][0] if lg=='en' else A(11,'x','disseram',1)-g[11]+1.15); ad(sobe(1.4),an-1.5,.17); hit(an,.72); ad(choir([50,57,62,66,69],3.2),an,.24); ad(cymbal_swell(2),an-1.9,.07)
ad(papel(),I[12]+.1,.16); hit(A(12,'enoch','enoch'),.66)
for t_ in (A(13,'the','a'),A(13,'but','mas'),A(13,'and','e')): ad(papel(),t_-.05,.17,.4); ad(bell(74,2.5),t_,.07)
for n in (0,1): ad(whoosh(.5,n==0),A(14,'when','quando',n)-.25,.11); hit(A(14,'when','quando',n)+.3,.34)
musica()
# ── MÚSICA · abertura, título e capítulo I
ti=I[6]; c1=I[7]; v=I[8]; e=I[9]; q=I[11]; en=I[12]
cama(0,ti,[(D,'m'),(D,'m'),(Bb,'M'),(G_,'m')],6.5,.22,.8)
x=.3
while x<ti-1.2: add(nm(heartbeat(1.)),x,.15); x+=1.25
for j,(m,t_) in enumerate(zip([74,72,69,65,74,77,76,69,70,69,65,62],np.linspace(1.0,ti-3,12))): add(nm(piano(m,4,.6)),t_,.085,.2*(-1)**j)
add(nm(pad_chord(D,'m',5.6,.6)),ti,.30); add(nm(choir([50,57,62,65,69],5.2)),ti,.17); add(nm(piano(38,5,.9)),ti,.18)
cama(c1,v,[(D,'m'),(Bb,'M')],4,.4); cama(v,e,[(F,'M'),(C,'M')],4,.25,.75)
for a,b,seq,k in ((c1,v,[(D,'m'),(Bb,'M')],1.),(e+4,q+4,[(D,'m')],1.),(en,I[14],[(D,'m'),(Bb,'M'),(F,'M'),(C,'M')],1.)):
    j=0; t_=a; 
    while t_<b-.3:
        pc,ql=seq[int((t_-a)//4)%len(seq)]; bs=36+pc; st=[0,12,7,12,15 if ql=='m' else 16,12,7,12][j%8]; add(nm(bowed(bs+12+st,.30,.8,.55,0)),t_,.075*k*(1.25 if j%8==0 else .8),(-.3,.3)[j%2]); t_+=.25; j+=1
cama(e+4.2,q+.5,[(D,'m'),(G_,'m')],4,.3,.7); cama(q,an,[(G_,'m'),(D,'m'),(A2,'M')],4.6,.3,.9); cama(en,I[15]-.6,[(D,'m'),(Bb,'M'),(F,'M'),(C,'M')],4,.42)
# II casa: Hermom misterioso → juramento → forja → lamparina → gigantes
cama(I[15],I[18],[(D,m_),(Bb,M_),(G_,m_),(D,m_)],5,.3); ost(I[16],I[17]+4,[(D,m_),(Bb,M_)],.7)
cor(I[18],I[20],.15); cama(I[18],I[20],[(G_,m_),(A2,M_)],5,.25,.8)
cama(I[20],I[21],[(D,m_),(Bb,M_),(G_,m_)],4,.45); ost(I[20],K(20)+1.2,[(D,m_),(Bb,M_),(G_,m_)],1.1)
pia(I[21],I[22],[62,65,64,57,62,60],.08); cama(I[21],I[22],[(D,m_),(F_,M_)],4,.2,.6)
cama(I[22],I[24]-.3,[(D,m_),(F_,M_),(C_,M_),(G_,m_)],4,.45,.95); ost(I[22],I[24]-.4,[(D,m_),(F_,M_),(C_,M_),(G_,m_)],1.); mar(I[23],I[24]-.4,38,.13)
cama(I[24],S(25,1)-.4,[(Bb,M_),(F_,M_),(C_,M_)],4,.18,.6); pia(I[24]+.3,S(25,1)-1,[70,74,77,72,69,65,72],.10)
cor(S(25,1),I[26],.16); cama(I[26],I[28],[(C_,m_),(8,M_),(F_,m_)],4,.45,1.05); ost(S(26,1),I[28],[(C_,m_),(8,M_),(F_,m_)],1.15); mar(S(26,1),I[28],36,.17)
cama(I[28],S(28,4)-.3,[(F_,m_),(C_,m_)],4,.35,.9); pia(S(28,5)+.35,I[29]+.2,[72,67,63],.12,.45,5)
cama(I[29],I[30],[(D,m_),(Bb,M_)],4,.3,.8); ost(I[29]+.2,I[30]-.8,[(D,m_)],.5,.5)
# III sentença: marcha
cama(I[30],S(34,3)-.6,[(G_,m_),(G_,m_),(3,M_),(D,m_)],5,.38); mar(I[30]+.1,I[34]+8,43-12,.17); ost(I[31],S(34,2)-.5,[(G_,m_),(G_,m_),(3,M_),(D,m_)],.8,.25,5)
add(nm(choir([50,55,58,62],4.6)),S(34,3),.16)
cor(I[35],I[36]+6.5,.15); cama(I[35],I[37],[(D,m_),(G_,m_)],6,.2,.7); pia(I[36]+.4,I[37]-1,[62,57,58,53,55,50],.07)
cama(I[37],I[39],[(D,m_),(Bb,M_),(G_,m_),(A2,m_)],5,.25,.8); add(nm(choir([57,62,65,69],6)),I[38],.12); pia(I[38],K(38)-1,[69,65,64,62,57],.08)
cama(I[39],I[40]-.8,[(F_,M_),(C_,M_),(D,m_)],4,.25,.75); pia(I[39]+.5,I[40]-1.6,[72,69,65,67,64,62],.08)
# IV culpa
cama(I[40],I[43],[(C_,m_),(8,M_),(F_,m_),(G,M_)],5,.32); ost(I[42],S(42,4),[(C_,m_),(8,M_)],.9); cor(I[41],I[42],.12); mar(S(42,1),S(42,4),36,.13)
cama(I[43],I[44]-.2,[(8,M_),(G_,m_)],4,.25,.7); add(nm(bowed(36,5.4,.8,.25)),I[44],.13)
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
add(nm(pad_chord(D,m_,5,.6)),I[67],.26); add(nm(choir([50,57,62,65,69],4.6)),I[67],.14); cama(I[68]+.3,I[69],[(Bb,M_),(G_,m_),(A2,M_)],4,.25,.75)
cama(I[69],S(70,3)-.4,[(D,m_),(Bb,M_),(F_,M_),(C_,M_)],4.5,.22,.85); pia(I[69]+.3,I[70],[69,74,72,69,65,67,64,65,62,64,57],.10); pia(I[70]+.2,S(70,3)-.8,[65,69,72,74,77,76],.10,.6); add(nm(strings([53,60,65,69],5,.45)),K(70)-.1,.15)
lz=K(70,1)-.1; add(nm(pad_chord(D,M_,6,.75)),lz,.32); add(nm(choir([57,62,66,69,74,78],5.8)),lz,.26); add(nm(strings([62,66,69,74,81],5.6,.6)),lz,.16); add(nm(piano(38,5,.8)),lz,.16)
cama(I[71],I[72],[(G_,M_),(D,M_)],3.6,.25,.8); pia(I[71]+.2,I[72]-1.5,[71,74,78,81,78],.09)
cama(I[72],I[73],[(11,m_),(G_,M_),(A2,M_)],3.2,.35,.85); ost(I[72],I[73]-.4,[(11,m_),(G_,M_),(A2,M_)],.6,.25,3.2)
cor(I[73],K(73),.16); cama(I[73],I[74],[(D,m_),(Bb,M_)],5,.3,.9); cama(I[74],S(74,1)-.1,[(G_,m_),(A2,M_)],2.5,.4,.9)
ff=S(74,2)-.2; cama(ff,T-2.2,[(D,m_),(Bb,M_),(F_,M_),(C_,M_)],4,.45,1.2); ost(ff,T-2.4,[(D,m_),(Bb,M_),(F_,M_),(C_,M_)],1.25); mar(ff,T-2.6,38,.17); add(nm(choir([50,57,62,65],5)),S(74,1),.22)
mixa()
