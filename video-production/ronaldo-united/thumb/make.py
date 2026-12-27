"""thumb/make.py : one against four — writes thumb_final.html"""
import os; p=os.path.dirname(os.path.abspath(__file__))+'/'
base='''<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:Barlow;font-weight:900;src:url(../node_modules/@fontsource/barlow-condensed/files/barlow-condensed-latin-800-normal.woff2)}
*{margin:0}body{width:1280px;height:720px;overflow:hidden;background:#060708;position:relative;font-family:Barlow}
.a{position:absolute}
</style>
<img class="a" src="../assets/pin/ot_03.jpg" style="left:-60px;top:-120px;width:1420px;filter:brightness(.2) saturate(.4) blur(7px)">
<div class="a" style="inset:0;background:radial-gradient(ellipse 480px 480px at 26% 36%,rgba(198,255,0,.42),rgba(198,255,0,.08) 58%,transparent 78%),radial-gradient(ellipse 460px 420px at 78% 40%,rgba(217,67,66,.38),transparent 75%)"></div>
@@F
<div class="a" style="inset:0;background:linear-gradient(transparent 56%,rgba(5,6,7,.86))"></div>
<div class="a" style="left:22px;top:420px;font:900 310px/1 Barlow;color:#C6FF00;letter-spacing:.005em;text-shadow:0 10px 40px rgba(0,0,0,.95),0 0 6px rgba(0,0,0,.8)">145</div>
<div class="a" style="right:@@Rpx;top:352px;font:900 390px/1 Barlow;color:#fff;text-shadow:0 10px 40px rgba(0,0,0,.95),0 0 6px rgba(0,0,0,.8)">?</div>'''
im=lambda f,s,fl:f'<img class="a" src="../assets/cut/{f}.png" style="{s};filter:{fl}">'
R=im('r10','left:-30px;top:-6px;height:1060px;-webkit-mask-image:linear-gradient(90deg,#000 84%,transparent 99%)','contrast(1.06) brightness(1.06) drop-shadow(0 14px 44px rgba(0,0,0,.95))')
d='brightness(.86) saturate(.95) drop-shadow(0 6px 26px rgba(0,0,0,.9))'; d2=d.replace('.86','.98')
W=lambda f,r,n: open(p+f'thumb_{n}.html','w').write(base.replace('@@F',f).replace('@@R',str(r)))
W('<img class="a" src="../assets/cut/four.png" style="left:0;top:0;width:1280px;filter:brightness(.96)">'+R.replace('left:-30px','left:-60px'),130,'final')
