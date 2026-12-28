"""lv.py : loudness of every voice of the final mix (dB RMS of the active frames), to find anything too low or too loud"""
import json,subprocess,numpy as np
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','build/final_audio.wav','-ac','1','-ar','16000','-f','f32le','-']),np.float32)
D=json.load(open('assets/vo/durations.json')); r=[]
for e in json.load(open('build/audio.json'))['events']:
    if e['kind'] not in('vo','nat'): continue
    n=e['f'].split('/')[-1][:-4]; d=D.get(n) or float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',e['f']]))
    s=x[int(e['at']*16000):int((e['at']+d)*16000)]; f=np.sqrt((s[:len(s)//800*800].reshape(-1,800)**2).mean(1)); a=f[f>f.max()*.15]; r.append((n,e['kind'],round(e['at'],1),round(20*np.log10(np.sqrt((a**2).mean())),1)))
print(' '.join(f'{n}{"*" if k=="nat" else ""}@{t}:{v}' for n,k,t,v in r))
