# Joins the drawings and the voiceover into a 1080p video.
# Run from this folder:  python3 build_video.py
import json, pathlib, subprocess
AUDIO = 'voiceover-full-youtube.mp3'
OUT = 'income-tax-video.mp4'
FPS = 30
items = json.load(open('images/prompts.json'))
start = [int(o['time'].split(':')[0]) * 60 + int(o['time'].split(':')[1]) for o in items]
length = float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                                        '-of', 'csv=p=0', AUDIO]))
lines = []
for o, a, b in zip(items, start, start[1:] + [length]):
    path = pathlib.Path('images/png', o['file']).resolve()
    lines += [f"file '{path}'", f'duration {b - a:.3f}']
lines.append(f"file '{path}'")  # ffmpeg needs the last picture listed twice
pathlib.Path('frames.txt').write_text('\n'.join(lines))
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', 'frames.txt', '-i', AUDIO,
    '-vf', f'scale=1920:1080:flags=lanczos,fps={FPS},format=yuv420p',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '18', '-tune', 'stillimage',
    '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-t', str(length),
    '-movflags', '+faststart', OUT], check=True)
pathlib.Path('frames.txt').unlink()
print('made', OUT)
