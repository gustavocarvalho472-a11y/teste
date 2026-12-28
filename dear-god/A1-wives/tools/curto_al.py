import sys,json,subprocess,numpy as np,soundfile as sf,re,difflib
from faster_whisper import WhisperModel
l=sys.argv[1]; f=f'voz/curto/{l}.'+('mp3' if l=='en' else 'wav'); g=lambda sr:np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(sr),'-f','f32le','-']),np.float32)
T={'en':"Two hundred women married fallen angels. The angels were chained. Their sons killed each other. And the wives? The Book of Enoch gives them one line. The women shall become sirens. Not mermaids. In ancient Greece, a siren was half woman, half bird. A monster. But the only complete copies, in Ethiopia, end that same line with a different word. Peaceful. In Greek, they're a few letters apart. One word makes them monsters. The other lets them rest. So tell me: sirens, or peaceful? And the next time you open Genesis six, remember:",
'pt':"Duzentas mulheres se casaram com anjos caídos. Os anjos foram acorrentados. Os filhos mataram uns aos outros. E as esposas? O Livro de Enoque dá a elas uma única linha. As mulheres se tornarão sereias. Não é a moça com cauda de peixe. Na Grécia antiga, sereia era metade mulher, metade pássaro. Um monstro. Mas as únicas cópias completas, na Etiópia, terminam essa mesma linha com outra palavra. Pacíficas. Em grego, são poucas letras de diferença. Uma palavra faz delas monstros. A outra deixa que elas descansem. Então me diz: sereias, ou pacíficas? E da próxima vez que você abrir Gênesis seis, lembra:"}[l].split()
m=WhisperModel('small',compute_type='int8',cpu_threads=4); y=g(16000); C={'en':[0,5.2,10.1,12.7,19.0,24.5,25.7,32.1,99],'pt':[0,6.9,11.7,14.2,21.4,26.9,28.3,35.9,99]}[l]; W=[]
for p,q in zip(C,C[1:]): z=y[int(p*16000):int(q*16000)]; W+=[[w.start+p,w.end+p,w.word.strip()] for sg in m.transcribe(np.concatenate([z,np.zeros(8000,np.float32)]),language=l,word_timestamps=True,condition_on_previous_text=False)[0] for w in sg.words]
nz=lambda w:re.sub(r'\W','',w.lower()); A,B=[nz(w) for w in T],[nz(w[2]) for w in W]; tm=[None]*len(T)
for tg,a,b,c,d in difflib.SequenceMatcher(None,A,B,False).get_opcodes():
    if tg=='equal':
        for k in range(b-a): tm[a+k]=W[c+k][:2]
    else: print(tg,T[a:b],[w[2] for w in W[c:d]]); 
    if tg=='replace':
        s,e=W[c][0],W[d-1][1]
        for k in range(b-a): tm[a+k]=[s+(e-s)*k/(b-a),s+(e-s)*(k+1)/(b-a)]
print([ (T[i],) for i,x in enumerate(tm) if x is None]); json.dump([[*(x or [0,0]),w] for x,w in zip(tm,T)],open(f'voz/curto/{l}.json','w'),ensure_ascii=False)
x=g(44100); e=np.abs(x); 
print(l,len(x)/44100,' '.join(f"{w}@{t[0]:.2f}-{t[1]:.2f}" for t,w in zip(tm,T) if t))
