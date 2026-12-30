# Downloads each finished picture and saves it as images/MM-SS.jpg
import glob, json, re, subprocess, os
prompts = json.load(open("image_prompts.json"))
text = "".join(open(f, errors="ignore").read() for f in glob.glob("/root/.claude/projects/-home-user-Claude-code/*.jsonl"))
text = text.replace('\\"', '"')
found = {}
for m in re.finditer(r'"index":(\d+),"job_id":"[0-9a-f-]{36}","status":"completed"[^}]*?"result_url":"(https://[^"\\]+\.png)"', text):
    found[int(m.group(1))] = m.group(2)
urls = {p["file"]: found[p["index"]] for p in prompts if p["index"] in found}
json.dump(urls, open("image_urls.json", "w"), indent=1)
print("urls", len(urls), "missing", [p["time"] for p in prompts if p["index"] not in found])
for name, url in urls.items():
    dst = "images/" + name
    if not os.path.exists(dst):
        subprocess.run(["curl", "-sSf", "--retry", "3", url, "-o", "/tmp/claude-0/s/136831366931/scratchpad/one.png"], check=True)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", "/tmp/claude-0/s/136831366931/scratchpad/one.png", "-vf", "scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:white", "-q:v", "3", dst], check=True)
print("saved", len(os.listdir("images")))
