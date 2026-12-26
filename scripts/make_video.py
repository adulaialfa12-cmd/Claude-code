#!/usr/bin/env python3
"""Turn a folder of pictures + one narration file into a 1080p video with a slow zoom on each picture.

usage: python3 scripts/make_video.py IMG_DIR starts.json narration.mp3 out.mp4
  IMG_DIR holds 001.png, 002.png, ...; starts.json is the start time (seconds) of each picture.
needs: ffmpeg, pillow
"""
import json, os, subprocess, sys, tempfile
from multiprocessing import Pool
from PIL import Image

img_dir, starts_file, audio, out = sys.argv[1:5]
FPS, W, H = 30, 1920, 1080
starts = json.load(open(starts_file))
end = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                                     "-of", "csv=p=0", audio]))
# whole-frame boundaries, so rounding never drifts away from the voice
edges = [round(t * FPS) for t in starts] + [round(end * FPS)]
tmp = tempfile.mkdtemp()

def scene(i):
    frames = edges[i + 1] - edges[i]
    im = Image.open(os.path.join(img_dir, f"{i + 1:03d}.png")).convert("RGB")
    iw, ih = im.size
    cw, ch = (iw, iw * H / W) if iw / ih < W / H else (ih * W / H, ih)
    seg = os.path.join(tmp, f"{i:03d}.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
        "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium",
        "-crf", "20", "-pix_fmt", "yuv420p", "-threads", "1", seg], stdin=subprocess.PIPE)
    for n in range(frames):
        x = n / max(1, frames - 1)
        z = 1 + 0.05 * (x if i % 2 == 0 else 1 - x)   # alternate push-in / pull-out
        w, h = cw / z, ch / z
        box = ((iw - w) / 2, (ih - h) / 2, (iw + w) / 2, (ih + h) / 2)
        p.stdin.write(im.resize((W, H), Image.BICUBIC, box=box).tobytes())
    p.stdin.close()
    assert p.wait() == 0
    return seg

with Pool(os.cpu_count()) as pool:
    segs = pool.map(scene, range(len(starts)))
lst = os.path.join(tmp, "list.txt")
open(lst, "w").write("".join(f"file '{s}'\n" for s in segs))
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", audio,
    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
    "-movflags", "+faststart", out], check=True)
print("done", out, len(segs), "pictures", round(end, 1), "s")
