"""Fill missing/rejected shots with public-domain photos from Wikimedia Commons.

Only accepts files whose license says public domain or CC0, and whose title,
description or date mentions a year between 1850 and 1960.
Updates credits.json and photos/. Safe to re-run.
Run from the sf-1906 folder:  python3 -u -I tools/find_commons.py
"""
import json, os, re, time, urllib.error, urllib.parse, urllib.request, html

QUERIES = {
 "00": ["San Francisco panorama 1906 before earthquake", "San Francisco skyline 1905 Ferry Building"],
 "04": ["San Francisco waterfront ships 1906", "San Francisco harbor ships 1900s"],
 "05": ["Palace Hotel San Francisco 1906", "Palace Hotel San Francisco 1900s"],
 "07": ["San Andreas Fault 1906 fence offset", "1906 earthquake fence displaced fault"],
 "08": ["1906 earthquake fault trace Point Reyes", "1906 San Francisco earthquake fissure ground"],
 "09": ["1906 earthquake Marin County fault road offset", "San Andreas fault 1906 rupture road"],
 "12": ["1906 earthquake street car tracks twisted San Francisco", "1906 San Francisco earthquake street damage"],
 "15": ["San Francisco 1906 firemen fire engine", "San Francisco fire department 1906 horse engine"],
 "16": ["San Francisco 1906 fire Market Street burning", "San Francisco 1906 fire flames smoke"],
 "17": ["San Francisco 1906 fire spreading burning buildings", "San Francisco 1906 fire Call Building"],
 "18": ["San Francisco 1906 refugees carrying trunk", "San Francisco 1906 refugees street belongings"],
 "23": ["State Earthquake Investigation Commission 1906", "Andrew Lawson geologist 1906"],
 "24": ["1906 earthquake investigation fault survey", "Andrew Lawson earthquake report 1908"],
 "25": ["Harry Fielding Reid", "Harry Fielding Reid geophysicist"],
 "26": ["San Francisco rebuilding 1907 construction", "San Francisco 1908 rebuilding after earthquake"],
 "27": ["San Francisco 1909 rebuilt Market Street", "San Francisco 1910 new buildings downtown"],
}
HDR = {"User-Agent": "history-video-research/1.0 (educational documentary project)"}
YEAR = re.compile(r"\b(18[5-9]\d|19[0-5]\d)\b")

def get(url, binary=False):
    """Slow and polite: 12 s between requests, wait 60 s and retry on HTTP 429."""
    for attempt in range(4):
        time.sleep(12)
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=HDR), timeout=60) as r:
                d = r.read()
            return d if binary else json.loads(d)
        except urllib.error.HTTPError as e:
            if e.code != 429 or attempt == 3:
                raise
            print("  429, waiting 60 s ...", urllib.parse.urlparse(url).netloc, flush=True)
            time.sleep(60)

def strip(s): return re.sub(r"<[^>]+>", "", html.unescape(s or "")).strip()

credits = json.load(open("credits.json"))
used = {c["pk"] for c in credits.values()}
for key, qs in QUERIES.items():
    if key in credits and "rejected" not in credits[key]:
        continue
    found = False
    for q in qs:
        url = ("https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search"
               "&gsrnamespace=6&gsrlimit=15&prop=imageinfo&iiprop=url|extmetadata|size|mime"
               "&iiurlwidth=1600&gsrsearch=" + urllib.parse.quote_plus(q))
        try:
            pages = get(url).get("query", {}).get("pages", {})
        except Exception as e:
            print(key, "search failed", e); continue
        for p in sorted(pages.values(), key=lambda p: p.get("index", 99)):
            ii = (p.get("imageinfo") or [{}])[0]
            md = ii.get("extmetadata", {})
            lic = md.get("LicenseShortName", {}).get("value", "")
            if ii.get("mime") not in ("image/jpeg", "image/png", "image/tiff") or p["title"] in used:
                continue
            if not re.search(r"public domain|^pd|cc0", lic, re.I):
                continue
            text = " ".join([p["title"], strip(md.get("ImageDescription", {}).get("value")),
                             strip(md.get("DateTimeOriginal", {}).get("value"))])
            if not YEAR.search(text) or ii.get("width", 0) < 800:
                continue
            fn = f"photos/shot{key}.jpg"
            try:
                data = get(ii["thumburl"], binary=True)
            except Exception as e:
                print(key, "download failed", e); continue
            open(fn, "wb").write(data)
            credits[key] = {"shot": int(key), "sentences": credits.get(key, {}).get("sentences", []),
                "file": fn, "pk": p["title"], "title": strip(md.get("ObjectName", {}).get("value")) or p["title"],
                "creator": strip(md.get("Artist", {}).get("value")), "date": strip(md.get("DateTimeOriginal", {}).get("value")),
                "reproduction_number": None, "source": ii["descriptionurl"], "query": q,
                "rights": f"{lic} (Wikimedia Commons)"}
            used.add(p["title"]); found = True
            print(key, "OK ", p["title"][:80], "|", lic)
            break
        if found: break
    if not found:
        print(key, "still none")
    json.dump(credits, open("credits.json", "w"), indent=1)
print("done:", sum(1 for c in credits.values() if "rejected" not in c), "usable photos")
