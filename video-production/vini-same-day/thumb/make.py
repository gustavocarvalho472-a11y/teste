F='''<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:Anton;src:url(fonts/anton-latin-400-normal.woff2)}
*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;background:#060708;position:relative;font-family:Anton}
.a{position:absolute;white-space:nowrap}.h{color:#fff;text-align:center;left:0;width:1280px;line-height:1;transform-origin:50% 0}
.tag{background:#C6FF00;color:#060708;padding:6px 20px 9px;font-size:70px;line-height:1.08;box-shadow:0 10px 30px rgba(0,0,0,.6)}
.red{background:#E5382F;color:#fff}
</style>'''
BG='<img class="a" src="assets/pin/vclose_00.jpg" style="left:-80px;top:-500px;width:1440px;filter:brightness(.16) saturate(.3) blur(16px)">'
FADE='<div class="a" style="inset:0;background:linear-gradient(transparent 62%,rgba(5,6,7,.9) 100%)"></div>'
def two(v,vs,d,ds,tags):
    return F+BG+f'''<div class="a h" style="top:-22px;font-size:338px;letter-spacing:0;word-spacing:-.04em">SAME DAY</div>
<div class="a" style="inset:0;background:radial-gradient(ellipse 470px 440px at 74% 66%,rgba(198,255,0,.38),transparent 75%)"></div>
<img class="a" src="cut/{d}.png" style="{ds};-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 9%,#000 100%);filter:brightness(1.05) drop-shadow(0 10px 40px rgba(0,0,0,.85))">
<img class="a" src="cut/{v}.png" style="{vs};filter:saturate(.6) brightness(1.12) contrast(1.05) drop-shadow(0 10px 40px rgba(0,0,0,.95))">
{FADE}{tags}'''
T='<div class="a tag" style="left:60px;top:622px;transform:rotate(-2deg)">VINI: UNTIL 2032</div><div class="a tag" style="right:50px;top:622px;transform:rotate(2deg)">HIS REPLACEMENT</div>'
T2='<div class="a tag red" style="left:150px;top:596px;transform:rotate(-2deg)">BENCHED</div><div class="a tag" style="right:150px;top:596px;transform:rotate(2deg)">STARTING</div>'
open('thumb_a.html','w').write(two('vc12','left:30px;top:166px;width:640px','d20','left:590px;top:150px;width:720px',T2))
open('thumb_b.html','w').write(two('vc01','left:-10px;top:150px;width:650px','d15','left:640px;top:150px;width:620px',T))
open('thumb_c.html','w').write(F+'''<img class="a" src="assets/pin/vbench_00.jpg" style="left:-226px;top:-96px;width:1600px;filter:contrast(1.08) saturate(.95) brightness(.92)">
<div class="a" style="inset:0;background:linear-gradient(rgba(5,6,7,.55),transparent 34%,transparent 70%,rgba(5,6,7,.75))"></div>
<div class="a" style="left:40px;bottom:26px;font-size:170px;line-height:1;color:#fff;text-shadow:0 8px 40px #000,0 0 10px rgba(0,0,0,.8)">UNTIL <span style="color:#C6FF00">2032</span></div>''')
