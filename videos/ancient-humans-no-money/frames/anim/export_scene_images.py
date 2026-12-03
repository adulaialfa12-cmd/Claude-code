# Exports every scene image named by its exact start time (in seconds) in final_video.mp4.
# Usage (from frames/): python3 anim/export_scene_images.py
# Output: ../scene_images/<seconds>.jpg  and  ../scene_images/timestamps.csv
import os, sys, csv
from PIL import Image
sys.path.insert(0, '.')
from scenes import SCENES

OUT = '../scene_images'
os.makedirs(OUT, exist_ok=True)
rows = []
for i, (ts, scene) in enumerate(SCENES):
    m, s = ts.split(':')
    sec = int(m) * 60 + int(s)          # exact: scene starts are whole seconds
    name = f"{sec:.1f}.jpg"
    src = f"img/{i:03d}_{ts.replace(':', '-')}.png"
    Image.open(src).convert('RGB').save(f"{OUT}/{name}", quality=100, subsampling=0)
    rows.append([i + 1, name, f"{sec:.1f}", ts, scene])
assert len({r[1] for r in rows}) == len(SCENES), 'duplicate filenames'
with open(f"{OUT}/timestamps.csv", 'w', newline='') as f:
    w = csv.writer(f)
    w.writerow(['number', 'filename', 'timestamp_seconds', 'timestamp_mm_ss', 'scene'])
    w.writerows(rows)
print(len(rows), 'images saved to', OUT)
