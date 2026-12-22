# Re-downloads the images listed in urls.json and makes the JPG copies.
# Run inside this folder: python3 fetch.py   (needs curl and Pillow)
import json, os, subprocess
from PIL import Image
os.makedirs('raw', exist_ok=True); os.makedirs('frames', exist_ok=True)
urls = json.load(open('urls.json'))
for i, p in enumerate(json.load(open('prompts.json'))):
    name = f"{i:03d}_{p['t'].replace(':', '-')}"
    png = f"raw/{name}.png"
    if p['t'] not in urls:
        print('no image yet for', p['t']); continue
    if not os.path.exists(png):
        subprocess.run(['curl', '-fsS', '-o', png, urls[p['t']]], check=True)
    Image.open(png).convert('RGB').save(f"frames/{name}.jpg", quality=90)
