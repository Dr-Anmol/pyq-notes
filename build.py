#!/usr/bin/env python3
"""Build a landscape PYQ PDF from question files.

  python3 build.py questions/pharma/unit1/GEN-B1.html questions/pharma/unit1/GEN-B2.html -o out/NAME.pdf [--preview] [--placeholders]

--placeholders draws a grey box of the right size for every PHOTO NEEDED note, so a writer can check that the
pages still fit once the photos are in. Never deliver a PDF built with it.
Without it, a PHOTO NEEDED note that nobody filled ends the build with exit code 2 and its name, so no photo is lost silently.

A question file = YAML front matter + <page title="..."> blocks (see docs/FORMAT.md).
The build adds: running header with ID and "Page i of n", the title block on the first page,
<photo> images with their credits from library/photos.yaml, <chart> SVG snippets, and the CSS.
render.js then prints the PDF, reports any page whose content overflows, and (with --preview)
writes PNGs of every page to out/preview/ so the pages can be checked by eye.
"""
import html, os, re, shutil, subprocess, sys
import yaml

ROOT = os.path.dirname(os.path.abspath(__file__))
PHOTOS = os.path.join(ROOT, "library", "photos")
DB = yaml.safe_load(open(os.path.join(ROOT, "library", "photos.yaml"))) or {}
CSS = open(os.path.join(ROOT, "template", "style.css")).read().replace("url(fonts/", "url(file://" + os.path.join(ROOT, "template", "fonts") + "/")
PRI = {"MUST": ("🔴 MUST", "pri"), "HIGH": ("🟠 HIGH", "pri h"), "ONCE": ("⚪ ONCE", "pri h"), "DUE": ("DUE", "pri h")}
esc = html.escape
PLACEHOLDERS = "--placeholders" in sys.argv


def photo_file(key):
    for f in os.listdir(PHOTOS):
        if f.rsplit(".", 1)[0] == key:
            return os.path.join(PHOTOS, f)
    sys.exit(f"photo '{key}' not in library/photos (add it with tools/photos.py get)")


def credit(key):
    v = DB.get(key, {})
    a = re.sub(r"\s+", " ", v.get("author", "")).strip()
    return f"{a}, {v.get('license','')}".strip(", ")


def photo(m):
    attrs = dict(re.findall(r'(\w[\w-]*)="([^"]*)"', m.group(1)))
    key = attrs["key"]
    style = []
    if "h" in attrs: style.append(f"height:{attrs['h']}")
    if attrs.get("fit") == "contain": style.append("object-fit:contain;background:#fff")
    if "pos" in attrs: style.append(f"object-position:{attrs['pos']}")
    cap = m.group(2).strip()
    cred = "" if attrs.get("credit") == "no" else f' <span class="credit">({esc(credit(key))})</span>'
    return (f'<figure><img src="file://{photo_file(key)}" style="{";".join(style)}">'
            f'<figcaption>{cap}{cred}</figcaption></figure>')


def placeholder(m):
    """PHOTO NEEDED note -> grey box of the photo's size, with its caption (layout check only)."""
    t = m.group(1)
    key = re.search(r"key=([\w-]+)", t); h = re.search(r"h=(\d+)mm", t); cap = re.search(r'caption: "(.*?)"\s*(?:·|$)', t, re.S)
    return (f'<figure><div style="height:{h.group(1) if h else 28}mm;background:#e8e8e8;border-radius:1.2mm;padding:2mm;color:#777;font-size:7.5pt">'
            f'photo needed: {key.group(1) if key else "?"}</div><figcaption>{cap.group(1) if cap else ""} <span class="credit">(Author name, CC BY-SA 4.0)</span></figcaption></figure>')


def chart(m):
    name = re.search(r'name="([^"]+)"', m.group(1)).group(1)
    p = os.path.join(ROOT, "snippets", "svg", name + ".svg")
    if not os.path.exists(p): sys.exit(f"chart snippet '{name}' missing in snippets/svg")
    return open(p).read()


def attrs_of(t):
    return dict(re.findall(r'(\w[\w-]*)="([^"]*)"', t))


def ladder(m):
    a = attrs_of(m.group(1))
    rungs = re.findall(r'<rung\s+q="([^"]*)"\s*>(.*?)</rung>', m.group(2), re.S)
    out = [f'<div class="ladder"><div class="end top">⬇ {a.get("top", "The exam sentence")}</div><div class="rungs">']
    for i, (q, ans) in enumerate(rungs, 1):
        out.append(f'<div class="rung"><div class="n">{i}</div><div><span class="q">{q}</span><span class="a">{ans.strip()}</span></div></div>')
    out.append(f'</div><div class="end bot">🧬 {a.get("bottom", "The biology")}</div></div>')
    return "".join(out)


