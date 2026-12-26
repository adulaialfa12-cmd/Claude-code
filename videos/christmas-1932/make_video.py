"""Build the video: each image in images/ is shown from its timestamp (in the
file name, e.g. 003_00m18s.png) until the next one, over the voiceover.
Run from anywhere:  python3 make_video.py"""
import glob, os, re, subprocess, tempfile

here = os.path.dirname(os.path.abspath(__file__))
audio = os.path.join(here, "voiceover_full.mp3")
out = os.path.join(here, "christmas-1932.mp4")
FPS = 30

imgs = sorted(glob.glob(os.path.join(here, "images", "*.png")))
starts = [int(m[1]) * 60 + int(m[2]) for m in (re.search(r"_(\d+)m(\d+)s", p) for p in imgs)]
length = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
    "format=duration", "-of", "csv=p=0", audio]))

with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
    for p, a, b in zip(imgs, starts, starts[1:] + [length]):
        f.write(f"file '{p}'\nduration {b - a:.3f}\n")
    f.write(f"file '{imgs[-1]}'\n")  # ffmpeg needs the last file repeated

subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f.name,
    "-i", audio, "-vf", f"fps={FPS},format=yuv420p", "-c:v", "libx264", "-preset", "medium",
    "-tune", "stillimage", "-crf", "18", "-c:a", "aac", "-b:a", "192k",
    "-t", f"{length:.3f}", "-movflags", "+faststart", out], check=True)
os.remove(f.name)
print(out, len(imgs), "images", round(length, 2), "seconds")
