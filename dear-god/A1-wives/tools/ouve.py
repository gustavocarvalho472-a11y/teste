import sys,re,difflib; sys.path.insert(0,'.'); from roteiro import R; from faster_whisper import WhisperModel
l=sys.argv[1]; m=WhisperModel('small',compute_type='int8',cpu_threads=2); s,_=m.transcribe(__import__('soundfile').read(f't/m_{l}.wav',dtype='float32')[0],language=l,vad_filter=True); s=list(s)
n=lambda x: re.findall(r"[\w']+",x.lower().replace('*','').replace('|',' '))
a=n(' '.join(r[1 if l=='en' else 2] for r in R)); b=n(' '.join(x.text for x in s)); M=difflib.SequenceMatcher(None,a,b,autojunk=False); print(l,'igual',round(M.ratio(),3),len(a),len(b),'fim',s[-1].end)
for t,i,j,k,q in M.get_opcodes():
    if t!='equal': print(t,a[i:j],'->',b[k:q])
