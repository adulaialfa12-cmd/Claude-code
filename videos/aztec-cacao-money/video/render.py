import os, subprocess
from PIL import Image
T=[int(a)*60+int(b) for a,b in (t.split(':') for t in open('times.txt').read().split())]
AUDIO='../audio/part2.mp3'
dur=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',AUDIO]))
os.makedirs('frames',exist_ok=True)
lines=[]
for i,t in enumerate(T):
    im=Image.open('images/%03d.jpg'%i).convert('RGB').resize((1920,1080),Image.LANCZOS)
    # lift off-white / grey paper backgrounds to the same white
    edge=[im.getpixel((x,y)) for x in range(5,1920,95) for y in (5,1074)]
    bg=sorted(sum(p)//3 for p in edge)[len(edge)//2]
    if 180<bg<252:
        im=im.point(lambda v:min(255,int(v*255/(bg-4))))
    im.save('frames/%03d.png'%i)
    end=T[i+1] if i+1<len(T) else dur
    lines+=["file 'frames/%03d.png'"%i,'duration %.3f'%(end-t)]
lines.append("file 'frames/%03d.png'"%(len(T)-1))
open('concat.txt','w').write('\n'.join(lines)+'\n')
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i','concat.txt','-i',AUDIO,'-vf','fps=30,format=yuv420p','-c:v','libx264','-preset','medium','-crf','20','-tune','stillimage','-c:a','aac','-b:a','192k','-t','%.3f'%dur,'-movflags','+faststart','aztec_cacao_part2.mp4'],check=True)
