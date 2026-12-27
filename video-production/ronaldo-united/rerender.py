"""rerender.py : writes build/todo.txt with only the shots that changed between build/timeline_old.json and build/timeline.json (same shot count)"""
import json
A=json.load(open('build/timeline_old.json'))['shots']; B=json.load(open('build/timeline.json'))['shots']; assert len(A)==len(B); J=[]
for a,b in zip(A,B):
    if a!=b:
        x,y=int(b['a']*25)-1,int(b['b']*25)+2
        if J and x<=J[-1][1]: J[-1]=(J[-1][0],y)
        else: J.append((x,y))
open('build/todo.txt','w').write('\n'.join(f'{a} {b}' for a,b in J)+'\n'); print(J)
