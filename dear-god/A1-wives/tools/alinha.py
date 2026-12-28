# alinha voz <-> roteiro, usa a grafia do roteiro, insere pausas onde há '|'. uso: alinha.py lang a b
import sys,json,re,subprocess,difflib,os,numpy as np,soundfile as sf
from faster_whisper import WhisperModel
from roteiro import R
l,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); S='/tmp/claude-0/s/512832457736/scratchpad/'; m=WhisperModel('small',compute_type='int8',cpu_threads=1); SR=44100; o={}
nz=lambda w:re.sub(r'[^\w]','',w.lower())
for i in range(a,b):
    f=S+f'voz/{l}/{i:03d}.'+('mp3' if l=='en' else 'wav'); x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32); y=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-']),np.float32)
    raw=R[i][1 if l=='en' else 2].replace('*','').replace('||','|').strip(' |').split(); T=[]; P={}
    for w in raw:
        if w=='|': P[len(T)]=1
        elif T and not nz(w): T[-1]+=' '+w
        else: T.append(w)
    best=None
    for pr_ in (' '.join(T),None,'. '.join(T[:3])):
        W=[[z.start,z.end,z.word.strip()] for s in m.transcribe(y,language=l,word_timestamps=True,initial_prompt=pr_)[0] for z in s.words]; V=[]
        for w in W:
            if V and w[2][:1] in "-'’": V[-1][1]=w[1]; V[-1][2]+=w[2]
            elif nz(w[2]): V.append(w)
        q=difflib.SequenceMatcher(None,[nz(w) for w in T],[nz(w[2]) for w in V],False).ratio()
        if best is None or q>best[0]: best=(q,V)
        if q>.93: break
    W=best[1]
    if not W: W=[(0,len(y)/16000,'?')]
    A,B=[nz(w) for w in T],[nz(w[2]) for w in W]; tm=[None]*len(T); r=difflib.SequenceMatcher(None,A,B,False)
    for tag,i0,i1,j0,j1 in r.get_opcodes():
        if i1==i0: continue
        if tag=='equal':
            for k in range(i1-i0): tm[i0+k]=[W[j0+k][0],W[j0+k][1]]
        else:
            t0=W[j0][0] if j1>j0 else (W[j0-1][1] if j0 else 0); t1=W[j1-1][1] if j1>j0 else (W[j0][0] if j0<len(W) else len(y)/16000)
            n=[len(w)+1 for w in A[i0:i1]]; s=0
            for k in range(i1-i0): tm[i0+k]=[t0+(t1-t0)*s/sum(n),t0+(t1-t0)*(s+n[k])/sum(n)]; s+=n[k]
    ok=r.ratio(); e=np.sqrt(np.convolve(x**2,np.ones(882)/882,'same')); parts=[]; last=0; des=0.
    al=.55 if l=='en' else .12
    out=[[None]*3 for _ in T]
    for k,w in enumerate(T):
        if k in P and k:
            p0,p1=int((tm[k-1][1]-.12)*SR),int((tm[k][0]+.14)*SR); p1=max(p1,p0+2000); c=p0+int(np.argmin(e[p0:p1])) if e[p0:p1].size else p0
            # gap atual em silêncio
            q0=c; q1=c
            while q0>0 and e[q0]<.012: q0-=100
            while q1<len(e)-1 and e[q1]<.012: q1+=100
            g=(q1-q0)/SR; add=max(0,al+.25-g) if l=='en' else max(0,.55-g)
            if e[c]>.03: add=0
            n=int(add*SR); parts+= [x[last:c],np.zeros(n,np.float32)]; last=c; des+=n/SR
            tm[k][0]=max(tm[k][0],q1/SR-.02) if g>.1 else tm[k][0]
        out[k]=[round(tm[k][0]+des,2),round(max(tm[k][1],tm[k][0]+.05)+des,2),w]
    parts.append(x[last:]); z=np.concatenate(parts); nzr=np.where(np.abs(z)>.01)[0]; z=z[:min(len(z),nzr[-1]+int(.12*SR))]; os.makedirs(S+f'voz/{l}2',exist_ok=True); sf.write(S+f'voz/{l}2/{i:03d}.flac',z,SR)
    o[i]={'dur':round(len(z)/SR,3),'words':out}; ok<.97 and print(l,i,round(ok,2),'|',' '.join(w[2] for w in W),flush=True)
json.dump(o,open(S+f'voz/{l}2/w{a}.json','w'),ensure_ascii=False)
