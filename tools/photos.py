#!/usr/bin/env python3
"""Photo library for the PYQ PDFs: find, download and credit free photos from three sources.

EVERY photo note must end up filled. The two fast sources come first; Wikimedia is still used for everything they
don't have. "Not found on the fast sites" is never a reason to leave a photo out.

Find
  python tools/photos.py find WORD                               already in the library? (always first)
  python tools/photos.py needs FILE.html [...]                   every PHOTO NEEDED note still open in these files
  python tools/photos.py papers "raynaud fingers" ["..."] [-n 12] [--must a,b] [--not c,d] [-o cand.png]
        figures in open-access medical papers (PubMed Central). Fast. Best for patients, signs, specimens, scans, ECGs,
        many devices. 1-3 plain words work best; -o makes a numbered sheet of the candidates to look at.
  python tools/photos.py nature "Datura stramonium" [-n 8] [-o cand.png]
        plants, animals, fungi (iNaturalist). Fast. Latin names work best.
  python tools/photos.py article "Digoxin" ["Phenytoin" ...]     images used in Wikipedia articles (best for drugs, devices)
  python tools/photos.py category "Breast cancer" ["..."]        a Wikimedia Commons category (good for specimens)
  python tools/photos.py search "phenytoin gingival"             full-text search on Commons (weaker)
Download (the ID decides the source)
  python tools/photos.py get KEY "File:Exact title.jpg" [WIDTH] [--tags a,b] [--desc "what it shows"]
  python tools/photos.py get KEY "PMC12908508/figure.jpg" [WIDTH] [--crop L,T,R,B] ...   crop = percent of the picture,
        e.g. --crop 0,0,50,100 keeps the left half (papers often join several pictures in one figure)
  python tools/photos.py get KEY "INAT:394321276/722884051" ...
  python tools/photos.py batch FILE.tsv     one "KEY<TAB>ID<TAB>width<TAB>tags<TAB>desc<TAB>crop" per line, any mix of sources
Check
  python tools/photos.py sheet KEY [KEY ...] -o sheet.png        look at every photo before using it: captions and names mislead

Only licences that allow sharing and cropping are accepted (CC BY, CC BY-SA, CC0, public domain): the repo is public.
Wikimedia rate-limits (HTTP 429): measured 23 Dec 2026, only about 3-8 requests pass in the first seconds of each minute.
This script names itself, waits exactly as long as Wikimedia asks, then uses those seconds at once, and keeps trying for
up to 10 minutes per request. So: ask for many things in ONE command (`article A B C ...`, `batch FILE.tsv`), run it with a
long time limit, never kill it early, never run two copies at once.
"NOT CHECKED" means the site did not answer: it does NOT mean there is no photo. Try again later, and add the photo to
library/photo-wishlist.tsv so it is not forgotten.
Hosts needed: commons.wikimedia.org, en.wikipedia.org, upload.wikimedia.org (Wikimedia); www.ebi.ac.uk and
pmc-oa-opendata.s3.amazonaws.com (papers); api.inaturalist.org and inaturalist-open-data.s3.amazonaws.com (nature).
"""
import contextlib, gzip, html, io, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
import yaml
try:
    import fcntl
except ImportError:  # Windows has no such lock
    fcntl = None

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIB = os.path.join(ROOT, "library")
PHOTOS = os.path.join(LIB, "photos")
DB = os.path.join(LIB, "photos.yaml")
UA = {"User-Agent": f"PyqNotesPhotoTool/3.0 (https://github.com/Dr-Anmol/pyq-notes) python-urllib/{sys.version_info[0]}.{sys.version_info[1]}",
      "Accept-Encoding": "gzip"}  # name + contact link + gzip: asked for by Wikimedia's robot policy
PATIENCE = 600  # seconds to keep trying one request
SKIP = re.compile(r"(logo|icon|symbol|ambox|question.book|edit-clear|wiki letter|split-arrows|padlock|lock-|star of life|who rod|oojs|wiktionary|commons-logo|disambig|x mark|yes check|ghs-pictogram|people icon|global thinking)", re.I)


class NotChecked(Exception):
    """The site never answered, so we do not know whether the photo exists."""


def read(url, timeout):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
        data = r.read()
        return gzip.decompress(data) if r.headers.get("Content-Encoding") == "gzip" else data


