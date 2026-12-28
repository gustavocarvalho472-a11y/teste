# mede tempo de cada palavra -> voz/<lang>/words.json : {i:{dur,words:[[t0,t1,w]]}}
import numpy as np,sys,json,glob,subprocess,re
from faster_whisper import WhisperModel
l=sys.argv[1]; D=f'/tmp/claude-0/s/512832457736/scratchpad/voz/{l}/'; m=WhisperModel('small',compute_type='int8',cpu_threads=2); o={}
for f in sorted(glob.glob(D+'[0-9]*.*')):
    i=int(f.split('/')[-1][:3]); d=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',f]))
    w=[[round(x.start,2),round(x.end,2),x.word.strip()] for s in m.transcribe(np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','f32le','-']),np.float32),language=l,word_timestamps=True)[0] for x in s.words]
    o[i]={'dur':d,'words':w}; print(i,round(d,2),' '.join(f'{x[2]}@{x[0]}' for x in w))
json.dump(o,open(D+'words.json','w'),ensure_ascii=False)
