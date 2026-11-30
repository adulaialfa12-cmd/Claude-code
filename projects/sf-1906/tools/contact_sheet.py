"""Make contact_sheet.jpg: every downloaded photo with its shot number and title.
Run from the sf-1906 folder:  python3 -I tools/contact_sheet.py
"""
import json, textwrap
from PIL import Image, ImageDraw
c = json.load(open("credits.json"))
items = sorted(c.values(), key=lambda x: x["shot"])
W, H, cols = 400, 300, 4
rows = (len(items) + cols - 1) // cols
sheet = Image.new("RGB", (cols * W, rows * (H + 70)), "white")
d = ImageDraw.Draw(sheet)
for i, it in enumerate(items):
    x, y = (i % cols) * W, (i // cols) * (H + 70)
    im = Image.open(it["file"]).convert("RGB"); im.thumbnail((W - 10, H - 10))
    sheet.paste(im, (x + 5, y + 5))
    label = f'#{it["shot"]} s{it["sentences"][0]}-{it["sentences"][1]} {it["title"]}'
    d.multiline_text((x + 5, y + H), "\n".join(textwrap.wrap(label, 58)[:4]), fill="black")
sheet.save("contact_sheet.jpg", quality=85)
print(len(items), "photos ->", "contact_sheet.jpg", sheet.size)