def fetch(url, binary=False):
    t0, why, said = time.time(), "", 0
    while time.time() - t0 < PATIENCE:
        wait = 15
        try:
            data = read(url, 60)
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
            wait = min(int(ra), 120) + 0.5 if ra.isdigit() else 15
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            why = str(e)
        if time.time() - said > 60:  # one line a minute is enough
            print(f"   ... Wikimedia busy ({why}), waiting as it asks; {time.time() - t0:.0f}s so far on this one", file=sys.stderr, flush=True)
            said = time.time()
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


# ---------------------------------------------------------------- the two fast sources
S3 = "https://pmc-oa-opendata.s3.amazonaws.com/"      # official open-data copy of PubMed Central's open-access papers
EPMC = "https://www.ebi.ac.uk/europepmc/webservices/rest/search?"
INAT = "https://api.inaturalist.org/v1/observations"
FREE = {"cc by", "cc by-sa", "cc0", "cc-by", "cc-by-sa"}
THIRD_PARTY = re.compile(r"reproduced|reprinted|permission|copyright|\u00a9|adapted from|courtesy", re.I)
CHARTISH = re.compile(r"\b(roc|kaplan|forest plot|funnel plot|flow ?chart|flow diagram|prisma|sankey|timeline|bar (chart|graph)|histogram|"
                      r"box ?plot|scatter|heat ?map|algorithm|workflow|pathway|schematic|questionnaire|regression|odds ratio)\b", re.I)


def quick(url, tries=4):
    """GET from a fast site. None = the site answered 'no such page'. NotChecked = it did not answer."""
    why = ""
    for i in range(tries):
        try:
            return read(url, 40)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            why = f"HTTP {e.code}"
            ra = e.headers.get("Retry-After") or ""
            time.sleep(min(int(ra), 60) if ra.isdigit() else 3 * (i + 1))
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as e:
            why = str(e); time.sleep(2 * (i + 1))
    raise NotChecked(f"{urllib.parse.urlsplit(url).netloc}: {why}")


def paper(pmcid):
    """(folder, record, xml) of an open-access paper, or None if it isn't in the store."""
    for v in (1, 2, 3):
        rec = quick(f"{S3}{pmcid}.{v}/{pmcid}.{v}.json")
        if rec:
            return f"{pmcid}.{v}/", json.loads(rec), (quick(f"{S3}{pmcid}.{v}/{pmcid}.{v}.xml") or b"").decode("utf8", "ignore")
    return None


def paper_figures(pmcid):
    p = paper(pmcid)
    if not p or p[1].get("is_retracted") or (p[1].get("license_code") or "").lower() not in FREE:
        return []
    folder, rec, xml = p
    have = {u.split("?")[0].rsplit("/", 1)[1] for u in rec.get("media_urls", [])}
    names = re.findall(r'<contrib [^>]*contrib-type="author".*?<surname>(.*?)</surname>', xml, re.S)
    who = html.unescape(names[0]) + (" et al." if len(names) > 1 else "") if names else "Authors"
    head = xml.split("<body", 1)[0]
    ver = re.search(r"creativecommons\.org/licenses/[a-z-]+/([\d.]+)", head)
    lic = rec["license_code"] + (f" {ver.group(1).strip('.')}" if ver and rec["license_code"].upper() != "CC0" else "")
    out = []
    for f in re.findall(r"<fig\b.*?</fig>", xml, re.S):
        g = re.search(r'<graphic[^>]*href="([^"]+)"', f)
        cap = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"<(label|object-id|alt-text)\b.*?</\1>", " ", f, flags=re.S)))).strip()
        if not g or "<permissions" in f or THIRD_PARTY.search(cap):   # a borrowed figure is not covered by the paper's licence
            continue
        stem = g.group(1).rsplit("/", 1)[-1]
        name = next((h for h in have if h == stem or os.path.splitext(h)[0] == stem), None)
        if name and name.lower().endswith((".jpg", ".jpeg", ".png", ".webp", ".gif", ".tif", ".tiff")):
            out.append({"id": f"{pmcid}/{name}", "url": S3 + folder + urllib.parse.quote(name), "author": f"{who}, {pmcid}", "license": lic, "cap": cap})
    return out


