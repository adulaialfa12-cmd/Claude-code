# Downloads the pictures listed in image_urls.json into images/, named by timestamp (MM-SS.jpg).
import json, os, subprocess, tempfile
os.makedirs("images", exist_ok=True)
segs = json.load(open("script_timestamps.json"))
tmp = tempfile.mktemp(suffix=".png")
for i, url in json.load(open("image_urls.json")).items():
    name = "images/%02d-%02d.jpg" % divmod(segs[int(i)][0], 60)
    subprocess.run(["curl", "-sSf", "--retry", "3", url, "-o", tmp], check=True)
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", tmp, "-vf",
        "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:white",
        "-q:v", "3", name], check=True)
