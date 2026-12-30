import json, pathlib
STYLE = ("A horizontal 16:9 widescreen composition of an intentionally bad, amateur MS Paint drawing. Simple childish stick-man drawing style, "
 "wobbly hand-drawn thick uneven black outlines, flat colors only, completely white background, mostly empty space, centered composition. "
 "Extremely basic facial expressions, dot eyes, simple stick figure humans with round heads and line bodies. Drawn with basic shapes like squares and circles. "
 "Zero shading, zero 3D elements, zero cinematic lighting. Keep everything fully inside the frame with margin. "
 "Any handwritten text must be exactly the quoted words, spelled correctly; no other text. Scene: ")
out = []
for i, line in enumerate(pathlib.Path('scenes.txt').read_text().strip().split('\n'), 1):
    t, scene = line.split('|', 1)
    out.append({"n": i, "time": t, "file": f"{i:03d}_{t.replace(':','m')}s.png", "scene": scene,
                "request": {"index": i, "params": {"model": "auto", "use_case": "illustration", "aspect_ratio": "16:9", "resolution": "1k", "prompt": STYLE + scene}}})
pathlib.Path('prompts.json').write_text(json.dumps(out, indent=1))
for b in range(0, len(out), 12):
    pathlib.Path(f'batch{b//12+1:02d}.json').write_text(json.dumps({"requests": [o["request"] for o in out[b:b+12]]}))
print(len(out), len(range(0, len(out), 12)))
