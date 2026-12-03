# Usage (from frames/): python3 anim/dlv.py INDEX=URL ...  -> saves anim/clips/NNN_M-SS.mp4, logs anim/jobs.log
import sys,subprocess
sys.path.insert(0,'.')
from scenes import SCENES
for a in sys.argv[1:]:
    i,u=a.split('=',1); i=int(i)
    name=f"anim/clips/{i:03d}_{SCENES[i][0].replace(':','-')}.mp4"
    subprocess.run(['curl','-sSfL','-o',name,u],check=True)
    open('anim/jobs.log','a').write(f"{i}\t{u}\n")
    print('saved',name)
