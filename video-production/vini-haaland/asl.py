"""asl.py lang file a:b … : exact windows with Whisper small (pt/es)"""
import sys,asr_p
f=sys.argv[2]
for w in sys.argv[3:]:
    a,b=map(float,w.split(':')); print(w,'|',asr_p.one((f,a,b-a,sys.argv[1]))[2],flush=True)
