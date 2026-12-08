"""Rights rule (owner, 03/12/2026): no continuous run of video from one source longer than 3.1 s."""
import json,os,sys
B=os.environ.get("BUILD","build/v3"); T=json.load(open(f'{B}/timeline.json')); FPS=T['fps']
bad=0; run=None
for s in T['scenes']:
    for x in s['shots']:
        if x['kind']=='video':
            a=x['ss']; d=x['frames']/FPS/x.get('slow',1)
            if run and run[0]==x['src']: run=(run[0],run[1],a+d,run[3]+x['frames']/FPS,run[4]+[s['id']])
            else:
                if run and run[3]>3.15: print("LONG TAKE",os.path.basename(run[0]),f"{run[1]:.1f}-{run[2]:.1f}",f"{run[3]:.1f}s",run[4]); bad+=1
                run=(x['src'],a,a+d,x['frames']/FPS,[s['id']])
        else:
            if run and run[3]>3.15: print("LONG TAKE",os.path.basename(run[0]),f"{run[1]:.1f}-{run[2]:.1f}",f"{run[3]:.1f}s",run[4]); bad+=1
            run=None
if run and run[3]>3.15: print("LONG TAKE",run); bad+=1
print("long takes:",bad)
