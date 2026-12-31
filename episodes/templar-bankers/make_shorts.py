# Cuts 4 vertical Shorts (1080x1920, with captions) from templar-bankers.mp4.
# Run from this folder:  python3 make_shorts.py      (needs ffmpeg)
import difflib, json, os, re, subprocess

SHORTS = [  # file name, headline, parts of the long video as (start, end) in seconds
    ("1-hatchet", "THE MONK WHO SAID\\NNO TO A KING", [(0, 25.25), (488.0, 531.9)]),
    ("2-prince", "A PRINCE ROBBED\\NTHE SAFEST VAULT", [(413.7, "prince.")]),
    ("3-friday13", "FRIDAY THE 13TH:\\NTHE TEMPLARS FALL", [(593.5, 656.3)]),
    ("4-check", "DID THE TEMPLARS\\NINVENT THE CHECK?", [(248.6, 304.0)]),
]

# captions use the script's spelling with the voiceover's timing
script = (open("part1.txt").read() + " " + open("part2.txt").read()).split()
heard = json.load(open("words.json"))
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
times = [None] * len(script)
for a, b, n in difflib.SequenceMatcher(None, [norm(w) for w in script],
        [norm(w[2]) for w in heard], autojunk=False).get_matching_blocks():
    for k in range(n):
        times[a + k] = heard[b + k][:2]
for i, t in enumerate(times):  # words spelled differently sit between their neighbours
    if t is None:
        before = times[i - 1][1] if i else 0
        after = next((x[0] for x in times[i + 1:] if x), before + 0.3)
        times[i] = [before, min(after, before + 0.6)]

clock = lambda s: "%d:%02d:%05.2f" % (s // 3600, s % 3600 // 60, s % 60)
HEAD = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Title,Inter Display,82,&H000000CC,&H000000CC,&H00FFFFFF,&H00000000,1,0,0,0,100,100,0,0,1,0,0,8,40,40,300,1
Style: Words,Inter Display,78,&H00111111,&H00111111,&H00FFFFFF,&H00000000,1,0,0,0,100,100,0,0,1,4,0,8,90,90,1340,1
Style: End,Inter Display,50,&H00663300,&H00663300,&H00FFFFFF,&H00000000,1,0,0,0,100,100,0,0,1,0,0,8,40,40,1580,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""

os.makedirs("shorts", exist_ok=True)
for name, title, parts in SHORTS:
    parts = [(s, next(times[i][1] + 0.35 for i, w in enumerate(script)
              if w == e and times[i][0] > s) if isinstance(e, str) else e) for s, e in parts]
    lines, offset = [], 0.0
    for start, end in parts:
        group = []
        picked = [(w, t) for w, t in zip(script, times) if start - 0.1 <= t[0] and (t[0] + t[1]) / 2 < end]
        for n, (w, t) in enumerate(picked):
            group.append((w, t))
            if len(group) == 4 or w[-1] in ".?!,:" or n == len(picked) - 1:
                a = offset + group[0][1][0] - start
                b = offset + (picked[n + 1][1][0] if n + 1 < len(picked) else end) - start
                lines.append(("Words", a, b, " ".join(x for x, _ in group)))
                group = []
        offset += end - start
    lines += [("Title", 0, offset, title), ("End", offset - 4, offset, "Full story on Why We Work")]
    with open("shorts/captions.ass", "w") as f:
        f.write(HEAD + "".join(f"Dialogue: 0,{clock(max(0,a))},{clock(b)},{s},,0,0,0,,{t}\n" for s, a, b, t in lines))
    graph = "".join(f"[0:v]trim={s}:{e},setpts=PTS-STARTPTS[v{i}];[0:a]atrim={s}:{e},asetpts=PTS-STARTPTS,"
                    f"afade=t=in:d=0.05,afade=t=out:st={e-s-0.08}:d=0.08[a{i}];" for i, (s, e) in enumerate(parts))
    graph += "".join(f"[v{i}][a{i}]" for i in range(len(parts)))
    graph += (f"concat=n={len(parts)}:v=1:a=1[v][a];[v]scale=1080:-2,pad=1080:1920:0:(oh-ih)/2:white,"
              "ass=shorts/captions.ass,format=yuv420p[out]")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "templar-bankers.mp4", "-filter_complex", graph,
        "-map", "[out]", "-map", "[a]", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-r", "30",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"shorts/{name}.mp4"], check=True)
    print(name, "%.1f s" % offset, "| starts:", lines[0][3], "| ends:", [l for l in lines if l[0] == "Words"][-1][3])
os.remove("shorts/captions.ass")
