#!/usr/bin/env python3
"""Cut a 9:16 Short out of a 16:9 white-background cartoon video, with word captions.

usage: python3 scripts/make_short.py config.json
config: {"video", "transcript" (faster-whisper JSON), "segments": [[start,end],..],
         "title": [line1, line2], "fixes": {"heard": "correct"}, "out"}
needs: ffmpeg, pillow, numpy
"""
import json, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

cfg = json.load(open(sys.argv[1]))
FPS, SW, SH, W, H = 30, 1920, 1080, 1080, 1920
FONT = cfg.get("font", "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf")
big, cap = ImageFont.truetype(FONT, 80), ImageFont.truetype(FONT, 88)

def frames(start, end):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(start), "-i", cfg["video"],
        "-t", str(end - start), "-r", str(FPS), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
        stdout=subprocess.PIPE)
    while len(b := p.stdout.read(SW * SH * 3)) == SW * SH * 3:
        yield np.frombuffer(b, np.uint8).reshape(SH, SW, 3)
    p.wait()

# captions: groups of up to 3 words, broken at punctuation and pauses
words = [w for s in json.load(open(cfg["transcript"])) for w in s["w"]]
def captions(a, b):
    group = []
    sel = [w for w in words if w[0] >= a - .05 and w[1] <= b + .05]
    for i, (s, e, t) in enumerate(sel):
        t = t.strip()
        for k, v in cfg.get("fixes", {}).items():
            t = t.replace(k, v)
        group.append((s - a, e - a, t))
        nxt = sel[i + 1][0] if i + 1 < len(sel) else 1e9
        if len(group) == 3 or t[-1] in ".,?!" or nxt - e > .35 or len(" ".join(g[2] for g in group)) > 14:
            yield group
            group = []
    if group:
        yield group

def scenes(a, b):
    """First pass: (first_frame, ink bounding box) for every scene in a segment."""
    out, prev = [], None
    for n, f in enumerate(frames(a, b)):
        ink = f[::4, ::4].min(axis=2) < 225
        new = prev is None or (ink & prev).sum() < .35 * max(1, min(ink.sum(), prev.sum()))
        prev = ink
        if new:
            out.append([n, None])
        ys, xs = np.nonzero(ink)
        if len(xs):
            box = (xs.min() * 4, ys.min() * 4, xs.max() * 4 + 4, ys.max() * 4 + 4)
            old = out[-1][1]
            out[-1][1] = box if old is None else (min(old[0], box[0]), min(old[1], box[1]),
                                                 max(old[2], box[2]), max(old[3], box[3]))
    return out

def text(d, y, s, font, fill):
    size = font.size
    while d.textlength(s, font=font) > W - 100:
        size -= 4
        font = ImageFont.truetype(FONT, size)
    d.text((W / 2, y), s, font=font, fill=fill, anchor="mm", stroke_width=9, stroke_fill="#111111")

total = sum(b - a for a, b in cfg["segments"])
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
    "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "19",
    "-pix_fmt", "yuv420p", cfg["out"] + ".video.mp4"], stdin=subprocess.PIPE)
for a, b in cfg["segments"]:
    sc, caps = scenes(a, b), list(captions(a, b))
    for n, f in enumerate(frames(a, b)):
        t = n / FPS
        start, box = next(s for s in reversed(sc) if s[0] <= n)
        canvas = Image.new("RGB", (W, H), "white")
        if box:
            x0, y0, x1, y1 = box
            art = Image.fromarray(np.where(f.min(axis=2, keepdims=True) > 246, 255, f).astype(np.uint8)).crop((max(0, x0 - 20), max(0, y0 - 20), min(SW, x1 + 20), min(SH, y1 + 20)))
            k = min(1040 / art.width, 900 / art.height) * (1 + .012 * min(3, (n - start) / FPS))
            art = art.resize((int(art.width * k), int(art.height * k)), Image.LANCZOS)
            canvas.paste(art, ((W - art.width) // 2, 830 - art.height // 2))
        d = ImageDraw.Draw(canvas)
        for i, line in enumerate(cfg["title"]):
            text(d, 230 + i * 100, line, big, "#FFFFFF" if i == 0 else "#FFD23F")
        for i, g in enumerate(caps):
            until = caps[i + 1][0][0] if i + 1 < len(caps) else b - a
            if g[0][0] <= t < min(until, g[-1][1] + .5):
                text(d, 1390, " ".join(w[2] for w in g).upper(), cap, "#FFD23F")
        enc.stdin.write(canvas.tobytes())
enc.stdin.close()
assert enc.wait() == 0

# audio: same segments, short fades at each join, loudness near YouTube's level
flt = "".join(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,"
              f"afade=t=out:st={b - a - .05}:d=0.05[a{i}];" for i, (a, b) in enumerate(cfg["segments"]))
n = len(cfg["segments"])
flt += "".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1,loudnorm=I=-14:TP=-1.5,aresample=48000[a]"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", cfg["video"], "-i", cfg["out"] + ".video.mp4",
    "-filter_complex", flt, "-map", "1:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac",
    "-b:a", "192k", "-shortest", cfg["out"]], check=True)
import os; os.remove(cfg["out"] + ".video.mp4")
print("done", cfg["out"], round(total, 1), "s")
