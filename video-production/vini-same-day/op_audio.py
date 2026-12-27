"""op_audio.py : real voices of the opening + music and hits -> build/opening.wav"""
import subprocess
R='assets/real/'; X='../ronaldo-united/assets/sfx/'; A0=8.64; A3=A0+3.30; B=A0+8.30; BA=A0+13.65; CC=A0+16.8; D=0; D2=3.8; E=26.96; END=33.56   # order: Sky renewal, Mourinho, thumbnail, same day
V=[('v2_mou_heart_as',19.27,.72,A0),('v2_mou_heart_as',21.18,2.52,A0+.74),('v2_mou_heart_as',24.28,4.98,A3),('v2_mou_depor',367.9,8.5,B),('v2_sky_renew',.2,3.78,D),('v2_sky_renew',12.85,4.82,D2),('v2_sky_renew',237.78,4.72,E)]
V.sort(key=lambda v: v[3])   # amix takes its start time from the first input: it must begin at 0
F=[('whoosh',B-.25,.5),('whoosh',BA-.2,.3),('hit',CC,.75),('whoosh',A0-.25,.6),('hit',A0,.5),('whoosh',E-.25,.5),('whoosh',E+2.15,.45),('boom',E+4.1,.95)]
ins=[];fl=[]
def lev(f,a,d):
    r=subprocess.run(['ffmpeg','-hide_banner','-ss',str(a),'-t',str(d),'-i',f,'-vn','-af','highpass=f=80,loudnorm=I=-17:print_format=summary','-f','null','-'],capture_output=True,text=True).stderr
    return float([l for l in r.splitlines() if 'Input Integrated' in l][0].split()[2])
for i,(f,a,d,at) in enumerate(V):
    ins+=['-ss',str(a),'-t',str(d),'-i',R+f+'.mp4']; g=-17-lev(R+f+'.mp4',a,d) if d>1 else None
    if g is None: g=-17-lev(R+f+'.mp4',a,8)
    fl.append(f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,highpass=f=80,volume={g:.1f}dB,afade=t=in:d=0.03,afade=t=out:st={d-.07}:d=0.07,adelay={int(at*1000)}|{int(at*1000)},apad=whole_dur={END}[v{i}]')
n=len(V)
for j,(f,at,vol) in enumerate(F):
    ins+=['-i',X+f+'.wav']; fl.append(f'[{n+j}:a]aresample=48000,aformat=channel_layouts=stereo,volume={vol*.5},adelay={int(at*1000)}|{int(at*1000)},apad=whole_dur={END}[s{j}]')
m=n+len(F)
for q,(tr,a,b,vol) in enumerate([('beat',0,A0+.4,.24),('drone',A0,CC+.3,.32),('beat',CC,END,.26)]):
    ins+=['-stream_loop','-1','-i',f'../assets/music/{tr}.wav']; fl.append(f'[{m+q}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{b-a},afade=t=in:d=0.6,afade=t=out:st={b-a-.8}:d=0.8,volume={vol},adelay={int(a*1000)}|{int(a*1000)},apad=whole_dur={END}[m{q}]')
fl.append(''.join(f'[v{i}]' for i in range(n))+f'amix=inputs={n}:normalize=0,apad=whole_dur={END},asplit=2[vo][sc]')
fl.append('[m0][m1][m2]amix=inputs=3:normalize=0,apad=whole_dur=%s[mu];[mu][sc]sidechaincompress=threshold=0.02:ratio=7:attack=20:release=350[du]'%END)
fl.append('[vo][du]'+''.join(f'[s{j}]' for j in range(len(F)))+f'amix=inputs={2+len(F)}:normalize=0,atrim=0:{END},loudnorm=I=-15:TP=-1.5:LRA=11[o]')
subprocess.run(['ffmpeg','-v','error','-y',*ins,'-filter_complex',';'.join(fl),'-map','[o]','-ar','48000','build/opening.wav'],check=True); print('audio ok')
