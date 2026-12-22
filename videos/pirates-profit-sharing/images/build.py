# Turns scenes.txt into prompts.json. Run inside this folder: python3 build.py
import json
STYLE = ("A horizontal 16:9 widescreen composition of an intentionally bad, amateur MS Paint drawing. "
         "Childish stick-man drawing style, wobbly hand-drawn thick uneven black outlines, flat colors only, "
         "completely white background, mostly empty space, centered composition with wide margins. "
         "Stick figure humans with round heads, line bodies and dot eyes. Basic shapes. No shading, not 3D. "
         "Draw only the people and objects named in the scene. ")
out = []
for i, line in enumerate(open('scenes.txt').read().splitlines()):
    t, scene = line.split('|', 1)
    end = " Only the quoted words as handwritten text." if '"' in scene else " No text."
    out.append({"i": i, "t": t, "prompt": STYLE + "Scene: " + scene + end})
json.dump(out, open('prompts.json', 'w'), indent=1)
print(len(out))
