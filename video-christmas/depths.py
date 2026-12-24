"""Pré-calcula os mapas de profundidade das cenas com d3 (um processo só: o modelo ocupa ~2 GB)."""
import glob, hashlib, os, sys, time
import cv2, numpy as np
import assets, render
import onnxruntime as ort
tl = render.timeline()
keys = sorted({s["key"] for s in tl["shots"] if assets.get(s["key"]).get("d3")})
os.makedirs(f"{render.WORK}/depth", exist_ok=True)
so = ort.SessionOptions(); so.intra_op_num_threads = 4; so.enable_cpu_mem_arena = False
ses = ort.InferenceSession(f"{render.WORK}/depth.onnx", so, providers=["CPUExecutionProvider"])
_real = ort.InferenceSession
ort.InferenceSession = lambda *a, **k: ses                    # reaproveita a sessão aberta
t0 = time.time()
for i, k in enumerate(keys):
    arr, _ = render.prep_image(k)
    render.depth_of(k, arr)
    render._PREP.clear(); render._DEPTH.clear()
    if i % 10 == 0:
        print(i, len(keys), k, round(time.time() - t0, 1), flush=True)
print("FIM", len(keys), round(time.time() - t0, 1))
