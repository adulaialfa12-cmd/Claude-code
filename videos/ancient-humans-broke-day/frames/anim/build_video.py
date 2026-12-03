# Builds the final video: every animated clip placed at its transcript timestamp,
# over the full voiceover, as one 1920x1080 MP4.
#
# Usage (from the frames/ folder):  python3 anim/build_video.py
# Output: ../final_video.mp4  (i.e. videos/ancient-humans-broke-day/final_video.mp4)
#
# How timing works: each clip covers the time from its timestamp to the next one.
# If that segment is longer than the clip (~5.9s), the clip is slowed down to fit.
# If it is shorter, the clip is cut. Frame counts are exact, so the picture never
# drifts away from the voice.
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor

sys.path.insert(0, '.')
from scenes import SCENES

FPS = 30
AUDIO = '../voiceover_full.mp3'
OUT = '../final_video.mp4'
TMP = 'anim/_segments'
os.makedirs(TMP, exist_ok=True)


def secs(ts):
    m, s = ts.split(':')
    return int(m) * 60 + int(s)


def duration(path):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                        '-of', 'csv=p=0', path], capture_output=True, text=True, check=True)
    return float(r.stdout.strip())


audio_len = duration(AUDIO)
starts = [secs(t) for t, _ in SCENES]
ends = starts[1:] + [audio_len]


def build(i):
    clip = f"anim/clips/{i:03d}_{SCENES[i][0].replace(':', '-')}.mp4"
    seg_out = f"{TMP}/{i:03d}.mp4"
    frames = round(ends[i] * FPS) - round(starts[i] * FPS)
    if os.path.exists(seg_out):
        return i
    clip_len = duration(clip)
    seg_len = frames / FPS
    slow = max(1.0, seg_len / clip_len)  # only slow down, never speed up
    vf = (f"setpts=PTS*{slow:.5f},fps={FPS},"
          f"scale=1920:1080:flags=lanczos,setsar=1,"
          f"tpad=stop_mode=clone:stop_duration=2,format=yuv420p")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', clip, '-vf', vf,
                    '-frames:v', str(frames), '-an', '-c:v', 'libx264', '-preset', 'medium',
                    '-crf', '20', '-threads', '1', '-r', str(FPS), seg_out], check=True)
    return i


with ThreadPoolExecutor(max_workers=os.cpu_count() or 2) as pool:
    for n, i in enumerate(pool.map(build, range(len(SCENES))), 1):
        if n % 20 == 0:
            print(f"{n}/{len(SCENES)} segments done", flush=True)

with open(f"{TMP}/list.txt", 'w') as f:
    for i in range(len(SCENES)):
        f.write(f"file '{i:03d}.mp4'\n")

subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f"{TMP}/list.txt",
                '-i', AUDIO, '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-c:a', 'aac',
                '-b:a', '192k', '-shortest', '-movflags', '+faststart', OUT], check=True)
print('saved', OUT, round(duration(OUT), 2), 's')
