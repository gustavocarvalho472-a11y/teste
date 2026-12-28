import sys; sys.path.insert(0,'/tmp/claude-0/s/512832457736/scratchpad/motion')
from base2 import *
def f(t): t=max(0,t); return f'{int(t//3600):02d}:{int(t//60%60):02d}:{int(t%60):02d},{int(t*1000%1000):03d}'
o=[]
for i in range(75):
    ws=[(TI[i]+w[0],TI[i]+w[1],w[2]) for w in VOZ[i]['words']]; g=[]
    for w in ws:
        g.append(w); s=' '.join(x[2] for x in g)
        if (len(s)>=48 and w[2].lower().strip(',') not in 'the a an of and in to or that who what at by from o os as de da do das dos e em um uma que com no na por para se'.split()) or w[2].rstrip('"”')[-1:] in '.?!' or (len(s)>34 and w[2][-1:] in ',:;'): o.append(g); g=[]
    if g: o.append(g)
with open(sys.argv[1],'w') as h:
    for n,g in enumerate(o):
        s=' '.join(x[2] for x in g); e=min(g[-1][1]+.35,o[n+1][0][0]-.04 if n+1<len(o) else 1e9)
        if len(s)>40: m=min((k for k,c in enumerate(s) if c==' '),key=lambda k:abs(k-len(s)/2)); s=s[:m]+'\n'+s[m+1:]
        h.write(f'{n+1}\n{f(g[0][0])} --> {f(e)}\n{s}\n\n')
print({i:round(INI[i],1) for i in (0,6,7,15,30,40,47,61,67)},len(o))
