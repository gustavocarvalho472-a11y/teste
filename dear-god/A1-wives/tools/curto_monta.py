# encurta silêncios (ritmo de Short) e remapeia os tempos das palavras; duração vira múltiplo exato de quadro
import sys,json,subprocess,re,numpy as np,soundfile as sf
l=sys.argv[1]; f=f'voz/curto/{l}.'+('mp3' if l=='en' else 'wav'); SR=44100; x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',f,'-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32)
r=subprocess.run(['ffmpeg','-hide_banner','-nostdin','-i',f,'-af','silencedetect=n=-38dB:d=0.13','-f','null','-'],capture_output=True,text=True).stderr
s=[float(v) for v in re.findall(r'silence_(?:start|end): (-?[\d.]+)',r)]; D=len(x)/SR; s+= [D] if len(s)%2 else []; S=list(zip(s[::2],s[1::2]))
esp={'en':{7.25:.34,9.96:.30,12.46:.30,24.38:.36,25.45:.50,31.83:.34,34.92:.34,37.58:.16},'pt':{8.54:.32,11.44:.30,13.87:.30,26.68:.36,28.1:.50,35.78:.32,38.57:.32}}[l]
o=[]; M=[(0,0)]; p=0; n=0
for a,b in S+[(D,D)]:
    if a>=D-.35 or (a,b)==(D,D): e=min(a+.02,D); o.append(x[int(p*SR):int(e*SR)]); n+=e-p; M.append((e,n)); break
    g=next((v for k,v in esp.items() if abs(k-a)<.06),.17); g=min(g,b-a); h=g/2; o.append(x[int(p*SR):int((a+h)*SR)]); n+=a+h-p; M.append((a+h,n)); p=b-h; M.append((p,n))
y=np.concatenate(o); T=np.ceil((len(y)/SR+.16)*30)/30; y=np.concatenate([y,np.zeros(int(round(T*SR))-len(y))]).astype(np.float32); sf.write(f'voz/curto/{l}_ok.wav',y,SR)
mp=lambda t:float(np.interp(t,[m[0] for m in M],[m[1] for m in M])); W=[[mp(a),mp(b),w] for a,b,w in json.load(open(f'voz/curto/{l}.json'))]; json.dump({'T':T,'w':W},open(f'voz/curto/{l}_ok.json','w'),ensure_ascii=False); print(l,D,'->',T)
