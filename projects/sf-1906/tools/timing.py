"""Time every script sentence using ElevenLabs word timestamps.

Needs words.json (word list from the transcript) next to script.md.
Each sentence gets start/end seconds; writes timing.json.
Run from the sf-1906 folder:  python3 -I tools/timing.py
"""
import json

raw = json.load(open("words.json", encoding="utf-8"))
words = [w for w in (raw["words"] if isinstance(raw, dict) else raw) if w.get("type", "word") == "word"]

sentences, section = [], None
for ln in open("script.md", encoding="utf-8").read().splitlines():
    if ln.startswith("## "):
        section = ln[3:]
    elif ln.strip() and not ln.startswith(("#", "Format", "Status", "Each", "Numbers")):
        sentences.append({"section": section, "text": ln.strip()})

# Sentence k gets the next len(text.split()) words
i = 0
for s in sentences:
    n = len(s["text"].split())
    chunk = words[i:i + n]
    s["start"], s["end"] = chunk[0]["start"], chunk[-1]["end"]
    i += n
assert i == len(words), f"word mismatch: script {i} vs transcript {len(words)}"

# Each picture stays up until the next sentence starts (no gaps in the video)
for a, b in zip(sentences, sentences[1:]):
    a["show_until"] = b["start"]
sentences[0]["start"] = 0.0
sentences[-1]["show_until"] = round(sentences[-1]["end"] + 1.5, 2)
json.dump(sentences, open("timing.json", "w"), indent=1)
print(f"{len(sentences)} sentences, last ends {sentences[-1]['end']:.1f}s")
