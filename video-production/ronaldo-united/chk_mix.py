"""chk_mix.py a b ... : transcribe 14 s windows of the final mix (English)"""
import sys, subprocess
for a in sys.argv[1:]:
    subprocess.run(['ffmpeg','-v','error','-y','-ss',a,'-t','14','-i','build/final_audio.wav','build/w.wav'],check=True)
    print(a, subprocess.run(['python3','asr_fast.py','build/w.wav','en','14','0','14'],capture_output=True,text=True).stdout.strip()[:300],flush=True)
