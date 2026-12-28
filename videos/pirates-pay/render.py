"""Turn timestamped images plus a voiceover into an MP4.

Usage:  python3 render.py IMAGES_DIR VOICEOVER.mp3 OUTPUT.mp4
IMAGES_DIR holds files named like 000_00m00s.png (the end of the name is the start time).
Each image stays on screen until the next one starts. Needs ffmpeg and ffprobe.
"""
import pathlib
import re
import subprocess
import sys
import tempfile

images_dir, audio, output = sys.argv[1:4]

frames = []
for path in pathlib.Path(images_dir).glob("*.png"):
    match = re.search(r"_(\d+)m(\d+)s\.png$", path.name)
    if match:
        frames.append((int(match[1]) * 60 + int(match[2]), path.resolve()))
frames.sort()

length = float(subprocess.check_output(
    ["ffprobe", "-v", "error", "-show_entries", "format=duration",
     "-of", "csv=p=0", audio]))

with tempfile.NamedTemporaryFile("w", suffix=".txt") as concat:
    for (start, path), (end, _) in zip(frames, frames[1:] + [(length, None)]):
        concat.write(f"file '{path}'\nduration {end - start:.3f}\n")
    concat.write(f"file '{frames[-1][1]}'\n")  # ffmpeg needs the last one twice
    concat.flush()
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error",
         "-f", "concat", "-safe", "0", "-i", concat.name, "-i", audio,
         "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease:flags=lanczos,"
                "pad=1920:1080:(ow-iw)/2:(oh-ih)/2:white,fps=30,format=yuv420p",
         "-c:v", "libx264", "-preset", "medium", "-crf", "18",
         "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
         "-c:a", "aac", "-b:a", "192k", "-t", str(length),
         "-movflags", "+faststart", output],
        check=True)
print(f"{len(frames)} images, {length:.1f} s -> {output}")
