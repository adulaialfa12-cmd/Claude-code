# Usage: python3 dl.py INDEX=URL [INDEX=URL ...]  -> saves img/NNN_M-SS.png and logs to jobs.log
import sys,subprocess
from scenes import SCENES
for a in sys.argv[1:]:
    i,u=a.split('=',1); i=int(i)
    name=f"img/{i:03d}_{SCENES[i][0].replace(':','-')}.png"
    subprocess.run(['curl','-sSfL','-o',name,u],check=True)
    open('jobs.log','a').write(f"{i}\t{u}\n")
    print('saved',name)
