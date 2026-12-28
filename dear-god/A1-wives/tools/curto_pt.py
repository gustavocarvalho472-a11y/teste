import sys,os
sys.path[:0]=['/root/video-ilustracao']
import numpy as np,soundfile as sf
from kokoro_onnx import Kokoro
tts=Kokoro('/root/tts/kokoro-v1.0.onnx','/root/tts/voices-v1.0.bin'); out=[]
for v,s,g in [('pm_alex','Duzentas mulheres se casaram com anjos caídos.',.16),('pm_alex','Os anjos foram acorrentados.',.14),('pm_alex','Os filhos mataram uns aos outros.',.2),('pm_alex','E as esposas?',.3),('pm_alex','O Livro de Enóqui dá a elas uma única linha.',.35),
 ('pf_dora','As mulheres se tornarão sereias.',.4),('pm_alex','Não é a moça com cauda de peixe.',.2),('pm_alex','Na Grécia antiga, sereia era metade mulher, metade pássaro.',.18),('pm_alex','Um monstro.',.35),('pm_alex','Mas as únicas cópias completas, na Etiópia, terminam essa mesma linha com outra palavra.',.35),
 ('pf_dora','Pacíficas.',.55),('pm_alex','Em grego, são poucas letras de diferença.',.2),('pm_alex','Uma palavra faz delas monstros.',.16),('pm_alex','A outra deixa que elas descansem.',.35),('pm_alex','Então me diz: sereias, ou pacíficas?',.35),('pm_alex','E da próxima vez que você abrir Gênesis seis, lembra:',0)]:
    w,sr=tts.create(s,voice=v,speed=1.02 if v=='pm_alex' else .88,lang='pt-br'); nz=np.where(abs(w)>.01)[0]; w=w[max(0,nz[0]-700):nz[-1]+1200]; w=w/np.sqrt(np.mean(w[abs(w)>.01]**2))*.1; out+=[w*(.85 if v=='pf_dora' else 1),np.zeros(int(g*sr))]
x=np.concatenate(out); os.makedirs('voz/curto',exist_ok=True); sf.write('voz/curto/pt.wav',x,sr); print(len(x)/sr)
