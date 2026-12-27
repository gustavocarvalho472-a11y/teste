"""thumb/make2.py : title 'Was Ronaldo Really the Problem at Man United?' — one man against four, with the comparison spelled out"""
import os; p=os.path.dirname(os.path.abspath(__file__))+'/'
base='''<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:Barlow;font-weight:900;src:url(../node_modules/@fontsource/barlow-condensed/files/barlow-condensed-latin-800-normal.woff2)}
*{margin:0}body{width:1280px;height:720px;overflow:hidden;background:#060708;position:relative;font-family:Barlow}
.a{position:absolute;white-space:nowrap}.t{font-weight:900;text-shadow:0 8px 34px rgba(0,0,0,.95),0 0 8px rgba(0,0,0,.9)}
</style>
<img class="a" src="../assets/pin/ot_03.jpg" style="left:-60px;top:-120px;width:1420px;filter:brightness(.2) saturate(.4) blur(7px)">
<div class="a" style="inset:0;background:radial-gradient(ellipse 480px 480px at 26% 36%,rgba(198,255,0,.42),rgba(198,255,0,.08) 58%,transparent 78%),radial-gradient(ellipse 460px 420px at 78% 40%,rgba(217,67,66,.42),transparent 75%)"></div>
<img class="a" src="../assets/cut/four.png" style="left:14px;top:-34px;width:1280px;filter:brightness(.94)">
<img class="a" src="../assets/cut/r10.png" style="left:-60px;top:-40px;height:1000px;-webkit-mask-image:linear-gradient(90deg,#000 84%,transparent 99%);filter:contrast(1.06) brightness(1.06) drop-shadow(0 14px 44px rgba(0,0,0,.95))">
<div class="a" style="inset:0;background:linear-gradient(transparent 46%,rgba(5,6,7,.93) 82%)"></div>
@@T'''
def B(x, big, c, a, b, w, fs=300):   # huge figure + two short words stacked beside it
    return f'''<div class="a t" style="left:{x}px;top:{430+(300-fs)//2}px;font-size:{fs}px;line-height:1;color:{c};letter-spacing:-.01em">{big}</div><div class="a t" style="left:{x+w}px;top:478px;font-size:100px;line-height:1.02;color:#fff">{a}<br>{b}</div>'''
LINE='<div class="a" style="left:648px;top:480px;width:6px;height:204px;background:rgba(255,255,255,.6)"></div>'
L=B(20,'145','#C6FF00','GOALS','ALONE',378)
V={'p':L+LINE+B(700,'?','#fff','GOALS','ALL 4',190),
   'q':L+LINE+'<div class="a t" style="left:690px;top:470px;font-size:84px;line-height:1;color:#fff">ALL 4 TOGETHER</div><div class="a t" style="left:686px;top:540px;font-size:176px;line-height:1;color:#FF4B42">FEWER</div>',
   'r':L+LINE+B(686,'53','#FF4B42','GOALS','ALL 4',280)}
for k,v in V.items(): open(p+f'thumb_{k}.html','w').write(base.replace('@@T',v))
