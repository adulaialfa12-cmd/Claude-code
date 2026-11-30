"""Second pass at the Library of Congress for the shots that found no photo.

Broader search phrases, 20 results each, and a title keyword check so the
picture still matches the line. Same rule as before: rights must say
"No known restrictions". Updates credits.json and photos/. Safe to re-run.
Run from the sf-1906 folder:  python3 -u -I tools/find_loc_more.py
"""
import json, os, re, time, urllib.parse, urllib.request

# shot -> (search phrases, title words of which at least one must appear)
PLAN = {
 "00": (["san francisco panorama 1906", "san francisco from the bay", "san francisco view 1905"], ["panorama", "view", "san francisco"]),
 "04": (["san francisco harbor", "ferry building san francisco", "san francisco waterfront wharf"], ["harbor", "ferry", "wharf", "ship", "waterfront", "bay"]),
 "05": (["palace hotel san francisco ruins", "palace hotel 1906"], ["palace"]),
 "07": (["san andreas fault earthquake 1906", "earthquake 1906 fault"], ["fault", "rift", "fence", "offset"]),
 "08": (["earthquake fissure 1906", "earthquake 1906 road crack", "earthquake 1906 ground cracked"], ["fissure", "crack", "rift", "fault", "road"]),
 "09": (["earthquake 1906 fence shifted", "earthquake 1906 fence", "earthquake 1906 displacement"], ["fence", "shift", "offset", "displac", "fault"]),
 "15": (["san francisco 1906 fire engine", "firemen san francisco 1906", "fire department earthquake 1906"], ["fire", "engine", "hose"]),
 "16": (["san francisco fire 1906", "burning san francisco 1906", "san francisco earthquake fire"], ["fire", "burning", "flame", "smoke", "blaze"]),
 "17": (["san francisco 1906 flames", "san francisco 1906 burning buildings", "fire sweeping san francisco"], ["fire", "burning", "flame", "smoke", "blaze"]),
 "18": (["refugees san francisco 1906", "san francisco refugees trunk", "san francisco 1906 homeless"], ["refugee", "trunk", "homeless", "fleeing"]),
 "23": (["earthquake commission 1906", "earthquake investigation 1906", "geologist earthquake 1906"], ["commission", "geolog", "investigat", "survey"]),
 "24": (["lawson geologist", "seismograph earthquake", "earthquake report 1908"], ["lawson", "seismo", "report", "geolog"]),
 "25": (["harry fielding reid", "reid geologist johns hopkins", "seismograph earthquake instrument"], ["reid", "seismo", "geolog"]),
 "26": (["san francisco rebuilding", "san francisco reconstruction 1907", "san francisco new buildings 1907"], ["rebuil", "reconstruct", "construction", "new "]),
 "27": (["san francisco rebuilt 1909", "san francisco 1910 downtown", "san francisco after rebuilding"], ["rebuil", "reconstruct", "construction", "new ", "san francisco"]),
}
HDR = {"User-Agent": "history-video-research/1.0"}
RANGES = [(int(a), int(b)) for a, b in re.findall(r"^ \((\d+), (\d+),", open("tools/find_photos.py").read(), re.M)]

def get(url, binary=False):
    time.sleep(3)
    with urllib.request.urlopen(urllib.request.Request(url, headers=HDR), timeout=60) as r:
        d = r.read()
    return d if binary else json.loads(d)

credits = json.load(open("credits.json"))
used = {c["pk"] for c in credits.values()}
for key, (queries, words) in PLAN.items():
    if key in credits and "rejected" not in credits[key]:
        continue
    done = False
    for q in queries:
        try:
            res = get("https://www.loc.gov/pictures/search/?fo=json&c=20&q=" + urllib.parse.quote_plus(q))
        except Exception as e:
            print(key, "search failed", q, e, flush=True); continue
        for r in res.get("results", []):
            pk, title = r.get("pk"), r.get("title", "")
            if pk in used or not r.get("image", {}).get("full"):
                continue
            if not any(w in title.lower() for w in words):
                continue
            try:
                item = get(r["links"]["item"] + "?fo=json")
            except Exception as e:
                continue
            if "no known restrictions" not in json.dumps(item).lower():
                continue
            fn = f"photos/shot{key}.jpg"
            try:
                open(fn, "wb").write(get(r["image"]["full"], binary=True))
            except Exception as e:
                print(key, "download failed", e, flush=True); continue
            credits[key] = {"shot": int(key), "sentences": list(RANGES[int(key)]), "file": fn, "pk": pk,
                            "title": title, "creator": r.get("creator"), "date": r.get("created_published_date"),
                            "reproduction_number": r.get("reproduction_number"), "source": r["links"]["item"],
                            "query": q, "rights": "No known restrictions on publication (Library of Congress)"}
            used.add(pk); done = True
            print(key, "OK ", title[:80], flush=True)
            break
        if done:
            break
    if not done:
        print(key, "still none", flush=True)
    json.dump(credits, open("credits.json", "w"), indent=1)
print("done:", sum(1 for c in credits.values() if "rejected" not in c), "usable photos", flush=True)
