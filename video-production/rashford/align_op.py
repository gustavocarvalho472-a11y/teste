#!/usr/bin/env python3
"""align.py : start time of every phrase of the narration -> build/align.json {id: [[char_pos, sec], ...]} (pauses matched to punctuation)"""
import json, re, subprocess, numpy as np
D = json.load(open('assets/vo/durations.json')); out = {}
def pauses(f):
    x = np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-']), np.float32)
    fr = x[:len(x)//160*160].reshape(-1,160); db = 20*np.log10(np.sqrt((fr**2).mean(1))+1e-9); q = db < np.percentile(db,95)-32
    r=[]; s=None
    for i,v in enumerate(list(q)+[False]):
        if v and s is None: s=i
        elif not v and s is not None:
            if i-s>=8: r.append((s*.01,i*.01))
            s=None
    return r
for l in open('lines_op.txt'):
    if '|' not in l: continue
    i,t = l.strip().split('|',1); d = D[i]; ps = [p for p in pauses(f'assets/vo/{i}.mp3') if .15 < p[0] and p[1] < d-.05]
    marks = [(m.end(), 2 if m.group()[0] in '.?!' else 1) for m in re.finditer(r'[.?!,:;]\s+', t)]; n=len(t); an=[(0,0.0)]
    # DP: match punctuation marks to pauses in order, minimising the deviation from a proportional reading speed
    INF=1e9; M,P=len(marks),len(ps); sp=sum(b-a for a,b in ps); rate=(d-sp)/n
    f=np.full((M+1,P+1),INF); f[0,0]=0; bk={}
    exp=lambda c,k: c*rate+sum(b-a for a,b in ps[:k])
    for a in range(M+1):
        for b in range(P+1):
            v=f[a,b]
            if v>=INF: continue
            if a<M and v+(1.2 if marks[a][1]==2 else .35)<f[a+1,b]: f[a+1,b]=v+(1.2 if marks[a][1]==2 else .35); bk[a+1,b]=(a,b,0)
            if b<P and v+.45*(ps[b][1]-ps[b][0])/.2<f[a,b+1]: f[a,b+1]=v+.45*(ps[b][1]-ps[b][0])/.2; bk[a,b+1]=(a,b,0)
            if a<M and b<P:
                c=abs(exp(marks[a][0],b+1)-ps[b][1])
                if v+c<f[a+1,b+1]: f[a+1,b+1]=v+c; bk[a+1,b+1]=(a,b,1)
    a,b=M,P; m=[]
    while (a,b)!=(0,0):
        x,y,z=bk[a,b]
        if z: m.append((marks[a-1][0], round(ps[b-1][1],2)))
        a,b=x,y
    an+=m[::-1]; an.append((n,d)); out[i]=an
    print(i, round(d,2), ' | '.join(f'{s:.2f} {t[c:c+22]}' for c,s in an[:-1]))
json.dump(out, open('build/align.json','w'))
