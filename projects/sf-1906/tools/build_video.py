"""Build the draft video: photos + slow zoom + title cards + subtitles + voiceover.

Inputs (in the sf-1906 folder): timing.json, credits.json, photos/, voiceover.mp3
Output: build/draft.mp4 (plus build/subs.ass and temp clips)
Optional: put music in music.mp3 and it is mixed under the voice.
Run from the sf-1906 folder:  python3 -I tools/build_video.py
"""
import json, os, subprocess, textwrap
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H, BAR, FPS = 1920, 1080, 130, 30
CH = H - 2 * BAR                      # picture area height (820)
SW, SH = int(W * 1.5), int(CH * 1.5)  # working size so zoom stays sharp
STEREO = {"02", "03", "04", "05", "06", "08", "11", "15", "17", "18", "19", "21", "26"}
CARDS = {  # shots with no photo -> (big text, small text)
    "07": ("THE SAN ANDREAS FAULT", "California"),
    "09": ("APRIL 18, 1906", "5:12 A.M."),
    "23": ("THE LAWSON REPORT", "State Earthquake Investigation"),
    "25": ("HARRY FIELDING REID", "Elastic rebound, 1910"),
}
MERGE = {"27": "26"}   # second rebuilding shot reuses the first photo's slot
os.makedirs("build", exist_ok=True)
timing = json.load(open("timing.json"))
credits = {k: v for k, v in json.load(open("credits.json")).items() if "rejected" not in v}
import re
ranges = [(int(a), int(b)) for a, b in re.findall(r"^ \((\d+), (\d+),", open("tools/find_photos.py").read(), re.M)]

def prep_photo(key, path):
    im = Image.open(path).convert("RGB")
    if key in STEREO:   # keep only the left picture of the stereo card
        w, h = im.size
        im = im.crop((int(w * 0.065), int(h * 0.07), int(w * 0.475), int(h * 0.80)))
    bg = im.resize((SW, int(im.height * SW / im.width))) if im.width * SH > im.height * SW else im.resize((int(im.width * SH / im.height), SH))
    bg = bg.crop(((bg.width - SW) // 2, (bg.height - SH) // 2, (bg.width - SW) // 2 + SW, (bg.height - SH) // 2 + SH))
    bg = bg.filter(ImageFilter.GaussianBlur(40)).point(lambda p: int(p * 0.45))
    r = min(SW / im.width, SH / im.height)   # scale up or down to fit the picture area
    fg = im.resize((int(im.width * r), int(im.height * r)), Image.LANCZOS)
    bg.paste(fg, ((SW - fg.width) // 2, (SH - fg.height) // 2))
    return bg

def prep_card(big, small):
    im = Image.new("RGB", (SW, SH), (12, 12, 12)); d = ImageDraw.Draw(im)
    f1 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf", 120)
    f2 = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 56)
    for text, f, y, col in ((big, f1, SH // 2 - 90, (235, 228, 210)), (small, f2, SH // 2 + 90, (170, 160, 140))):
        w = d.textlength(text, font=f); d.text(((SW - w) / 2, y), text, font=f, fill=col)
    d.line([(SW // 2 - 220, SH // 2 + 60), (SW // 2 + 220, SH // 2 + 60)], fill=(150, 30, 30), width=5)
    return im

# ---- timeline: one entry per shot, covering its sentences ----
shots = []
for n, (a, b) in enumerate(ranges):
    key = f"{n:02d}"
    if key in MERGE:
        shots[-1]["b"] = b; continue
    shots.append({"key": key, "a": a, "b": b})
bounds = [round(timing[s["a"]]["start"] * FPS) for s in shots] + [round(timing[-1]["show_until"] * FPS)]
bounds[0] = 0
clips = []
for i, s in enumerate(shots):
    frames = bounds[i + 1] - bounds[i]
    img = f"build/img{s['key']}.png"
    if s["key"] in credits:
        prep_photo(s["key"], credits[s["key"]]["file"]).save(img)
    else:
        prep_card(*CARDS.get(s["key"], ("SAN FRANCISCO", "1906"))).save(img)
    zin = i % 2 == 0
    z = f"1+0.07*on/{frames}" if zin else f"1.07-0.07*on/{frames}"
    vf = (f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={frames}:s={W}x{CH}:fps={FPS}"
          + (",fade=t=in:st=0:d=0.3" if i else ""))
    out = f"build/clip{s['key']}.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", img, "-vf", vf, "-frames:v", str(frames),
                    "-c:v", "libx264", "-preset", "fast", "-crf", "18", "-pix_fmt", "yuv420p", out], check=True)
    clips.append(out); print("clip", s["key"], f"{frames/FPS:5.1f}s", "photo" if s["key"] in credits else "card", flush=True)
open("build/list.txt", "w").write("".join(f"file '{os.path.abspath(c)}'\n" for c in clips))

# ---- subtitles (ASS) ----
def ts(t):
    h, m, s = int(t // 3600), int(t % 3600 // 60), t % 60
    return f"{h}:{m:02d}:{s:05.2f}"
ass = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "",
       "[V4+ Styles]", "Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,Outline,Shadow,Alignment,MarginV",
       "Style: Default,DejaVu Sans,34,&H00FFFFFF,&H00000000,&H00000000,0,2,0,2,24", "",
       "[Events]", "Format: Layer,Start,End,Style,Text"]
for t in timing:
    lines = textwrap.wrap(t["text"], 62)
    ass.append(f"Dialogue: 0,{ts(t['start'])},{ts(t['end'] + 0.15)},Default,{chr(92)+'N'}".replace(chr(92) + "N", "") + r"\N".join(lines))
open("build/subs.ass", "w", encoding="utf-8").write("\n".join(ass))

# ---- final render ----
vf = f"pad={W}:{H}:0:{BAR}:black,ass=build/subs.ass"
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "build/list.txt", "-i", "voiceover.mp3"]
if os.path.exists("music.mp3"):
    cmd += ["-i", "music.mp3", "-filter_complex",
            f"[0:v]{vf}[v];[1:a]loudnorm=I=-16:TP=-1.5:LRA=11[voice];[2:a]volume=0.18,afade=t=out:st=270:d=6[m];[voice][m]amix=inputs=2:duration=longest:normalize=0[a]",
            "-map", "[v]", "-map", "[a]"]
else:
    cmd += ["-vf", vf, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11"]
cmd += ["-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "build/draft.mp4"]
subprocess.run(cmd, check=True)
print("done -> build/draft.mp4")
