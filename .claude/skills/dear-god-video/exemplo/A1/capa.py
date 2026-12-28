import os
from motor import *
os.makedirs(S + "out", exist_ok=True)
for lg,(a,b) in {'en':('THEIR','WIVES'),'pt':('AS','ESPOSAS')}.items():
    sf=skia.Surface(W,H); c=sf.getCanvas(); fundo(c,'vermelho',0,1.1); c.drawRect(skia.Rect.MakeWH(W,H),P(INK,1,shader=lin((0,0),(1250,0),[('#1A0406',.93),('#1A0406',0)]))); glow(c,1420,380,720,'#FF9A3C',.55)
    est(c,'a_perfil',1030,1330,1010,escuro=.62,esp=True,sombra=.5); est(c,'m_rosto',1450,1560,1560); shade(c,'b',.55,'#1A0406',.3)
    text(c,a,70,430,250,900,IVORY,tr=-.045,sh=1,mode='none'); z=fit(b,400,900,-.045,1120); text(c,b,62,430+z*.86,z,900,'#FFC23D',tr=-.045,sh=1.1,mode='none')
    textura(c,'grao1',.4,skia.BlendMode.kOverlay); from PIL import Image
    Image.fromarray(sf.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)[...,:3]).resize((1280,720),Image.LANCZOS).save(f'{S}out/capa_{lg}.png')
