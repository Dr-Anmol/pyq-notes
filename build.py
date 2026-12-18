#!/usr/bin/env python3
"""Build a landscape PYQ PDF from question files.

  python build.py questions/unit1/GEN-B4.html questions/unit1/GEN-B5.html -o out/Unit1-ExplainWhy-04-05.pdf [--preview]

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
CSS = open(os.path.join(ROOT, "template", "style.css")).read()
PRI = {"MUST": ("🔴 MUST", "pri"), "HIGH": ("🟠 HIGH", "pri h"), "ONCE": ("⚪ ONCE", "pri h"), "DUE": ("DUE", "pri h")}
esc = html.escape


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


def chart(m):
    name = re.search(r'name="([^"]+)"', m.group(1)).group(1)
    p = os.path.join(ROOT, "snippets", "svg", name + ".svg")
    if not os.path.exists(p): sys.exit(f"chart snippet '{name}' missing in snippets/svg")
    return open(p).read()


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
        inner = re.sub(r"<chart\s+([^>]*?)/?>", chart, inner)
        left = (f'<b>{esc(q["id"])}</b> · Unit {q.get("unit","")} · Group {q.get("group","")} · {esc(q.get("type",""))} · {esc(str(q.get("marks","")))} marks'
                if i == 1 else f'<b>{esc(q["id"])}</b> · {esc(title or "")}')
        head = f'<div class="run"><span>{left}</span><span>Page {i} of {n} · {esc(q.get("label", q["id"]))}</span></div>'
        tb = ""
        if i == 1:
            lab, cls = PRI.get(q.get("priority", ""), (q.get("priority", ""), "pri h"))
            meta = [f'<span>PYQ <b>{esc(q["id"])}</b> {esc(q.get("pyq",""))}</span>',
                    f'<span class="{cls}">{lab}{(" (" + esc(q["priority_note"]) + ")") if q.get("priority_note") else ""}</span>']
            if q.get("kdt"): meta.append(f'<span>{esc(q["kdt"])}</span>')
            if q.get("note"): meta.append(f'<span>{esc(q["note"])}</span>')
            tb = f'<h1><q>{esc(q["question"])}</q></h1><div class="meta">{"".join(meta)}</div>'
        out.append(f'<section class="page">{head}{tb}<div class="body {layout or "c3"}">{inner}</div></section>')
    return "\n".join(out)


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
    sys.exit(r.returncode)


if __name__ == "__main__":
    main(sys.argv[1:])
