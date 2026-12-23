#!/usr/bin/env python3
"""Build a landscape PYQ PDF from question files.

  python3 build.py questions/pharma/unit1/GEN-B1.html questions/pharma/unit1/GEN-B2.html -o out/NAME.pdf [--preview] [--placeholders]

--placeholders draws a grey box of the right size for every PHOTO NEEDED note, so a writer can check that the
pages still fit once the photos are in. Never deliver a PDF built with it.
Without it, a PHOTO NEEDED note that nobody filled ends the build with exit code 2 and its name, so no photo is lost silently.

A question file = YAML front matter + <page title="..."> blocks (see docs/FORMAT.md).
The build adds: running header with ID and "Page i of n", the title block on the first page,
<photo> images with their credits from library/photos.yaml, <chart> SVG snippets, and the CSS.
A microbiology disease set (front matter with a "set:" line, docs/FORMAT.md "Disease set") is built differently:
all the sets given in one command become one PDF with one "Spot the disease" page first and one "Last look" page last,
and the question wording, ×N, years and marks are copied from the bank by ID.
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


# ---------------------------------------------------------------- microbiology: disease sets (one explanation, then all its questions)
GROUPS = {"A": "Long question", "B": "Short note", "C": "Comment on", "D": "Differences"}


def load_bank(subject):
    """ID -> exact wording, count, years, marks, reworded repeats. Read from banks/text, so a question is never retyped."""
    name = {"micro": "microbiology", "patho": "pathology", "pharma": "pharmacology"}[subject]
    whole = open(os.path.join(ROOT, "banks", "text", f"{name}_pyq.md")).read()
    txt = whole.split("## PART 3", 1)[1].split("## PART 4", 1)[0]
    # MUST = asked 3+ times, or in a TOP topic asked since 2022 · HIGH = asked twice, RECENT, or TOP · ONCE = the rest
    top = {i: int(y) for y, ids in re.findall(r"last (\d{4}) · TOP[^\n]*?questions: ([^\n]+)", whole) for i in re.findall(r"[A-Z]+-[A-D]\d+", ids)}
    out = {}
    for blk in re.split(r"\n(?=\*\*[A-Z]+-[A-D]\d+\*\* )", txt):
        m = re.match(r"\*\*([A-Z]+-[A-D]\d+)\*\* · (.*)", blk)
        if not m or "ADDED" in m.group(2): continue
        qid, head = m.groups()
        lines = re.split(r"\n\n?(?=#)", blk)[0].split("\n")[1:]
        q = {"id": qid, "group": qid.split("-")[1][0], "n": int(re.search(r"×(\d+)", head).group(1)), "recent": "RECENT" in head, "top": top.get(qid, 0),
             "marks": (re.search(r"Marks: ([^·]+)", head) or [0, ""])[1].strip(), "text": [], "parts": [], "ref": "", "asked": "", "also": []}
        cur = q
        for l in lines:
            t = l.strip()
            r = re.match(r"- ([A-Z]+-[A-D]\d+) \((.*?)\)(?: · Marks: (.*?))?: (.*)$", t)
            if r and "Same question" in "".join(lines):
                cur = {"id": r.group(1), "asked": r.group(2), "marks": r.group(3) or "", "text": [r.group(4)], "parts": [], "ref": ""}
                q["also"].append(cur)
            elif t.startswith("Asked:"): cur["asked"] = t[6:].strip()
            elif t.startswith("Topic ref:"): cur["ref"] = t[10:].strip()
            elif t.startswith(("Same question", "Belongs with")) or not t: continue
            elif re.match(r"\([a-z]\) ", t): cur["parts"].append(t)
            else: cur["text"].append(t)
        for x in [q] + q["also"]: x["text"] = " ".join(x["text"])
        out[qid] = q
    return out


def q_text(x, cls="qq"):
    parts = "".join(f"<br>{esc(p)}" for p in x["parts"])
    return f'<p class="{cls}">{esc(x["text"])}{parts}</p>'


def q_head(q, short=False):
    """Header line and exact question text of a lead."""
    marks = f' · {esc(q["marks"])} marks' if q["marks"] else ""
    pri = "🔴 MUST" if q["n"] >= 3 or q["top"] >= 2022 else "🟠 HIGH" if q["n"] == 2 or q["recent"] or q["top"] else "⚪ ONCE"
    also = ""
    if q["also"] and q["group"] != "A":  # short rewordings go right under the lead; long ones get <reworded>
        also = '<div class="also">Same question, other wording: ' + " · ".join(f'<b>{x["id"]}</b> ({esc(x["asked"])}) “{esc(x["text"])}”' for x in q["also"]) + "</div>"
    return (f'<div class="askq" data-q="{q["id"]}"><div class="hd"><b>{q["id"]}</b> · ×{q["n"]} ({esc(q["asked"]) if not q["also"] else esc(", ".join(dict.fromkeys([q["asked"]] + [x["asked"] for x in q["also"]])))}) · '
            f'{GROUPS[q["group"]]}{marks} · {pri}</div>{q_text(q)}{also}</div>')


def set_blocks(inner, bank):
    def need(i):
        if i not in bank: sys.exit(f"question {i} is not a lead in the bank")
        return bank[i]
    allx = {x["id"]: x for q in bank.values() for x in q["also"]}
    def ask(m):
        a = attrs_of(m.group(1))
        keys = f'<div class="keys"><b>🔑 Must-write</b> {a["keys"]}</div>' if a.get("keys") else ""
        return f'<div class="ask">{q_head(need(a["id"]))}<div class="pen">{m.group(2)}{keys}</div></div>'
    inner = re.sub(r"<ask\s([^>]*)>(.*?)</ask>", ask, inner, flags=re.S)
    inner = re.sub(r'<askhead id="([^"]+)"\s*/>', lambda m: q_head(need(m.group(1))), inner)

    def rew(m):
        a = attrs_of(m.group(1)); x = allx.get(a["id"]) or sys.exit(f'{a["id"]} is not a reworded repeat in the bank')
        mk = f' · {esc(x["marks"])}' if x["marks"] else ""
        wr = "".join(f'<span class="bn">{n}</span>' for n in a.get("write", "").split())
        return (f'<div class="rew" data-q="{x["id"]}"><div class="hd"><b>{x["id"]}</b> · {esc(x["asked"])}{mk}</div>{q_text(x)}'
                f'<div class="wr"><b>Write</b> {wr} {m.group(2).strip()}</div></div>')
    inner = re.sub(r"<reworded\b([^>]*)>(.*?)</reworded>", rew, inner, flags=re.S)
    inner = re.sub(r'<bk n="(\d+)">(.*?)</bk>', r'<h2><span class="bn">\1</span> \2</h2>', inner, flags=re.S)

    def lab(m):
        a = attrs_of(m.group(1))
        cells = "".join(f'<div class="lb"><i>{n}</i><b>{t}</b><span>{a.get(k, "")}</span></div>' for n, (k, t) in enumerate((("sample", "Sample"), ("see", "See it"), ("grow", "Grow it"), ("test", "Test it")), 1))
        return f'<div class="labf">{cells}</div>'
    inner = re.sub(r'\s+(<span class="star">)', r"&nbsp;\1", inner)  # a star never sits alone on a line
    return re.sub(r"<lab\b(.*?)/>", lab, inner, flags=re.S)


def media(inner):
    inner = re.sub(r"<photo\s+([^>]*?)>(.*?)</photo>", photo, inner, flags=re.S)
    if PLACEHOLDERS: inner = re.sub(r"<!-- PHOTO NEEDED:(.*?)-->", placeholder, inner, flags=re.S)
    return blocks(re.sub(r"<chart\s+([^>]*?)/?>", chart, inner))


def build_sets(paths):
    """Disease sets -> one PDF: spot page, then each set's pages, then the last-look page."""
    sets = []
    for p in paths:
        fm, body = re.match(r"---\n(.*?)\n---\n(.*)", open(p).read(), re.S).groups()
        q = {k.strip(): v.strip() for k, v in (l.split(":", 1) for l in fm.splitlines() if ":" in l)}
        sets.append((q, body))
    bank = load_bank(sets[0][0].get("subject", "micro"))
    pdf = sets[0][0].get("pdf", "")
    names = " + ".join(q["set"] for q, _ in sets)
    size = {"must": "🔴 must-know", "less": "🟡 less common", "exam": "⚪ exam-only"}
    pages, where = [], {}
    for q, body in sets:
        for title, layout, inner in re.findall(r'<page(?:\s+title="([^"]*)")?(?:\s+layout="([^"]*)")?\s*>(.*?)</page>', body, re.S):
            inner = media(set_blocks(inner, bank))
            pages.append((q["set"], title, layout, inner))
            for i in re.findall(r'data-q="([^"]+)"', inner): where.setdefault(i, len(pages) + 1)
    n = len(pages) + 2

    def sec(left, no, layout, inner, extra="", cls=""):
        return (f'<section class="page set{cls}"><div class="run"><span>{left}</span><span>Micro {esc(pdf)} · page {no} of {n}</span></div>{extra}'
                f'<div class="body {layout or "c2"}">{inner}</div></section>')

    def index():
        rows = []
        for q, _ in sets:
            rows.append(f'<tr class="g"><td colspan="3">{esc(q["set"])} · {size.get(q.get("size", ""), "")}</td></tr>')
            for i in q["ids"].split():
                x = bank[i]; t = x["text"] + (" " + x["parts"][0] if x["parts"] and len(x["text"]) < 40 else "")
                t = t if len(t) <= 92 else t[:88].rsplit(" ", 1)[0] + " …"
                also = f' <small>(+ {", ".join(a["id"].split("-")[1] for a in x["also"])})</small>' if x["also"] else ""
                rows.append(f'<tr><td class="k">{i}{also}</td><td>{esc(t)}</td><td class="pg">p {where.get(i, "?")}</td></tr>')
        return f'<table class="idx">{"".join(rows)}</table>'
    pick = lambda tag: ["".join(re.findall(rf"<{tag}>(.*?)</{tag}>", b, re.S)) for _, b in sets]
    count = sum(len(q["ids"].split()) for q, _ in sets)
    head = f'<h1>Micro {esc(pdf)}: {esc(names)}</h1><div class="meta"><span><b>{count}</b> questions, each with its full exam answer</span><span>understand first, then write</span></div>'
    spot = "".join(media(set_blocks(x, bank)) for x in pick("spot"))
    out = [sec("<b>🔎 Spot the disease</b>", 1, "c32", f'<div class="col">{spot}</div><div class="col"><h2>📋 What is inside</h2>{index()}</div>', head)]
    for k, (name, title, layout, inner) in enumerate(pages, 2):
        out.append(sec(f"<b>{esc(name)}</b> · {esc(title)}", k, layout, inner))
    look = "".join(media(set_blocks(x, bank)) for x in pick("lastlook"))
    out.append(sec(f"<b>🌙 Last look</b> · {esc(names)}", n, "c3", look, "", " look"))
    lost = [i for q, _ in sets for lead in q["ids"].split() for i in [lead] + [a["id"] for a in bank[lead]["also"] if lead.split("-")[1][0] == "A"] if i not in where]
    if lost: sys.exit("no answer written for: " + ", ".join(lost))
    return "\n".join(out)


