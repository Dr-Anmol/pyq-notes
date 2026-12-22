#!/usr/bin/env python3
"""Photo library for the PYQ PDFs: find, download and credit Wikimedia images.

Commands
  python tools/photos.py article "Digoxin" ["Phenytoin" ...]   list images used in Wikipedia articles (best source)
  python tools/photos.py category "Breast cancer" ["Emphysema" ...]   list a Commons category (best for specimens) and its subcategories
  python tools/photos.py search "phenytoin gingival"            full-text search on Commons (weaker)
  python tools/photos.py get KEY "File:Exact title.jpg" [WIDTH] [--tags a,b] [--desc "what it shows"]
  python tools/photos.py batch FILE.tsv     one "KEY<TAB>File:Title<TAB>width<TAB>tags<TAB>desc" per line
  python tools/photos.py sheet KEY [KEY ...] -o sheet.png       contact sheet to check images by eye
  python tools/photos.py find WORD                              search the library by key, tag or description
Wikimedia rate-limits (HTTP 429). This script names itself (needed for the faster 200-a-minute lane), waits exactly
as long as Wikimedia asks, and keeps trying for up to 10 minutes per request. So: run it with a long time limit, never
kill it early, never run two copies at once. "NOT CHECKED" means Wikimedia did not answer: it does NOT mean there is
no photo. Try again later, and add the photo to library/photo-wishlist.tsv so it is not forgotten.
Hosts needed: commons.wikimedia.org, en.wikipedia.org, upload.wikimedia.org.
"""
import html, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(ROOT, "library")
PHOTOS = os.path.join(LIB, "photos")
DB = os.path.join(LIB, "photos.yaml")
UA = {"User-Agent": "pyq-notes-photo-tool/2.0 (https://github.com/Dr-Anmol/pyq-notes) python-urllib"}  # name + contact link: required by Wikimedia
PATIENCE = 600  # seconds to keep trying one request
SKIP = re.compile(r"(logo|icon|symbol|ambox|question.book|edit-clear|wiki letter|split-arrows|padlock|lock-|star of life|who rod|oojs|wiktionary|commons-logo|disambig|x mark|yes check|ghs-pictogram|people icon|global thinking)", re.I)


class NotChecked(Exception):
    """Wikimedia never answered, so we do not know whether the photo exists."""


def fetch(url, binary=False):
    t0, why = time.time(), ""
    while time.time() - t0 < PATIENCE:
        wait = 15
        try:
            data = urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read()
            if binary:
                return data
            d = json.loads(data)
            if "error" not in d:
                return d
            why = d["error"].get("code", "error")  # e.g. cirrussearch-too-busy-error comes back as a normal page
            if not re.search("busy|maxlag|ratelimit|readonly|timeout|internal", why):
                raise RuntimeError(f"Wikimedia error: {d['error'].get('info', why)}")
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504):
                raise
            why = f"HTTP {e.code}"
            ra = e.headers.get("Retry-After") or ""
            wait = min(int(ra), 120) + 2 if ra.isdigit() else 15
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            why = str(e)
        print(f"   ... {why}, waiting {wait}s (as asked)", file=sys.stderr, flush=True)
        time.sleep(wait)
    raise NotChecked(f"no answer in {PATIENCE // 60} min ({why})")


def api(host, **p):
    p.update(format="json")
    return fetch(f"https://{host}/w/api.php?" + urllib.parse.urlencode(p))


def clean(m, k):
    return re.sub(r"<[^>]+>", "", html.unescape(m.get(k, {}).get("value", ""))).strip().replace("\n", " ")


def show(d):
    if not d.get("query", {}).get("pages"):
        print("   (Wikimedia answered: nothing found)")
    for p in sorted(d.get("query", {}).get("pages", {}).values(), key=lambda x: x.get("index", 0)):
        if "imageinfo" not in p or SKIP.search(p["title"]) or p["title"].lower().endswith((".webm", ".ogv", ".pdf")):
            continue
        ii = p["imageinfo"][0]
        m = ii.get("extmetadata", {})
        print(f' - {p["title"]}  [{ii.get("width")}x{ii.get("height")}] {clean(m, "LicenseShortName")} | {clean(m, "Artist")[:50]}')
        print("     " + clean(m, "ImageDescription")[:160])


def load():
    return yaml.safe_load(open(DB)) or {} if os.path.exists(DB) else {}


