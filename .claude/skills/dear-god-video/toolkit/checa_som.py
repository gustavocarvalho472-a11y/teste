"""Confere o som.py sem sintetizar: toda palavra, frase e palavra-chave citada existe? algum trecho de música ficou curto ou invertido? algum som cai fora do vídeo? Leva segundos; rode nas duas línguas antes do `som`."""
import re,sys,os
src = open(os.path.join(os.environ['DGV'], 'som.py')).read()
cab,resto=src.split('from somlib import *',1)
ns={}; exec('from somlib import *',ns)
erros=[]
def seg(nome,f):
    def g(*a):
        try: return f(*a)
        except Exception as e: erros.append((nome,a,type(e).__name__)); return 10.
    return g
for n in 'WKS': ns[n]=seg(n,ns[n])
import numpy as np
z=lambda *a,**k: np.zeros(100)
tempos=[]
def ad(x,t,k=0,pan=0): tempos.append(('ad',t))
def add(x,t,k=0,pan=0): tempos.append(('add',t))
for n in 'boom soco papel risco pedra tique sobe corte forja corrente ruido whoosh bell piano timpani choir bowed strings pad_chord heartbeat env_ar'.split(): ns[n]=z
ns.update(lp=lambda x,*a: x, hp=lambda x,*a: x, nm=lambda x,k=1.: x)   # filtros devolvem o próprio som, do mesmo tamanho
ns['ad']=ad; ns['add']=add; ns['musica']=lambda:None; ns['mixa']=lambda *a:None
def dur(nome):
    def g(a,b,*r,**k):
        if b-a<1.2: erros.append((nome,round(a,1),round(b,1),'curto/invertido',[i for i in ns['I'] if ns['I'][i]<=a+.01][-1]))
        tempos.append((nome,a))
    return g
for n in ('cama','ost','marcha','cor','pia'): ns[n]=dur(n)
for n in ('hit','carimbo','riscado','coro','luz'): ns[n]=(lambda nm_:(lambda t,*a,**k: tempos.append((nm_,t))))(n)
ns['tiques']=lambda t,*a,**k: tempos.append(('tiques',t))
exec(resto,ns)
for e in erros: print(e)
T=ns['T']; print(len(erros),'erros;',len(tempos),'sons; fora do vídeo:',[(n,round(t,1)) for n,t in tempos if t<-.6 or t>T])
