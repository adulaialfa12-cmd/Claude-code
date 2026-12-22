# Builds draft/vikings-draft.mp4 (1920x1080) from images/frames and the voiceover.
# Each image shows from its timestamp until the next one.
# Run inside this folder: python3 make_draft.py   (needs ffmpeg)
import glob, json, os, subprocess

frames = sorted(glob.glob('images/frames/*.jpg'))
times = [int(m) * 60 + int(s) for m, s in
         (p['t'].split(':') for p in json.load(open('images/prompts.json')))]
assert len(frames) == len(times), (len(frames), len(times))

audio = 'audio/vikings-full.mp3'
length = float(subprocess.check_output(
    ['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', audio]))
ends = times[1:] + [length]

os.makedirs('draft', exist_ok=True)
with open('draft/list.txt', 'w') as f:
    for frame, start, end in zip(frames, times, ends):
        f.write(f"file '../{frame}'\nduration {end - start:.3f}\n")
    f.write(f"file '../{frames[-1]}'\n")   # ffmpeg needs the last image twice

subprocess.run([
    'ffmpeg', '-y', '-loglevel', 'error',
    '-f', 'concat', '-safe', '0', '-i', 'draft/list.txt', '-i', audio,
    '-vf', 'scale=1920:1080:force_original_aspect_ratio=decrease,'
           'pad=1920:1080:(ow-iw)/2:(oh-ih)/2:white,fps=30,format=yuv420p',
    '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-tune', 'stillimage',
    '-c:a', 'aac', '-b:a', '192k', '-t', str(length), '-movflags', '+faststart',
    'draft/vikings-draft.mp4'], check=True)
print('draft/vikings-draft.mp4')
