# Makes captions.srt: the script's exact wording, timed with the Whisper word timestamps.
# Usage (from this folder): python3 make_srt.py
import json, re, difflib

words = json.load(open('words.json'))            # [start, end, word]
script = open('script.txt').read().split()
norm = lambda s: re.sub(r"[^a-z0-9]", "", s.lower())

# Match script words to the heard words so names and spellings come from the script.
heard = [norm(w[2]) for w in words]
want = [norm(w) for w in script]
times = [None] * len(script)
sm = difflib.SequenceMatcher(None, want, heard, autojunk=False)
for tag, a1, a2, b1, b2 in sm.get_opcodes():
    if tag == 'equal':
        for k in range(a2 - a1):
            times[a1 + k] = (words[b1 + k][0], words[b1 + k][1])
    elif b2 > b1:  # different words: spread that stretch of time evenly
        t0, t1 = words[b1][0], words[b2 - 1][1]
        n = a2 - a1
        for k in range(n):
            times[a1 + k] = (t0 + (t1 - t0) * k / n, t0 + (t1 - t0) * (k + 1) / n)
# Words with no match: borrow the neighbour's time.
for i in range(len(times)):
    if times[i] is None:
        prev = times[i - 1] if i else (0.0, 0.0)
        times[i] = (prev[1], prev[1])

MAX_CHARS, MAX_SECS = 42, 4.0
cues, cur = [], []
for i, w in enumerate(script):
    text = ' '.join(script[j] for j in cur + [i])
    if cur and (len(text) > MAX_CHARS or times[i][1] - times[cur[0]][0] > MAX_SECS):
        cues.append(cur); cur = []
    cur.append(i)
    if w[-1] in '.?!' or (w[-1] in ',;:' and len(' '.join(script[j] for j in cur)) > 25):
        cues.append(cur); cur = []
if cur:
    cues.append(cur)
# Fold a one-word leftover (e.g. "video.") into the caption before it.
merged = []
for c in cues:
    if merged and len(c) == 1 and script[merged[-1][-1]][-1] not in '.?!' \
            and len(' '.join(script[j] for j in merged[-1] + c)) <= 50:
        merged[-1] = merged[-1] + c
    else:
        merged.append(c)
cues = merged

def ts(t):
    ms = int(round(t * 1000))
    return f"{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}"

with open('captions.srt', 'w') as f:
    for n, c in enumerate(cues, 1):
        start = times[c[0]][0]
        end = times[c[-1]][1]
        if n < len(cues):
            end = min(max(end, start + 0.8), times[cues[n][0]][0])
        f.write(f"{n}\n{ts(start)} --> {ts(end)}\n{' '.join(script[j] for j in c)}\n\n")
matched = sum(b.size for b in sm.get_matching_blocks())
print(f"{len(cues)} captions, {matched}/{len(script)} script words matched to audio")