def white(im):
    """Share of near-white pixels: charts, tables and questionnaires are mostly white, photos are not."""
    return sum(im.convert("L").resize((60, 60)).histogram()[244:]) / 3600


def cand_sheet(cands, out):
    from PIL import Image, ImageDraw
    W, cols = 300, 4
    S = Image.new("RGB", (cols * W, (len(cands) + cols - 1) // cols * (W + 20)), "white"); d = ImageDraw.Draw(S)
    for i, c in enumerate(cands):
        im = c["im"].convert("RGB"); im.thumbnail((W - 8, W)); x, y = i % cols * W, i // cols * (W + 20)
        S.paste(im, (x, y + 18)); d.text((x + 4, y + 3), f'{i + 1}. {c["id"]}'[:48], fill="black")
    S.save(out); print("wrote", out, "- look at it before choosing")


def papers(queries, n=12, must=(), avoid=(), out=None):
    from PIL import Image
    for q in queries:
        print("### papers:", q, flush=True)
        ask = f'FIG:({q}) AND OPEN_ACCESS:y AND (LICENSE:"cc by" OR LICENSE:"cc by-sa" OR LICENSE:"cc0")'
        d = json.loads(quick(EPMC + urllib.parse.urlencode({"query": ask, "format": "json", "pageSize": 30})) or b"{}")
        ids = [x["pmcid"] for x in d.get("resultList", {}).get("result", []) if x.get("pmcid")]
        words = [w for w in re.findall(r"[a-z0-9-]{3,}", q.lower()) if w not in ("and", "the", "with")]
        lost = []

        def figs(p):
            try:
                return paper_figures(p)
            except NotChecked as e:
                lost.append(str(e)); return []
        with ThreadPoolExecutor(6) as ex:
            allf = [f for fs in ex.map(figs, ids) for f in fs]
        for i, f in enumerate(allf):
            low = f["cap"].lower()
            f["score"] = 3 * sum(w[:6] in low for w in words) - 4 * bool(CHARTISH.search(low)) - min(len(low), 900) / 450 - i / 200
            f["ok"] = any(w[:6] in low for w in words) and all(m.lower() in low for m in must) and not any(a.lower() in low for a in avoid)
        best = sorted((f for f in allf if f["ok"]), key=lambda f: -f["score"])[: 2 * n]

        def load_im(f):
            try:
                f["im"] = Image.open(io.BytesIO(quick(f["url"]))); f["im"].load(); f["white"] = white(f["im"])
            except Exception:
                f["im"] = None
            return f
        with ThreadPoolExecutor(6) as ex:
            best = [f for f in ex.map(load_im, best) if f["im"]]
        best = [f for f in best if f["im"].width >= 330]
        best.sort(key=lambda f: -f["score"] + 6 * (f["white"] > 0.5))
        best = best[:n]
        print(f"   {d.get('hitCount', 0)} papers match; {len(best)} figures shown" + (f"; {len(lost)} papers NOT CHECKED ({lost[0]})" if lost else ""))
        if not best:
            print("   nothing here: try fewer or other words, then Wikimedia (article, category, search). Not found here is not 'no photo'.")
        for i, f in enumerate(best):
            print(f' {i + 1}. {f["id"]}  [{f["im"].width}x{f["im"].height}] {f["license"]} | {f["author"]}' + ("  (looks like a chart or table)" if f["white"] > 0.5 else ""))
            print("     " + f["cap"][:220])
        if out and best:
            stem, ext = os.path.splitext(out)
            cand_sheet(best, out if len(queries) == 1 else f"{stem}-{queries.index(q) + 1}{ext}")


def nature(names, n=8, out=None):
    from PIL import Image
    for q in names:
        print("### nature:", q, flush=True)
        d = json.loads(quick(INAT + "?" + urllib.parse.urlencode({"taxon_name": q, "photo_license": "cc-by,cc-by-sa,cc0", "quality_grade": "research",
                                                                    "order_by": "votes", "per_page": n})) or b"{}")
        c = []
        for o in d.get("results", []):
            for ph in o["photos"][:1]:
                if (ph.get("license_code") or "").lower() in FREE:
                    im = Image.open(io.BytesIO(quick(ph["url"].replace("/square.", "/medium."))))
                    c.append({"id": f'INAT:{o["id"]}/{ph["id"]}', "im": im})
                    print(f' {len(c)}. {c[-1]["id"]}  {ph["license_code"]} | {ph["attribution"][:60]} | {o["taxon"]["name"]}, {o.get("place_guess") or "place not given"}')
        if not c:
            print("   nothing here: check the Latin name, then try Wikimedia.")
        if out and c:
            stem, ext = os.path.splitext(out)
            cand_sheet(c, out if len(names) == 1 else f"{stem}-{names.index(q) + 1}{ext}")


def get_fast(key, ident, width, tags, desc, crop):
    from PIL import Image
    if ident.startswith("INAT:"):
        obs, pid = ident[5:].split("/")
        r = json.loads(quick(f"{INAT}/{obs}") or b"{}").get("results") or []
        ph = next((x for x in (r[0]["photos"] if r else []) if str(x["id"]) == pid), None)
        if not ph:
            raise RuntimeError("no such photo on iNaturalist")
        if (ph.get("license_code") or "").lower() not in FREE:
            raise RuntimeError(f"licence {ph.get('license_code')} doesn't allow sharing: choose another")
        who = re.sub(r"^\(c\) |,? ?(some|no) rights reserved.*$", "", ph["attribution"]) or r[0].get("user", {}).get("login") or "iNaturalist user"
        f = {"url": ph["url"].replace("/square.", "/large."), "author": f"{who}, iNaturalist", "license": ph["license_code"].upper().replace("CC-", "CC "), "cap": r[0]["taxon"]["name"]}
    else:
        f = next((x for x in paper_figures(ident.split("/")[0]) if x["id"] == ident), None)
        if not f:
            raise RuntimeError("not a free figure of that paper: copy the ID exactly as `papers` printed it")
    raw = quick(f["url"])
    if not raw:
        raise RuntimeError("the picture file is missing on the site: choose another")
    im = Image.open(io.BytesIO(raw)); im.load()
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA"); bg = Image.new("RGBA", im.size, "white"); bg.alpha_composite(im); im = bg
    im = im.convert("RGB")
    if crop:
        l, t, r_, b = (float(x) / 100 for x in crop.split(","))
        im = im.crop((round(l * im.width), round(t * im.height), round(r_ * im.width), round(b * im.height)))
    if im.width < 250:
        raise RuntimeError(f"only {im.width} px wide after cropping: choose another photo")
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=88)
    store(key, ".jpg", buf.getvalue(), {"file": ident, "author": f["author"][:80], "license": f["license"] + (", cropped" if crop else ""),
                                        "desc": desc or f["cap"][:120], "tags": tags or []})


SAVED = {}  # what this run has saved, so that a line lost to a git pull can be put back


def store(key, ext, data, entry):
    """Save the picture and its credit."""
    with one_at_a_time():
        for f in os.listdir(PHOTOS):
            if f.startswith(key + "."):
                os.remove(os.path.join(PHOTOS, f))
        with open(os.path.join(PHOTOS, key + ext), "wb") as fh:
            fh.write(data)
        write_credits({key: entry})
    SAVED[key] = entry
    print("ok", key, len(data) // 1024, "KB |", entry["author"], "|", entry["license"], flush=True)


@contextlib.contextmanager
def one_at_a_time():
    """Two copies of this tool in one folder take turns to save. The lock goes by itself if a copy is stopped."""
    fd = os.open(PHOTOS, os.O_RDONLY) if fcntl else None
    try:
        if fcntl:
            fcntl.flock(fd, fcntl.LOCK_EX)
        yield
    finally:
        if fcntl:
            os.close(fd)


def raw():
    try:
        with open(DB, "rb") as fh:
            return fh.read()
    except FileNotFoundError:  # git takes the file away for a moment while it pulls
        return b""


def parse(data):
    """The list as a dict. Our own lines are "key: {JSON}", read in a moment; a list edited by hand goes to the slow YAML reader."""
    db = {}
    for line in data.decode("utf8").split("\n"):
        if line.strip() and not line.startswith("#"):
            k, _, v = line.partition(": ")
            try:
                db[k] = json.loads(v)
            except ValueError:
                return yaml.safe_load(data) or {}
            if not re.fullmatch(r"[A-Za-z_][\w-]*", k):
                return yaml.safe_load(data) or {}
    return db


def write_credits(new):
    """Put these lines into photos.yaml as it is at this moment, and leave every other line alone.
    A git pull can change the file while we work it out: then start again from the new file."""
    tmp = os.path.join(LIB, ".photos.yaml.tmp")
    while True:
        before = raw()
        time.sleep(0.05)  # never build on a file that git is still writing
        if raw() != before:
            continue
        db = parse(before)
        db.update(new)
        with open(tmp, "w", encoding="utf8") as fh:
            fh.write("# Photo library. key -> source file (File: = Wikimedia Commons, PMC = open-access paper, INAT: = iNaturalist), credit and what it shows.\n")
            for k in sorted(db):
                fh.write(f"{k}: {json.dumps(db[k], ensure_ascii=False)}\n")
        if raw() == before:
            os.replace(tmp, DB)  # in one step: nobody ever reads a half-written list
            return


def put_back():
    """At the end of a run: a pull may have written its own list over a line we had just saved."""
    with one_at_a_time():
        db, pics = load(), {os.path.splitext(f)[0] for f in os.listdir(PHOTOS)}
        lost = {k: e for k, e in SAVED.items() if k not in db and k in pics}  # no picture = removed on purpose
        if lost:
            write_credits(lost)
            print("credit lines put back after a pull:", ", ".join(lost))


def needs(files):
    """Every PHOTO NEEDED note still open. Returns the number of different photos."""
    db, seen = load(), {}
    for fn in files:
        for k, note in re.findall(r"<!--\s*PHOTO NEEDED: key=([\w-]+)\s*\u00b7\s*(.*?)-->", open(fn).read(), re.S):
            seen.setdefault(k, []).append((os.path.basename(fn), re.sub(r"\s+", " ", note).strip()))
    for k, v in seen.items():
        print(f'{"IN LIBRARY " if k in db else "TO FIND    "} {k}  ({", ".join(sorted({x[0] for x in v}))})\n     {v[0][1][:230]}')
    print(f"{len(seen)} photos in the notes: {sum(k not in db for k in seen)} to find, {sum(k in db for k in seen)} already in the library")
    return len(seen)


def load():
    return parse(raw())


INFO = {}  # Wikimedia title -> its record, filled 40 titles at a time so that a batch needs few requests


def norm(t):
    t = t.replace("_", " ").strip()
    return "File:" + t[5:6].upper() + t[6:] if t.lower().startswith("file:") else t


def lookup(titles):
    todo = [t for t in dict.fromkeys(map(norm, titles)) if t not in INFO]
    for i in range(0, len(todo), 40):
        d = api("commons.wikimedia.org", action="query", titles="|".join(todo[i:i + 40]), prop="imageinfo", iiprop="url|extmetadata|size")
        for p in d["query"]["pages"].values():
            INFO[p["title"]] = p.get("imageinfo", [None])[0]


def articles(titles):
    """Images of many Wikipedia articles in very few requests: one for the lists, then one per 40 pictures."""
    pics, more = {}, {}
    while True:
        d = api("en.wikipedia.org", action="query", titles="|".join(titles[:50]), prop="images", imlimit="max", redirects=1, **more)
        for p in d["query"]["pages"].values():
            pics.setdefault(p["title"], []).extend(x["title"] for x in p.get("images", []) if not SKIP.search(x["title"]) and not x["title"].lower().endswith((".webm", ".ogv", ".ogg", ".pdf")))
        more = d.get("continue") or {}
        if not more:
            break
    lookup([f for fs in pics.values() for f in fs])
    for t, fs in pics.items():
        print("###", t, "" if fs else "- no such article, or no pictures in it")
        for f in fs:
            ii = INFO.get(norm(f))
            if ii:
                m = ii.get("extmetadata", {})
                print(f' - {f}  [{ii.get("width")}x{ii.get("height")}] {clean(m, "LicenseShortName")} | {clean(m, "Artist")[:50]}\n     {clean(m, "ImageDescription")[:160]}')


def get(key, title, width=800, tags=None, desc="", crop=""):
    if key in load() and any(f.startswith(key + ".") for f in os.listdir(PHOTOS)):
        print("have", key)
        return
    if not title:
        raise RuntimeError("no photo chosen yet")
    if re.match(r"PMC\d+/|INAT:", title):
        return get_fast(key, title, width, tags, desc, crop)
    lookup([title])
    ii = INFO.get(norm(title))
    if not ii:
        raise RuntimeError("Wikimedia has no file with this exact title")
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
    m = ii.get("extmetadata", {})
    store(key, ext, data, {"file": title, "author": clean(m, "Artist")[:80], "license": clean(m, "LicenseShortName"),
                           "desc": desc or clean(m, "ImageDescription")[:120], "tags": tags or []})


def options(a, names):
    """Split ['x', '--tags', 'a,b'] into (['x'], {'--tags': 'a,b'})."""
    rest, opt, i = [], {}, 0
    while i < len(a):
        if a[i] in names and i + 1 < len(a):
            opt[a[i]] = a[i + 1]; i += 2
        else:
            rest.append(a[i]); i += 1
    return rest, opt


def main(a):
    cmd = a[0] if a else "-h"
    if cmd == "article":
        articles(a[1:])
    elif cmd == "category":
        for c in a[1:]:
            print("### Category:" + c, flush=True)
            show(api("commons.wikimedia.org", action="query", generator="categorymembers", gcmtitle="Category:" + c, gcmtype="file", gcmlimit=100, prop="imageinfo", iiprop="size|extmetadata"))
            sub = api("commons.wikimedia.org", action="query", list="categorymembers", cmtitle="Category:" + c, cmtype="subcat", cmlimit=100)
            print("   subcategories: " + " | ".join(x["title"][9:] for x in sub["query"]["categorymembers"]))
    elif cmd == "search":
        for q in a[1:]:
            print("###", q, flush=True)
            show(api("commons.wikimedia.org", action="query", generator="search", gsrsearch=q, gsrnamespace=6, gsrlimit=20, prop="imageinfo", iiprop="size|extmetadata"))
    elif cmd == "papers":
        q, o = options(a[1:], ("-n", "-o", "--must", "--not"))
        papers(q, int(o.get("-n", 12)), [w for w in o.get("--must", "").split(",") if w], [w for w in o.get("--not", "").split(",") if w], o.get("-o"))
    elif cmd == "nature":
        q, o = options(a[1:], ("-n", "-o"))
        nature(q, int(o.get("-n", 8)), o.get("-o"))
    elif cmd == "needs":
        needs(a[1:])
    elif cmd == "get":
        r, o = options(a[1:], ("--tags", "--desc", "--crop"))
        get(r[0], r[1], int(r[2]) if len(r) > 2 else 800, [t for t in o.get("--tags", "").split(",") if t], o.get("--desc", ""), o.get("--crop", ""))
        put_back()
    elif cmd == "batch":
        failed = []
        rows = [(x.rstrip("\n").split("\t") + [""] * 5)[:6] for x in open(a[1]) if x.strip() and not x.startswith("#")]
        rows.sort(key=lambda f: f[1].lower().startswith("file:"))  # fast sources first, then Wikimedia
        try:
            lookup([f[1] for f in rows if f[1].lower().startswith("file:") and f[0] not in load()])
        except NotChecked as e:
            print("Wikimedia lookup:", e)
        for f in rows:
            try:  # one bad file must not stop the rest
                get(f[0], f[1], int(f[2] or 800), [t for t in f[3].split(",") if t], f[4], f[5])
            except (NotChecked, RuntimeError, OSError, ValueError) as e:
                failed.append(f[0]); print("FAILED", f[0], f[1], "|", e)
        put_back()
        if failed:
            sys.exit(f"STILL MISSING {len(failed)}: {', '.join(failed)}. Run the same batch again, try another source, or add them to library/photo-wishlist.tsv")
    elif cmd == "sheet":
        from PIL import Image, ImageDraw
        out = a[a.index("-o") + 1] if "-o" in a else "sheet.png"
        keys = [k for k in a[1:] if k != "-o" and k != out]
        W = 300; ims = []
        for k in keys:
            f = next((f for f in os.listdir(PHOTOS) if f.startswith(k + ".")), None)
            if not f:
                print("NOT IN LIBRARY", k); continue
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
        sys.exit(f"NOT CHECKED: {e}. This does not mean there is no photo: run it again later, or try another source.")
    except RuntimeError as e:
        sys.exit(f"FAILED: {e}")