def thin_answers(files):
    """Short answers in a disease set that miss the agreed minimum (subjects/micro/PROFILE.md, "Exam answers")."""
    out = []
    for f in files:
        for at, x in re.findall(r"<ask\s([^>]*)>(.*?)</ask>", open(f).read(), re.S):
            i = attrs_of(at)["id"]; g = i.split("-")[1][0]; why = []
            if x.count("<li") + max(0, x.count("<tr") - x.count("<table")) < 5: why.append("fewer than 5 points")
            if "<sketch" not in x and "<table" not in x: why.append("no sketch or table")
            if g == "C" and "Hence" not in x: why.append('no "Hence, ..." line')
            if g == "D" and "<table" not in x: why.append("a difference needs a table")
            if why: out.append(f"{i}: " + ", ".join(why))
    return out


def main(a):
    files = [x for x in a if x.endswith(".html")]
    outpdf = a[a.index("-o") + 1] if "-o" in a else "out/out.pdf"
    os.makedirs(os.path.dirname(os.path.abspath(outpdf)), exist_ok=True)
    sets = [f for f in files if re.search(r"^set:", open(f).read().split("\n---", 1)[0], re.M)]
    if sets and len(sets) != len(files): sys.exit("don't mix disease sets (micro) with single questions in one PDF")
    doc = ('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>PYQ</title><style>' + CSS +
           "</style></head><body>\n" + (build_sets(files) if sets else "\n".join(build_question(f) for f in files)) + "\n</body></html>")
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
    thin = thin_answers(sets)
    if thin: print("SHORT ANSWERS BELOW THE MINIMUM:\n" + "\n".join(thin))
    sys.exit(r.returncode or (2 if left or thin else 0))


if __name__ == "__main__":
    main(sys.argv[1:])
