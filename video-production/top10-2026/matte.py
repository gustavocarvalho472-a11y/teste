#!/usr/bin/env python3
"""isnet cut-out: matte.py in.jpg out.png [x0,y0,x1,y1 crop fractions]"""
import sys, numpy as np, onnxruntime as ort
from PIL import Image
so=ort.SessionOptions(); so.intra_op_num_threads=2
s=ort.InferenceSession('/root/.rembg/models/isnet-general-use/isnet-general-use.onnx',so,providers=['CPUExecutionProvider'])
for job in sys.argv[1:]:
    i,o,*c=job.split(':'); im=Image.open(i).convert('RGB')
    if c: w,h=im.size; x0,y0,x1,y1=map(float,c[0].split(',')); im=im.crop((int(x0*w),int(y0*h),int(x1*w),int(y1*h)))
    if max(im.size)>2200: im.thumbnail((2200,2200),Image.LANCZOS)
    x=np.asarray(im.resize((1024,1024),Image.BILINEAR),dtype=np.float32)/255-.5
    m=s.run(None,{s.get_inputs()[0].name:x.transpose(2,0,1)[None]})[0][0,0]; m=(m-m.min())/(m.max()-m.min())
    m=Image.fromarray((np.clip((m-.12)/.76,0,1)*255).astype('uint8')).resize(im.size,Image.LANCZOS)
    im.putalpha(m); im.crop(m.point(lambda v:255 if v>30 else 0).getbbox()).save(o); print(o,im.size)
