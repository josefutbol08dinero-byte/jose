import time, json, re, sys, urllib.parse, urllib.request, pathlib, html
def get(req, tries=6):
    for n in range(tries):
        try:
            return urllib.request.urlopen(req, timeout=90).read()
        except urllib.error.HTTPError as e:
            if e.code != 429 or n == tries-1: raise
            time.sleep(15*(n+1))
UA = {"User-Agent": "CanalDocumentalesBot/0.1 (educational sample)"}
API = "https://commons.wikimedia.org/w/api.php"
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
wanted = json.loads(sys.argv[2])   # list of exact "File:..." titles
q = urllib.parse.urlencode({"action":"query","format":"json","titles":"|".join(wanted),
    "prop":"imageinfo","iiprop":"url|size|extmetadata","iiurlwidth":2400})
d = json.loads(get(urllib.request.Request(f"{API}?{q}", headers=UA)))
credits = []
for i, t in enumerate(wanted):
    p = next(p for p in d["query"]["pages"].values() if p["title"] == t)
    ii = p["imageinfo"][0]; m = ii["extmetadata"]
    artist = html.unescape(re.sub(r"<[^>]+>", "", m.get("Artist", {}).get("value", "Autor desconocido"))).strip()
    lic = m.get("LicenseShortName", {}).get("value", "?")
    dest = out / f"foto{i+1}.jpg"
    req = urllib.request.Request(ii["thumburl"].replace("//thumb.wikimedia.org/","//upload.wikimedia.org/").split("?")[0], headers=UA)
    dest.write_bytes(get(req)); time.sleep(3)
    credits.append({"file": dest.name, "title": t, "artist": artist, "license": lic, "url": ii["descriptionurl"]})
    print(dest.name, lic, "|", artist[:40], "|", t[:60])
(out / "credits.json").write_text(json.dumps(credits, ensure_ascii=False, indent=2))
