# Makes the video: each picture stays on screen from its timestamp until the next one.
# Run from this folder:  python3 build_video.py      (needs ffmpeg)
import json, subprocess

pictures = json.load(open("image_prompts.json"))
length = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
    "format=duration", "-of", "csv=p=0", "narration.mp3"]))

def seconds(stamp):
    m, s = stamp.split(":")
    return int(m) * 60 + int(s)

starts = [seconds(p["time"]) for p in pictures] + [length]
with open("video_list.txt", "w") as out:
    for i, p in enumerate(pictures):
        out.write(f"file 'images/{p['file']}'\nduration {starts[i+1] - starts[i]:.3f}\n")
    out.write(f"file 'images/{pictures[-1]['file']}'\n")  # ffmpeg needs the last one twice

subprocess.run(["ffmpeg", "-loglevel", "error", "-y",
    "-f", "concat", "-safe", "0", "-i", "video_list.txt", "-i", "narration.mp3",
    "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "20",
    "-tune", "stillimage", "-c:a", "aac", "-b:a", "192k", "-t", f"{length:.3f}",
    "-movflags", "+faststart", "crusaders-arabs.mp4"], check=True)
print("done: crusaders-arabs.mp4")