def skeleton(m):
    a = attrs_of(m.group(1))
    steps = re.findall(r'<step(?:\s+t="([^"]*)")?\s*>(.*?)</step>', m.group(2), re.S)
    cells = "".join(f'<div class="st"><b>{txt.strip()}</b><i>{t}</i></div>' for t, txt in steps)
    tot = f'<div class="tot">{a.get("total", "")}<small>{a.get("label", "in the exam")}</small></div>' if a.get("total") else ""
    return f'<div class="skelwrap"><div class="skelhd">Skeleton · write at least this</div><div class="skel">{cells}{tot}</div></div>'


def top3(m):
    return f'<div class="top3"><div class="t">★ Top 3 · if you remember only these</div><ol>{m.group(1).strip()}</ol></div>'


def sketch(m):
    a = attrs_of(m.group(1))
    p = os.path.join(ROOT, "snippets", "svg", a["name"] + ".svg")
    if not os.path.exists(p): sys.exit(f"sketch snippet '{a['name']}' missing in snippets/svg")
    return f'<div class="sketch"><div class="sh">✏ {a.get("title", "Draw this")} · pencil · about {a.get("time", "60 s")}</div>{open(p).read()}</div>'


def xlink(m):
    a = attrs_of(m.group(1))
    return (f'<div class="xlink"><span class="x">🔗 {esc(a.get("subj",""))} {esc(a.get("id",""))}</span> {esc(a.get("n",""))}: '
            f'<q>{m.group(2).strip()}</q>{(" " + a["why"]) if a.get("why") else ""}</div>')


def kw(m):
    a = attrs_of(m.group(1))
    sub = f'<span>{a["sub"]}</span>' if a.get("sub") else ""
    return f'<div class="kw"><div><b>{m.group(2).strip()}</b>{sub}</div></div>'


def blocks(inner):
    inner = re.sub(r"<ladder\b([^>]*)>(.*?)</ladder>", ladder, inner, flags=re.S)
    inner = re.sub(r"<skeleton\b([^>]*)>(.*?)</skeleton>", skeleton, inner, flags=re.S)
    inner = re.sub(r"<top3>(.*?)</top3>", top3, inner, flags=re.S)
    inner = re.sub(r"<sketch\s+([^>]*?)/?>", sketch, inner)
    inner = re.sub(r"<xlink\b([^>]*)>(.*?)</xlink>", xlink, inner, flags=re.S)
    inner = re.sub(r"<kw\b([^>]*)>(.*?)</kw>", kw, inner, flags=re.S)
    return inner


