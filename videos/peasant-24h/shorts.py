"""Cut vertical 9:16 Shorts, with headline and captions, from the finished medieval peasant video.

Usage:  python3 shorts.py VIDEO.mp4 words.json OUTPUT_DIR
words.json is a list of [start_seconds, end_seconds, word] from a speech-to-text tool.
shots.txt (next to this script) gives the time each drawing starts.
Needs ffmpeg and Pillow.
"""
import io
import json
import pathlib
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

video, words_file, out = sys.argv[1:4]
out = pathlib.Path(out)
work = out / "work"
work.mkdir(parents=True, exist_ok=True)
words = json.loads(pathlib.Path(words_file).read_text())
starts = []
for line in (pathlib.Path(__file__).parent / "shots.txt").read_text().splitlines():
    minutes, seconds = line.split("|")[0].split(":")
    starts.append(int(minutes) * 60 + int(seconds))

FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FIXES = {"Shore.": "Schor.", "Harriet,": "heriot,", "merchant.": "merchet.", "villain": "villein"}

# name, headline, list of (start, end) spans in seconds of the long video
SHORTS = [
    ("1-fire", ["YOUR HOUSE", "COULD BURN"], [(122.35, 147.8)]),
    ("2-150-days", ["DID PEASANTS WORK", "LESS THAN YOU?"], [(406.35, 454.4)]),
    ("3-cow", ["THE LORD TAKES", "YOUR BEST COW"], [(476.5, 517.35)]),
    ("4-hue-and-cry", ["HEAR SHOUTING?", "YOU HAVE TO RUN"], [(571.05, 599.45)]),
]

drawings = {}


def drawing(index):
    if index not in drawings:
        png = subprocess.check_output(
            ["ffmpeg", "-v", "error", "-ss", str(starts[index] + 0.5), "-i", video,
             "-frames:v", "1", "-f", "image2pipe", "-c:v", "png", "-"])
        drawings[index] = Image.open(io.BytesIO(png)).convert("RGB").resize((1080, 608))
    return drawings[index]


def centred(draw, lines, y, size, colour):
    font = ImageFont.truetype(FONT, size)
    while max(draw.textlength(t, font=font) for t in lines) > 960:
        size -= 2
        font = ImageFont.truetype(FONT, size)
    for text in lines:
        draw.text((540, y), text, font=font, fill=colour, anchor="ma")
        y += int(size * 1.25)


def chunks(a, b):
    """Caption groups of up to four words, breaking at punctuation."""
    group = []
    for start, end, word in words:
        if start >= a - 0.1 and end <= b + 0.1:
            group.append((start, end, FIXES.get(word, word)))
            if len(group) == 4 or word[-1] in ".?!,":
                yield group
                group = []
    if group:
        yield group


for name, headline, spans in SHORTS:
    frames, offset, captions = [], 0.0, []
    for a, b in spans:
        for group in chunks(a, b):
            captions.append((offset + max(group[0][0] - a, 0), " ".join(w for *_, w in group)))
        offset += b - a
    total = offset

    def source_time(t):
        for a, b in spans:
            if t < b - a:
                return a + t
            t -= b - a
        return spans[-1][1]

    cuts = {0.0, total} | {t for t, _ in captions}
    done = 0.0
    for a, b in spans:
        cuts |= {done + s - a for s in starts if a < s < b}
        done += b - a
        cuts.add(done)
    cuts = sorted(cuts)
    for n, (begin, end) in enumerate(zip(cuts, cuts[1:])):
        if end - begin < 0.001:
            continue
        now = source_time(begin + 0.001)
        index = max(i for i, s in enumerate(starts) if s <= now)
        caption = next((c for t, c in reversed(captions) if t <= begin + 0.001), "")
        frame = Image.new("RGB", (1080, 1920), "white")
        frame.paste(drawing(index), (0, 610))
        draw = ImageDraw.Draw(frame)
        centred(draw, headline, 250, 86, "#b3161b")
        if caption:
            parts = caption.split()
            lines = [caption] if len(caption) <= 20 else [
                " ".join(parts[:len(parts) // 2]), " ".join(parts[len(parts) // 2:])]
            centred(draw, lines, 1270, 66, "black")
        centred(draw, ["Full story: Why We Work"], 1500, 40, "#666666")
        path = work / f"{name}-{n:03d}.png"
        frame.save(path)
        frames.append((path.resolve(), end - begin))
    listing = work / f"{name}.txt"
    listing.write_text("".join(f"file '{p}'\nduration {d:.3f}\n" for p, d in frames)
                       + f"file '{frames[-1][0]}'\n")
    audio = "".join(
        f"[1:a]atrim={a}:{b},asetpts=PTS-STARTPTS,afade=t=in:d=0.03,"
        f"afade=t=out:st={b - a - 0.08:.3f}:d=0.08[a{i}];" for i, (a, b) in enumerate(spans))
    audio += "".join(f"[a{i}]" for i in range(len(spans))) + f"concat=n={len(spans)}:v=0:a=1[a]"
    subprocess.run(
        ["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(listing),
         "-i", video, "-filter_complex", f"[0:v]fps=30,format=yuv420p[v];{audio}",
         "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-crf", "18",
         "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-t", f"{total:.3f}",
         "-movflags", "+faststart", str(out / f"short-{name}.mp4")], check=True)
    print(name, f"{total:.1f}s")
