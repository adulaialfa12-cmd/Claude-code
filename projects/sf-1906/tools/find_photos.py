"""Find one free-to-use Library of Congress photo per planned shot.

For each shot: search LoC, open candidate items, keep only those whose record
says "No known restrictions", download the first good one into photos/,
and log every credit in credits.json.
Run from the sf-1906 folder:  python3 -I tools/find_photos.py
Safe to re-run: shots already downloaded are skipped.
"""
import json, os, time, urllib.parse, urllib.request

# (first sentence, last sentence, search phrases to try in order)
SHOTS = [
 (0, 0,  ["san francisco panorama 1906 before earthquake", "san francisco skyline 1905"]),
 (1, 2,  ["san francisco earthquake 1906 ruins street", "san francisco earthquake damaged buildings"]),
 (3, 3,  ["san francisco ruins panorama 1906 nob hill", "san francisco earthquake fire panorama"]),
 (4, 5,  ["market street san francisco 1906 crowds before earthquake", "market street san francisco 1905"]),
 (6, 6,  ["san francisco harbor ships ferry building 1906", "san francisco waterfront ships 1900s"]),
 (7, 8,  ["palace hotel san francisco 1906", "san francisco victorian houses 1906"]),
 (9, 9,  ["san francisco earthquake ruins city hall 1906", "san francisco 1906 ruins"]),
 (10, 11, ["san andreas fault 1906 fence offset", "san andreas fault earthquake 1906 fissure"]),
 (12, 15, ["earthquake 1906 fault trace road fissure marin", "san francisco earthquake 1906 ground cracked"]),
 (16, 17, ["1906 earthquake fence displaced fault", "earthquake 1906 california fault rupture"]),
 (18, 19, ["san francisco 1906 earthquake collapsed building", "san francisco earthquake building fallen"]),
 (20, 20, ["san francisco 1906 earthquake brick wall collapsed", "san francisco earthquake wrecked building"]),
 (21, 21, ["san francisco 1906 earthquake street buckled car tracks", "san francisco earthquake street twisted rails"]),
 (22, 23, ["santa rosa earthquake 1906 ruins", "san jose earthquake 1906 ruins"]),
 (24, 25, ["san francisco fire 1906 smoke flames", "san francisco earthquake fire 1906 burning"]),
 (26, 28, ["dennis sullivan fire chief san francisco", "san francisco fire department 1906 engine"]),
 (29, 31, ["san francisco 1906 firemen hose fire", "california hotel bush street san francisco 1906 ruins"]),
 (32, 33, ["san francisco 1906 fire market street burning", "san francisco 1906 fire spreading city"]),
 (34, 36, ["san francisco 1906 refugees trunk street", "san francisco 1906 refugees carrying belongings"]),
 (37, 37, ["san francisco 1906 refugee camp golden gate park", "san francisco 1906 refugees camp tents"]),
 (38, 39, ["san francisco 1906 nob hill ruins burned", "san francisco 1906 burned district panorama"]),
 (40, 42, ["san francisco after earthquake 1906 ruins aerial kite", "san francisco ruins 1906 view from hill"]),
 (43, 46, ["san francisco 1906 ruins streets destroyed", "san francisco 1906 city hall ruins"]),
 (47, 48, ["san francisco 1906 earthquake investigation commission", "earthquake 1906 survey fault geologist"]),
 (49, 50, ["lawson report earthquake 1906", "earthquake 1906 fence broken fault offset road"]),
 (51, 54, ["harry fielding reid geologist", "earthquake 1906 fence offset elastic rebound"]),
 (55, 56, ["san francisco rebuilding 1907 construction", "san francisco 1907 rebuilding after earthquake"]),
 (57, 58, ["san francisco 1908 new buildings rebuilt", "san francisco rebuilt after earthquake 1909"]),
 (59, 59, ["panama-pacific international exposition 1915 tower of jewels", "panama-pacific exposition san francisco 1915"]),
 (60, 61, ["san francisco 1915 skyline", "san francisco ferry building 1910s"]),
 (62, 63, ["san francisco 1906 ruins and rebuilt city", "san francisco earthquake ruins 1906 view"]),
 (64, 65, ["san francisco panorama 1906 ruins", "san francisco earthquake 1906 ruins panorama"]),
]
HDR = {"User-Agent": "history-video-research/1.0"}
os.makedirs("photos", exist_ok=True)

def get(url, binary=False):
    time.sleep(3)  # be gentle: archives block fast downloaders
    req = urllib.request.Request(url, headers=HDR)
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
    return data if binary else json.loads(data)

credits = json.load(open("credits.json")) if os.path.exists("credits.json") else {}
used = {c["pk"] for c in credits.values()}
for n, (a, b, queries) in enumerate(SHOTS):
    key = f"{n:02d}"
    if key in credits:
        continue
    done = False
    for q in queries:
        try:
            res = get("https://www.loc.gov/pictures/search/?fo=json&c=8&q=" + urllib.parse.quote_plus(q))
        except Exception as e:
            print(key, "search failed", q, e); continue
        for r in res.get("results", []):
            pk = r.get("pk")
            if pk in used or not r.get("image", {}).get("full"):
                continue
            try:
                item = get(r["links"]["item"] + "?fo=json")
            except Exception as e:
                print(key, "item failed", pk, e); continue
            blob = json.dumps(item).lower()
            if "no known restrictions" not in blob:
                continue
            fn = f"photos/shot{key}.jpg"
            try:
                open(fn, "wb").write(get(r["image"]["full"], binary=True))
            except Exception as e:
                print(key, "download failed", e); continue
            credits[key] = {"shot": n, "sentences": [a, b], "file": fn, "pk": pk, "title": r["title"],
                            "creator": r.get("creator"), "date": r.get("created_published_date"),
                            "reproduction_number": r.get("reproduction_number"),
                            "source": r["links"]["item"], "query": q,
                            "rights": "No known restrictions on publication (Library of Congress)"}
            used.add(pk); done = True
            print(key, "OK ", r["title"][:70])
            break
        if done:
            break
    if not done:
        print(key, "NO PHOTO FOUND for sentences", a, "-", b)
    json.dump(credits, open("credits.json", "w"), indent=1)
print("finished:", len(credits), "of", len(SHOTS), "shots have photos")