def build_question(path):
    src = open(path).read()
    fm, body = re.match(r"---\n(.*?)\n---\n(.*)", src, re.S).groups()
    # front matter: plain "key: value" lines (no quoting needed; colons in values are fine)
    q = {k.strip(): v.strip() for k, v in (l.split(":", 1) for l in fm.splitlines() if ":" in l and not l.startswith("#"))}
    pages = re.findall(r'<page(?:\s+title="([^"]*)")?(?:\s+layout="([^"]*)")?\s*>(.*?)</page>', body, re.S)
    out = []
    n = len(pages)
    for i, (title, layout, inner) in enumerate(pages, 1):
        inner = re.sub(r"<photo\s+([^>]*?)>(.*?)</photo>", photo, inner, flags=re.S)
        if PLACEHOLDERS: inner = re.sub(r"<!-- PHOTO NEEDED:(.*?)-->", placeholder, inner, flags=re.S)
        inner = re.sub(r"<chart\s+([^>]*?)/?>", chart, inner)
        inner = blocks(inner)
        left = (f'<b>{esc(q["id"])}</b> · Unit {q.get("unit","")} · Group {q.get("group","")} · {esc(q.get("type",""))} · {esc(str(q.get("marks","")))} marks'
                if i == 1 else f'<b>{esc(q["id"])}</b> · {esc(title or "")}')
        head = f'<div class="run"><span>{left}</span><span>Page {i} of {n} · {esc(q.get("label", q["id"]))}</span></div>'
        tb = ""
        if i == 1:
            lab, cls = PRI.get(q.get("priority", ""), (q.get("priority", ""), "pri h"))
            meta = [f'<span>PYQ <b>{esc(q["id"])}</b> {esc(q.get("pyq",""))}</span>',
                    f'<span class="{cls}">{lab}{(" (" + esc(q["priority_note"]) + ")") if q.get("priority_note") else ""}</span>']
            for key in ("ref", "kdt"):  # ref = textbook line for patho/micro (Robbins…); kdt = pharma
                if q.get(key): meta.append(f'<span>{esc(q[key])}</span>')
            if q.get("note"): meta.append(f'<span>{esc(q["note"])}</span>')
            tb = f'<h1><q>{esc(q["question"])}</q></h1><div class="meta">{"".join(meta)}</div>'
        out.append(f'<section class="page">{head}{tb}<div class="body {layout or "c3"}">{inner}</div></section>')
    whole = blocks(body)
    sk = re.search(r'<div class="skelwrap">.*?</div></div></div>', whole, re.S)
    t3 = re.search(r'<div class="top3">.*?</ol></div>', whole, re.S)
    sks = []
    for m in re.finditer(r'<sketch\s+([^>]*?)/?>', body):
        a = attrs_of(m.group(1)); a["title"] = a.get("title", "Draw this")
        sks.append(sketch(re.match(r"(.*)", " ".join(f'{k}="{v}"' for k, v in a.items()))))
    # optional front matter "night: keywords viva" reuses those blocks to fill the night-before page
    extra = q.get("night", "")
    lk = re.search(r'<div class="lock">.*?</div>', whole, re.S) if "keywords" in extra else None
    lk = re.sub(r'<br>\s*<b>Related PYQs:</b>.*?(?=</div>)', "", lk.group(0), flags=re.S) if lk else ""
    vv = re.search(r'<div class="viva">.*?</ol></div>', whole, re.S) if "viva" in extra else None
    out.append(night_page(q["id"], q["question"], sk.group(0) if sk else "", t3.group(0) if t3 else "", sks, lk, vv.group(0) if vv else "", "right" in extra))
    return "\n".join(out)


def night_page(qid, qq, sk, t3, sks, lock="", viva="", right=False):
    """One night-before page, placed right after its question: skeleton + top 3 left, big sketches right.
    lock / viva (front matter `night: keywords viva`) go on the left; viva moves right when a third sketch is on the left, or with `night: keywords viva right`."""
    right = right or bool(sks[2:])
    head = f'<div class="run"><span><b>🌙 Night-before</b> · {esc(qid)}</span><span>skeleton · ★ top 3 · sketches</span></div>'
    # two sketches fit the right column; a third (long answers) goes under the top 3 on the left
    left = f'<div class="nb"><div class="nq"><small>{esc(qid)}</small>{esc(qq)}</div>{sk}{t3}{"".join(sks[2:])}{lock}{"" if right else viva}</div>'
    side = f'<div class="nb nbsk">{"".join(sks[:2]) or "<p class=note>No sketch for this question.</p>"}{viva if right else ""}</div>'
    return f'<section class="page night">{head}<div class="body c2">{left}{side}</div></section>'


def main(a):
    files = [x for x in a if x.endswith(".html")]
    outpdf = a[a.index("-o") + 1] if "-o" in a else "out/out.pdf"
    os.makedirs(os.path.dirname(os.path.abspath(outpdf)), exist_ok=True)
    doc = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>PYQ</title><style>' + CSS +
           "</style></head><body>\n" + "\n".join(build_question(f) for f in files) + "\n</body></html>")
    tmp = os.path.abspath(outpdf)[:-4] + ".html"
    open(tmp, "w").write(doc)
    args = ["node", os.path.join(ROOT, "render.js"), tmp, os.path.abspath(outpdf)]
    if "--preview" in a: args.append(os.path.join(os.path.dirname(os.path.abspath(outpdf)), "preview"))
    r = subprocess.run(args) if shutil.which("node") else None
    if r is None or r.returncode not in (0, 2):  # no Node or no Node Playwright: try Python Playwright
        print("render.js unavailable; trying render.py (Python Playwright)")
        r = subprocess.run([sys.executable, os.path.join(ROOT, "render.py")] + args[2:])
    left = [] if PLACEHOLDERS else [(os.path.basename(f)[:-5], k) for f in files for k in re.findall(r"<!--\s*PHOTO NEEDED: key=([\w-]+)", open(f).read())]
    if left:
        print(f"PHOTOS STILL MISSING: {len(left)}. " + ", ".join(f"{k} ({q})" for q, k in left) + "\nFind them (tools/photos.py: papers, nature, article, category, search) before sending this PDF.")
    sys.exit(r.returncode or (2 if left else 0))


if __name__ == "__main__":
    main(sys.argv[1:])
