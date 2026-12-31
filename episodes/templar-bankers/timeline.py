# Times each picture to the spoken words and writes timeline.json.
import json, re, difflib, sys
segs = json.load(open("script_timestamps.json"))
norm = lambda t: re.sub(r"[^a-z0-9 ]", "", t.lower().replace("-", " ")).split()
words = [(s, x) for s, e, w in json.load(open(sys.argv[1])) for x in norm(w)]
script = [(i, x) for i, (t, s) in enumerate(segs) for x in norm(s)]
start = {}
m = difflib.SequenceMatcher(None, [x for _, x in script], [x for _, x in words], autojunk=False)
for a, b, n in m.get_matching_blocks():
    for k in range(n):
        i = script[a + k][0]
        # only trust a match on the first three words of a line
        if i not in start and a + k - [j for j, _ in script].index(i) < 3:
            start[i] = words[b + k][0]
times = [start.get(i, t) for i, (t, s) in enumerate(segs)]
diff = [abs(times[i] - segs[i][0]) for i in start]
print("matched", len(start), "of", len(segs), "| largest gap %.1f s" % max(diff))
tl = [[0 if i == 0 else round(times[i] - 0.1, 2), "%02d-%02d.jpg" % divmod(t, 60)] for i, (t, s) in enumerate(segs)]
assert all(a[0] < b[0] for a, b in zip(tl, tl[1:])), "times out of order"
json.dump(tl, open("timeline.json", "w"))
