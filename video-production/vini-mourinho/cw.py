"""cw.py lang NAME... : transcribe the final cut wavs"""
import sys, subprocess
from concurrent.futures import ProcessPoolExecutor
import asr_p
if __name__ == "__main__":
    J = [(f'assets/vo/{n}.wav', 0, float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f'assets/vo/{n}.wav'])), sys.argv[1]) for n in sys.argv[2:]]
    with ProcessPoolExecutor(4) as ex:
        for j, r in zip(J, ex.map(asr_p.one, J)): print(f"{j[0][10:-4]} {j[2]:.2f}s: {r[2]}", flush=True)