def get(key, title, width=800, tags=None, desc=""):
    db = load()
    if key in db and any(f.startswith(key + ".") for f in os.listdir(PHOTOS)):
        print("have", key)
        return
    d = api("commons.wikimedia.org", action="query", titles=title, prop="imageinfo", iiprop="url|extmetadata|size")
    p = list(d["query"]["pages"].values())[0]
    if "imageinfo" not in p:
        print("MISSING", title)
        return
    ii = p["imageinfo"][0]
    # Wikimedia now refuses (429) originals and odd thumbnail sizes: take the largest
    # standard thumbnail width below both the wanted width and the original width.
    orig = ii.get("width") or 0
    std = [w for w in (1280, 960, 500, 330, 250, 120) if w <= max(width, 330) and (w < orig or ii["url"].split("?")[0].lower().endswith(".svg"))]
    url = ii["url"].split("?")[0]
    name = url.rsplit("/", 1)[1]
    low = name.lower()
    if not std or (std[0] < 330 and not low.endswith(".svg")):
        raise RuntimeError(f"only {orig} px wide, and Wikimedia refuses small originals: choose another photo")
    if std:
        pre, post = ("lossy-page1-", ".jpg") if low.endswith((".tif", ".tiff")) else ("", ".png" if low.endswith(".svg") else "")
        url = url.replace("/wikipedia/commons/", "/wikipedia/commons/thumb/", 1) + f"/{pre}{std[0]}px-{name}{post}"
    data = fetch(url, binary=True)
    ext = os.path.splitext(url)[1].lower()
    ext = ".jpg" if ext in (".jpeg", ".tif", ".tiff") and data[:3] == b"\xff\xd8\xff" else (".png" if data[:4] == b"\x89PNG" else ext)
    for f in os.listdir(PHOTOS):
        if f.startswith(key + "."):
            os.remove(os.path.join(PHOTOS, f))
    open(os.path.join(PHOTOS, key + ext), "wb").write(data)
    m = ii.get("extmetadata", {})
    db[key] = {"file": title, "author": clean(m, "Artist")[:80], "license": clean(m, "LicenseShortName"),
               "desc": desc or clean(m, "ImageDescription")[:120], "tags": tags or []}
    with open(DB, "w") as fh:
        fh.write("# Photo library. key -> Wikimedia Commons file, credit and what it shows.\n")
        for k in sorted(db):
            fh.write(f"{k}: {json.dumps(db[k], ensure_ascii=False)}\n")
    print("ok", key, len(data), "bytes")
    time.sleep(2)


def main(a):
    cmd = a[0] if a else "-h"
    if cmd == "article":
        for t in a[1:]:
            print("###", t, flush=True)
            show(api("en.wikipedia.org", action="query", titles=t, generator="images", gimlimit=50, prop="imageinfo", iiprop="size|extmetadata", redirects=1))
            time.sleep(1)
    elif cmd == "category":
        for c in a[1:]:
            print("### Category:" + c, flush=True)
            show(api("commons.wikimedia.org", action="query", generator="categorymembers", gcmtitle="Category:" + c, gcmtype="file", gcmlimit=100, prop="imageinfo", iiprop="size|extmetadata"))
            sub = api("commons.wikimedia.org", action="query", list="categorymembers", cmtitle="Category:" + c, cmtype="subcat", cmlimit=100)
            print("   subcategories: " + " | ".join(x["title"][9:] for x in sub["query"]["categorymembers"]))
            time.sleep(1)
    elif cmd == "search":
        for q in a[1:]:
            print("###", q, flush=True)
            show(api("commons.wikimedia.org", action="query", generator="search", gsrsearch=q, gsrnamespace=6, gsrlimit=20, prop="imageinfo", iiprop="size|extmetadata"))
            time.sleep(1)
    elif cmd == "get":
        tags, desc, rest = [], "", []
        i = 1
        while i < len(a):
            if a[i] == "--tags": tags = a[i + 1].split(","); i += 2
            elif a[i] == "--desc": desc = a[i + 1]; i += 2
            else: rest.append(a[i]); i += 1
        get(rest[0], rest[1], int(rest[2]) if len(rest) > 2 else 800, tags, desc)
    elif cmd == "batch":
        failed = []
        for line in open(a[1]):
            if line.strip() and not line.startswith("#"):
                f = (line.rstrip("\n").split("\t") + ["", "", "", ""])[:5]
                try:  # one bad file must not stop the rest
                    get(f[0], f[1], int(f[2] or 800), [t for t in f[3].split(",") if t], f[4])
                except (NotChecked, RuntimeError, urllib.error.HTTPError) as e:
                    failed.append(f[0]); print("FAILED", f[0], f[1], "|", e)
        if failed:
            sys.exit(f"STILL MISSING {len(failed)}: {', '.join(failed)}. Run the same batch again, or add them to library/photo-wishlist.tsv")
    elif cmd == "sheet":
        from PIL import Image, ImageDraw
        out = a[a.index("-o") + 1] if "-o" in a else "sheet.png"
        keys = [k for k in a[1:] if k != "-o" and k != out]
        W = 300; ims = []
        for k in keys:
            f = next(f for f in os.listdir(PHOTOS) if f.startswith(k + "."))
            im = Image.open(os.path.join(PHOTOS, f)); im = im.convert("RGBA")
            bg = Image.new("RGBA", im.size, "white"); bg.alpha_composite(im); im = bg.convert("RGB")
            im.thumbnail((W, W)); ims.append((k, im))
        cols = 4; rows = (len(ims) + cols - 1) // cols
        S = Image.new("RGB", (cols * W, rows * (W + 20)), "white"); d = ImageDraw.Draw(S)
        for i, (k, im) in enumerate(ims):
            x, y = (i % cols) * W, (i // cols) * (W + 20); S.paste(im, (x, y)); d.text((x + 4, y + W + 4), k, fill="black")
        S.save(out); print("wrote", out)
    elif cmd == "find":
        w = a[1].lower()
        for k, v in load().items():
            if w in (k + " " + " ".join(v.get("tags", [])) + " " + v.get("desc", "")).lower():
                print(f"{k}: {v.get('desc','')}  [{', '.join(v.get('tags', []))}]")
    else:
        print(__doc__)


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except NotChecked as e:
        sys.exit(f"NOT CHECKED: {e}. This does not mean there is no photo: run it again later.")
