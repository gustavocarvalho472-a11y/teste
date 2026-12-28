# confere a emenda do laço no arquivo final: último quadro -> primeiro, e o som na volta
import sys,subprocess,numpy as np
l=sys.argv[1]; f=f'out/short_{l}.mp4'
d=lambda *a:np.frombuffer(subprocess.check_output(['ffmpeg','-nostdin','-v','error',*a,'-vf','scale=270:480','-f','rawvideo','-pix_fmt','rgb24','-']),np.uint8).reshape(-1,480,270,3).astype(float)
a=d('-i',f,'-frames:v','12'); b=d('-sseof','-0.4','-i',f); m=lambda x,y:np.abs(x-y)[190:].mean()   # só a estátua/fundo, sem o texto
print(l,'troca entre quadros vizinhos (fim)',[round(m(b[i],b[i+1]),2) for i in range(len(b)-1)][-4:],'EMENDA',round(m(b[-1],a[0]),2),'(começo)',[round(m(a[i],a[i+1]),2) for i in range(4)])
x=np.frombuffer(subprocess.check_output(['ffmpeg','-nostdin','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-']),np.float32); y=np.concatenate([x[-4800:],x[:4800]]); j=np.abs(np.diff(y)); print('som: salto na emenda',round(float(j[4799]),4),'| maior salto normal ali perto',round(float(np.max(np.r_[j[:4700],j[4900:]])),4),'| rms antes/depois',round(float(np.sqrt((x[-4800:]**2).mean())),3),round(float(np.sqrt((x[:4800]**2).mean())),3))
